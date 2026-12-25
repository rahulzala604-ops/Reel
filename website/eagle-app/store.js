/* ---------- What the app offers. Change these lists to change the app. ---------- */
const COMPANY={name:"Eagle Fitness",city:"Ahmedabad",tag:"Your fitness. Our commitment.",phone:"9898527245",show:"98985 27245",site:"www.eaglefitness.in",library:"https://claude.ai/artifact/BZYzAVWZyntyaredWrL4MS"};
const AREAS=["Ambawadi","Bapunagar","Bodakdev","Bopal","Chandkheda","Ghatlodia","Gota","Isanpur","Jodhpur","Maninagar","Memnagar","Motera","Naranpura","Naroda","Navrangpura","Nikol","Paldi","Prahlad Nagar","Ranip","Sabarmati","Satellite","Science City","SG Highway","Shela","South Bopal","Thaltej","Vastral","Vastrapur","Vejalpur","Other area"];
const GOALS=[["Weight Loss","weight"],["Muscle Gain","biceps-flexed"],["General Fitness","heart-pulse"],["Strength Training","dumbbell"],["Prenatal / Postnatal","baby"],["Senior Citizen Fitness","accessibility"],["Family Training","users"],["Kids Fitness","smile"],["Sports Training","trophy"],["Other","ellipsis"]];
const TYPES=[["Home Visit","house","Home","Personal Training"],["Family Training","users","Family","Training"],["Society / Garden","trees","Society / Garden","Training"],["Online","monitor","Online","Training"]];
const DAYS=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"];
const TIMES={Morning:["5:00 – 6:00 AM","6:00 – 7:00 AM","7:00 – 8:00 AM","8:00 – 9:00 AM","9:00 – 10:00 AM","10:00 – 11:00 AM"],Evening:["4:00 – 5:00 PM","5:00 – 6:00 PM","6:00 – 7:00 PM","7:00 – 8:00 PM","8:00 – 9:00 PM"],Other:["Flexible"]};
const DURATIONS=["45 Minutes","60 Minutes","90 Minutes"];
const BUDGETS=["Under ₹5,000 / month","₹5,000 – ₹10,000 / month","₹10,000 – ₹15,000 / month","₹15,000 – ₹20,000 / month","Above ₹20,000 / month","Not sure yet"];
/* key: [name, admin line, client line, text colour, chip colour] */
const STATUS={
 new:["New","Enquiry received","We have received your requirement","#8a4b00","#ffe2a8"],
 contacted:["Contacted","Client contacted","Our team has contacted you","#0b4a8f","#cfe3ff"],
 trial:["Trial Booked","Trial session scheduled","Your trial session is booked","#5b2a97","#e4d3fb"],
 confirmed:["Confirmed","Client confirmed package","Your package is confirmed","#0c5c33","#c4efd3"],
 active:["Active","Training in progress","Your training is in progress","#ffffff","#0a5a40"],
 completed:["Completed","Package completed","Your package is complete","#33413c","#dbe4e0"],
 lost:["Not Interested","Not interested / closed","This request is closed","#9c1c1c","#ffd6d3"]};
const FLOW=Object.keys(STATUS);

/* small things kept on this phone: the draft, the login, my own requests */
const Local={
 get(k,d){try{return JSON.parse(localStorage.getItem("eagle-"+k))??d}catch(e){return d}},
 put(k,v){try{v==null?localStorage.removeItem("eagle-"+k):localStorage.setItem("eagle-"+k,JSON.stringify(v))}catch(e){}}};

