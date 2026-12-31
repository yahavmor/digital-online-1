// ב194 (31.12): פתיחת משווק חדש - מודול הקוד של התרחיש "ב194 - משווק חדש".
// קלט (מהטופס המוגן דרך ההוק): k (מפתח), name, code, supplier, business_id, ad_account_id, submitter (מייל המזין),
//   topics (רשימת נושאים שסומנו: מערך או מחרוזת מופרדת בפסיקים, t1..t10), note (שורה חופשית), test_phone (טלפון לליד הבדיקה),
//   index_slot_map / index_supplier_map (מרשומת האינדקס במאגר 316239), lm_key (מפתח הטופס של ליד מנג'ר), expected_key (המפתח הנכון, מהמאפר), site (כתובת האתר).
// פלט: ok ("1"/"0"), error, slot, code, name, supplier, slot_map, supplier_map (המיפויים החדשים לרשומת האינדקס), topics_txt, note,
//   test_body (JSON להוק הקליטה של 6589166), lm_body (JSON להוק ליד מנג'ר), html (תשובת ההוק למזין), mail_html, mail_subject, summary_html, summary_subject.
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const site = String(input.site || "https://funnel.digitalonline.co.il").replace(/\/$/, "");
const LOGO = site + "/nlp/assets/ben.webp";
const TOPICS = {
  t1: "מה מוכרים ולמי - המוצר, הקהל והמסר של בן",
  t2: "חשבון המודעות והתיק העסקי - מה צריך להיות מוכן",
  t3: "בחירת הטופס במנהל המודעות - הטופס של המשבצת שלך בדף של בן",
  t4: "הגדרת קמפיין לידים (Instant Form) - יעד, תקציב יומי, קהל",
  t5: "הקריאייטיב - הבאנר והסרטונים המוכנים, מה מותר לשנות",
  t6: "קוד המשווק והקישור - איך הלידים נרשמים על שמך",
  t7: "לאן הלידים זורמים - ליד מנג'ר, מסע הליד, מייל ומסרון",
  t8: "תיבת ההסכמה לדיוור - למה היא חשובה ומה קורה בלעדיה",
  t9: "הדוח היומי והעמלות - איפה רואים כמה לידים ומה מגיע לך",
  t10: "שיחת המכירה וקבוצת הוואטסאפ - מה עושים עם ליד חם"
};
const now = new Date(Date.now() + 2 * 3600 * 1000);   // שעון ישראל (חורף, UTC+2)
const pad = n => String(n).padStart(2, "0");
const ts = now.getUTCFullYear() + "-" + pad(now.getUTCMonth() + 1) + "-" + pad(now.getUTCDate()) + " " + pad(now.getUTCHours()) + ":" + pad(now.getUTCMinutes());
const dateHe = pad(now.getUTCDate()) + "." + pad(now.getUTCMonth() + 1) + "." + now.getUTCFullYear();
const name = String(input.name || "").trim();
const code = String(input.code || "").trim().toLowerCase();
const supplier = String(input.supplier || "").replace(/\D/g, "");
const business_id = String(input.business_id || "").replace(/\D/g, "");
const ad_account_id = String(input.ad_account_id || "").replace(/\D/g, "");
const submitter = String(input.submitter || "").trim().toLowerCase();
const note = String(input.note || "").trim().slice(0, 300);
let topicsRaw = input.topics;
if (Array.isArray(topicsRaw)) topicsRaw = topicsRaw.join(",");
const topics = String(topicsRaw || "").split(",").map(s => s.trim()).filter(t => TOPICS[t]);
const topics_txt = topics.join(",");
// מיפויים קיימים מרשומת האינדקס
const parsePairs = s => { const m = {}; String(s || "").split(",").forEach(p => { const [a, b] = p.split(":").map(x => String(x || "").trim()); if (a && b) m[a.toLowerCase()] = b; }); return m; };
const slotMap = parsePairs(input.index_slot_map);
const supMap = parsePairs(input.index_supplier_map);
const RESERVED = ["yahav", "amir", "moriash", "rami", "galba", "gal", "karlin", "rachel", "karlen", "talsht", "ronitsh", "shacharca", "yahel", "yosef", "ben", "haim", "oleg", "zeev", "ofra", "ilan", "malki", "index", "test"];
const page = (title, body, color) => "<!doctype html><html dir='rtl' lang='he'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>" + esc(title) + "</title></head><body style='margin:0;background:#f4f6f8;font-family:Arial,Helvetica,sans-serif;color:#1d2530'><div style='max-width:640px;margin:24px auto;background:#fff;border-radius:14px;padding:28px 26px;box-shadow:0 2px 12px rgba(0,0,0,.06);border-top:6px solid " + color + "'><h1 style='margin:0 0 14px;font-size:22px'>" + esc(title) + "</h1>" + body + "</div></body></html>";
const fail = error => ({ ok: "0", error, slot: "", code, name, supplier, slot_map: String(input.index_slot_map || ""), supplier_map: String(input.index_supplier_map || ""), topics_txt, note, test_body: "", lm_body: "", html: page("לא נפתח משווק", "<p style='font-size:16px;line-height:1.7'>" + esc(error) + "</p><p><a href='javascript:history.back()'>חזרה לטופס</a></p>", "#c0392b"), mail_html: "", mail_subject: "", summary_html: "", summary_subject: "" });
if (String(input.k || "") !== String(input.expected_key || "") || !String(input.expected_key || "")) return fail("המפתח בכתובת לא נכון. הטופס פתוח רק למי שמעביר את השיעור.");
if (!name) return fail("חסר שם המשווק.");
if (!/^[a-z][a-z0-9]{1,14}$/.test(code)) return fail("קוד המשווק חייב להיות באותיות לטיניות קטנות ומספרים, 2-15 תווים, מתחיל באות (למשל dana2).");
if (RESERVED.indexOf(code) >= 0 || Object.values(slotMap).indexOf(code) >= 0 || supMap[code]) return fail("הקוד " + code + " כבר קיים. לבחור קוד אחר.");
if (!/^\d{4,6}$/.test(supplier)) return fail("מספר הספק בליד מנג'ר חייב להיות 4-6 ספרות.");
if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(submitter)) return fail("חסר מייל תקין של המזין (לשם ישלחו האישור וסיכום השיעור).");
// המשבצת הפנויה הראשונה m01..m10
let slot = "";
for (let i = 1; i <= 10; i++) { const s = "m" + pad(i); if (!slotMap[s]) { slot = s; break; } }
if (!slot) return fail("כל 10 המשבצות תפוסות. צריך סבב נוסף של טפסים בדף של בן (ממומן/בן) לפני שפותחים משווק נוסף.");
slotMap[slot] = code; supMap[code] = supplier;
const join = m => Object.keys(m).sort().map(k => k + ":" + m[k]).join(",");
const slot_map = join(slotMap), supplier_map = join(supMap);
// ליד בדיקה: אותו מבנה כמו 9438181 (page=facebook_form, בלי הסכמה -> בלי מייל ומסרון; נשמר ברשימת השיחות ובמסע הליד)
const testPhone = String(input.test_phone || "").replace(/\D/g, "");
const lmName = "בדיקה - לא לחזור";
const test_body = JSON.stringify({ phone: testPhone, name: lmName, email: "", stage: 1, stage_label: "landing", page: "facebook_form", consent: "0", consent_src: "", consent_ts: "", marketer: code, variant: "", panel: "טופס פייסבוק", event: "b194_test_" + slot + "_" + Date.now(), lead_ts: new Date().toISOString(), utm_medium: "lead_form", campaign_name: "ב194 ליד בדיקה " + slot, fb_form_id: "", adset_name: "", adset_id: "", ad_name: "" });
const q = new URLSearchParams();
q.append("lm_form", "89937"); q.append("lm_key", String(input.lm_key || ""));
q.append("subscribers_name", lmName); q.append("subscribers_phone", testPhone); q.append("subscribers_email", "");
q.append("fld_144377", "1"); q.append("fld_105911", "facebook_form"); q.append("fld_107862", "facebook_form");
q.append("lm_supplier", supplier); q.append("lm_bc", "facebook_form"); q.append("fields[REF]", "");
q.append("utm_medium", "lead_form"); q.append("utm_campaign", "ב194 ליד בדיקה " + slot); q.append("page", "landing_option2");
const lm_body = testPhone ? JSON.stringify({ qs: q.toString(), page: "landing_option2", phone: testPhone, name: lmName, email: "" }) : "";
const formName = "Form | " + slot + " | ...";
const link = site + "/nlp/go.html?marketer=" + code + "&utm_source=instagram&utm_medium=affiliate";
// סיכום השיעור (מעוצב, עם הלוגו) - נבנה לבד מהסימונים + השורה החופשית
const li = topics.map(t => "<li style='margin:0 0 8px;padding-right:4px'><span style='color:#1a9c5b;font-weight:bold'>✓</span> " + esc(TOPICS[t]) + "</li>").join("");
const skipped = Object.keys(TOPICS).filter(t => topics.indexOf(t) < 0);
const skippedHtml = skipped.length ? "<p style='margin:14px 0 4px;color:#6b7280;font-size:13px'>לא עברנו היום (נשלים בשיחה הבאה): " + skipped.map(t => esc(TOPICS[t].split(" - ")[0])).join(" · ") + "</p>" : "";
const summary_html = "<div dir='rtl' style='max-width:620px;margin:0 auto;font-family:Arial,Helvetica,sans-serif;color:#1d2530;background:#fff;border-radius:16px;overflow:hidden;border:1px solid #e5e7eb'>" +
  "<div style='background:#0f172a;color:#fff;padding:22px 24px;display:flex;align-items:center;gap:14px'><img src='" + LOGO + "' alt='בן נחום' width='56' height='56' style='border-radius:50%;display:block;border:2px solid #fff'><div><div style='font-size:12px;letter-spacing:.5px;opacity:.8'>לנצח את האוטומט · משווקים</div><div style='font-size:20px;font-weight:bold;margin-top:2px'>סיכום השיעור - פתיחת קמפיין לידים</div></div></div>" +
  "<div style='padding:22px 24px'><p style='margin:0 0 6px;font-size:16px'>היי <b>" + esc(name) + "</b>, זה מה שעברנו היום (" + dateHe + "):</p><ul style='list-style:none;padding:0;margin:14px 0;font-size:15px;line-height:1.6'>" + (li || "<li style='color:#6b7280'>לא סומנו נושאים</li>") + "</ul>" +
  (note ? "<blockquote style='margin:14px 0;padding:12px 14px;background:#f8fafc;border-right:4px solid #1a9c5b;border-radius:8px;font-size:15px;line-height:1.6'>" + esc(note) + "</blockquote>" : "") + skippedHtml +
  "<div style='margin-top:18px;padding:14px 16px;background:#eef6ff;border-radius:10px;font-size:14px;line-height:1.8'><b>הצעדים הבאים שלך</b><br>1. במנהל המודעות, בקמפיין הלידים, לבחור את הטופס <b dir='ltr'>" + esc(formName) + "</b> בדף של בן.<br>2. קוד המשווק שלך: <b dir='ltr'>" + esc(code) + "</b>. הקישור שלך לסטורי ולביו: <span dir='ltr' style='word-break:break-all'>" + esc(link) + "</span><br>3. ברגע שהדף של בן ישותף לתיק העסקי שלך - אפשר לעלות עם הקמפיין.</div>" +
  "<p style='margin:18px 0 0;font-size:13px;color:#6b7280'>שאלות - בקבוצת הוואטסאפ של המשווקים. בהצלחה!</p></div></div>";
