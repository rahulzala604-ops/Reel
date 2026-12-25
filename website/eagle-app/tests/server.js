// Test server only: answers like Supabase's login and rpc endpoints, on a local Postgres.
const { Pool } = require('pg'), http = require('http'), fs = require('fs'), path = require('path'), crypto = require('crypto');
const db = new Pool({ host: '127.0.0.1', port: +(process.env.PGPORT || 5499), user: 'postgres', database: process.env.EFDB });
const tok = new Map(), ref = new Map();
const APP = path.join(__dirname, '..') + '/';
const T = { html: 'text/html', js: 'text/javascript', css: 'text/css', webp: 'image/webp', svg: 'image/svg+xml', png: 'image/png', webmanifest: 'application/json' };
async function run(role, sub, sql, a, head) {
  const c = await db.connect();
  try {
    await c.query('begin');
    await c.query("select set_config('request.sub',$1,true)", [sub || '']);
    await c.query("select set_config('request.headers',$1,true)", [JSON.stringify(head || {})]);
    await c.query('set local role ' + role);
    const r = await c.query(sql, a);
    await c.query('commit');
    return r;
  } catch (e) { await c.query('rollback'); throw e; } finally { c.release(); }
}
module.exports = { db, run };
/* what a test can ask for: slow or failing answers */
const knob = { delay: 0, fail: 0, hang: 0 };
function give(id) {
  const a = crypto.randomUUID(), r = crypto.randomUUID();
  tok.set(a, id); ref.set(r, id);
  return { access_token: a, refresh_token: r, expires_in: +(process.env.EXP || 3600) };
}
async function handle(q, s, b) {
  const J = (c, o) => { s.writeHead(c, { 'content-type': 'application/json' }); s.end(o === undefined ? '' : JSON.stringify(o)); };
  const u = q.url;
  if (u.startsWith('/knob?')) { new URLSearchParams(u.slice(6)).forEach((v, k) => knob[k] = +v); return J(200, knob); }
  if (/^\/(rest|auth)/.test(u)) { if (knob.hang) return; if (knob.fail) return J(503, {}); if (knob.delay) await new Promise(r => setTimeout(r, knob.delay)); }
  let j = {};
  try { j = JSON.parse(b || '{}'); } catch (e) {}
  const bt = (q.headers.authorization || '').slice(7), sub = tok.get(bt);
  try {
    if (u.startsWith('/auth/v1/token?grant_type=password')) {
      const r = await db.query('select id from auth.users where email=$1 and pw=$2', [j.email, j.password]);
      return r.rows[0] ? J(200, give(r.rows[0].id)) : J(400, { error_code: 'invalid_credentials' });
    }
    if (u.startsWith('/auth/v1/token')) {
      const id = ref.get(j.refresh_token); ref.set(j.refresh_token, null);
      return id ? J(200, give(id)) : J(400, { error_code: 'refresh_token_not_found' });
    }
    if (u.startsWith('/auth/v1/logout')) { tok.set(bt, null); return J(204); }
    if (u.startsWith('/auth/v1/user')) {
      if (!sub) return J(401, {});
      await db.query('update auth.users set pw=$1 where id=$2', [j.password, sub]);
      return J(200, {});
    }
    if (u.startsWith('/rest/v1/rpc/')) {
      if (bt && !sub) return J(401, { code: 'PGRST301' });
      const f = u.slice(13).replace(/\W/g, ''), k = Object.keys(j);
      const args = k.map((x, i) => '"' + x.replace(/\W/g, '') + '"=>$' + (i + 1)).join();
      const r = await run(sub ? 'authenticated' : 'anon', sub, 'select to_json(public.' + f + '(' + args + ')) v', k.map(x => j[x] && typeof j[x] === 'object' && !Array.isArray(j[x]) ? JSON.stringify(j[x]) : j[x]));
      return J(200, r.rows[0].v);
    }
  } catch (e) { return J(e.code === '42501' ? (sub ? 403 : 401) : 400, { code: e.code, message: e.message }); }
  const p = u.split('?')[0];
  if (p === '/config.js') { s.writeHead(200, { 'content-type': T.js }); return s.end('const CONFIG={url:location.origin+"/",key:"pub"};'); }
  const f = path.join(APP, p === '/' ? 'index.html' : p);
  if (!f.startsWith(APP) || !fs.existsSync(f)) { s.writeHead(404); return s.end(); }
  s.writeHead(200, { 'content-type': T[f.split('.').pop()] || 'text/plain' });
  s.end(fs.readFileSync(f));
}
if (require.main === module) http.createServer((q, s) => { let b = ''; q.on('data', d => b += d); q.on('end', () => handle(q, s, b)); }).listen(+(process.env.PORT || 8123), () => console.log('up'));
