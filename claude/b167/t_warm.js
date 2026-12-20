// ב167: בדיקת דף החימום אחרי התיקון - Playwright, iPhone 13, הוקים מדומים. הרצה: node t_warm.js
const { chromium, devices } = require('playwright'); const fs = require('fs'); const path = require('path');
const HTML = fs.readFileSync(path.join(__dirname, 'landing_option2_warmup.html'), 'utf8');
let ok = 0, bad = 0; const t = (n, c) => { if (c) ok++; else { bad++; console.log('FAIL', n); } };
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ ...devices['iPhone 13'] }); const pg = await ctx.newPage();
  const errs = [], posts = []; pg.on('pageerror', e => errs.push(e.message));
  await ctx.addInitScript(() => { try { localStorage.setItem('lp2_lead', JSON.stringify({ phone: '0500000000', name: 'בדיקה', lid: 'abc123', ts: 1 })); } catch (e) {} });
  await pg.route('https://local.test/w.html**', r => r.fulfill({ contentType: 'text/html; charset=utf-8', body: HTML }));
  await pg.route(/hook\.eu1\.make\.com/, r => { posts.push({ u: r.request().url(), b: JSON.parse(r.request().postData() || '{}') }); r.fulfill({ status: 200, body: 'Accepted' }); });
  await pg.route('**/*', r => { const u = r.request().url(); if (u.startsWith('https://local.test/w.html') || u.includes('hook.eu1.make.com')) return r.fallback(); r.fulfill({ status: 200, body: '' }); });
  await pg.goto('https://local.test/w.html?marketer=rachel'); await pg.waitForTimeout(800);
  t('no js errors', errs.length === 0); if (errs.length) console.log(errs);
  const g = await pg.evaluate(() => ({ ver: VIDEO_VER, marks: SEC_MARKS, sec: JSON.stringify(state.sec), vt1: vt(1), rec: leadRecord({}) }));
  t('consts', g.ver === 'v1' && g.marks.join() === '3,10,30' && g.vt1 === '');
  t('leadRecord has vver + vt_1..4', g.rec.vver === 'v1' && 'vt_1' in g.rec && 'vt_4' in g.rec && g.rec.vt_1 === '');
  // צפייה: 4 שניות -> סף 3 בלבד
  posts.length = 0; await pg.evaluate(() => noteSec(1, 4.2)); await pg.waitForTimeout(300);
  const tr = posts.filter(p => p.u.includes('4l5p9w')), ing = posts.filter(p => p.u.includes('9nycxwod'));
  t('3s -> track video_s3 with vver', tr.length === 1 && tr[0].b.ev === 'video_s3' && tr[0].b.video === 1 && tr[0].b.sec === 3 && tr[0].b.vver === 'v1');
  t('3s -> ingest with vt_1=3', ing.length === 1 && ing[0].b.vt_1 === '3' && ing[0].b.vver === 'v1' && ing[0].b.phone === '0500000000' && ing[0].b.how === 'video_1_s3');
  // שוב 4 שניות -> כלום (לא נספר פעמיים)
  posts.length = 0; await pg.evaluate(() => noteSec(1, 4.5)); await pg.waitForTimeout(300); t('no repeat', posts.length === 0);
  // קפיצה ל-35 שניות -> 10 ו-30 יחד, סנכרון אחד
  posts.length = 0; await pg.evaluate(() => noteSec(1, 35)); await pg.waitForTimeout(300);
  const evs = posts.filter(p => p.u.includes('4l5p9w')).map(p => p.b.ev);
  t('35s -> s10,s30 and one ingest', evs.join() === 'video_s10,video_s30' && posts.filter(p => p.u.includes('9nycxwod')).length === 1 && posts.find(p => p.u.includes('9nycxwod')).b.vt_1 === '3,10,30');
  // סוף הסרטון -> סנכרון עם end
  posts.length = 0; await pg.evaluate(() => { state.stage = 1; notePct(1, 100); }); await pg.waitForTimeout(300);
  const last = posts.filter(p => p.u.includes('9nycxwod')).pop();
  t('100% -> ingest with end', !!last && last.b.vt_1 === '3,10,30,end' && last.b.video_pct_1 === 100);
  // נשמר ב-localStorage ושורד רענון
  const saved = await pg.evaluate(() => JSON.parse(localStorage.getItem('lp2_warm')).sec[1]); t('saved', saved['3'] === 1 && saved['30'] === 1);
  await pg.reload(); await pg.waitForTimeout(500); posts.length = 0; await pg.evaluate(() => noteSec(1, 40)); await pg.waitForTimeout(300); t('after reload no repeat', posts.length === 0);
  t('video 2 independent', (await pg.evaluate(() => { noteSec(2, 12); return vt(2); })) === '3,10');
  t('no secrets in page', !/Bearer |api_key/i.test(HTML));
  await br.close(); console.log(ok + '/' + (ok + bad) + (bad ? ' FAIL' : ' ok'));
})().catch(e => { console.error(e); process.exit(1); });
