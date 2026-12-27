/* ב172 - מדידה לדפי אנשי המכירות (חימום אחרי שיחה / מה מקבלים).
   בלי פרטים אישיים בכתובת ובאירועים: רק lid (מזהה פנימי מהמחולל) ו-r (קוד נציג).
   1. TRACK_HOOK - גיליון האירועים (אותו הוק כמו משפך החימום, ב155): צפייה בדף, בסרטונים, גלילה ולחיצה לוואטסאפ.
   2. S172_HOOK  - תרחיש ב172 (9358852): lid → טלפון (מאגר 307479) → רשומת שלב 31/32 ב-148094 עם דרגת החום. */
(function () {
  var TRACK_HOOK = 'https://hook.eu1.make.com/4l5p9w6f2mwbk4zhdvovv1nmlha88w6q';
  var S172_HOOK = 'https://hook.eu1.make.com/7q6fve5s84cbw63isgqu958br6wach81';
  var WA_DEFAULT = '972505226181';   /* מספר הוואטסאפ שבדפי המכירה. לאישור בן: מספר אחד לכולם או לפי נציג */
  var REPS = {};                      /* קוד נציג → מספר וואטסאפ, למשל {rami:'9725XXXXXXXX'}. ריק = כולם ל-WA_DEFAULT. לאישור בן */
  var WA_TEXT = 'היי, ראיתי את הדף ששלחתם לי ואשמח להמשיך את השיחה';   /* הטקסט שנפתח ללקוח. לאישור בן */

  var PAGE = document.body.getAttribute('data-page') || 's172';
  var WARM = PAGE === 's172_warm';
  var STAGE = WARM ? 31 : 32;
  var STAGE_NAME = WARM ? 'דף חימום אחרי שיחה' : 'דף מה מקבלים';
  /* ניקוד (טיוטה, לאישור בן): סולם משפך החימום - חם מ-85, פושר מ-45.
     דף 1 (גרסה 2, 22.12): צפייה 40, קריאה (גלילה 50%) 50, קטעי המלצות שנצפו מחצית: 1 → 65, 2 → 75, 3+ → 85 (הסרטון המלא: מחצית 65, עד הסוף 80), וואטסאפ 90 */
  var SCORE = WARM ? { view: 40, read: 50, t: [65, 75, 85], tfull: 80, wa: 90 } : { view: 60, scroll: 70, proof: 80, wa: 95 };

  var qs = new URLSearchParams(location.search);
  var lid = (qs.get('lid') || '').toLowerCase().replace(/[^a-z0-9]/g, '').slice(0, 32); if (lid.length < 8) lid = '';
  var rep = (qs.get('r') || '').toLowerCase().replace(/[^a-z0-9_-]/g, '').slice(0, 16);
  var vParam = (qs.get('v') || '').toLowerCase().replace(/[^a-z0-9_-]/g, '').slice(0, 16); /* ב172 (27.12): 'lead' = גרסת הלידים החדשים (טופס פייסבוק, מ91); ריק = נציגים */
  var sid = lid || ('anon_' + Math.random().toString(36).slice(2, 12));
  var score = 0, pct = {}, t0 = Date.now(), maxScroll = 0, marks = {};

  function bucket(s) { return s >= 85 ? 'hot' : (s >= 45 ? 'warm' : 'cold'); }
  function post(url, body) { try { return fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body), keepalive: true }).catch(function () {}); } catch (e) { return Promise.resolve(); } }
  function track(ev, extra) {
    var b = { metric: 's172', ev: 's172_' + ev, variant: PAGE, sid: sid, sec_on_page: Math.round((Date.now() - t0) / 1000), max_scroll_pct: maxScroll,
      qs: lid ? 'lid' : '', dev: innerWidth < 700 ? 'm' : 'd', x: JSON.stringify(Object.assign({ score: score, rep: rep, v: vParam }, extra || {})) };
    if (extra && extra.video != null) b.video = String(extra.video);
    post(TRACK_HOOK, b);
  }
  function heat(ev) {
    if (!lid) return;
    post(S172_HOOK, { mode: 'event', lid: lid, ev: ev, page: PAGE, stage: STAGE, stage_label: PAGE, stage_name: STAGE_NAME,
      heat: score, heat_bucket: bucket(score), v1: pct[1] || 0, v2: pct[2] || 0, v3: pct[3] || 0, v4: pct[4] || 0, vt: tMax() });
  }
  function tKeys() { return Object.keys(pct).filter(function (k) { return k.charAt(0) === 't'; }); }
  function tMax() { var m = 0; tKeys().forEach(function (k) { if (pct[k] > m) m = pct[k]; }); return m;
  }
  function bump(n, ev) { if (n > score) { score = n; heat(ev); } }

  /* וואטסאפ חזרה לנציג */
  var num = REPS[rep] || WA_DEFAULT;
  var waHref = 'https://wa.me/' + num + '?text=' + encodeURIComponent(WA_TEXT);
  Array.prototype.forEach.call(document.querySelectorAll('a[data-wa]'), function (a) {
    a.href = waHref;
    a.addEventListener('click', function () { track('wa_click', { where: a.getAttribute('data-wa') }); bump(SCORE.wa, 'wa_click'); });
  });

  /* סרטונים: לחיצה אחת מפעילה, אחד בכל פעם, רבעי צפייה */
  var cards = document.querySelectorAll('.vcard[data-v]');
  Array.prototype.forEach.call(cards, function (card) {
    var v = card.getAttribute('data-v'), vid = card.querySelector('video'), play = card.querySelector('.play'), bar = card.querySelector('.vbar i'), box = card.querySelector('.vbox');
    var started = false, q = {};
    function start() {
      Array.prototype.forEach.call(document.querySelectorAll('video'), function (o) { if (o !== vid) o.pause(); });
      vid.play().then(function () { box.classList.add('playing'); if (!started) { started = true; track('video_start', { video: v }); } }).catch(function () {});
    }
    play.addEventListener('click', start);
    vid.addEventListener('click', function () { if (vid.paused) start(); else vid.pause(); });
    vid.addEventListener('pause', function () { if (!vid.ended) box.classList.remove('playing'); });
    vid.addEventListener('play', function () { box.classList.add('playing'); });
    vid.addEventListener('timeupdate', function () {
      if (!vid.duration) return;
      var p = Math.min(100, Math.round(vid.currentTime / vid.duration * 100));
      if (bar) bar.style.width = p + '%';
      if (p > (pct[v] || 0)) pct[v] = p;
      [25, 50, 75, 100].forEach(function (m) { if (p >= m && !q[m]) { q[m] = 1; track('video_' + m, { video: v }); if (m === 50) onHalf(v); if (m === 100) { card.classList.add('watched'); onFull(v); } } });
    });
    vid.addEventListener('ended', function () { if (!q[100]) { q[100] = 1; track('video_100', { video: v }); card.classList.add('watched'); onFull(v); } box.classList.remove('playing'); });
    vid.addEventListener('error', function () { track('video_error', { video: v }); });
  });
  function onHalf(v) {
    if (WARM) {
      var n = tKeys().filter(function (k) { return pct[k] >= 50; }).length;
      if (n) bump(SCORE.t[Math.min(n, SCORE.t.length) - 1], 'video_' + v + '_50');
    } else { bump(SCORE.proof, 'video_' + v + '_50'); }
  }
  function onFull(v) { if (WARM && v === 't') bump(SCORE.tfull, 'video_t_100'); }

  /* גלילה */
  function onScroll() {
    var h = document.documentElement, p = Math.min(100, Math.round((h.scrollTop + innerHeight) / h.scrollHeight * 100));
    if (p > maxScroll) maxScroll = p;
    [25, 50, 75, 100].forEach(function (m) { if (p >= m && !marks[m]) { marks[m] = 1; track('scroll_' + m); if (m === 50) bump(WARM ? SCORE.read : SCORE.scroll, 'scroll_50'); } });
  }
  addEventListener('scroll', onScroll, { passive: true });

  /* הוכחות בדף 2: כשגלריית הצילומים נראית */
  var proof = document.querySelector('[data-proof]');
  if (proof && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { track('proof_view'); if (!WARM) bump(SCORE.proof, 'proof_view'); io.disconnect(); } }); }, { threshold: .3 });
    io.observe(proof);
  }

  track('page_view'); bump(SCORE.view, 'page_view');
  addEventListener('pagehide', function () { track('leave', { pct: pct }); });
  window.S172 = { track: track, state: function () { return { lid: lid, rep: rep, score: score, pct: pct, maxScroll: maxScroll }; } };
})();
