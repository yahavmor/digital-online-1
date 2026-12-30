// ע55: בדיקת ניגון אמיתי בדפדפן - הסרטונים החדשים של הסט v2 מתנגנים, ובסוף סרטון 2 ו-3 הדף עובר לשלב הבא
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const p = await b.newPage({ viewport: { width: 400, height: 800 } });
  p.on('pageerror', e => console.log('JS ERROR', e.message));
  await p.route(/hook\.eu1\.make\.com|googletagmanager|facebook|google-analytics|connect\.facebook/, r => r.fulfill({ status: 200, body: '{}' }));
  await p.goto('http://127.0.0.1:8765/landing_option2_warmup.html?vver=v2&lid=test_e55', { waitUntil: 'load' });
  const res = {};
  for (const n of [2, 3, 4]) {
    await p.evaluate(n => showStage(n, 'test'), n);
    await p.waitForTimeout(400);
    const info = await p.evaluate(async n => {
      const v = document.querySelector('.video-box[data-video="' + n + '"] video');
      if (!v) return { err: 'no video element' };
      v.muted = true;
      await new Promise(r => { if (v.readyState >= 1) r(); else v.addEventListener('loadedmetadata', r, { once: true }); setTimeout(r, 8000); });
      try { await v.play(); } catch (e) { return { err: 'play: ' + e.message }; }
      await new Promise(r => setTimeout(r, 2500));
      const t1 = v.currentTime;
      return { src: v.currentSrc.split('/').pop(), dur: Math.round(v.duration), t: Math.round(t1 * 10) / 10, paused: v.paused, w: v.videoWidth, h: v.videoHeight, stage: state.stage };
    }, n);
    res[n] = info;
    if (n < 4 && !info.err) {
      const next = await p.evaluate(async n => {
        const v = document.querySelector('.video-box[data-video="' + n + '"] video');
        v.playbackRate = 16;   // ניגון אמיתי עד הסוף במהירות 16x (השרת המקומי לא תומך ב-Range, אז בלי seek)
        await new Promise(r => { v.addEventListener('ended', () => setTimeout(r, 600), { once: true }); setTimeout(r, 12000); });
        return { stage: state.stage, pct: state.pct[n] };
      }, n);
      res[n].after_end = next;
    }
  }
  console.log(JSON.stringify(res, null, 1));
  await p.screenshot({ path: process.argv[2] || 'e55_v2_play.png' });
  await b.close();
})();
