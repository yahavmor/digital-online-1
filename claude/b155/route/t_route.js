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
  ok(ja - i === 0 && jb - i === 3 && /WARMUP_SHARE = 0;/.test(a[i]) && /WARMUP_MARKETERS/.test(b.slice(i, jb + 1).join('\n')), 'הדף הבנוי שונה מהדף החי רק בבלוק הניתוב (שורה אחת -> 4 שורות)');
  // 2. קרלין -> משפך הסרטונים
  for (const q of ['marketer=karlen&utm_source=fb&utm_medium=affiliate_leads', 'marketer=karlin', 'marketer=KARLEN', 'aff=karlin']) {
    const r = await lead(browser, q);
    ok(r.final === 'landing_option2_warmup.html', `${q}: אחרי הטופס -> משפך הסרטונים (${r.final})`);
    ok(r.ing.length && r.ing[0].body.variant === 'warmup' && r.ing[0].body.marketer === 'karlen' && r.ing[0].body.stage === 1, `${q}: קליטה שלב 1 variant=warmup marketer=karlen`);
    ok(r.alert && r.alert.body.variant === 'warmup' && r.alert.body.marketer === 'karlen', `${q}: התראה variant=warmup marketer=karlen`);
    ok(r.pre && /mk=karl(en|in)/.test(r.pre.body.x) && /v=warmup/.test(r.pre.body.x), `${q}: pre_lead x=${r.pre && r.pre.body.x} (mk כמו בקישור - התנהגות ב156.1 הקיימת)`);
    ok(!/phone=|email=/.test(r.url) && /(marketer|aff)=/i.test(r.url), `${q}: הכתובת של המשפך בלי טלפון/מייל, עם הפרמטרים`);
    ok(r.errs.length === 0, `${q}: בלי שגיאות JS (${r.errs.join('; ')})`);
    if (q === 'marketer=karlin' || q === 'aff=karlin') ok(r.ing.some(x => x.body.stage_label === 'warm_1' && x.body.variant === 'warmup' && x.body.marketer === 'karlen'), `${q}: משפך הסרטונים נטען ושלח שלב warm_1 למאגר (h1: ${r.h1.slice(0, 40)})`);
  }
  // 3. רחל וכל השאר -> המסלול הרגיל (סרטון/משפך 6), אף פעם לא warmup
  const seen = {};
  for (let k = 0; k < 10; k++) { const r = await lead(browser, 'marketer=rachel&utm_source=fb'); seen[r.final] = (seen[r.final] || 0) + 1;
    if (k === 0) { ok(r.ing[0] && r.ing[0].body.marketer === 'rachel' && r.ing[0].body.variant !== 'warmup', `rachel: קליטה marketer=rachel variant=${r.ing[0] && r.ing[0].body.variant}`); ok(r.errs.length === 0, 'rachel: בלי שגיאות JS'); } }
  ok(!seen['landing_option2_warmup.html'] && seen['landing_option2_call.html'] && seen['two-page-funnel-1.html'], 'rachel x10: רק סרטון/משפך 6, שניהם מופיעים, בלי warmup: ' + JSON.stringify(seen));
  for (const q of ['marketer=amir', 'marketer=yahav&utm_source=sms', '']) { const r = await lead(browser, q); ok(r.final !== 'landing_option2_warmup.html' && r.errs.length === 0, `${q || '(בלי משווק)'}: מסלול רגיל (${r.final})`); }
  // 4. lp2v= עדיין כופה
  let r = await lead(browser, 'marketer=karlen&lp2v=video'); ok(r.final === 'landing_option2_call.html' && r.ing[0].body.variant === 'video', 'karlen&lp2v=video: נכפה סרטון');
  r = await lead(browser, 'marketer=rachel&lp2v=warmup'); ok(r.final === 'landing_option2_warmup.html' && r.ing[0].body.variant === 'warmup', 'rachel&lp2v=warmup: נכפה משפך הסרטונים (בדיקות)');
  await browser.close();
  console.log(`\n${pass}/${pass + fail}`); process.exit(fail ? 1 : 0);
})();
