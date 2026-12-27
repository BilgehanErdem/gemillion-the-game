from build import *
import kno
res,NZ=kno.make(NM,POP)
s=set();un=set()
for t,q in kno.load():
    i,k=res(q)
    if i is None: un.add(q)
    elif k in 'sw': s.add((q,k,NM[i][:52],R[G[i]]['rev']))
print(len(s));print(' ; '.join(f'{q}{">" if k=="s" else ">>"}{n}({r})' for q,k,n,r in sorted(s)));print('UN',len(un),'; '.join(sorted(un)))
