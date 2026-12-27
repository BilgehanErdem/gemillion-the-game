const {chromium}=require('/opt/node-tools/node_modules/playwright');(async()=>{
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const p=await b.newPage({viewport:{width:360,height:740}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/');const t0=Date.now();await p.waitForSelector('#go');console.log('intro',Date.now()-t0);
// widest prompt in every language must not overflow at 360px
await p.click('#go');await p.waitForSelector('#ans');
const o=await p.evaluate(()=>{const r=[];const el=document.querySelector('.prompt');for(const l of Object.keys(_LANG)){_lang(l);const e=document.querySelector('.prompt');for(const[c]of _CATS()){e.textContent=_prm(c);if(document.documentElement.scrollWidth>360||e.scrollWidth>e.clientWidth+1)r.push(l+':'+c)}}_lang('ca');return r});
console.log('overflow',o.length,o.slice(0,5));
// play through: always answer the first One In A Gemillion or a common
await p.evaluate(()=>{});for(let k=0;k<7;k++){const name=await p.evaluate(k=>{const t=_S().cats[_S().i][0],l=_TL()[t][k%2?3:0][k%2];return _G()[l][0]},k);
 await p.waitForSelector('#ans');await p.fill('#ans',name);await p.keyboard.press('Enter');await p.waitForTimeout(500);if(!await p.$('#nx')){await p.keyboard.press('Enter');await p.waitForTimeout(500)}
 console.log(name,'->',(await p.textContent('.pts').catch(()=>'none')),k===1?(await p.textContent('.ex')):'');if(k===1)await p.screenshot({path:'s9a.png'});await p.click('#nx').catch(()=>console.log('no nx'))}
await p.waitForTimeout(600);await p.screenshot({path:'s9b.png',fullPage:true});console.log((await p.textContent('#view')).slice(0,200));
await p.reload();await p.waitForTimeout(1500);console.log('restored',(await p.textContent('#view')).slice(0,40));console.log('errs',errs);await b.close()})()
