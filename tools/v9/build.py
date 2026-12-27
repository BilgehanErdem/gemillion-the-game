# Gemillion data builder v9: whole Steam library + Steam tags + hand-made knowledge (extra.py) -> audited prompt lists with fixed tiers.
import json,glob,math,re,os,sys,collections,datetime
sys.path.insert(0,'/tmp/build/v9');sys.path.insert(0,'/tmp/build/human')
from prompts import TAGS,COMBO,ORIG
from extra import IMPLY,S as SER
from extra2 import S2
SER=SER+'\n'+S2
from lenient import RULE,SOFTD
B='/tmp/build/'
EN={t['tagid']:t['name'].strip() for t in json.load(open(B+'tags/english.json'))};ID={v:k for k,v in EN.items()}
TODAY=datetime.date(2026,12,25)
def rel(r):
    for f in ('%b %d, %Y','%d %b, %Y','%b %Y','%Y'):
        try: return datetime.datetime.strptime(r.strip(),f).date()
        except Exception: pass
R={}
def merge(row):
    a=row[0];o=R.get(a)
    n=dict(name=row[1],top=row[2],rev=row[3],rel=row[4],price=row[5],pct=row[6] if len(row)>6 else -1,op=row[7] if len(row)>7 else '')
    if not o or n['rev']>o['rev'] or (len(row)>6 and o['pct']<0): R[a]=n if not o else {**o,**n,'rev':max(n['rev'],o['rev'])}
TG=collections.defaultdict(set);PUB=collections.defaultdict(set)
for f in sorted(glob.glob(B+'steam2/*.json'))+sorted(glob.glob(B+'steam/*.json')):
    b=os.path.basename(f)[:-5]
    t=EN.get(int(b)) if b.isdigit() else {'Free':'Free to Play'}.get(b.replace('_',' '),b.replace('_',' '))
    for row in json.load(open(f)): merge(row);TG[t].add(row[0])
for f in sorted(glob.glob(B+'steam4/*.json')):
    b=os.path.basename(f)[:-5]
    for row in json.load(open(f)):
        merge(row)
        if b.startswith('tag_'): TG[EN[int(b[4:])]].add(row[0])
        elif b.startswith('pub_'): PUB[b[4:]].add(row[0])
S5={}   # Steam's own category filters: the truth for free / co-op / versus / VR (crawl5.py)
for f in sorted(glob.glob(B+'steam5/*.json')):
    rows=json.load(open(f));S5[os.path.basename(f)[:-5]]={r[0] for r in rows}
    for row in rows: merge(row)
# games no longer sold (gone.py)
import gone
GONE={};TW=gone.twins(R);TWIN=[]
import gone2;gone.HAND2=gone2.hand(set(TG)|set(EN.values()));GR=gone.rows(R)
for d in GR+gone.spy_rows(R,GR):
    if gone.twin(d,TW): TWIN.append(d['name']);continue
    a=d['a'];tg=[t for t,_ in d['tags']];GONE[a]=d
    R[a]=dict(name=d['name'],top=[ID[t] for t in tg if t in ID][:7],rev=d['rev'],rel=d['date'] or '',price=0 if ('Free to Play' in tg[:8] or gone.FREEN.search(d['name'])) and not gone.NOTFREE.search(d['name']) else 1,pct=-1 if not d.get('pos') else round(100*int(d['pos'].replace(',',''))/max(1,d['rev'])),op='')
    if d.get('pos') and d.get('tot'): R[a]['pct']=round(100*int(d['pos'].replace(',',''))/max(1,int(d['tot'].replace(',',''))))
    for t in tg: TG[t].add(a)
    for c in d['cats']:
        if c in gone.CAT: TG[gone.CAT[c]].add(a)
    if R[a]['price']==0: S5.setdefault('free',set()).add(a)
for a,g in R.items():
    for t in g['top']:
        if t in EN: TG[EN[t]].add(a)
