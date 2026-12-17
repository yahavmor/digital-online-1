/* ב163: בדיקת דף השיעור ל-DM (Playwright, iPhone 13). קבצים מקומיים דרך route, בלי רשת אמיתית.
   הרצה: node claude/b163/t_b163.js   (מתיקיית הרפו) */
const { chromium, devices } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..', '..');
const HTML = fs.readFileSync(path.join(__dirname, 'lesson_dm.html'), 'utf8').replace('https://hook.eu1.make.com/qah972v3i0fauppa3sqmkh931uiwujxe', 'https://hook.eu1.make.com/TESTMC');
const BASE = 'https://funnel.digitalonline.co.il/nlp/';
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) { pass++; console.log('  ✓ ' + m); } else { fail++; console.log('  ✗ ' + m); } };
const qs = s => Object.fromEntries(new URLSearchParams(s || ''));

async function ctx(browser, dev) {
  const c = await browser.newContext(dev ? devices[dev] : { viewport: { width: 1280, height: 900 } });
  const log = { track: [], mc: [], go: [] };
  await c.addInitScript(() => { navigator.sendBeacon = () => false; });   /* שהאירועים יעברו ב-fetch ויתפסו ב-route */
  await c.route('**/*', async route => {
    const u = route.request().url(), m = route.request().method();
    if (u.startsWith(BASE + 'lesson_dm.html')) return route.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: HTML });
    if (u.includes('/nlp/assets/lesson/lesson_720p.mp4')) return route.fulfill({ status: 200, contentType: 'video/mp4', body: m === 'HEAD' ? '' : Buffer.alloc(16) });
    if (u.includes('/nlp/assets/')) { const p = path.join(ROOT, 'nlp', u.split('/nlp/')[1].split('?')[0]); return fs.existsSync(p) ? route.fulfill({ path: p }) : route.fulfill({ status: 404, body: '' }); }
    if (u.includes('hook.eu1.make.com/TESTMC')) { log.mc.push(qs(route.request().postData())); return route.fulfill({ status: 200, body: 'Accepted' }); }
    if (u.includes('hook.eu1.make.com/')) { log.track.push(qs(route.request().postData())); return route.fulfill({ status: 200, body: 'Accepted' }); }
    if (u.startsWith(BASE + 'go.html')) { log.go.push(u); return route.fulfill({ status: 200, contentType: 'text/html', body: '<title>go</title>GO' }); }
    return route.fulfill({ status: 204, body: '' });   /* Clarity, Meta, פונטים */
  });
  return { c, log };
}
const wait = ms => new Promise(r => setTimeout(r, ms));

