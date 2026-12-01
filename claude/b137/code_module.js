// ב137: בוחר עד daily_limit לידים שעוד לא נשלחו ולא בהסרות, ובונה בקשה אחת ל-Micropay (scheduleSms) ועדכון אחד לגיליון.
// הפלט: ok ("1"/"0"), reason, count, body (JSON ל-Micropay), batchBody (JSON ל-values:batchUpdate עם __TASK__ במקום קוד הקמפיין).
const PLACEHOLDER = "PASTE_MICROPAY_TOKEN_HERE";
const lines = s => String(s || "").split("\n").filter(l => l.trim() !== "");
const settings = {};
for (const l of lines(input.settings)) { const i = l.indexOf("|"); if (i < 0) continue; settings[l.slice(0, i).trim()] = l.slice(i + 1).trim(); }
const norm = p => { let d = String(p || "").replace(/\D/g, ""); if (d.startsWith("972")) d = "0" + d.slice(3); return /^05\d{8}$/.test(d) ? d : ""; };
const fail = reason => ({ ok: "0", reason, count: 0, invalid: 0, dups: 0, body: "", batchBody: "", from: "", msg: "", segments: 0 });
const token = String(input.token || "").trim();
if (!token || token === PLACEHOLDER) return fail("אין טוקן Micropay במודול 1");
if (settings.enabled !== "1") return fail("enabled בגיליון הגדרות אינו 1");
const limit = parseInt(settings.daily_limit || "0", 10);
if (!limit || limit < 1) return fail("daily_limit הוא 0 או ריק");
const from = settings.sender || ""; let msg = settings.message || ""; const link = settings.link || "";
if (!from) return fail("אין שם שולח (sender)");
if (!msg) return fail("אין נוסח (message)");
if (msg.includes("{link}")) { if (!link) return fail("יש {link} בנוסח אבל link ריק"); msg = msg.split("{link}").join(link); }
const blocked = new Set(); for (const l of lines(input.blocked)) { const n = norm(l); if (n) blocked.add(n); }
const sentPhones = new Set(), candidates = [], invalid = [];
for (const l of lines(input.leads)) {
  const a = l.split("|"); const row = parseInt(a[0], 10); if (!row || row === 1) continue;
  const phone = norm(a[1]); const sent = (a[2] || "").trim(); const status = (a[3] || "").trim();
  if (!phone) { if (!status) invalid.push(row); continue; }
  if (sent || /נשלח/.test(status)) { sentPhones.add(phone); continue; }
  if (/הסר|חסום|כפול/.test(status)) { if (/הסר|חסום/.test(status)) blocked.add(phone); continue; }
  candidates.push({ row, phone });
}
const seen = new Set(), pick = [], dups = [];
for (const c of candidates) {
  if (blocked.has(c.phone)) continue;
  if (sentPhones.has(c.phone) || seen.has(c.phone)) { dups.push(c.row); continue; }
  if (pick.length >= limit) break;
  seen.add(c.phone); pick.push(c);
}
if (!pick.length) return fail("אין שורות חדשות לשליחה");
const now = new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 16);
const body = JSON.stringify({ token, from, msg, list: pick.map(p => p.phone).join(","), desc: "b137 old leads " + now.slice(0, 10) });
const data = pick.map(p => ({ range: "'לידים'!F" + p.row + ":G" + p.row, values: [[now, "נשלח (קמפיין __TASK__)"]] }))
  .concat(invalid.map(r => ({ range: "'לידים'!G" + r, values: [["טלפון לא תקין"]] })))
  .concat(dups.map(r => ({ range: "'לידים'!G" + r, values: [["כפול (נשלח בשורה אחרת)"]] })));
return { ok: "1", reason: "", count: pick.length, invalid: invalid.length, dups: dups.length, body, batchBody: JSON.stringify({ valueInputOption: "RAW", data }), from, msg, segments: msg.length <= 70 ? 1 : Math.ceil(msg.length / 67) };
