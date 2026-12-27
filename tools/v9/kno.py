# Turns the written-down answers (know*.txt) into theme memberships; every line there was written from knowledge, not from Steam's tags.
import re,glob
from collections import defaultdict
nz=lambda s:re.sub(r'[^a-z0-9+]+',' ',s.lower().replace('&',' and ').replace("'",'').replace('’','').replace('™','').replace('®','').replace(',','')).strip()
RO={'ii':'2','iii':'3','iv':'4','v':'5','vi':'6','vii':'7','viii':'8','ix':'9','xi':'11','xii':'12','xiii':'13','xiv':'14','xv':'15','xvi':'16'}
def join1(s): # s t a l k e r -> stalker
    return re.sub(r'\b(?:[a-z] ){2,}[a-z]\b',lambda m:m.group(0).replace(' ',''),s)
rz=lambda s:' '.join(RO.get(w,w) if k else w for k,w in enumerate(re.sub(r'\b(the|a|an|of|and|sid meiers|tom clancys|marvels|disney|a total war saga|total war saga)\b',' ',join1(nz(s))).split()))
AL={'neurodeck':'neurodeck : psychological deckbuilder','cursor blade':'cursorblade','deathtrack':'death track: resurrection','deathtrack resurrection':'death track: resurrection','depth hunter 2':'depth hunter 2: deep dive','nethergate':'nethergate: resurrection','the ship':'the ship: murder party','ready player':'ready player one: oasis beta','warbirds':'warbirds 2026','resident evil hd remaster':'resident evil','hanako':'hanako: honor & blade','zork':'zork anthology','laser chess':'laser chess (prologue)','kingpin':'kingpin — life of crime','castle doombad':'castle doombad classic','grand theft auto the trilogy':'grand theft auto: san andreas – the definitive edition','688(i)':'688(i) hunter/killer','chess 2':'chess 2: the sequel','tortuga':"tortuga - a pirate's tale",'siege':"tom clancy's rainbow six siege",'r6':"tom clancy's rainbow six siege",'csgo':'counter-strike 2','cs2':'counter-strike 2','counter-strike global offensive':'counter-strike 2','global offensive':'counter-strike 2','tf2':'team fortress 2','fnaf':"five nights at freddy's",'gmod':"garry's mod",'eso':'the elder scrolls online','swtor':'star wars the old republic','repo':'r.e.p.o.','overwatch 2':'overwatch','gta v':'grand theft auto v enhanced','gta 4':'grand theft auto iv the complete edition','gta iv':'grand theft auto iv the complete edition','gta san andreas':'grand theft auto san andreas – the definitive edition','gta vice city':'grand theft auto vice city – the definitive edition','gta 3':'grand theft auto iii – the definitive edition','god of war ragnarok':'god of war ragnarök','rdr2':'red dead redemption 2','ffxiv':'final fantasy xiv online','tmnt':"teenage mutant ninja turtles: shredder's revenge",'tmnt shredder\'s revenge':"teenage mutant ninja turtles: shredder's revenge",'ruse':'r.u.s.e.','high fleet':'highfleet','tabg':'totally accurate battlegrounds','halo mcc':'halo: the master chief collection','halo combat evolved':'halo: the master chief collection','halo':'halo: the master chief collection','sevii':'x','warzone':'call of duty','call of duty warzone':'call of duty','fear':'f.e.a.r.','world war 3':'world war 3','uncharted':'uncharted: legacy of thieves collection','silent hunter iv':'silent hunter®: wolves of the pacific','risk':'risk: global domination','little big adventure':"little big adventure – twinsen’s quest",'the hunter call of the wild':'thehunter: call of the wild','hunter call of the wild':'thehunter: call of the wild'}
ED=set('definitive complete edition remastered enhanced deluxe goty game year classic retired hd director directors cut remake intergrad online windows ultimate ultra special legacy evolved collection saga xxx s 1 pc digital premium gold remaster reloaded 2003 2006 2008 2009 2010 2013 2026 re elected warmastered part i final anniversary reawakened trilogy vengeance version steam regenerated redux royal pristine recut expanded extended international skyward relaunched prime universe fresh supply'.split())
def make(NM,POP):
    NZ=[rz(n) for n in NM];rank=sorted(range(len(NM)),key=lambda i:-POP[i]);by={};fw=defaultdict(list)
    for i in rank:
        by.setdefault(NZ[i],i)
        for w in set(NZ[i].split()): fw[w].append(i)
    cache={}
    def res(q):
        if q in cache: return cache[q]
        o=q;q=rz(AL.get(q,q))
        if q.startswith('fnaf '): q=rz("five nights at freddy's "+q[5:])
        r=(None,'')
        if q in by: r=(by[q],'=')
        elif q:
            ws=q.split();c=fw[min(ws,key=lambda w:len(fw[w]))]
            a=[i for i in c if NZ[i].startswith(q+' ')]
            e=[i for i in a if set(NZ[i][len(q):].split())<=ED]
            if e: r=(e[0],'e')
            elif a: r=(a[0],'s')
            else:
                it=[i for i in c if all(w in NZ[i].split() for w in ws) and len(q)>5]
                if it: r=(it[0],'w')
        cache[o]=r;return r
    return res,NZ
def load(paths=None):
    out=[]
    for f in paths or sorted(glob.glob('/tmp/build/v9/know*.txt')):
        for l in open(f):
            if '|' not in l: continue
            t,g=l.strip().split('|',1)
            for q in g.split(';'):
                q=q.strip().lower()
                if q and not q.endswith(' x') and q!='x': out.append((t.strip(),q))
    return out

REJ=set('''1 vs. 100;100 hidden;animal farm;anomaly;backbone;blood;bloodhunt;boundary;brawl chess;chef;child;closers;condemned;concord;constantine;crossfire;darkest of days;dauntless;devotion;domina;dungeon hunter;dungeonborne;emperor;evolve;family;fangs;fault;fractured online;freelancer;fuel;gate;golden axe;godfather;the godfather;head;hidden city;hidden post;howl;in the groove;infamous;league of legends;lemmings;lineage 2;memoria;micro machines;monopoly;n;ninja blade;nivalis;notes;osiris;outlaws;pandemic;post scriptum;pressure;regicide;rewrite;river city ransom;rune;rune 2;rune ii;scavengers;soul knight;spacewar;starship simulator;syndicate;tarisland;tempest;tera;the culling;the day before;the golf club;the maestros;the movies;the sting;the suffering;theseus;war of the roses;warcraft;warsaw;wheel of fortune;whiskey;wings;world in conflict;world war 3;tiny archers;viking;jaws;risk;sin;strife;love;hue;garlic;rite;leather;letters;psych;mahjong;solitaire;golf;pool;storm;the witcher;sand;scum x'''.split(';'))
