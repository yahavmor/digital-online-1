/* ב155 - בדיקת Playwright (הכול מדומה: הדפים מוגשים מהתיקייה, כל הוק של Make נתפס, שום בקשה לא יוצאת החוצה).
   שימוש: node t_b155.js <dir>   - dir מכיל landing_option2.html (מטולא), landing_option2_warmup.html, pixels.js, params.js, marketers.json
   כותב t_b155.out ו-shots/*.png */
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2] || '.');
const PH = "var VIDEOS = {\n  1: {type:'', src:'', poster:'', vtt:'', dur:75},\n  2: {type:'', src:'', poster:'', vtt:'', dur:105},\n  3: {type:'', src:'', poster:'', vtt:'', dur:105},\n  4: {type:'', src:'', poster:'', vtt:'', dur:90}\n};";
/* 15.12: הסוויטה בודקת את הלוגיקה עם מקומות שמורים (ניקוד PLACEHOLDER_COUNTS); הסרטונים האמיתיים של ע38 נבדקים ב-route/t_exp.js */
const file = n => n === 'landing_option2_warmup.html' ? Buffer.from(fs.readFileSync(path.join(dir, n), 'utf8').replace(/var VIDEOS = \{[\s\S]*?\n\};/, PH)) : fs.readFileSync(path.join(dir, n));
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

  // 1) דף הלידים עם lp2v=warmup -> משפך החימום, מקצה לקצה (לפי מפרט בן 13.12)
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
    const lid = await p.evaluate(() => JSON.parse(sessionStorage.getItem('lp2_lead')).lid);
    ok(/^[a-f0-9]{24}$/.test(lid || ''), 'WARM: מזהה ליד מאובטח (lid) נוצר ונשמר: ' + lid);
    const ING = s => calls.filter(x => x.key === 'ING' && x.body && x.body.stage === s);
    const EV = (ev, f) => calls.filter(x => x.key === 'TRACK' && x.body && x.body.metric === 'warm_event' && x.body.ev === ev && (!f || f(x.body)));
    const w1 = ING(11)[0];
    ok(!!w1 && w1.body.stage_label === 'warm_1' && w1.body.variant === 'warmup' && w1.body.phone === '0500000155' && w1.body.heat === 10 && w1.body.heat_bucket === 'cold' && w1.body.marketer === 'rami' && w1.body.lid === lid && w1.body.last_stage === 1 && w1.body.video_pct_1 === 0 && w1.body.call_requested === 'no' && w1.body.lead_ts, 'WARM: שלב 1 נרשם למאגר עם המידע לנציג (stage 11, ניקוד 10, lid, אחוזי צפייה, זמן השארת פרטים)');
    ok(EV('funnel_enter').length === 1 && EV('funnel_enter')[0].body.lid === lid && !EV('funnel_enter')[0].body.phone && !EV('funnel_enter')[0].body.name && !EV('funnel_enter')[0].body.email && EV('funnel_enter')[0].body.marketer === 'rami', 'WARM: אירוע "כניסה למשפך" לגיליון, בלי פרטים אישיים, עם lid ו-marketer');
    ok(await p.isVisible('.stage[data-stage="1"]') && !(await p.isVisible('.stage[data-stage="2"]')), 'WARM: רק שלב 1 מוצג');
    const txt1 = await p.innerText('.stage[data-stage="1"]');
    ok(/שלב 1 מתוך 4 \| חשיפת ההזדמנות \| \d+ שניות/.test(txt1) && /איך אפשר להפוך שעתיים ביום למנגנון הכנסה נוסף בעידן ה-AI\?/.test(txt1) && !/העולם השתנה\. גלו מה מאפשר היום/.test(txt1) && !/כתוביות בעברית · מסך מלא/.test(txt1), 'WARM 1: טקסט קטן וכותרת ראשית; בלי שורת הסבר ובלי שורת כתוביות (בן 13.12)');
    ok(/גלו איך החשיפה הופכת להכנסה/.test(await p.innerText('.stage[data-stage="1"] .btn-next')) && /בסרטון הבא: המנגנון העסקי/.test(txt1) && (await p.$$('.stage[data-stage="1"] .tag')).length === 0 && (await p.evaluate(() => { const st = document.querySelector('.stage[data-stage="1"]'); const u = st.querySelector('.under'), b = st.querySelector('.btn-next'); return !!(u && b && (u.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING)); })), 'WARM 1: כפתור, משפט סקרנות מתחת לסרטון (לפני הכפתור), בלי תגיות');
    ok(await p.isVisible('.video-box[data-video="1"] .video-ph') && (await p.innerText('.video-box[data-video="1"] .dur')) === '1:15', 'WARM 1: מקום שמור לסרטון עם משך 1:15');
    const dots = await p.$$eval('#dots .dot', ds => ds.map(d => d.className + ':' + d.querySelector('i').textContent + ':' + d.textContent.replace(/^[✓0-9]/, '')));
    ok(dots.join('|') === 'dot cur:1:ההזדמנות|dot:2:השיטה|dot:3:ההוכחות|dot:4:מתחילים' && (await p.$eval('#barFill', b => b.style.width)) === '25%', 'WARM 1: פס התקדמות 25% וארבע נקודות עם שמות השלבים: ' + dots.join('|'));
    ok(!(await p.isDisabled('.stage[data-stage="1"] .btn-next')), 'WARM 1: אפשר להמשיך גם בלי לסיים צפייה (בלי שאלות ובלי טפסים)');
    await shot(p, 'w1');
    await p.click('.stage[data-stage="1"] .btn-next'); await p.waitForTimeout(350);
    const w2 = ING(12)[0];
    ok(!!w2 && w2.body.stage_label === 'warm_2' && w2.body.heat === 25 && w2.body.last_stage === 2 && w2.body.how === 'next', 'WARM 2: שלב 2 נרשם, ניקוד 25 (מקום שמור נחשב כצפייה משמעותית בסרטון 1)');
    ok(EV('stage_2').length === 1 && EV('stage_2')[0].body.score === 25, 'WARM 2: אירוע "מעבר לשלב השני" לגיליון');
    const txt2 = await p.innerText('.stage[data-stage="2"]');
    ok(/שלב 2 מתוך 4 \| המודל העסקי \| \d+ שניות/.test(txt2) && /אתם לא צריכים להמציא מוצר\. אז מאיפה מגיע הכסף\?/.test(txt2) && /תראו לי איך המנגנון עובד בפועל/.test(txt2) && /בסרטון הבא נחשוף קמפיינים/.test(txt2), 'WARM 2: טקסטים לפי המפרט');
    ok((await p.$$('.stage[data-stage="2"] .flow .node')).length === 4 && await p.isVisible('.stage[data-stage="2"] .back'), 'WARM 2: תרשים המודל העסקי (4 צמתים) וחזרה לסרטון הקודם');
    ok((await p.$eval('#barFill', b => b.style.width)) === '50%' && (await p.$eval('#dots .dot[data-go="1"] i', i => i.textContent)) === '✓', 'WARM 2: פס 50%, שלב 1 מסומן ב-✓');
    await shot(p, 'w2');
    await p.click('.stage[data-stage="2"] .back'); await p.waitForTimeout(250);
    ok(await p.isVisible('.stage[data-stage="1"]') && ING(11).length === 1 && ING(12).length === 1, 'WARM: חזרה לשלב 1 בלי לאבד התקדמות ובלי רישום כפול');
    await p.click('#dots .dot[data-go="2"]'); await p.waitForTimeout(250);
    ok(await p.isVisible('.stage[data-stage="2"]') && ING(12).length === 1 && EV('stage_2').length === 1, 'WARM: חזרה קדימה דרך הנקודה, בלי רישום כפול');
    ok((await p.isDisabled('#dots .dot[data-go="3"]')), 'WARM: אי אפשר לדלג קדימה דרך הנקודות');
    await p.click('.stage[data-stage="2"] .btn-next'); await p.waitForTimeout(350);
    const w3 = ING(13)[0];
    ok(!!w3 && w3.body.heat === 45 && w3.body.heat_bucket === 'warm', 'WARM 3: שלב 3 נרשם, ניקוד 45 (פושר)');
    const txt3 = await p.innerText('.stage[data-stage="3"]');
    ok(/שלב 3 מתוך 4 \| מאחורי הקלעים \| \d+ שניות/.test(txt3) && /למה להתחיל מאפס/.test(txt3) && /גלו איך אפשר להקים את המנגנון גם אצלכם/.test(txt3) && /הצצה נוספת לפעילות שלנו/.test(txt3), 'WARM 3: טקסטים לפי המפרט + כותרת הגלריה');
    ok((await p.$$('#gallery3 .ph')).length === 3, 'WARM 3: 3 מקומות שמורים להוכחות (אין חומר - מסומן)');
    const order3 = await p.$eval('.stage[data-stage="3"]', s => [...s.children].map(e => e.className).join(','));
    ok(order3.indexOf('btn-next') < order3.indexOf('panel'), 'WARM 3: כפתור המעבר לפני הגלריה');
    await shot(p, 'w3');
    await p.click('.stage[data-stage="3"] .btn-next'); await p.waitForTimeout(350);
    const w4 = ING(14)[0];
    ok(!!w4 && w4.body.heat === 65 && w4.body.last_stage === 4, 'WARM 4: שלב 4 נרשם, ניקוד 65');
    ok(EV('stage_4').length === 1 && (await p.$eval('#barFill', b => b.style.width)) === '100%', 'WARM 4: אירוע מעבר לשלב 4, פס 100%');
    const txt4 = await p.innerText('.stage[data-stage="4"]');
    ok(/שלב 4 מתוך 4 \| הדרך שלכם להתחיל \| \d+ שניות/.test(txt4) && /הגעתם לשלב האחרון/.test(txt4) && /איך כל זה יכול להפוך לפעילות הדיגיטלית שלכם\?/.test(txt4) && /שיחת היכרות ובדיקת התאמה ללא התחייבות/.test(txt4), 'WARM 4: טקסטים לפי המפרט, כולל "הגעתם לשלב האחרון"');
    ok((await p.$$('.stage[data-stage="4"] .benefit')).length === 4 && (await p.$$('.stage[data-stage="4"] .btn-next.cta')).length === 2 && (await p.$$('#gallery4 .ph')).length === 3, 'WARM 4: 4 יתרונות, 2 כפתורי בקשת שיחה, 3 מקומות שמורים להוכחות');
    ok(!(await p.isVisible('#callPanel')) && !(await p.$('.stage[data-stage="4"] input[type="text"]')) && !(await p.$('.stage[data-stage="4"] input[type="email"]')), 'WARM 4: אין טופס שם/מייל, לוח השיחה סגור עד לחיצה');
    await shot(p, 'w4');
    await p.click('.stage[data-stage="4"] .btn-next.cta[data-cta="bottom"]'); await p.waitForTimeout(300);
    ok(await p.isVisible('#callPanel') && EV('call_click').length === 1 && EV('call_click')[0].body.where === 'bottom', 'WARM 4: לחיצה על בקשת שיחה פותחת בחירת זמן ונרשמת כאירוע');
    ok(!(await p.isVisible('#cPhone')) && (await p.innerText('#callSub')).includes('בדיקה, הפרטים כבר אצלנו'), 'WARM 4: לא מבקשים שוב טלפון, פנייה בשם פרטי');
    ok((await p.$$('#times .time')).length === 5 && (await p.innerText('#times .time.wide')).includes('בהקדם'), 'WARM 4: 5 אפשרויות זמן כולל "שיחזרו אליי בהקדם"');
    await p.click('#confirmBtn'); await p.waitForTimeout(200);
    ok(await p.isVisible('#eWhen.show') && !calls.some(x => x.key === 'CALL'), 'WARM 4: אישור בלי זמן -> שגיאה, בלי בקשה');
    await p.click('#times .time[data-t="היום בערב (16-20)"]'); await p.waitForTimeout(150);
    ok(EV('call_time').length === 1 && EV('call_time')[0].body.call_time === 'היום בערב (16-20)', 'WARM 4: בחירת זמן נרשמת כאירוע');
    await shot(p, 'w4_call');
    await p.click('#confirmBtn'); await p.waitForTimeout(500);
    const call = calls.filter(x => x.key === 'CALL');
    const b = call[0] && call[0].body;
    ok(call.length === 1 && b.event === 'call_request' && b.variant === 'warmup' && b.call_time === 'היום בערב (16-20)' && b.marketer === 'rami' && b.heat === 100 && b.heat_bucket === 'hot' && b.page === 'landing_option2_warmup' && b.phone === '0500000155' && b.email === 'b155@example.com' && b.name === 'בדיקה ב155' && b.lid === lid && b.last_stage === 4 && 'video_pct_1' in b && b.call_requested === 'yes' && !('stage' in b), 'WARM 4: בקשת שיחה אחת להוק ב143 עם המידע לנציג (ניקוד 100, חם, lid, אחוזי צפייה): ' + JSON.stringify(b));
    ok(EV('call_confirm').length === 1 && EV('call_confirm')[0].body.score === 100, 'WARM 4: אירוע "אישור בקשת שיחה"');
    ok(await p.isVisible('#successMsg.on') && (await p.innerText('#sTitle')).includes('נחזור אליך לשיחת היכרות קצרה') && !/בן/.test(await p.innerText('.stage[data-stage="4"]')) && (await p.isDisabled('.btn-next.cta[data-cta="top"]')), 'WARM 4: הודעת "נחזור אליך לשיחת היכרות" בלי השם של בן, כפתורי השיחה נסגרים');
    const w4b = ING(14); ok(w4b.length >= 2 && w4b[w4b.length - 1].body.heat === 100 && w4b[w4b.length - 1].body.call_requested === 'yes' && w4b[w4b.length - 1].body.call_time === 'היום בערב (16-20)', 'WARM 4: רשומת הליד עודכנה אחרי השיחה (ניקוד 100, ביקש שיחה, מועד)');
    await p.evaluate(() => confirmCall()); await p.waitForTimeout(200);
    ok(calls.filter(x => x.key === 'CALL').length === 1, 'WARM 4: שליחה כפולה חסומה');
    // ב155.2: שאלון אפיון וחימום (מפרט יהב, 6 שאלות) אחרי בקשת השיחה, ואחריו המשך חימום (וואטסאפ)
    const QI = () => calls.filter(x => x.key === 'ING' && x.body && x.body.stage === 15);
    ok(await p.isVisible('#quizIntro.on') && (await p.innerText('#quizIntro')).includes('תודה שהשארת פרטים!') && (await p.innerText('#quizIntro')).includes('6 שאלות קצרות') && (await p.innerText('#quizIntro')).includes('כדקה') && await p.isVisible('#quizStartBtn') && await p.isVisible('#quizSkipBtn'), 'QUIZ: מסך הפתיחה מופיע מיד אחרי האישור (נוסח המפרט, "בואו נתחיל", דילוג)');
    ok(!(await p.$('.stage[data-stage="4"] a[href^="http"]')) && !(await p.isVisible('#quizQ')) && EV('quiz_intro').length === 1, 'QUIZ: בלי קישור החוצה לפני השאלון, אירוע quiz_intro');
    const outBefore = calls.filter(x => x.key === 'ALERT' || x.key === 'LM' || x.key === 'CALL').length;
    await p.click('#quizStartBtn'); await p.waitForTimeout(250);
    ok(await p.isVisible('#quizQ') && (await p.innerText('#qKicker')) === 'שאלה 1 מתוך 6' && (await p.innerText('#qPct')) === '0%' && (await p.$$('#qOpts .opt')).length === 4 && !(await p.isVisible('#qBack')) && EV('quiz_start').length === 1 && (await p.innerText('#qTitle')) === 'מה מתאר בצורה הטובה ביותר את העיסוק שלך כיום?', 'QUIZ: שאלה 1 מתוך 6, 0%, 4 תשובות (כולל "אחר"), בלי "הקודמת", אירוע התחלה');
    ok(!/מצב מקצועי|מודעות לשינויים/.test(await p.innerText('#quizQ')), 'QUIZ: הכותרות הפנימיות לא מוצגות');
    await p.click('#qOpts .opt:text-is("שכיר/ה.")'); await p.waitForTimeout(450);
    ok((await p.innerText('#qKicker')) === 'שאלה 2 מתוך 6' && (await p.innerText('#qPct')) === '17%' && (await p.$eval('#qBar', b => b.style.width)) === '17%' && await p.isVisible('#qBack'), 'QUIZ: בחירה -> מעבר אוטומטי לשאלה 2, 17%');
    ok(QI().length === 1 && QI()[0].body.q1 === 'שכיר/ה.' && QI()[0].body.quiz_pct === 17 && QI()[0].body.quiz_last_q === 1 && QI()[0].body.quiz_done === 'no' && QI()[0].body.phone === '0500000155' && QI()[0].body.stage_label === 'questionnaire', 'QUIZ: התשובה נשמרה מיד לליד (רשומת שלב 15: q1, 17%, לא הושלם)');
    await p.click('#qBack'); await p.waitForTimeout(150);
    ok((await p.innerText('#qKicker')) === 'שאלה 1 מתוך 6' && (await p.$$('#qOpts .opt.sel')).length === 1, 'QUIZ: חזרה לשאלה 1 מציגה את התשובה שנבחרה');
    await p.click('#qOpts .opt:text-is("שכיר/ה.")'); await p.waitForTimeout(450);
    ok(QI().length === 1, 'QUIZ: בחירה חוזרת של אותה תשובה לא שולחת שוב');
    await shot(p, 'w4_quiz');
    // שאלה 2: "אחר" פותח שדה טקסט וכפתור המשך, בלי מעבר אוטומטי
    await p.click('#qOpts .opt:text-is("אחר")'); await p.waitForTimeout(300);
    ok((await p.innerText('#qKicker')) === 'שאלה 2 מתוך 6' && await p.isVisible('#qFree.on') && await p.isVisible('#qFreeGo') && QI().length === 1, 'QUIZ: "אחר" פותח שדה כתיבה וכפתור המשך, בלי מעבר ובלי שמירה עד ההמשך');
    await p.click('#qFreeGo'); await p.waitForTimeout(150);
    ok((await p.innerText('#qKicker')) === 'שאלה 2 מתוך 6', 'QUIZ: "אחר" ריק לא ממשיך');
    await p.fill('#qFreeIn', 'עוקב בעיקר ביוטיוב'); await p.click('#qFreeGo'); await p.waitForTimeout(300);
    ok((await p.innerText('#qKicker')) === 'שאלה 3 מתוך 6' && QI().length === 2 && QI()[1].body.q2 === 'אחר: עוקב בעיקר ביוטיוב', 'QUIZ: "אחר" עם טקסט נשמר לליד וממשיך לשאלה 3');
    // שאלה 3: קורס/ליווי פותח שדה פירוט אופציונלי
    await p.click('#qOpts .opt:text-is("עברתי בעבר תהליך של ליווי אישי.")'); await p.waitForTimeout(300);
    ok((await p.innerText('#qKicker')) === 'שאלה 3 מתוך 6' && await p.isVisible('#qFree.on') && (await p.innerText('#qFreeLabel')).includes('באיזה תחום עסקת') && QI().length === 3 && QI()[2].body.q3 === 'עברתי בעבר תהליך של ליווי אישי.', 'QUIZ: שאלה 3 - ליווי אישי נשמר מיד ונפתח שדה פירוט אופציונלי');
    await p.fill('#qFreeIn', 'שיווק שותפים, חצי שנה'); await p.click('#qFreeGo'); await p.waitForTimeout(300);
    ok((await p.innerText('#qKicker')) === 'שאלה 4 מתוך 6' && QI().length === 4 && QI()[3].body.q3_detail === 'שיווק שותפים, חצי שנה' && (await p.innerText('#qPct')) === '50%', 'QUIZ: הפירוט נשמר לליד, שאלה 4, 50%');
    await p.click('#qOpts .opt:text-is("שיטה מסודרת ותוכנית עבודה ברורה שאוכל ליישם.")'); await p.waitForTimeout(450);
    await p.click('#qOpts .opt:text-is("לייצר יותר גמישות, עצמאות ושליטה בזמן שלי.")'); await p.waitForTimeout(450);
    ok((await p.innerText('#qKicker')) === 'שאלה 6 מתוך 6' && (await p.innerText('#qPct')) === '83%' && !(await p.isVisible('#quizDone')), 'QUIZ: שאלה 6 מתוך 6, 83%, עוד לא סיום');
    await p.click('#qOpts .opt:text-is("בין שעה לשעתיים ביום.")'); await p.waitForTimeout(500);
    const qf = QI()[QI().length - 1].body;
    ok(QI().length === 8 && qf.how === 'done' && qf.quiz_done === 'yes' && qf.quiz_pct === 100 && qf.quiz_last_q === 6 && qf.q1 === 'שכיר/ה.' && qf.q4 === 'שיטה מסודרת ותוכנית עבודה ברורה שאוכל ליישם.' && qf.q5 === 'לייצר יותר גמישות, עצמאות ושליטה בזמן שלי.' && qf.q6 === 'בין שעה לשעתיים ביום.' && qf.marketer === 'rami' && qf.call_time === 'היום בערב (16-20)' && qf.heat === 100 && qf.lid, 'QUIZ: רשומת הסיום עם כל 6 התשובות, הפירוט, 100%, המשווק, מועד השיחה והניקוד');
    ok(EV('quiz_answer').length === 6 && EV('quiz_answer').every(e => !e.body.a && e.body.q >= 1 && e.body.q <= 6 && typeof e.body.pct === 'number') && EV('quiz_done').length === 1 && EV('quiz_done')[0].body.pct === 100, 'QUIZ: אירועי תשובה לגיליון רק עם מספר השאלה ואחוז, אירוע סיום אחד');
    ok(await p.isVisible('#quizDone.on') && (await p.innerText('#qdTitle')) === 'תודה על השיתוף!' && (await p.innerText('#quizDone')).includes('מצפים להכיר אותך!') && !(await p.isVisible('#quizQ')), 'QUIZ: מסך הסיום בנוסח המפרט');
    const wa = await p.$('#waBtn');
    ok(!!wa && (await wa.getAttribute('href')) === 'https://chat.whatsapp.com/K7XPJIokm9sHvjk6d89JBI?mode=gi_t' && (await wa.getAttribute('target')) === '_blank' && (await p.innerText('.stage[data-stage="4"]')).includes('הקבוצה השקטה'), 'QUIZ: ממשיכים לחמם - כפתור הקבוצה השקטה בוואטסאפ (אותו קישור כמו היום)');
    await p.evaluate(() => { document.getElementById('waBtn').removeAttribute('target'); document.getElementById('waBtn').addEventListener('click', e => e.preventDefault()); });
    await p.click('#waBtn'); await p.waitForTimeout(300);
    const wj = calls.filter(x => x.key === 'ING' && x.body && x.body.stage === 7);
    ok(wj.length === 1 && wj[0].body.stage_label === 'whatsapp_join' && wj[0].body.phone === '0500000155' && wj[0].body.marketer === 'rami' && wj[0].body.panel === 'w4' && EV('whatsapp_click').length === 1, 'QUIZ: לחיצה על וואטסאפ נרשמת כשלב 7 whatsapp_join (כמו היום) ואירוע');
    ok(calls.filter(x => x.key === 'ALERT' || x.key === 'LM' || x.key === 'CALL').length === outBefore, 'QUIZ: השאלון והוואטסאפ לא שולחים ליד חדש להתראה, לליד מנג\'ר או לבקשת שיחה');
    ok(EV('quiz_abandon').length === 0, 'QUIZ: בלי אירוע נטישה כשהשאלון הושלם');
    await shot(p, 'w4_done');
    const before = calls.filter(x => x.key === 'ING').length, beforeEv = calls.filter(x => x.key === 'TRACK').length;
    await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(400);
    ok(await p.isVisible('.stage[data-stage="4"]') && await p.isVisible('#successMsg.on') && await p.isVisible('#quizDone.on') && !(await p.isVisible('#quizIntro')) && !(await p.isVisible('#quizQ')), 'WARM: רענון חוזר לשלב 4 עם מצב "נשלח" והשאלון שהושלם');
    ok(calls.filter(x => x.key === 'ING').length === before && calls.filter(x => x.key === 'TRACK').length === beforeEv, 'WARM: רענון לא רושם שלב או אירוע מחדש');
    ok(calls.filter(x => x.key === 'TRACK' && x.body && x.body.metric === 'warm_event').length >= 7 && !calls.some(x => x.key === 'TRACK' && x.body && x.body.metric === 'warm_event' && (x.body.phone || x.body.email || x.body.name)), 'WARM: כל אירועי המשפך לגיליון בלי פרטים אישיים');
    ok(errs.length === 0, 'LP+WARM: 0 שגיאות JS ' + JSON.stringify(errs));
    await c.close();
  }

  // 1ב) שאלון: דילוג באמצע ונטישה (התשובות שנענו נשמרות, הליד לא מתבטל)
  {
    const { c, p, calls, errs } = await ctx(browser);
    await p.goto(BASE + 'landing_option2_warmup.html?marketer=rami&ws=4', { waitUntil: 'load' }); await p.waitForTimeout(300);
    await p.evaluate(() => { lead.phone = '0500000157'; lead.name = 'דילוג'; saveLead(); state.call.time = 'מחר'; save(); });
    await p.evaluate(() => confirmCall()); await p.waitForTimeout(400);
    const EV = (ev) => calls.filter(x => x.key === 'TRACK' && x.body && x.body.metric === 'warm_event' && x.body.ev === ev);
    ok(await p.isVisible('#quizIntro.on'), 'QUIZ-ב: מסך פתיחה אחרי אישור (בלי פרטי טופס, עם טלפון מהמכשיר)');
    await p.click('#quizStartBtn'); await p.waitForTimeout(200);
    await p.click('#qOpts .opt:text-is("עצמאי/ת או בעל/ת עסק.")'); await p.waitForTimeout(450);
    await p.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); 
    await p.evaluate(() => { Object.defineProperty(document, 'visibilityState', { value: 'hidden', configurable: true }); document.dispatchEvent(new Event('visibilitychange')); }); await p.waitForTimeout(200);
    ok(EV('quiz_abandon').length === 1 && EV('quiz_abandon')[0].body.q === 2 && EV('quiz_abandon')[0].body.pct === 17, 'QUIZ-ב: עזיבת הדף באמצע -> אירוע נטישה עם נקודת הנטישה (שאלה 2, 17%)');
    await p.click('#quizSkipBtn2'); await p.waitForTimeout(300);
    const qs15 = calls.filter(x => x.key === 'ING' && x.body && x.body.stage === 15);
    ok(await p.isVisible('#quizDone.on') && (await p.innerText('#qdTitle')).includes('אין בעיה') && await p.$('#waBtn') && EV('quiz_skip').length === 1 && EV('quiz_skip')[0].body.q === 2, 'QUIZ-ב: דילוג -> מסך המשך עם וואטסאפ, אירוע דילוג בשאלה 2');
    ok(qs15.length === 2 && qs15[1].body.how === 'skip' && qs15[1].body.q1 === 'עצמאי/ת או בעל/ת עסק.' && qs15[1].body.quiz_skipped === 'yes' && qs15[1].body.quiz_done === 'no' && qs15[1].body.quiz_pct === 17, 'QUIZ-ב: התשובה שנענתה נשמרה לליד גם אחרי דילוג (17%, skipped)');
    ok(!calls.some(x => x.key === 'ALERT' || x.key === 'LM'), 'QUIZ-ב: בלי ליד חדש');
    ok(errs.length === 0, 'QUIZ-ב: 0 שגיאות JS ' + JSON.stringify(errs));
    await c.close();
  }

  // 1ב) חזרה מאוחרת (אותו מכשיר, localStorage) + סרטון mp4: מתחיל/התקדמות/שגיאה
  {
    const { c, p, calls, errs } = await ctx(browser);
    await p.goto(BASE + 'landing_option2_warmup.html?marketer=rami', { waitUntil: 'load' }); await p.waitForTimeout(300);
    await p.evaluate(() => { localStorage.setItem('lp2_lead', JSON.stringify({name:'חוזר', phone:'0500000156', email:'r@example.com', marketer:'rami', variant:'warmup', lid:'abcdefabcdefabcdefabcdef', ts: 1})); localStorage.setItem('lp2_warm', JSON.stringify({stage:3, reached:{1:1,2:1,3:1}, pct:{1:100,2:60,3:0,4:0}, started:{1:1,2:1}, ms:{1:{25:1,50:1,75:1,100:1},2:{25:1,50:1},3:{},4:{}}, sig:{1:100,2:60}, score:45, call:{clicked:0,time:'',confirmed:0}, lid:'abcdefabcdefabcdefabcdef'})); sessionStorage.clear(); });
    const n0 = calls.length;
    await p.goto(BASE + 'landing_option2_warmup.html?lid=abcdefabcdefabcdefabcdef', { waitUntil: 'load' }); await p.waitForTimeout(400);
    ok(await p.isVisible('.stage[data-stage="3"]') && calls.length === n0, 'WARM: חזרה מאוחרת עם קישור אישי (אותו מכשיר) - חוזר לשלב 3 בלי רישום כפול');
    ok((await p.$eval('#dots .dot[data-go="2"] i', i => i.textContent)) === '✓', 'WARM: ההתקדמות הקודמת מוצגת');
    await c.close();
  }
  {
    const { c, p, calls, errs } = await ctx(browser);
    await c.route('**/landing_option2_warmup.html*', r => r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: file('landing_option2_warmup.html').toString().replace("1: {type:'', src:'', poster:'', vtt:'', dur:75}", "1: {type:'mp4', src:'/media/w1.mp4', poster:'/media/w1.jpg', vtt:'/media/w1.vtt', dur:75}") }));
    await c.route('**/media/**', () => {});   /* הסרטון 'נטען' בלי להסתיים - בלי שגיאה */
    await p.goto(BASE + 'landing_option2_warmup.html?marketer=rami', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(500);
    ok(await p.$('.video-box[data-video="1"] video[controls]') !== null && await p.$('.video-box[data-video="1"] video track[srclang="he"]') !== null, 'WARM mp4: נגן עם פקדים וכתוביות בעברית מורכב כשיש סרטון');
    await p.evaluate(() => { notePct(1, 30); notePct(1, 55); noteStart(1); });
    await p.waitForTimeout(200);
    const EV = ev => calls.filter(x => x.key === 'TRACK' && x.body && x.body.ev === ev);
    ok(EV('video_start').length === 1 && EV('video_25').length === 1 && EV('video_50').length === 1 && EV('video_75').length === 0, 'WARM mp4: אירועי התחלה, 25% ו-50% (ולא 75%) נרשמים פעם אחת');
    ok((await p.evaluate(() => state.score)) === 25 && (await p.evaluate(() => state.sig[1])) === 55, 'WARM mp4: צפייה ב-50%+ = חלק משמעותי -> ניקוד 25');
    await p.evaluate(() => notePct(1, 40));
    ok((await p.evaluate(() => state.pct[1])) === 55, 'WARM mp4: אחוז הצפייה לא יורד');
    ok(errs.length === 0, 'WARM mp4: 0 שגיאות JS ' + JSON.stringify(errs));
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
    ok(calls.some(x => x.key === 'TRACK' && x.body && x.body.ev === 'funnel_enter' && x.body.panel === 'w1' && x.body.marketer === 'rami'), 'WARM ישיר: אירוע כניסה לגיליון עם marketer');
    await p.goto(BASE + 'landing_option2_warmup.html?ws=4', { waitUntil: 'load' }); await p.waitForTimeout(300);
    await p.click('.btn-next.cta[data-cta="top"]'); await p.waitForTimeout(200);
    ok(await p.isVisible('#cPhone') && (await p.innerText('#callSub')).includes('לא זיהינו את הפרטים'), 'WARM ישיר: בלי פרטים - שדה טלפון לחזרה מופיע');
    await p.click('#times .time[data-t="מחר"]'); await p.click('#confirmBtn'); await p.waitForTimeout(150);
    ok(await p.isVisible('#ePhone.show') && !calls.some(x => x.key === 'CALL'), 'WARM ישיר: בלי טלפון תקין - שגיאה, בלי בקשה');
    await p.fill('#cPhone', '0500000157'); await p.click('#confirmBtn'); await p.waitForTimeout(400);
    const cb = (calls.find(x => x.key === 'CALL') || {}).body;
    ok(cb && cb.phone === '0500000157' && cb.call_time === 'מחר' && cb.heat === 100, 'WARM ישיר: עם טלפון - בקשת שיחה נשלחת');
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
