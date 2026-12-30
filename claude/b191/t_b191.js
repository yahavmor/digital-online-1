// ב191 / מע55 (30.12): בדיקת המעבר האוטומטי לסרטון הבא בדף ההדרכה (Playwright, ההוקים מיורטים, בלי רשת).
// שימוש: node claude/b191/t_b191.js [נתיב לדף]   (ברירת מחדל: landing-pages/landing_option2_warmup.html בענף)
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path');
const FILE = path.resolve(process.argv[2] || path.join(__dirname, '../../landing-pages/landing_option2_warmup.html'));
let pass = 0, fail = 0; const ok = (c, m) => { if (c) { pass++; console.log('PASS', m); } else { fail++; console.log('FAIL', m); } };
const html = fs.readFileSync(FILE, 'utf8');
// סרטון 1 ו-2 = mp4 מדומה (הקובץ מוגש ריק), כדי שייווצר אלמנט <video> שאפשר לשגר בו 'ended'
// בבדיקה: הסרטונים האמיתיים (mp4) מוגשים כקובץ ריק, ומאזין השגיאה של הנגן מנוטרל כדי שאלמנט ה-<video> יישאר ואפשר יהיה לשגר בו 'ended'.
// שלבים 3-4 בלי סרטון (מקום שמור) - כדי לבדוק מעבר לשלב בלי נגן.
const page = html.replace("v.addEventListener('error', function(){", "v.addEventListener('error_off', function(){")
  .replace(/VIDEOS = VIDEO_SETS\[VIDEO_VER\] \|\| VIDEO_SETS\.v1;/g, "VIDEOS = VIDEO_SETS[VIDEO_VER] || VIDEO_SETS.v1; VIDEOS[3] = {type:'', src:''}; VIDEOS[4] = {type:'', src:''};");
