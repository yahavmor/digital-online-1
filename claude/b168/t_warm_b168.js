// ב168: כניסה מהמייל עם lid - הדף משלים פרטים מ-Make ומסנכרן. הרצה: node t_warm_b168.js
const { chromium, devices } = require('playwright'); const fs = require('fs'); const path = require('path');
const HTML = fs.readFileSync(path.join(__dirname, 'landing_option2_warmup.html'), 'utf8');
let ok = 0, bad = 0; const t = (n, c) => { if (c) ok++; else { bad++; console.log('FAIL', n); } };
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ ...devices['iPhone 13'] }); const pg = await ctx.newPage();
  const errs = [], posts = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.route('**/*', r => { const u = r.request().url();
    if (u.startsWith('https://local.test/w.html')) return r.fulfill({ contentType: 'text/html; charset=utf-8', body: HTML });
    if (u.includes('hook.eu1.make.com')) { const b = JSON.parse(r.request().postData() || '{}'); posts.push({ u, b });
      if (u.includes('9x64jvj7')) return r.fulfill({ contentType: 'application/json', body: JSON.stringify(b.lid === 'abcdefabcdefabcdefabcdef' ? { ok: true, phone: '0500000000', name: 'בדיקה', email: 'x@y.z', marketer: 'rachel', lid: b.lid } : { ok: false }) });
      return r.fulfill({ status: 200, body: 'Accepted' }); }
    r.fulfill({ status: 200, body: '' }); });
  // 1) מהמייל, lid תקין, בלי פרטים מקומיים
  await pg.goto('https://local.test/w.html?lid=abcdefabcdefabcdefabcdef&marketer=rachel&utm_source=mail'); await pg.waitForTimeout(700);
  t('no js errors', errs.length === 0); if (errs.length) console.log(errs);
  const res = posts.filter(p => p.u.includes('9x64jvj7')); t('resolve called once with lid', res.length === 1 && res[0].b.lid === 'abcdefabcdefabcdefabcdef');
  const ld = await pg.evaluate(() => ({ phone: lead.phone, lid: lead.lid, src: lead.src, mk: mkCode })); t('lead filled, same lid, marketer kept', ld.phone === '0500000000' && ld.lid === 'abcdefabcdefabcdefabcdef' && ld.src === 'guide_mail' && ld.mk === 'rachel');
  const ing = posts.filter(p => p.u.includes('9nycxwod')); t('synced to 148094 as mail_open with phone', ing.length >= 1 && ing[0].b.how === 'mail_open' && ing[0].b.phone === '0500000000' && ing[0].b.lid === 'abcdefabcdefabcdefabcdef');
  t('track mail_resolved', posts.some(p => p.u.includes('4l5p9w') && p.b.ev === 'mail_resolved'));
  t('saved locally', (await pg.evaluate(() => JSON.parse(localStorage.getItem('lp2_lead')).phone)) === '0500000000');
  // 2) רענון - לא שואל שוב (כבר יש טלפון)
  posts.length = 0; await pg.reload(); await pg.waitForTimeout(500); t('no resolve on reload', !posts.some(p => p.u.includes('9x64jvj7')));
  // 3) lid לא מוכר - הדף עובד רגיל, בלי פרטים
  await ctx.clearCookies(); const pg2 = await ctx.newPage(); await pg2.addInitScript(() => { localStorage.clear(); sessionStorage.clear(); });
  await pg2.route('**/*', r => { const u = r.request().url(); if (u.startsWith('https://local.test/w.html')) return r.fulfill({ contentType: 'text/html; charset=utf-8', body: HTML });
    if (u.includes('9x64jvj7')) return r.fulfill({ contentType: 'application/json', body: '{"ok":false}' }); r.fulfill({ status: 200, body: '' }); });
  await pg2.goto('https://local.test/w.html?lid=000000000000000000000000&marketer=amir'); await pg2.waitForTimeout(500);
  t('unknown lid: no phone, page still shows stage 1', !(await pg2.evaluate(() => lead.phone)) && !!(await pg2.$('body')));
  // 4) בלי lid - לא שואל בכלל
  const pg3 = await ctx.newPage(); const calls = []; await pg3.route('**/*', r => { const u = r.request().url(); if (u.startsWith('https://local.test/w.html')) return r.fulfill({ contentType: 'text/html; charset=utf-8', body: HTML }); if (u.includes('9x64jvj7')) calls.push(1); r.fulfill({ status: 200, body: '' }); });
  await pg3.goto('https://local.test/w.html?marketer=amir'); await pg3.waitForTimeout(400); t('no lid: resolve not called', calls.length === 0);
  await br.close(); console.log(ok + '/' + (ok + bad) + (bad ? ' FAIL' : ' ok'));
})().catch(e => { console.error(e); process.exit(1); });
