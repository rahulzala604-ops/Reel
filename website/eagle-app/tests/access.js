// Who can do what: run against a throwaway test database.
const { db, run } = require('./server.js');
let bad = 0;
const L = { token: crypto.randomUUID(), name: 'Test Client', phone: '9825000000', age: 30, gender: 'Male', area: 'Satellite', address: 'B-12', goals: ['Weight Loss'], type: 'Home Visit', days: ['Mon'], time: '7:00 – 8:00 AM', per: 1, dur: '60 Minutes', budget: 'x', notes: '' };
const no = async (n, w, q, a) => { try { const r = await as(w, q, a); if (r.rowCount === 0) return console.log('ok 0 rows |', n); bad++; console.log('!! ALLOWED', n, JSON.stringify(r.rows)); } catch (e) { console.log('ok blocked |', n, '|', e.message.slice(0, 70)); } };
const yes = async (n, w, q, a) => { try { const r = await as(w, q, a); console.log('ok works |', n, JSON.stringify(r.rows[0] ?? '').slice(0, 110)); } catch (e) { bad++; console.log('!! FAIL', n, e.message); } };
const is = (n, a, b) => { if (JSON.stringify(a) === JSON.stringify(b)) return console.log('ok |', n); bad++; console.log('!! WRONG', n, JSON.stringify(a), 'should be', JSON.stringify(b)); };
const id = {};
const as = (w, q, a) => w === 'anon' ? run('anon', '', q, a) : run('authenticated', id[w], q, a);
const S = 'select submit_lead($1) v', lead = o => [JSON.stringify({ ...L, token: crypto.randomUUID(), ...o })];
(async () => {
  for (const r of (await db.query('select id,email from auth.users')).rows) id[r.email.split('@')[0]] = r.id;
  await db.query("insert into staff(user_id,name,role) values($1,'Owner','owner')", [id.owner]);
  await yes('visitor submits', 'anon', S, [JSON.stringify(L)]);
  await yes('same token again gives same id', 'anon', S, [JSON.stringify(L)]);
  console.log('rows', (await db.query('select count(*)::int c from leads')).rows[0].c);
  is('visitor tracks own', (await as('anon', 'select track_leads($1) v', [[L.token]])).rows[0].v.length, 1);
  is('wrong token gives nothing', (await as('anon', 'select track_leads(array[gen_random_uuid()]) v')).rows[0].v.length, 0);
  for (const t of ['leads', 'lead_log', 'trainers', 'staff']) for (const w of ['anon', 'stranger']) await no(w + ' reads ' + t, w, 'select * from public.' + t);
  await no('visitor inserts directly', 'anon', "insert into leads(token,name) values(gen_random_uuid(),'x')");
  for (const f of ['staff_home()', 'leads_page()', 'lead_one(1001)', 'export_all()', 'health()']) await no('visitor ' + f, 'anon', 'select ' + f);
  for (const f of ['export_all()', 'health()']) await no('stranger ' + f, 'stranger', 'select ' + f);
  is('stranger dashboard is empty', (await as('stranger', 'select staff_home() v')).rows[0].v, { me: null });
  is('stranger list is empty', (await as('stranger', 'select leads_page() v')).rows[0].v.rows, []);
  is('stranger client page is empty', (await as('stranger', 'select lead_one(1001) v')).rows[0].v, null);
  await no('visitor update_lead', 'anon', "select update_lead(1001,'{\"status\":\"lost\"}')");
  await no('stranger update', 'stranger', "select update_lead(1001,'{\"status\":\"lost\"}')");
  await no('stranger joins staff', 'stranger', "insert into staff values(auth.uid(),'x','owner')");
  await no('stranger add_staff', 'stranger', "select add_staff('stranger@x.test','x','owner')");
  await no('stranger note', 'stranger', "select add_note(1001,'x')");
  await no('visitor private function', 'anon', 'select private.is_staff()');
  await no('bad phone', 'anon', S, lead({ phone: '12345' }));
  await no('age 900', 'anon', S, lead({ age: 900 }));
  await no('huge note', 'anon', S, lead({ notes: 'x'.repeat(5000) }));
  await no('empty goals', 'anon', S, lead({ goals: [] }));
  await no('no token', 'anon', S, lead({ token: null }));
  await no('missing phone', 'anon', S, lead({ phone: null }));
  await yes('second', 'anon', S, lead({}));
  await yes('third', 'anon', S, lead({}));
  await no('fourth with same phone', 'anon', S, lead({}));
  await yes('owner adds staff', 'owner', "select add_staff('STAFF@x.test','Meena','staff')");
  await no('owner adds unknown email', 'owner', "select add_staff('nobody@x.test','x','staff')");
  await yes('staff status', 'staff', "select update_lead(1001,'{\"status\":\"trial\",\"trial\":\"2026-12-25T01:30:00Z\"}')");
  await yes('staff note', 'staff', "select add_note(1001,'kal call')");
  await yes('staff adds trainer', 'staff', "select add_trainer('Asha','Satellite','Yoga')");
  await yes('staff assigns', 'staff', "select update_lead(1001,'{\"trainer\":\"1\"}')");
  await no('staff removes enquiry', 'staff', 'select delete_lead(1001)');
  await no('staff removes trainer', 'staff', 'select remove_trainer(1)');
  await no('staff makes self owner', 'staff', "update staff set role='owner'");
  await no('staff add_staff', 'staff', "select add_staff('stranger@x.test','x','staff')");
  await no('staff edits phone', 'staff', "update leads set phone='9999999999'");
  await no('staff forges history', 'staff', "insert into lead_log(lead_id,note,by_user) values(1001,'x',null)");
  await no('bad status', 'staff', "select update_lead(1001,'{\"status\":\"zzz\"}')");
  for (const f of ['export_all()', 'health()']) await no('staff ' + f, 'staff', 'select ' + f);
  await no('staff reads backups', 'staff', 'select * from private.backups');
  const get = async (w, q, a) => (await as(w, 'select ' + q + ' v', a)).rows[0].v;
  const home = await get('staff', 'staff_home()'), one = await get('staff', 'lead_one(1001)'), page = await get('staff', 'leads_page()');
  if (JSON.stringify([home, one, page]).includes(L.token)) { bad++; console.log('!! token visible to staff'); }
  is('counts', home.counts, { new: 2, trial: 1 });
  is('history', one.log.map(x => x.s || x.t), ['new', 'trial', 'kal call', 'Trainer assigned: Asha']);
  is('nothing new = short answer', Object.keys(await get('staff', 'staff_home($1)', [home.v])), ['v']);
  await as('staff', "select add_note(1001,'x','11111111-1111-4111-8111-111111111111')"); await as('staff', "select add_note(1001,'x','11111111-1111-4111-8111-111111111111')");
  is('same note twice is stored once', (await get('staff', 'lead_one(1001)')).log.length, 5);
  is('a note counts as new', (await get('staff', 'staff_home($1)', [home.v])).v !== home.v, true);

  // text that tries to be SQL stays text
  const evil = "x'); drop table leads;--";
  await yes('odd name is stored as text', 'anon', S, lead({ name: evil, phone: '9825000001' }));
  is('found by that text', (await get('staff', 'leads_page(q=>$1)', [evil])).rows[0].name, evil);
  for (const q of ["' or 1=1--", '%', '_', '\\']) is('search ' + q + ' matches nothing', (await get('staff', 'leads_page(q=>$1)', [q])).rows.length, 0);

  // 65 enquiries, page by page: every one once, newest first
  await db.query("insert into leads(token,name,phone,age,gender,area,goals,type,days,time,per,dur,budget,status) select gen_random_uuid(),'Bulk '||i,'9800000000',30,'Male','Bopal',array['Weight Loss'],'Online',array['Mon'],'x',1,'x','x','contacted' from generate_series(1,65) i");
  let ids = [], before = null, d, pages = 0;
  do { d = await get('staff', 'leads_page($1,null,$2)', ['contacted', before]); ids.push(...d.rows.map(r => r.id)); before = ids.at(-1); pages++; if (pages === 1) is('total', d.total, 65); } while (d.more && pages < 9);
  is('3 pages, 65 rows, none twice, newest first', [pages, ids.length, new Set(ids).size, ids.every((x, i) => !i || x < ids[i - 1])], [3, 65, 65, true]);
  is('page size has a limit', (await get('staff', "leads_page(lim=>100000)")).rows.length <= 120, true);

  // limits per network and at the same moment
  const net = (h, o) => run('anon', '', S, lead(o), h);
  let n = 0; for (let i = 0; i < 22; i++) try { await net({ 'cf-connecting-ip': '203.0.113.9' }, { phone: '97000000' + String(10 + i) }); n++; } catch (e) {}
  is('20 an hour from one network', n, 20);
  is('address is not stored', (await db.query("select count(*)::int c from private.hits where k like '%203%.%'")).rows[0].c, 0);
  const all = await Promise.allSettled([...Array(8)].map(() => net({}, { phone: '9711111111' })));
  is('8 at the same moment, 3 get in', all.filter(x => x.status === 'fulfilled').length, 3);
  const t = crypto.randomUUID(), same = await Promise.all([1, 2, 3].map(() => net({}, { phone: '9722222222', token: t })));
  is('same request 3 times at once = one enquiry', new Set(same.map(r => r.rows[0].v.id)).size, 1);

  // measurements: strangers cannot fill it with rubbish
  await as('anon', 'select log_calls($1)', [JSON.stringify({ calls: [{ fn: 'submit_lead', ms: 120, status: 200 }, { fn: 'submit_lead', ms: 900, status: 0 }, { fn: 'DROP TABLE', ms: 1, status: 200 }, { fn: 'x', ms: 'abc', status: 200 }] })]);
  const h = await get('owner', 'health()'); is('only good lines counted', [h.calls.length, h.calls[0].n, h.calls[0].bad], [1, 2, 1]);

  // backup, damage, restore
  await db.query('select private.take_backup()');
  const sum = async () => (await db.query("select (select count(*)::int from leads) l,(select count(*)::int from lead_log) g,(select md5(string_agg(x::text,'|' order by id)) from leads x) m,(select md5(string_agg(x::text,'|' order by id)) from lead_log x) k")).rows[0], a = await sum();
  await as('owner', 'select delete_lead(1001)'); await as('owner', 'select remove_trainer(1)'); await db.query('delete from leads where id>1030');
  is('damage done', (await sum()).l < a.l, true);
  await db.query('select private.restore_day(current_date)');
  is('restore brings back every row and history exactly', await sum(), a);
  const nid = (await as('anon', S, lead({ phone: '9733333333' }))).rows[0].v.id; is('new number after restore is new', +nid.slice(2) > Math.max(...ids), true);
  is('history works again after restore', (await get('owner', 'lead_one(' + nid.slice(2) + ')')).log.length, 1);
  is('owner download is complete', (await get('owner', 'export_all()')).leads.length, a.l + 1);
  console.log('client sees', JSON.stringify((await as('anon', 'select track_leads($1) v', [[L.token]])).rows[0].v));
  await no('owner removes self', 'owner', "select remove_staff('" + id.owner + "')");
  await yes('owner removes staff', 'owner', "select remove_staff('" + id.staff + "')");
  await no('removed staff reads', 'staff', 'select * from leads');
  await yes('owner removes one test enquiry', 'owner', 'select delete_lead(1001)');
  await yes('owner adds second trainer', 'owner', "select add_trainer('B','','')");
  console.log(bad ? 'PROBLEMS ' + bad : 'ALL CHECKS PASS');
  process.exit(bad ? 1 : 0);
})();
