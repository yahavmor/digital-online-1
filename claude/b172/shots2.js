/* ב172 גרסה 2 - צילומי דף החימום החדש: טלפון (מלא) ומחשב */
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const out = process.argv[2] || 'claude/b172/shots2'; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  for (const [vp, suffix, full] of [[{ width: 390, height: 844 }, 'טלפון', true], [{ width: 1440, height: 900 }, 'מחשב', false]]) {
    const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 2, locale: 'he-IL' }); const page = await ctx.newPage();
    await page.goto('http://127.0.0.1:8320/landing-pages/s172/warm.html?lid=b172shot0000', { waitUntil: 'networkidle' });
    await page.addStyleTag({ content: '.fab{position:absolute} body{position:relative}' });
    await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(400);
    await page.screenshot({ path: `${out}/1 - דף חימום וסינון (גרסה 2) - ${suffix}.png`, fullPage: full });
    if (!full) { await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight)); await page.waitForTimeout(300); await page.screenshot({ path: `${out}/1 - דף חימום וסינון (גרסה 2) - ${suffix} (סוף הדף).png` }); }
    await ctx.close();
  }
  await b.close(); console.log(fs.readdirSync(out).join('\n'));
})();
