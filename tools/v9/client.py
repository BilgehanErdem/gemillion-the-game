import re,json,sys
sys.path.insert(0,'/tmp/build/v9')
from special import Tm
s=open('/tmp/build/index.v8.html').read()
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
# day mix
cut("// A day mixes kinds:","// Daily prompts come from","""// A day never repeats a theme ("co-op horror" and "horror" can't meet), and has at most one title, one company and one review prompt.
const kindOf=t=>/^(w|pub|q):/.exec(t)?.[1]||'';
const KIN={FPS:'Shooter','Third-Person Shooter':'Shooter','Hero Shooter':'Shooter','Boomer Shooter':'Shooter','Extraction Shooter':'Shooter','Psychological Horror':'Horror','Survival Horror':'Horror','Jump Scare':'Horror','3D Platformer':'Platformer','Puzzle Platformer':'Platformer','Precision Platformer':'Platformer','Action RPG':'RPG',JRPG:'RPG',MMORPG:'RPG','Souls-like':'RPG','Roguelike Deckbuilder':'Card Game',Deckbuilding:'Card Game','Open World Survival Craft':'Survival','Dark Fantasy':'Fantasy','Football (Soccer)':'Sports',Driving:'Racing','Massively Multiplayer':'MMORPG'};
const themes=t=>kindOf(t)?[kindOf(t)]:t.split(' + ').map(x=>KIN[x]||x);
const mixOK=(out,c,prev)=>{const u=new Set([...out,...(prev||[])].flatMap(o=>themes(o[0])));return!themes(c[0]).some(x=>u.has(x))};
""")
cut("// Daily prompts come from","const store=","""// Daily prompts come from a shuffled deck: every prompt is used once before any comes back, a prompt waits 30+ days,
// and themes from yesterday are skipped when there is something else to take.
function dailyCats(n){if(n<1)return pick('d'+today());let deck=[],cyc=0,out=[],recent=[];
 for(let d=1;d<=n;d++){out=[];const late=new Set(recent.flat()),prev=recent[recent.length-1];while(out.length<LEN){if(deck.length<120)deck.push(...shuf('v9deck'+cyc++));
  const free=c=>!late.has(c)&&!out.includes(c);let j=deck.findIndex(c=>free(c)&&mixOK(out,c,prev));if(j<0)j=deck.findIndex(c=>free(c)&&mixOK(out,c));if(j<0)j=deck.findIndex(free);out.push(deck.splice(j,1)[0])}recent.push(out);if(recent.length>30)recent.shift()}
 return out}
""")
rep("let j=PDECK" if "let j=PDECK" in s else "const j=PDECK.findIndex(c=>!out.includes(c)&&mixOK(out,c))","const j=PDECK.findIndex(c=>!out.includes(c)&&mixOK(out,c))")
# prompts
S={k:v for k,v in Tm.items() if k in('pub','old','love','hate','mixed','w')}
cut("// Human prompts (Dec 24","let CROWD={};","""// Prompts in plain words: h in games.json has the English and Turkish sentence for every game-type prompt; the special
// ones are "pub:Name" (company), "q:old/love/hate/mixed" and "w:fire" (letters anywhere in the title, so Firefighters counts).
const SPT="""+json.dumps(S,ensure_ascii=False,separators=(',',':'))+""";
let HU={},TL={},ADULT=new Set();
const isNew=t=>/^(w|pub|q):/.test(t);
function need(t){if(!T[t]){const w=t.slice(2),o=[];if(t.startsWith('w:'))for(let i=0;i<G.length;i++)if(G[i][0].toLowerCase().includes(w))o.push(i);T[t]=o}if(!TS[t])TS[t]=new Set(T[t]);return T[t]}
const isEN=()=>!TPL[lang]||lang==='en';
function phrase(t){const h=HU[t];if(h&&isEN())return h[0];if(h&&lang==='tr')return h[1];return null}
function prmNew(t){const lk=isEN()?'en':lang,j=t.indexOf(':'),k=t.slice(0,j),x=t.slice(j+1);
 if(k==='q')return SPT[x][lk];
 return SPT[k][lk].replace('{x}',k==='w'?x[0].toUpperCase()+x.slice(1):x)}
// Tiers are fixed lists per prompt (Bilgehan, Dec 25): the 12 most common answers are Ordinary Rocks, then 20 Ordinary Gems,
// 40 Rare Gems, 2 hand-picked One In A Gemillion games (niche, 500+ reviews), and everything else is a Hidden Gem.
// Player picks (CROWD) only move games between the three middle tiers, and the tier sizes stay the same.
const RK={};
function ranks(t){const c=CROWD[t],v=c&&c._t>=20?c._t:0;if(RK[t]&&RK[t].v===v)return RK[t].m;
 const[a,u0,r0,g]=TL[t]||[[],[],[],[]],m=new Map();let u=u0.slice(),r=r0.slice();
 if(v){const ap=new Map();for(const i of need(t))if(c[G[i][3]])ap.set(i,c[G[i][3]]/v);
  const sh=i=>ap.get(i)||0,fix=new Set([...a,...g]);
  // least-picked game leaves the tier when a popular one (5%+ of all answers) moves up
  const swap=(from,to)=>{for(const i of from){let k=-1;for(let q=to.length-1;q>=0;q--)if(sh(to[q])<.02){k=q;break}if(k<0)break;const o=to[k];to.splice(k,1);to.unshift(i);const f=r.indexOf(i);if(to===u&&f>=0)r[f]=o}};
  swap(r.filter(i=>sh(i)>=.05),u);
  const inn=new Set([...u,...r]);swap([...ap.keys()].filter(i=>sh(i)>=.05&&!fix.has(i)&&!inn.has(i)),r)}
 a.forEach(i=>m.set(i,0));u.forEach(i=>m.set(i,1));r.forEach(i=>m.set(i,2));g.forEach(i=>m.set(i,4));RK[t]={v,m};return m}
""")
cut("// Hand-picked One In A Gemillion","// Shared pick counts","const tierAt=(i,t)=>ranks(t).get(i)??3;\n")
rep(""".filter(t=>t.includes('@')?T[t.split('@')[0]]:isNew(t)||T[t]&&T[t].length>=20)""",".filter(t=>TL[t])")
rep("const prm=t=>{if(L.cats[t])return L.cats[t];if(isNew(t))return prmNew(t);const ph=phrase(t);if(ph)return ph;","const prm=t=>{if(isNew(t))return prmNew(t);const ph=phrase(t);if(ph)return ph;if(L.cats[t])return L.cats[t];")
rep("// games.json holds that mix per game (field 6); within a category the most popular game scores 5 and the least popular 100.","// The builder turns that mix into the tier lists in games.json (m).")
rep("HU=d.h||{};build()","HU=d.h||{};TL=d.m||{};DV=d.v||0;{let a=0;ADULT=new Set((d.x||[]).map(x=>a+=x))}build()")
rep("const saved=store.get('steaillon-'+today());","let saved=store.get('steaillon-'+today());if(saved&&saved.v!==DV)saved=null; // saved with an older game list")
rep("const hs=window.claude?.hot?.data?.S;","let hs=window.claude?.hot?.data?.S;if(hs&&hs.v!==DV)hs=null;")
rep("S={mode,day:today(),","S={v:DV,mode,day:today(),")
rep("function start(){","let DV=0;\nfunction start(){")
# examples: tier 0 best known, and well known games of the hidden tier, never adult ones
cut("function examples(t){","function renderReveal","function examples(t){const top=(TL[t]||[[0]])[0][0],[g1,g2]=(TL[t]||[])[3]||[];const deep=need(t).filter(i=>tierAt(i,t)===3&&G[i][1]>=20&&G[i][1]<=2000&&!ADULT.has(i));const r=rng(t+today()),ex=[];while(ex.length<3&&deep.length)ex.push(deep.splice(Math.floor(r()*deep.length),1)[0]);return{top,ex}}\n")
rep("for(const i of need(t))by[tierOf(pts(i,t))].push(i);","for(const i of need(t))if(!ADULT.has(i))by[tierAt(i,t)].push(i);")
open('/tmp/build/index.v9.html','w').write(s)
