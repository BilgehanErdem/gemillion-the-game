const {chromium}=require('/opt/node-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8765/index.html');await p.waitForTimeout(1000);
const r=await p.evaluate((SEED)=>{const all=window._CATS().map(c=>c[0]);let sd=SEED;const tags=all.filter(()=>{sd=(sd*16807)%2147483647;return sd/2147483647<0.012});const words=['bonos','sonos','james','earl','marl','merle','bonus','sonic','banana','dragon','castle','zombie','robot','space','pizza','monkey','ghost','shadow','knight','tower','island','farm','night','dark','blood','star','light','fire','world','hero'];
 const L='abcdefghijklmnopqrstuvwxyz';let seed=1;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
 for(let i=0;i<90;i++){let n=5+Math.floor(rnd()*4),w='';for(let j=0;j<n;j++)w+=L[Math.floor(rnd()*26)];words.push(w)}
 const out={};let hits=0,tot=0,pts=0,deep=0;const ex=[];
 for(const t of tags)for(const w of words){tot++;const f=_f(w,t);if(f.kind==='ok'){const p=_p(f.i,t);hits++;pts+=p;if(p>=60)deep++;if(ex.length<25&&p>=40)ex.push(w+'→'+_G()[f.i][0]+' ('+t+') '+p+(f.fixed?' fixed':''))}}
 return {tot,hits,avg:hits?pts/hits:0,deep,ex}},+process.argv[2]);
console.log(JSON.stringify(r,null,1));await b.close()})();
