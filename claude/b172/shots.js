/* ב172 - צילומי מסך לבן: טלפון (מלא) ומחשב לכל דף */
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const out = process.argv[2] || 'claude/b172/shots'; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const pages = [['warm', '1 - דף חימום אחרי שיחה'], ['offer', '2 - דף מה מקבלים'], ['link', '3 - מחולל קישורים לנציג']];
  for (const [dev, vp, suffix] of [['phone', { width: 390, height: 844 }, 'טלפון'], ['desktop', { width: 1440, height: 900 }, 'מחשב']]) {
    const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 2, locale: 'he-IL' }); const page = await ctx.newPage();
    for (const [slug, name] of pages) {
      await page.goto(`http://127.0.0.1:8320/landing-pages/s172/${slug}.html?lid=b172shot0000`, { waitUntil: 'networkidle' });
      await page.addStyleTag({ content: '.fab{position:absolute} body{position:relative}' });
      await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(400);
      await page.screenshot({ path: `${out}/${name} - ${suffix}.png`, fullPage: dev === 'phone' || slug === 'link' });
      if (dev === 'desktop' && slug !== 'link') { await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight * 0.45)); await page.waitForTimeout(300); await page.screenshot({ path: `${out}/${name} - ${suffix} (אמצע).png` }); }
    }
    await ctx.close();
  }
  await b.close(); console.log(fs.readdirSync(out).join('\n'));
})();
