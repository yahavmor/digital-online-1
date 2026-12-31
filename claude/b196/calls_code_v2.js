// ב177-3: רשימת שיחות יומית לבן לפי דרגת חום (מיפוי ב166, אישור בן 20.12).
// ב196 (31.12, ראשי 09:42 בשם בן; כבוי עד 'מאשר' - קלט v2="1" מדליק): (א) מיון לפי ניקוד חום (בקשת שיחה 100, שאלון 80, סרטון 4 60, סרטון 3 40, סרטון 2 25, דף הסרטונים 15, רק פרטים 10, +10 ליד מהיום),
//   (ב) עמודה 'למה למעלה', (ג) 5 קישורי תוצאה בכל שורה (הוק 9502566, stage=1, rep=ben) - קלט outcome_hook, (ד) ליד עם תוצאה talked/closed/not_relevant יורד מהרשימה (נספר ב'טופלו'); no_answer/callback נשאר בראש עם סימון,
//   (ה) שורת מדידה: כמה מהלידים של אתמול/היום קיבלו תוצאה. v2 ריק/"0" = ההתנהגות הישנה בדיוק.
// ב193 (30.12, לא פרוס): ניתוב - ליד של אולג/יוסף (assigned_to) שביקש שיחה נכנס לרשימה של בן רק אם לא נרשמה תוצאת שיחה (call_outcome) תוך 24 שעות מהשיוך.
//       דורש 3 עמודות נוספות בסוף השורה ב-TextAggregator (מודול 2 של 9436797): ¦assigned_to¦assigned_at¦call_outcome
// קלט: leads = שורות "key¦phone¦name¦email¦marketer¦stage¦first_seen¦updated_at¦v1¦v2¦v3¦v4¦heat¦bucket¦call_req¦call_time¦quiz_done¦quiz_pct¦variant¦page¦last_stage_name"
//       buyers = שורות "phone¦email" (מאגר 210157), limit = מגבלת החיפוש (לאזהרה).
// פלט: html (גוף המייל), subject, count, n4, n3, n2, n1, warn.
const SEP = "¦";
const lines = s => String(s || "").split("\n").filter(l => l.trim() !== "");
const norm = p => { let d = String(p || "").replace(/\D/g, ""); if (d.startsWith("972")) d = "0" + d.slice(3); if (/^5\d{8}$/.test(d)) d = "0" + d; return d; };
const esc = s => String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const num = v => { const n = parseFloat(String(v == null ? "" : v).replace(/[^0-9.]/g, "")); return isNaN(n) ? 0 : n; };
const MK = { rachel: "רחל", amir: "אמיר", galba: "גל", gal: "גל", rami: "רמי", karlen: "קרלין", yahel: "יהל", yehudit: "יהודית", yosef: "יוסף", shahar: "שחר", shira: "שירה", ben: "בן", haim: "חיים", oleg: "אולג", zeev: "זאב", malki: "מלכי", ofra: "עופרה", ilan: "אילן", yossi: "יוסי", yahav: "יהב מור" };
const LEVEL = { 4: "4 חם מאוד", 3: "3 חם", 2: "2 פושר", 1: "1 קר" };
const COLOR = { 4: "#b91c1c", 3: "#c2410c", 2: "#a16207", 1: "#475569" };
const buyersP = new Set(), buyersE = new Set();
for (const l of lines(input.buyers)) { const a = l.split(SEP); const p = norm(a[0]); if (p) buyersP.add(p); const e = (a[1] || "").trim().toLowerCase(); if (e) buyersE.add(e); }
const leads = new Map();
let rows = 0;
const V2 = String(input.v2 || "") === "1";
const HOOK = String(input.outcome_hook || "").trim();
for (const l of lines(input.leads)) {
  const a = l.split(SEP); if (a.length < 21) continue; rows++;
  const assignedTo = (a[21] || "").trim().toLowerCase(), assignedAt = (a[22] || "").trim(), outcome = (a[23] || "").trim();
  const [key, phoneRaw, name, email, marketer, stage, firstSeen, updatedAt, v1, v2, v3, v4, heat, bucket, callReq, callTime, quizDone, quizPct, variant, page, lastName] = a.map(x => (x || "").trim());
  const phone = norm(phoneRaw); const id = phone || (email.toLowerCase() || key);
  if (!id) continue;
  if (/בדיקה|test/i.test(name)) continue;
  if ((phone && buyersP.has(phone)) || (email && buyersE.has(email.toLowerCase()))) continue;
  const st = parseInt(stage, 10) || 0;
  let L = leads.get(id);
  if (!L) { L = { phone: phoneRaw, name: "", email: "", marketer: "", first: "", last: "", lastAct: "", level: 1, call: "", callTime: "", quiz: 0, quizDone: false, videos: 0, rep: "", repAt: "", outcome: "", outcomeAt: "", v2: 0, v3: 0, v4: 0, stMax: 0 }; leads.set(id, L); }
  if (assignedTo && assignedTo !== "ben") { L.rep = assignedTo; if (assignedAt > L.repAt) L.repAt = assignedAt; }
  if (outcome) { L.outcome = outcome; const oa = (a[24] || "").trim(); if (oa > L.outcomeAt) L.outcomeAt = oa; }
  L.v2 = Math.max(L.v2, num(v2)); L.v3 = Math.max(L.v3, num(v3)); L.v4 = Math.max(L.v4, num(v4)); L.stMax = Math.max(L.stMax, st);
  if (name && !L.name) L.name = name;
  if (email && !L.email) L.email = email;
  if (marketer && !L.marketer) L.marketer = marketer;
  if (st === 1 && firstSeen) L.first = L.first && L.first < firstSeen ? L.first : firstSeen;
  if (!L.first && firstSeen && (!L.firstAny || firstSeen < L.firstAny)) L.firstAny = firstSeen;
  const act = updatedAt > firstSeen ? updatedAt : firstSeen;
  if (act > L.last) { L.last = act; L.lastAct = lastName || ({ 1: "השאיר פרטים", 2: variant === "video" ? "דף השיחה" : "סרטון 1", 3: "סרטון 2", 4: "סרטון 3", 5: "סרטון 4", 6: "נרשם לוובינר", 11: "סרטון 1", 12: "סרטון 2", 13: "סרטון 3", 14: "סרטון 4", 15: "שאלון" })[st] || ("שלב " + st); }
  // דרגה (ב166): 1 קר = השאיר פרטים (heat 10); 2 פושר = סרטונים 1-2 (heat 25-45); 3 חם = סרטונים 3-4 (heat 65-85) או ביקש שיחה; 4 חם מאוד = מילא את כל השאלון.
  let lv = 1; const h = num(heat);
  if (h >= 65) lv = 3; else if (h >= 25) lv = 2;
  if (!h) { if (st === 2 || st === 3) lv = Math.max(lv, 2); if (st >= 4 && st <= 6) lv = Math.max(lv, 3); }
  if (/^yes$/i.test(callReq) || callTime) { lv = Math.max(lv, 3); L.call = "כן"; if (callTime) L.callTime = callTime; }
  if (/^yes$/i.test(quizDone)) { lv = 4; L.quizDone = true; }
  L.quiz = Math.max(L.quiz, num(quizPct));
  L.videos = Math.max(L.videos, [v1, v2, v3, v4].filter(x => num(x) >= 10).length);
  if (lv > L.level) L.level = lv;
}
const REP = { oleg: "אולג", yosef: "יוסף" };
const nowIL = new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 19);
const h24 = d => { const t = Date.parse(String(d).replace(" ", "T")); return !isNaN(t) && (Date.parse(nowIL.replace(" ", "T")) - t) < 24 * 3600 * 1000; };
// ב193: ליד שמטופל על ידי נציג - אם דיווח תוצאה (talked/closed/not_relevant) או עדיין בתוך 24 שעות מהשיוך, לא ברשימה של בן.
const dmy = s => s && s.length >= 16 ? s.slice(8, 10) + "." + s.slice(5, 7) + " " + s.slice(11, 16) : (s || "-");
const routed = [], handled = [];
const today = nowIL.slice(0, 10);
const list = [...leads.values()].filter(L => {
  // ב196: תוצאה סופית מכל סוגר (גם בן) - הליד טופל, יורד מהרשימה
  if (V2 && /^(talked|closed|not_relevant)$/.test(L.outcome)) { handled.push(L); return false; }
  if (!L.rep) return true;
  if (/^(talked|closed|not_relevant)$/.test(L.outcome)) { routed.push(L); return false; }
  if (L.repAt && h24(L.repAt)) { routed.push(L); return false; }
  L.fromRep = true; return true;
}).map(L => { if (!L.first) L.first = L.firstAny || L.last; return L; });
// ב196: ניקוד חום לסדר התור (לא לזכאות) + 'למה למעלה'
for (const L of list) {
  let s = 10, why = "השאיר פרטים";
  if (L.stMax >= 2) { s = 15; why = "נכנס לדף הסרטונים"; }
  if (L.v2 >= 10) { s = 25; why = "צפה בסרטון 2"; }
  if (L.v3 >= 10) { s = 40; why = "צפה בסרטון 3"; }
  if (L.v4 >= 10) { s = 60; why = "צפה בסרטון 4"; }
  if (L.quizDone) { s = 80; why = "מילא את השאלון"; }
  if (L.call) { s = 100; why = "ביקש שיחה" + (L.callTime ? " (" + L.callTime + ")" : ""); }
  if ((L.first || "").slice(0, 10) === today) { s += 10; why += ", חדש היום"; }
  if (/^(no_answer|callback)$/.test(L.outcome)) { s += 200; why = (L.outcome === "callback" ? "ביקש לחזור אליו" : "לא ענה") + (L.outcomeAt ? " " + dmy(L.outcomeAt) : "") + " - לנסות שוב"; }
  L.score = s; L.why = why;
}
if (V2) list.sort((a, b) => b.score - a.score || (b.last > a.last ? 1 : b.last < a.last ? -1 : 0));
else list.sort((a, b) => b.level - a.level || (b.last > a.last ? 1 : b.last < a.last ? -1 : 0));
const n = { 4: 0, 3: 0, 2: 0, 1: 0 }; for (const L of list) n[L.level]++;
const now = new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 16);
const td = "padding:6px;border-bottom:1px solid #eee;";
// ב196: 5 קישורי תוצאה לשורה (הוק 9502566; רשומת הליד stage=1; הסוגר = בן)
const OUT = [["talked", "דיברתי"], ["no_answer", "לא ענה"], ["callback", "חזור אליי"], ["closed", "נסגר"], ["not_relevant", "לא רלוונטי"]];
const links = L => { const p = norm(L.phone); if (!HOOK || !p) return "-"; return OUT.map(([o, t]) => "<a href='" + HOOK + "?phone=" + p + "&outcome=" + o + "&rep=ben&k=b193&stage=1' style='display:inline-block;margin:1px 2px;padding:2px 6px;border:1px solid #cbd5e1;border-radius:6px;color:#1e3a8a;text-decoration:none;font-size:12px'>" + t + "</a>").join(""); };
let tr = "";
for (const L of list) {
  tr += "<tr><td style='" + td + "font-weight:bold;color:" + COLOR[L.level] + "'>" + LEVEL[L.level] + "</td>"
    + "<td style='" + td + "'>" + esc(L.name || "-") + "</td>"
    + "<td dir='ltr' style='" + td + "text-align:right'>" + esc(L.phone || "-") + "</td>"
    + "<td style='" + td + "'>" + esc(MK[String(L.marketer).toLowerCase()] || L.marketer || "בן / לא ידוע") + "</td>"
    + "<td style='" + td + "'>" + dmy(L.first) + "</td>"
    + "<td style='" + td + "'>" + esc(L.lastAct) + " (" + dmy(L.last) + ")" + (L.videos ? " · " + L.videos + " סרטונים" : "") + "</td>"
    + "<td style='" + td + "'>" + (L.call ? "ביקש/ה שיחה" + (L.callTime ? ": " + esc(L.callTime) : "") : "-") + (L.fromRep ? " <span style='color:#b45309'>(עבר מ" + esc(REP[L.rep] || L.rep) + " - בלי עדכון 24 שעות)</span>" : "") + "</td>"
    + "<td style='" + td + "'>" + (L.quizDone ? "מלא" : L.quiz ? Math.round(L.quiz) + "%" : "-") + "</td>"
    + (V2 ? "<td style='" + td + "'>" + esc(L.why) + "</td><td style='" + td + "white-space:nowrap'>" + links(L) + "</td>" : "") + "</tr>";
}
const yday = new Date(Date.parse(nowIL.replace(" ", "T")) - 86400000).toISOString().slice(0, 10);
const measure = { total: 0, done: 0 };
for (const L of leads.values()) { const d = (L.first || L.firstAny || "").slice(0, 10); if (d === today || d === yday) { measure.total++; if (L.outcome) measure.done++; } }
const warn = (rows >= num(input.limit) && num(input.limit) > 0) ? "<p style='color:#b45309'>אזהרה: החיפוש הגיע למגבלת " + num(input.limit) + " רשומות - ייתכן שחסרים לידים.</p>" : "";
const th = "padding:6px;text-align:right;background:#f3f3f3;";
const html = "<div dir='rtl' style='font-family:Arial,sans-serif;max-width:900px;margin:auto'>"
  + "<h2 style='color:#1E6B3A'>📞 למי להתקשר היום - " + now.slice(8, 10) + "." + now.slice(5, 7) + "." + now.slice(0, 4) + "</h2>"
  + "<p style='font-size:15px'>לידים מ-7 הימים האחרונים שעוד לא רכשו: <b>" + list.length + "</b> - חם מאוד <b>" + n[4] + "</b>, חם <b>" + n[3] + "</b>, פושר <b>" + n[2] + "</b>, קר <b>" + n[1] + "</b>. " + (V2 ? "ממוין לפי מי שהכי חם (בקשת שיחה, שאלון, סרטונים, חדש היום); 'לא ענה' ו'חזור אליי' מאתמול בראש. אחרי כל שיחה - לחיצה אחת על התוצאה בשורה, והליד יורד מהרשימה הבאה." : "ממוין מחם לקר, ובתוך כל דרגה לפי הפעולה האחרונה.") + "</p>" + warn
  + (V2 ? "<p style='font-size:13px;color:#555'>מדידה: לידים חדשים מאתמול והיום <b>" + measure.total + "</b>, קיבלו תוצאת שיחה <b>" + measure.done + "</b>" + (measure.total ? " (" + Math.round(100 * measure.done / measure.total) + "%)" : "") + ", בלי שיחה עדיין <b>" + (measure.total - measure.done) + "</b>. טופלו (יורדים מהרשימה): " + handled.length + ".</p>" : "")
  + (list.length ? "<table style='width:100%;border-collapse:collapse;font-size:13px'><tr><th style='" + th + "'>דרגה</th><th style='" + th + "'>שם</th><th style='" + th + "'>טלפון</th><th style='" + th + "'>משווק</th><th style='" + th + "'>השאיר פרטים</th><th style='" + th + "'>פעולה אחרונה</th><th style='" + th + "'>שיחה</th><th style='" + th + "'>שאלון</th>" + (V2 ? "<th style='" + th + "'>למה למעלה</th><th style='" + th + "'>תוצאת השיחה (לחיצה)</th>" : "") + "</tr>" + tr + "</table>" : "<p>אין לידים ב-7 הימים האחרונים.</p>")
  + (routed.length ? "<p style='font-size:13px;color:#555'>בטיפול הנציגים (לא ברשימה): " + routed.map(L => esc(REP[L.rep] || L.rep) + " - " + esc(L.name || "-") + (L.outcome ? " (" + esc(L.outcome) + ")" : "")).join("; ") + "</p>" : "")
  + "<p style='font-size:12px;color:#999'>דרגות (ב166): 4 חם מאוד = מילא את כל השאלון; 3 חם = הגיע לסרטונים 3-4 או ביקש שיחה; 2 פושר = צפה בסרטונים 1-2; 1 קר = השאיר פרטים בלבד. דוח אוטומטי (ב177), מתוך מאגר 148094, בלי מי שרכש (210157). הפרטים האישיים רק במייל הזה.</p></div>";
const subject = "📞 רשימת שיחות " + now.slice(8, 10) + "." + now.slice(5, 7) + ": " + list.length + " לידים (" + n[4] + " חם מאוד, " + n[3] + " חם, " + n[2] + " פושר)";
return { html, subject, count: list.length, n4: n[4], n3: n[3], n2: n[2], n1: n[1], rows, routed: routed.length, handled: handled.length, measured_total: measure.total, measured_done: measure.done };
