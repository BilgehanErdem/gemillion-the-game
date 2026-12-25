import sys;sys.path.insert(0,'/tmp/build/v9')
from build import *
a,b=int(sys.argv[1]),int(sys.argv[2]);n=int(sys.argv[3])
for t in list(TAGS)[a:b]:
    if len(T[t])<40: print('SMALL',t,len(T[t]));continue
    o=sorted(T[t],key=lambda i:-(POP[i]-(0 if rele(i,t) else .45)))[:n]
    print(f"# {t} {len(T[t])}: "+'; '.join(clean(R[G[i]]['name'])[:24] for i in o))
