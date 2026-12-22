/* ב171 - נגזר מ-t_b164.js: דף המקדים עם marketer=amir/yahel/galba/karlen (וגם הכינוי gal): פיקסל NLP (אחד), Lead פעם אחת, ספק 48637, שיוך rami בהתראה/קליטה, מעבר למשפך עם הקוד. הכול מדומה. שימוש: node t_b164.js <dir> */
const { chromium, devices } = require('playwright'); const fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2] || 'work'); const file = n => fs.readFileSync(path.join(dir, n));
let pass = 0, fail = 0; const ok = (c, m, d) => { (c ? pass++ : fail++); console.log((c ? 'PASS ' : 'FAIL ') + m + (c ? '' : ' <- ' + JSON.stringify(d === undefined ? null : d).slice(0, 300))) };
const HOOKS = { ING: '9nycxw', LM: 'j4ktyl', TRACK: '4l5p9w', ALERT: '78f809', CALL: 'ec63y3', TRK2: 'axjt5wu2' };
(async () => { const b = await chromium.launch();
  for (const code of ['amir', 'yahel', 'galba', 'karlen', 'gal']) {
    const c = await b.newContext({ ...devices['iPhone 13'], locale: 'he-IL' }); const p = await c.newPage(); const calls = [], errs = [], fb = [];
    await p.exposeFunction('__rec', s => { fb.push(JSON.parse(s)); });
    p.on('pageerror', e => errs.push(String(e)));
    await p.addInitScript(() => { window.__fb = []; Object.defineProperty(window, 'fbq', { configurable: true, set(v) {}, get() { return function () { const a = [].slice.call(arguments).map(String); window.__fb.push(a); try { window.__rec(JSON.stringify([location.pathname.split('/').pop()].concat(a))); } catch (e) {} }; } }); });
    await c.route('**/*', r => { const u = new URL(r.request().url());
      if (u.hostname === 'funnel.digitalonline.co.il') { const n = u.pathname.split('/').pop();
        if (/^landing_option2_(pre|warmup)\.html$/.test(n)) return r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: file(n) });
        if (/^\/shared\/(pixels|params)\.js$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: file(n) });
        if (u.pathname === '/marketers/marketers.json') return r.fulfill({ status: 200, contentType: 'application/json', body: file('marketers.json') });
        if (/\.js$/.test(u.pathname)) return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' });
        return r.fulfill({ status: 200, contentType: 'text/html', body: '<html><body>stub</body></html>' }); }
      if (u.hostname.endsWith('make.com')) { const pd = r.request().postData() || ''; let body; try { body = JSON.parse(pd); } catch (e) { body = Object.fromEntries(new URLSearchParams(pd)); }
        const key = Object.keys(HOOKS).find(k => u.pathname.includes(HOOKS[k])) || u.pathname; calls.push({ key, body }); return r.fulfill({ status: 200, contentType: 'application/json', body: '{}' }); }
      return r.fulfill({ status: 200, contentType: 'text/javascript', body: '' }); });
    await p.goto('https://funnel.digitalonline.co.il/landing-pages/landing_option2_pre.html?marketer=' + code + '&utm_source=fb'); await p.waitForTimeout(900);
    const ALIAS = {gal: 'galba', karlin: 'karlen'}; const eff = ALIAS[code] || code; const mk = JSON.parse(file('marketers.json'))[eff];
    const q0 = await p.evaluate(() => window.__fb);
    ok(new Set(q0.filter(x => x[0] === 'init').map(x => x[1])).size === 1 && q0.some(x => x[0] === 'init' && x[1] === mk.fb_pixel), code + ': מזהה פיקסל אחד, של המשווק (' + mk.fb_pixel + ')', q0);
    ok(q0.some(x => x[0] === 'track' && x[1] === 'PageView'), code + ': PageView', q0);
    await p.evaluate(() => { if (typeof openPopup === 'function') openPopup(); else document.querySelector('.btn-main').click(); }); await p.waitForTimeout(300);
    await p.fill('#fName', 'בדיקה ב164'); await p.fill('#fPhone', '0501234567'); await p.fill('#fEmail', 'b164@example.com'); await p.check('#legalBox').catch(() => {});
    await p.click('#popupBtn'); await p.waitForTimeout(2500);
    const pre = fb.filter(x => x[0] === 'landing_option2_pre.html').map(x => x.slice(1)), q = pre;
    const leads = pre.filter(x => x[0] === 'track' && x[1] === 'Lead'), inits = [...new Set(pre.filter(x => x[0] === 'init').map(x => x[1]))];
    ok(leads.length === 1, code + ': Lead פעם אחת (' + leads.length + ')', q);
    ok(inits.length === 1 && inits[0] === mk.fb_pixel, code + ': פיקסל אחד בלבד בדף המקדים (' + inits.join(',') + ')', inits);
    const lm = calls.find(x => x.key === 'LM'), al = calls.find(x => x.key === 'ALERT'), ing = calls.find(x => x.key === 'ING');
    ok(lm && new RegExp('lm_supplier=' + mk.lm_supplier).test(JSON.stringify(lm.body)), code + ': ליד מנג\'ר עם הספק ' + mk.lm_supplier, lm);
    ok(al && JSON.stringify(al.body).includes('"' + eff + '"'), code + ': ההתראה לבן עם marketer=' + code, al);
    ok(ing && (ing.body.marketer === eff), code + ': קליטה (148094) עם marketer=' + code, ing);
    ok(!calls.some(x => x.key === 'CALL'), code + ': בלי בקשת שיחה', null);
    ok(new RegExp('landing_option2_(warmup|call)\\.html\\?marketer=' + eff + '&utm_source=fb$').test(p.url()), code + ': מעבר למשפך עם הקוד: ' + p.url(), null);
    ok(errs.length === 0, code + ': 0 שגיאות JS', errs);
    await c.close(); }
  await b.close(); console.log('TOTAL ' + pass + '/' + (pass + fail)); process.exit(fail ? 1 : 0); })();
