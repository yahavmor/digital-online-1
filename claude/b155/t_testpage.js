/* ב155.2: בדיקת דף הבדיקה לבן - נטען מהאתר, סימון בדיקה, שום בקשה ל-Make/GTM/פיקסל, זרימה מלאה עד הוואטסאפ. שימוש: node t_testpage.js <landing-pages dir> <file.html> */
const { chromium, devices } = require('playwright'); const fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2]), name = process.argv[3]; let pass = 0, fail = 0;
const ok = (c, m) => { c ? pass++ : fail++; console.log((c ? 'PASS ' : 'FAIL ') + m); };
(async () => {
  const br = await chromium.launch(); const c = await br.newContext({ ...devices['iPhone 13'], locale: 'he-IL' }); const p = await c.newPage();
  const ext = [], errs = []; p.on('pageerror', e => errs.push(String(e)));
  await c.route('**/*', r => {
    const u = new URL(r.request().url());
    if (u.hostname === 'funnel.digitalonline.co.il') {
      const f = path.join(dir, u.pathname.replace('/landing-pages/', '')); const sh = path.join(dir, '..', 'shared', path.basename(u.pathname));
      if (u.pathname.startsWith('/shared/') && fs.existsSync(sh)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: fs.readFileSync(sh) });
      if (u.pathname === '/marketers/marketers.json') return r.fulfill({ status: 200, contentType: 'application/json', body: '{}' });
      if (fs.existsSync(f)) return r.fulfill({ status: 200, contentType: /\.mp4$/.test(f) ? 'video/mp4' : /\.jpg$/.test(f) ? 'image/jpeg' : 'text/html; charset=utf-8', body: fs.readFileSync(f) });
      return r.fulfill({ status: 404, body: 'nf' });
    }
    if (/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) return r.fulfill({ status: 200, contentType: 'text/css', body: '' });
    ext.push(u.hostname + u.pathname); return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
  });
  await p.goto('https://funnel.digitalonline.co.il/landing-pages/' + name, { waitUntil: 'load' }); await p.waitForTimeout(600);
  ok(await p.isVisible('.pv-badge') && (await p.innerText('.pv-badge')).includes('גרסה לבדיקה'), 'דף בדיקה: סימון בדיקה גלוי');
  ok(await p.isVisible('.stage[data-stage="1"] video') && await p.$eval('.stage[data-stage="1"] video source, .stage[data-stage="1"] video', v => (v.currentSrc || v.src || v.getAttribute('src') || '').includes('w38_1_v1_720p.mp4')), 'דף בדיקה: הסרטון של שלב 1 נטען מאותה תיקייה');
  ok((await p.$eval('html', h => h.innerHTML)).includes('name="robots" content="noindex"'), 'דף בדיקה: noindex');
  for (const n of [2, 3, 4]) { await p.click(`.stage[data-stage="${n - 1}"] .btn-next[data-next="${n}"]`); await p.waitForTimeout(250); }
  ok(await p.isVisible('.stage[data-stage="4"]') && !/בן/.test(await p.innerText('.stage[data-stage="4"]')), 'דף בדיקה: שלב 4 בלי השם של בן');
  await p.click('.stage[data-stage="4"] .btn-next.cta[data-cta="bottom"]'); await p.waitForTimeout(250);
  ok(await p.isVisible('#cPhone') && (await p.innerText('.call-title')) === 'שיחת היכרות קצרה איתנו', 'דף בדיקה: בלי פרטי ליד - מבקשים טלפון, כותרת "שיחת היכרות קצרה איתנו"');
  await p.click('#times .time.wide'); await p.fill('#cPhone', '0500000000'); await p.click('#confirmBtn'); await p.waitForTimeout(500);
  ok(await p.isVisible('#successMsg.on') && await p.isVisible('#quizIntro.on'), 'דף בדיקה: אישור -> הודעה + מסך הפתיחה של השאלון');
  await p.click('#quizStartBtn'); await p.waitForTimeout(200);
  for (let i = 0; i < 6; i++) { await p.click('#qOpts .opt >> nth=0'); await p.waitForTimeout(450); }
  ok(await p.isVisible('#quizDone.on') && await p.isVisible('#waBtn'), 'דף בדיקה: 6 תשובות -> תודה על השיתוף + כפתור הקבוצה השקטה');
  ok(ext.length === 0, 'דף בדיקה: שום בקשה החוצה (Make, GTM, פיקסל): ' + JSON.stringify(ext.slice(0, 5)));
  ok(errs.length === 0, 'דף בדיקה: 0 שגיאות JS ' + JSON.stringify(errs));
  await p.screenshot({ path: path.join(__dirname, 'shots', 'testpage_done.png'), fullPage: true });
  await br.close(); console.log(`${pass}/${pass + fail}`); process.exit(fail ? 1 : 0);
})();
