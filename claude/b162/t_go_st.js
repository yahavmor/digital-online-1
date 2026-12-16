// ב162: בדיקה ש-go.html מעביר את utm_content=st_dXXa/b (ואת שאר ה-UTM) לכתובת של a5s2. שימוש: node t_go_st.js
const { chromium } = require("playwright"), fs = require("fs"), path = require("path");
(async () => { const b = await chromium.launch(); const c = await b.newContext(); let n = 0, f = 0;
  const ok = (m, cnd, d) => { n++; if (!cnd) f++; console.log((cnd ? "ok  " : "FAIL") + " " + m + (cnd ? "" : "  <- " + d)) };
  await c.route("**/*", r => { const u = new URL(r.request().url());
    if (u.pathname.endsWith("/go.html")) return r.fulfill({ status: 200, contentType: "text/html; charset=utf-8", body: fs.readFileSync(path.join(__dirname, "../../nlp/go.html")) });
    return r.fulfill({ status: 200, contentType: "text/html", body: "<title>dest</title>ok" }) });
  for (const v of ["st_d01a", "st_d01b", "st_d07"]) {
    const p = await c.newPage(); await p.goto("https://local.test/nlp/go.html?utm_source=instagram&utm_medium=bio&utm_campaign=story&utm_content=" + v); await p.waitForTimeout(400);
    const u = new URL(p.url()); const q = u.searchParams;
    ok(v + ": lands on a5s2", u.pathname.endsWith("/a5s2.html"), u.href);
    ok(v + ": utm_content kept = " + v, q.get("utm_content") === v, u.search);
    ok(v + ": utm_campaign=story, route=ig_org, go=1, exp=a5s_v2", q.get("utm_campaign") === "story" && q.get("route") === "ig_org" && q.get("go") === "1" && q.get("exp") === "a5s_v2", u.search);
    await p.close(); }
  await b.close(); console.log("TOTAL " + (n - f) + "/" + n); process.exit(f ? 1 : 0) })();
