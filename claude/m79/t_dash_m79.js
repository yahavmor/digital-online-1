/* מ79 - בדיקת Playwright לטופס ההוצאה בדשבורד (ה-API של Make מדומה, שום בקשה לא יוצאת). שימוש: node t_dash_m79.js <nlp/dashboard.html> */
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const html = fs.readFileSync(process.argv[2], 'utf8'); let pass = 0, fail = 0;
const ok = (c, m) => { c ? pass++ : fail++; console.log((c ? 'PASS ' : 'FAIL ') + m); };
const HDR = ["ts","ev","variant","sid","sec_on_page","max_section","sections","max_scroll_pct","qs","at_section","section","name","video","cta","checkout_started","depth","vid","dev","nv","act","x"].join("\t");
(async () => {
  const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 1280, height: 900 } }); const p = await c.newPage();
  const errs = [], calls = []; p.on('pageerror', e => errs.push(String(e)));
  await c.route('**/*', r => {
    const u = new URL(r.request().url());
    if (u.pathname.endsWith('/dashboard.html')) return r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: html });
    if (u.hostname.endsWith('make.com')) {
      const a = u.searchParams.get('action') || ''; calls.push(u.search);
      if (a === 'rows') return r.fulfill({ status: 200, contentType: 'text/plain', body: HDR + "\n" });
      if (a === 'spend') return r.fulfill({ status: 200, contentType: 'text/plain', body: "spend\n2026-12-14\t50\n" });
      if (a === 'ads') return r.fulfill({ status: 200, contentType: 'text/plain', body: "ads\n" });
      if (a.startsWith('spend_set')) return r.fulfill({ status: 200, contentType: 'text/plain', body: 'ok' });
      return r.fulfill({ status: 200, contentType: 'text/plain', body: '' });
    }
    return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
  });
  await p.goto('https://funnel.digitalonline.co.il/nlp/dashboard.html', { waitUntil: 'load' }); await p.waitForTimeout(2500);
  await p.evaluate(() => setScreen('dq')); await p.waitForTimeout(800);   // טופס ההוצאה במסך 08 בקרת מדידה
  const opts = await p.$$eval('#spCr option', o => o.map(x => [x.value, x.textContent]));
  const want = ["m79_old1","m79_old2","m79_old3","m79_01","m79_02","m79_03","m79_04","m79_05","m79_06","m79_07","m79_08","m79_09","m79_10","m79_11","m79_12"];
  const vals = opts.map(o => o[0]);
  ok(want.every(w => vals.includes(w)), '15 m79 options present: ' + want.filter(w => !vals.includes(w)).join(',') );
  ok(vals.filter(v => v.startsWith('m79_')).length === 15 && new Set(vals).size === vals.length, 'no duplicates (' + vals.length + ' options total)');
  ok(opts.filter(o => o[0].startsWith('m79_')).every(o => /^מ79 - .*\(m79_[a-z0-9]+\)$/.test(o[1])), 'labels "מ79 - ... (name)": ' + (opts.find(o => o[0] === 'm79_old1') || [])[1]);
  ok(vals[0] === '', 'first option still daily total');
  await p.selectOption('#spCr', 'm79_old1'); await p.fill('#spDate', '2026-12-16'); await p.fill('#spAmt', '30'); await p.click('#spSave'); await p.waitForTimeout(800);
  const set = calls.find(s => s.includes('spend_set'));
  ok(!!set && set.includes('date=2026-12-16') && set.includes('amount=30') && set.includes('creative=m79_old1'), 'spend_set call: ' + set);
  ok((await p.textContent('#spendState')).includes('נשמר') && (await p.textContent('#spendList')).includes('m79_old1'), 'saved state + list shows m79_old1');
  ok(errs.length === 0, 'no JS errors: ' + errs.join(' | '));
  await b.close(); console.log(`RESULT ${pass}/${pass + fail} passed`); process.exit(fail ? 1 : 0);
})();
