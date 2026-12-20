// ב167 v2: הסט החדש רק לרמי; שאר הקודים v1; ?vver מכריח; דף הבדיקה v2. הרצה: node t_v2.js
const { chromium, devices } = require('playwright'); const fs = require('fs'); const path = require('path');
const LIVE = fs.readFileSync(path.join(__dirname, 'landing_option2_warmup.html'), 'utf8');
const TEST = fs.readFileSync(path.join(__dirname, 'lp2w-test-c5a112.html'), 'utf8');
let ok = 0, bad = 0; const t = (n, c) => { if (c) ok++; else { bad++; console.log('FAIL', n); } };
(async () => {
  const br = await chromium.launch();
  async function open(html, q, lead) {
    const ctx = await br.newContext({ ...devices['iPhone 13'] }); const pg = await ctx.newPage(); const errs = [], posts = [];
    pg.on('pageerror', e => errs.push(e.message));
    if (lead) await pg.addInitScript(l => { sessionStorage.setItem('lp2_lead', JSON.stringify(l)); }, lead);
    await pg.route('**/*', r => { const u = r.request().url();
      if (u.startsWith('https://local.test/w.html')) return r.fulfill({ contentType: 'text/html; charset=utf-8', body: html });
      if (u.includes('hook.eu1.make.com')) { try { posts.push({ u, b: JSON.parse(r.request().postData() || '{}') }); } catch (e) {} return r.fulfill({ status: 200, body: 'Accepted' }); }
      r.fulfill({ status: 200, body: '' }); });
    await pg.goto('https://local.test/w.html' + q); await pg.waitForTimeout(500);
    const st = await pg.evaluate(() => ({ ver: VIDEO_VER, src1: VIDEOS[1].src, dur2: VIDEOS[2].dur, mk: mkCode, vsrc: (document.querySelector('.video-box[data-video="1"] video') || {}).src || '', ph: (document.querySelector('.video-box[data-video="1"] .video-ph') || {}).style ? document.querySelector('.video-box[data-video="1"] .video-ph').style.backgroundImage : '' }));
    await ctx.close(); return { st, errs, posts };
  }
  let r = await open(LIVE, '?marketer=rami', { name: 'x', phone: '0500000001', marketer: 'rami', ts: Date.now() });
  t('rami: no js errors', r.errs.length === 0); if (r.errs.length) console.log(r.errs);
  t('rami -> v2 set', r.st.ver === 'v2' && r.st.src1 === 'w38_1_v2_720p.mp4' && r.st.dur2 === 89);
  t('rami: poster v2 mounted', /w38_1_v2_poster/.test(r.st.ph));
  t('rami: events tagged vver=v2', r.posts.some(p => p.b.metric === 'warm_event' && p.b.vver === 'v2') && !r.posts.some(p => p.b.vver === 'v1'));
  t('rami: 148094 record vver=v2', r.posts.some(p => p.b.stage === 11 && p.b.vver === 'v2'));
  r = await open(LIVE, '?marketer=karlin', { name: 'x', phone: '0500000002', marketer: 'karlen', ts: Date.now() });
  t('karlin -> v1 set', r.st.ver === 'v1' && r.st.src1 === 'w38_1_v1_720p.mp4' && r.errs.length === 0);
  t('karlin: events vver=v1', r.posts.some(p => p.b.metric === 'warm_event' && p.b.vver === 'v1'));
  r = await open(LIVE, '?marketer=rachel');            t('rachel -> v1', r.st.ver === 'v1');
  r = await open(LIVE, '');                            t('no marketer -> v1', r.st.ver === 'v1');
  r = await open(LIVE, '', { name: 'x', phone: '0500000003', marketer: 'rami', ts: Date.now() }); t('rami from stored lead (no query) -> v2', r.st.ver === 'v2' && r.st.mk === 'rami');
  r = await open(LIVE, '?marketer=karlin&vver=v2');    t('?vver=v2 forces v2', r.st.ver === 'v2');
  r = await open(LIVE, '?marketer=rami&vver=v1');      t('?vver=v1 forces v1', r.st.ver === 'v1');
  r = await open(LIVE, '?vver=zzz');                   t('bad vver ignored', r.st.ver === 'v1');
  r = await open(TEST, '');                            t('test page default v2, no errors, no posts', r.st.ver === 'v2' && r.errs.length === 0 && r.posts.length === 0);
  r = await open(TEST, '?vver=v1');                    t('test page ?vver=v1 -> v1', r.st.ver === 'v1');
  await br.close(); console.log(ok + '/' + (ok + bad) + (bad ? ' FAIL' : ' ok'));
})().catch(e => { console.error(e); process.exit(1); });
