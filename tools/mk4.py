import json,glob,math,statistics as st,collections,sys
TAGS=["Open World","Souls-like","Horror","Survival","Puzzle","Racing","City Builder","Metroidvania","Sandbox","Space","Farming Sim","Card Game","FPS","Zombies","Roguelike","Roguelite","Platformer","Stealth","Cyberpunk","Post-apocalyptic","Turn-Based Strategy","Medieval","Pirates","Dinosaurs"]
AL={'Roguelike':{'Roguelike','Rogue-like'},'Roguelite':{'Roguelite','Rogue-lite'}}
SOFT={'Utilities','Software','Design & Illustration','Animation & Modeling','Audio Production','Video Production','Game Development','Photo Editing','Web Publishing','Software Training','Accounting','Education'}
TOPN=int(sys.argv[1]) if len(sys.argv)>1 else 7; FRAC=float(sys.argv[2]) if len(sys.argv)>2 else 0.3
# reviewer-flagged wrong entries (category -> names)
EXC={'Open World':['Assetto Corsa','ROB RUN'],
'Souls-like':["Ghost of Tsushima DIRECTOR'S CUT",'Kena: Bridge of Spirits','Path of Exile 2','Psycho Bathroom','Jacob The Farmer','Don Memo','BOM BOM BOMBIAN'],
'Horror':['Getting Over It with Bennett Foddy','Gorilla Tag'],
'Survival':['Stumble Guys','Brotato'],
'Puzzle':['Hitman: Blood Money','Learn to Fly 3','Darksiders II Deathinitive Edition','Darksiders Warmastered Edition'],
'Racing':['Grand Theft Auto V Enhanced','Stumble Guys','Transformice','Car Mechanic Simulator 2021','Car Mechanic Simulator 2018','Car Mechanic Simulator 2015','Arithmetic Arena','Warstride Challenges','Kitten Burst',"Let's Ride! Silver Buckle Stables"],
'City Builder':['Age of Empires II: Definitive Edition','Age of Empires II (Retired)','Age of Empires IV','ZeroSpace','Dungeon Alchemist','Railroad Ink Challenge','Zombies Idle Defense Tycoon'],
'Space':['AdVenture Capitalist','Spaceship - Visual Effect Graph Demo','Samorost 1'],
'Farming Sim':['My Singing Monsters','Crypto Mining Simulator'],
'Card Game':['Tower Of Wishes: Match 3 Puzzle','Christmas TCG Tidy Up Together','Christmas VHS Store Tidy Up','Cozy Chess'],
'FPS':['Crosshair X','World of Tanks Blitz'],
'Zombies':['Half-Life: Blue Shift'],'Platformer':['Awesomenauts'],'Post-apocalyptic':['BlazBlue Entropy Effect'],
'Turn-Based Strategy':['WARNO','Persona 3 Reload','Metaphor: ReFantazio','Dorfromantik','Sky Realm Idle'],
'Medieval':["Pedro's Adventures in Spanish",'Ember Knight Solitaire','Shop Titans'],
'Free':['Blender','Source Filmmaker','Path of Exile 2']}
EXC={k:{n.lower() for n in v} for k,v in EXC.items()}
FORCE=collections.defaultdict(set)
for line in open('/tmp/build/extra.txt'):
    p=line.split(None,1)
    if len(p)==2: FORCE[int(p[0])].add(p[1].strip())
FORCE[1085660].add('Free');FORCE[730].add('Free');FORCE[578080].add('Free')
FN={'ENDLESS™ Space 2':{'Space','Turn-Based Strategy'},'ENDLESS Space 2':{'Space','Turn-Based Strategy'},'Rogue Legacy':{'Roguelite'},'Dead by Daylight':{'Survival'}}
def owners(s):
    try: a,b=[int(x.replace(',','')) for x in s.split('..')];return (a+b)//2
    except: return 0
