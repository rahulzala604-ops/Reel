/* Puts the whole website together in dist/: home page + app/ + exercises/ + posture/.   node build.mjs
   node build.mjs preview  ->  dist-preview/, only the home page, linked to the claude.ai pages. */
import fs from "fs";import path from "path";import vm from "vm";import{fileURLToPath}from"url";
const H=path.dirname(fileURLToPath(import.meta.url)),W=path.dirname(H),PRE=process.argv[2]==="preview",OUT=path.join(H,PRE?"dist-preview":"dist");
const LIB="https://claude.ai/artifact/BZYzAVWZyntyaredWrL4MS",POS="https://claude.ai/artifact/37RG7AHeKfVcJZZLZNGVNU",APP="https://claude.ai/artifact/NcmTE6mqF8DnMUnsxvzXaP";
const rd=f=>fs.readFileSync(f,"utf8"),wr=(f,s)=>{fs.mkdirSync(path.dirname(path.join(OUT,f)),{recursive:true});fs.writeFileSync(path.join(OUT,f),s)},cp=(a,b,skip=()=>false)=>fs.cpSync(a,path.join(OUT,b),{recursive:true,filter:s=>!skip(path.basename(s))});
const one=(s,a,b)=>{if(!s.includes(a))throw Error("Not found: "+a.slice(0,80));return s.replaceAll(a,b)};
const {COMPANY,AREAS,GOALS,TYPES,TIMES,ic,EAGLE,CONFIG}=vm.runInNewContext(["icons.js","config.js","store.js"].map(f=>rd(W+"/eagle-app/"+f)).join("\n")+"\n;({COMPANY,AREAS,GOALS,TYPES,TIMES,ic,EAGLE,CONFIG})",{});
const e=s=>s.replace(/&/g,"&amp;").replace(/"/g,"&quot;"),WORD={"Home Visit":"at home","Family Training":"with my family","Society / Garden":"in our society garden",Online:"online"},goals=GOALS.filter(g=>g[0]!=="Other");
const V={eagle:EAGLE,phone:COMPANY.phone,show:COMPANY.show,app:PRE?APP:"app/",library:PRE?LIB:"exercises/",posture:PRE?POS:"posture/",
 wa:"https://wa.me/91"+COMPANY.phone+"?text="+encodeURIComponent("Hello Eagle Fitness, I would like to know about training."),
 goals:goals.map(g=>`<option>${e(g[0])}</option>`).join(""),types:TYPES.map(t=>`<option value="${e(t[0])}">${WORD[t[0]]}</option>`).join(""),
 areas:AREAS.map(a=>`<option${a==="Satellite"?" selected":""}>${e(a)}</option>`).join(""),
 times:Object.entries(TIMES).map(([k,v])=>`<optgroup label="${k}">${v.map(t=>`<option value="${t}"${t.startsWith("7:00 – 8:00 AM")?" selected":""}>${t==="Flexible"?"at any time":t}</option>`).join("")}</optgroup>`).join(""),
 arealist:AREAS.filter(a=>a!=="Other area").join(", ")};
V.goallinks=goals.map(g=>`<li><a href="${V.app}?goal=${encodeURIComponent(g[0])}#form1">${ic(g[1])}${e(g[0])}</a></li>`).join("");
let h=rd(H+"/src/index.html").replace(/\{\{i:([a-z-]+)\}\}/g,(m,n)=>ic(n)).replace(/\{\{(\w+)\}\}/g,(m,n)=>{if(!(n in V))throw Error("No value for "+n);return V[n]});
if(PRE)h=h.replaceAll(APP+"?",APP+"#").replace(/(NcmTE6mqF8DnMUnsxvzXaP)#[^"]*/g,"$1").replace(/location\.href="[^"]*"\+new URLSearchParams\(new FormData\(e\.target\)\)\+"#form1"/,`Object.assign(document.createElement("a"),{href:"${APP}",target:"_blank",rel:"noopener"}).click()`).replace(/<a href="https:\/\/claude\.ai/g,'<a target="_blank" rel="noopener" href="https://claude.ai').replace(/<a class="(lk|g)" href="https/g,'<a target="_blank" rel="noopener" class="$1" href="https');
wr("index.html",h);wr("site.css",rd(H+"/src/site.css"));cp(H+"/img","img");cp(W+"/eagle-fitness/img/w0.webp","img/lib.webp");cp(W+"/eagle-fitness/img/guide.webp","img/guide.webp");
if(PRE)for(const f of["icon.svg","apple-touch.png"])cp(W+"/eagle-app/icons/"+f,"app/icons/"+f);
else{
 cp(W+"/eagle-app","app",n=>n==="server"||n==="README.md");
 /* while the database is not connected the form goes out on WhatsApp */
 wr("app/config.js",`const CONFIG=${JSON.stringify({url:CONFIG.url,key:CONFIG.key,whatsapp:!CONFIG.url,site:"../"})};\n`);
 wr("app/index.html",one(one(rd(W+"/eagle-app/index.html"),"<title>Eagle Fitness booking app</title>","<title>Find a trainer: Eagle Fitness Ahmedabad</title>").replace(/<meta name="claude:search"[^>]*>/,'<meta name="description" content="Send your training requirement to Eagle Fitness Ahmedabad.">').replace(/<section class="intro">[\s\S]*?<\/section>/,'<div id="mark" hidden></div>'),"<h2>Client app</h2>",""));
 wr("app/store.js",one(rd(W+"/eagle-app/store.js"),LIB,"../exercises/"));
 cp(W+"/eagle-fitness","exercises");cp(W+"/posture-guide","posture");
 /* the site is in English: the "explain in Hinglish" box shows only after switching to Hindi */
 const cl=s=>s.replace(/<meta name="claude:search"[^>]*>\n?/,"").replace("</style>","html[lang=en] .hi{display:none}\n</style>");
 wr("exercises/index.html",cl(one(rd(W+"/eagle-fitness/index.html"),POS,"../posture/")).replace(/\$\("#ban"\)\.innerHTML='<p class="banner">Showing(?:[^'\\]|\\.)*';/,""));
 wr("posture/index.html",cl(one(rd(W+"/posture-guide/index.html"),LIB,"../exercises/")));
 wr("robots.txt","User-agent: *\nAllow: /\nSitemap: https://www.eaglefitness.in/sitemap.xml\n");
 wr("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+["","app/","exercises/","posture/"].map(u=>`<url><loc>https://www.eaglefitness.in/${u}</loc></url>`).join("")+"</urlset>\n");
}
console.log("Ready:",OUT);
