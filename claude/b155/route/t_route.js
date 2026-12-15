/* ב155.1 - בדיקת Playwright לניתוב לפי משווק בדף המקדים (הכול מדומה: הדפים מוגשים מהתיקייה, כל הוק של Make נתפס, שום בקשה לא יוצאת).
   שימוש: node t_route.js <work dir> <live landing_option2_pre.html> */
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2] || 'work');
const live = fs.readFileSync(process.argv[3], 'utf8');
const file = n => fs.readFileSync(path.join(dir, n));
let pass = 0, fail = 0;
function ok(c, m) { (c ? pass++ : fail++); console.log((c ? 'PASS ' : 'FAIL ') + m); }
const BASE = 'https://funnel.digitalonline.co.il/landing-pages/';
async function lead(browser, qs) {
  const calls = [], errs = [];
  const c = await browser.newContext({ ...devices['iPhone 13'], locale: 'he-IL' });
  const p = await c.newPage(); p.on('pageerror', e => errs.push(String(e)));
  await c.route('**/*', r => {
    const u = new URL(r.request().url());
    if (u.hostname === 'funnel.digitalonline.co.il') {
      const n = u.pathname.split('/').pop();
      if (/^landing_option2(_warmup|_pre|_call)?\.html$/.test(n) || n === 'two-page-funnel-1.html') return r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: file(n) });
      if (/^\/shared\/(pixels|params)\.js$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: file(n) });
      if (u.pathname === '/marketers/marketers.json') return r.fulfill({ status: 200, contentType: 'application/json', body: file('marketers.json') });
      if (u.pathname === '/landing-pages/img/b156_banner.jpg') return r.fulfill({ status: 200, contentType: 'image/jpeg', body: file('img/b156_banner.jpg') });
      if (/\.(js|mp4|vtt|jpg|png)$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
      return r.fulfill({ status: 200, contentType: 'text/html', body: '<html><body>stub</body></html>' });
    }
    if (u.hostname.endsWith('make.com')) {
      const pd = r.request().postData() || ''; let body;
      try { body = JSON.parse(pd); } catch (e) { body = Object.fromEntries(new URLSearchParams(pd)); }
      calls.push({ hook: u.pathname.slice(1, 9), body }); return r.fulfill({ status: 200, contentType: 'application/json', body: '{}' });
    }
    return r.fulfill({ status: 204, body: '' });
  });
  await p.goto(BASE + 'landing_option2_pre.html?' + qs, { waitUntil: 'load' }); await p.waitForTimeout(400);
  await p.evaluate(() => openPopup()); await p.waitForTimeout(150);
  await p.fill('#fName', 'בדיקה'); await p.fill('#fPhone', '0500000155'); await p.fill('#fEmail', 'b155@example.com'); await p.check('#legalBox');
  await p.evaluate(() => submitForm()); await p.waitForTimeout(1800);
  const url = p.url(); const final = url.split('/').pop().split('?')[0];
  const ing = calls.filter(x => x.hook === '9nycxwod'); const alert = calls.find(x => x.hook === '78f809ms'); const pre = calls.find(x => x.body && x.body.ev === 'pre_lead');
  const h1 = await p.$eval('h1', e => e.textContent.trim()).catch(() => '');
  await c.close();
  return { qs, final, url, ing, alert, pre, errs, h1 };
}
(async () => {
  const browser = await chromium.launch();
  // 1. הפאטץ' נוגע רק בבלוק הניתוב
  const built = fs.readFileSync(path.join(dir, 'landing_option2_pre.html'), 'utf8');
  const a = live.split('\n'), b = built.split('\n'); let i = 0; while (i < a.length && a[i] === b[i]) i++;
  let ja = a.length - 1, jb = b.length - 1; while (ja > i && jb > i && a[ja] === b[jb]) { ja--; jb--; }
  ok(ja - i === 0 && jb - i === 2 && /WARMUP_SHARE = 0;/.test(a[i]) && /WARMUP_SHARE = 1;/.test(b.slice(i, jb + 1).join('\n')), 'הדף הבנוי שונה מהדף החי רק בבלוק הניתוב (שורה אחת -> 3 שורות)');
  // 2. כל הלידים מהדף המקדים -> משפך הסרטונים (קרלין, הכינוי, רחל, סמס של יהב, בלי משווק)
  for (const q of ['marketer=karlen&utm_source=fb&utm_medium=affiliate_leads', 'marketer=karlin', 'marketer=rachel&utm_source=fb', 'marketer=yahav&utm_source=sms&utm_medium=sms&utm_campaign=closed_deals&utm_content=1512_pre', '']) {
    const r = await lead(browser, q); const mk = /karl/.test(q) ? 'karlen' : /rachel/.test(q) ? 'rachel' : /yahav/.test(q) ? 'yahav' : '';
    const lbl = q || '(בלי משווק)';
    ok(r.final === 'landing_option2_warmup.html', `${lbl}: אחרי הטופס -> משפך הסרטונים (${r.final})`);
    ok(r.ing.length && r.ing[0].body.variant === 'warmup' && (r.ing[0].body.marketer || '') === mk && r.ing[0].body.stage === 1, `${lbl}: קליטה שלב 1 variant=warmup marketer=${mk || '(ריק)'}`);
    ok(r.alert && r.alert.body.variant === 'warmup' && (r.alert.body.marketer || '') === mk, `${lbl}: התראה variant=warmup marketer=${mk || '(ריק)'}`);
    ok(r.pre && /v=warmup/.test(r.pre.body.x) && (!mk || /mk=/.test(r.pre.body.x)), `${lbl}: pre_lead x=${r.pre && r.pre.body.x}`);
    ok(!/phone=|email=/.test(r.url), `${lbl}: הכתובת של המשפך בלי טלפון/מייל`);
    ok(r.errs.length === 0, `${lbl}: בלי שגיאות JS (${r.errs.join('; ')})`);
    ok(r.ing.some(x => x.body.stage_label === 'warm_1' && x.body.variant === 'warmup' && (x.body.marketer || '') === mk), `${lbl}: משפך הסרטונים נטען ושלח warm_1 עם marketer=${mk || '(ריק)'} (h1: ${r.h1.slice(0, 30)})`);
  }
  // 3. רענון/חזרה: הזרוע נשמרת; 5 לידים של רחל - תמיד warmup
  const seen = {}; for (let k = 0; k < 5; k++) { const r = await lead(browser, 'marketer=rachel'); seen[r.final] = (seen[r.final] || 0) + 1; }
  ok(Object.keys(seen).join() === 'landing_option2_warmup.html', 'rachel x5: תמיד משפך הסרטונים: ' + JSON.stringify(seen));
  // 4. lp2v= עדיין כופה את המסלול הרגיל (בדיקות)
  let r = await lead(browser, 'marketer=karlen&lp2v=video'); ok(r.final === 'landing_option2_call.html' && r.ing[0].body.variant === 'video', 'karlen&lp2v=video: נכפה דף הסרטון');
  r = await lead(browser, 'marketer=rachel&lp2v=funnel6'); ok(r.final === 'two-page-funnel-1.html' && r.ing[0].body.variant === 'funnel6', 'rachel&lp2v=funnel6: נכפה משפך 6');
  await browser.close();
  console.log(`\n${pass}/${pass + fail}`); process.exit(fail ? 1 : 0);
})();
