// ב200 (01.01): רשימת שיחות השירות של הבוקר (09:00) - מודול הקוד של "ב200 - שיחות שירות אחרי הדרכה (09:00)". כבוי עד מאשר יהב.
// קלט: lessons = שורות "key¦ts¦trainer¦student_id¦student_name¦lesson_no¦topics¦tasks¦notes¦flag¦engagement¦service_outcome¦service_outcome_at¦test" (SearchRecord מאגר ההדרכות: service_status = pending),
//       students = שורות "key¦name¦trainer¦last_lesson_at¦active" (מאגר התלמידים), result_hook (כתובת הוק התוצאה), rep (מי מקבל: קוד למעקב, ברירת מחדל ben), stale_days (ברירת מחדל 14).
// פלט: count, stale, html, subject, send ("1" אם יש מה לשלוח).
const SEP = "¦";
const lines = s => String(s || "").split("\n").filter(l => l.trim() !== "");
const esc = s => String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const HOOK = String(input.result_hook || "").trim(), REP = String(input.rep || "ben").trim(), STALE = Number(input.stale_days) || 14;
const nowIL = new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 16);
const today = nowIL.slice(0, 10), T = s => Date.parse(String(s).slice(0, 16).replace(" ", "T") + ":00Z");
const dmy = s => s && s.length >= 16 ? s.slice(8, 10) + "." + s.slice(5, 7) + " " + s.slice(11, 16) : (s || "-");
const OUT = [["ok", "דיברתי - מרוצה"], ["issue", "דיברתי - יש בעיה"], ["no_answer", "לא ענה"], ["callback", "חזור אליי"], ["not_relevant", "לא רלוונטי"]];
const links = L => !HOOK ? "-" : OUT.map(([o, t]) => "<a href='" + HOOK + "?id=" + encodeURIComponent(L.key) + "&outcome=" + o + "&rep=" + encodeURIComponent(REP) + "&k=b200' style='display:inline-block;margin:1px 2px;padding:3px 7px;border:1px solid #cbd5e1;border-radius:6px;color:#1e3a8a;text-decoration:none;font-size:12px'>" + t + "</a>").join("");
const list = [];
for (const l of lines(input.lessons)) {
  const a = l.split(SEP).map(x => (x || "").trim());
  if (a.length < 12) continue;
  const [key, ts, trainer, studentId, studentName, lessonNo, topics, tasks, notes, flag, engagement, outcome, outcomeAt, test] = a;
  if (/^(true|1)$/i.test(test || "") || /בדיקה|test/i.test(studentName)) continue;
  if (ts.slice(0, 10) === today) continue;   // הדרכות של היום - ברשימה של מחר
  const L = { key, ts, trainer, studentName, lessonNo, topics, tasks, notes, flag: /^(true|1|כן)$/i.test(flag), engagement, outcome, outcomeAt };
  L.score = (L.flag ? 100 : 0) + (/^(no_answer|callback)$/.test(outcome) ? 50 : 0) + Math.min(30, Math.round((T(nowIL) - T(ts)) / 86400000));
  list.push(L);
}
list.sort((a, b) => b.score - a.score || (a.ts < b.ts ? -1 : 1));
// תלמידים פעילים בלי הדרכה STALE ימים
const lastByStudent = {};
for (const l of lines(input.lessons)) { const a = l.split(SEP); const sid = (a[3] || "").trim(), ts = (a[1] || "").trim(); if (sid && ts > (lastByStudent[sid] || "")) lastByStudent[sid] = ts; }
const stale = [];
for (const l of lines(input.students)) {
  const [key, name, trainer, last, active] = l.split(SEP).map(x => (x || "").trim());
  if (!key || /^(false|0)$/i.test(active || "true") || /בדיקה|test/i.test(name)) continue;
  const lastTs = [last, lastByStudent[key] || ""].sort().pop();
  if (!lastTs) continue;
  const days = Math.floor((T(nowIL) - T(lastTs)) / 86400000);
  if (days >= STALE) stale.push({ name, trainer, days, last: lastTs });
}
stale.sort((a, b) => b.days - a.days);
const td = "padding:6px;border-bottom:1px solid #eee;vertical-align:top;", th = "padding:6px;text-align:right;background:#f3f3f3;";
const tr = list.map(L => "<tr><td style='" + td + "'>" + (L.flag ? "<span style='color:#b91c1c;font-weight:bold'>⚑ צריך תשומת לב</span><br>" : "") + (L.outcome === "no_answer" ? "<span style='color:#b45309'>לא ענה " + dmy(L.outcomeAt) + " - לנסות שוב</span><br>" : L.outcome === "callback" ? "<span style='color:#b45309'>ביקש לחזור אליו " + dmy(L.outcomeAt) + "</span><br>" : "") + "<b>" + esc(L.studentName) + "</b></td>"
  + "<td style='" + td + "'>" + esc(L.trainer) + "</td><td style='" + td + "'>" + esc(L.lessonNo) + "<br><span style='color:#6b7280;font-size:12px'>" + dmy(L.ts) + "</span></td>"
  + "<td style='" + td + "'>" + esc(L.topics || "-") + (L.tasks ? "<br><span style='color:#6b7280'>משימות: " + esc(L.tasks) + "</span>" : "") + (L.notes ? "<br><span style='color:#374151'>הערה: " + esc(L.notes) + "</span>" : "") + (L.engagement && L.engagement !== "0" ? "<br><span style='color:#6b7280;font-size:12px'>מעורבות " + esc(L.engagement) + "/5</span>" : "") + "</td>"
  + "<td style='" + td + "white-space:nowrap'>" + links(L) + "</td></tr>").join("");
