// ב169 גרסה 6: הקלטה קצרה של התנועה (כניסה, גלילה, ברק בכפתור, מיקוד בשדה) - טלפון ומחשב. פלט: shots_v6/*.webm
const { chromium, devices } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  async function rec(dev, name) {
    const dir = path.join('shots_v6', 'vid_' + dev); fs.mkdirSync(dir, { recursive: true });
    const base = dev === 'phone' ? { ...devices['iPhone 13'] } : { viewport: { width: 1280, height: 800 } };
    const ctx = await b.newContext({ ...base, recordVideo: { dir, size: dev === 'phone' ? { width: 390, height: 844 } : { width: 1280, height: 800 } } });
    const p = await ctx.newPage();
    await p.route('**/*', r => r.request().url().startsWith('http://127.0.0.1') ? r.continue() : r.fulfill({ status: 200, contentType: 'text/javascript', body: '' }));
    await p.goto('http://127.0.0.1:8302/engagement.html', { waitUntil: 'networkidle' });
    await p.waitForTimeout(2200);                       // כניסת המסך הראשון + ברק ראשון בכפתור
    const H = await p.evaluate(() => document.body.scrollHeight);
    for (let y = 0; y < Math.min(H, 2600); y += dev === 'phone' ? 14 : 22) { await p.evaluate(v => window.scrollTo(0, v), y); await p.waitForTimeout(16); }
    await p.waitForTimeout(900);
    await p.evaluate(() => document.querySelector('.cta2 .btn').scrollIntoView({ block: 'center' })); await p.waitForTimeout(600);
    if (dev !== 'phone') { await p.hover('.cta2 .btn'); await p.waitForTimeout(1500); }
    await p.evaluate(() => document.querySelector('#name').scrollIntoView({ block: 'center' })); await p.waitForTimeout(500);
    await p.focus('#name'); await p.keyboard.type('בדיקה', { delay: 120 }); await p.waitForTimeout(1200);
    if (dev === 'phone') { await p.hover('#ctaForm'); await p.waitForTimeout(1800); }
    await p.waitForTimeout(600);
    await ctx.close();
    const f = fs.readdirSync(dir).find(x => x.endsWith('.webm'));
    fs.renameSync(path.join(dir, f), path.join('shots_v6', name + '.webm')); fs.rmSync(dir, { recursive: true });
    console.log('rec', name);
  }
  await rec('phone', 'תנועה - טלפון'); await rec('desktop', 'תנועה - מחשב');
  await b.close();
})();
