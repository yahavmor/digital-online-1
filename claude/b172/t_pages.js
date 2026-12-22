/* ב172 - בדיקה מקומית: טעינה, מדידה (page_view, סרטון מדומה, גלילה, וואטסאפ), בלי פרטים אישיים בבקשות */
const { chromium } = require('playwright');
(async () => {
  const lid = process.argv[2] || 'b172test0001';
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, locale: 'he-IL' });
  const page = await ctx.newPage(); const posts = []; const errors = [];
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  page.on('request', r => { if (r.method() === 'POST' && r.url().includes('hook.eu1.make.com')) posts.push({ url: r.url().slice(-8), body: r.postData() }); });
  for (const p of ['warm', 'offer']) {
    await page.goto(`http://127.0.0.1:8320/landing-pages/s172/${p}.html?lid=${lid}`, { waitUntil: 'networkidle' });
    const title = await page.title(); const vids = await page.$$eval('.vcard video', vs => vs.map(v => v.getAttribute('src')));
    const wa = await page.$eval('a.wa', a => a.href); const noindex = await page.$eval('meta[name=robots]', m => m.content);
    const hPx = await page.evaluate(() => document.documentElement.scrollHeight);
    console.log(p, '|', title, '| videos:', vids.length, '| robots:', noindex, '| wa:', wa.split('?')[0], '| height:', hPx);
    /* סרטון מדומה: 1 ו-t ב-warm, l ב-offer */
    await page.evaluate(() => { document.querySelectorAll('.vcard[data-v]').forEach(c => { const v = c.querySelector('video'); Object.defineProperty(v, 'duration', { value: 100 }); let t = 0; Object.defineProperty(v, 'currentTime', { get: () => t, set: x => { t = x; } }); }); });
    const sim = async (v, ct) => { await page.evaluate(([v, ct]) => { const c = document.querySelector(`.vcard[data-v="${v}"]`); const vid = c.querySelector('video'); vid.currentTime = ct; vid.dispatchEvent(new Event('timeupdate')); }, [v, ct]); };
    if (p === 'warm') { await sim('t1', 55); await sim('t2', 55); await sim('t3', 100); } else { await sim('l', 51); }
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight * 0.6)); await page.waitForTimeout(300);
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight)); await page.waitForTimeout(500);
    await page.evaluate(() => { const a = document.querySelector('a.wa'); a.addEventListener('click', e => e.preventDefault()); a.click(); });
    await page.waitForTimeout(800);
    console.log('  state:', JSON.stringify(await page.evaluate(() => S172.state())));
  }
  await page.waitForTimeout(1500);
  const bad = posts.filter(x => /05\d{8}|972\d{9}|@/.test(x.body || ''));
  console.log('posts:', posts.length, '| to s172 hook:', posts.filter(x => x.url === 'br6wach81'.slice(-8)).length, '| personal data in posts:', bad.length, '| console errors:', errors.length);
  posts.filter(x => x.url === 'br6wach81'.slice(-8)).forEach(x => console.log('  ', x.body));
  errors.slice(0, 5).forEach(e => console.log('  ERR', e));
  await b.close();
})();
