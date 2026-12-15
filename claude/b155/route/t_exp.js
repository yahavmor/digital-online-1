/* ב155.1 סעיף 2 - בדיקת החוויה במשפך כפי שבן תיאר: סרטון אחד בכל פעם, כותרת מעליו, משפט שמסקרן וכפתור לסרטון הבא, פס התקדמות.
   הכול מדומה. שימוש: node t_exp.js <work dir> <shots dir> */
const { chromium, devices } = require('playwright'); const fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2]), shots = path.resolve(process.argv[3]); const file = n => fs.readFileSync(path.join(dir, n));
let pass = 0, fail = 0; const ok = (c, m) => { c ? pass++ : fail++; console.log((c ? 'PASS ' : 'FAIL ') + m); };
(async () => {
  const br = await chromium.launch(); const c = await br.newContext({ ...devices['iPhone 13'], locale: 'he-IL' }); const p = await c.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  await c.route('**/*', r => { const u = new URL(r.request().url());
    if (u.hostname === 'funnel.digitalonline.co.il') { const n = u.pathname.split('/').pop();
      if (/^landing_option2(_warmup|_pre|_call)?\.html$/.test(n)) return r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: file(n) });
      if (/^\/shared\/(pixels|params)\.js$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: file(n) });
      if (u.pathname === '/marketers/marketers.json') return r.fulfill({ status: 200, contentType: 'application/json', body: file('marketers.json') });
      if (/\.(mp4|jpg)$/.test(n) && fs.existsSync(path.join(dir, n))) return r.fulfill({ status: 200, contentType: n.endsWith('mp4') ? 'video/mp4' : 'image/jpeg', body: file(n) });
      if (/\.js$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
      return r.fulfill({ status: 200, contentType: 'text/html', body: '<html>stub</html>' }); }
    if (u.hostname.endsWith('make.com')) return r.fulfill({ status: 200, contentType: 'application/json', body: '{}' });
    return r.fulfill({ status: 204, body: '' }); });
  await p.goto('https://funnel.digitalonline.co.il/landing-pages/landing_option2_warmup.html?marketer=rachel&lp2v=warmup', { waitUntil: 'load' });
  await p.evaluate(() => { sessionStorage.setItem('lp2_lead', JSON.stringify({ name: 'בדיקה', phone: '0500000155', email: 'b155@example.com', marketer: 'rachel', variant: 'warmup', ts: Date.now() })); location.reload(); });
  await p.waitForLoadState('load'); await p.waitForTimeout(500);
  for (let n = 1; n <= 4; n++) {
    if (n > 1) { await p.click(`.stage.on .btn-next[data-next="${n}"]`); await p.waitForTimeout(400); }
    const st = await p.evaluate(() => {
      const on = [...document.querySelectorAll('.stage')].filter(s => getComputedStyle(s).display !== 'none');
      const s = on[0]; const vis = el => el && getComputedStyle(el).display !== 'none' && el.getBoundingClientRect().height > 0;
      const q = sel => s.querySelector(sel); const top = el => el ? el.getBoundingClientRect().top : -1;
      const vids = [...document.querySelectorAll('.video-box')].filter(vis);
      return { onCount: on.length, stage: s.getAttribute('data-stage'), kicker: q('.kicker') && q('.kicker').textContent.trim(), h1: q('h1') && q('h1').textContent.trim(),
        videos: vids.length, h1AboveVideo: top(q('h1')) < top(q('.video-box')), under: q('.under') && q('.under').textContent.trim(), underBelowVideo: top(q('.under')) > top(q('.video-box')),
        btn: (q('.btn-next') || {}).textContent, btnVisible: vis(q('.btn-next')), btnBelowVideo: top(q('.btn-next')) > top(q('.video-box')),
        bar: document.getElementById('barFill').style.width, cur: document.querySelector('#dots .dot.cur') && document.querySelector('#dots .dot.cur').getAttribute('data-go'), done: document.querySelectorAll('#dots .dot.done').length,
        vid: (function(){ var v = s.querySelector('.video-box video'); if (!v) return null; var b = v.closest('.video-box').getBoundingClientRect(); return { src: v.getAttribute('src'), poster: v.getAttribute('poster'), vert: v.closest('.video-box').classList.contains('vert'), w: Math.round(b.width), h: Math.round(b.height), ready: v.readyState, dur: Math.round(v.duration || 0), placeholderHidden: getComputedStyle(s.querySelector('.video-ph')).display === 'none', badge: (s.querySelector('.dur') || {}).textContent }; })(),
        extraForms: s.querySelectorAll('input[type=text],input[type=tel],input[type=email]').length, links: [...s.querySelectorAll('a[href]')].filter(a => /^https?:/.test(a.href) && !a.href.includes(location.host)).length };
    });
    ok(st.onCount === 1 && st.stage === String(n), `שלב ${n}: רק שלב אחד מוצג (${st.stage})`);
    ok(st.videos === 1, `שלב ${n}: סרטון אחד בלבד על המסך (${st.videos})`);
    if (st.vid) { await p.waitForTimeout(600); const v2 = await p.evaluate(() => { const v = document.querySelector('.stage.on .video-box video'); const b = v.closest('.video-box').getBoundingClientRect(); return { ready: v.readyState, dur: Math.round(v.duration || 0), vert: v.closest('.video-box').classList.contains('vert'), w: Math.round(b.width), h: Math.round(b.height), vh: innerHeight }; });
      ok(v2.ready >= 1 && v2.dur > 0, `שלב ${n}: קובץ הסרטון נטען (${st.vid.src}, ${v2.dur} שניות, readyState ${v2.ready})`);
      ok(v2.vert && Math.abs(v2.w / v2.h - 9 / 16) < 0.03 && v2.h <= v2.vh * 0.65, `שלב ${n}: קופסה אנכית 9:16 ${v2.w}x${v2.h} (מסך ${v2.vh}), בתוך המסך`);
      ok(st.vid.placeholderHidden && st.vid.poster, `שלב ${n}: המקום השמור הוסתר, תמונת שער ${st.vid.poster}`);
      ok(st.vid.badge === `${Math.floor(v2.dur / 60)}:${('0' + v2.dur % 60).slice(-2)}`, `שלב ${n}: תג המשך ${st.vid.badge} תואם לקובץ`); }
    ok(st.h1 && st.h1AboveVideo, `שלב ${n}: כותרת מעל הסרטון: "${st.h1}"`);
    ok(st.kicker && st.kicker.startsWith(`שלב ${n} מתוך 4`), `שלב ${n}: שורת השלב "${st.kicker}"`);
    if (n < 4) { ok(st.under && st.underBelowVideo && /הבא|האחרון/.test(st.under), `שלב ${n}: משפט שמסקרן מתחת לסרטון: "${st.under}"`); ok(st.btnVisible && st.btnBelowVideo && /←/.test(st.btn), `שלב ${n}: כפתור לסרטון הבא: "${st.btn.trim()}"`); }
    else { ok(st.btnVisible && /להתחיל/.test(st.btn), `שלב 4: כפתור בקשת שיחה: "${st.btn.trim()}"`); ok(st.under === 'שיחת היכרות ובדיקת התאמה ללא התחייבות.', `שלב 4: משפט מתחת לכפתור`); }
    ok(st.bar === `${n * 25}%` && st.cur === String(n) && st.done === n - 1, `שלב ${n}: פס התקדמות ${st.bar}, נקודה נוכחית ${st.cur}, הושלמו ${st.done}`);
    ok(st.extraForms === 0 || n === 4, `שלב ${n}: בלי טופס נוסף (${st.extraForms} שדות)`); ok(st.links === 0, `שלב ${n}: בלי קישורים החוצה`);
    await p.screenshot({ path: path.join(shots, `w${n}.png`), fullPage: true });
  }
  ok(errs.length === 0, 'בלי שגיאות JS ' + errs.join('; '));
  await br.close(); console.log(`\n${pass}/${pass + fail}`); process.exit(fail ? 1 : 0);
})();
