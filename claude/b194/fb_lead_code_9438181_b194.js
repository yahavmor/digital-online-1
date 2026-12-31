// ב178: ליד מטופס פייסבוק -> אותו מבנה שהדף שולח להוק הקליטה של 6589166.
// קלט: phone, name, email (ישירים, אופציונלי), field_data (מערך [{name, values[]}] או [{name, value}] - mappable_field_data מהטריגר של Make), form_name, campaign_name, adset_name, ad_name,
//       lead_id, created_time, codes (קודי המשווקים מופרדים בפסיק, מ-marketers.json), default_code (ברירת מחדל: ben).
// קלט נוסף (27.12, עיצוב חדש): page_id, page_name (הדף שממנו הגיע הליד), pages (מיפוי 'מזהה_דף:קוד' מופרד בפסיקים) - זיהוי המשווק לפי הדף קודם, קוד בשם הטופס/הקמפיין רק כגיבוי.
// ב182/ב186 (29.12): form_name מגיע כקוד המשווק לפי מזהה הטופס (switch במיפוי), כך שבדף של בן כל טופס של משווק מזוהה לפי הטופס; pages ריק. טופס לא רשום -> 'ברירת מחדל' -> התראה ליהב (מודול 7). ב192 (30.12): הטופס של יוסף.
// ב191 (30.12): adset_id, form_id בקלט; adset_name/adset_id/ad_name/campaign_name/fb_form_id/utm_medium=lead_form נשמרים ברשומת הליד (מדידת המרה לפי קהל).
// ב191.2 (30.12, החלטת ראשי 11:11, נפרס 30.12): הסכמה לפי תיבת ההסכמה בטופס. הטריגר (NewLeadMultiple) לא מחזיר את תשובת התיבה, לכן מודול 9 (GetLeadDetails, קריאה בלבד) מביא אותה לכל ליד.
//   קלט: disclaimers = {{9.customDisclaimerResponses}} - אובייקט {מפתח_התיבה: true/false} (או מערך [{checkbox_key, is_checked}] / JSON); consent_forms = מזהי טפסים שבהם התיבה חובה (consent=1 תמיד, גם אם הקריאה נכשלה); consent_force ("" / "1" - עוקף, רק בהחלטה).
//   בדיקה 30.12: בכל 9 הטפסים בדף של בן יש תיבת הסכמה; רק בטופס הבסיס של בן היא חובה, ב-8 טפסי המשווקים היא רשות (לא מסומנת כברירת מחדל) - לכן תשובת הליד קובעת.
//   בלי תיבה מסומנת: consent=0 והליד נשלח להוק הקליטה עם page=facebook_form - נשמר ב-148094 ועובר לליד מנג'ר ולרשימת השיחות, אבל בלי מייל 1 ובלי מסרון (9306406 / 6589166 מודול 11 מסננים page=landing_option2).
//   עם תיבה מסומנת (או consent_force=1): המסלול המלא (page landing_option2). consent_src / consent_ts נשמרים ברשומה (ב182).
// קלט נוסף: lm_key (מפתח טופס ליד מנג'ר, כמו בדף), test ("1" = ליד בדיקה: בליד מנג'ר השם "בדיקה - לא לחזור").
// ב194 (31.12): slots מגיע מרשומת האינדקס במאגר 316239 (מודול 18), עם הקלט הקבוע כגיבוי; supplier_map - ספקים של משווקים שנפתחו בכלי.
// ב195 (30.12 12:54, ראשי): slots = שיוך משבצות למשווקים 'משבצת:קוד' מופרד בפסיקים (קלט m01:ilan). משבצת משויכת = המשווק עצמו (ספק מ-SUPPLIERS, ליד מנג'ר רגיל, בלי התראת משבצת). במקום מאגר המשווקים של ב194 עד שייבנה.
// פלט: ok ("1"/"0"), reason, consent ("1"/"0"), consent_keys, phone (05XXXXXXXX), name, email, marketer, matched_on, supplier, body (JSON להוק הקליטה), lm_body (JSON להוק ליד מנג'ר, כמו הדף - ב171).
const norm = p => { let d = String(p || "").replace(/\D/g, ""); if (d.startsWith("972")) d = "0" + d.slice(3); if (/^5\d{8}$/.test(d)) d = "0" + d; return /^05\d{8}$/.test(d) ? d : ""; };
let fields = [];
try { const raw = input.field_data; fields = Array.isArray(raw) ? raw : JSON.parse(String(raw || "[]")); } catch (e) { fields = []; }
const get = (...keys) => { for (const k of keys) { const f = fields.find(x => String(x.name || "").toLowerCase() === k); if (f) { const v = Array.isArray(f.values) ? f.values[0] : (f.values !== undefined ? f.values : f.value); if (v) return String(v).trim(); } } return ""; };
// עדיפות לשדות ישירים (phone/name/email ממופים מהטריגר), ואחריהם field_data. 29.12: בטפסים החדשים השדות בעברית (דוא"ל, שם_מלא, מספר_טלפון).
const rawPhone = String(input.phone || "").trim() || get("phone_number", "phone", "phone number", "טלפון", "מספר_טלפון", "מספר טלפון");
const email = (String(input.email || "").trim() || get("email", "אימייל", "מייל", "דוא\"ל", "דואל")).toLowerCase();
let name = String(input.name || "").trim() || get("full_name", "name", "שם_מלא", "שם מלא", "שם");
if (!name) name = [get("first_name", "first name"), get("last_name", "last name")].filter(Boolean).join(" ");
const phone = norm(rawPhone);
// זיהוי משווק: מחפשים קוד ידוע (מילה שלמה, לא תלוי רישיות) בשם הטופס, הקמפיין, קבוצת המודעות והמודעה - לפי הסדר הזה.
const codes = String(input.codes || "").split(",").map(s => s.trim().toLowerCase()).filter(Boolean);
// ב194 (30.12): form_label = שם הטופס ממטא (מודול GetForm, רק לטופס שלא ברשימה הקבועה) - טופס חדש בשם "Form | zeev | 30.12" מזוהה לפי הקוד בשם, בלי להוסיף מזהה.
const sources = [["form", input.form_name], ["form_label", input.form_label], ["campaign", input.campaign_name], ["adset", input.adset_name], ["ad", input.ad_name]];
let marketer = "", matched_on = "";
// 1) לפי הדף (העיצוב החדש: הקמפיינים של המשווקים רצים מהדפים שלהם)
const pageMap = {};
String(input.pages || "").split(",").forEach(pair => { const [pid, code] = pair.split(":").map(x => String(x || "").trim()); if (pid && code) pageMap[pid] = code.toLowerCase(); });
const pageId = String(input.page_id || "").trim();
if (pageId && pageMap[pageId]) { marketer = pageMap[pageId]; matched_on = "page: " + (input.page_name || pageId); }
// 2) גיבוי: קוד בשם הטופס / הקמפיין / קבוצת המודעות / המודעה
outer: for (const [label, text] of sources) {
  if (marketer) break;
  const t = String(text || "").toLowerCase();
  if (!t) continue;
  for (const c of codes) { if (new RegExp("(^|[^a-z0-9])" + c.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "([^a-z0-9]|$)").test(t)) { marketer = c; matched_on = label + ": " + String(text); break outer; } }
}
// ב194 (30.12): משבצות משווק m01..m10 - טפסים מוכנים מראש "Form | m01 | 31.12" (מזוהים לפי שם הטופס, form_label ממודול GetForm, רק לטופס שלא ברשימה הקבועה).
//   משבצת בלי שיוך: marketer = קוד המשבצת (m01), הליד נשמר ועובר במסע לפי ההסכמה, אבל לא נשלח לליד מנג'ר (lm_body ריק - אין ספק עד השיוך) והתראה ליהב (matched_on מתחיל ב-slot:).
//   השיוך משבצת→משווק+ספק יגיע ממאגר "משווקים" (ב194, מחר); עד אז הליד מחכה עם marketer=m01.
const slotMap = {};
String(input.slots || "").split(",").forEach(pair => { const [s, code] = pair.split(":").map(x => String(x || "").trim().toLowerCase()); if (s && code) slotMap[s] = code; });
let slot = "";
if (!marketer) {
  const lbl = String(input.form_label || "").toLowerCase();
  const sm = lbl.match(/(^|[^a-z0-9])m(0[1-9]|10)([^a-z0-9]|$)/);
  if (sm) {
    const s = "m" + sm[2];
    if (slotMap[s]) { marketer = slotMap[s]; matched_on = "form_label (" + s + " -> " + marketer + "): " + String(input.form_label || ""); }
    else { slot = s; marketer = slot; matched_on = "slot: " + String(input.form_label || ""); }
  }
}
if (!marketer) { marketer = String(input.default_code || "ben").toLowerCase(); matched_on = "ברירת מחדל"; }
// הסכמה: תיבת disclaimer מסומנת בטופס (custom_disclaimer_responses). consent_force="1" עוקף (לטפסים שההסכמה בהם בטקסט בלבד - רק בהחלטה).
let discl = [];
try { let raw = input.disclaimers; if (typeof raw === "string") { raw = raw.trim(); raw = raw ? JSON.parse(raw) : []; } if (Array.isArray(raw)) discl = raw; else if (raw && typeof raw === "object") discl = Object.keys(raw).map(k => ({ checkbox_key: k, is_checked: raw[k] })); } catch (e) { discl = []; }
const isYes = v => v === true || /^(true|1|yes)$/i.test(String(v));
const checked = discl.filter(d => d && isYes(d.is_checked !== undefined ? d.is_checked : d.value));
const forced = String(input.consent_force || "") === "1";
const formIdStr = String(input.form_id || "").trim();
const consentForms = String(input.consent_forms || "").split(",").map(s => s.trim()).filter(Boolean);
const byForm = !!formIdStr && consentForms.indexOf(formIdStr) >= 0;   // תיבה חובה בטופס - ההסכמה חלק מהשליחה
const consent = forced || checked.length > 0 || byForm;
const consent_keys = checked.map(d => String(d.checkbox_key || d.name || "").slice(0, 60)).join(",");
const consent_src = consent ? (forced ? "fb_form:force" : (checked.length ? "fb_form:checkbox" : "fb_form:consent_forms")) : "";
const consent_ts = consent ? String(input.created_time || "") : "";
// 30.12 12:20: ההסכמה מחושבת לפני בדיקת הטלפון, כדי שגם ליד שנפסל (למשל ליד בדיקה של מטא עם טלפון דמה) ידווח consent נכון בהתראה.
const fail = reason => ({ ok: "0", reason, consent: consent ? "1" : "0", consent_keys, slot, phone, name, email, marketer, matched_on, supplier: "", body: "", lm_body: "" });
if (!phone) return fail("טלפון לא תקין: " + rawPhone);
// ליד מנג'ר (ב171): אותו מיפוי משווק→ספק כמו בדף (marketers.json); קוד לא מוכר → yahav (35213), כמו בדף. ב179 (29.12): haim, oleg, zeev. ב189 (30.12): ofra. ב195 (30.12): ilan.
const SUPPLIERS = { yahav: 35213, amir: 49217, moriash: 48878, rami: 48637, galba: 48240, rachel: 45165, karlen: 43121, talsht: 49021, ronitsh: 49505, shacharca: 49615, yahel: 49695, yosef: 49786, ben: 35213, haim: 33485, oleg: 23436, zeev: 49679, ofra: 49703, ilan: 43060, malki: 49844 };
// ב194 (31.12): supplier_map = 'קוד:ספק' מופרד בפסיקים מרשומת האינדקס במאגר המשווקים החדשים (316239) - משווקים שנפתחו בכלי, מעל הרשימה הקבועה.
String(input.supplier_map || "").split(",").forEach(pair => { const [c, s] = pair.split(":").map(x => String(x || "").trim()); if (c && /^\d{4,6}$/.test(s)) SUPPLIERS[c.toLowerCase()] = Number(s); });
const supplier = slot ? 0 : (SUPPLIERS[marketer] || 35213);   // משבצת בלי שיוך: אין ספק
const isTest = String(input.test || "") === "1" || /בדיקה|test/i.test(name);
const lmName = isTest ? "בדיקה - לא לחזור" : name;
const src = "facebook_form";
const q = new URLSearchParams();
q.append("lm_form", "89937"); q.append("lm_key", String(input.lm_key || ""));
q.append("subscribers_name", lmName); q.append("subscribers_phone", phone); q.append("subscribers_email", email);
q.append("fld_144377", "1"); q.append("fld_105911", src); q.append("fld_107862", src);
q.append("lm_supplier", String(supplier)); q.append("lm_bc", src); q.append("fields[REF]", "");
q.append("utm_medium", "lead_form"); q.append("utm_campaign", String(input.campaign_name || input.form_name || "")); q.append("page", "landing_option2");
const lm_body = slot ? "" : JSON.stringify({ qs: q.toString(), page: "landing_option2", phone, name: lmName, email });
// ב191: שמות הקמפיין / סדרת המודעות / המודעה ומזהה הטופס נשמרים ברשומת הליד (6589166 מודול 2 ממפה אותם ל-148094)
const ads = { adset_name: String(input.adset_name || ""), adset_id: String(input.adset_id || ""), ad_name: String(input.ad_name || ""), campaign_name: String(input.campaign_name || ""), fb_form_id: String(input.form_id || ""), utm_medium: "lead_form" };
const payload = Object.assign({ phone, name, email, stage: 1, stage_label: "landing", page: consent ? "landing_option2" : "facebook_form", consent: consent ? "1" : "0", consent_src, consent_ts, marketer, variant: "", panel: "טופס פייסבוק", event: "fb_lead_" + String(input.lead_id || ""), lead_ts: String(input.created_time || "") }, ads);
return { ok: "1", reason: "", consent: consent ? "1" : "0", consent_keys, slot, phone, name: isTest ? lmName : name, email, marketer, matched_on, supplier: slot ? "" : String(supplier), body: JSON.stringify(Object.assign(payload, { name: isTest ? lmName : name })), lm_body };