BADNAME=re.compile(r'\b(demo|playtest|soundtrack|dedicated server|sdk|prologue)\b',re.I)
OKONE={771690,489080}|{a for a,g in R.items() if g['name'].lower().strip('®™ ') in ('hoplite','battleship','othello','vietcong','gamecraft','nyheim','endciv','rummikub','jaipur','onitama')}
def keep(a,g):
    n=g['name'];rv=g['rev']
    if not re.search('[A-Za-z0-9]',n): return False
    if re.search(r'\b(playtest|soundtrack|dedicated server|sdk)\b',n,re.I): return False
    if ID.get('Hentai') in g['top'] or ID.get('Software') in g['top'][:2] or ID.get('Utilities') in g['top'][:2]: return False
    if rv<10:
        d=rel(g['rel'])
        if not d or d>TODAY: return False
    w=re.sub(r'^the ','',re.sub(r'[^a-z0-9]+',' ',n.lower()).strip())
    if a in gone.FORCE or a in gone.HAND2 or a in OKONE: return True
    if ' ' not in w and (rv<10 or len(w)<=7 and rv<100): return False
    return True
G=[];ix={}
old=json.load(open(B+'g8.json'))
spy={g[3]:(g[4],g[5]) for g in old['g']}
force={g[3] for g in old['g'] if g[1]>=50}
for a,g in sorted(R.items(),key=lambda x:-x[1]['rev']):
    if keep(a,g): ix[a]=len(G);G.append(a)
# tag sets by index
T=collections.defaultdict(set)
for t,s in TG.items():
    for a in s:
        if a in ix: T[t].add(ix[a])
s5=lambda *k:{ix[a] for n in k for a in S5.get(n,()) if a in ix}
FREE=s5('free')                      # Steam's "Free to Play" price filter, so CS2 and Siege count although they sell an upgrade
T['Free']=set(FREE)
T['Co-op']|=s5('coop','onlinecoop','localcoop')
T['PvP']|=s5('pvp')
T['Split Screen']|=s5('split')
T['Local Multiplayer']|=s5('localmp','localcoop','split')
T['VR']|=s5('vr','vrs')
T['Massively Multiplayer']|=s5('mmo')
T['Multiplayer']|=s5('multi')
for l in open(B+'extra.txt'):
    p=l.split(None,1)
    if len(p)==2 and int(p[0]) in ix: T[p[1].strip()].add(ix[int(p[0])])
clean=lambda s:re.sub(r'\s+',' ',re.sub('[™®©]','',s).replace('’',"'")).strip().lower()
NM=[clean(R[a]['name']) for a in G]
KN={}   # tag -> games put there by hand
HITS=[]
NOTS=re.compile(r"escape from (?!tarkov)|doom (&|sweeper)|trials (of|on|surv)|the forest (quartet|of)|tales of (?!arise|berseria|vesperia|zestiria|symphonia|xillia|graces)|endless (?!legend|space|dungeon)|metro (?!2033|exodus|last|awak)|portal (of|dungeon|knights)|amnesia.*memories|minit$|uncharted (?!4|: leg)|heretic's fork|astro |quantum (con|pro)|hades' star|remnant rec|six days of|duke of|anno: mut|tools$|final hours|dirt clicker|fuel harvest|heroes of might.*|foundation: g|bridge constr|goat of|cult of the y|return to(?! mon| mor)|farm(er|ing)? (?!sim)|dragon's dogma 2 char|sniper dan|darkest hour: a|house of(?! the dead| da)|sonic pico")
BIG=[i for i in range(len(G)) if R[G[i]]['rev']>=300 and not NOTS.match(NM[i])]
for line in SER.split('\n'):
    rx,ts=line.rsplit('|',1);rx=re.sub('[™®]','',rx.replace("™? ?"," ?"))
    c=re.compile(rx if rx.endswith('$') else '(?:'+rx+r')(?!\w)');h=[i for i in BIG if c.search(NM[i])]
    HITS.append((rx,ts,h))
    for t in ts.split(','):
        t=t.strip()
        h2=h if t!='Free' else [i for i in h if i in FREE or R[G[i]]['price']==0]
        T[t]|=set(h2);KN.setdefault(t,set()).update(h2)
