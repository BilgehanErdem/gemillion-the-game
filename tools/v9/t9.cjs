const {chromium}=require('/opt/node-tools/node_modules/playwright');(async()=>{
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage({viewport:{width:1280,height:800}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('http://localhost:8765/');await p.waitForFunction(()=>window._CATS&&_CATS().length,null,{timeout:60000});
console.log(JSON.stringify(await p.evaluate(()=>{const o={};const G=_G(),TL=_TL();o.cats=_CATS().length;
 const t=(p,x)=>{const f=_f(x,p);return x+' in '+p+': '+f.kind+(f.i!==undefined?' '+G[f.i][0]+' '+_p(f.i,p):'')};
 o.q=[t('Dystopian','Fallout 4'),t('Dystopian','fallout'),t('Dystopian','Cyberpunk 2077'),t('w:fire','Firefighters'),t('w:fire','firewatch'),t('w:dark','Darkest Dungeon'),t('Horror','fnaf'),t('Sandbox','TABS'),t('Open World','windrose'),t('Horror','pubg'),t('City Builder','city skylines'),t('Shooter','csgo'),t('Shooter','pubg'),t('Puzzle','bonos sonos'),t('Co-op + Horror','lethal company'),t('Racing','mario kart'),t('Pirates','sea of thieves')];
 let bad=[];const cnt={};for(const[c]of _CATS()){const n=[0,0,0,0,0];for(const i of _need(c))n[_tier(i,c)]++;const s=n.join('/');if(n[0]!==12||n[4]!==2||n[3]<=n[2]||n[2]<n[1])bad.push(c+' '+s);if(n[1]===20&&n[2]===40)cnt.full=(cnt.full||0)+1;for(const l of TL[c])for(const i of l)if(!_need(c).includes(i))bad.push(c+' not member '+G[i][0]);for(const i of TL[c][3])if(G[i][1]<=500)bad.push('gem small '+c)}
 o.bad=bad.slice(0,9);o.full=cnt.full;
 // rotation
 const D=[];for(let d=1;d<=400;d+=1){if(d<=1||true)D.push(null)}
 let last={},gap=1e9,themeClash=0,prevShare=0,same=0,used=new Set(),prev=[];
 // dailyCats(n) recomputes, so read many days sparsely is costly: sample 60 consecutive days
 const t0=performance.now();for(let d=1;d<=140;d++){const c=_dc(d).map(x=>x[0]);const th=c.flatMap(_th);if(new Set(th).size!==th.length)themeClash++;for(const x of c){used.add(x);if(last[x])gap=Math.min(gap,d-last[x]);last[x]=d;if(prev.includes(x))same++}prev=c}
 o.rot={gap,themeClash,same,used:used.size,ms:Math.round(performance.now()-t0)};const t1=performance.now();_dc(365);o.y1ms=Math.round(performance.now()-t1);
 o.days=[1,6,7,8,9].map(d=>_dc(d).map(c=>_prm(c[0])));
 const day=new Set(_dc(_dn()).map(c=>c[0]));let hit=0,seen=[];for(let k=0;k<60;k++){const c=_pc().map(x=>x[0]);if(c.some(x=>day.has(x)))hit++;seen.push(...c)}o.prac={hit,firstRepeat:seen.findIndex((x,i)=>seen.indexOf(x)<i)};
 // crowd
 const c='Horror',hid=_need(c).find(i=>_tier(i,c)===3&&G[i][1]>3000),r=TL[c][2][5],q=TL[c][2][6];_crowd(c,{_t:100,[G[hid][3]]:20,[G[r][3]]:10,[G[TL[c][3][0]][3]]:40,[G[TL[c][0][0]][3]]:0});const n=[0,0,0,0,0];for(const i of _need(c))n[_tier(i,c)]++;o.crowd={hid:_tier(hid,c),r:_tier(r,c),gem:_tier(TL[c][3][0],c),rock:_tier(TL[c][0][0],c),n};
 const un=[];for(const l of Object.keys(_LANG)){_lang(l);for(const[c]of _CATS()){const s=_prm(c);if(!s||/undefined|\{|null/.test(s)||s.length>110)un.push(l+' '+c+' '+s)}}o.lang=un.slice(0,5);o.nlang=Object.keys(_LANG).length;
 _lang('ca');return o}),null,1));console.log('errs',errs);await b.close()})()
