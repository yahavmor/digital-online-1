/* ב155 - בדיקת Playwright (הכול מדומה: הדפים מוגשים מהתיקייה, כל הוק של Make נתפס, שום בקשה לא יוצאת החוצה).
   שימוש: node t_b155.js <dir>   - dir מכיל landing_option2.html (מטולא), landing_option2_warmup.html, pixels.js, params.js, marketers.json
   כותב t_b155.out ו-shots/*.png */
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2] || '.');
const file = n => fs.readFileSync(path.join(dir, n));
const outLines = []; let pass = 0, fail = 0;
function ok(cond, msg) { (cond ? pass++ : fail++); const l = (cond ? 'PASS ' : 'FAIL ') + msg; outLines.push(l); console.log(l); }
const BASE = 'https://funnel.digitalonline.co.il/landing-pages/';
const HOOKS = { ING: '9nycxw', LM: 'j4ktyl', TRACK: '4l5p9w', ALERT: '78f809', CALL: 'ec63y3' };

async function ctx(browser) {
  const calls = [], errs = [];
  const c = await browser.newContext({ ...devices['iPhone 13'], locale: 'he-IL' });
  const p = await c.newPage();
  p.on('pageerror', e => errs.push(String(e)));
  await c.route('**/*', r => {
    const u = new URL(r.request().url());
    if (u.hostname === 'funnel.digitalonline.co.il') {
      const n = u.pathname.split('/').pop();
      if (/^landing_option2(_warmup)?\.html$/.test(n)) return r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: file(n) });
      if (/^\/shared\/(pixels|params)\.js$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: file(n) });
      if (u.pathname === '/marketers/marketers.json') return r.fulfill({ status: 200, contentType: 'application/json', body: file('marketers.json') });
      if (/\.js$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
      return r.fulfill({ status: 200, contentType: 'text/html', body: '<html><body>stub ' + u.pathname + '</body></html>' });
    }
    if (u.hostname.endsWith('make.com')) {
      let b = null; try { b = JSON.parse(r.request().postData() || 'null'); } catch (e) { b = r.request().postData(); }
      const key = Object.keys(HOOKS).find(k => u.pathname.includes(HOOKS[k])) || 'OTHER';
      calls.push({ key, body: b });
      return r.fulfill({ status: 200, contentType: 'application/json', body: '{}' });
    }
    return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
  });
  return { c, p, calls, errs };
}
const submitLP = async (p, qs, name) => {
  await p.goto(BASE + 'landing_option2.html' + (qs ? '?' + qs : ''), { waitUntil: 'load' }); await p.waitForTimeout(400);
  await p.evaluate(() => openPopup());
  await p.fill('#fName', name || 'בדיקה ב155'); await p.fill('#fPhone', '0500000155'); await p.fill('#fEmail', 'b155@example.com'); await p.check('#legalBox');
  await p.click('#popupBtn'); await p.waitForTimeout(900);
};
const shot = (p, n) => p.screenshot({ path: path.join(__dirname, 'shots', n + '.png'), fullPage: true });