const summary_subject = "סיכום השיעור - פתיחת קמפיין לידים (" + name + ", " + dateHe + ")";
// מייל אישור למזין + "תור" לשיתוף הדף
const mail_html = "<div dir='rtl' style='font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:1.8;color:#1d2530'><b>נפתח משווק חדש: " + esc(name) + " (" + esc(code) + ")</b><br>משבצת: <b>" + slot + "</b> · ספק בליד מנג'ר: " + esc(supplier) + (business_id ? " · תיק עסקי: " + esc(business_id) : "") + (ad_account_id ? " · חשבון מודעות: " + esc(ad_account_id) : "") + "<br>נרשם במאגר המשווקים, ומעכשיו כל ליד מהטופס של " + slot + " בדף של בן נכנס על " + esc(code) + " ועל הספק הזה." +
  "<br><br><b>מה נשאר ידני (בן או יהב):</b><br>1. לשתף את הדף של בן לתיק העסקי של המשווק" + (business_id ? " (מזהה " + esc(business_id) + ")" : "") + " בהרשאת פרסום: הגדרות העסק → חשבונות → דפים → הדף של בן → הוסף שותף → להדביק את מזהה התיק → לסמן 'יצירת מודעות'.<br>2. לוודא שהמשווק בוחר במנהל המודעות את הטופס <span dir='ltr'>" + esc(formName) + "</span>." +
  "<br><br>ליד הבדיקה נשלח לרשימת השיחות ולליד מנג'ר בשם '" + lmName + "' - לבדוק שהוא מופיע על הספק הנכון ואז למחוק." +
  "<br><br>סיכום השיעור למשווק מצורף למטה - להעביר לו בוואטסאפ או במייל.<hr style='border:0;border-top:1px solid #e5e7eb;margin:18px 0'>" + summary_html + "</div>";
