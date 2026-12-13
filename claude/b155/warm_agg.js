/* ב155 - טיוטת חישוב למדדי הדשבורד של משפך החימום (מפרט בן, סעיף 8).
   קלט: שורות גיליון האירועים עם metric='warm_event' (כפי שהדף שולח): {ts, ev, stage, video, pct, score, lid, marketer, variant, call_time}
   וגם (אופציונלי) שורות שיחות מהנציג: {lid, answered: true/false, full: true/false, closed: true/false}
   ועלות מדיה (ספירה חיצונית): spend.
   פלט: אובייקט מדדים. הפונקציה טהורה, מיועדת להיכנס ל-agg.js של הדשבורד (8745278) בלי לשנות את הכרטיסים הקיימים.
   שימוש: node warm_agg.js  -> מריץ בדיקה עצמית על נתונים מדומים. */
function warmAgg(rows, opts) {
  opts = opts || {}; var calls = opts.calls || []; var spend = +opts.spend || 0;
  var byLid = {};
  rows.forEach(function(r){ if (!r || r.metric && r.metric !== 'warm_event') return; var l = r.lid || ('anon_' + Math.random()); var o = byLid[l] || (byLid[l] = { events: {}, pct: {1:0,2:0,3:0,4:0}, score: 0, started: {}, milestones: {1:{},2:{},3:{},4:{}} });
    o.events[r.ev] = (o.events[r.ev] || 0) + 1; if (+r.score > o.score) o.score = +r.score;
    var m = /^video_(25|50|75|100)$/.exec(r.ev || ''); if (m && r.video) { var v = +r.video, d = +m[1]; o.milestones[v][d] = 1; if (d > o.pct[v]) o.pct[v] = d; }
    if (r.ev === 'video_start' && r.video) o.started[+r.video] = 1; });
  var lids = Object.keys(byLid), N = lids.length; var L = lids.map(function(k){ return byLid[k]; });
  var cnt = function(f){ return L.filter(f).length; }; var pct = function(a, b){ return b ? Math.round(a / b * 1000) / 10 : 0; };
  var entered = N;
  var startedAny = cnt(function(o){ return o.started[1] || o.pct[1] > 0; });
  var reached = {1: entered, 2: cnt(function(o){ return o.events.stage_2; }), 3: cnt(function(o){ return o.events.stage_3; }), 4: cnt(function(o){ return o.events.stage_4; })};
  var stepRate = {'1>2': pct(reached[2], reached[1]), '2>3': pct(reached[3], reached[2]), '3>4': pct(reached[4], reached[3])};
  var avgPct = {}; [1,2,3,4].forEach(function(v){ var s = L.filter(function(o){ return o.started[v] || o.pct[v] > 0; }); avgPct[v] = s.length ? Math.round(s.reduce(function(a, o){ return a + o.pct[v]; }, 0) / s.length) : 0; });
  /* נקודות נטישה: כמה התחילו סרטון ולא הגיעו ל-25/50/75/100 (לפי אבני הדרך שהדף שולח; זמן מדויק דורש אירוע נוסף) */
  var drop = {}; [1,2,3,4].forEach(function(v){ var s = L.filter(function(o){ return o.started[v] || o.pct[v] > 0; }); drop[v] = { started: s.length, lt25: s.filter(function(o){ return o.pct[v] < 25; }).length, lt50: s.filter(function(o){ return o.pct[v] >= 25 && o.pct[v] < 50; }).length, lt75: s.filter(function(o){ return o.pct[v] >= 50 && o.pct[v] < 75; }).length, lt100: s.filter(function(o){ return o.pct[v] >= 75 && o.pct[v] < 100; }).length, done: s.filter(function(o){ return o.pct[v] >= 100; }).length }; });
  var completedAll = cnt(function(o){ return o.events.stage_4 && (o.pct[4] >= 50 || o.score >= 85); });
  var requestedCall = cnt(function(o){ return o.events.call_confirm; });
  var hot = cnt(function(o){ return o.score >= 85; });
  var callsByLid = {}; calls.forEach(function(c){ if (c && c.lid) callsByLid[c.lid] = c; });
  var answered = 0, full = 0, closed = 0, closedByBucket = {hot:0, warm:0, cold:0}, byBucket = {hot:0, warm:0, cold:0};
  lids.forEach(function(k){ var o = byLid[k]; var b = o.score >= 85 ? 'hot' : (o.score >= 45 ? 'warm' : 'cold'); byBucket[b]++; var c = callsByLid[k]; if (c) { if (c.answered) answered++; if (c.full) full++; if (c.closed) { closed++; closedByBucket[b]++; } } });
  return {
    entered: entered, started_pct: pct(startedAny, entered), reached: reached, step_rate: stepRate, avg_watch_pct: avgPct, drop_points: drop,
    completed_all_pct: pct(completedAll, entered), requested_call: requestedCall, requested_call_pct: pct(requestedCall, entered),
    hot_leads: hot, cost_per_hot_lead: hot && spend ? Math.round(spend / hot * 100) / 100 : null,
    calls_answered_pct: pct(answered, requestedCall), calls_full_pct: pct(full, requestedCall),
    close_rate_by_bucket: { hot: pct(closedByBucket.hot, byBucket.hot), warm: pct(closedByBucket.warm, byBucket.warm), cold: pct(closedByBucket.cold, byBucket.cold) },
    customers: closed, cost_per_customer: closed && spend ? Math.round(spend / closed * 100) / 100 : null
  };
}
if (typeof module !== 'undefined') module.exports = warmAgg;
if (typeof require !== 'undefined' && require.main === module) {
  var rows = [];
  function lead(lid, upto, pcts, call) { rows.push({ev:'funnel_enter', lid:lid, score:10});
    for (var s = 2; s <= upto; s++) rows.push({ev:'stage_' + s, lid:lid, score:[0,0,25,45,65][s]});
    Object.keys(pcts).forEach(function(v){ rows.push({ev:'video_start', lid:lid, video:+v}); [25,50,75,100].forEach(function(d){ if (pcts[v] >= d) rows.push({ev:'video_' + d, lid:lid, video:+v, pct:d}); }); });
    if (call) { rows.push({ev:'call_click', lid:lid}); rows.push({ev:'call_confirm', lid:lid, score:100}); } }
  lead('a', 4, {1:100,2:100,3:100,4:100}, true); lead('b', 4, {1:100,2:75,3:50,4:25}, false); lead('c', 2, {1:50}, false); lead('d', 1, {}, false); lead('e', 3, {1:100,2:100,3:25}, false);
  var out = warmAgg(rows, { spend: 200, calls: [{lid:'a', answered:true, full:true, closed:true}] });
  var ok = out.entered === 5 && out.started_pct === 80 && out.reached[2] === 4 && out.reached[4] === 2 && out.step_rate['1>2'] === 80 && out.step_rate['3>4'] === 66.7 && out.avg_watch_pct[1] === 88 && out.requested_call === 1 && out.hot_leads === 1 && out.cost_per_hot_lead === 200 && out.close_rate_by_bucket.hot === 100 && out.drop_points[3].lt50 === 1 && out.customers === 1;
  console.log(JSON.stringify(out, null, 1)); console.log(ok ? 'SELFTEST PASS' : 'SELFTEST FAIL'); process.exit(ok ? 0 : 1);
}