/* ---------- Demo store: sample data in this browser. The real one is live.js, with the same functions. ---------- */
const DemoStore=()=>{
 const KEY=CONFIG.whatsapp?"eagle-wa-1":"eagle-app-2",subs=new Set();let mem=null;
 const read=()=>{try{return JSON.parse(localStorage.getItem(KEY))}catch(e){return null}};
 const H=36e5,sample=()=>{const now=Date.now(),
  T=[["t1","Mehul","Satellite, Bopal","Weight loss, strength"],["t2","Kinjal","Vastrapur, Bodakdev","Women, prenatal"],["t3","Parth","Gota, Chandkheda","Sports, kids"],["t4","Nisha","Maninagar, Paldi","Seniors, yoga"]].map(([id,name,area,skill])=>({id,name,area,skill})),
  R=[["Jenil Sir","Satellite",34,"Male",["Weight Loss"],0,"Mon Tue Wed Thu Fri",2,1,3,"new","",.04,"Need early morning trainer. Prefer male trainer."],
  ["Krupa Ben","Bopal",41,"Female",["Family Training","General Fitness"],1,"Mon Wed Fri",1,1,2,"contacted","",.3,"Four people, including two children."],
  ["Bhavesh","Gota",29,"Male",["General Fitness"],0,"Tue Thu Sat",10,1,1,"trial","t3",1,""],
  ["Riya","Vastrapur",31,"Female",["Prenatal / Postnatal"],0,"Mon Wed Fri",8,0,3,"confirmed","t2",3,"Doctor has approved light exercise. Female trainer preferred."],
  ["Harshad Kaka","Maninagar",67,"Male",["Senior Citizen Fitness"],0,"Mon Tue Wed Thu Fri Sat",1,0,2,"active","t4",30,"Has ongoing knee pain."],
  ["Sunrise Society group","Shela",38,"Other",["General Fitness","Weight Loss"],2,"Mon Tue Wed Thu Fri",0,1,4,"new","",5,"12 people in the society garden. Morning batch."],
  ["Dhruvi","Prahlad Nagar",26,"Female",["Muscle Gain","Strength Training"],0,"Mon Tue Thu Fri",9,1,3,"active","t2",96,""],
  ["Aarav (parent)","Bodakdev",9,"Male",["Kids Fitness"],0,"Tue Thu Sat",7,0,1,"trial","t3",26,"The child is 9 years old."],
  ["Nirali","Thaltej",35,"Female",["Weight Loss"],3,"Mon Wed Fri",3,0,0,"contacted","",20,"Wants to start online."],
  ["Yash","Chandkheda",22,"Male",["Sports Training"],2,"Mon Tue Wed Thu Fri",0,2,1,"new","",9,"Training for cricket."],
  ["Pooja & Amit","Satellite",33,"Female",["Family Training"],1,"Sat Sun",4,1,2,"confirmed","t1",50,""],
  ["Ketan Bhai","Naranpura",48,"Male",["Weight Loss","General Fitness"],0,"Mon Wed Fri",2,1,2,"completed","t1",1500,""],
  ["Mansi","Navrangpura",24,"Female",["Strength Training"],0,"Tue Thu",10,1,1,"lost","",300,"Budget did not match."],
  ["Vipul","South Bopal",39,"Male",["Muscle Gain"],0,"Mon Tue Wed Thu Fri",10,1,4,"active","t1",400,""]],
  tm=Object.values(TIMES).flat();
  const leads=R.map((r,i)=>{const at=now-r[12]*H,st=r[10],path=FLOW.slice(0,st==="lost"?2:FLOW.indexOf(st)+1);if(st==="lost")path.push("lost");
   return{id:"EF"+(1014-i),at,name:r[0],area:r[1],age:r[2],gender:r[3],phone:"00000000"+String(10+i),address:"Sample address, "+r[1],goals:r[4],type:TYPES[r[5]][0],days:r[6].split(" "),time:tm[r[7]],per:r[6].split(" ").length,dur:DURATIONS[r[8]],budget:BUDGETS[r[9]],notes:r[13],status:st,trainer:r[11],trial:st==="trial"?new Date(now+(i<4?1:2)*24*H).setHours(i<4?19:17,0,0,0):null,sample:true,
   log:path.map((s,k)=>({at:at+(now-at)*k/(path.length+1),s}))}});
  return{leads,trainers:T,next:1015}};
 const state=()=>mem||(mem=read()||(CONFIG.whatsapp?{leads:[],trainers:[],next:1}:sample()));
 const save=e=>{try{localStorage.setItem(KEY,JSON.stringify(mem))}catch(x){}subs.forEach(f=>f(e||{}))};
 addEventListener("storage",e=>{if(e.key===KEY){const had=state().leads.length;mem=null;const n=state().leads;subs.forEach(f=>f(n.length>had?{added:n[0]}:{}))}});
 return{
  on(f){subs.add(f);return()=>subs.delete(f)},
  leads:()=>state().leads,down:()=>false,
  counts:()=>state().leads.reduce((c,l)=>(c[l.status]=(c[l.status]||0)+1,c),{}),
  trials:()=>state().leads.filter(l=>l.status==="trial"&&l.trial).sort((x,y)=>x.trial-y.trial).slice(0,3),recent:()=>state().leads.slice(0,4),
  load:t=>state().leads.filter(l=>l.trainer===t.id&&["trial","confirmed","active"].includes(l.status)).length,
  page(st,q,before,size=30){q=(q||"").trim().toLowerCase();const f=state().leads.filter(l=>(st==="all"||l.status===st)&&(!q||[l.name,l.area,l.id,l.phone,l.goals.join(" ")].join(" ").toLowerCase().includes(q))),i=before?f.findIndex(l=>l.id===before)+1:0;return{rows:f.slice(i,i+size),more:f.length>i+size,total:before?null:f.length}},
  lead:id=>state().leads.find(l=>l.id===id)||null,trainers:()=>state().trainers,trainer:id=>state().trainers.find(t=>t.id===id),
  live:false,ready:true,mine:()=>CONFIG.whatsapp?[]:state().leads.filter(l=>l.mine),req(id){return this.lead(id)},trName(l){return this.trainer(l.trainer)?.name},
  isIn:()=>Local.get("in",false),isOwner:()=>true,
  async login(u,p){if(u.toLowerCase()!=="admin"||p!=="eagle123")throw Error("Wrong username or password");Local.put("in",true)},
  async logout(){Local.put("in",null)},
  async add(d){const s=state(),l={...d,id:CONFIG.whatsapp?"W"+Date.now().toString(36).slice(-6).toUpperCase():"EF"+s.next++,at:Date.now(),status:"new",trainer:"",trial:null,mine:true,log:[{at:Date.now(),s:"new"}]};s.leads.unshift(l);save({added:l});return l},
  async update(id,p,note){const l=this.lead(id);if(!l)return;if(p.status&&p.status!==l.status)l.log.push({at:Date.now(),s:p.status});if(note)l.log.push({at:Date.now(),t:note});Object.assign(l,p);save({changed:l})},
  async remove(id){const s=state();s.leads=s.leads.filter(l=>l.id!==id);save()},
  async addTrainer(t){state().trainers.push({...t,id:"t"+Date.now()});save()},
  async removeTrainer(id){const s=state();s.trainers=s.trainers.filter(t=>t.id!==id);s.leads.forEach(l=>{if(l.trainer===id)l.trainer=""});save()},
  async reset(){mem=sample();save({reset:true})}
 }};
