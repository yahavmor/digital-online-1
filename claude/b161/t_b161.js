// ב161: אריח "ליד חם מאוד" בכרטיס השאלון. שימוש: node t_b161.js <dashboard.html> [shot.png]
const { chromium, devices } = require("playwright"), fs = require("fs");
const [FILE, SHOT] = process.argv.slice(2); let n = 0, f = 0;
const ok = (m, c, d) => { n++; if (!c) f++; console.log((c ? "ok  " : "FAIL") + " " + m + (c ? "" : "  <- " + JSON.stringify(d).slice(0, 400))) };
const il = off => new Date(Date.now() - off * 864e5).toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 10);
const gv = (data) => "/*O_o*/\ngoogle.visualization.Query.setResponse(" + JSON.stringify({ version: "0.6", status: "ok", table: { cols: [{ id: "A" }, { id: "B" }], rows: [{ c: [{ v: "updated" }, { v: "2026-12-16 12:00" }] }, { c: [{ v: "data" }, { v: data }] }] } }) + ");";
(async () => { const b = await chromium.launch(); const T = il(0);
  const lead = gv(["#v1", "spend_rows\t1", "sales_rows\t0", `${T}\trami\t5\t2\t100\t0`].join("\n"));
  for (const [done, label] of [[2, "with hot"], [0, "none hot"]]) {
    const quiz = gv(["#q1", "quiz_rows\t4", `${T}\trami\t4\t${done}\t1\t3,1,0,0\t1,0,1,0,1\t0,2,0,1,0\t1,1,1,0\t0,3,0,0\t0,1,1,0,0`].join("\n"));
    const c = await b.newContext({ ...devices["iPhone 13"] }); const errs = [];
    await c.route("**/*", r => { const u = r.request().url();
      if (u.startsWith("https://local.test/")) return r.fulfill({ status: 200, contentType: "text/html; charset=utf-8", body: fs.readFileSync(FILE) });
      if (u.includes("/gviz/tq")) return r.fulfill({ status: 200, contentType: "text/javascript", body: /sheet=Quiz/.test(u) ? quiz : lead });
      return r.abort() });
    const p = await c.newPage(); p.on("pageerror", e => errs.push(e.message)); await p.goto("https://local.test/dashboard.html"); await p.waitForTimeout(800);
    const t = await p.$$eval("#quiz .t", ts => ts.map(x => [x.querySelector(".k").textContent, x.querySelector(".v").textContent, x.querySelector(".v").className, (x.querySelector(".s") || {}).textContent || ""]));
    ok(label + ": tile label = 🔥 ליד חם מאוד - מילאו את כל השאלון", t[1] && t[1][0] === "🔥 ליד חם מאוד - מילאו את כל השאלון", t);
    ok(label + ": value " + done + (done ? " green, 50% of opened" : ", not green"), t[1] && t[1][1] === String(done) && (done ? /good/.test(t[1][2]) && /50%/.test(t[1][3]) : !/good/.test(t[1][2])), t);
    ok(label + ": explanation mentions hot lead", await p.$eval("#quiz .why", e => /ליד חם מאוד/.test(e.textContent)), null);
    ok(label + ": no JS errors", errs.length === 0, errs);
    if (SHOT && done) await p.locator("#quiz").screenshot({ path: SHOT });
    await c.close(); }
  await b.close(); console.log("TOTAL " + (n - f) + "/" + n); process.exit(f ? 1 : 0) })();
