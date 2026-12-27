# Steam's own tags (page, 20 per game) against our lists: what did we leave out?
import json,os,collections
from concurrent.futures import ThreadPoolExecutor
d=json.load(open('/tmp/build/g9.json'));G=d['g'];use={x for p in d['p'] for x in p.split(' + ')}
T={}
for t in use:
    if t in d['d']:
        a=0;s=set()
        for k,x in enumerate(d['d'][t]):
            a=x if k==0 else a+x; s.add(a)
        T[t]=s
print(len(T),sorted(use-set(T))[:20])
miss=collections.defaultdict(list);n=tot=0
def f(i):
    try: return i,json.load(open(f'/tmp/build/pages/{G[i][3]}.json'))
    except Exception: return i,None
for i,p in ThreadPoolExecutor(8).map(f,[i for i in range(len(G)) if G[i][1]>=1500]):
    if not p or 'tags' not in p: continue
    n+=1
    mx=max([c for _,c in p['tags']] or [1])
    for k,(t,c) in enumerate(p['tags']):
        if t in T:
            tot+=1
            if i not in T[t]: miss[t].append((c/mx,G[i][0],G[i][1]))
print(n,tot,sum(map(len,miss.values())))
json.dump(miss,open('/tmp/build/gap.json','w'))
for t,v in sorted(miss.items(),key=lambda x:-len(x[1]))[:70]: print(t,len(v),[x[1][:26] for x in sorted(v,key=lambda x:-x[2])[:7]])