if (!/error_off/.test(page)) { console.log('FAIL: error listener anchor not found'); process.exit(1); }
(async () => {
  const browser = await chromium.launch();
  const c = await browser.newContext({ ...devices['iPhone 13'], locale: 'he-IL' });
  const p = await c.newPage(); const hooks = []; const errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  await c.route('**/*', r => {
    const u = r.request().url();
    if (u.includes('hook.eu1.make.com')) { try { hooks.push(JSON.parse(r.request().postData() || '{}')); } catch (e) { hooks.push({}); } return r.fulfill({ status: 200, body: 'ok' }); }
    if (new URL(u).pathname.endsWith('landing_option2_warmup.html')) return r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: page });
    if (/\.(mp4|jpg|vtt)$/.test(new URL(u).pathname)) return r.fulfill({ status: 200, contentType: 'video/mp4', body: Buffer.alloc(16) });
    if (/\/shared\/(pixels|params)\.js$/.test(u)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: fs.readFileSync(path.join(__dirname, '../b155/work', path.basename(u))) });
    if (u.endsWith('marketers.json')) return r.fulfill({ status: 200, contentType: 'application/json', body: fs.readFileSync(path.join(__dirname, '../b155/work/marketers.json')) });
    return r.fulfill({ status: 204, body: '' });
  });
  await p.addInitScript(() => { try { sessionStorage.setItem('lp2_lead', JSON.stringify({ phone: '0500000191', name: 'בדיקה מע55', email: 'test@example.com', lid: 'abcdefabcdefabcdefabcdef' })); } catch (e) {} });
  await p.goto('https://funnel.digitalonline.co.il/landing-pages/landing_option2_warmup.html?marketer=yahav&lp2v=warmup'); await p.waitForTimeout(800);
  const EV = n => hooks.filter(b => b.metric === 'warm_event' && b.ev === n);
  ok(await p.evaluate(() => typeof autoNext === 'function' && AUTO_NEXT === true), 'autoNext קיים ו-AUTO_NEXT דולק');
  ok(await p.evaluate(() => state.stage === 1 && !!document.querySelector('.video-box[data-video="1"] video')), 'שלב 1 עם אלמנט וידאו');
  // סוף סרטון 1 -> שלב 2
  await p.evaluate(() => { document.querySelector('.video-box[data-video="1"] video').dispatchEvent(new Event('ended')); }); await p.waitForTimeout(600);
  ok(await p.evaluate(() => state.stage === 2 && document.querySelector('.stage[data-stage="2"]').classList.contains('on')), 'אחרי ended של סרטון 1: הדף בשלב 2');
  ok(EV('auto_next').length === 1 && EV('auto_next')[0].video === 1, 'אירוע auto_next (video 1) נרשם פעם אחת');
  ok(EV('stage_2').length === 1 && EV('stage_2')[0].how === 'auto', 'stage_2 נרשם עם how=auto');
  ok(EV('video_100').length === 1 && EV('video_100')[0].video === 1, 'video_100 לסרטון 1 נרשם');
  ok(await p.evaluate(() => state.pct[1] === 100 && !!state.reached[2]), 'המצב: סרטון 1 = 100%, שלב 2 הושג');
  ok(await p.evaluate(() => !!document.querySelector('.video-box[data-video="2"] video')), 'הסרטון של שלב 2 הורכב (ניסיון ניגון; אם נחסם - auto_play_blocked)');
  ok(await p.evaluate(() => document.querySelector('#dots .dot[data-go="2"]').classList.contains('cur')), 'פס ההתקדמות על שלב 2');
  // ended חוזר על סרטון 1 (כשכבר לא בשלב 1) - לא קופץ שוב
  await p.evaluate(() => { document.querySelector('.video-box[data-video="1"] video').dispatchEvent(new Event('ended')); }); await p.waitForTimeout(300);
  ok(await p.evaluate(() => state.stage === 2) && EV('auto_next').length === 1, 'ended נוסף של סרטון 1 כשכבר בשלב 2 - בלי קפיצה נוספת');
  // חזרה אחורה לסרטון 1 ואז ended - עוברים לשלב 2 (הצופה חזר בעצמו)
  await p.evaluate(() => showStage(1, 'back')); await p.evaluate(() => { document.querySelector('.video-box[data-video="1"] video').dispatchEvent(new Event('ended')); }); await p.waitForTimeout(300);
  ok(await p.evaluate(() => state.stage === 2) && EV('auto_next').length === 2 && EV('stage_2').length === 1, 'חזרה לסרטון 1 ו-ended: שוב לשלב 2, stage_2 לא נרשם פעמיים');
  // סוף סרטון 2 -> שלב 3 (בלי סרטון - מקום שמור)
  await p.evaluate(() => { document.querySelector('.video-box[data-video="2"] video').dispatchEvent(new Event('ended')); }); await p.waitForTimeout(400);
  ok(await p.evaluate(() => state.stage === 3) && EV('stage_3').length === 1 && EV('stage_3')[0].how === 'auto', 'סוף סרטון 2: שלב 3 (how=auto)');
  // דף ברקע - לא קופצים
  await p.evaluate(() => { Object.defineProperty(document, 'visibilityState', { value: 'hidden', configurable: true }); autoNext(3); });
  ok(await p.evaluate(() => state.stage === 3), 'כשהדף ברקע autoNext לא מזיז שלב');
  await p.evaluate(() => { Object.defineProperty(document, 'visibilityState', { value: 'visible', configurable: true }); });
  // שלב 4: autoNext(4) לא עושה כלום
  await p.evaluate(() => { showStage(4, 'next'); autoNext(4); }); await p.waitForTimeout(200);
  ok(await p.evaluate(() => state.stage === 4), 'autoNext(4) לא משנה כלום בשלב האחרון');
  // רשומת הליד למאגר נשלחה עם השלב (syncLead)
  const ing = hooks.filter(b => b.stage && b.last_stage);
  ok(ing.some(b => String(b.last_stage) === '2' && b.how === 'auto'), 'רשומת המאגר של שלב 2 נשלחה עם how=auto');
  ok(errs.length === 0, 'בלי שגיאות JS' + (errs.length ? ': ' + errs.join(' | ') : ''));
  await browser.close();
  console.log(`\n${pass}/${pass + fail} passed`); process.exit(fail ? 1 : 0);
})();
