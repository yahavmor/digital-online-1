// ב196 (31.12): בדיקת הזמן הקצוב לשיחה ראשונה - מודול הקוד של התרחיש "ב196 - תזכורת שעתיים" (כל 30 דק', 08:00-21:00).
// קלט: leads = שורות "key¦phone¦name¦marketer¦assigned_to¦assigned_at¦call_outcome¦first_seen¦page" (TextAggregator על SearchRecord 148094: assigned_to קיים, call_outcome לא קיים),
//       sla_minutes (ברירת מחדל 120), run_minutes (מרווח הריצה, 30), outcome_hook (הוק 9502566), day_from/day_to ("08:00"/"21:00").
// הזמן הקצוב נספר רק בתוך שעות העבודה: שיוך ב-20:30 → היעד 09:30 למחרת. תזכורת יוצאת פעם אחת - בריצה הראשונה אחרי היעד (היעד בתוך חלון הריצה האחרונה).
// פלט: count, html, subject, due (רשימת מפתחות), overdue_total (כל מי שעבר את היעד, גם אם כבר הוזכר).
const SEP = "¦";
const lines = s => String(s || "").split("\n").filter(l => l.trim() !== "");
const esc = s => String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const norm = p => { let d = String(p || "").replace(/\D/g, ""); if (d.startsWith("972")) d = "0" + d.slice(3); if (/^5\d{8}$/.test(d)) d = "0" + d; return d; };
const SLA = Number(input.sla_minutes) || 120, RUN = Number(input.run_minutes) || 30;
const [fh, fm] = String(input.day_from || "08:00").split(":").map(Number), [th, tm] = String(input.day_to || "21:00").split(":").map(Number);
const HOOK = String(input.outcome_hook || "").trim();
const nowIL = input.now_il ? String(input.now_il) : new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 19);
const T = s => Date.parse(String(s).trim().replace(" ", "T") + "Z");   // זמן "מקומי" כ-UTC - כל החישוב באותו ציר
const now = T(nowIL);
const dayStart = t => { const d = new Date(t); d.setUTCHours(fh, fm, 0, 0); return d.getTime(); };
const dayEnd = t => { const d = new Date(t); d.setUTCHours(th, tm, 0, 0); return d.getTime(); };
// מוסיף דקות עבודה: מדלג על 21:00→08:00
const addWork = (start, mins) => {
  let t = start; let left = mins * 60000;
  if (t < dayStart(t)) t = dayStart(t);
  if (t >= dayEnd(t)) t = dayStart(t + 86400000);
  while (left > 0) { const room = dayEnd(t) - t; if (left <= room) return t + left; left -= room; t = dayStart(t + 86400000); }
  return t;
};
const due = [], overdue = [];
for (const l of lines(input.leads)) {
  const [key, phone, name, marketer, assignedTo, assignedAt, outcome, firstSeen, page] = l.split(SEP).map(x => (x || "").trim());
  if (!assignedAt || outcome) continue;
  if (/בדיקה|test/i.test(name)) continue;
  const a = T(assignedAt); if (isNaN(a)) continue;
  const deadline = addWork(a, SLA);
  if (deadline > now) continue;
  const L = { key, phone, name, marketer, assignedTo, assignedAt, deadline, waited: Math.round((now - a) / 60000) };
  overdue.push(L);
  if (deadline > now - RUN * 60000) due.push(L);   // עבר את היעד בחלון הריצה הזו - תזכורת אחת
}
const fmt = t => { const d = new Date(t); const p = n => String(n).padStart(2, "0"); return p(d.getUTCDate()) + "." + p(d.getUTCMonth() + 1) + " " + p(d.getUTCHours()) + ":" + p(d.getUTCMinutes()); };
const OUT = [["talked", "דיברתי"], ["no_answer", "לא ענה"], ["callback", "חזור אליי"], ["closed", "נסגר"], ["not_relevant", "לא רלוונטי"]];
const links = L => { const p = norm(L.phone); if (!HOOK || !p) return ""; return OUT.map(([o, t]) => "<a href='" + HOOK + "?phone=" + p + "&outcome=" + o + "&rep=" + encodeURIComponent(L.assignedTo || "ben") + "&k=b193&stage=1' style='display:inline-block;margin:2px;padding:4px 8px;border:1px solid #cbd5e1;border-radius:6px;color:#1e3a8a;text-decoration:none;font-size:13px'>" + t + "</a>").join(""); };
const rows = due.map(L => "<li style='margin:0 0 10px'><b>" + esc(L.name || "ללא שם") + "</b> · <span dir='ltr'>" + esc(L.phone) + "</span>" + (L.marketer ? " · משווק: " + esc(L.marketer) : "") + "<br><span style='color:#6b7280;font-size:13px'>נכנס " + esc(L.assignedAt.slice(5, 16)) + ", היעד היה " + fmt(L.deadline) + " (ממתין " + L.waited + " דק')</span><br>" + links(L) + "</li>").join("");
const html = due.length ? "<div dir='rtl' style='font-family:Arial,sans-serif;max-width:640px;margin:auto'><h2 style='color:#b45309;margin:0 0 8px'>⏰ " + due.length + (due.length === 1 ? " ליד עבר" : " לידים עברו") + " את השעתיים בלי שיחה</h2><p style='margin:0 0 12px;font-size:14px'>הזמן הקצוב לשיחה ראשונה הוא " + SLA + " דקות בתוך שעות העבודה (" + String(input.day_from || "08:00") + "-" + String(input.day_to || "21:00") + "). אחרי השיחה - לחיצה אחת על התוצאה.</p><ul style='padding-right:18px;margin:0'>" + rows + "</ul>" + (overdue.length > due.length ? "<p style='font-size:13px;color:#6b7280'>עוד " + (overdue.length - due.length) + " ממתינים מתזכורות קודמות.</p>" : "") + "<p style='font-size:12px;color:#999'>ב196 - תזכורת אוטומטית. הפרטים האישיים רק במייל הזה.</p></div>" : "";
const subject = due.length ? "⏰ " + due.length + " לידים בלי שיחה אחרי שעתיים - " + fmt(now) : "";
return { count: due.length, overdue_total: overdue.length, html, subject, due: due.map(L => L.key).join(",") };