const staleHtml = stale.length ? "<h3 style='margin:22px 0 6px;color:#b45309'>בלי הדרכה " + STALE + " יום ומעלה (" + stale.length + ")</h3><ul style='margin:0;padding-right:18px;font-size:14px;line-height:1.8'>" + stale.map(s => "<li><b>" + esc(s.name) + "</b> · מדריך: " + esc(s.trainer) + " · " + s.days + " ימים (אחרונה " + dmy(s.last) + ")</li>").join("") + "</ul>" : "";
const html = "<div dir='rtl' style='font-family:Arial,sans-serif;max-width:900px;margin:auto'><h2 style='color:#1E6B3A;margin:0 0 6px'>☎ שיחות שירות אחרי הדרכה - " + today.slice(8, 10) + "." + today.slice(5, 7) + "</h2>"
  + "<p style='font-size:15px;margin:0 0 12px'>" + (list.length ? "<b>" + list.length + "</b> תלמידים שקיבלו הדרכה ועדיין בלי שיחת שירות. דגלים ו'לא ענה' בראש. אחרי כל שיחה - לחיצה אחת על התוצאה, והשורה יורדת מהרשימה של מחר." : "אין שיחות שירות פתוחות.") + "</p>"
  + (list.length ? "<table style='width:100%;border-collapse:collapse;font-size:13px'><tr><th style='" + th + "'>תלמיד</th><th style='" + th + "'>מדריך</th><th style='" + th + "'>הדרכה</th><th style='" + th + "'>מה עבר / משימות / הערות</th><th style='" + th + "'>תוצאת השיחה (לחיצה)</th></tr>" + tr + "</table>" : "")
  + staleHtml + "<p style='font-size:12px;color:#999;margin-top:18px'>דוח אוטומטי (ב200) מתוך מאגר ההדרכות והגיליון הפרטי. הפרטים האישיים רק במייל הזה.</p></div>";
const subject = "☎ שיחות שירות " + today.slice(8, 10) + "." + today.slice(5, 7) + ": " + list.length + " תלמידים" + (stale.length ? " · " + stale.length + " בלי הדרכה " + STALE + " יום" : "");
return { count: list.length, stale: stale.length, html, subject, send: (list.length || stale.length) ? "1" : "0" };
