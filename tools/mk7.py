# Gemillion data builder v6: the 25 hand-written categories + ~250 more Steam tags + tag pairs = 500 prompts.
import json,glob,math,statistics as st,collections,re,sys,os,itertools
_a=sys.argv;sys.argv=['x'];exec(open('/tmp/build/mk4.py').read().split('def owners')[0].split('FORCE=collections')[0])  # EXC
sys.argv=_a
MINREV=int(os.environ.get('MINREV','10'));NPROMPT=500
import datetime
TODAY=datetime.date.today()
def released(r):
    for f in ('%b %d, %Y','%d %b, %Y','%b %Y','%Y'):
        try: return datetime.datetime.strptime(r.strip(),f).date()<=TODAY
        except Exception: pass
    return False
OLD={'Metroidvania':1628,'Open World':1695,'Souls-like':29482,'Horror':1667,'Survival':1662,'Puzzle':1664,'Racing':699,'City Builder':4328,'Sandbox':3810,'Space':1755,'Farming Sim':87918,'Card Game':1666,'FPS':1663,'Zombies':1659,'Roguelike':1716,'Roguelite':3959,'Platformer':1625,'Stealth':1687,'Cyberpunk':4115,'Post-apocalyptic':3835,'Turn-Based Strategy':1741,'Medieval':4172,'Pirates':1681,'Dinosaurs':5160,'Free':113}
LANGS={'tr':'turkish','fr':'french','es':'spanish','de':'german','pt':'brazilian','it':'italian','pl':'polish','ru':'russian','ja':'japanese','zh':'schinese','ko':'koreana'}
EN={t['tagid']:t['name'].strip() for t in json.load(open('/tmp/build/tags/english.json'))}
LOC={l:{t['tagid']:t['name'].strip() for t in json.load(open(f'/tmp/build/tags/{f}.json'))} for l,f in LANGS.items()}
def owners(s):
    try: a,b=[int(x.replace(',','')) for x in s.split('..')];return (a+b)//2
    except: return 0
SPY={}
for f in glob.glob('/tmp/build/apps/*.json'):
    d=json.load(open(f))
    if d.get('appid') and d.get('owners') and (d.get('positive') or 0)>0: SPY[int(d['appid'])]=(owners(d['owners']),int(d.get('ccu') or 0))
G=[];idx={};T=collections.defaultdict(list)
def add(aid,name,rev,price):
    if aid in idx: return idx[aid]
    if not re.search('[A-Za-z0-9]',name): return None
    w=re.sub(r'^the ','',re.sub(r'[^a-z0-9]+',' ',name.lower()).strip())
    if ' ' not in w and len(w)<=7 and rev<500: return None
    if ' ' not in w and rev<10: return None  # one-word names with under 10 reviews are too easy to hit by guessing
    o,c=SPY.get(aid,(0,-1))
    idx[aid]=len(G);G.append([name,rev,1 if price==0 else 0,aid,o,c]);return idx[aid]
def load(t,fn):
    for aid,name,tags,rev,rel,price in json.load(open(fn)):
        if rev<MINREV: continue
        if rev<10 and not released(rel): continue  # under 10 reviews Steam shows none; keep only games already out
        if t=='Free' and price!=0: continue
        if name.lower() in EXC.get(t,()): continue
        i=add(aid,name,rev,price)
        if i is not None: T[t].append(i)
for t,tid in OLD.items():
    fn=f'/tmp/build/steam2/{tid}.json'
    load(t,fn if os.path.exists(fn) else f'/tmp/build/steam/{t.replace(" ","_")}.json')
NEW=[]
for fn in sorted(glob.glob('/tmp/build/steam2/*.json')):
    tid=int(os.path.basename(fn)[:-5]);t=EN.get(tid)
    if not t or t in OLD or tid in OLD.values(): continue
    load(t,fn);NEW.append(t)
FORCE=collections.defaultdict(set)
for line in open('/tmp/build/extra.txt'):
    p=line.split(None,1)
    if len(p)==2: FORCE[int(p[0])].add(p[1].strip())
