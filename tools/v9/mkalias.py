import sys,json;sys.path.insert(0,'/tmp/build/v9')
from alias import A
import kno
D=json.load(open('/tmp/build/nm.json'))['G'];NM=[x[1] for x in D];POP=[x[2] for x in D]
import re
g=json.load(open('/tmp/build/names.json'))
res,NZ=kno.make(NM,POP);out={};bad=[]
low={}
for i,n in enumerate(NM):
    if n not in low or POP[i]>POP[low[n]]: low[n]=i
for l in A.split('\n'):
    ks,v=l.rsplit('=',1)
    if v=='x': continue
    if v in low: i=low[v];k='exact'
    else: i,k=res(v)
    if i is None or k not in('exact','=','e'): bad.append((v,k,i is not None and NM[i]))
    if i is None: continue
    for x in ks.split('|'): out[x]=g[i]
print(len(out),'aliases; look at:');[print(b) for b in bad]
json.dump(out,open('/tmp/build/alias.json','w'),ensure_ascii=False)