for _ in range(3):
    for a,bs in IMPLY.items():
        for b in bs: T[b]|=T.get(a,set())

Lg=lambda x:math.log10(max(x,0)+1)
def pop(i):
    r=Lg(R[G[i]]['rev']);o,c=spy.get(G[i],(0,-1))
    if o>0: r+=max(-.25,min(.25,.35*(Lg(o)-(r+1.75))))   # owners nudge a little
    if c>1000: r+=min(.2,.05*Lg(c))
    if FAME.match(NM[i]) and R[G[i]]['rev']>=5000: r+=.45   # names everybody says first, even if the Steam page is small
    return r
FAME=re.compile(r"(five nights at freddy's($|: sister|: security| 2$)|poppy playtime|bendy and the ink|hello neighbor$|little nightmares$|granny$|outlast$|slender|amnesia: the dark|undertale$|deltarune$|cuphead$|goat simulator$|totally accurate battle sim|slime rancher$|sonic mania|sonic frontiers|the sims|spore|plants vs. zombies game|geometry dash|among us|human fall flat|subnautica$|untitled goose|getting over it|raft$|astroneer$|minecraft|lego.? star wars.*skywalker|lego.? batman|lego.? marvel super heroes$|crash bandicoot|spyro|street fighter.? 6|mortal kombat|tekken 8|resident evil 4$|doom$|portal$|portal 2$|half-life$|bioshock|the stanley parable|papers, please|farming simulator 2|euro truck|planet zoo|planet coaster$|cities: skylines$|sid meier's civilization vi|age of empires ii|rollercoaster tycoon|tetris|pac-man|uno$|angry birds|skate\.?$|tony hawk|f1.? 2|ea sports fc|nba 2k2|wwe 2k2|rocket league|fall guys|garry's mod|brawlhalla|hearthstone|slay the spire$|balatro$|vampire survivors$|the binding of isaac)")
POP=[pop(i) for i in range(len(G))]
TOP=[{EN.get(t) for t in R[a]['top']} for a in G]
def rele(i,t): return t in ('Free','Co-op') or t in TOP[i] or i in KN.get(t,())
from deny import DENY,DROP
from special import PUBN,PUBX,YEARS,WORDS9
def low(i): return NM[i]
for t,pre in DENY.items():
    pre=tuple(pre)
    T[t]={i for i in T[t] if not NM[i].startswith(pre)}
# written-down answers (know*.txt, kno.py)
import kno
KRES,KNZ=kno.make(NM,POP);KMISS=set();NOI=[];KIN=collections.defaultdict(set)
for t,q in kno.load():
    i,k=KRES(q)
    if i is None: KMISS.add(q);continue
    if k in 'sw' and (q in kno.REJ or R[G[i]]['rev']<250): KMISS.add(q);continue
    KIN[t].add(i)
SAME=collections.defaultdict(set)
for i,n in enumerate(KNZ): SAME[n].add(i)
for t,x in KIN.items():
    x|={j for i in x for j in SAME[KNZ[i]]};T[t]|=x;KN.setdefault(t,set()).update(x)
# lenient layer: accepted as an answer, never a common answer or a gem
LEN=collections.defaultdict(set)
SNAP={t:set(x) for t,x in T.items()}
ALLG=set(range(len(G)))
for t,rs in RULE.items():
    new=set()
    for yes,no,rv,pct in rs:
        c=set.intersection(*[SNAP.get(x,set()) for x in yes]) if yes else set(ALLG)
        for x in no: c-=SNAP.get(x,set())
        if rv or pct: c={i for i in c if R[G[i]]['rev']>=rv and R[G[i]]['pct']>=pct}
        new|=c
    LEN[t]|=new-SNAP.get(t,set())
for t,pre in DENY.items():
    pre=tuple(pre);LEN[t]={i for i in LEN[t] if not NM[i].startswith(pre)}
