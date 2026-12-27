import sys;sys.path.insert(0,'/tmp/build/v9')
from build import *
print(len(P));print('small',[(p,len(T[p])) for p in P if len(T[p])<110])
for p in P:
    if p[:2] in('q:','y:') or p[:4]=='pub:' or p[:2]=='w:': print('#',p,len(T[p]),'; '.join(NM[i][:20] for i in order(p)[:12]))
