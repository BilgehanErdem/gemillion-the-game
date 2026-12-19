import json,glob,math,statistics as st,collections,re,sys,os
_a=sys.argv;sys.argv=['x'];exec(open('/tmp/build/mk4.py').read().split('def owners')[0].split('FORCE=collections')[0])  # TAGS, AL, EXC
sys.argv=_a
MINREV=int(sys.argv[1]) if len(sys.argv)>1 else 10
TID={'Metroidvania':1628,'Open World':1695,'Souls-like':29482,'Horror':1667,'Survival':1662,'Puzzle':1664,'Racing':699,'City Builder':4328,'Sandbox':3810,'Space':1755,'Farming Sim':87918,'Card Game':1666,'FPS':1663,'Zombies':1659,'Roguelike':1716,'Roguelite':3959,'Platformer':1625,'Stealth':1687,'Cyberpunk':4115,'Post-apocalyptic':3835,'Turn-Based Strategy':1741,'Medieval':4172,'Pirates':1681,'Dinosaurs':5160,'Free':113}
def owners(s):
    try: a,b=[int(x.replace(',','')) for x in s.split('..')];return (a+b)//2
    except: return 0
SPY={}
for f in glob.glob('/tmp/build/apps/*.json'):
    d=json.load(open(f))
    if d.get('appid') and d.get('owners') and (d.get('positive') or 0)>0: SPY[int(d['appid'])]=(owners(d['owners']),int(d.get('ccu') or 0))
G=[];idx={};T={t:[] for t in TID}
def add(aid,name,rev,price):
    if aid in idx: return idx[aid]
    if not re.search('[A-Za-z0-9]',name): return None
    w=re.sub(r'^the ','',re.sub(r'[^a-z0-9]+',' ',name.lower()).strip())
    if ' ' not in w and len(w)<=7 and rev<500: return None  # one short word ("Ghost", "Fire") is too easy to guess blindly
    o,c=SPY.get(aid,(0,-1))
    idx[aid]=len(G);G.append([name,rev,1 if price==0 else 0,aid,o,c]);return idx[aid]
FORCE=collections.defaultdict(set)
for line in open('/tmp/build/extra.txt'):
    p=line.split(None,1)
    if len(p)==2: FORCE[int(p[0])].add(p[1].strip())
for t,tid in TID.items():
    fn=f'/tmp/build/steam/{t.replace(" ","_")}.json'
    if not os.path.exists(fn): print('MISSING',t);continue
    for aid,name,tags,rev,rel,price in json.load(open(fn)):
        if rev<MINREV: continue
        if t=='Free' and price!=0: continue
        if name.lower() in EXC.get(t,()): continue
        i=add(aid,name,rev,price)
        if i is not None and i not in T[t]: T[t].append(i)
# forced memberships (e.g. XCOM 2 in Turn-Based Strategy) when the game is known
for aid,ts in FORCE.items():
    if aid in idx:
        for t in ts:
            if t in T and idx[aid] not in T[t]: T[t].append(idx[aid])
seen={g[0].lower():k for k,g in enumerate(G)}
sup=[("Cyberpunk 2077",["Open World","FPS","Cyberpunk"]),("Team Fortress 2",["FPS","Free"]),("Counter-Strike 2",["FPS","Free"]),("PUBG: BATTLEGROUNDS",["Survival","Free"]),("Dota 2",["Free"]),("Destiny 2",["FPS","Free"])]
for n,ts in sup:
    if n.lower() in seen:
        for t in ts:
            if seen[n.lower()] not in T[t]: T[t].append(seen[n.lower()])
    else: print('sup missing',n)
# rarity: Steam reviews; where SteamSpy has data, mix in owners and players right now
Lg=lambda x:math.log10(max(x,0)+1)
R=[Lg(g[1]) for g in G];mr,sr=st.mean(R),st.pstdev(R)
have=[k for k,g in enumerate(G) if g[4]>0]
O=[Lg(G[k][4]) for k in have];C=[Lg(G[k][5]) for k in have]
mo,so,mc,sc=st.mean(O),st.pstdev(O),st.mean(C),st.pstdev(C)
# compare on the same scale: z of reviews within the SteamSpy subset
Rh=[R[k] for k in have];mrh,srh=st.mean(Rh),st.pstdev(Rh)
for k,g in enumerate(G):
    zr=(R[k]-mrh)/srh
    if g[4]>0: z=0.4*zr+0.4*(Lg(g[4])-mo)/so+0.2*(Lg(g[5])-mc)/sc
    else: z=zr
    g.append(round(z,3))
out=sys.argv[2] if len(sys.argv)>2 else '/tmp/build/games5.json'
json.dump({'g':G,'t':T},open(out,'w'),separators=(',',':'),ensure_ascii=False)
print('games',len(G),'with spy',len(have),'size',os.path.getsize(out)//1024,'KB')
print({t:len(v) for t,v in T.items()})
