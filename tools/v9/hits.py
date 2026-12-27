import sys;sys.path.insert(0,'/tmp/build/v9')
from build import *
print(len(G),'games',len(BIG))
al=collections.defaultdict(set)
for rx,ts,h in HITS:
    if not h: print('NONE',rx[:60])
    for i in h: al[i]|=set(ts.split(','))
# names caught by hand rules but by a tag Steam doesn't give them
odd=[]
for i,ts in al.items():
    st={t for t in ts if i not in {ix.get(a) for a in ()} and G[i] not in TG.get(t,())}
    if len(st)>=2: odd.append((R[G[i]]['rev'],R[G[i]]['name'][:34],','.join(sorted(st))))
odd.sort()
print(len(al),len(odd));
for r,n,t in odd: 
    if r<4000: print(n,'>',t[:80])
