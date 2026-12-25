import json,sys
sys.path.insert(0,'/tmp/build/human');from texts import *
p='/mnt/project-files/steaillon/index.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,cnt=1):
  global s
  assert s.count(a)==cnt,(a[:60],s.count(a));s=s.replace(a,b)
J=lambda o:json.dumps(o,ensure_ascii=False)
LISTS=J({'color':COLORS,'animal':ANIMALS,'food':FOODS})
newjs=r'''
// Human prompts (Dec 24, Bilgehan: "make the prompts more human"): plain-English tag phrases (h in games.json),
// title words ("w:dark"), first letters ("l:s"), tag + letter ("Horror@s") and a few extras ("x:num").
const WT=__WT__,LT=__LT__,TLS=__TLS__,XT=__XT__,XL=__XL__;
let HU={},TOK=null,FL=null;
const isNew=t=>/^[wlx]:/.test(t)||t.includes('@');
const toks=()=>{if(!TOK){TOK=new Array(G.length);FL=new Array(G.length);for(let i=0;i<G.length;i++){const ts=G[i][0].toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);TOK[i]=ts;const f=ts.length?ts[0][0]:'';FL[i]=ts[0]==='the'&&ts.length>1?f+ts[1][0]:f}}return TOK};
const hasW=(ts,w)=>ts.includes(w)||ts.includes(w+'s')||ts.includes(w+'es');
function calc(t){const ts=toks(),o=[];
 if(t.startsWith('w:')){const w=t.slice(2);for(let i=0;i<ts.length;i++)if(hasW(ts[i],w))o.push(i)}
 else if(t.startsWith('l:')){const l=t.slice(2);for(let i=0;i<ts.length;i++)if(FL[i].includes(l))o.push(i)}
 else if(t.includes('@')){const[a,l]=t.split('@');for(const i of T[a]||[])if(FL[i].includes(l))o.push(i)}
 else{const x=t.slice(2),sq=new Set(['2','3','4','5','ii','iii','iv']);
  for(let i=0;i<ts.length;i++){const q=ts[i];if(x==='num'?/\d/.test(G[i][0]):x==='seq'?q.some(w=>sq.has(w)):x==='one'?q.length===1:XL[x].some(w=>hasW(q,w)))o.push(i)}}
 return o}
function need(t){if(!T[t])T[t]=calc(t);if(!TS[t])TS[t]=new Set(T[t]);return T[t]}
const isEN=()=>!TPL[lang];
function phrase(t){const h=HU[t];if(h&&isEN())return h[0];if(h&&lang==='tr')return h[1];return null}
function prmNew(t){const en=isEN(),lk=en?'en':lang,U=s=>s.toUpperCase();
 if(t.startsWith('w:')){const w=t.slice(2);return WT[lk].replace('{w}',w[0].toUpperCase()+w.slice(1))}
 if(t.startsWith('l:'))return LT[lk].replace('{l}',U(t.slice(2)));
 if(t.startsWith('x:'))return XT[t.slice(2)][lk];
 const[a,l]=t.split('@'),base=L.cats[a]||phrase(a)||(TPL[lang]||TPL.en)[0].replace('{a}',tagName(a));
 if(en)return base+' that starts with '+U(l);
 if(lang==='tr')return base+' ('+U(l)+' harfiyle başlayan)';
 return base+TLS[lk].replace('{l}',U(l))}
// Tiers by rank inside the prompt (Bilgehan, Dec 24): the 10 most popular are Ordinary Rocks; Ordinary Gem = slightly rare;
// Rare Gem = a bit niche; Hidden Gem = the games almost nobody knows. One In A Gemillion = 2 hand-set niche picks per prompt
// (from the Rare Gem band, real games with 200+ reviews), never the rarest. Player picks (CROWD) nudge the middle tiers a little.
const RK={},GEM={};
function ranks(t){if(RK[t])return RK[t];const ids=need(t).slice().sort((a,b)=>G[b][6]-G[a][6]||G[b][1]-G[a][1]);const m=new Map();ids.forEach((i,r)=>m.set(i,r));
 const N=ids.length,b1=Math.min(10,Math.max(3,Math.floor(N*.2))),b2=Math.round(Math.min(Math.max(30,N*.03),N*.4)),b3=Math.round(Math.min(Math.max(60,N*.15),N*.7));
 const band=ids.slice(b2,b3).filter(i=>G[i][1]>=200),pk=[];
 if(band.length)pk.push(band[Math.floor(band.length*.25)]);if(band.length>3)pk.push(band[Math.floor(band.length*.5)]);
 GEM[t]=new Set(pk);return RK[t]={m,N,b1,b2,b3}}
let CROWD={};
function tierAt(i,t){const R=ranks(t),r=R.m.get(i);if(r===undefined)return 0;if(GEM[t].has(i))return 4;if(r<R.b1)return 0;
 let e=r;const c=CROWD[t];if(c&&c._t>=20){const sh=(c[G[i][3]]||0)/c._t;if(sh>=.05)e=Math.max(R.b1,r*.5);else if(!c[G[i][3]]&&c._t>=50)e=r*1.25}
 return e<R.b2?1:e<R.b3?2:3}
// Shared pick counts (Cloudflare Worker + D1): only prompt, game id and a count are stored.
const PICKS='https://gemillion-picks.bilgehane.workers.dev';
function loadCrowd(cats){try{fetch(PICKS+'/c?p='+encodeURIComponent(cats.map(c=>c[0]).join('|'))).then(r=>r.ok?r.json():{}).then(j=>{if(j&&typeof j==='object')Object.assign(CROWD,j)}).catch(()=>{})}catch(e){}}
function sendPick(t,i){try{fetch(PICKS+'/pick',{method:'POST',headers:{'content-type':'text/plain'},body:JSON.stringify({p:t,a:G[i][3],d:today()})}).catch(()=>{})}catch(e){}}
'''
for k,v in (('__WT__',J(WT)),('__LT__',J(LT)),('__TLS__',J(TLS)),('__XT__',J(XT)),('__XL__',LISTS)):newjs=newjs.replace(k,v)
rep("function build(){",newjs+"function build(){")
rep("CATS=(PR||TAGS).filter(t=>T[t]&&T[t].length>=20).map(t=>[t]);","CATS=(PR||TAGS).filter(t=>t.includes('@')?T[t.split('@')[0]]:isNew(t)||T[t]&&T[t].length>=20).map(t=>[t]);")
rep("function find(text,tag){\n ensureIndex();","function find(text,tag){\n need(tag);ensureIndex();")
rep("const pts=(i,t)=>Math.max(5,Math.min(100,Math.round(5+95*(MAXR[t]-G[i][6])/((MAXR[t]-MINR[t])||1))));","const pts=(i,t)=>TIERS[tierAt(i,t)].p;")
rep("const prm=t=>{if(L.cats[t])return L.cats[t];","const prm=t=>{if(L.cats[t])return L.cats[t];if(isNew(t))return prmNew(t);const ph=phrase(t);if(ph)return ph;")
rep("function examples(t){const ids=T[t]","function examples(t){const ids=need(t)")
rep("function tierExamples(t){const by=[[],[],[],[],[]];for(const i of T[t])","function tierExamples(t){const by=[[],[],[],[],[]];for(const i of need(t))")
rep("cats:mode==='daily'?dailyCats(dayNo()):practiceCats(),i:0,res:[],stage:'q'};","cats:mode==='daily'?dailyCats(dayNo()):practiceCats(),i:0,res:[],stage:'q'};loadCrowd(S.cats);")
rep(" if(f.kind==='ok'){p=TIERS[tierOf(pts(f.i,t))].p}"," if(f.kind==='ok'){p=TIERS[tierOf(pts(f.i,t))].p;if(S.mode==='daily'&&!S.replay)sendPick(t,f.i)}")
rep("PR=d.p||null;TN=d.n||{};","PR=d.p||null;TN=d.n||{};HU=d.h||{};")
open(p,'w',encoding='utf-8').write(s)
print('ok')