(async () => {
  const browser = await chromium.launch();
  fs.mkdirSync(path.join(__dirname, 'shots'), { recursive: true });

  // 1) דף הלידים עם lp2v=warmup -> משפך החימום, מקצה לקצה
  {
    const { c, p, calls, errs } = await ctx(browser);
    await submitLP(p, 'marketer=rami&utm_source=fb&lp2v=warmup');
    const url = p.url();
    ok(/landing_option2_warmup\.html\?marketer=rami&utm_source=fb&lp2v=warmup$/.test(url), 'LP: הפניה למשפך החימום עם אותם פרמטרים: ' + url);
    ok(!/phone=|email=/.test(url), 'LP: הכתובת בלי טלפון ומייל');
    const ing = calls.find(x => x.key === 'ING' && x.body && x.body.stage === 1);
    ok(!!ing && ing.body.variant === 'warmup' && ing.body.marketer === 'rami', 'LP: קליטה שלב 1 עם variant=warmup ו-marketer=rami');
    ok(calls.some(x => x.key === 'LM'), 'LP: ליד מנג\'ר נשלח');
    ok(calls.some(x => x.key === 'ALERT' && x.body && x.body.variant === 'warmup'), 'LP: התראה לבן עם variant=warmup');
    ok(!calls.some(x => x.key === 'TRACK' && x.body && x.body.metric === 'entry' && String(x.body.panel) === '6'), 'LP: בלי entry panel 6');
    const sl = await p.evaluate(() => sessionStorage.getItem('lp2_lead'));
    ok(sl && JSON.parse(sl).variant === 'warmup' && JSON.parse(sl).phone === '0500000155', 'LP: lp2_lead ב-sessionStorage עם variant=warmup');
    await p.waitForTimeout(300);
    const w1 = calls.find(x => x.key === 'ING' && x.body && x.body.stage === 11);
    ok(!!w1 && w1.body.stage_label === 'warm_1' && w1.body.variant === 'warmup' && w1.body.phone === '0500000155' && w1.body.heat === 10 && w1.body.marketer === 'rami', 'WARM: שלב 1 נרשם (stage 11, warm_1, heat 10, marketer)');
    ok(calls.some(x => x.key === 'TRACK' && x.body && x.body.metric === 'warm_stage' && x.body.panel === 'w1' && !x.body.phone && !x.body.name && !x.body.email), 'WARM: אירוע לגיליון w1 בלי פרטים אישיים');
    ok(await p.isVisible('.stage[data-stage="1"]') && !(await p.isVisible('.stage[data-stage="2"]')), 'WARM: רק שלב 1 מוצג');
    ok(await p.isVisible('.video-box[data-video="1"] .video-ph'), 'WARM: מקום שמור לסרטון 1');
    await shot(p, 'w1');
    ok(await p.isDisabled('.stage[data-stage="1"] .btn-next'), 'WARM: המשך נעול לפני תשובה');
    await p.click('.stage[data-stage="1"] .opt:nth-child(1)');
    ok(!(await p.isDisabled('.stage[data-stage="1"] .btn-next')), 'WARM: המשך נפתח אחרי תשובה');
    await p.click('.stage[data-stage="1"] .btn-next'); await p.waitForTimeout(300);
    const w2 = calls.find(x => x.key === 'ING' && x.body && x.body.stage === 12);
    ok(!!w2 && w2.body.stage_label === 'warm_2' && w2.body.heat === 25 && /q1=/.test(w2.body.answers), 'WARM: שלב 2 נרשם (heat 25, תשובה q1)');
    ok(await p.isVisible('.stage[data-stage="2"]') && !(await p.isVisible('.stage[data-stage="1"]')), 'WARM: שלב 2 מוצג');
    await shot(p, 'w2');
    await p.click('.stage[data-stage="2"] .opt[data-heat="10"]');
    await p.click('.stage[data-stage="2"] .btn-next'); await p.waitForTimeout(300);
    const w3 = calls.find(x => x.key === 'ING' && x.body && x.body.stage === 13);
    ok(!!w3 && w3.body.heat === 55 && /q2=שעתיים/.test(w3.body.answers), 'WARM: שלב 3 נרשם (heat 55 = 10+15+10+20)');
    await p.click('.stage[data-stage="3"] .skip'); await p.waitForTimeout(300);
    const w4 = calls.find(x => x.key === 'ING' && x.body && x.body.stage === 14);
    ok(!!w4 && w4.body.heat === 80 && w4.body.how === 'skip', 'WARM: שלב 4 נרשם אחרי דילוג (heat 80, how=skip)');
    await shot(p, 'w4');
    ok((await p.inputValue('#cName')) === 'בדיקה ב155' && (await p.inputValue('#cPhone')) === '0500000155', 'WARM: שם וטלפון ממולאים מראש');
    ok((await p.textContent('.form-title')).includes('בן יתקשר אליך אישית'), 'WARM: "בן יתקשר אליך אישית"');
    await p.click('#callBtn'); await p.waitForTimeout(200);
    ok(await p.isVisible('#eWhen.show') && !calls.some(x => x.key === 'CALL'), 'WARM: שליחה בלי שעה -> שגיאה, בלי בקשה');
    await p.selectOption('#cWhen', 'היום בערב (16-20)');
    await p.click('#callBtn'); await p.waitForTimeout(500);
    const call = calls.filter(x => x.key === 'CALL');
    const b = call[0] && call[0].body;
    ok(call.length === 1 && b.event === 'call_request' && b.variant === 'warmup' && b.call_time === 'היום בערב (16-20)' && b.marketer === 'rami' && b.heat === 110 && b.heat_bucket === 'hot' && b.page === 'landing_option2_warmup' && b.phone === '0500000155' && b.email === 'b155@example.com', 'WARM: בקשת שיחה אחת להוק ב143 עם כל השדות (heat 110, hot): ' + JSON.stringify(b));
    ok(await p.isVisible('#successMsg.show'), 'WARM: הודעת "בן יתקשר אליך"');
    await p.evaluate(() => submitCall()); await p.waitForTimeout(200);
    ok(calls.filter(x => x.key === 'CALL').length === 1, 'WARM: שליחה כפולה חסומה');
    await shot(p, 'w4_done');
    const before = calls.filter(x => x.key === 'ING').length;
    await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
    ok(await p.isVisible('.stage[data-stage="4"]'), 'WARM: רענון חוזר לשלב 4');
    ok(calls.filter(x => x.key === 'ING').length === before, 'WARM: רענון לא רושם שלב מחדש');
    ok(errs.length === 0, 'LP+WARM: 0 שגיאות JS ' + JSON.stringify(errs));
    await c.close();
  }

  // 2) בלי lp2v - חלוקה לפי ליד: warmup מול המסלול הנוכחי (video/funnel6), 40 הגשות
  {
    const seen = {};
    for (let i = 0; i < 40; i++) {
      const { c, p, calls } = await ctx(browser);
      await submitLP(p, 'marketer=rami', 'בדיקה');
      const ing = calls.find(x => x.key === 'ING' && x.body && x.body.stage === 1);
      if (ing) seen[ing.body.variant] = (seen[ing.body.variant] || 0) + 1;
      await c.close();
    }
    ok(seen.warmup >= 10 && seen.warmup <= 30 && seen.video > 0 && seen.funnel6 > 0 && (seen.warmup + seen.video + seen.funnel6) === 40, 'LP: בלי lp2v - שלוש הזרועות בהגרלה, warmup בערך מחצית: ' + JSON.stringify(seen));
  }

  // 3) lp2v=video ו-funnel6 - כמו היום
  for (const v of ['video', 'funnel6']) {
    const { c, p, calls, errs } = await ctx(browser);
    await submitLP(p, 'marketer=rami&lp2v=' + v, 'בדיקה');
    const u = p.url();
    if (v === 'video') ok(/landing_option2_call\.html\?marketer=rami&lp2v=video$/.test(u), 'LP: lp2v=video -> דף השיחה כמו היום: ' + u);
    else ok(/two-page-funnel-1\.html\?marketer=rami&lp2v=funnel6&panel=6&phone=0500000155&email=/.test(u) && calls.some(x => x.key === 'TRACK' && x.body && x.body.metric === 'entry' && x.body.panel === '6'), 'LP: lp2v=funnel6 -> פאנל 6 כמו היום (עם entry): ' + u);
    const ing = calls.find(x => x.key === 'ING' && x.body && x.body.stage === 1);
    ok(ing && ing.body.variant === v && ing.body.marketer === 'rami', 'LP ' + v + ': קליטה עם variant=' + v);
    ok(errs.length === 0, 'LP ' + v + ': 0 שגיאות JS');
    await c.close();
  }

  // 4) פתיחה ישירה של דף החימום בלי sessionStorage; ?ws=3
  {
    const { c, p, calls, errs } = await ctx(browser);
    await p.goto(BASE + 'landing_option2_warmup.html?marketer=rami', { waitUntil: 'load' }); await p.waitForTimeout(400);
    ok(!calls.some(x => x.key === 'ING'), 'WARM ישיר: בלי טלפון - לא נרשם למאגר');
    ok(calls.some(x => x.key === 'TRACK' && x.body && x.body.panel === 'w1' && x.body.marketer === 'rami'), 'WARM ישיר: אירוע לגיליון w1 עם marketer');
    ok((await p.inputValue('#cName')) === '' && (await p.textContent('.form-sub')).includes('השאר/י שם וטלפון'), 'WARM ישיר: טופס ריק עם הנחיה');
    await p.goto(BASE + 'landing_option2_warmup.html?ws=3', { waitUntil: 'load' }); await p.waitForTimeout(300);
    ok(await p.isVisible('.stage[data-stage="3"]'), 'WARM: ?ws=3 קופץ לשלב 3 (בדיקות)');
    await shot(p, 'w3');
    ok(errs.length === 0, 'WARM ישיר: 0 שגיאות JS');
    await c.close();
  }

  await browser.close();
  outLines.push(`TOTAL ${pass}/${pass + fail}`);
  fs.writeFileSync(path.join(__dirname, 't_b155.out'), outLines.join('\n') + '\n');
  console.log(`TOTAL ${pass}/${pass + fail}`);
  process.exit(fail ? 1 : 0);
})();
