import re,json
from build import *
nz=lambda s:re.sub(r'[^a-z0-9+]+',' ',s.lower().replace('&','and').replace("'",'').replace('’','')).strip()
RO={'ii':'2','iii':'3','iv':'4','v':'5','vi':'6','vii':'7','viii':'8','ix':'9','xi':'11','xv':'15','xvi':'16'}
rz=lambda s:' '.join(RO.get(w,w) if k else w for k,w in enumerate(re.sub(r'\b(the|a|an|of|and|sid meiers|tom clancys)\b',' ',nz(s)).split()))
NZ=[rz(n) for n in NM];rank=sorted(range(len(G)),key=lambda i:-POP[i])
AL={'siege':"tom clancy's rainbow six siege",'r6':"tom clancy's rainbow six siege",'csgo':'counter-strike 2','cs2':'counter-strike 2','tf2':'team fortress 2','fnaf':"five nights at freddy's",'gmod':"garry's mod",'eso':'the elder scrolls online','swtor':'star wars the old republic','repo':'r.e.p.o.'}
by={}
for i in rank: by.setdefault(NZ[i],i)
from collections import defaultdict
fw=defaultdict(list)
for i in rank:
    for w in set(NZ[i].split()): fw[w].append(i)
def res(q):
    q=rz(AL.get(q,q))
    if q.startswith('fnaf '): q=rz("five nights at freddy's "+q[5:])
    if q in by: return by[q]
    ws=q.split()
    if not ws: return None
    c=fw[min(ws,key=lambda w:len(fw[w]))]
    pad=' '+q+' '
    for i in c:
        if NZ[i].startswith(q+' '): return i
    for i in c:
        if pad in ' '+NZ[i]+' ' and len(q)>5: return i
if __name__=='__main__':
    tot=0;miss=0;un=set();out=defaultdict(list)
    for l in open(sys.argv[1] if len(sys.argv)>1 else '/tmp/build/v9/know.txt'):
        if '|' not in l: continue
        t,g=l.strip().split('|',1)
        if t not in T: print('NO THEME',t);continue
        for q in g.split(';'):
            q=q.strip().lower()
            if not q or q.endswith(' x') : continue
            i=res(q)
            if i is None: un.add(q);continue
            tot+=1
            if i not in T[t]: miss+=1;out[t].append(q if rz(q)==NZ[i] else q+'→'+NM[i][:34]+(' (%d)'%R[G[i]]['rev'] if R[G[i]]['rev']<500 else ''))
    for t in out: print('##',t,len(out[t]),'|','; '.join(out[t]))
    print(tot,'checked',miss,'missing');print('unresolved:','; '.join(sorted(un)))
