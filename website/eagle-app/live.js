/* ---------- Real store: talks to your Supabase project. Same functions as DemoStore. ---------- */
const PAGE=30;
const LiveStore=({url,key})=>{
 /* a secret key in a web page would open all data to everyone: refuse to start */
 const role=(()=>{try{return JSON.parse(atob(key.split(".")[1].replace(/-/g,"+").replace(/_/g,"/"))).role}catch(e){return ""}})();
 if(/^sb_secret_/.test(key)||role==="service_role")throw Error("config.js has a SECRET key. Replace it with the publishable key, and make a new secret key in Supabase now.");
 url=url.replace(/\/+$/,"");
 const subs=new Set(),tell=e=>subs.forEach(f=>f(e||{})),wait=ms=>new Promise(r=>setTimeout(r,ms));
 const none=()=>({me:null,team:[],trainers:[],counts:{},trials:[],recent:[],v:null});
 let ses=Local.get("session",null),home=none(),seen=new Map(),my=Local.get("mine",[]),busy=null,saving=0,turn=0,S;

 /* ---- one door for every request: time limit, one retry, circuit breaker, measured ---- */
 const net={fails:0,until:0,down:false};
 let calls=[];
 const note=(fn,ms,status)=>{
  calls.push({fn,ms:Math.round(ms),status});if(calls.length>40)calls.shift();
  /* one JSON line per failure; never a name, number or token */
  if(!status||status>=500)console.warn(JSON.stringify({at:new Date().toISOString(),app:"eagle-fitness",event:"call_failed",fn,ms:Math.round(ms),status}))};
 const good=()=>{net.fails=0;net.until=0;if(net.down){net.down=false;tell({net:true})}};
 const bad=()=>{if(++net.fails<3)return;net.until=Date.now()+Math.min(3e5,15e3*2**(net.fails-3));if(!net.down){net.down=true;tell({net:false})}};
 const ask=async(path,body,o)=>{
  const fn=o.fn||path.split("/").pop().replace(/\?.*/,""),t0=performance.now(),stop=new AbortController(),tm=setTimeout(()=>stop.abort(),o.limit||12e3);
  let r,t,late=false;
  try{
   r=await fetch(url+path,{method:o.method||"POST",signal:stop.signal,headers:{apikey:key,"content-type":"application/json",...(o.token?{authorization:"Bearer "+o.token}:{})},body:JSON.stringify(body||{})});
   t=await r.text();
  }catch(e){late=stop.signal.aborted}finally{clearTimeout(tm)}
  note(fn,performance.now()-t0,t==null?0:r.status);
  if(t==null){bad();const e=Error(late?"The connection is slow. Please try again.":"No internet connection. Please try again.");e.net=true;throw e}
  if(r.status>=500)bad();else good();
  let j=null;try{j=t?JSON.parse(t):null}catch(e){}
  if(r.ok)return j;
  const er=Error(j?.code==="P0001"?j.message:"Something went wrong. Please try again.");er.status=r.status;er.code=j?.error_code||j?.error||j?.code;er.net=r.status>=500;throw er};
 /* safe:true = sending it twice does no harm, so try once more when the network drops */
 const call=async(path,body,o={})=>{try{return await ask(path,body,o)}catch(e){if(!o.safe||!e.net||navigator.onLine===false)throw e;await wait(700);return ask(path,body,o)}};
 const flush=()=>{if(!calls.length||net.down)return;const c=calls;calls=[];
  fetch(url+"/rest/v1/rpc/log_calls",{method:"POST",keepalive:true,headers:{apikey:key,"content-type":"application/json",...(ses&&ses.x>Date.now()?{authorization:"Bearer "+ses.a}:{})},body:JSON.stringify({p:{calls:c}})}).catch(()=>{})};

 /* ---- login ---- */
 const keep=s=>{ses=s&&{a:s.access_token,r:s.refresh_token,x:Date.now()+(s.expires_in||3600)*1000};Local.put("session",ses)};
 const out=()=>{keep(null);home=none();seen=new Map();S.ready=false;tell({out:true})};
 /* a fresh login token; one refresh at a time */
 const token=async()=>{
  if(!ses)throw Error("Please log in again.");if(ses.x-Date.now()>6e4)return ses.a;
  busy=busy||call("/auth/v1/token?grant_type=refresh_token",{refresh_token:ses.r},{fn:"refresh"}).then(keep,e=>{const n=Local.get("session",null);if(n&&ses&&n.r!==ses.r){ses=n;return}if(e.status>=400&&e.status<500&&e.status!==429){out();throw Error("Please log in again.")}throw e}).finally(()=>busy=null);
  await busy;return ses.a};
 const rpc=async(f,b,o={})=>{try{return await call("/rest/v1/rpc/"+f,b,{safe:true,...o,token:await token()})}catch(e){if(e.status===401)out();throw e}};

 /* ---- what this screen knows ---- */
 const num=id=>+String(id).replace(/\D/g,"");
 const at=x=>({...x,at:Date.parse(x.at)});
 const lead=l=>{const id="EF"+l.id,n={...l,id,at:Date.parse(l.created_at),trial:l.trial_at&&Date.parse(l.trial_at),trainer:l.trainer_id?String(l.trainer_id):"",log:l.log?l.log.map(at):seen.get(id)?.log};seen.set(id,n);return n};
 /* the small dashboard answer. "since" makes the server say "nothing new" in a few bytes */
 const load=async()=>{
  const mine=turn,d=await rpc("staff_home",{since:home.v});
  if(mine!==turn||saving)return;
  if(d.me===null){const t=ses?.a;out();if(t)call("/auth/v1/logout",{},{token:t}).catch(()=>{});throw Error("This login has no admin access. Please ask the owner.")}
  if(!d.me)return;
  const first=!S.ready,was=home.recent[0]?num(home.recent[0].id):0;
  home={...d,trainers:d.trainers.map(t=>({...t,id:String(t.id)})),trials:d.trials.map(lead),recent:d.recent.map(lead)};S.ready=true;
  const n=home.recent[0];tell({fresh:true,added:!first&&n&&num(n.id)>was?n:null})};
 const track=async()=>{
  const open=my.filter(m=>!["completed","lost"].includes(m.status)||!m.log).slice(0,30);if(!open.length)return;
  const r=await call("/rest/v1/rpc/track_leads",{ts:open.map(m=>m.token)},{safe:true}),got=new Map(r.map(t=>[t.token,t]));let ch=false;
  for(const m of open){const t=got.get(m.token);if(!t){m.gone=ch=true;continue}
   const n={status:t.status,trial:t.trial&&Date.parse(t.trial),trainerName:t.trainerName,log:t.log.map(at)};
   if(Object.keys(n).some(k=>JSON.stringify(n[k])!==JSON.stringify(m[k]))){Object.assign(m,n);ch=true}}
  if(ch){my=my.filter(m=>!m.gone);Local.put("mine",my);tell()}};
 const beat=()=>{if(document.hidden||Date.now()<net.until)return;if(ses)load().catch(()=>{});track().catch(()=>{})};
 /* show the change at once, save behind it, put it back if the save fails */
 const quick=async(id,change,send)=>{
  const old=seen.get(id);if(old){seen.set(id,{...old,...change(old)});tell({changed:id})}
  saving++;turn++;
  try{await send()}catch(e){if(old){seen.set(id,old);tell({changed:id})}throw e}finally{saving--;turn++}
  await Promise.all([load(),S.open(id)]).catch(()=>{})};

 S={live:true,ready:false,on(f){subs.add(f);return()=>subs.delete(f)},down:()=>net.down,
  start(){beat();setInterval(beat,15000);setInterval(flush,60000);document.addEventListener("visibilitychange",()=>document.hidden?flush():beat());addEventListener("online",()=>{net.until=0;beat()})},
  counts:()=>home.counts,trials:()=>home.trials.map(l=>seen.get(l.id)||l),recent:()=>home.recent.map(l=>seen.get(l.id)||l),
  /* undefined = not loaded yet, null = there is none */
  lead:id=>seen.get(id),
  async open(id){const mine=turn,l=await rpc("lead_one",{lead:num(id)});if(mine!==turn)return;if(l)lead(l);else seen.set(id,null);tell({changed:id})},
  async page(st,q,before,size=PAGE){const d=await rpc("leads_page",{st:st==="all"?null:st,q:q||null,before:before?num(before):null,lim:size});return{...d,rows:d.rows.map(lead)}},
  trainers:()=>home.trainers,trainer:id=>home.trainers.find(t=>t.id===id),load:t=>t.n,team:()=>home.team,me:()=>home.me,
  mine:()=>my,req:id=>my.find(m=>m.id===id),trName:l=>l.trainerName,isIn:()=>!!ses,isOwner:()=>home.me?.role==="owner",
  async login(email,password){try{keep(await call("/auth/v1/token?grant_type=password",{email,password},{fn:"login"}))}catch(e){throw e.status===400?Error("Wrong email or password"):e.status===429?Error("Too many attempts. Please try again later."):e}await load()},
  async logout(){flush();const t=ses?.a;out();if(t)await call("/auth/v1/logout?scope=local",{},{token:t}).catch(()=>{})},
  async password(p){try{await call("/auth/v1/user",{password:p},{method:"PUT",fn:"password",token:await token()})}catch(e){throw e.code==="weak_password"?Error("Please choose a stronger password"):e.code==="same_password"?Error("The new password must be different from the old one"):e}},
  /* the token in d makes a second send return the first answer instead of a second enquiry */
  async add(d){const r=await call("/rest/v1/rpc/submit_lead",{p:d},{safe:true,limit:2e4}),l={...d,id:r.id,at:Date.parse(r.at),status:"new",trial:null,log:[{s:"new",at:Date.parse(r.at)}]};my=[l,...my.filter(m=>m.id!==l.id)];Local.put("mine",my);if(ses)load().catch(()=>{});return l},
  update(id,p,text){
   const now=Date.now(),by=home.me?.name;
   if(p.status||"trainer"in p)return quick(id,l=>({...p,log:l.log&&[...l.log,...(p.status&&p.status!==l.status?[{s:p.status,at:now,by}]:[]),...(p.trainer&&p.trainer!==l.trainer&&text?[{t:text,at:now,by}]:[])]}),
    ()=>rpc("update_lead",{lead:num(id),p:{...p,...("trial"in p?{trial:p.trial&&new Date(p.trial).toISOString()}:{})}}));
   const k=crypto.randomUUID();return quick(id,l=>({log:l.log&&[...l.log,{t:text,at:now,by}]}),()=>rpc("add_note",{lead:num(id),note:text,key:k}))},
  async remove(id){await rpc("delete_lead",{lead:num(id)},{safe:false});seen.set(id,null);await load()},
  async addTrainer(t){await rpc("add_trainer",t,{safe:false});await load()},async removeTrainer(id){await rpc("remove_trainer",{trainer:+id},{safe:false});await load()},
  async addStaff(email,name,role){await rpc("add_staff",{email,name,role});await load()},async removeStaff(id){await rpc("remove_staff",{person:id});await load()},
  exportAll:()=>rpc("export_all",{},{limit:6e4}),health:()=>rpc("health")};
 return S};
