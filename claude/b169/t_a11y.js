// ב169: בדיקת נגישות - axe-core על כל הדפים + מקלדת (דילוג לתוכן, Esc בדיאלוג, tab בטופס)
const { chromium, devices } = require('playwright'); const fs = require('fs');
const AXE = fs.readFileSync('/tmp/claude-0/-home-user-digital-online-1/e45a6163-06a9-5a36-b322-27b682fd559c/scratchpad/axe/node_modules/axe-core/axe.min.js', 'utf8');
const PAGES = ['engagement','engagement-price','wedding','self-gift','gift','thanks-engagement','thanks-wedding','thanks-self-gift','thanks-gift','privacy','accessibility'];
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const dev of ['phone','desktop']) {
    const ctx = await b.newContext(dev==='phone' ? devices['iPhone 13'] : { viewport:{width:1366,height:800} });
    for (const slug of PAGES) {
      const p = await ctx.newPage();
      await p.route('**/*', r => r.request().url().startsWith('http://127.0.0.1') ? r.continue() : r.fulfill({ status:200, contentType:'text/javascript', body:'' }));
      await p.goto(`http://127.0.0.1:8302/${slug}.html`, { waitUntil:'load' });
      await p.waitForTimeout(1600); await p.addScriptTag({ content: AXE });
      const res = await p.evaluate(async () => await axe.run(document, { runOnly: { type:'tag', values:['wcag2a','wcag2aa','best-practice'] } }));
      const v = res.violations.filter(x => x.impact==='serious' || x.impact==='critical' || x.impact==='moderate');
      if (v.length) { bad += v.length; console.log(dev, slug, 'VIOLATIONS:'); v.forEach(x => console.log('  -', x.impact, x.id, ':', x.help, '|', x.nodes.slice(0,3).map(n => n.target.join(' ')).join(' ; '))); }
      else console.log(dev, slug, 'axe OK', `(passes ${res.passes.length}, minor ${res.violations.length})`);
      await p.close();
    }
    await ctx.close();
  }
  // מקלדת (מחשב, דף אירוסין)
  const ctx = await b.newContext({ viewport:{width:1366,height:800} }); const p = await ctx.newPage();
  await p.route('**/*', r => r.request().url().startsWith('http://127.0.0.1') ? r.continue() : r.fulfill({ status:200, contentType:'text/javascript', body:'' }));
  await p.goto('http://127.0.0.1:8302/engagement.html', { waitUntil:'load' });
  await p.keyboard.press('Tab'); const first = await p.evaluate(() => document.activeElement.className + '|' + document.activeElement.textContent.trim());
  await p.keyboard.press('Enter'); const hash = await p.evaluate(() => location.hash);
  await p.focus('#termsLink'); await p.keyboard.press('Enter'); const exp = await p.getAttribute('#termsLink','aria-expanded'); const termsVis = await p.isVisible('#terms');
  await p.click('#waFab'); const open1 = await p.evaluate(() => document.getElementById('sheet').classList.contains('on'));
  await p.keyboard.press('Escape'); const open2 = await p.evaluate(() => document.getElementById('sheet').classList.contains('on'));
  await p.focus('#name'); await p.keyboard.press('Tab'); const nx = await p.evaluate(() => document.activeElement.id);
  await p.keyboard.press('Tab'); const nx2 = await p.evaluate(() => document.activeElement.id);
  console.log('keyboard: first tab =', first, '| skip ->', hash, '| terms aria-expanded', exp, 'visible', termsVis, '| sheet opened', open1, 'after Esc', open2, '| tab from name ->', nx, '->', nx2);
  await b.close(); console.log('violations total:', bad);
})();
