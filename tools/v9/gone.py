# Games Steam no longer sells (Rocket League, Fall Guys, old FIFA/NBA/F1...): read from their still-open store pages, merged into the library.
import json,os,re
P='/tmp/build/pages/'
SOFT={'Utilities','Software','Design & Illustration','Animation & Modeling','Video Production','Audio Production','Game Development','Photo Editing','Software Training','Web Publishing','Benchmark','Documentary','Hentai','Movie','Accounting'}
BAD=re.compile(r'\b(demo|playtest|soundtrack|dedicated server|sdk|prologue|beta|test|teaser|artbook|benchmark|editor(?!.s)|trailer(?! park)|steamvr|wallpaper|server|toolkit|overlay|driver (booster|fusion|for)|driver4vr|launcher|rpg maker|gamemaker|season \d|episode [2-9]|dlc|pack|upgrade)\b|easy™ esports|esea|facerig|godot|borderless gaming|cpucores|soundpad|3dmark',re.I)
FREEN=re.compile(r'rocket league|fall guys|rec room|z1 battle|multiversus|realm royale|robocraft|dirty bomb|warface|ring of elysium|deceit$|rogue company|supervive|gundam evolution|krunker|spellbreak|bloodhunt|spectre divide|the cycle: f|heroes & gen|evolve stage|crucible|radical heights|islands of nyne|magic duels|tribes: ascend|marvel heroes|rocket arena|bless online|tera|elder scrolls.*legends|just survive|battleborn$|knockout city|call of duty.*warzone',re.I)
CAT={9:'Co-op',38:'Co-op',39:'Co-op',48:'Co-op',24:'Split Screen',37:'Local Multiplayer',49:'PvP',36:'PvP',47:'PvP',20:'Massively Multiplayer',1:'Multiplayer',53:'VR',54:'VR',31:'VR'}
def load(a):
    f=f'{P}{a}.json'
    if not os.path.exists(f): return None
    try: d=json.load(open(f))
    except Exception: return None
    return None if 'none' in d else d
def norm(s): return re.sub(r'[^a-z0-9]+',' ',s.lower().replace('™','').replace('®','').replace("'",'').replace('’','')).split()
FORCE=[1536610,109700,401910,327140,565180,2010000,4997370] # small but well-known names that the crawl left out
def rows(R):
    known={}
    for a,g in R.items():
        if g['rev']>=40:
            d=load(a)
            if d and d.get('rev'): known.setdefault((norm(d['name']) or [''])[0],[]).append((d['rev'],norm(d['name'])))
    seen=set();out=[]
    ids=sorted({int(x) for x in open('/tmp/build/ids3.txt').read().split()}-set(R))
    ids+=[a for a in FORCE if a not in R];L=[d for d in map(load,ids) if d and ((d.get('rev') or 0)>=20 or d['a'] in FORCE)]
    for d in sorted(L,key=lambda d:-d['rev']):
        w=norm(d['name']);t=[x for x,_ in d['tags']]
        if not w or d['a'] not in FORCE and (BAD.search(d['name']) or SOFT&set(t[:6])): continue
        if any(abs(r-d['rev'])<=max(3,.004*d['rev']) and (n[:3]==w[:3] or n==w) for r,n in known.get(w[0],())): continue   # the page is an old id of a game we have
        if any(n==w for r,n in known.get(w[0],())): continue
        known.setdefault(w[0],[]).append((d['rev'],w))
        d['name']=re.sub(r'\s*\((Legacy|Old ver\.?)\)$','',d['name'])
        out.append(d)
    return out
