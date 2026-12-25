/* The whole app in a browser, against server.js. Needs playwright. SHOTS=folder keeps the pictures */
const { chromium } = require('playwright'), { spawn } = require('child_process');
const O = (process.env.SHOTS || require('os').tmpdir()) + '/', D = __dirname + '/', U = 'http://127.0.0.1:8123/';
(async () => {
  const srv = spawn('node', [D + 'server.js'], { env: { ...process.env, EXP: '30' }, stdio: ['ignore', 'pipe', 'inherit'] });
  await new Promise(r => srv.stdout.once('data', r));
  const b = await chromium.launch();
  const phone = async n => {
    const c = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, serviceWorkers: 'block' });
    const p = await c.newPage(); p.setDefaultTimeout(4000);
    await p.route(/fonts\.g/, r => r.abort());
    p.on('console', m => m.type() === 'error' && process.env.V && console.log(m.text())); p.on('pageerror', e => console.log((bad++, n + ' !! PAGE ERROR ' + e.message)));
    p.on('request', r => { if (/rpc\/(submit|update)/.test(r.url())) count[n] = (count[n] || 0) + 1; });
    await p.goto(U); return p;
  };
  let bad = 0; const is = (n, a, b) => { if (JSON.stringify(a) === JSON.stringify(b)) return console.log('ok |', n); bad++; console.log('!! WRONG', n, JSON.stringify(a), 'should be', JSON.stringify(b)); };
  const knob = q => fetch(U + 'knob?' + q), count = {}, toast = p => p.locator('.toast').last().textContent();
  try {
    const c = await phone('client'), o = await phone('owner');
    const login = async (p, m, w) => { await p.goto(U + '#login'); await p.locator('input[type=email]').fill(m); await p.locator('input[id$="-p"]').fill(w); await p.locator('.login .btn').click(); };
    console.log('demo login shown', await o.evaluate(() => location.hash = 'login').then(() => o.waitForTimeout(300)).then(() => o.locator('.demo').count()));
    await login(o, 'owner@x.test', 'wrong'); await o.waitForTimeout(400); console.log('wrong pw:', await o.locator('[id$="-le"]').textContent());
    await login(o, 'stranger@x.test', 'strangerpass'); await o.waitForTimeout(500); console.log('stranger:', await o.locator('[id$="-le"]').textContent());
    await login(o, 'owner@x.test', 'ownerpass1'); await o.waitForTimeout(600); console.log('owner on', await o.locator('[id$="-le"]').textContent().catch(() => ''), await o.evaluate(() => location.hash), await o.locator('h1').textContent());
    await o.screenshot({ path: O + '1.png' });
    // client form
    await c.locator('[data-a=start]').first().click();
    const fill = (k, v) => c.locator('[id$="-' + k + '"]').fill(v), pick = (k, v) => c.locator('[id$="-' + k + '"]').selectOption(v);
    await fill('name', 'Asha <i>Patel</i>'); await fill('phone', '98250 11111'); await fill('age', '31'); await pick('gender', 'Female'); await pick('area', 'Satellite'); await fill('address', 'B-12 Sample');
    await c.locator('.ft .btn').last().click(); await c.getByText('Weight Loss', { exact: true }).click(); await c.locator('.ft .btn').last().click();
    await c.getByText('Mon', { exact: true }).click(); await pick('time', { index: 2 }); await pick('budget', { index: 1 }).catch(() => {});
    await c.screenshot({ path: O + '2.png', fullPage: false });
    const send = c.locator('.ft .btn').last();
    // offline first, then double tap
    await c.context().setOffline(true); await send.click(); await c.waitForTimeout(400); console.log('offline:', await toast(c), await c.evaluate(() => location.hash));
    await c.context().setOffline(false); await send.dblclick({timeout:3000}); await c.waitForTimeout(700); console.log('sent', await c.evaluate(() => location.hash), 'submit calls', count.client);
    await c.screenshot({ path: O + '3.png' });
    const id = (await c.evaluate(() => location.hash)).split('-')[1];
    // owner gets it by itself within one poll
    const t0 = Date.now(); await o.locator('.lead', { hasText: 'Asha' }).first().waitFor({ timeout: 17000 }); console.log('owner sees it after', Math.round((Date.now() - t0) / 1000) + 's', 'html escaped', await o.locator('.lead i').count() === 0);
    await o.screenshot({ path: O + '4.png' });
    const go = (p, h) => p.evaluate(x => location.hash = x, h).then(() => p.waitForTimeout(400));
    await go(o, 'trainers'); await o.locator('[id$="-tn"]').fill('Mehul'); await o.locator('[data-f=trainer] .btn').click(); await o.waitForTimeout(500); console.log('trainer:', await toast(o));
    await go(o, 'lead-' + id); await o.locator('[data-f=note] input').fill('Kal subah call'); await o.locator('[data-f=note] .btn').click(); await o.waitForTimeout(500); console.log('note:', (await o.locator('.log li').allTextContents()).join(' / '));
    await o.locator('[data-a=assign]').first().click(); await o.locator('.sheet button', { hasText: 'Mehul' }).click(); await o.waitForTimeout(600); console.log('assign:', await toast(o));
    await o.locator('button', { hasText:'Change' }).first().click(); await o.waitForTimeout(300); await o.locator('label',{hasText:'Trial Booked'}).click(); await o.locator('.ft .btn').last().click(); await o.waitForTimeout(700); console.log('status:', await toast(o)); await o.screenshot({ path: O + '5.png' });
    await go(c, 'track-' + id); await c.reload(); await c.waitForTimeout(900); console.log('client sees:', await c.locator('.body h2').first().textContent(), (await c.locator('.body').innerText()).includes('Mehul')); await c.screenshot({ path: O + '6.png' });
    /* many enquiries: pages, search, counts */
    const { Pool } = require('pg'), db = new Pool({ host: '127.0.0.1', port: 5499, user: 'postgres', database: process.env.EFDB });
    await db.query("insert into leads(token,name,phone,age,gender,area,goals,type,days,time,per,dur,budget,status) select gen_random_uuid(),'Bulk '||i,'9800000000',30,'Male','Bopal',array['Weight Loss'],'Online',array['Mon'],'x',1,'x','x','contacted' from generate_series(1,70) i");
    const total = (await db.query('select count(*)::int c from leads')).rows[0].c, rows = () => o.locator('[data-rows] .lead').count();
    let bytes = []; o.on('response', async r => { if (/staff_home/.test(r.url())) bytes.push((await r.body().catch(() => '')).length); });
    await go(o, 'list'); is('first page', [await rows(), await o.locator('.cnt').textContent()], [30, total + ' enquiries']); await o.screenshot({ path: O + 'list.png' });
    await o.locator('[data-a=more]').click(); await o.waitForTimeout(350); is('second page', await rows(), 60);
    await o.locator('[data-a=more]').click(); await o.waitForTimeout(350); is('last page, no button', [await rows(), await o.locator('[data-a=more]').count()], [total, 0]);
    let asked = 0; o.on('request', r => { if (/leads_page/.test(r.url())) asked++; });
    await o.locator('[data-q]').pressSequentially('bulk 7', { delay: 40 }); await o.waitForTimeout(600); is('search: 6 letters, 1 question, 2 found', [asked, await rows()], [1, 2]);
    await o.locator('[data-q]').fill('zzzz'); await o.waitForTimeout(500); is('nothing found', await o.locator('.empty h2').textContent(), 'Nothing found');
    /* slow line: shapes first, then the change shows before the server answers */
    await knob('delay=900'); await o.evaluate(() => location.hash = 'dash'); await o.waitForTimeout(100); await o.locator('[data-a=filter][data-v=all]').first().click(); await o.waitForTimeout(150); is('loading shapes', await o.locator('.sk').count() > 0, true); await o.screenshot({ path: O + 'skel.png' }); await o.waitForTimeout(1100);
    const lid = 'EF' + (await db.query("select id from leads where name='Bulk 9'")).rows[0].id;
    await go(o, 'status-' + lid); await o.waitForTimeout(1900); await o.locator('label', { hasText: 'Confirmed' }).click(); await o.locator('.ft .btn').last().click(); await o.waitForTimeout(150);
    is('change shows at once', [await o.locator('.stat .chip').textContent(), (await db.query('select status from leads where id=' + lid.slice(2))).rows[0].status], ['Confirmed', 'contacted']);
    await o.waitForTimeout(2300); is('and is saved', (await db.query('select status from leads where id=' + lid.slice(2))).rows[0].status, 'confirmed'); await knob('delay=0'); await o.waitForTimeout(1500);
    /* server down: the change goes back and says so */
    await knob('fail=1'); await go(o, 'status-' + lid); await o.locator('label', { hasText: 'Not Interested' }).click(); await o.locator('.ft .btn').last().click(); await o.waitForTimeout(1500);
    is('failed save goes back', [await o.locator('.stat .chip').textContent(), (await toast(o)).startsWith('The status was not saved')], ['Confirmed', true]);
    await o.evaluate(() => dispatchEvent(new Event('online'))); await o.waitForTimeout(1000); is('no-connection strip', await o.locator('.phone.off').count(), 1); await o.screenshot({ path: O + 'off.png' });
    await knob('fail=0'); await o.evaluate(() => dispatchEvent(new Event('online'))); await o.waitForTimeout(500); is('strip goes away', await o.locator('.phone.off').count(), 0);
    await o.waitForTimeout(200); await o.evaluate(() => dispatchEvent(new Event('online'))); await o.waitForTimeout(400); is('nothing new costs under 100 bytes', bytes.at(-1) < 100, true);
    /* health and download */
    await o.evaluate(() => dispatchEvent(new Event('x'))); await go(o, 'health'); is('backup warning', await o.locator('.care.bad').count(), 1); await o.screenshot({ path: O + 'health.png' });
    const [dl] = await Promise.all([o.waitForEvent('download'), o.locator('[data-v=csv]').click()]); const csv = require('fs').readFileSync(await dl.path(), 'utf8'); is('CSV has every enquiry', csv.trim().split('\r\n').length, total + 1);
    await db.query('select private.take_backup()'); await go(o, 'dash'); await go(o, 'health'); is('backup seen', await o.locator('.care.bad').count(), 0);
    await db.end();
    // team
    await go(o, 'team'); await o.locator('[id$="-se"]').fill('staff@x.test'); await o.locator('[id$="-sn"]').fill('Meena'); await o.locator('[data-f=staff] .btn').click(); await o.waitForTimeout(500); console.log('team:', await toast(o)); await o.screenshot({ path: O + '7.png' });
    const s = await phone('staff');  await login(s, 'staff@x.test', 'staffpass1'); await s.waitForTimeout(600); await go(s, 'lead-' + id); console.log('staff delete button', await s.locator('[data-a=del]').count(), 'trainer bin', (await go(s, 'trainers'), await s.locator('[data-a=deltr]').count()), 'team form', (await go(s, 'team'), await s.locator('[data-f=staff]').count()));
    await go(s, 'password'); await s.locator('[id$="-np"]').fill('longenough-22'); await s.locator('[id$="-np2"]').fill('longenough-22'); await s.locator('[data-f=password] .btn').click(); await s.waitForTimeout(500); console.log('password:', await toast(s));
    await go(o, 'team'); await o.locator('[data-a=delst]').last().click(); await o.locator('[data-a=yes]').click(); await o.waitForTimeout(500); await s.reload(); await s.waitForTimeout(900); console.log('removed staff now on', await s.locator('h1').textContent(), 'saved login', await s.evaluate(() => localStorage.getItem('eagle-session')));
    await o.reload(); await o.waitForTimeout(800); console.log('owner still in after reload', await o.evaluate(() => Store?.isIn?.()).catch(() => 'n/a'), await o.locator('h1').textContent());
    await o.locator('[data-a=menu]').click(); await o.waitForTimeout(300); await o.screenshot({ path: O + '8.png' }); await o.locator('[data-a=logout]').click(); await o.waitForTimeout(400); console.log('logout ->', await o.locator('h1').textContent(), await o.evaluate(() => localStorage.getItem('eagle-session')));
    await go(c, 'privacy'); await c.screenshot({ path: O + '9.png' }); console.log('privacy ok', await c.locator('h1').textContent());
  } catch (e) { bad++; console.log('!! FAIL', e.message.slice(0, 600)); }
  await b.close(); srv.kill(); console.log(bad ? 'PROBLEMS ' + bad : 'APP CHECKS PASS'); process.exit(bad ? 1 : 0);
})();
