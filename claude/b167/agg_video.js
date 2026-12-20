// ב167: הקוד שרץ במודול Code נוסף בתרחיש 8745278. מקבל input = {leads, calls}:
//   leads = הטקסט של מודול 2 (שורה לכל רשומה ב-148094 מהשלבים 1, 7, 11-14, 15), calls = טלפונים מ-153039 (מודול 4).
// שורה: stage|first_seen|marketer|phone|t?|q1|q2|q3|q4|q5|q6|quiz_done|quiz_skipped|quiz_pct|vver|vt_1|vt_2|vt_3|vt_4|video_pct_1|video_pct_2|video_pct_3|video_pct_4|call_requested
// מחזיר לכל יום (כניסה למשפך) + גרסת סרטונים: נכנסו, ולכל סרטון 1-4: הגיעו, התחילו, 3 שנ', 10 שנ', 30 שנ', עד הסוף; ואז ביקשו שיחה, פתחו שאלון, סיימו שאלון.
// טלפון אחד נספר פעם אחת, לידי בדיקה מוחרגים. בלי טלפונים, בלי שמות, בלי טקסט חופשי.
const START = "2026-12-10";
const DUR = { 1: 102, 2: 122, 3: 65, 4: 75 };   // אורך הסרטונים הנוכחיים (v1) בשניות - לרשומות מלפני ב167 שיש בהן רק אחוז צפייה
const MARKS = [3, 10, 30];
const norm = p => { const d = String(p || "").replace(/\D/g, ""); return d.length >= 9 ? d.slice(-9) : ""; };
const lines = s => String(s || "").split("\n");
const P = {};
for (const l of lines(input.leads)) { const a = l.split("|"); if (a.length < 5) continue;
  const stage = +a[0].trim(), ph = norm(a[3]); if (!ph || !stage) continue; if ((a[4] || "").trim()) continue; /* ליד בדיקה */
  const p = P[ph] || (P[ph] = { d: null, vver: "", r: {}, pct: {}, vt: {}, call: false, qs: false, qd: false });
  if (stage >= 11 && stage <= 14) { p.r[stage - 10] = 1;
    const d = String(a[1] || "").trim().slice(0, 10); if (/^\d{4}-\d{2}-\d{2}$/.test(d) && (!p.d || d < p.d)) p.d = d;
    if ((a[14] || "").trim()) p.vver = a[14].trim();
    for (let n = 1; n <= 4; n++) { const vt = (a[14 + n] || "").trim(); if (vt) p.vt[n] = (p.vt[n] ? p.vt[n] + "," : "") + vt;
      const pc = parseFloat(a[18 + n]); if (!isNaN(pc)) p.pct[n] = Math.max(p.pct[n] || 0, pc); }
    if ((a[23] || "").trim() === "yes") p.call = true; }
  if (stage === 15) { p.qs = true; if ((a[11] || "").trim() === "yes") p.qd = true; }
}
for (const l of lines(input.calls)) { const ph = norm(l); if (ph && P[ph]) P[ph].call = true; }
const G = {}, g = (d, v) => G[d + "\t" + v] || (G[d + "\t" + v] = { l: 0, v: { 1: [0,0,0,0,0,0], 2: [0,0,0,0,0,0], 3: [0,0,0,0,0,0], 4: [0,0,0,0,0,0] }, c: 0, qs: 0, qd: 0 });
let rows = 0;
for (const ph of Object.keys(P)) { const p = P[ph]; if (!p.d || p.d < START || !p.r[1]) continue; rows++;
  const o = g(p.d, p.vver || "v1"); o.l++; if (p.call) o.c++; if (p.qs) o.qs++; if (p.qd) o.qd++;
  for (let n = 1; n <= 4; n++) { if (!p.r[n]) continue; const v = o.v[n]; v[0]++;
    const toks = String(p.vt[n] || "").split(",").map(s => s.trim()).filter(Boolean), pct = p.pct[n] || 0;
    const has = m => toks.indexOf(String(m)) >= 0 || (pct / 100) * (DUR[n] || 0) >= m;
    const end = toks.indexOf("end") >= 0 || pct >= 95;
    if (toks.length || pct > 0) v[1]++;
    if (has(3)) v[2]++; if (has(10)) v[3]++; if (has(30)) v[4]++; if (end) v[5]++; } }
const out = Object.keys(G).sort().map(k => { const o = G[k]; return [k, o.l].concat(o.v[1], o.v[2], o.v[3], o.v[4], [o.c, o.qs, o.qd]).join("\t"); });
const now = new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 16);
return { data: ["#vid1", "video_rows\t" + rows].concat(out).join("\n"), updated: now };
