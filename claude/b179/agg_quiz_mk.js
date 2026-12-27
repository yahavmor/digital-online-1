// ב155.2: הקוד שרץ במודול Code נוסף בתרחיש 8745278. מקבל input = {leads} (הטקסט של מודול 2, שורה לכל רשומה ב-148094 מהשלבים 1, 7 ו-15)
// ומחזיר סיכום השאלון לפי יום ומשווק, בלי טלפונים, בלי שמות ובלי טקסט חופשי.
// שורה: stage|first_seen|marketer|phone|t?|q1|q2|q3|q4|q5|q6|quiz_done|quiz_skipped|quiz_pct  (q1-q6: נוסח התשובה; "אחר: ..." = אחר)
// פלט B2: "#q1" ואז שורה לכל יום+משווק: date \t mk \t started \t done \t skipped \t q1 \t ... \t q6, כש-qN = ספירות לפי סדר האפשרויות, האחרונה = אחר.
const START = "2026-12-15";
const OPTS = [
  ["שכיר/ה.", "עצמאי/ת או בעל/ת עסק.", "בתקופת מעבר או בחיפוש אחר כיוון מקצועי חדש."],
  ["אני מודע לשינויים, אבל עדיין לא יודע כיצד למנף אותם לטובתי.", "אני עוקב אחרי ההתפתחויות ומחפש דרכים להשתלב בעולם הזה.", "אני כבר משתמש בחלק מהכלים ורוצה ללמוד כיצד להפוך אותם להזדמנות כלכלית.", "אני עדיין לא מספיק חשוף לתחום ומעוניין להכיר אותו."],
  ["עדיין לא השתתפתי בתהליך מקצועי בתחום.", "למדתי באופן עצמאי, דרך תכנים והדרכות באינטרנט.", "השתתפתי בעבר בקורס או בתהליך הכשרה מקצועי.", "עברתי בעבר תהליך של ליווי אישי."],
  ["ידע מקצועי והיכרות עם הכלים הטכנולוגיים הנכונים.", "שיטה מסודרת ותוכנית עבודה ברורה שאוכל ליישם.", "ליווי מקצועי שיעזור לי להתקדם ולהימנע מטעויות."],
  ["לבנות אפיק הכנסה נוסף לצד העיסוק הנוכחי שלי.", "לייצר יותר גמישות, עצמאות ושליטה בזמן שלי.", "לבנות פעילות עצמאית שתוכל בעתיד להפוך למקור ההכנסה המרכזי שלי."],
  ["בין חצי שעה לשעה ביום.", "בין שעה לשעתיים ביום.", "יותר משעתיים ביום.", "עדיין לא בטוח, תלוי באופי הפעילות."]
];
const MK = m => { m = String(m || "").toLowerCase().trim();
  if (m === "rachel" || m === "רחל") return "rachel"; if (m === "amir" || m === "אמיר") return "amir";
  if (m === "galba" || m === "gal" || m === "גל") return "gal"; if (m === "karlen" || m === "karlin" || m === "קרלין") return "karlen";
  if (m === "rami" || m === "רמי") return "rami"; if (m === "yahel" || m === "יהל") return "yahel"; if (m === "yehudit" || m === "יהודית") return "yehudit";
  if (m === "yosef" || m === "יוסף") return "yosef"; if (m === "shahar" || m === "shacharca" || m === "שחר") return "shahar"; if (m === "shira" || m === "שירה") return "shira"; if (m === "ben" || m === "בן") return "ben"; /* 20.12: הוצאות של בן */ if (m === "haim" || m === "חיים") return "haim"; if (m === "oleg" || m === "אולג") return "oleg"; /* ב179 */ return "other"; };
const norm = s => String(s || "").trim().replace(/\s+/g, " ").replace(/[.׃:]+$/, "");
const idx = (q, a) => { a = norm(a); if (!a) return -1; const o = OPTS[q]; for (let i = 0; i < o.length; i++) if (norm(o[i]) === a) return i; return o.length; /* אחר / לא מזוהה */ };
const G = {}, g = (d, m) => G[d + "\t" + m] || (G[d + "\t" + m] = { s: 0, d: 0, k: 0, q: OPTS.map(o => new Array(o.length + 1).fill(0)) });
const seen = new Set(); let rows = 0;
for (const l of String(input.leads || "").split("\n")) { const a = l.split("|"); if (a.length < 14 || a[0].trim() !== "15") continue;
  const d = a[1].trim().slice(0, 10); if (!/^\d{4}-\d{2}-\d{2}$/.test(d) || d < START) continue; if ((a[4] || "").trim()) continue; /* ליד בדיקה */
  const ph = String(a[3] || "").replace(/\D/g, "").slice(-9); if (!ph || seen.has(ph)) continue; seen.add(ph); rows++;
  const o = g(d, MK(a[2])); o.s++; if (a[11].trim() === "yes") o.d++; else if (a[12].trim() === "yes") o.k++;
  for (let q = 0; q < 6; q++) { const i = idx(q, a[5 + q]); if (i >= 0) o.q[q][i]++; } }
const out = Object.keys(G).sort().map(k => { const o = G[k]; return [k, o.s, o.d, o.k].concat(o.q.map(c => c.join(","))).join("\t"); });
const now = new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 16);
return { data: ["#q1", "quiz_rows\t" + rows].concat(out).join("\n"), updated: now };
