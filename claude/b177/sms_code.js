// ב177-2: מסרון אחד לליד חדש דרך Micropay (scheduleSms), תוך כ-2 דקות מהטופס.
// קלט: token (מודול הטוקן - יהב מזין), phone, name, lid, blocked (לשונית "הסרות", שורה לטלפון), sender, template (עם [שם] ו-[קישור]), base (כתובת הקישור הקצר, בלי https:// כדי לחסוך תווים).
// 27.12: בלי תחילית "פרסומת:" - החלטת יהב ובן. דרך ההסרה ("השב הסר") נשארת חובה.
// פלט: ok ("1"/"0"), reason, body (JSON ל-Micropay), msg, segments, link, phone (מנורמל).
const PLACEHOLDER = "PASTE_MICROPAY_TOKEN_HERE";
const norm = p => { let d = String(p || "").replace(/\D/g, ""); if (d.startsWith("972")) d = "0" + d.slice(3); if (/^5\d{8}$/.test(d)) d = "0" + d; return /^05\d{8}$/.test(d) ? d : ""; };
const fail = reason => ({ ok: "0", reason, body: "", msg: "", segments: 0, link: "", phone: "", trimmed: "" });
const phone = norm(input.phone);
if (!phone) return fail("טלפון לא תקין");
const blocked = new Set(); for (const l of String(input.blocked || "").split("\n")) { const n = norm(l.split("¦")[0]); if (n) blocked.add(n); }
if (blocked.has(phone)) return fail("בלשונית ההסרות");
const token = String(input.token || "").trim();
const from = String(input.sender || "").trim();
const lid = String(input.lid || "").replace(/[^a-f0-9]/g, "").slice(0, 24);
if (lid.length !== 24) return fail("אין lid");
const link = String(input.base || "funnel.digitalonline.co.il/s/?") + lid;
const first = String(input.name || "").trim().split(/\s+/)[0] || "";
let msg = String(input.template || "").replace("[שם]", first ? first : "").replace(", ,", ",").replace("היי ,", "היי,").replace("[קישור]", link).replace(/\s+/g, " ").trim();
if (!/הסר/.test(msg)) msg += " להסרה השב הסר";
// עד 2 הודעות (134 תווים ב-UCS-2): קודם בלי האימוג'י, ואם עדיין ארוך - בלי השם.
const build = (nm, emoji) => { let m = String(input.template || "").replace("[שם]", nm).replace("[קישור]", link); if (!emoji) m = m.replace(/\s?[\u{1F300}-\u{1FAFF}\u2600-\u27BF]\uFE0F?/gu, ""); return m.replace("היי ,", "היי,").replace(/\s+/g, " ").trim(); };
let trimmed = "";
if (msg.length > 134) { msg = build(first, false); trimmed = "בלי אימוג'י"; }
if (msg.length > 134) { msg = build("", false); trimmed = "בלי אימוג'י ובלי שם"; }
const segments = msg.length <= 70 ? 1 : Math.ceil(msg.length / 67);
if (!token || token === PLACEHOLDER) return { ...fail("אין טוקן Micropay במודול הטוקן"), msg, segments, link, phone };
if (!/^[A-Za-z0-9]{2,11}$/.test(from)) return { ...fail("שולח לא תקין (מספר מאושר או 2-11 תווים באנגלית)"), msg, segments, link, phone };
const now = new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 16);
const body = JSON.stringify({ token, from, msg, list: phone, desc: "b177 lead " + now });
return { ok: "1", reason: "", body, msg, segments, link, phone, trimmed };
