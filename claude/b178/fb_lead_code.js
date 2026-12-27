// ב178: ליד מטופס פייסבוק -> אותו מבנה שהדף שולח להוק הקליטה של 6589166.
// קלט: phone, name, email (ישירים, אופציונלי), field_data (JSON של מערך [{name, values[]}] מהטריגר של פייסבוק), form_name, campaign_name, adset_name, ad_name,
//       lead_id, created_time, codes (קודי המשווקים מופרדים בפסיק, מ-marketers.json), default_code (ברירת מחדל: ben).
// פלט: ok ("1"/"0"), reason, phone (05XXXXXXXX), name, email, marketer, matched_on, body (JSON להוק).
const norm = p => { let d = String(p || "").replace(/\D/g, ""); if (d.startsWith("972")) d = "0" + d.slice(3); if (/^5\d{8}$/.test(d)) d = "0" + d; return /^05\d{8}$/.test(d) ? d : ""; };
let fields = [];
try { const raw = input.field_data; fields = Array.isArray(raw) ? raw : JSON.parse(String(raw || "[]")); } catch (e) { fields = []; }
const get = (...keys) => { for (const k of keys) { const f = fields.find(x => String(x.name || "").toLowerCase() === k); if (f) { const v = Array.isArray(f.values) ? f.values[0] : f.values; if (v) return String(v).trim(); } } return ""; };
// עדיפות לשדות ישירים (phone/name/email ממופים מהטריגר), ואחריהם field_data.
const rawPhone = String(input.phone || "").trim() || get("phone_number", "phone", "טלפון", "מספר_טלפון");
const email = (String(input.email || "").trim() || get("email", "אימייל", "מייל")).toLowerCase();
let name = String(input.name || "").trim() || get("full_name", "name", "שם_מלא", "שם");
if (!name) name = [get("first_name"), get("last_name")].filter(Boolean).join(" ");
const phone = norm(rawPhone);
// זיהוי משווק: מחפשים קוד ידוע (מילה שלמה, לא תלוי רישיות) בשם הטופס, הקמפיין, קבוצת המודעות והמודעה - לפי הסדר הזה.
const codes = String(input.codes || "").split(",").map(s => s.trim().toLowerCase()).filter(Boolean);
const sources = [["form", input.form_name], ["campaign", input.campaign_name], ["adset", input.adset_name], ["ad", input.ad_name]];
let marketer = "", matched_on = "";
outer: for (const [label, text] of sources) {
  const t = String(text || "").toLowerCase();
  if (!t) continue;
  for (const c of codes) { if (new RegExp("(^|[^a-z0-9])" + c.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "([^a-z0-9]|$)").test(t)) { marketer = c; matched_on = label + ": " + String(text); break outer; } }
}
if (!marketer) { marketer = String(input.default_code || "ben").toLowerCase(); matched_on = "ברירת מחדל"; }
const fail = reason => ({ ok: "0", reason, phone, name, email, marketer, matched_on, body: "" });
if (!phone) return fail("טלפון לא תקין: " + rawPhone);
const payload = { phone, name, email, stage: 1, stage_label: "landing", page: "landing_option2", marketer, variant: "", panel: "טופס פייסבוק", event: "fb_lead_" + String(input.lead_id || ""), lead_ts: String(input.created_time || "") };
return { ok: "1", reason: "", phone, name, email, marketer, matched_on, body: JSON.stringify(payload) };
