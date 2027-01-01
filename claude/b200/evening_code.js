// ב200 (01.01): תזכורת 20:00 למדריך שלא תיעד היום - מודול הקוד של "ב200 - תזכורת 20:00 למדריך שלא תיעד". כבוי עד מאשר יהב.
// קלט: trainers = שורות "code¦name¦email¦phone¦active" (מאגר המדריכים), lessons_today = שורות "trainer¦ts" (מאגר ההדרכות, ts מתחיל בתאריך של היום),
//       students = שורות "trainer¦active" (מאגר התלמידים - מדריך בלי תלמיד פעיל לא מקבל תזכורת), form_url (כתובת הטופס בלי הפרמטר), micropay_token, sender.
// פלט: count, emails (מופרדים בפסיק, לאיטרטור), names, summary_html, summary_subject, sms_body (JSON ל-Micropay scheduleSms; ריק אם אין טוקן או טלפונים), sms_ok ("1"/"0").
const SEP = "¦";
const lines = s => String(s || "").split("\n").filter(l => l.trim() !== "");
const esc = s => String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const norm = p => { let d = String(p || "").replace(/\D/g, ""); if (d.startsWith("972")) d = "0" + d.slice(3); return /^05\d{8}$/.test(d) ? d : ""; };
const today = new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 10);
const logged = new Set(lines(input.lessons_today).map(l => (l.split(SEP)[0] || "").trim().toLowerCase()).filter(Boolean));
const withStudents = new Set(lines(input.students).map(l => l.split(SEP)).filter(a => !/^(false|0)$/i.test((a[1] || "true").trim())).map(a => (a[0] || "").trim().toLowerCase()));
const missing = [];
for (const l of lines(input.trainers)) {
  const [code, name, email, phone, active] = l.split(SEP).map(x => (x || "").trim());
  if (!code || /^(false|0)$/i.test(active || "true")) continue;
  const c = code.toLowerCase();
  if (logged.has(c) || !withStudents.has(c)) continue;
  missing.push({ code: c, name: name || c, email: /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) ? email.toLowerCase() : "", phone: norm(phone) });
}
const FORM = String(input.form_url || "").replace(/\?.*$/, "");
const token = String(input.micropay_token || "").trim(), sender = String(input.sender || "DigitalOnl").trim();
const phones = missing.map(m => m.phone).filter(Boolean);
const msg = "היי, עוד לא נכנס היום תיעוד הדרכה. אם העברת הדרכה - דקה בטופס: " + FORM + " (הקישור האישי שלך). תודה, דיגיטל אונליין";
const sms_ok = token && !/^PASTE/.test(token) && phones.length ? "1" : "0";
const sms_body = sms_ok === "1" ? JSON.stringify({ token, from: sender, msg, list: phones.join(","), desc: "b200 trainer reminder " + today }) : "";
const summary_html = missing.length ? "<div dir='rtl' style='font-family:Arial,sans-serif;font-size:15px;line-height:1.8'><b>" + missing.length + " מדריכים בלי תיעוד היום (" + today.slice(8, 10) + "." + today.slice(5, 7) + "):</b><ul>" + missing.map(m => "<li>" + esc(m.name) + (m.email ? " - נשלחה תזכורת במייל" : " - אין מייל") + (m.phone ? (sms_ok === "1" ? ", ומסרון" : ", מסרון לא נשלח (אין טוקן)") : "") + "</li>").join("") + "</ul><p style='color:#6b7280;font-size:13px'>מדריך בלי תלמיד פעיל לא נספר. ב200.</p></div>" : "";
return { count: missing.length, emails: missing.map(m => m.email).filter(Boolean).join(","), names: missing.map(m => m.name).join(", "), summary_html, summary_subject: missing.length ? "ב200: " + missing.length + " מדריכים בלי תיעוד היום" : "", sms_body, sms_ok, reminder_text: "היי, עוד לא נכנס היום תיעוד הדרכה. אם העברת הדרכה היום - דקה בטופס מהקישור האישי שלך. תודה!" };
