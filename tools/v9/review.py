# every popular game with all the prompt themes it is in, for reading by hand (~ = lenient)
from build import *
used=sorted({t for p in P for t in p.split(' + ') if ':' not in t[:4]})
lo,hi=int(sys.argv[1]),int(sys.argv[2])
rank=sorted(range(len(G)),key=lambda i:-POP[i])
for i in rank[lo:hi]: print(NM[i][:42],'|',','.join(t for t in used if i in T[t] and i not in LEN[t]),'~',','.join(t for t in used if i in LEN[t]))
