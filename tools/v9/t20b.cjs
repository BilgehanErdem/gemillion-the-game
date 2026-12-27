const {chromium}=require('/opt/node-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage();
await p.goto('http://localhost:8765/index.html');await p.waitForSelector('#prac');
const r=await p.evaluate(()=>{let n1=0,ok1=0,n2=0,ok2=0,bad=[];const G=_G(),T=_T();
 for(const t of ["Open World","Souls-like","Horror","Survival","Puzzle","Racing","City Builder","Metroidvania","Sandbox","Space","Farming Sim","Card Game","FPS","Zombies","Roguelike","Platformer","Stealth","Cyberpunk","Post-apocalyptic","Turn-Based Strategy","Medieval","Pirates","Dinosaurs"]){if(!T[t]||T[t].length<20)continue;for(const i of T[t].filter((_,q)=>q%700===0)){if(_p(i,t)<60)continue;const nm=G[i][0];if(nm.length<6)continue;
  const k=Math.floor(nm.length/2);const ty1=nm.slice(0,k)+(nm[k]==='x'?'y':'x')+nm.slice(k+1);n1++;const f=_f(ty1,t);if(f.kind==='ok'&&f.i===i)ok1++;else if(f.kind==='ok')bad.push(ty1+'→'+G[f.i][0]);
  if(nm.length>=13){const ty2=ty1.slice(0,2)+ty1[3]+ty1[2]+ty1.slice(4);n2++;const g=_f(ty2,t);if(g.kind==='ok'&&g.i===i)ok2++}}}
 return{oneTypo:ok1+'/'+n1,twoTypos13plus:ok2+'/'+n2,wrongGame:bad.slice(0,8),wrongN:bad.length}});
console.log(JSON.stringify(r,null,1));await b.close()})();
