/* ---------- Real store: talks to your Supabase project. Same functions as DemoStore. ---------- */
const LiveStore=({url,key})=>{
 const subs=new Set(),tell=e=>subs.forEach(f=>f(e||{}));let ses=Local.get("session",null),data={leads:[],trainers:[],team:[],me:null},my=Local.get("mine",[]),busy=null,S;
 url=url.replace(/\/+$/,"");
 const call=async(path,body,o={})=>{let r;try{r=await fetch(url+path,{method:o.method||"POST",headers:{apikey:key,"content-type":"application/json",...(o.token?{authorization:"Bearer "+o.token}:{})},body:JSON.stringify(body||{})})}catch(e){throw Error("No internet connection. Please try again.")}
  const t=await r.text();let j=null;try{j=t?JSON.parse(t):null}catch(e){}
  if(r.ok)return j;const er=Error(j?.code==="P0001"?j.message:"Something went wrong. Please try again.");er.status=r.status;er.code=j?.error_code||j?.error||j?.code;throw er};
 const keep=s=>{ses=s&&{a:s.access_token,r:s.refresh_token,x:Date.now()+(s.expires_in||3600)*1000};Local.put("session",ses)};
 const out=()=>{keep(null);data={leads:[],trainers:[],team:[],me:null};S.ready=false;tell({out:true})};
 /* a fresh login token; one refresh at a time */
 const token=async()=>{if(!ses)throw Error("Please log in again.");if(ses.x-Date.now()>6e4)return ses.a;
  busy=busy||call("/auth/v1/token?grant_type=refresh_token",{refresh_token:ses.r}).then(keep,e=>{const n=Local.get("session",null);if(n&&ses&&n.r!==ses.r){ses=n;return}if(e.status>=400&&e.status<500&&e.status!==429){out();throw Error("Please log in again.")}throw e}).finally(()=>busy=null);await busy;return ses.a};
 const rpc=async(f,b)=>{try{return await call("/rest/v1/rpc/"+f,b,{token:await token()})}catch(e){if(e.status===401)out();throw e}};
 const num=id=>+String(id).replace(/\D/g,"");
 const lead=l=>({...l,id:"EF"+l.id,at:Date.parse(l.created_at),trial:l.trial_at&&Date.parse(l.trial_at),trainer:l.trainer_id?String(l.trainer_id):"",log:l.log.map(x=>({...x,at:Date.parse(x.at)}))});
 const load=async()=>{const d=await rpc("staff_data");if(!d.me){const t=ses?.a;out();if(t)call("/auth/v1/logout",{},{token:t}).catch(()=>{});throw Error("This login has no admin access. Please ask the owner.")}
  const was=S.ready?Math.max(0,...data.leads.map(l=>num(l.id))):Infinity,old=JSON.stringify(data);data={me:d.me,team:d.team,trainers:d.trainers.map(t=>({...t,id:String(t.id)})),leads:d.leads.map(lead)};const first=!S.ready;S.ready=true;
  if(first||old!==JSON.stringify(data))tell({added:data.leads.find(l=>num(l.id)>was)})};
 const track=async()=>{let ch=false;for(const m of my)if(!["completed","lost"].includes(m.status)||!m.log)try{const t=await call("/rest/v1/rpc/track_lead",{t:m.token});if(!t){m.gone=true;ch=true;continue}const n={status:t.status,trial:t.trial&&Date.parse(t.trial),trainerName:t.trainerName,log:t.log.map(x=>({...x,at:Date.parse(x.at)}))};if(Object.keys(n).some(k=>JSON.stringify(n[k])!==JSON.stringify(m[k]))){Object.assign(m,n);ch=true}}catch(e){break}
  if(ch){my=my.filter(m=>!m.gone);Local.put("mine",my);tell()}};
 const beat=()=>{if(document.hidden)return;if(ses)load().catch(()=>{});if(my.length)track()};
 S={live:true,ready:false,on(f){subs.add(f);return()=>subs.delete(f)},start(){beat();setInterval(beat,15000);document.addEventListener("visibilitychange",beat);addEventListener("online",beat)},
  leads:()=>data.leads,lead:id=>data.leads.find(l=>l.id===id),trainers:()=>data.trainers,trainer:id=>data.trainers.find(t=>t.id===id),team:()=>data.team,me:()=>data.me,
  mine:()=>my,req:id=>my.find(m=>m.id===id),trName:l=>l.trainerName,isIn:()=>!!ses,isOwner:()=>data.me?.role==="owner",
  async login(email,password){try{keep(await call("/auth/v1/token?grant_type=password",{email,password}))}catch(e){throw e.status===400?Error("Wrong email or password"):e.status===429?Error("Too many attempts. Please try again later."):e}await load()},
  async logout(){const t=ses?.a;out();if(t)await call("/auth/v1/logout?scope=local",{},{token:t}).catch(()=>{})},
  async password(p){try{await call("/auth/v1/user",{password:p},{method:"PUT",token:await token()})}catch(e){throw e.code==="weak_password"?Error("Please choose a stronger password"):e.code==="same_password"?Error("The new password must be different from the old one"):e}},
  async add(d){const r=await call("/rest/v1/rpc/submit_lead",{p:d}),l={...d,id:r.id,at:Date.parse(r.at),status:"new",trial:null,log:[{s:"new",at:Date.parse(r.at)}]};my=[l,...my.filter(m=>m.id!==l.id)];Local.put("mine",my);if(ses)load().catch(()=>{});return l},
  async update(id,p,note){if(p.status||"trainer"in p)await rpc("update_lead",{lead:num(id),p:{...p,...("trial"in p?{trial:p.trial&&new Date(p.trial).toISOString()}:{})}});else if(note)await rpc("add_note",{lead:num(id),note});await load()},
  async remove(id){await rpc("delete_lead",{lead:num(id)});await load()},
  async addTrainer(t){await rpc("add_trainer",t);await load()},async removeTrainer(id){await rpc("remove_trainer",{trainer:+id});await load()},
  async addStaff(email,name,role){await rpc("add_staff",{email,name,role});await load()},async removeStaff(id){await rpc("remove_staff",{person:id});await load()}};
 return S};
