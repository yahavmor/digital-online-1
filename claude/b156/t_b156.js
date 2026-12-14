/* ב156 - בדיקת Playwright לדף המקדים (הכול מדומה: הדפים מוגשים מהתיקייה, כל הוק של Make נתפס, שום בקשה לא יוצאת).
   שימוש: node t_b156.js <dir> - dir מכיל landing_option2.html (מטולא ב155), landing_option2_pre.html, landing_option2_warmup.html, pixels.js, params.js, marketers.json
   כותב t_b156.out ו-shots/*.png */
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2] || '.');
const file = n => fs.readFileSync(path.join(dir, n));
const outLines = []; let pass = 0, fail = 0;
function ok(cond, msg) { (cond ? pass++ : fail++); const l = (cond ? 'PASS ' : 'FAIL ') + msg; outLines.push(l); console.log(l); }
const BASE = 'https://funnel.digitalonline.co.il/landing-pages/';
let NOIMG = false;   // כשאמת: הבאנר מחזיר 404 (בדיקת המסך בלי באנר)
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
      if (/^landing_option2(_warmup|_pre|_pre_regular|_call)?\.html$/.test(n)) return r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: file(n) });
      if (n === 'two-page-funnel-1.html') return r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: file(n) });
      if (/^\/shared\/(pixels|params)\.js$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: file(n) });
      if (u.pathname === '/marketers/marketers.json') return r.fulfill({ status: 200, contentType: 'application/json', body: file('marketers.json') });
      if (/\.js$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
      if (u.pathname === '/landing-pages/img/b156_banner.jpg') return NOIMG ? r.fulfill({ status: 404, body: '' }) : r.fulfill({ status: 200, contentType: 'image/jpeg', body: file('img/b156_banner.jpg') });   // הבאנר (NOIMG: בדיקת הנפילה)
      if (/\.mp4$/.test(u.pathname)) return;   // קובץ וידאו: נשאר בהמתנה, אחרת הנגן נופל למקום השמור
      return r.fulfill({ status: 200, contentType: 'text/html', body: '<html><body>stub ' + u.pathname + '</body></html>' });
    }
    if (u.hostname.endsWith('make.com')) {
      let b = null; try { b = JSON.parse(r.request().postData() || 'null'); } catch (e) { b = r.request().postData(); }
      const key = Object.keys(HOOKS).find(k => u.pathname.includes(HOOKS[k])) || 'OTHER';
      calls.push({ key, body: b, path: u.pathname });
      return r.fulfill({ status: 200, contentType: 'application/json', body: '{}' });
    }
    return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
  });
  return { c, p, calls, errs };
}
const submit = async (p, page, qs) => {
  await p.goto(BASE + page + (qs ? '?' + qs : ''), { waitUntil: 'load' }); await p.waitForTimeout(400);
  await p.evaluate(() => openPopup());
  await p.fill('#fName', 'בדיקה ב156'); await p.fill('#fPhone', '0500000156'); await p.fill('#fEmail', 'b156@example.com'); await p.check('#legalBox');
  await p.click('#popupBtn'); await p.waitForTimeout(900);
};
const shot = (p, n) => p.screenshot({ path: path.join(__dirname, 'shots', n + '.png'), fullPage: true });
const strip = b => { const o = {}; Object.keys(b || {}).sort().forEach(k => { if (k !== 'variant' && k !== 'qs' && k !== 'timestamp') o[k] = b[k]; }); return JSON.stringify(o); };
const stripQs = q => { const u = new URLSearchParams(q); return [...u.entries()].filter(([k]) => k !== 'variant').sort().map(e => e.join('=')).join('&'); };

