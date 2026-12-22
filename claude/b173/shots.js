/* ב173 - צילומי מסך של דשבורד הקישורים: טלפון (מלא) ומחשב */
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const out = process.argv[2] || 'claude/b173/shots'; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  for (const [vp, suffix, full] of [[{ width: 390, height: 844 }, 'טלפון', true], [{ width: 1440, height: 900 }, 'מחשב', false]]) {
    const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 2, locale: 'he-IL' }); const page = await ctx.newPage();
    const errs = []; page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await page.goto('http://127.0.0.1:8320/hub/', { waitUntil: 'networkidle' });
    await page.waitForSelector('.card'); await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(400);
    const n = await page.$$eval('.card', c => c.length);
    await page.screenshot({ path: `${out}/דשבורד קישורים - ${suffix}.png`, fullPage: full });
    if (!full) { await page.click('.chip[data-cat="משווקים"]'); await page.waitForTimeout(300); await page.screenshot({ path: `${out}/דשבורד קישורים - ${suffix} (משווקים).png` }); await page.click('.chip[data-cat=""]'); await page.fill('#q', 'מלי'); await page.waitForTimeout(300); await page.screenshot({ path: `${out}/דשבורד קישורים - ${suffix} (חיפוש).png` }); }
    console.log(suffix, 'cards', n, 'errors', errs.length, errs.slice(0, 3));
    await ctx.close();
  }
  await b.close(); console.log(fs.readdirSync(out).join('\n'));
})();