const mail_subject = "ב194: נפתח משווק חדש - " + name + " (" + code + ", " + slot + ")";
const html = page("המשווק נפתח: " + name, "<p style='font-size:16px;line-height:1.8'>קוד: <b dir='ltr'>" + esc(code) + "</b> · משבצת: <b>" + slot + "</b> · ספק: " + esc(supplier) + "</p><ol style='font-size:15px;line-height:1.8'><li>במנהל המודעות המשווק בוחר את הטופס <b dir='ltr'>" + esc(formName) + "</b> בדף של בן.</li><li>בן או יהב משתפים את הדף לתיק העסקי של המשווק (ההנחיה המדויקת במייל שנשלח ל-" + esc(submitter) + ").</li><li>ליד בדיקה בשם '" + lmName + "' נשלח - לבדוק בליד מנג'ר ולמחוק.</li><li>סיכום השיעור המעוצב נשלח למייל שלך - להעביר למשווק.</li></ol><p style='font-size:14px;color:#6b7280'>נרשם " + ts + ".</p><details style='margin-top:14px'><summary style='cursor:pointer;font-size:14px'>תצוגה מקדימה של סיכום השיעור</summary><div style='margin-top:12px'>" + summary_html + "</div></details>", "#1a9c5b");
return { ok: "1", error: "", slot, code, name, supplier, business_id, ad_account_id, submitter, created_at: ts, slot_map, supplier_map, topics_txt, note, test_body, lm_body, html, mail_html, mail_subject, summary_html, summary_subject };