for t,pre in SOFTD.items():
    c=re.compile('|'.join(re.escape(x) for x in pre));LEN[t]|={i for i in BIG if c.match(NM[i])}-T[t]
# the store page itself talks about it (desc.py)
STRICT={'Building','Exploration','Difficult','Hunting','Job Simulator','Mystery','Survival','War','Magic','Management','Space','Sailing','Time'}
DS=json.load(open(B+'desc.json'));OKT=set(TAGS)|{x for c in COMBO for x in c.split(' + ')}
for t,x in DS.items():
    if t in OKT: LEN[t]|={ix[a] for a,n in x if a in ix and n>=(4 if t in STRICT else 2)}-T[t]
for t,x in LEN.items(): T[t]|=x
def soft(i,p): return any(i in LEN.get(t,()) for t in p.split(' + '))
# special prompts
for k,n in PUBN.items(): T['pub:'+n]={ix[a] for a in PUB[k] if a in ix}
for n,rx in PUBX.items():
    c=re.compile(rx+r'(?!\w)');T['pub:'+n]|={i for i in range(len(G)) if R[G[i]]['rev']>=100 and c.match(NM[i])}
YR=[rel(R[a]['rel']) for a in G]
for y in YEARS: T['y:%d'%y]={i for i,d in enumerate(YR) if d and d.year==y and d<=TODAY}
T['q:old']={i for i,d in enumerate(YR) if d and d.year<2010}
pc=lambda i:R[G[i]]['pct']
T['q:love']={i for i in range(len(G)) if pc(i)>=95 and R[G[i]]['rev']>=50}
T['q:hate']={i for i in range(len(G)) if 0<=pc(i)<45 and R[G[i]]['rev']>=10}
T['q:mixed']={i for i in range(len(G)) if 40<=pc(i)<70 and R[G[i]]['rev']>=10}
def usd(i):
    g=R[G[i]];m=re.search(r'\$([\d.]+)',g['op'] or '')
    return float(m.group(1)) if m else g['price']/100
T['q:dear']={i for i in range(len(G)) if usd(i)>=59.99}
for w in WORDS9: T['w:'+w]={i for i,n in enumerate(NM) if w in n}
for c in COMBO:
    a,b=c.split(' + ');T[c]=T[a]&T[b]
P=[t for t in TAGS if t not in DROP]+[k for k in T if k[:4]=='pub:' or k[:2] in('y:','q:','w:')]+list(COMBO)
def isrel(i,p):
    if ':' in p[:4]: return True
    return all(rele(i,t) for t in p.split(' + '))
VIBE={'Funny','Cute','Relaxing','Difficult','PvP','Story Rich','Great Soundtrack','Retro','Physics','Fast-Paced','Choices Matter','Multiple Endings','Character Customization','Exploration'}
def order(p):
    parts=p.split(' + ')
    def sc(i): return POP[i]-sum(.5 for t in parts if ':' not in t[:4] and not rele(i,t))*(1 if len(parts)==1 else .6)-(.6 if soft(i,p) else 0)
    return sorted(T[p],key=lambda i:-sc(i))
def cands(p,o,k=8):
    n=len(o);base=o[72:] if n>400 else o[32:]
    def ok(i,lo=500,hi=9000,q=84): r=R[G[i]];return lo<=r['rev']<=hi and r['pct']>=q and isrel(i,p) and re.search('[a-z]{3}',NM[i])
    for lo,hi,q in ((700,7000,90),(500,9000,84),(500,20000,75),(500,60000,60),(500,10**9,0)):
        c=[i for i in base if (R[G[i]]['pct']>=q and lo<=R[G[i]]['rev']<=hi and isrel(i,p) and re.search('[a-z]{3}',NM[i]))]
        if len(c)>=k: break
    if len(c)<2: c=[i for i in o[12:] if R[G[i]]['rev']>=500]
    if len(c)<2: c=c+[i for i in o[12:] if i not in c]
    return c
