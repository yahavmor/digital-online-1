// ב169: צילומי מסך לפני (v6) ואחרי (v7), טלפון ומחשב. הרצה: node shots_v7.js <before_port> <after_port>
const { chromium, devices } = require('playwright'); const path = require('path');
const [bp, ap] = [process.argv[2] || '8301', process.argv[3] || '8302'];
const PAGES = [['engagement','אירוסין'], ['engagement-price','אירוסין - מחיר'], ['wedding','נישואין'], ['self-gift','תכשיט לעצמך'], ['gift','מתנה לאישה']];
const THANKS = [['thanks-engagement','תודה - אירוסין'], ['thanks-wedding','תודה - נישואין'], ['thanks-self-gift','תודה - תכשיט לעצמך'], ['thanks-gift','תודה - מתנה לאישה']];
(async () => {
  const b = await chromium.launch();
  async function shot(port, slug, name, kind, dev) {
    const ctx = await b.newContext(dev === 'phone' ? { ...devices['iPhone 13'], deviceScaleFactor: 2 } : { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.route('**/*', r => { const u = r.request().url(); if (u.startsWith('http://127.0.0.1')) return r.continue(); return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' }); });
    const resp = await p.goto(`http://127.0.0.1:${port}/${slug}.html`, { waitUntil: 'networkidle' });
    if (!resp || resp.status() !== 200) { console.log('SKIP', kind, slug, resp && resp.status()); await ctx.close(); return; }
    await p.waitForTimeout(600); await p.addStyleTag({ content: '.fab{position:absolute} body{position:relative}' }); await p.evaluate(() => document.querySelectorAll('.rv').forEach(e => e.classList.add('in'))); await p.waitForTimeout(900);
    const f = path.join('shots_v7', `${name} - ${kind} - ${dev === 'phone' ? 'טלפון' : 'מחשב'}.png`);
    await p.screenshot({ path: f, fullPage: true }); console.log('OK', f, errs.length ? errs : '');
    await ctx.close();
  }
  for (const [slug, name] of PAGES) for (const dev of ['phone', 'desktop']) { await shot(bp, slug, name, 'לפני', dev); await shot(ap, slug, name, 'אחרי', dev); }
  for (const [slug, name] of THANKS) await shot(ap, slug, name, 'אחרי', 'phone');
  await b.close();
})();
