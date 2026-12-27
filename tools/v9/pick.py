import json
import sys;sys.path.insert(0,'/tmp/build/v9')
from build import *
import random
DROPP={'MemesX','Billiards','Mahjong','Football (American)','Basketball','Mini Golf','Boxing','Poker','q:dear','pub:Konami','pub:Atari','pub:THQ Nordic','pub:Team17','Level Editor','Political Sim','Alternate History','Artificial Intelligence','Arcade','Bullet Time','CRPG','Education'}
P=[p for p in P if p not in DROPP]
while len(P)>500:
    P.remove(min((p for p in P if ' + ' in p),key=lambda p:len(T[p])))
ADULT={'Sexual Content','Nudity','Hentai','Dating Sim','Otome','LGBTQ+','Gore'}
BADG=re.compile(r'\b(prologue|demo|episode|pack|bundle|chapter|edition|vr|online|classic|collection|remaster\w*|playtest|dlc|season|beta|server|bonus|vol|volume|part|test|alpha)\b|[^\x00-\x7f]|20\d\d')
def tagpos(i,t):
    top=[EN.get(x) for x in R[G[i]]['top']]
    return top.index(t) if t in top else (3 if i in KN.get(t,()) else 9)
def gscore(i,p):
    r=R[G[i]];parts=[t for t in p.split(' + ') if ':' not in t[:4]]
    s=r['pct']/4                                    # loved by the people who know it
    s-=abs(math.log10(r['rev'])-3.45)*9             # around 1,500-6,000 reviews: niche, not impossible
    s-=sum(tagpos(i,t) for t in parts if t not in('Free','Co-op'))*1.6  # really fits the prompt
    s-=max(0,len(NM[i])-22)*.5
    return s
import hand
FORCE=getattr(hand,'PICK',{});REJ=set(getattr(hand,'REJECT',[]))
byname={}
for i in range(len(G)-1,-1,-1): byname[NM[i]]=i
def find(n,p):
    n=n.lower()
    if n in byname and byname[n] in T[p]: return byname[n]
    c=[i for i in sorted(T[p]) if NM[i].startswith(n)]
    return c[0] if c else None
# how strongly players tagged it on Steam (0-1, votes against the game's top tag): joke tags with a few votes don't make a rock or a gem
TAGV={int(a):x for a,x in json.load(open(B+'tagv.json')).items()}
def weak(i,p,lim):
    if 91000000<=G[i]<92000000: return True   # written by hand: accepted, never a rock or a gem
    v=TAGV.get(G[i])
    return bool(v) and any(':' not in t[:4] and t not in('Free','Co-op') and i not in KN.get(t,()) and v.get(t,0)<lim for t in p.split(' + '))
used=collections.Counter();OUT={}
for p in sorted(P,key=lambda p:len(T[p])):
    o=order(p);N=len(o);b1=12;b2=20 if N>=134 else round(.15*N);b3=40 if N>=160 else round(.25*N)
    kid=lambda i:not({'Sexual Content','Nudity','Hentai'}&TOP[i]) or R[G[i]]['rev']>20000
    com=[i for i in o if kid(i) and not soft(i,p) and not weak(i,p,.2) and not re.search('ancient gods|prologue|: soundtrack|retroarch',NM[i])][:b1];com+=[i for i in o if kid(i) and i not in com][:b1-len(com)];cs=set(com);gem=[]
    for n in FORCE.get(p,[]):
        i=find(n,p)
        if i is None or i in cs or not 500<R[G[i]]['rev']<=9500: print('BADPICK',p,n,None if i is None else (NM[i],R[G[i]]['rev'],i in cs));continue
        if i not in gem: gem.append(i)
    pool=[i for i in o[b1+(20 if N>400 else 6):] if i not in cs and not soft(i,p) and not weak(i,p,.35) and 500<R[G[i]]['rev']<=9500 and isrel(i,p) and not BADG.search(NM[i]) and NM[i] not in REJ and re.search('[a-z]{3}',NM[i]) and not ADULT&TOP[i]]
    ps=sorted(pool,key=lambda i:-(gscore(i,p)-used[i]*9))
    for i in ps:
        if len(gem)>=2: break
        if i not in gem and all(NM[i].split(':')[0].split()[0]!=NM[j].split(':')[0].split()[0] for j in gem): gem.append(i)
    if len(gem)<2:
        for i in sorted((i for i in o[b1:] if i not in cs and R[G[i]]['rev']>500 and i not in gem and kid(i) and NM[i] not in REJ),key=lambda i:abs(math.log(R[G[i]]['rev']/2000))):
            if len(gem)>=2: break
            gem.append(i)
    for i in gem: used[i]+=1
    rest=[i for i in o if i not in cs and i not in gem and kid(i)]
    OUT[p]=(com,rest[:b2],rest[b2:b2+b3],gem[:2],N)
if __name__=='__main__':
    f=sys.argv[1] if len(sys.argv)>1 else ''
    print(len(P),'short gems',[p for p in P if len(OUT[p][3])<2],'<=500',[p for p in P if any(R[G[i]]['rev']<=500 for i in OUT[p][3])])
    for p in P: print(p,'|',' / '.join(f"{R[G[i]]['name'][:34]} {R[G[i]]['rev']}" for i in OUT[p][3]))
