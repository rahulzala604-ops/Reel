/* Opens the app without internet. Change V whenever you upload new files. */
const V="eagle-2",F=["./","index.html","app.css","icons.js","config.js","store.js","live.js","app.js","hero.webp","icons/icon-192.png"];
addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(F)));skipWaiting()});
addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith("eagle-")&&x!==V).map(x=>caches.delete(x)))).then(()=>clients.claim())));
addEventListener("fetch",e=>{const u=new URL(e.request.url);if(e.request.method!=="GET"||u.origin!==location.origin)return;
 e.respondWith(fetch(e.request).then(r=>{if(r.ok){const c=r.clone();caches.open(V).then(k=>k.put(e.request,c))}return r}).catch(()=>caches.match(e.request).then(r=>r||caches.match("index.html"))))});
