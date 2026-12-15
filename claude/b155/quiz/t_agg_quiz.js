// בדיקה עצמית ל-agg_quiz.js: node t_agg_quiz.js
const fs = require("fs"), src = fs.readFileSync(__dirname + "/agg_quiz.js", "utf8");
const run = input => new Function("input", src)(input);
const L = (stage, d, mk, ph, t, q, done, skip, pct) => [stage, d, mk, ph, t].concat(q || ["","","","","",""]).concat([done || "", skip || "", pct == null ? "" : pct]).join("|");
const leads = [
  "1|2026-12-15 10:00:00|rami|0500000001||||||||||",                       // שלב 1 - לא נספר
  L(15, "2026-12-15 10:05:00", "rami", "0500000001", "", ["שכיר/ה.", "אחר: עוקב ביוטיוב", "עברתי בעבר תהליך של ליווי אישי.", "שיטה מסודרת ותוכנית עבודה ברורה שאוכל ליישם.", "לייצר יותר גמישות, עצמאות ושליטה בזמן שלי.", "בין שעה לשעתיים ביום."], "yes", "no", 100),
  L(15, "2026-12-15 11:00:00", "karlin", "0500000002", "", ["עצמאי/ת או בעל/ת עסק.", "אני עדיין לא מספיק חשוף לתחום ומעוניין להכיר אותו.", "", "", "", ""], "no", "yes", 33),
  L(15, "2026-12-15 12:00:00", "rami", "0500000003", "", ["שכיר/ה.", "", "", "", "", ""], "no", "no", 16),           // נטש אחרי שאלה 1
  L(15, "2026-12-15 12:30:00", "rami", "0500000004", "t", ["שכיר/ה.", "", "", "", "", ""], "yes", "no", 100),        // ליד בדיקה - מוחרג
  L(15, "2026-12-15 12:40:00", "rami", "972500000003", "", ["שכיר/ה.", "", "", "", "", ""], "yes", "no", 100),       // אותו טלפון (9 ספרות) - לא נספר פעמיים
  L(15, "2026-12-14 09:00:00", "rami", "0500000005", "", ["שכיר/ה.", "", "", "", "", ""], "yes", "no", 100),         // לפני START
  L(15, "2026-12-16 09:00:00", "אמיר", "0500000006", "", ["טקסט לא מוכר", "", "", "", "", ""], "yes", "no", 100)       // לא מזוהה -> אחר
].join("\n");
const out = run({ leads: leads }); const lines = out.data.split("\n");
let n = 0, f = 0; const ok = (m, c, d) => { n++; if (!c) f++; console.log((c ? "ok  " : "FAIL") + " " + m + (c ? "" : "  <- " + JSON.stringify(d))); };
ok("header #q1 + quiz_rows 4", lines[0] === "#q1" && lines[1] === "quiz_rows\t4", lines.slice(0, 2));
ok("3 groups sorted: 15/karlen, 15/rami, 16/amir", lines.slice(2).map(l => l.split("\t").slice(0, 2).join("/")).join(" ") === "2026-12-15/karlen 2026-12-15/rami 2026-12-16/amir", lines.slice(2));
const rami = lines[3].split("\t"), kar = lines[2].split("\t"), amir = lines[4].split("\t");
ok("rami 15.12: started 2, done 1, skipped 0", rami[2] === "2" && rami[3] === "1" && rami[4] === "0", rami);
ok("rami q1 = 2,0,0,0 (both שכיר), q2 = 0,0,0,0,1 (אחר), q3 = 0,0,0,1,0, q6 = 0,1,0,0,0", rami[5] === "2,0,0,0" && rami[6] === "0,0,0,0,1" && rami[7] === "0,0,0,1,0" && rami[10] === "0,1,0,0,0", rami);
ok("karlen 15.12: started 1, done 0, skipped 1, q1 = 0,1,0,0, q3 empty = 0,0,0,0,0", kar[2] === "1" && kar[3] === "0" && kar[4] === "1" && kar[5] === "0,1,0,0" && kar[7] === "0,0,0,0,0", kar);
ok("unknown answer text -> אחר (last slot)", amir[5] === "0,0,0,1", amir);
ok("no phone / name / free text in output", !/0500000|972500|יוטיוב|בדיקה/.test(out.data), out.data);
ok("updated = Israel time YYYY-MM-DD HH:MM", /^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$/.test(out.updated), out.updated);
console.log("TOTAL", n - f + "/" + n); process.exit(f ? 1 : 0);
