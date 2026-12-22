// ב169: ליד בדיקה דרך הדף האמיתי (שרת מקומי), הטופס שולח ל-Make
const { chromium, devices } = require('playwright');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ ...devices['iPhone 13'] }); const p = await ctx.newPage();
  const posts = []; p.on('request', r => { if (r.url().includes('hook.eu1.make.com')) posts.push({ m: r.method(), ct: r.headers()['content-type'], body: (r.postData() || '').slice(0, 400) }); });
  p.on('console', m => { if (m.type() === 'error') console.log('console:', m.text().slice(0, 160)); });
  await p.goto('http://127.0.0.1:8302/engagement.html?utm_source=google&utm_campaign=b169_test2&utm_content=ad2', { waitUntil: 'load' });
  await p.fill('input[name=name]', 'בדיקה ב169'); await p.fill('input[name=phone]', '0500000000');
  await Promise.all([p.waitForURL(/thanks/, { timeout: 15000 }), p.click('form button[type=submit]')]);
  await p.waitForTimeout(1500);
  console.log('thanks url:', p.url()); console.log('posts:', JSON.stringify(posts, null, 1));
  await b.close();
})();