(async () => {
  const browser = await chromium.launch();
  fs.mkdirSync(path.join(__dirname, 'shots'), { recursive: true });

  // 1) תוכן הדף המקדים
  {
    const { c, p, errs } = await ctx(browser);
    await p.goto(BASE + 'landing_option2_pre.html?marketer=rachel&utm_source=fb', { waitUntil: 'load' }); await p.waitForTimeout(500);
    const txt = await p.evaluate(() => document.body.innerText);
    const cardVis = await p.$eval('.card', c => { const k = c.cloneNode(true); k.querySelectorAll('.sr-only').forEach(e => e.remove()); document.body.appendChild(k); const t = k.innerText; k.remove(); return t; });
    ok(!/הכנסה מהבית/.test(cardVis) && !/לומדים, עובדים/.test(cardVis) && (await p.$eval('#heroH1', h => h.tagName + '|' + h.textContent.trim() + '|' + (h.offsetWidth <= 1 && h.offsetHeight <= 1))) === 'H1|הכנסה מהבית זה אפשרי!|true' && (await p.$eval('#heroSub', h => h.offsetWidth <= 1)), 'PRE 14.12: הכותרת והשורה לא על המסך (כתובות בבאנר); h1 נסתר לנגישות');
    ok((await p.$eval('#heroBanner', i => i.complete && i.naturalWidth)) === 1254 && (await p.$eval('#heroBanner', i => Math.round(i.getBoundingClientRect().width) > 250 && Math.abs(i.getBoundingClientRect().width - i.getBoundingClientRect().height) < 2)), 'PRE 14.12: הבאנר נטען (1254px) ומוצג ריבועי ברוחב הכרטיס');
    ok(!/נמאס לכם לחשב/.test(txt) && !/7,000/.test(txt) && !/הסבר ברור|גישה מאובטחת/.test(txt) && !/המדריך החינמי שלך/.test(txt) && !(await p.$('.icon-row')) && !(await p.$('.proof-strip')) && !(await p.$('.micro-copy')), 'PRE גרסה 2: בלי הכאב, בלי +7,000, בלי אייקונים, בלי שורות נוספות');
    ok(/קבלו מדריך חינם/.test(txt) && (await p.$$eval('.card > *', els => els.filter(e => getComputedStyle(e).display !== 'none').map(e => e.tagName + '.' + e.className).join(','))) === 'BUTTON.hero-banner-btn,H1.card-headline sr-only,DIV.card-sub sr-only,BUTTON.btn-main', 'PRE גרסה 2 + באנר: על המסך רק הבאנר והכפתור (כותרת ושורה נסתרות)');
    ok((await p.$eval('#heroBanner', i => i.getAttribute('src'))) === 'img/b156_banner.jpg' && (await p.$eval('#heroBannerBtn', b => b.getAttribute('onclick') + '|' + b.getAttribute('aria-label'))) === 'openPopup()|הכנסה מהבית זה אפשרי! קבלו מדריך חינם', 'PRE: הבאנר בתוך כפתור שפותח את הטופס, עם תווית נגישות');
    ok(!(await p.$eval('#popup', e => e.classList.contains('open'))), 'PRE: הטופס סגור לפני הלחיצה');
    await p.click('#heroBanner'); await p.waitForTimeout(300);
    ok(await p.isVisible('#fName') && await p.isVisible('#fPhone'), 'PRE 14.12: לחיצה על הבאנר פותחת את הטופס');
    await p.evaluate(() => document.getElementById('popup').classList.remove('open')); await p.waitForTimeout(200);
    ok(!/ספרות|₪|שקלים|אלפי|הכנסה של|מובטח/.test(txt), 'PRE: בלי סכומים ובלי הבטחות');
    ok(await p.title() === 'דיגיטל אונליין | הכנסה מהבית זה אפשרי', 'PRE: כותרת הדפדפן');
    ok(await p.isVisible('.btn-main') && (await p.innerText('.btn-main')).includes('קבלו מדריך חינם'), 'PRE: כפתור ראשי');
    await shot(p, 'pre');
    await p.evaluate(() => openPopup()); await p.waitForTimeout(300);
    ok((await p.innerText('.popup-title')).includes('המדריך (סרטון קצר)'), 'PRE: כותרת הפופאפ עם הגישור מדריך = סרטון');
    ok(!(await p.$('.popup-sub')) && !/נשלח לאלפים/.test(await p.evaluate(() => document.body.innerText)), 'PRE 14.12: בלי "זה כבר נשלח לאלפים" בפופאפ');
    ok(await p.isVisible('#fName') && await p.isVisible('#fPhone') && await p.isVisible('#fEmail') && await p.isVisible('#legalBox'), 'PRE: אותו טופס (שם, טלפון, מייל, אישור)');
    await shot(p, 'pre_popup');
    ok(errs.length === 0, 'PRE: 0 שגיאות JS ' + JSON.stringify(errs));
    await c.close();
  }

  // 1ב) אם הבאנר לא נטען: הכותרת והשורה חוזרות למסך (לא נשאר כרטיס ריק)
  {
    NOIMG = true;
    const { c, p, errs } = await ctx(browser);
    await p.goto(BASE + 'landing_option2_pre.html?marketer=rachel', { waitUntil: 'load' }); await p.waitForTimeout(500);
    const txt = await p.evaluate(() => document.body.innerText);
    ok(/הכנסה מהבית זה אפשרי!/.test(txt) && /לומדים, עובדים ויוצרים לעצמכם עתיד כלכלי חדש/.test(txt) && (await p.$eval('#heroH1', h => h.offsetWidth > 100)) && !(await p.isVisible('#heroBannerBtn')) && (await p.isVisible('#heroPh')), 'PRE נפילה: בלי באנר - כותרת ושורה על המסך, סימון תקלה');
    ok(errs.length === 0, 'PRE נפילה: 0 שגיאות JS');
    await c.close(); NOIMG = false;
  }

  // 2) טופס בדף המקדים מול הטופס בדף הקיים - אותם הוקים ואותו תוכן (חוץ מ-variant)
  let preCalls, baseCalls;
  {
    const a = await ctx(browser);
    await submit(a.p, 'landing_option2_pre.html', 'marketer=rachel&utm_source=fb');
    preCalls = a.calls; const url = a.p.url();
    ok(/landing_option2_warmup\.html\?marketer=rachel&utm_source=fb$/.test(url), 'PRE: אחרי הטופס - משפך החימום עם אותם פרמטרים: ' + url);
    ok(!/phone=|email=/.test(url), 'PRE: הכתובת בלי טלפון ומייל');
    const sl = await a.p.evaluate(() => sessionStorage.getItem('lp2_lead'));
    ok(sl && JSON.parse(sl).variant === 'warmup' && JSON.parse(sl).marketer === 'rachel', 'PRE: lp2_lead עם variant=warmup ו-marketer=rachel');
    await a.p.waitForTimeout(300);
    ok(a.calls.some(x => x.key === 'ING' && x.body && x.body.stage === 11 && x.body.variant === 'warmup'), 'PRE: המשפך נפתח ורושם warm_1');
    ok(a.errs.length === 0, 'PRE: 0 שגיאות JS בזרימה ' + JSON.stringify(a.errs));
    await a.c.close();
    const b = await ctx(browser);
    await submit(b.p, 'landing_option2.html', 'marketer=rachel&utm_source=fb&lp2v=video');
    baseCalls = b.calls; await b.c.close();
  }
  {
    const pick = (calls, key, f) => calls.filter(x => x.key === key && (!f || f(x.body)));
    for (const [key, f, label] of [['ING', b => b && b.stage === 1, 'קליטה שלב 1'], ['LM', null, 'ליד מנג\'ר'], ['ALERT', null, 'התראה לבן'], ['TRACK', b => b && b.metric === 'landing', 'גיליון אירועים (landing)']]) {
      const x = pick(preCalls, key, f), y = pick(baseCalls, key, f);
      const same = x.length === 1 && y.length === 1 && x[0].path === y[0].path && strip(x[0].body) === strip(y[0].body) &&
        (key !== 'LM' || stripQs(x[0].body.qs) === stripQs(y[0].body.qs));
      ok(same, 'PRE=קיים: ' + label + ' - אותו הוק ואותו תוכן' + (same ? '' : ' ' + JSON.stringify([x.map(z => z.body), y.map(z => z.body)])));
    }
    const lm = pick(preCalls, 'LM')[0];
    ok(lm && /lm_supplier=45165/.test(lm.body.qs) && /page=landing_option2/.test(lm.body.qs), 'PRE: ליד מנג\'ר עם ספק של רחל לפי marketers.json');
    ok(!preCalls.some(x => x.key === 'TRACK' && x.body && x.body.metric === 'entry' && String(x.body.panel) === '6'), 'PRE: בלי entry panel 6');
    ok(!preCalls.some(x => x.key === 'CALL'), 'PRE: בלי בקשת שיחה מהדף המקדים');
  }

  // 3) בלי פרמטרים ובלי lp2v - עדיין משפך החימום (הכפייה), ו-?lp2v=video עוקף
  for (let i = 0; i < 6; i++) {
    const { c, p } = await ctx(browser);
    await submit(p, 'landing_option2_pre.html', '');
    if (!/landing_option2_warmup\.html$/.test(p.url())) { ok(false, 'PRE: בלי lp2v - לא הגיע למשפך: ' + p.url()); await c.close(); break; }
    await c.close(); if (i === 5) ok(true, 'PRE: 6 שליחות בלי lp2v - כולן למשפך החימום');
  }
  {
    const { c, p } = await ctx(browser);
    await submit(p, 'landing_option2_pre.html', 'lp2v=video');
    ok(/landing_option2_call\.html\?lp2v=video$/.test(p.url()), 'PRE: ?lp2v=video עוקף לדף השיחה (בדיקות)');
    await c.close();
  }
  // 4) הדף הקיים: בלי lp2v - שלוש הזרועות (ב155: warmup מול המסלול הנוכחי)
  {
    let seen = new Set();
    for (let i = 0; i < 20; i++) { const { c, p } = await ctx(browser); await submit(p, 'landing_option2.html', ''); const u = p.url(); seen.add(/warmup/.test(u) ? 'warmup' : /call/.test(u) ? 'video' : /two-page-funnel/.test(u) ? 'funnel6' : u); await c.close(); }
    ok(seen.has('warmup') && seen.has('video') && seen.has('funnel6') && seen.size === 3, 'LP קיים: 20 שליחות בלי lp2v - warmup, video ו-funnel6 ' + JSON.stringify([...seen]));
  }
  // 5) פיקסל לפי marketer עדיין נטען (pixels.js) בדף המקדים
  {
    const { c, p } = await ctx(browser);
    const reqs = []; p.on('request', r => reqs.push(r.url()));
    await p.goto(BASE + 'landing_option2_pre.html?marketer=yahav', { waitUntil: 'load' }); await p.waitForTimeout(600);
    ok(reqs.some(u => /\/shared\/pixels\.js/.test(u)) && reqs.some(u => /marketers\.json/.test(u)), 'PRE: pixels.js ו-marketers.json נטענים כמו בקיים');
    await c.close();
  }

  // ט) 13.12 (יהב): בלי טיימר בדף המקדים
  {
    const { c, p, errs } = await ctx(browser);
    await p.goto(BASE + 'landing_option2_pre.html?marketer=rachel', { waitUntil: 'load' }); await p.waitForTimeout(500);
    const n = await p.evaluate(() => document.querySelectorAll('.countdown-clock, .cd-secs, .cd-mins, script[src*="countdown"]').length);
    ok(n === 0, 'PRE: אין טיימר של דקה ואין countdown.js (' + n + ')');
    ok(errs.length === 0, 'PRE בלי טיימר: 0 שגיאות JS ' + JSON.stringify(errs));
    await c.close();
  }
  // י) מצב רגיל (--regular): הדף המקדים בלבד, אחרי הטופס המסלול הרגיל (סרטון/משפך 6), בלי משפך החימום
  {
    const seen = {}; let callsLast = null, errsAll = [];
    for (let i = 0; i < 12; i++) {
      const { c, p, calls, errs } = await ctx(browser);
      await submit(p, 'landing_option2_pre_regular.html', 'marketer=rachel');
      await p.waitForTimeout(600);
      const u = new URL(p.url()); const v = /landing_option2_call/.test(u.pathname) ? 'video' : /two-page-funnel-1/.test(u.pathname) && u.searchParams.get('panel') === '6' ? 'funnel6' : /warmup/.test(u.pathname) ? 'warmup' : 'other:' + u.pathname;
      seen[v] = (seen[v] || 0) + 1; callsLast = calls; errsAll = errsAll.concat(errs); await c.close();
    }
    ok(!seen.warmup && !Object.keys(seen).some(k => k.startsWith('other')) && seen.video && seen.funnel6, 'REGULAR: 12 שליחות - רק סרטון/משפך 6 כמו בדף הקיים, בלי warmup ' + JSON.stringify(seen));
    const lm = callsLast.find(x => x.key === 'LM'), ing = callsLast.find(x => x.key === 'ING');
    ok(lm && /lm_supplier=45165/.test(lm.path + JSON.stringify(lm.body)), 'REGULAR: ליד מנג\'ר עם הספק של רחל');
    ok(ing && ing.body && String(ing.body.stage) === '1' && ing.body.marketer === 'rachel', 'REGULAR: INGEST שלב 1, marketer=rachel');
    ok(errsAll.length === 0, 'REGULAR: 0 שגיאות JS');
    const { c, p } = await ctx(browser);
    await p.goto(BASE + 'landing_option2_pre_regular.html?marketer=rachel', { waitUntil: 'load' }); await p.waitForTimeout(400);
    const txt = await p.evaluate(() => document.body.innerText.replace(/\n/g, ' '));
    ok(/הכנסה מהבית\s*זה אפשרי!/.test(txt) && /קבלו מדריך חינם/.test(txt) && !(await p.$('.countdown-clock')), 'REGULAR: אותם טקסטים, בלי טיימר');
    await c.close();
  }
  // יא) סגירת בדיקת הסרטון במסלול הרגיל (יהב 13.12): בשתי הזרועות הליד מקבל סרטון מיד אחרי הטופס
  {
    const { c, p, calls, errs } = await ctx(browser);
    await submit(p, 'landing_option2_pre_regular.html', 'marketer=rachel&lp2v=video'); await p.waitForTimeout(900);
    ok(/landing_option2_call\.html/.test(p.url()) && new URL(p.url()).searchParams.get('marketer') === 'rachel', 'REGULAR/video: אחרי הטופס דף השיחה, קוד המשווקת נשמר בקישור הסופי ' + p.url());
    const hasVideo = await p.evaluate(() => !!document.querySelector('.video-box video, .video-box iframe') && /7 דקות/.test(document.body.innerText));
    const vcfg = await p.evaluate(() => (typeof VIDEO === 'object' && VIDEO.type) || '');
    ok(hasVideo && vcfg === 'mp4', 'REGULAR/video: הסרטון (ע32, mp4) מורכב בראש דף השיחה, לפני בקשת השיחה');
    ok(errs.length === 0, 'REGULAR/video: 0 שגיאות JS ' + JSON.stringify(errs));
    await c.close();
  }
  {
    const { c, p, calls, errs } = await ctx(browser);
    await submit(p, 'landing_option2_pre_regular.html', 'marketer=rachel&lp2v=funnel6'); await p.waitForTimeout(1200);
    const u = new URL(p.url());
    ok(/two-page-funnel-1\.html$/.test(u.pathname) && u.searchParams.get('panel') === '6' && u.searchParams.get('marketer') === 'rachel', 'REGULAR/funnel6: אחרי הטופס משפך 6, קוד המשווקת נשמר בקישור הסופי');
    const v = await p.evaluate(() => { const v = document.getElementById('vimeoPlayer'); return v ? v.tagName + '|' + (v.getAttribute('src') || '') : ''; });
    ok(/^VIDEO\|.*two-page-funnel-video1\.mp4$/.test(v), 'REGULAR/funnel6: סרטון 1 של המשפך הקיים בראש הדף (' + v + ')');
    ok(calls.some(x => x.key === 'TRACK' && x.body && x.body.metric === 'video_1' && String(x.body.panel) === '6'), 'REGULAR/funnel6: נרשם video_1 לפאנל 6');
    await c.close();
  }
  await browser.close();
  outLines.push('TOTAL ' + pass + '/' + (pass + fail));
  fs.writeFileSync(path.join(__dirname, 't_b156.out'), outLines.join('\n') + '\n');
  console.log('TOTAL ' + pass + '/' + (pass + fail));
})().catch(e => { console.error(e); process.exit(1); });
