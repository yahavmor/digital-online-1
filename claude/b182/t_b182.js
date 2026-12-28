// ב182: בדיקה מקומית של landing_option2_leads.html (Playwright, ההוקים מיורטים, בלי רשת)
const { chromium, devices } = require('playwright');
const path = require('path');
const FILE = 'file://' + path.resolve(__dirname, '../../landing-pages/landing_option2_leads.html');
let pass = 0, fail = 0; const ok = (c, m) => { if (c) { pass++; console.log('PASS', m); } else { fail++; console.log('FAIL', m); } };
async function ctx(browser, dev) {
  const c = await browser.newContext(dev ? { ...devices[dev] } : { viewport: { width: 1366, height: 900 } });
  const hooks = []; const errors = [];
  await c.route('**/*', (route) => {
    const u = route.request().url();
    if (u.startsWith('file://')) return route.continue();
    if (u.includes('hook.eu1.make.com')) { try { hooks.push({ url: u, body: JSON.parse(route.request().postData() || '{}') }); } catch (e) { hooks.push({ url: u, body: {} }); } return route.fulfill({ status: 200, body: 'Accepted' }); }
    return route.abort();
  });
  const p = await c.newPage(); p.on('pageerror', e => errors.push(String(e)));
  return { c, p, hooks, errors };
}
(async () => {
  const browser = await chromium.launch();
  // 1) מסלול מלא בטלפון, vver כפוי v2
  let { c, p, hooks, errors } = await ctx(browser, 'iPhone 13');
  await p.goto(FILE + '?marketer=yosef&utm_source=fb_form&vver=v2&ft=hv'); await p.waitForTimeout(800);
  ok((await p.title()).startsWith('לפני השיחה'), 'כותרת דפדפן');
  ok(await p.evaluate(() => VIDEO_VER) === 'v2', '?vver=v2 כופה v2');
  ok(await p.evaluate(() => PAGE) === 'landing_option2_leads' && await p.evaluate(() => VARIANT) === 'leads', 'PAGE/VARIANT של גרסת הלידים');
  ok(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), 'בלי גלילה אופקית בטלפון');
  const enter = hooks.find(h => h.body.ev === 'funnel_enter'); ok(enter && enter.body.vver === 'v2' && enter.body.page === 'landing_option2_leads' && enter.body.marketer === 'yosef' && enter.body.ft === 'HV' && !enter.body.phone, 'אירוע כניסה לגיליון עם vver, page, marketer ו-ft=HV, בלי טלפון');
  for (const n of [2, 3, 4]) { await p.click(`.stage.on .btn-next[data-next="${n}"]`); await p.waitForTimeout(250); }
  ok(await p.evaluate(() => state.stage) === 4, 'הגעה לשלב 4');
  ok(await p.evaluate(() => getComputedStyle(document.getElementById('callPanel')).display === 'none'), 'אין בקשת שיחה');
  const ctaText = await p.textContent('.stage.on .btn-next.cta'); ok(/6 שאלות/.test(ctaText), 'הכפתור בשלב 4 מוביל לשאלון: ' + ctaText.trim());
  await p.click('.stage.on .btn-next.cta'); await p.waitForTimeout(300);
  ok(await p.isVisible('#quizIntro'), 'מסך פתיחת השאלון נפתח');
  ok(hooks.some(h => h.body.ev === 'quiz_cta') && !hooks.some(h => h.body.ev === 'call_click'), 'אירוע quiz_cta ולא call_click');
  await p.click('#quizStartBtn'); await p.waitForTimeout(300);
  ok(hooks.some(h => h.body.ev === 'quiz_start'), 'quiz_start נרשם');
  for (let i = 0; i < 6; i++) {
    await p.click('#qOpts button:first-child'); await p.waitForTimeout(350);
    if (await p.isVisible('#qFree.on')) { await p.click('#qFreeGo'); await p.waitForTimeout(350); }
  }
  await p.waitForTimeout(600);
  ok(await p.isVisible('#quizDone'), 'מסך הסיום מוצג');
  const doneTxt = (await p.textContent('#quizDone')).replace(/\s+/g, ' ');
  ok(doneTxt.includes('מעולה! קיבלנו את הפרטים שלך.') && doneTxt.includes('ייצור איתך קשר בהמשך לתיאום שיחת אפיון ובדיקת התאמה') && doneTxt.includes('מחכים לדבר איתך!'), 'הנוסח של בן במסך הסיום');
  ok(!doneTxt.includes('וואטסאפ') && !(await p.$('#waBtn')) && !doneTxt.includes('לחזור לסרטונים'), 'בלי קבוצת וואטסאפ ובלי הדרכה נוספת');
  await p.waitForTimeout(3000);
  ok(p.url().startsWith(FILE) && !p.url().includes('s172'), 'בלי מעבר ל-s172 (הכתובת נשארת)');
  ok(hooks.some(h => h.body.ev === 'quiz_done') && !hooks.some(h => h.body.ev === 'to_s172'), 'quiz_done נרשם, to_s172 לא');
  ok(!hooks.some(h => h.url.includes('9nycxwodyby36g30ezp05idn0rqihnlh')), 'ליד אנונימי: שום דבר לא נשלח להוק הקליטה (אין טלפון)');
  ok(hooks.every(h => !h.body.phone && !h.body.email), 'אף בקשה בלי טלפון/מייל');
  ok(errors.length === 0, 'בלי שגיאות JS (' + errors.join(' | ').slice(0, 200) + ')');
  await p.screenshot({ path: path.join(__dirname, 'b182_phone_done.png') });
  await c.close();
  // 2) דילוג על השאלון
  ({ c, p, hooks, errors } = await ctx(browser, 'iPhone 13'));
  await p.goto(FILE + '?vver=v1'); await p.waitForTimeout(500);
  for (const n of [2, 3, 4]) { await p.click(`.stage.on .btn-next[data-next="${n}"]`); await p.waitForTimeout(200); }
  await p.click('.stage.on .btn-next.cta'); await p.waitForTimeout(300); await p.click('#quizSkipBtn'); await p.waitForTimeout(400);
  const skipTxt = (await p.textContent('#quizDone')).replace(/\s+/g, ' ');
  ok(await p.isVisible('#quizDone') && !(await p.$('#waBtn')) && skipTxt.includes('מעולה!'), 'דילוג: מסך הסיום בלי וואטסאפ');
  ok(hooks.some(h => h.body.ev === 'quiz_skip'), 'quiz_skip נרשם');
  ok(errors.length === 0, 'דילוג: בלי שגיאות JS');
  await c.close();
  // 3) חלוקה אקראית ודביקות
  const seen = { v1: 0, v2: 0 };
  for (let i = 0; i < 24; i++) {
    const r = await ctx(browser, null); await r.p.goto(FILE); await r.p.waitForTimeout(150);
    const v = await r.p.evaluate(() => VIDEO_VER); seen[v] = (seen[v] || 0) + 1;
    if (i === 0) { await r.p.reload(); await r.p.waitForTimeout(150); ok(await r.p.evaluate(() => VIDEO_VER) === v, 'הגרסה נשמרת ברענון (' + v + ')'); }
    await r.c.close();
  }
  ok(seen.v1 >= 4 && seen.v2 >= 4, 'חלוקה אקראית: v1=' + seen.v1 + ' v2=' + seen.v2 + ' מתוך 24');
  // 4) מחשב: בלי גלילה אופקית, הסרטון מהסט הנכון
  ({ c, p, hooks, errors } = await ctx(browser, null));
  await p.goto(FILE + '?vver=v2'); await p.waitForTimeout(500);
  ok(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), 'מחשב: בלי גלילה אופקית');
  ok(await p.evaluate(() => (VIDEOS[1].src || '').includes('_v2_')), 'מחשב: הסרטון של שלב 1 מהסט v2');
  await p.screenshot({ path: path.join(__dirname, 'b182_desktop_top.png') });
  await c.close();
  await browser.close();
  console.log(`RESULT ${pass}/${pass + fail} PASS`); process.exit(fail ? 1 : 0);
})();
