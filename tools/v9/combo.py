import json,sys
sys.path.insert(0,'/tmp/build/v9');import kno
K=json.load(open('/tmp/build/known.json'));d=json.load(open('/tmp/build/g9.json'))
B={}
al={'siege':"tom clancy's rainbow six siege"}
for t,q in K: B.setdefault(t,set()).add(kno.nz(kno.AL.get(q,q)) and q)
R={}
def canon(q): return kno.rz(kno.AL.get(q,q))
M={t:{canon(q):q for q in s} for t,s in B.items()}
o=[]
for p in d['p']:
    a=p.split(' + ')
    if len(a)==2 and all(x in M for x in a): o+=[[p,M[a[0]][c]] for c in M[a[0]].keys()&M[a[1]].keys()]
o+=[[t,q] for t in ('Free','FPS','Shooter','PvP','Competitive','eSports','Free + FPS') if t in d['p'] for q in ('siege','seige','r6','rainbow six siege','rainbow six seige','rainbow 6','csgo','cs go','cs:go','cs2','counter strike','counter-strike 2','counterstrike global offensive','valorant','apex','apex legends')+(('3d aimtrainer','3d aim trainer','3daimtrainer') if t in('Free','FPS','Shooter','Free + FPS') else ())]
json.dump(o,open('/tmp/build/combo.json','w'));print(len(o),len({x[0] for x in o}))