for aid,ts in FORCE.items():
    if aid in idx:
        for t in ts:
            if t in OLD: T[t].append(idx[aid])
seen={g[0].lower():k for k,g in enumerate(G)}
for n,ts in [("Cyberpunk 2077",["Open World","FPS","Cyberpunk"]),("Team Fortress 2",["FPS","Free"]),("Counter-Strike 2",["FPS","Free"]),("PUBG: BATTLEGROUNDS",["Survival","Free"]),("Dota 2",["Free"]),("Destiny 2",["FPS","Free"])]:
    if n.lower() in seen:
        for t in ts: T[t].append(seen[n.lower()])
T={t:sorted(set(v)) for t,v in T.items()}
# prompts: hand-written 25, then single tags with 40+ games, then pairs
P=[t for t in OLD if len(T.get(t,[]))>=20]
singles=[t for t in NEW if len(T[t])>=40]
singles.sort(key=lambda t:-len(T[t]))
P+=singles
S={t:set(T[t]) for t in P if t!='Free'}
need=NPROMPT-len(P);pairs=[];use=collections.Counter()
big=[t for t in S if len(S[t])>=150]
cand=[]
for a,b in itertools.combinations(big,2):
    n=len(S[a]&S[b])
    if n<60: continue
    if n/min(len(S[a]),len(S[b]))>0.45: continue  # nearly the same tag: not a real pair
    wa={w for w in re.findall(r'[a-z]{4,}',a.lower())};wb={w for w in re.findall(r'[a-z]{4,}',b.lower())}
    if {w[:5] for w in wa}&{w[:5] for w in wb} or any(w.rstrip('s') in b.lower() for w in wa) or any(w.rstrip('s') in a.lower() for w in wb): continue  # "Management + Resource Management"
    if {a,b}&{'Cats','Dogs','Birds','Foxes','Horses'} and {a,b}&{'Animals'}: continue
    cand.append((n,a,b))
cand.sort(reverse=True)
# spread pairs over many tags: each tag in at most 4 pairs, taking from the bigger overlaps down
for n,a,b in cand:
    if len(pairs)>=need: break
    if use[a]>=4 or use[b]>=4: continue
    pairs.append(a+' + '+b);use[a]+=1;use[b]+=1
P+=pairs
if os.environ.get('FREEZE'):
    P=json.load(open(os.environ['FREEZE']))['p'];pairs=[p for p in P if ' + ' in p];singles=[p for p in P if ' + ' not in p and p not in OLD]  # keep the live prompt list so the daily deck doesn't change
Lg=lambda x:math.log10(max(x,0)+1)
R=[Lg(g[1]) for g in G];have=[k for k,g in enumerate(G) if g[4]>0]
O=[Lg(G[k][4]) for k in have];C=[Lg(G[k][5]) for k in have]
mo,so,mc,sc=st.mean(O),st.pstdev(O),st.mean(C),st.pstdev(C)
Rh=[R[k] for k in have];mrh,srh=st.mean(Rh),st.pstdev(Rh)
for k,g in enumerate(G):
    zr=(R[k]-mrh)/srh
    g.append(round(0.4*zr+0.4*(Lg(g[4])-mo)/so+0.2*(Lg(g[5])-mc)/sc if g[4]>0 else zr,3))
used=set(P)|{x for p in pairs for x in p.split(' + ')}
Tout={t:(lambda v:[v[0]]+[v[i]-v[i-1] for i in range(1,len(v))])(T[t]) for t in used if t in T}  # delta-coded
NAMES={t:{l:LOC[l].get(tid,t) for l in LANGS} for tid,t in EN.items() if t in used}
out=sys.argv[1] if len(sys.argv)>1 else '/tmp/build/games6.json'
json.dump({'g':G,'d':Tout,'p':P,'n':NAMES},open(out,'w'),separators=(',',':'),ensure_ascii=False)
print('games',len(G),'prompts',len(P),'(old',len(OLD),'singles',len(singles),'pairs',len(pairs),') size',os.path.getsize(out)//1024,'KB')
print('pairs sample',pairs[:15],pairs[-10:])
