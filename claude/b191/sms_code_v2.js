// ב177-2: מסרון אחד לליד חדש דרך Micropay (scheduleSms), תוך כ-2 דקות מהטופס.
// קלט: token (מודול הטוקן - יהב מזין), phone, name, lid, blocked (לשונית "הסרות", שורה לטלפון), sender (מספר מאושר במיקרופיי), template (עם [שם], [קישור] ו-[קישור הסרה]), base (כתובת הקישור הקצר, בלי https:// כדי לחסוך תווים), ubase (כתובת דף ההסרה /u/?).
// ב191 (30.12, מאשר יהב דרך ראשי): קישור הסרה שלנו במקום "להסרה השב הסר" - [קישור הסרה] = ubase + קוד בן 8 תווים (אותיות קטנות וספרות, בלי l/o/0/1).
//   הקוד נשמר במאגר קודי ההסרה (מודול אחרי השליחה: key=ucode, phone, lid) ודף /u/ שולח אותו להוק ההסרה, שרושם את הטלפון בלשונית "הסרות" (אותה לשונית שנבדקת כאן לפני כל שליחה).
//   הנוסח (ראשי 12:45): "פרסומת: הסרטון שלך לפני השיחה: [קישור] להסרה: [קישור הסרה]" = 131 תווים עם שני הקישורים (עד 134 = 2 הודעות).
// פלט: ok ("1"/"0"), reason, body (JSON ל-Micropay), msg, segments, link, ulink, ucode, phone (מנורמל).
const PLACEHOLDER = "PASTE_MICROPAY_TOKEN_HERE";
const norm = p => { let d = String(p || "").replace(/\D/g, ""); if (d.startsWith("972")) d = "0" + d.slice(3); if (/^5\d{8}$/.test(d)) d = "0" + d; return /^05\d{8}$/.test(d) ? d : ""; };
const fail = reason => ({ ok: "0", reason, body: "", msg: "", segments: 0, link: "", ulink: "", ucode: "", phone: "", trimmed: "" });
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
const build = (nm, emoji) => { let m = String(input.template || "").replace("[שם]", nm).replace("[קישור הסרה]", ulink).replace("[קישור]", link); if (!emoji) m = m.replace(/\s?[\u{1F300}-\u{1FAFF}\u2600-\u27BF]\uFE0F?/gu, ""); return m.replace(", ,", ",").replace("היי ,", "היי,").replace(/\s+/g, " ").trim(); };
let msg = build(first, true);
if (!/הסר/.test(msg)) msg += " להסרה: " + ulink;
// עד 2 הודעות (134 תווים ב-UCS-2): קודם בלי האימוג'י, ואם עדיין ארוך - בלי השם.
let trimmed = "";
if (msg.length > 134) { msg = build(first, false); trimmed = "בלי אימוג'י"; }
if (msg.length > 134) { msg = build("", false); trimmed = "בלי אימוג'י ובלי שם"; }
const segments = msg.length <= 70 ? 1 : Math.ceil(msg.length / 67);
if (!token || token === PLACEHOLDER) return { ...fail("אין טוקן Micropay במודול הטוקן"), msg, segments, link, ulink, ucode, phone };
if (!/^[A-Za-z0-9]{2,11}$/.test(from)) return { ...fail("שולח לא תקין (מספר מאושר או 2-11 תווים באנגלית)"), msg, segments, link, ulink, ucode, phone };
const now = new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 16);
const body = JSON.stringify({ token, from, msg, list: phone, desc: "b177 lead " + now });
return { ok: "1", reason: "", body, msg, segments, link, ulink, ucode, phone, trimmed };