G=[];T={t:[] for t in TAGS};T['Free']=[];seen=set();dropped=[]
for f in sorted(glob.glob('/tmp/build/apps/*.json')):
    d=json.load(open(f))
    if not d.get('name') or not isinstance(d.get('tags'),dict) or not d['tags']: continue
    srt=sorted(d['tags'].items(),key=lambda x:-x[1]);top10=[k for k,_ in srt[:10]]
    if SOFT & set(top10[:5]) and d['name']!='Tiny Glade': dropped.append(d['name']);continue
    mx=srt[0][1] or 1
    strong={k for k,v in srt[:TOPN] if v>=FRAC*mx}
    rev=(d.get('positive') or 0)+(d.get('negative') or 0)
    name='Counter-Strike 2' if d['appid']==730 else d['name']
    if name.lower() in seen or not __import__('re').search('[A-Za-z0-9]',name): continue
    free=str(d.get('price'))=='0' and str(d.get('initialprice'))=='0'
    i=len(G);G.append([name,rev,1 if free else 0,d['appid'],owners(d.get('owners','')),int(d.get('ccu') or 0)]);seen.add(name.lower())
    forced=FORCE.get(d['appid'],set())|FN.get(name,set())
    for t in TAGS:
        if name.lower() in EXC.get(t,()): continue
        if (AL.get(t,{t}) & strong) or t in forced: T[t].append(i)
    if (free and name.lower() not in EXC['Free'] and rev>=200) or 'Free' in forced: T['Free'].append(i)
sup=[("Cyberpunk 2077",800000,["Open World","FPS","Cyberpunk"]),("Grand Theft Auto V Legacy",1700000,["Open World"]),("Hogwarts Legacy",300000,["Open World"]),("Valheim",450000,["Open World","Survival","Sandbox"]),("Lethal Company",450000,["Horror"]),("Phasmophobia",600000,["Horror"]),("Dead by Daylight",700000,["Horror"]),("Garry's Mod",1000000,["Sandbox"]),("Portal 2",400000,["Puzzle"]),("Forza Horizon 5",250000,["Racing","Open World"]),("Cities: Skylines",250000,["City Builder"]),("Balatro",100000,["Card Game","Roguelike"]),("Slay the Spire",150000,["Card Game","Roguelike"]),("Sekiro: Shadows Die Twice",250000,["Souls-like"]),("Team Fortress 2",1000000,["FPS"])]
# games too new for SteamSpy's tags: data taken from their Steam page
NEW=[("Windrose",35000,0,3041230,1000000,1053,["Open World","Survival","Pirates","Sandbox"])]
for n,r,fr,aid,ow,cc,ts in NEW:
    if n.lower() in seen: continue
    i=len(G);G.append([n,r,fr,aid,ow,cc]);seen.add(n.lower())
    for t in ts: T[t].append(i)
for n,r,ts in sup:
    if n.lower() in seen:
        i=[k for k,g in enumerate(G) if g[0].lower()==n.lower()][0]
        for t in ts:
            if i not in T[t]: T[t].append(i)
        continue
    i=len(G);G.append([n,r,1 if n=="Team Fortress 2" else 0,0,r*30,r//50])
    for t in ts: T[t].append(i)
L=lambda x:math.log10(x+1)
cols=[[L(g[1]) for g in G],[L(g[4]) for g in G],[L(g[5]) for g in G]]
ms=[(st.mean(c),st.pstdev(c)) for c in cols]
for k,g in enumerate(G):
    z=[(cols[j][k]-ms[j][0])/ms[j][1] for j in range(3)]
    g.append(round(0.4*z[0]+0.4*z[1]+0.2*z[2],3))
out=sys.argv[3] if len(sys.argv)>3 else '/tmp/build/games_new.json'
json.dump({'g':G,'t':T},open(out,'w'),separators=(',',':'),ensure_ascii=False)
print('games',len(G),'dropped software',len(dropped),dropped[:15])
print({t:len(v) for t,v in T.items()})
