// ב197: API לקישור האישי של המשווק - לידים לפי יום, כמה קיבלו שיחה, כמה נסגרו. מספרים בלבד, בלי שום פרט מזהה בפלט.
// input.rows: שורות "key¦phone¦stage¦first_seen¦call_outcome¦call_outcome_at¦t" מ-148094 (רק הרשומות של המשווק). הטלפון משמש לאיחוד בלבד ולא יוצא החוצה.
// input.code, input.name: מהמאגר של המשווקים (237596) לפי הטוקן. input.start: תאריך התחלה (ברירת מחדל 2026-12-31 (ראשי 31.12 13:00; היה 2026-11-22), כמו הדשבורד).
const SEP = "¦";
const V = s => String(s == null ? "" : s).trim();
const norm = p => { let d = V(p).replace(/\D/g, ""); if (d.startsWith("972")) d = "0" + d.slice(3); if (/^5\d{8}$/.test(d)) d = "0" + d; return d; };
const START = V(input.start) || "2026-12-31"; // ראשי 31.12 13:00: הספירה בדף מתחילה מ-31.12 בלבד (לפני כן בן לא לחץ על כפתורי התוצאה, ו"קיבלו שיחה" היה 0 על עשרות לידים)
const CALLED = /^(talked|callback|closed|not_relevant)$/;
const leads = new Map();
let rows = 0;
for (const l of String(input.rows || "").split("\n")) {
  if (!l.trim()) continue;
  const a = l.split(SEP); if (a.length < 7) continue; rows++;
  const [key, phone, stage, first, outcome, outAt, test] = a.map(V);
  if (test) continue;
  const id = norm(phone) || key.replace(/_\d+$/, ""); if (!id) continue;
  let L = leads.get(id); if (!L) { L = { first: "", st1: "", outcome: "", outAt: "" }; leads.set(id, L); }
  if (stage === "1" && first && (!L.st1 || first < L.st1)) L.st1 = first;
  if (first && (!L.first || first < L.first)) L.first = first;
  if (outcome && (outAt || "") >= L.outAt) { L.outcome = outcome; L.outAt = outAt || L.outAt; }
}
const days = {};
let total = 0, called = 0, closed = 0;
for (const L of leads.values()) {
  const d = L.st1.slice(0, 10); // כמו הדשבורד: רק מי שיש לו רשומת שלב 1 (השאיר פרטים)
  if (!/^\d{4}-\d{2}-\d{2}$/.test(d) || d < START) continue;
  const o = days[d] || (days[d] = { l: 0, c: 0, z: 0 });
  o.l++; total++;
  if (CALLED.test(L.outcome)) { o.c++; called++; }
  if (L.outcome === "closed") { o.z++; closed++; }
}
const now = new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 16);
const out = ["me\t" + V(input.code) + "\t" + V(input.name), "updated\t" + now, "totals\t" + total + "\t" + called + "\t" + closed, "days"]
  .concat(Object.keys(days).sort().reverse().map(d => d + "\t" + days[d].l + "\t" + days[d].c + "\t" + days[d].z));
return { text: out.join("\n"), total, called, closed, rows };
