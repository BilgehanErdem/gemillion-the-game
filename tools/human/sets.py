import json,re,sys
sys.path.insert(0,'/tmp/build/human');from texts import *
d=json.load(open('/mnt/project-files/steaillon/games.json'))
G=d['g']
def dec(v):
  o=[];c=0
  for x in v: c+=x;o.append(c)
  return o
T={k:dec(v) for k,v in d['d'].items()}
toks=[[t for t in re.split(r'[^a-z0-9]+',g[0].lower()) if t] for g in G]
def has(ts,w): return w in ts or w+'s' in ts or w+'es' in ts
def first(i):
  ts=toks[i]; s=set()
  if ts: s.add(ts[0][0])
  if ts and ts[0]=='the' and len(ts)>1: s.add(ts[1][0])
  return s
F=[first(i) for i in range(len(G))]
S={}
for w in WORDS: S['w:'+w]=[i for i in range(len(G)) if has(toks[i],w)]
for l in LET: S['l:'+l]=[i for i in range(len(G)) if l in F[i]]
for t in TL_TAGS:
  if t not in T: continue
  for l in TL_LET: S[t+'@'+l]=[i for i in T[t] if l in F[i]]
S['x:num']=[i for i,g in enumerate(G) if re.search(r'\d',g[0])]
S['x:seq']=[i for i in range(len(G)) if set(toks[i])&{'2','3','4','5','ii','iii','iv'}]
S['x:one']=[i for i in range(len(G)) if len(toks[i])==1]
for k,L in (('color',COLORS),('animal',ANIMALS),('food',FOODS)):
  S['x:'+k]=[i for i in range(len(G)) if any(has(toks[i],w) for w in L)]
