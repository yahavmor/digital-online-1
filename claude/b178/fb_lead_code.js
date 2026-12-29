// ב178: ליד מטופס פייסבוק -> אותו מבנה שהדף שולח להוק הקליטה של 6589166.
// קלט: phone, name, email (ישירים, אופציונלי), field_data (מערך [{name, values[]}] או [{name, value}] - mappable_field_data מהטריגר של Make), form_name, campaign_name, adset_name, ad_name,
//       lead_id, created_time, codes (קודי המשווקים מופרדים בפסיק, מ-marketers.json), default_code (ברירת מחדל: ben).
// קלט נוסף (27.12, עיצוב חדש): page_id, page_name (הדף שממנו הגיע הליד), pages (מיפוי 'מזהה_דף:קוד' מופרד בפסיקים) - זיהוי המשווק לפי הדף קודם, קוד בשם הטופס/הקמפיין רק כגיבוי.
// קלט נוסף: lm_key (מפתח טופס ליד מנג'ר, כמו בדף), test ("1" = ליד בדיקה: בליד מנג'ר השם "בדיקה - לא לחזור").
// קלט נוסף (27.12, הסכמה): disclaimers = custom_disclaimer_responses מהטריגר ([{checkbox_key, is_checked}]) - תיבת ההסכמה של הטופס. בלי תיבה מסומנת: consent=0 - הליד הולך לליד מנג'ר ולרשימת השיחות (148094 עם page facebook_form) בלי מייל ומסרון; עם תיבה מסומנת: המסלול המלא (page landing_option2).
// קלט נוסף (28.12, מ96/יוסף): forms = מיפוי 'מזהה_טופס:קוד' מופרד בפסיקים - זיהוי המשווק לפי הטופס קודם לדף (משווק שמריץ טופס משלו מהדף של בן); consent_forms = מזהי טפסים שבהם תיבת ההסכמה חובה (consent=1 תמיד, גם אם הטריגר לא מחזיר את התיבות).
// ב182 (28.12): consent_src (מקור ההסכמה: fb_form:<מפתח התיבה> / :consent_forms / :force) ו-consent_ts (זמן הליד) בגוף להוק הקליטה - לתיעוד ההסכמה ברשומה (דורש מיפוי ב-6589166 מודול 2).
// פלט: ok ("1"/"0"), reason, consent ("1"/"0"), consent_keys, phone (05XXXXXXXX), name, email, marketer, matched_on, supplier, body (JSON להוק הקליטה), lm_body (JSON להוק ליד מנג'ר, כמו הדף - ב171).
const norm = p => { let d = String(p || "").replace(/\D/g, ""); if (d.startsWith("972")) d = "0" + d.slice(3); if (/^5\d{8}$/.test(d)) d = "0" + d; return /^05\d{8}$/.test(d) ? d : ""; };
let fields = [];
try { const raw = input.field_data; fields = Array.isArray(raw) ? raw : JSON.parse(String(raw || "[]")); } catch (e) { fields = []; }
const get = (...keys) => { for (const k of keys) { const f = fields.find(x => String(x.name || "").toLowerCase() === k); if (f) { const v = Array.isArray(f.values) ? f.values[0] : (f.values !== undefined ? f.values : f.value); if (v) return String(v).trim(); } } return ""; };
// עדיפות לשדות ישירים (phone/name/email ממופים מהטריגר), ואחריהם field_data.
const rawPhone = String(input.phone || "").trim() || get("phone_number", "phone", "phone number", "טלפון", "מספר_טלפון");
const email = (String(input.email || "").trim() || get("email", "אימייל", "מייל")).toLowerCase();
let name = String(input.name || "").trim() || get("full_name", "name", "שם_מלא", "שם");
if (!name) name = [get("first_name", "first name"), get("last_name", "last name")].filter(Boolean).join(" "); // 27.12: בטופס של גל המפתחות הם "first name" ו-"phone" (עם רווח)
const phone = norm(rawPhone);
// זיהוי משווק: מחפשים קוד ידוע (מילה שלמה, לא תלוי רישיות) בשם הטופס, הקמפיין, קבוצת המודעות והמודעה - לפי הסדר הזה.
const codes = String(input.codes || "").split(",").map(s => s.trim().toLowerCase()).filter(Boolean);
const sources = [["form", input.form_name], ["campaign", input.campaign_name], ["adset", input.adset_name], ["ad", input.ad_name]];
let marketer = "", matched_on = "";
// 0) לפי הטופס (28.12): טופס של משווק שרץ מדף של אחר - המיפוי forms גובר על הדף
const formMap = {};
String(input.forms || "").split(",").forEach(pair => { const [fid, code] = pair.split(":").map(x => String(x || "").trim()); if (fid && code) formMap[fid] = code.toLowerCase(); });
const formId = String(input.form_id || input.form_name || "").trim();
if (formId && formMap[formId]) { marketer = formMap[formId]; matched_on = "form_id: " + formId; }
// 1) לפי הדף (העיצוב החדש: הקמפיינים של המשווקים רצים מהדפים שלהם)
const pageMap = {};
String(input.pages || "").split(",").forEach(pair => { const [pid, code] = pair.split(":").map(x => String(x || "").trim()); if (pid && code) pageMap[pid] = code.toLowerCase(); });
const pageId = String(input.page_id || "").trim();
if (!marketer && pageId && pageMap[pageId]) { marketer = pageMap[pageId]; matched_on = "page: " + (input.page_name || pageId); }
// 2) גיבוי: קוד בשם הטופס / הקמפיין / קבוצת המודעות / המודעה
outer: for (const [label, text] of sources) {
  if (marketer) break;
  const t = String(text || "").toLowerCase();
  if (!t) continue;
  for (const c of codes) { if (new RegExp("(^|[^a-z0-9])" + c.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "([^a-z0-9]|$)").test(t)) { marketer = c; matched_on = label + ": " + String(text); break outer; } }
}
if (!marketer) { marketer = String(input.default_code || "ben").toLowerCase(); matched_on = "ברירת מחדל"; }
const fail = reason => ({ ok: "0", reason, consent: "0", consent_keys: "", phone, name, email, marketer, matched_on, supplier: "", body: "", lm_body: "" });
if (!phone) return fail("טלפון לא תקין: " + rawPhone);
// ליד מנג'ר (ב171): אותו מיפוי משווק→ספק כמו בדף (marketers.json); קוד לא מוכר → yahav (35213), כמו בדף.
const SUPPLIERS = { yahav: 35213, amir: 49217, moriash: 48878, rami: 48637, galba: 48240, rachel: 45165, karlen: 43121, talsht: 49021, ronitsh: 49505, shacharca: 49615, yahel: 49695, yosef: 49786, ben: 35213, haim: 33485, oleg: 23436, zeev: 49679 };
const supplier = SUPPLIERS[marketer] || 35213;
const isTest = String(input.test || "") === "1" || /בדיקה|test/i.test(name);
const lmName = isTest ? "בדיקה - לא לחזור" : name;
// הסכמה: תיבת disclaimer מסומנת בטופס (custom_disclaimer_responses). consent_force="1" עוקף (לטפסים שההסכמה בהם בטקסט בלבד - רק בהחלטה).
let discl = [];
try { const raw = input.disclaimers; discl = Array.isArray(raw) ? raw : JSON.parse(String(raw || "[]")); } catch (e) { discl = []; }
if (!Array.isArray(discl)) discl = [];
const checked = discl.filter(d => d && /^(true|1|yes)$/i.test(String(d.is_checked !== undefined ? d.is_checked : d.value)));
const consentForms = String(input.consent_forms || "").split(",").map(x => x.trim()).filter(Boolean);
const consent = String(input.consent_force || "") === "1" || checked.length > 0 || (formId && consentForms.includes(formId));
const consent_keys = checked.map(d => String(d.checkbox_key || d.name || "")).join(",");
const src = "facebook_form";
const q = new URLSearchParams();
q.append("lm_form", "89937"); q.append("lm_key", String(input.lm_key || ""));
q.append("subscribers_name", lmName); q.append("subscribers_phone", phone); q.append("subscribers_email", email);
q.append("fld_144377", "1"); q.append("fld_105911", src); q.append("fld_107862", src);
q.append("lm_supplier", String(supplier)); q.append("lm_bc", src); q.append("fields[REF]", "");
q.append("utm_medium", "lead_form"); q.append("utm_campaign", String(input.campaign_name || input.form_name || "")); q.append("page", "landing_option2");
const lm_body = JSON.stringify({ qs: q.toString(), page: "landing_option2", phone, name: lmName, email });
const noJourneyForms = String(input.nojourney_forms || "").split(",").map(x => x.trim()).filter(Boolean);   // ב178 (28.12): טפסים בדף של בן של לקוח עם מסע משלו (זאב) - בלי מייל ובלי SMS
  const journey = consent && String(input.journey || "") !== "0" && !(formId && noJourneyForms.includes(formId));   // ב178 (בן 28.12 13:20): לקוח עם דף משלו - journey=0: הלידים בלי מייל ובלי SMS גם עם הסכמה (ההסכמה עדיין נרשמת)
  const payload = { phone, name, email, stage: 1, stage_label: "landing", page: journey ? "landing_option2" : "facebook_form", consent: consent ? "1" : "0", consent_src: consent ? ("fb_form" + (consent_keys ? ":" + consent_keys : (String(input.consent_force || "") === "1" ? ":force" : ":consent_forms"))) : "", consent_ts: consent ? String(input.created_time || "") : "", marketer, variant: "", panel: "טופס פייסבוק", event: "fb_lead_" + String(input.lead_id || ""), lead_ts: String(input.created_time || "") };
return { ok: "1", reason: "", consent: consent ? "1" : "0", consent_keys, phone, name: isTest ? lmName : name, email, marketer, matched_on, supplier: String(supplier), body: JSON.stringify(Object.assign(payload, { name: isTest ? lmName : name })), lm_body };