# pages that are gone completely: SteamSpy still has votes and tags (spyd.json); a few without data are written by hand
HAND={42640:('Blur',3400,'Racing,Action,Combat Racing,Vehicular Combat,Multiplayer,Arcade,Driving,Automobile Sim,Sports,Local Multiplayer,Split Screen'),
44320:('DiRT 3',9500,'Racing,Driving,Offroad,Automobile Sim,Multiplayer,Sports,Split Screen,Local Multiplayer,Simulation'),
1002300:('Fear & Hunger',12500,'Horror,Psychological Horror,Dark Fantasy,RPG,JRPG,Dungeon Crawler,Difficult,Gore,Survival Horror,Pixel Graphics,Turn-Based,Survival,Choices Matter,Multiple Endings,Fantasy,Lovecraftian,Dark'),
2171440:('Fear & Hunger 2: Termina',7500,'Horror,Psychological Horror,Dark Fantasy,RPG,JRPG,Difficult,Gore,Survival Horror,Pixel Graphics,Turn-Based,Survival,Choices Matter,Multiple Endings,World War II,Lovecraftian'),
24820:('The Godfather',300,'Action,Crime,Open World,Third-Person Shooter,Driving,Mafia'),
12800:('FUEL',900,'Racing,Open World,Offroad,Driving,Post-apocalyptic,Motorbike,Multiplayer'),
7900:('The Movies',400,'Simulation,Management,Strategy'),
219600:('NBA 2K13',700,'Sports,Basketball,Simulation,Multiplayer'),255480:('NBA 2K14',1500,'Sports,Basketball,Simulation,Multiplayer'),282350:('NBA 2K15',2300,'Sports,Basketball,Simulation,Multiplayer'),201020:('NBA 2K12',300,'Sports,Basketball,Simulation,Multiplayer'),65950:('NBA 2K11',250,'Sports,Basketball,Simulation,Multiplayer'),40920:('NBA 2K10',150,'Sports,Basketball,Simulation,Multiplayer'),
1301210:('Knockout City',9000,'Free to Play,Sports,Action,Multiplayer,PvP,Team-Based,Third Person,Competitive,Co-op,Funny,Party Game'),
2165690:('NFL Pro Era',500,'Sports,VR,Football (American),Simulation'),263440:('The Stomping Land',3500,'Dinosaurs,Survival,Multiplayer,Open World,Early Access,Action,Crafting,Hunting,PvP')}
HAND2={}
def norm2(s): return norm(re.sub(r"(?i)^(tom clancys|tom clancy's|sid meier's)\s+",'',s))
def spy_rows(R,G):
    S=json.load(open('/tmp/build/spyd.json'));out=[];have={' '.join(norm(g['name'])) for a,g in R.items() if g['rev']>=10}|{' '.join(norm(d['name'])) for d in G}
    ref={int(a):(x['name'],(x['positive'] or 0)+(x['negative'] or 0),list(x['tags'] or {}),x['positive'] or 0) for a,x in S.items() if x.get('name')}
    for a,(n,r,t) in {**HAND,**HAND2}.items():
        if a not in ref or ref[a][1]<50 or len(ref[a][2])<5: ref[a]=(n,r,t.split(','),int(r*.8))
        else: ref[a]=(n,)+ref[a][1:]
    for a,(n,r,t,p) in sorted(ref.items(),key=lambda x:-x[1][1]):
        k=' '.join(norm(n))
        if a in R or r<20 or not t or k in have or BAD.search(n) or SOFT&set(t[:6]) or 'remove this' in n or a==389300: continue
        have.add(k);out.append(dict(a=a,name=n,rev=int(r*1.35) if a not in HAND and a not in HAND2 else r,tags=[(x,0) for x in t],cats=[],date='',pos=str(p),tot=str(r)))
    return out
NOTFREE=re.compile(r'nba 2k|^f1|fifa|football manager|e?football pes|wwe 2k|madden|friday the 13th: the game|battlefield|call of duty|the culling|half-life 2: lost|dead or alive 6',re.I)
import sys
sys.path.insert(0,'/tmp/build/v9')
EDW=set("definitive complete edition editions remastered enhanced deluxe goty game of the year classic retired hd director directors cut remake ultimate ultra special legacy evolved collection premium gold remaster steam digital anniversary spacer spacers s choice prepare to die light echoes elusive age 2007 2009 2010 2011 1999 old ver version original featuring pga tour maximum relaunched redux".split())
def twin(d,names):
    if d['a'] in HAND2: return False   # written by hand after checking the library
    b=' '.join(w for w in norm(d['name']) if w not in EDW) or ' '.join(norm(d['name']))
    return b in names
def twins(R): return {' '.join(w for w in norm(g['name']) if w not in EDW):a for a,g in sorted(R.items(),key=lambda x:x[1]['rev']) if g['rev']>=500}
