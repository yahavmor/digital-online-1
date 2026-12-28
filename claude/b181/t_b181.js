// ב181: בדיקה מקומית של recruit/instructors.html - ההוק מיורט, שום דבר לא נשלח ל-Make.
const { chromium, devices } = require('playwright');
const path = require('path');
(async () => {
  const file = 'file://' + path.resolve(__dirname, '../../recruit/instructors.html');
  let pass = 0, fail = 0;
  const ok = (n, c) => { c ? pass++ : fail++; console.log((c ? 'PASS ' : 'FAIL ') + n); };
  const browser = await chromium.launch();
  for (const [label, ctxOpts] of [['phone', devices['iPhone 13']], ['desktop', { viewport: { width: 1366, height: 900 } }]]) {
    const ctx = await browser.newContext(ctxOpts);
    const page = await ctx.newPage();
    const errors = []; page.on('pageerror', e => errors.push(String(e)));
    let sent = null;
    await page.route('**/hook.eu1.make.com/**', r => { sent = new URLSearchParams(r.request().postData() || ''); r.fulfill({ status: 200, body: 'Accepted' }); });
    await page.goto(file + '?src=gi3&test=1');
    ok(label + ': noindex', (await page.getAttribute('meta[name=robots]', 'content')).includes('noindex'));
    ok(label + ': no horizontal scroll', await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1));
    // חסר שם -> שגיאה, לא נשלח
    await page.click('#send'); ok(label + ': empty form blocked', sent === null && (await page.textContent('#err')).length > 0);
    await page.fill('#name', 'בדיקה ב181'); await page.fill('#phone', '0500000000');
    // ש3: "אף אחד מאלה" מבטל את השאר
    await page.check('input[name=q3][data-t="מנהל המודעות"]'); await page.check('#q3none');
    ok(label + ': none clears others', !(await page.isChecked('input[name=q3][data-t="מנהל המודעות"]')));
    // מקסימום: 3 + 3 (4 סימונים, עד 3) + 3 + 2 + 2 + 1 = 14
    await page.check('input[name=q2][value="3"]');
    for (const t of ['מנהל המודעות', 'דפי נחיתה', 'משפכים ואוטומציות', 'שיווק שותפים']) await page.check('input[name=q3][data-t="' + t + '"]');
    ok(label + ': checking an item clears none', !(await page.isChecked('#q3none')));
    await page.check('input[name=q4][value="3"]'); await page.check('input[name=q5][value="2"]'); await page.check('input[name=q6][value="2"]'); await page.check('input[name=q7][value="1"]');
    await page.click('#send'); ok(label + ': consent required', sent === null && (await page.textContent('#err')).includes('הסכמה'));
    await page.check('#consent'); await page.click('#send');
    await page.waitForSelector('#done:not([hidden])');
    ok(label + ': sent to hook', !!sent);
    ok(label + ': track=instructors, page', sent.get('track') === 'instructors' && sent.get('page') === 'recruit/instructors');
    ok(label + ': src gi3, test 1', sent.get('src') === 'gi3' && sent.get('test') === '1');
    ok(label + ': score 14 (q3 capped at 3)', sent.get('score') === '14' && sent.get('q3s') === '3' && sent.get('q7s') === '1');
    ok(label + ': q3 text joined', sent.get('q3').split(', ').length === 4);
    ok(label + ': thanks screen, intro hidden', await page.isHidden('#intro') && await page.isVisible('#done'));
    ok(label + ': no js errors', errors.length === 0);
    if (label === 'phone') await page.screenshot({ path: path.join(__dirname, 'b181_phone_top.png') });
    await ctx.close();
  }
  // ניקוד נמוך: 0 + 0 + 0 + 0 + 0 + 0 = 0 ; "אולי": 1+1+2+1+1+0 = 6
  const ctx = await browser.newContext(devices['iPhone 13']); const page = await ctx.newPage();
  let sent = null; await page.route('**/hook.eu1.make.com/**', r => { sent = new URLSearchParams(r.request().postData() || ''); r.fulfill({ status: 200 }); });
  await page.goto(file);
  await page.fill('#name', 'בדיקה אולי'); await page.fill('#phone', '0500000001');
  await page.check('input[name=q2][value="1"]'); await page.check('input[name=q3][data-t="דפי נחיתה"]'); await page.check('input[name=q4][value="2"]');
  await page.check('input[name=q5][value="1"]'); await page.check('input[name=q6][value="1"]'); await page.check('input[name=q7][value="0"]'); await page.check('#consent');
  await page.click('#send'); await page.waitForSelector('#done:not([hidden])');
  ok('maybe: score 6, src empty, test empty', sent.get('score') === '6' && sent.get('src') === '' && sent.get('test') === '');
  await browser.close();
  console.log(pass + '/' + (pass + fail)); process.exit(fail ? 1 : 0);
})();
