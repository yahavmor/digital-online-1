// ב171: הסט החדש (v2) לרמי, אמיר, יהל, גל (galba/gal); רחל, קרלין ושאר הקודים v1; בשני הסטים המשפך מסתיים בשאלון. הרצה: node t_v2_b171.js [קובץ]
const { chromium, devices } = require('playwright'); const fs = require('fs'); const path = require('path');
const FILE = process.argv[2] || path.join(__dirname, 'landing_option2_warmup.html'); const LIVE = fs.readFileSync(FILE, 'utf8');
let ok = 0, bad = 0; const t = (n, c, d) => { if (c) ok++; else { bad++; console.log('FAIL', n, d === undefined ? '' : JSON.stringify(d).slice(0, 300)); } };
(async () => {
  const br = await chromium.launch();
  async function open(q, lead, deep) {
    const ctx = await br.newContext({ ...devices['iPhone 13'] }); const pg = await ctx.newPage(); const errs = [], posts = [];
    pg.on('pageerror', e => errs.push(e.message));
    if (lead) await pg.addInitScript(l => { sessionStorage.setItem('lp2_lead', JSON.stringify(l)); }, lead);
    await pg.route('**/*', r => { const u = r.request().url();
      if (u.startsWith('https://local.test/w.html')) return r.fulfill({ contentType: 'text/html; charset=utf-8', body: LIVE });
      if (u.includes('hook.eu1.make.com')) { try { posts.push({ u, b: JSON.parse(r.request().postData() || '{}') }); } catch (e) {} return r.fulfill({ status: 200, body: 'Accepted' }); }
      r.fulfill({ status: 200, body: '' }); });
    await pg.goto('https://local.test/w.html' + q); await pg.waitForTimeout(500);
    const st = await pg.evaluate(() => ({ ver: VIDEO_VER, src1: VIDEOS[1].src, src4: VIDEOS[4].src, mk: mkCode }));
    let quiz = null;
    if (deep) {   /* מדמה סיום 4 הסרטונים ובקשת שיחה, ובודק שהשאלון נפתח */
      quiz = await pg.evaluate(async () => {
        for (let i = 1; i <= 4; i++) { state.stage = i; state.sig[i] = 1; state.pct[i] = 100; }
        save(); if (typeof renderStage === 'function') renderStage(4);
        state.call.time = 'בוקר'; save();   /* כמו בחירת שעה נוחה בטופס */
        try { confirmCall(); } catch (e) { return { err: String(e) }; }
        await new Promise(r => setTimeout(r, 800));
        const panel = document.getElementById('quizPanel');
        return { on: panel && panel.classList.contains('on'), intro: document.getElementById('quizIntro').classList.contains('on'), qs: typeof QUESTIONS !== 'undefined' ? QUESTIONS.length : -1, stage: QUIZ_STAGE, quizOpened: !!(state.quiz && state.quiz.opened) };
      });
    }
    await ctx.close(); return { st, errs, posts, quiz };
  }
  const V2 = ['rami', 'amir', 'yahel', 'galba', 'gal', 'ben'], V1 = ['rachel', 'karlen', 'karlin', 'yosef', 'yahav', ''];
  for (const c of V2) { const r = await open('?marketer=' + c + '&utm_source=fb'); t(c + ': no js errors', r.errs.length === 0, r.errs);
    t(c + ' -> v2', r.st.ver === 'v2' && r.st.src1 === 'w38_1_v2_720p.mp4' && r.st.src4 === 'w38_4_v2_720p.mp4', r.st);
    t(c + ': events tagged v2', r.posts.some(p => p.b.metric === 'warm_event' && p.b.vver === 'v2') && !r.posts.some(p => p.b.vver === 'v1'), r.posts.map(p => p.b.vver)); }
  for (const c of V1) { const r = await open(c ? '?marketer=' + c : ''); t((c || '(none)') + ' -> v1', r.st.ver === 'v1' && r.st.src1 === 'w38_1_v1_720p.mp4', r.st); t((c || '(none)') + ': no js errors', r.errs.length === 0, r.errs); }
  // ליד שנשמר עם המשווק (חזרה בלי פרמטר בכתובת)
  let r = await open('', { name: 'x', phone: '0500000001', marketer: 'yahel', ts: Date.now() }); t('saved lead yahel -> v2', r.st.ver === 'v2', r.st);
  r = await open('', { name: 'x', phone: '0500000001', marketer: 'rachel', ts: Date.now() }); t('saved lead rachel -> v1', r.st.ver === 'v1', r.st);
  r = await open('?marketer=amir&vver=v1'); t('?vver=v1 forces v1', r.st.ver === 'v1');
  // שני הסטים מסתיימים בשאלון: אחרי בקשת השיחה נפתח השאלון
  for (const c of ['amir', 'yahel', 'galba', 'rami', 'ben', 'rachel', 'karlen']) { const r = await open('?marketer=' + c, { name: 'x', phone: '0500000001', marketer: c, ts: Date.now() }, true);
    t(c + ' (' + r.st.ver + '): quiz opens after call request', r.quiz && r.quiz.on && r.quiz.intro && r.quiz.qs === 6 && r.quiz.stage === 15, r.quiz);
    t(c + ': call_request posted with marketer', r.posts.some(p => p.b.event === 'call_request' && p.b.marketer === c), r.posts.filter(p => p.b.event === 'call_request').map(p => p.b.marketer));
    t(c + ': no js errors (deep)', r.errs.length === 0, r.errs); }
  await br.close(); console.log(ok + '/' + (ok + bad) + (bad ? ' FAIL' : ' ok')); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
