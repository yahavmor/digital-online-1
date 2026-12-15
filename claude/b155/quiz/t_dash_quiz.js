// ב155.2: בדיקת כרטיס השאלון בדשבורד הלידים (נייד). שימוש: node t_dash_quiz.js <dashboard.html> [shot.png]
const { chromium, devices } = require("playwright"), fs = require("fs");
const [FILE, SHOT] = process.argv.slice(2); let n = 0, f = 0;
const ok = (m, c, d) => { n++; if (!c) f++; console.log((c ? "ok  " : "FAIL") + " " + m + (c ? "" : "  <- " + JSON.stringify(d).slice(0, 600))) };
const il = off => new Date(Date.now() - off * 864e5).toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 10);
const nowIL = () => new Date().toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 16);
const gv = (upd, data) => "/*O_o*/\ngoogle.visualization.Query.setResponse(" + JSON.stringify({ version: "0.6", status: "ok", table: { cols: [{ id: "A" }, { id: "B" }], rows: [{ c: [{ v: "updated" }, { v: upd }] }, { c: [{ v: "data" }, { v: data }] }] } }) + ");";
async function page(b, lead, quiz, qstatus) { const c = await b.newContext({ ...devices["iPhone 13"] }); const errs = [], hits = [];
  await c.route("**/*", r => { const u = r.request().url();
    if (u.startsWith("https://local.test/")) return r.fulfill({ status: 200, contentType: "text/html; charset=utf-8", body: fs.readFileSync(FILE) });
    if (u.includes("/gviz/tq")) { const tab = decodeURIComponent((u.match(/sheet=([^&]+)/) || [])[1] || ""); hits.push(tab);
      if (tab === "Quiz") return r.fulfill({ status: qstatus || 200, contentType: "text/javascript", body: quiz });
      return r.fulfill({ status: 200, contentType: "text/javascript", body: lead }); }
    if (u.includes("fonts.g")) return r.fulfill({ status: 200, body: "" });
    return r.abort() });
  const p = await c.newPage(); p.on("pageerror", e => errs.push(e.message)); await p.goto("https://local.test/dashboard.html"); await p.waitForTimeout(800); return { c, p, errs, hits } }
const tiles = (p, sel) => p.$$eval(sel + " .t", ts => ts.map(t => [t.querySelector(".k").textContent, t.querySelector(".v").textContent, (t.querySelector(".s") || {}).textContent || ""]));
(async () => { const b = await chromium.launch(); const T = il(0), OLD = il(3);
  const lead = gv(nowIL(), ["#v1", "spend_rows\t1", "sales_rows\t0", `${T}\trami\t5\t2\t100\t0`].join("\n"));
  // 1. יש תשובות: 15.12 רמי 4 פתחו / 2 סיימו / 1 דילג; היום קרלין 1 פתח וסיים
  const quiz = gv(nowIL(), ["#q1", "quiz_rows\t5",
    `${OLD}\trami\t4\t2\t1\t3,1,0,0\t1,0,1,0,1\t0,2,0,1,0\t1,1,1,0\t0,3,0,0\t0,1,1,0,0`,
    `${T}\tkarlen\t1\t1\t0\t0,0,1,0\t0,0,0,1,0\t1,0,0,0,0\t0,0,1,0\t0,0,1,0\t0,0,0,1,0`].join("\n"));
  { const { c, p, errs, hits } = await page(b, lead, quiz);
    ok("both tabs fetched (LeadFunnel + Quiz)", hits.includes("LeadFunnel") && hits.includes("Quiz"), hits);
    const order = await p.$$eval("#out > section", ss => ss.map(s => s.className));
    ok("quiz card right after the summary, before marketer cards", order[0] === "card sum" && order[1] === "card qz" && /data-mk|card$/.test(order[2] || ""), order);
    const Tq = await tiles(p, "#quiz");
    const sinceStart = OLD >= "2026-11-22";
    ok("since start: opened 5, finished 3 (60%), skipped 1 + 1 stopped midway", Tq[0][1] === "5" && Tq[1][1] === "3" && /60%/.test(Tq[1][2]) && Tq[2][1] === "1" && /ועוד 1 עצרו/.test(Tq[2][2]), Tq);
    const q1 = await p.$$eval("#quiz h3", hs => hs.map(h => h.textContent));
    ok("6 question headings, numbered, short labels", q1.length === 6 && q1[0] === "1. העיסוק כיום" && q1[5] === "6. זמן ביום ללמידה ולבנייה", q1);
    const rows = await p.$$eval("#quiz .row", rs => rs.map(r => [r.children[0].textContent, r.children[1].textContent.replace(/\s+/g, " ")].join(" ").trim()));
    ok("q1 rows: שכיר 3 (60%), עצמאי 1 (20%), מעבר 1 (20%); no empty 'אחר' row", rows[0] === "שכיר/ה 3 (60%)" && rows[1] === "עצמאי/ת או בעל/ת עסק 1 (20%)" && rows[2] === "בתקופת מעבר / מחפש כיוון 1 (20%)" && !/^אחר/.test(rows[3]), rows.slice(0, 4));
    ok("q2 shows אחר 1 when counted", rows.some(r => r === "אחר 1 (25%)"), rows);
    const w = await p.$eval("#quiz .row .bar i", e => e.style.width); ok("bar width = percent", w === "60%", w);
    await p.click('[data-p="today"]'); await p.waitForTimeout(100);
    const Tt = await tiles(p, "#quiz"); ok("today: only karlen -> opened 1, finished 1 (100%), skipped 0", Tt[0][1] === "1" && Tt[1][1] === "1" && /100%/.test(Tt[1][2]) && Tt[2][1] === "0", Tt);
    ok("lead tiles unchanged by the quiz card (today: 5 leads, 2 hot)", (await tiles(p, ".card.sum"))[1][1] === "5" && (await tiles(p, ".card.sum"))[3][1] === "2", await tiles(p, ".card.sum"));
    const body = await p.innerText("body");
    ok("no phones / free text / technical words", !/05\d{8}|q1|quiz|Quiz|stage|Make/i.test(body), body.match(/05\d{8}|q1|quiz|stage|Make/i));
    ok("no horizontal scroll on phone", await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), "");
    ok("no JS errors", !errs.length, errs);
    await p.click('[data-p="all"]'); await p.waitForTimeout(100); if (SHOT) await p.screenshot({ path: SHOT, fullPage: true }); await c.close() }
  // 2. אין תשובות / כישלון טעינה - הכרטיס לא שובר את הדף
  { const { c, p, errs } = await page(b, lead, gv(nowIL(), "#q1\nquiz_rows\t0"));
    ok("empty quiz -> 'עוד אין תשובות', lead cards still render", /עוד אין תשובות/.test(await p.textContent("#quiz")) && (await tiles(p, ".card.sum"))[1][1] === "5" && !errs.length, [await p.textContent("#quiz"), errs]); await c.close() }
  { const { c, p, errs } = await page(b, lead, "x", 500);
    ok("quiz load failure -> message inside the card only; leads fine; no JS errors", /לא הצלחנו לטעון את תשובות/.test(await p.textContent("#quiz")) && (await tiles(p, ".card.sum"))[1][1] === "5" && !errs.length, [await p.textContent("#quiz"), errs]); await c.close() }
  console.log("TOTAL", n - f + "/" + n); await b.close(); process.exit(f ? 1 : 0) })();
