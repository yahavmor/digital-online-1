// ב200 (01.01): תיעוד הדרכה מהמדריך - מודול הקוד של תרחיש הקליטה "ב200 - תיעוד הדרכה (הוק הטופס)". כבוי עד מאשר יהב.
// קלט מההוק (GET/POST): t (קוד המדריך = המפתח בכתובת הטופס), action ("students" = רשימת התלמידים לטופס; ריק = שמירת תיעוד),
//   student (מזהה תלמיד קיים או "new:<שם>" לתלמיד חדש), ts (YYYY-MM-DDTHH:mm מהטופס, ריק = עכשיו), lesson_no, topics (מערך/מחרוזת),
//   topic_other, tasks, notes, flag ("1" = צריך תשומת לב), engagement (1-5).
// קלט מהתרחיש: trainers (שורות "code¦name¦email¦active" - SearchRecord מאגר המדריכים לפי הקוד), students (שורות "key¦name¦trainer¦lessons_count¦last_lesson_at¦active"), site.
// פלט: mode ("students" | "saved" | "error"), ok ("1"/"0"), error, json (רשימת התלמידים לטופס), html (תשובת ההוק),
//   lesson_id, ts, trainer, trainer_name, student_id, student_name, lesson_no, topics_txt, tasks, notes, flag ("1"/"0"), flag_he ("כן"/""), engagement,
//   lessons_count (החדש לתלמיד), alert_subject, alert_html (רק כשיש דגל).
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const lines = s => String(s || "").split("\n").filter(l => l.trim() !== "");
const SEP = "¦";
const nowIL = new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 16);   // YYYY-MM-DD HH:mm
const TOPICS = {
  t1: "היכרות והגדרת יעדים", t2: "חשבון המודעות והתיק העסקי", t3: "בחירת הקהל והמסר", t4: "הקמת קמפיין לידים",
  t5: "הקריאייטיב - באנר וסרטון", t6: "מעקב אחרי הלידים", t7: "שיחת המכירה", t8: "אופטימיזציה ותקציב", t9: "שאלות ותרגול"
};
const page = (title, body, color) => "<!doctype html><html dir='rtl' lang='he'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><meta name='robots' content='noindex'><title>" + esc(title) + "</title></head><body style='margin:0;background:#f4f6f8;font-family:Arial,Helvetica,sans-serif;color:#1d2530'><div style='max-width:560px;margin:24px auto;background:#fff;border-radius:14px;padding:28px 24px;box-shadow:0 2px 12px rgba(0,0,0,.06);border-top:6px solid " + color + "'><h1 style='margin:0 0 14px;font-size:22px'>" + esc(title) + "</h1>" + body + "</div></body></html>";
const base = { mode: "error", ok: "0", error: "", json: "", html: "", lesson_id: "", ts: nowIL, trainer: "", trainer_name: "", student_id: "", student_name: "", lesson_no: 0, topics_txt: "", tasks: "", notes: "", flag: "0", flag_he: "", engagement: 0, lessons_count: 0, alert_subject: "", alert_html: "" };
const fail = error => Object.assign({}, base, { error, html: page("לא נשמר", "<p style='font-size:16px;line-height:1.7'>" + esc(error) + "</p><p><a href='javascript:history.back()'>חזרה לטופס</a></p>", "#c0392b"), json: JSON.stringify({ ok: 0, error }) });
const t = String(input.t || "").trim().toLowerCase();
if (!/^[a-z0-9]{4,20}$/.test(t)) return fail("הקישור חסר או לא תקין. לפתוח את הטופס מהקישור האישי ששמור אצלך.");
const trainer = lines(input.trainers).map(l => l.split(SEP)).find(a => (a[0] || "").trim().toLowerCase() === t && /^(true|1|yes)$/i.test((a[3] || "").trim()));
if (!trainer) return fail("הקישור לא מוכר או שהמדריך לא פעיל. לפנות ליהב.");
const trainerName = (trainer[1] || "").trim() || t;
const students = lines(input.students).map(l => { const a = l.split(SEP).map(x => (x || "").trim()); return { id: a[0], name: a[1], trainer: a[2], count: parseInt(a[3], 10) || 0, last: a[4] || "", active: !/^(false|0|no)$/i.test(a[5] || "true") }; }).filter(s => s.id && s.name && s.active);
if (String(input.action || "") === "students") {
  return Object.assign({}, base, { mode: "students", ok: "1", trainer: t, trainer_name: trainerName,
    json: JSON.stringify({ ok: 1, trainer: trainerName, now: nowIL.replace(" ", "T"), students: students.map(s => ({ id: s.id, name: s.name, next: s.count + 1, last: s.last })), topics: TOPICS }) });
}
// שמירת תיעוד
let studentId = String(input.student || "").trim(), studentName = "", prevCount = 0;
if (studentId.startsWith("new:")) {
  studentName = studentId.slice(4).trim().slice(0, 60);
  if (studentName.length < 2) return fail("חסר שם התלמיד החדש.");
  studentId = "s" + Date.now().toString(36);
} else {
  const s = students.find(x => x.id === studentId);
  if (!s) return fail("לא נבחר תלמיד מהרשימה.");
  studentName = s.name; prevCount = s.count;
}
let ts = String(input.ts || "").trim().replace("T", " ").slice(0, 16);
if (!/^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$/.test(ts)) ts = nowIL;
if (ts > nowIL) ts = nowIL;
let lessonNo = parseInt(input.lesson_no, 10); if (!lessonNo || lessonNo < 1 || lessonNo > 200) lessonNo = prevCount + 1;
let topicsRaw = input.topics; if (Array.isArray(topicsRaw)) topicsRaw = topicsRaw.join(",");
const topics = String(topicsRaw || "").split(",").map(s => s.trim()).filter(k => TOPICS[k]).map(k => TOPICS[k]);
const other = String(input.topic_other || "").trim().slice(0, 200); if (other) topics.push(other);
const topics_txt = topics.join("; ");
const tasks = String(input.tasks || "").trim().slice(0, 500), notes = String(input.notes || "").trim().slice(0, 1000);
if (!topics_txt && !notes) return fail("לסמן לפחות נושא אחד או לכתוב הערה.");
const flag = /^(1|on|true|yes)$/i.test(String(input.flag || "")) ? "1" : "0";
let engagement = parseInt(input.engagement, 10); if (!engagement || engagement < 1 || engagement > 5) engagement = 0;
const lesson_id = "l" + Date.now().toString(36) + Math.random().toString(36).slice(2, 5);
const rows = [["תלמיד", studentName], ["הדרכה מספר", lessonNo], ["זמן", ts], ["מה עבר", topics_txt || "-"], ["משימות להמשך", tasks || "-"], ["הערות", notes || "-"], ["מעורבות", engagement ? engagement + "/5" : "-"], ["צריך תשומת לב", flag === "1" ? "כן" : "לא"]];
const table = "<table style='width:100%;border-collapse:collapse;font-size:15px'>" + rows.map(r => "<tr><td style='padding:6px 0;color:#6b7280;width:38%;vertical-align:top'>" + esc(r[0]) + "</td><td style='padding:6px 0'>" + esc(r[1]) + "</td></tr>").join("") + "</table>";
const html = page("נשמר, תודה " + trainerName, "<p style='font-size:15px;color:#6b7280;margin:0 0 12px'>התיעוד נכנס לגיליון ולרשימת שיחות השירות של מחר.</p>" + table + "<p style='margin-top:18px'><a href='javascript:history.back()' style='display:inline-block;background:#1a6fd6;color:#fff;text-decoration:none;padding:12px 18px;border-radius:10px;font-size:16px'>תיעוד נוסף</a></p>", "#1a6fd6");
const alert_subject = flag === "1" ? "ב200: דגל מהמדריך - " + studentName + " (הדרכה " + lessonNo + ", " + trainerName + ")" : "";
const alert_html = flag === "1" ? "<div dir='rtl' style='font-family:Arial,sans-serif;font-size:15px;line-height:1.8'><b>" + esc(trainerName) + " סימן/ה 'צריך תשומת לב'</b> אחרי ההדרכה של <b>" + esc(studentName) + "</b> (" + ts + ").<br>" + table + "<p style='color:#6b7280;font-size:13px'>שיחת השירות תופיע ברשימת הבוקר; אם צריך לטפל היום - לפי ההערה.</p></div>" : "";
return Object.assign({}, base, { mode: "saved", ok: "1", html, lesson_id, ts, trainer: t, trainer_name: trainerName, student_id: studentId, student_name: studentName, lesson_no: lessonNo, topics_txt, tasks, notes, flag, flag_he: flag === "1" ? "כן" : "", engagement, lessons_count: Math.max(prevCount + 1, lessonNo), alert_subject, alert_html });
