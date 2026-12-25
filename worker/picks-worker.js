const H={'access-control-allow-origin':'*','access-control-allow-methods':'GET,POST,OPTIONS','access-control-allow-headers':'content-type','content-type':'application/json'};
const J=(o,s=200)=>new Response(JSON.stringify(o),{status:s,headers:H});
const okP=p=>typeof p==='string'&&p.length>0&&p.length<=40&&/^[\w :@+&'()\-.]+$/.test(p);
async function sha(s){const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(s));return [...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('')}
export default{async fetch(req,env){
 const u=new URL(req.url);
 if(req.method==='OPTIONS')return new Response(null,{headers:H});
 // Counts of how often players picked each game for a prompt. Nothing about players is kept.
 if(req.method==='GET'&&u.pathname==='/c'){
  const ps=(u.searchParams.get('p')||'').split('|').filter(okP).slice(0,10);const out={};
  for(const p of ps){const r=await env.DB.prepare('SELECT a,n FROM picks WHERE p=? ORDER BY n DESC LIMIT 300').bind(p).all();
   const t=await env.DB.prepare('SELECT COALESCE(SUM(n),0) t FROM picks WHERE p=?').bind(p).first();
   const o={_t:t.t};for(const x of r.results)o[x.a]=x.n;out[p]=o}
  return J(out)}
 if(req.method==='POST'&&u.pathname==='/pick'){
  let b;try{b=JSON.parse(await req.text())}catch(e){return J({ok:false},400)}
  const p=b&&b.p,a=b&&b.a;if(!okP(p)||!Number.isInteger(a)||a<=0||a>1e8)return J({ok:false},400);
  const day=new Date().toISOString().slice(0,10);
  // one pick per prompt per player per day: a one-way hash with the date, the address itself is never stored
  const h=await sha((req.headers.get('cf-connecting-ip')||'')+'|'+day+'|'+p+'|gemillion');
  const ins=await env.DB.prepare('INSERT OR IGNORE INTO seen(h,d) VALUES(?,?)').bind(h,day).run();
  if(ins.meta.changes)await env.DB.prepare('INSERT INTO picks(p,a,n) VALUES(?,?,1) ON CONFLICT(p,a) DO UPDATE SET n=n+1').bind(p,a).run();
  if(Math.random()<0.02){const old=new Date(Date.now()-2*864e5).toISOString().slice(0,10);await env.DB.prepare('DELETE FROM seen WHERE d<?').bind(old).run()}
  return J({ok:true,counted:!!ins.meta.changes})}
 return J({ok:true,name:'gemillion-picks'})
}};
