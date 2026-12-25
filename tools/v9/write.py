# Writes games.json from the audited lists.
from pick import *
import sys
out=sys.argv[1] if len(sys.argv)>1 else '/tmp/build/g9.json'
def delta(s):
    a=0;r=[]
    for x in sorted(s): r.append(x-a);a=x
    return r
used=sorted({t for p in P for t in p.split(' + ') if t[:2]!='w:'})
def price0(g): return 1 if g['price']==0 else 0
g=[[R[a]['name'],R[a]['rev'],price0(R[a]),a,spy.get(a,(0,-1))[0],spy.get(a,(0,-1))[1],round(POP[i],2)] for i,a in enumerate(G)]
LG=['turkish','french','spanish','german','brazilian','italian','polish','russian','japanese','schinese','koreana'];LK=['tr','fr','es','de','pt','it','pl','ru','ja','zh','ko']
n={t:{} for t in used if ':' not in t[:4]}
for f,k in zip(LG,LK):
    m={x['tagid']:x['name'].strip() for x in json.load(open(B+'tags/'+f+'.json'))}
    for t in n:
        i=ID.get({'Free':'Free to Play'}.get(t,t))
        if i in m: n[t][k]=m[i]
h={p:(ORIG.get(p) or COMBO.get(p) or TAGS[p]) for p in P if ':' not in p[:4]}
adult=[i for i in range(len(G)) if {'Sexual Content','Nudity','Hentai'}&TOP[i] and R[G[i]]['rev']<=20000]
d=dict(v=9,g=g,d={t:delta(T[t]) for t in used},p=P,n=n,h=h,m={p:[list(x) for x in OUT[p][:4]] for p in P},x=delta(adult))
json.dump(d,open(out,'w'),ensure_ascii=False,separators=(',',':'))
print(len(g),len(P),os.path.getsize(out)/1e6,'MB; missing names',[(t,k) for t in n for k in LK if k not in n[t]][:5])
bad=[p for p in P if [len(x) for x in OUT[p][:4]]!=[12,20,40,2]];print('not 12/20/40/2:',[(p,OUT[p][4],[len(x) for x in OUT[p][:4]]) for p in bad])
print('gems out of 501-9500:',[(p,NM[i],R[G[i]]['rev']) for p in P for i in OUT[p][3] if not 500<R[G[i]]['rev']<=9500])
print('hidden not widest:',[(p,OUT[p][4]) for p in P if OUT[p][4]-sum(map(len,OUT[p][:4]))<=len(OUT[p][2])])
