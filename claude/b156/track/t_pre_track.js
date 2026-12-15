/* ב156.1 - בדיקת Playwright למדידת המבקרים בדף המקדים (הכול מדומה: הדף מוגש מהתיקייה, כל הוק של Make נתפס, שום בקשה לא יוצאת).
   שימוש: node t_pre_track.js <dir> ; dir מכיל landing_option2_pre.html (מטולא), two-page-funnel-1.html, landing_option2_call.html, pixels.js, params.js, marketers.json, img/ */
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2] || '.');
const orig = process.argv[3] ? fs.readFileSync(process.argv[3], 'utf8') : null;
const file = n => fs.readFileSync(path.join(dir, n));
let pass = 0, fail = 0; const out = [];
function ok(c, m) { (c ? pass++ : fail++); const l = (c ? 'PASS ' : 'FAIL ') + m; out.push(l); console.log(l); }
const BASE = 'https://funnel.digitalonline.co.il/landing-pages/';
async function ctx(browser, ua) {
  const calls = [], errs = [];
  const c = await browser.newContext({ ...devices['iPhone 13'], locale: 'he-IL', ...(ua ? { userAgent: ua } : {}) });
  const p = await c.newPage();
  p.on('pageerror', e => errs.push(String(e)));
  await c.route('**/*', r => {
    const u = new URL(r.request().url());
    if (u.hostname === 'funnel.digitalonline.co.il') {
      const n = u.pathname.split('/').pop();
      if (/^landing_option2(_warmup|_pre|_call)?\.html$/.test(n) || n === 'two-page-funnel-1.html') return r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: file(n) });
      if (/^\/shared\/(pixels|params)\.js$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: file(n) });
      if (u.pathname === '/marketers/marketers.json') return r.fulfill({ status: 200, contentType: 'application/json', body: file('marketers.json') });
      if (u.pathname === '/landing-pages/img/b156_banner.jpg') return r.fulfill({ status: 200, contentType: 'image/jpeg', body: file('img/b156_banner.jpg') });
      if (/\.js$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
      return r.fulfill({ status: 200, contentType: 'text/html', body: '<html><body>stub</body></html>' });
    }
    if (u.hostname.endsWith('make.com')) {
      const pd = r.request().postData() || ''; let body;
      try { body = JSON.parse(pd); } catch (e) { body = Object.fromEntries(new URLSearchParams(pd)); }
      calls.push({ path: u.pathname, body, ct: r.request().headers()['content-type'] || '' });
      return r.fulfill({ status: 200, contentType: 'application/json', body: '{}' });
    }
    return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
  });
  return { c, p, calls, errs };
}
const TRK = 'axjt5wu2', OLD = '4l5p9w';
const trk = calls => calls.filter(x => x.path.includes(TRK));
(async () => {
  const browser = await chromium.launch();
  // 0) הטלאי משנה רק את שני הבלוקים
  if (orig) {
    const pat = fs.readFileSync(path.join(dir, 'landing_option2_pre.html'), 'utf8');
    const strip = s => s.replace(/\/\* ב156\.1 \(15\.12[\s\S]*?\n\}\)\(\);\n/, '').replace(/  try \{ if \(window\.__preTrack\)[^\n]*\n/, '');
    ok(strip(pat) === orig, 'rest of page identical to origin (only the two b156.1 blocks differ)');
    const toks = s => new Set(s.match(/[a-zA-Z0-9]{32}/g) || []); const added = [...toks(pat)].filter(t => !toks(orig).has(t));
    ok(added.length === 1 && added[0] === 'axjt5wu2oh5vf4zz9uut24s1m79ot6jc', 'only new long token is the NLP tracking hook id: ' + added.join(','));
  }
  // 1) ביקור רגיל של רחל: pre_view פעם אחת, variant=pre, mk=rachel, בלי int, המונה הישן עדיין נשלח
  {
    const { c, p, calls, errs } = await ctx(browser);
    await p.goto(BASE + 'landing_option2_pre.html?marketer=rachel&utm_source=fb&utm_campaign=x', { waitUntil: 'load' }); await p.waitForTimeout(700);
    const t = trk(calls);
    ok(t.length === 1 && t[0].body.ev === 'pre_view', 'one pre_view sent: ' + JSON.stringify(t.map(x => x.body.ev)));
    const b = t[0] && t[0].body || {};
    ok(b.variant === 'pre' && b.sid && b.vid && b.vid.length > 8 && b.dev === 'm-ios-web' && b.qs === 'marketer=rachel&utm_source=fb&utm_campaign=x', 'fields: ' + JSON.stringify({ variant: b.variant, dev: b.dev, qs: b.qs, vidlen: (b.vid || '').length }));
    ok(b.x === 'mk=rachel', 'x=mk=rachel (no int): ' + b.x);
    ok(!/0500|@|בדיקה/.test(JSON.stringify(b)), 'no personal data in track body');
    ok(calls.some(x => x.path.includes(OLD) && x.body && x.body.metric === 'entry' && x.body.panel === '2'), 'old f2_entry counter still sent');
    const vid1 = b.vid;
    await p.goto(BASE + 'landing_option2_pre.html?marketer=rachel', { waitUntil: 'load' }); await p.waitForTimeout(500);
    const t2 = trk(calls);
    ok(t2.length === 2 && t2[1].body.vid === vid1 && t2[1].body.sid !== t2[0].body.sid, 'second visit: same vid, new sid');
    ok(errs.length === 0, 'no JS errors: ' + errs.join(' | '));
    await c.close();
  }
  // 2) קישור בדיקה: int=1, ואז נשמר גם בלי test בכתובת (nlp_int)
  {
    const { c, p, calls } = await ctx(browser);
    await p.goto(BASE + 'landing_option2_pre.html?marketer=rachel&test=1', { waitUntil: 'load' }); await p.waitForTimeout(500);
    ok(trk(calls)[0].body.x === 'int=1;mk=rachel', 'test link: x=' + trk(calls)[0].body.x);
    await p.goto(BASE + 'landing_option2_pre.html?marketer=rachel', { waitUntil: 'load' }); await p.waitForTimeout(500);
    ok(trk(calls)[1].body.x === 'int=1;mk=rachel', 'int sticks via localStorage: x=' + trk(calls)[1].body.x);
    await c.close();
  }
  // 3) בלי משווק, אנדרואיד בתוך אינסטגרם, aff= כקוד
  {
    const { c, p, calls } = await ctx(browser, 'Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36 Instagram 300.0');
    await p.goto(BASE + 'landing_option2_pre.html', { waitUntil: 'load' }); await p.waitForTimeout(500);
    ok(trk(calls)[0].body.x === '' && trk(calls)[0].body.dev === 'm-android-ig' && trk(calls)[0].body.qs === '', 'no marketer: x empty, dev=' + trk(calls)[0].body.dev);
    await p.goto(BASE + 'landing_option2_pre.html?aff=Karlin&x=<b>', { waitUntil: 'load' }); await p.waitForTimeout(500);
    ok(trk(calls)[1].body.x === 'mk=karlin', 'aff= lowercased and cleaned: x=' + trk(calls)[1].body.x);
    await c.close();
  }
  // 4) שליחת טופס (funnel6): pre_lead לפני המעבר, עם v=funnel6, בלי פרטים אישיים; הליד מנג'ר ומסע הליד עדיין נשלחים
  for (const v of ['funnel6', 'video']) {
    const { c, p, calls, errs } = await ctx(browser);
    await p.goto(BASE + 'landing_option2_pre.html?marketer=rachel&lp2v=' + v, { waitUntil: 'load' }); await p.waitForTimeout(500);
    await p.evaluate(() => openPopup());
    await p.fill('#fName', 'בדיקה ב156'); await p.fill('#fPhone', '0500000156'); await p.fill('#fEmail', 'b156@example.com'); await p.check('#legalBox');
    await p.click('#popupBtn'); await p.waitForTimeout(1500);
    const t = trk(calls);
    ok(t.length === 2 && t[1].body.ev === 'pre_lead' && t[1].body.x === 'mk=rachel;v=' + v && t[1].body.sid === t[0].body.sid, v + ': pre_lead sent: ' + JSON.stringify(t.map(x => x.body.ev + '|' + x.body.x)));
    ok(!/0500|@|בדיקה/.test(JSON.stringify(t)), v + ': no personal data in track bodies');
    ok(calls.some(x => x.path.includes('j4ktyl')) && calls.some(x => x.path.includes('9nycxw')), v + ': lead manager + journey hooks still called');
    ok(p.url().includes(v === 'video' ? 'landing_option2_call.html' : 'two-page-funnel-1.html'), v + ': navigated to ' + p.url().split('/').pop().split('?')[0]);
    ok(errs.length === 0, v + ': no JS errors: ' + errs.join(' | '));
    await c.close();
  }
  // 5) טופס לא תקין: בלי pre_lead
  {
    const { c, p, calls } = await ctx(browser);
    await p.goto(BASE + 'landing_option2_pre.html?marketer=rachel', { waitUntil: 'load' }); await p.waitForTimeout(400);
    await p.evaluate(() => openPopup()); await p.fill('#fName', 'x'); await p.click('#popupBtn'); await p.waitForTimeout(600);
    ok(trk(calls).length === 1, 'invalid form: no pre_lead');
    await c.close();
  }
  // 6) צילום מסך - הדף נראה כמו קודם
  {
    const { c, p } = await ctx(browser);
    await p.goto(BASE + 'landing_option2_pre.html?marketer=rachel', { waitUntil: 'load' }); await p.waitForTimeout(600);
    fs.mkdirSync(path.join(__dirname, 'shots'), { recursive: true });
    await p.screenshot({ path: path.join(__dirname, 'shots', 'pre_track.png'), fullPage: false });
    ok(!(await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1)), 'no horizontal overflow');
    await c.close();
  }
  await browser.close();
  out.push(`RESULT ${pass}/${pass + fail} passed`); console.log(out[out.length - 1]);
  fs.writeFileSync(path.join(__dirname, 't_pre_track.out'), out.join('\n') + '\n');
  process.exit(fail ? 1 : 0);
})();
