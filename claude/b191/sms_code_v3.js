// ב177-2 / ב191: מסרון אחד לליד חדש דרך Micropay (scheduleSms), תוך כ-2 דקות מהטופס.
// קלט: token (מודול הטוקן - יהב מזין), phone, name, lid, blocked (לשונית "הסרות"), sender (מספר מאושר במיקרופיי),
//   template (נוסח ברירת המחדל), template_a / template_b (נוסח לפי גרסת המסע, ב191), variant ("מסע-א" / "מסע-ב" / ריק),
//   base (כתובת הקישור הקצר), ubase (כתובת דף ההסרה /u/?),
//   hours_gate ("yes" = לכבד שעות שליחה; "no" = לשלוח מיד כמו היום), window ("08:00-21:00"), eve_end ("14:00" - שישי וערב חג),
//   holidays (תאריכים YYYY-MM-DD מופרדים בפסיק: חגים שאין בהם שליחה; היום שלפני כל אחד מהם נסגר כמו שישי), test_now (לבדיקות בלבד: "YYYY-MM-DD HH:mm").
// ב191 (30.12): קישור הסרה שלנו ([קישור הסרה] = ubase + קוד בן 8 תווים), נוסח לפי התג מסע-א/מסע-ב, ושעות שליחה:
//   מחוץ לחלון הקוד לא בונה שליחה אלא מחזיר ok="2" עם send_at (08:00 ביום הפתוח הבא, לא שבת/חג); התרחיש רושם sms_pending,
//   ותרחיש יומי ב-08:05 מפעיל מחדש את ההוק לרשומות עם sms_pending בלי sms_sent.
// פלט: ok ("1"/"0"/"2"), reason, body (JSON ל-Micropay), msg, segments, link, ulink, ucode, phone (מנורמל), variant_used, send_at.
const PLACEHOLDER = "PASTE_MICROPAY_TOKEN_HERE";
const norm = p => { let d = String(p || "").replace(/\D/g, ""); if (d.startsWith("972")) d = "0" + d.slice(3); if (/^5\d{8}$/.test(d)) d = "0" + d; return /^05\d{8}$/.test(d) ? d : ""; };
const fail = reason => ({ ok: "0", reason, body: "", msg: "", segments: 0, link: "", ulink: "", ucode: "", phone: "", trimmed: "", variant_used: "", send_at: "" });
const phone = norm(input.phone);
if (!phone) return fail("טלפון לא תקין");
const blocked = new Set(); for (const l of String(input.blocked || "").split("\n")) { const n = norm(l.split("¦")[0]); if (n) blocked.add(n); }
if (blocked.has(phone)) return fail("בלשונית ההסרות");
const token = String(input.token || "").trim();
const from = String(input.sender || "").trim();
const lid = String(input.lid || "").replace(/[^a-f0-9]/g, "").slice(0, 24);
if (lid.length !== 24) return fail("אין lid");
const link = String(input.base || "funnel.digitalonline.co.il/s/?") + lid;
const ALPH = "abcdefghijkmnpqrstuvwxyz23456789";
let ucode = ""; for (let i = 0; i < 8; i++) ucode += ALPH[Math.floor(Math.random() * ALPH.length)];
const ulink = String(input.ubase || "funnel.digitalonline.co.il/u/?") + ucode;
const first = String(input.name || "").trim().split(/\s+/)[0] || "";
// נוסח לפי גרסת המסע (ב191). בלי תג (המתג כבוי) - נוסח ברירת המחדל.
const variant = String(input.variant || "").trim();
let template = String(input.template || ""), variantUsed = "";
if (variant === "מסע-א" && String(input.template_a || "").trim()) { template = String(input.template_a); variantUsed = variant; }
else if (variant === "מסע-ב" && String(input.template_b || "").trim()) { template = String(input.template_b); variantUsed = variant; }
const build = (nm, emoji) => { let m = template.replace("[שם]", nm).replace("[קישור הסרה]", ulink).replace("[קישור]", link); if (!emoji) m = m.replace(/\s?[\u{1F300}-\u{1FAFF}\u2600-\u27BF]\uFE0F?/gu, ""); return m.replace(", ,", ",").replace("היי ,", "היי,").replace(/\s+/g, " ").trim(); };
let msg = build(first, true);
if (!/הסר/.test(msg)) msg += " להסרה: " + ulink;
// עד 2 הודעות (134 תווים ב-UCS-2): קודם בלי האימוג'י, ואם עדיין ארוך - בלי השם.
let trimmed = "";
if (msg.length > 134) { msg = build(first, false); trimmed = "בלי אימוג'י"; }
if (msg.length > 134) { msg = build("", false); trimmed = "בלי אימוג'י ובלי שם"; }
const segments = msg.length <= 70 ? 1 : Math.ceil(msg.length / 67);
// שעות שליחה (ב191): 08:00-21:00; שישי וערב חג עד 14:00; שבת וחג - סגור. מחוץ לחלון -> ok "2" ו-send_at.
let sendAt = "";
if (String(input.hours_gate || "no").trim().toLowerCase() === "yes") {
  const nowIL = String(input.test_now || "").trim() || new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 16);
  const [today, hhmm] = nowIL.split(" ");
  const hols = new Set(String(input.holidays || "").split(/[,\s]+/).filter(Boolean));
  const [winStart, winEnd] = String(input.window || "08:00-21:00").split("-");
  const eveEnd = String(input.eve_end || "14:00");
  const addDays = (ymd, n) => new Date(Date.parse(ymd + "T12:00:00Z") + n * 86400000).toISOString().slice(0, 10);
  const dow = ymd => new Date(ymd + "T12:00:00Z").getUTCDay(); // 0 = ראשון, 5 = שישי, 6 = שבת
  const closedDay = ymd => dow(ymd) === 6 || hols.has(ymd);
  const shortDay = ymd => dow(ymd) === 5 || hols.has(addDays(ymd, 1));
  const endOf = ymd => shortDay(ymd) ? eveEnd : winEnd;
  const openNow = !closedDay(today) && hhmm >= winStart && hhmm < endOf(today);
  if (!openNow) {
    let d = (hhmm < winStart && !closedDay(today)) ? today : addDays(today, 1);
    for (let i = 0; i < 10 && closedDay(d); i++) d = addDays(d, 1);
    sendAt = d + " " + winStart;
    return { ok: "2", reason: "מחוץ לשעות השליחה", body: "", msg, segments, link, ulink, ucode, phone, trimmed, variant_used: variantUsed, send_at: sendAt };
  }
}
if (!token || token === PLACEHOLDER) return { ...fail("אין טוקן Micropay במודול הטוקן"), msg, segments, link, ulink, ucode, phone };
if (!/^[A-Za-z0-9]{2,11}$/.test(from)) return { ...fail("שולח לא תקין (מספר מאושר או 2-11 תווים באנגלית)"), msg, segments, link, ulink, ucode, phone };
const now = new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 16);
const body = JSON.stringify({ token, from, msg, list: phone, desc: "b177 lead " + now + (variantUsed ? " " + variantUsed : "") });
return { ok: "1", reason: "", body, msg, segments, link, ulink, ucode, phone, trimmed, variant_used: variantUsed, send_at: "" };
