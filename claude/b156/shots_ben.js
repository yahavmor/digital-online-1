/* ב156/ב155: צילומי מסך בגודל טלפון לתצוגה מקדימה לבן. הכול מדומה: הדפים מוגשים מהתיקייה work/, כל הוק של Make נתפס, שום בקשה לא יוצאת.
   שימוש: node shots_ben.js  -> shots_ben/*.png ; OUT=<dir> SUF=<suffix> ; PRE_ONLY=1 -> רק צילומי הדף המקדים (עם הבאנר) */
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path');
const dir = path.join(__dirname, 'work'), out = path.join(__dirname, process.env.OUT || 'shots_ben'); const SUF = process.env.SUF || '';
const file = n => fs.readFileSync(path.join(dir, n));
const BASE = 'https://funnel.digitalonline.co.il/landing-pages/';
(async () => {
  const browser = await chromium.launch();
  const c = await browser.newContext({ ...devices['iPhone 13'], locale: 'he-IL' });
  const p = await c.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  await c.route('**/*', r => {
    const u = new URL(r.request().url());
    if (u.hostname === 'funnel.digitalonline.co.il') {
      const n = u.pathname.split('/').pop();
      if (/^landing_option2(_warmup|_pre|_call)?\.html$/.test(n)) return r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: file(n) });
      if (/^\/shared\/(pixels|params)\.js$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: file(n) });
      if (u.pathname === '/marketers/marketers.json') return r.fulfill({ status: 200, contentType: 'application/json', body: file('marketers.json') });
      if (/\.js$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
      if (u.pathname === '/landing-pages/img/b156_banner.jpg') return r.fulfill({ status: 200, contentType: 'image/jpeg', body: file('img/b156_banner.jpg') });   // הבאנר (14.12)
      return r.fulfill({ status: 404, body: '' });
    }
    if (u.hostname.endsWith('make.com')) return r.fulfill({ status: 200, contentType: 'application/json', body: '{}' });
    if (/fonts\.(googleapis|gstatic)\.com/.test(u.hostname)) return r.continue();
    return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
  });
  const shot = async (n) => { await p.waitForTimeout(500); await p.screenshot({ path: path.join(out, n + SUF + '.png'), fullPage: true }); console.log('shot', n); };
  // דף מקדים
  await p.goto(BASE + 'landing_option2_pre.html?marketer=rachel', { waitUntil: 'load' }); await p.waitForTimeout(800);
  await p.evaluate(() => { const b = document.getElementById('cookieBanner'); if (b) { const btn = b.querySelector('button'); btn ? btn.click() : (b.style.display = 'none'); } });
  await shot(process.env.PRE_ONLY ? '01 - דף מקדים (רחל) - גרסה 2 עם הבאנר' : '01 - דף מקדים (רחל) - באנר במקום שמור');
  await p.evaluate(() => openPopup()); await shot('02 - דף מקדים - טופס הפרטים');
  if (process.env.PRE_ONLY) { console.log('errors', errs.length, errs.slice(0, 3)); await browser.close(); return; }   // PRE_ONLY=1: רק הדף המקדים (14.12, הבאנר)
  // משפך החימום - ליד מדומה
  await p.goto(BASE + 'landing_option2_warmup.html?marketer=rachel', { waitUntil: 'load' });
  await p.evaluate(() => { sessionStorage.setItem('lp2_lead', JSON.stringify({ name: 'נועה', phone: '0500000000', email: '', variant: 'warmup', marketer: 'rachel' })); localStorage.removeItem('lp2_warm'); sessionStorage.removeItem('lp2_warm'); });
  const names = { 1: '03 - משפך שלב 1 - ההזדמנות', 2: '04 - משפך שלב 2 - השיטה', 3: '05 - משפך שלב 3 - ההוכחות', 4: '06 - משפך שלב 4 - מתחילים' };
  for (const n of [1, 2, 3, 4]) {
    await p.goto(BASE + 'landing_option2_warmup.html?marketer=rachel&ws=' + n, { waitUntil: 'load' }); await p.waitForTimeout(600);
    await shot(names[n]);
  }
  await p.click('.btn-next.cta[data-cta=top]'); await p.waitForTimeout(400);
  await p.evaluate(() => { const el = document.getElementById('callPanel'); el && el.scrollIntoView(); });
  await shot('07 - שלב 4 - בקשת שיחה (בחירת שעה)');
  await p.click('#times .time[data-t]'); await p.waitForTimeout(200); await p.click('#confirmBtn'); await p.waitForTimeout(800);
  await shot('08 - שלב 4 - אחרי שליחת בקשת השיחה');
  console.log('errors', errs.length, errs.slice(0, 3));
  await browser.close();
})();