(async () => {
  const browser = await chromium.launch();
  console.log('1) ביקור מהמניצ\'אט עם מזהה מנוי');
  {
    const { c, log } = await ctx(browser, 'iPhone 13');
    const p = await c.newPage();
    await p.goto(BASE + 'lesson_dm.html?mc=12345678&utm_source=instagram&utm_medium=dm&utm_campaign=lesson_dm&utm_content=word1&test=1');
    await wait(400);
    const v0 = log.track.find(e => e.ev === 'ldm_view');
    ok(v0 && v0.variant === 'lesson_dm' && /(^|;)mc=12345678(;|$)/.test(v0.x) && /int=1/.test(v0.x), 'ldm_view לגיליון: variant=lesson_dm, x עם mc ו-int=1');
    ok(log.mc.some(e => e.ev === 'ldm_view' && e.mc === '12345678' && e.page === 'lesson_dm'), 'ldm_view לתרחיש התגיות עם mc');
    const href = await p.getAttribute('#cta', 'href');
    ok(/go\.html\?utm_source=instagram&utm_medium=dm&utm_campaign=lesson_dm&utm_content=offer&mc=12345678$/.test(href), 'קישור ההצעה נושא את mc: ' + href);
    ok(await p.locator('.lessons li.lock').count() === 7 && await p.locator('.lessons li.open').count() === 1, 'רשימת שיעורים: 1 פתוח, 7 נעולים (עוד 89 שיעורים, 5 נושאים, בונוסים)');
    await p.click('#cover'); await wait(500);
    ok(await p.locator('#player.on video').count() === 1, 'לחיצה על הכיסוי פותחת נגן וידאו');
    await p.evaluate(() => { const v = document.querySelector('#player video'); v.dispatchEvent(new Event('play')); });
    await wait(200);
    ok(log.track.some(e => e.ev === 'ldm_play') && log.mc.some(e => e.ev === 'ldm_play'), 'ldm_play לשניהם');
    await p.evaluate(() => { const v = document.querySelector('#player video');
      Object.defineProperty(v, 'duration', { value: 100 }); Object.defineProperty(v, 'currentTime', { value: 55, writable: true, configurable: true });
      v.dispatchEvent(new Event('timeupdate')); });
    await wait(200);
    ok(log.track.some(e => e.ev === 'ldm_25') && log.track.some(e => e.ev === 'ldm_50') && log.mc.some(e => e.ev === 'ldm_50') && !log.mc.some(e => e.ev === 'ldm_25'), '55%: ldm_25 רק לגיליון, ldm_50 לשניהם');
    ok(!(await p.locator('#offer.hot').count()), 'ב-55% ההצעה עוד לא מודגשת');
    await p.evaluate(() => { const v = document.querySelector('#player video'); v.currentTime = 91; v.dispatchEvent(new Event('timeupdate')); });
    await wait(200);
    ok(log.track.some(e => e.ev === 'ldm_75') && log.track.some(e => e.ev === 'ldm_90') && log.mc.some(e => e.ev === 'ldm_90') && !log.mc.some(e => e.ev === 'ldm_75'), '91%: ldm_75 רק לגיליון, ldm_90 לשניהם');
    ok(await p.locator('#offer.hot').count() === 1, 'ב-90% ההצעה מודגשת');
    await p.evaluate(() => { const v = document.querySelector('#player video'); v.dispatchEvent(new Event('timeupdate')); });
    await wait(150);
    ok(log.track.filter(e => e.ev === 'ldm_90').length === 1 && log.mc.filter(e => e.ev === 'ldm_90').length === 1, 'כל אירוע נשלח פעם אחת');
    await p.locator('.lessons li.lock').first().click(); await wait(200);
    const lk = log.track.find(e => e.ev === 'ldm_lock');
    ok(lk && /l=more/.test(lk.x) && !log.mc.some(e => e.ev === 'ldm_lock'), 'לחיצה על שיעור נעול: ldm_lock לגיליון בלבד, עם מזהה הפריט');
    await p.click('#cta'); await wait(600);
    ok(log.track.some(e => e.ev === 'ldm_offer') && log.mc.some(e => e.ev === 'ldm_offer'), 'לחיצה על ההצעה: ldm_offer לשניהם');
    ok(log.go.length === 1 && /mc=12345678/.test(log.go[0]) && /utm_medium=dm/.test(log.go[0]), 'מעבר ל-go.html עם mc: ' + (log.go[0] || '-'));
    ok(log.track.every(e => !('name' in e) && !('email' in e)), 'אין פרטים אישיים באירועים');
    await c.close();
  }
  console.log('2) ביקור בלי מזהה מנוי');
  {
    const { c, log } = await ctx(browser, 'iPhone 13');
    const p = await c.newPage();
    await p.goto(BASE + 'lesson_dm.html?utm_source=instagram&utm_medium=dm&test=1'); await wait(400);
    ok(log.track.some(e => e.ev === 'ldm_view' && !/mc=/.test(e.x)), 'ldm_view לגיליון בלי mc');
    ok(log.mc.length === 0, 'תרחיש התגיות לא נקרא בלי mc');
    ok(!/mc=/.test(await p.getAttribute('#cta', 'href')), 'קישור ההצעה בלי mc');
    await c.close();
  }
  console.log('3) mc לא תקין נזרק');
  {
    const { c, log } = await ctx(browser, 'iPhone 13');
    const p = await c.newPage();
    await p.goto(BASE + 'lesson_dm.html?mc=' + encodeURIComponent('<script>x</script>') + '&test=1'); await wait(400);
    ok(log.mc.length === 0 && !/mc=/.test(await p.getAttribute('#cta', 'href')), 'mc עם תווים לא חוקיים לא נשלח ולא נכנס לקישור');
    await c.close();
  }
  console.log('4) צילומי מסך');
  {
    const { c } = await ctx(browser, 'iPhone 13');
    const p = await c.newPage();
    await p.goto(BASE + 'lesson_dm.html?mc=12345678&test=1'); await wait(800);
    await p.screenshot({ path: path.join(__dirname, 'shot_mobile.png'), fullPage: true });
    await c.close();
    const d = await ctx(browser, null);
    const p2 = await d.c.newPage();
    await p2.goto(BASE + 'lesson_dm.html?mc=12345678&test=1'); await wait(800);
    await p2.screenshot({ path: path.join(__dirname, 'shot_desktop.png'), fullPage: true });
    await d.c.close();
    ok(true, 'shot_mobile.png, shot_desktop.png');
  }
  await browser.close();
  console.log(`\n${pass}/${pass + fail} עברו`);
  process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
