// ב167: בדיקת agg_video.js. שימוש: node t_agg_video.js
const fs = require("fs"); let n = 0, f = 0;
const ok = (m, c, d) => { n++; if (!c) f++; console.log((c ? "ok  " : "FAIL") + " " + m + (c ? "" : "  <- " + JSON.stringify(d).slice(0, 500))) };
const code = fs.readFileSync(__dirname + "/agg_video.js", "utf8");
const run = input => new Function("input", code)(input);
const row = (stage, day, ph, extra) => { const a = [stage, day + " 10:00:00", "rachel", ph, "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]; Object.assign(a, extra || {}); return a.join("|"); };
// ליד א': 4 שלבים, vt מלא בסרטון 1, סרטון 2 רק 10 שנ', סרטון 3 לפי אחוז (60% מ-65 שנ' = 39 שנ'), סרטון 4 הגיע ולא התחיל; ביקש שיחה; סיים שאלון
const A = "0501000001", B = "0501000002", T = "0501000003";
const leads = [
  row(11, "2026-12-16", A, { 14: "v1", 15: "3,10,30,end", 19: 100 }),
  row(12, "2026-12-16", A, { 14: "v1", 15: "3,10,30,end", 16: "3,10", 19: 100, 20: 20, 23: "no" }),
  row(13, "2026-12-16", A, { 14: "v1", 15: "3,10,30,end", 16: "3,10", 21: 60, 23: "yes" }),
  row(14, "2026-12-16", A, { 14: "v1", 15: "3,10,30,end", 16: "3,10", 21: 60, 23: "yes" }),
  row(15, "2026-12-16", A, { 11: "yes" }),
  // ליד ב': רשומה ישנה בלי vver/vt - רק אחוזים: סרטון 1 50% (51 שנ' -> 3,10,30, לא סוף); נכנס 17.12; אין שיחה; פתח שאלון ולא סיים
  row(11, "2026-12-17", B, { 19: 50 }),
  row(12, "2026-12-17", B, { 19: 50, 20: 0 }),
  row(15, "2026-12-17", B, { 11: "no" }),
  // ליד בדיקה - מוחרג
  row(11, "2026-12-17", T, { 4: "t", 15: "3,10,30,end", 19: 100 }),
  // שלב 1 בלבד (לא נכנס למשפך) - לא נספר
  row(1, "2026-12-17", "0501000004", {}),
  // לפני START
  row(11, "2026-12-01", "0501000005", { 19: 100 })
].join("\n");
const r = run({ leads, calls: "+972501000002\n" });
const L = r.data.split("\n");
ok("header + rows count", L[0] === "#vid1" && L[1] === "video_rows\t2", L.slice(0, 2));
const d16 = L.find(l => l.startsWith("2026-12-16\tv1")), d17 = L.find(l => l.startsWith("2026-12-17\tv1"));
ok("16.12 v1: 1 lead; v1 r1 s1 3 10 30 end", d16 && d16.split("\t").slice(2, 9).join(",") === "1,1,1,1,1,1,1", d16);
ok("16.12 v2: reached, started, 3, 10, not 30 (vt 3,10 + pct 20% of 122s = 24s), no end", d16.split("\t").slice(9, 15).join(",") === "1,1,1,1,0,0", d16);
ok("16.12 v3: pct 60% of 65s = 39s -> 3,10,30, no end", d16.split("\t").slice(15, 21).join(",") === "1,1,1,1,1,0", d16);
ok("16.12 v4: reached only", d16.split("\t").slice(21, 27).join(",") === "1,0,0,0,0,0", d16);
ok("16.12 calls 1, quiz started 1, done 1", d16.split("\t").slice(27).join(",") === "1,1,1", d16);
ok("17.12 (old record, pct only): v1 50% -> 3,10,30 no end; v2 reached not started", d17 && d17.split("\t").slice(3, 9).join(",") === "1,1,1,1,1,0" && d17.split("\t").slice(9, 15).join(",") === "1,0,0,0,0,0", d17);
ok("17.12: call from 153039 list counted, quiz started 1 done 0", d17.split("\t").slice(27).join(",") === "1,1,0", d17);
ok("test lead and pre-START lead excluded (only 2 data lines)", L.length === 4, L);
ok("no phones in output", !/05010000/.test(r.data), r.data);
ok("updated is HH:MM", /^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$/.test(r.updated), r.updated);
console.log(`${n - f}/${n}`); process.exit(f ? 1 : 0);
