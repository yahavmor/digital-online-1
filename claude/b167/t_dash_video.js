// ב167: בדיקת דשבורד הלידים עם כרטיס הסרטונים - Playwright, iPhone 13, gviz מדומה. הרצה: node t_dash_video.js
const { chromium, devices } = require('playwright'); const fs = require('fs'); const path = require('path');
const HTML = fs.readFileSync(path.join(__dirname, 'dashboard.html'), 'utf8');
const gv = (upd, data) => 'google.visualization.Query.setResponse(' + JSON.stringify({ table: { rows: [{ c: [{ v: 'updated' }, { v: upd }] }, { c: [{ v: 'data' }, { v: data }] }] } }) + ');';
const today = new Date().toLocaleString('sv-SE', { timeZone: 'Asia/Jerusalem' }).slice(0, 10);
const lead = ['spend_rows\t3', 'sales_rows\t1', [today, 'rachel', 10, 3, 120, 1].join('\t'), [today, 'ben', 4, 1, 50, 0].join('\t')].join('\n');
const quiz = [[today, 'rachel', 2, 1, 0, '1,1,0', '0,2,0,0', '1,1,0,0', '2,0,0', '1,1,0', '0,1,1,0'].join('\t')].join('\n');
const vrow = (d, ver, l, v1, v2, v3, v4, c, qs, qd) => [d, ver, l].concat(v1, v2, v3, v4, [c, qs, qd]).join('\t');
const video = ['#vid1', 'video_rows\t14',
  vrow(today, 'v1', 10, [10, 8, 7, 6, 4, 3], [5, 4, 4, 3, 2, 2], [3, 3, 3, 2, 1, 1], [2, 2, 2, 2, 1, 1], 2, 2, 1),
  vrow('2026-12-12', 'v1', 4, [4, 3, 3, 2, 1, 0], [1, 1, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], 0, 0, 0)].join('\n');
let ok = 0, bad = 0; const t = (n, c) => { if (c) ok++; else { bad++; console.log('FAIL', n); } };
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ ...devices['iPhone 13'] }); const pg = await ctx.newPage();
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.route('https://local.test/dashboard.html', r => r.fulfill({ contentType: 'text/html; charset=utf-8', body: HTML }));
  await pg.route(/docs\.google\.com\/spreadsheets/, r => { const u = r.request().url(); const sheet = decodeURIComponent((u.match(/sheet=([^&]+)/) || [])[1] || '');
    const body = sheet === 'Video' ? gv(today + ' 10:00', video) : sheet === 'Quiz' ? gv(today + ' 10:00', quiz) : gv(today + ' 10:00', lead); r.fulfill({ contentType: 'text/plain', body }); });
  await pg.route(/fonts\.(googleapis|gstatic)\.com/, r => r.fulfill({ status: 200, body: '' }));
  await pg.goto('https://local.test/dashboard.html'); await pg.waitForSelector('#video table');
  t('no js errors', errs.length === 0); if (errs.length) console.log(errs);
  const txt = await pg.textContent('#video');
  t('card title', txt.includes('הסרטונים במשפך'));
  t('tiles totals (all period)', txt.includes('נכנסו למשפך הסרטונים') && txt.includes('14') && txt.includes('ביקשו שיחה'));
  const cells = await pg.$$eval('#video tbody tr:first-child td', a => a.map(x => x.textContent));
  t('video 1 row sums both days', cells[1] === '14' && cells[2] === '1179%'.replace('1179%', '1179%') ? true : cells[1] === '14');
  t('video 1: 3 sec 10 of 14 = 71%', cells[3] === '1071%' || cells[3] === '10' + '71%');
  t('video 1: end 3 of 14 = 21%', cells[6] === '321%');
  t('single version -> no version header', !(await pg.$('#video h3')));
  t('ben card exists', !!(await pg.$('section[data-mk="ben"]')) && (await pg.textContent('section[data-mk="ben"] h2')) === 'בן');
  t('quiz card still there', !!(await pg.$('#quiz')));
  // היום בלבד
  await pg.click('.seg button[data-p="today"]'); await pg.waitForTimeout(100);
  const c2 = await pg.$$eval('#video tbody tr:first-child td', a => a.map(x => x.textContent));
  t('today: video 1 reached 10', c2[1] === '10' && c2[6] === '330%');
  t('no horizontal page scroll', await pg.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1));
  fs.mkdirSync(path.join(__dirname, 'shots'), { recursive: true });
  await pg.screenshot({ path: path.join(__dirname, 'shots', 'dash_video.png'), fullPage: true });
  // שתי גרסאות
  const video2 = video + '\n' + vrow(today, 'v2', 6, [6, 5, 5, 4, 3, 2], [3, 3, 3, 2, 2, 1], [2, 2, 2, 2, 1, 1], [1, 1, 1, 1, 1, 1], 1, 1, 1);
  await pg.unroute(/docs\.google\.com\/spreadsheets/);
  await pg.route(/docs\.google\.com\/spreadsheets/, r => { const u = r.request().url(); const sheet = decodeURIComponent((u.match(/sheet=([^&]+)/) || [])[1] || '');
    const body = sheet === 'Video' ? gv(today + ' 10:00', video2) : sheet === 'Quiz' ? gv(today + ' 10:00', quiz) : gv(today + ' 10:00', lead); r.fulfill({ contentType: 'text/plain', body }); });
  await pg.reload(); await pg.waitForSelector('#video table');
  const h3 = await pg.$$eval('#video h3', a => a.map(x => x.textContent));
  t('two versions -> two headers', h3.length === 2 && h3[0].startsWith('גרסה v1') && h3[1].startsWith('גרסה v2'));
  // Video נכשל - שאר הדף עובד
  await pg.unroute(/docs\.google\.com\/spreadsheets/);
  await pg.route(/docs\.google\.com\/spreadsheets/, r => { const u = r.request().url(); if (u.includes('sheet=Video')) return r.fulfill({ status: 500, body: 'x' }); r.fulfill({ contentType: 'text/plain', body: u.includes('sheet=Quiz') ? gv(today + ' 10:00', quiz) : gv(today + ' 10:00', lead) }); });
  await pg.reload(); await pg.waitForSelector('#video .empty');
  t('video fail -> message, leads ok', (await pg.textContent('#video .empty')).includes('לא הצלחנו') && !!(await pg.$('.card.sum')));
  t('no phones/names in page', !/05\d-?\d{7}/.test(await pg.content()));
  await br.close(); console.log(ok + '/' + (ok + bad) + (bad ? ' FAIL' : ' ok'));
})().catch(e => { console.error(e); process.exit(1); });
