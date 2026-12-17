// ב163: כרטיס "שיעור DM" בדשבורד. שימוש: node t_dash163.js <dashboard.html> [shot.png]
const { chromium } = require("playwright"), fs = require("fs");
const [FILE, SHOT] = process.argv.slice(2); let n = 0, f = 0;
const ok = (m, c, d) => { n++; if (!c) f++; console.log((c ? "ok  " : "FAIL") + " " + m + (c ? "" : "  <- " + JSON.stringify(d).slice(0, 400))) };
const now = new Date(Date.now() - 36e5), ts = new Date(now).toLocaleString("sv-SE", { timeZone: "Asia/Jerusalem" }).slice(0, 19);
const COLS = ["ts","ev","variant","sid","sec_on_page","max_section","sections","max_scroll_pct","qs","at_section","section","name","video","cta","checkout_started","depth","vid","dev","nv","act","x"];
const row = (o) => COLS.map(k => o[k] || (k === "ts" ? ts : "")).join("\t");
const L = (sid, ev, c, x) => row({ ev, variant: "lesson_dm", sid, qs: "mc=111&utm_source=instagram&utm_medium=dm&utm_campaign=lesson_dm&utm_content=" + c, vid: "v" + sid, dev: "mobile", x: x || "mc=111" });
const S = (sid, ev, qs) => row({ ev, variant: "a5s", sid, qs, vid: "v" + sid, dev: "mobile" });
const rows = [
  L("L1", "ldm_view", "msg3"), L("L1", "ldm_play", "msg3"), L("L1", "ldm_25", "msg3"), L("L1", "ldm_50", "msg3"), L("L1", "ldm_90", "msg3"), L("L1", "ldm_offer", "msg3"),
  L("L2", "ldm_view", "msg4"), L("L2", "ldm_play", "msg4"), L("L2", "ldm_view", "msg4"),
  L("L3", "ldm_view", "msg3", "mc=222;int=1"), // ביקור פנימי - לא נספר
  S("S1", "view", "utm_source=instagram&utm_medium=dm&utm_campaign=lesson_dm&utm_content=offer&mc=111&go=1"), S("S1", "checkout_view", "utm_source=instagram&utm_medium=dm&utm_campaign=lesson_dm&utm_content=offer&mc=111&go=1"), S("S1", "thanks_view", "utm_source=instagram&utm_medium=dm&utm_campaign=lesson_dm&utm_content=offer&mc=111&go=1"),
  S("S2", "view", "utm_source=instagram&utm_medium=bio&utm_campaign=bio_dec&go=1"), // קמפיין אחר - לא נספר
].join("\n");
(async () => { const b = await chromium.launch();
  for (const [data, label] of [[rows, "with data"], ["", "empty"]]) {
    const c = await b.newContext({ viewport: { width: 1200, height: 900 } }); const errs = [];
    await c.route("**/*", r => { const u = r.request().url();
      if (u.startsWith("https://local.test/")) return r.fulfill({ status: 200, contentType: "text/html; charset=utf-8", body: fs.readFileSync(FILE) });
      if (u.includes("action=rows")) return r.fulfill({ status: 200, contentType: "text/plain", body: data });
      if (u.includes("action=spend")) return r.fulfill({ status: 200, contentType: "text/plain", body: "date\tspend\n" });
      return r.abort() });
    const p = await c.newPage(); p.on("pageerror", e => errs.push(e.message)); await p.goto("https://local.test/dashboard.html#ov"); await p.waitForTimeout(1200);
    await p.evaluate(() => { const bt = document.querySelector('#range button[data-r="7"]'); if (bt) bt.click(); }); await p.waitForTimeout(400);
    ok(label + ": panel exists with title", await p.$eval("#ldm h2", e => e.textContent).catch(() => "") === "שיעור DM (ב163)", null);
    if (data) {
      const t = await p.$$eval("#ldmTiles .tile", ts => ts.map(x => [x.querySelector(".k").textContent, x.querySelector(".v").textContent, x.querySelector(".d").textContent]));
      const want = { "כניסות לשיעור": "2", "הפעילו": "2", "הגיעו ל-50%": "1", "הגיעו ל-90%": "1", "לחצו על ההצעה": "1", "דף המכירה": "1", "קופה": "1", "רכישות": "1" };
      const got = Object.fromEntries(t.map(x => [x[0], x[1]]));
      ok("tiles: 2 views (int=1 excluded), 2 plays, 1×50/90/offer, sales 1/1/1", JSON.stringify(got) === JSON.stringify(want), got);
      ok("tile 90%: 50% of plays", (t.find(x => x[0] === "הגיעו ל-90%") || [])[2] === "50% מההפעלות", t);
      const tr = await p.$$eval("#ldmTable tbody tr", rs => rs.map(r => [...r.querySelectorAll("td")].map(td => td.textContent.trim())));
      ok("table rows: msg3, msg4, offer + total", tr.length === 4 && tr.map(r => r[0]).join("|") === "msg3|msg4|offer|סה\"כ", tr);
      const m3 = tr[0]; ok("msg3: 1 view, play 100%, 90% 100%, offer 100%, no sales", m3[1] === "1" && /^100%/.test(m3[2]) && /^100%/.test(m3[3]) && /^100%/.test(m3[4]) && m3[5] === "0", m3);
      const of = tr[2]; ok("offer: 0 lesson views, sales 1, checkout 100%, buy 100%", of[1] === "0" && of[5] === "1" && /^100%/.test(of[6]) && /^100%/.test(of[7]), of);
      ok("no subscriber id or mc shown", !/111|222|mc=/.test(await p.$eval("#ldm", e => e.textContent)), null);
      ok("videos table unaffected (no utm_id rows)", /אין עדיין כניסות ממודעות Meta/.test(await p.$eval("#ovVideos", e => e.textContent)), null);
      if (SHOT) await p.locator("#ldm").screenshot({ path: SHOT });
    } else {
      ok("empty: friendly message", /עוד אין כניסות לשיעור ה-DM/.test(await p.$eval("#ldmTable", e => e.textContent)), null);
      ok("empty: tiles show 0", (await p.$$eval("#ldmTiles .tile .v", vs => vs.map(v => v.textContent))).every(v => v === "0"), null);
    }
    ok(label + ": no JS errors", errs.length === 0, errs);
    await c.close(); }
  await b.close(); console.log("TOTAL " + (n - f) + "/" + n); process.exit(f ? 1 : 0) })();
