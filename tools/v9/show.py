from pick import *
for p in P:
    c,u,r,g,N=OUT[p]
    print(p,N,'C:',' / '.join(R[G[i]]['name'][:20] for i in c))
