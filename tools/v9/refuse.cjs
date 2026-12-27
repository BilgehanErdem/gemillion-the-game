const {chromium}=require('/opt/node-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage();p.on('pageerror',e=>console.log('PAGEERR',e.message));
await p.goto('http://localhost:8765/');await p.waitForFunction(()=>window._ready&&_ready(),null,{timeout:60000});
const K=+process.argv[2],N=+process.argv[3];const L=JSON.parse(fs.readFileSync('/tmp/build/known.json')).filter((x,i)=>i%N===K);
const r=await p.evaluate(L=>{const o=[];let ok=0,fx=0;for(const[t,q]of L){if(!_need(t))continue;const x=_f(q,t);if(x.kind==='ok'){ok++;if(x.fixed){fx++;o.push(['F',t,q,_G()[x.i][0]])}}else o.push([x.kind,t,q,x.i!=null?_G()[x.i][0]:x.name||''])}return{ok,fx,o}},L);
fs.writeFileSync('/tmp/build/refuse.'+K+'.json',JSON.stringify(r));console.log(K,r.ok,r.fx,r.o.filter(x=>x[0]!=='F').length);await b.close()})()
