// ב140: סגירת ניסוי ב132 - 100% לגרסה 2. node t_close.js <go.html> <a5s.html> <a5s2.html>
const {chromium,devices}=require("playwright"),fs=require("fs");const [GO,A5S,A5S2]=process.argv.slice(2);
let n=0,f=0;const ok=(m,c,i)=>{n++;if(!c){f++;console.log("FAIL",m,JSON.stringify(i)||"")}else console.log("ok  ",m)};
(async()=>{const br=await chromium.launch();
async function ctx(){const c=await br.newContext({...devices["iPhone 13"]});
 await c.route("**/*",r=>{const u=new URL(r.request().url());
  if(u.hostname==="funnel.digitalonline.co.il"){const h=u.pathname.endsWith("go.html")?GO:u.pathname.endsWith("a5s2.html")?A5S2:u.pathname.endsWith("a5s.html")?A5S:null;
   if(h)return r.fulfill({status:200,contentType:"text/html; charset=utf-8",body:fs.readFileSync(h,"utf8")});return r.fulfill({status:204,body:""})}
  if(u.hostname.endsWith("make.com"))return r.fulfill({status:200,body:"ok"});return r.fulfill({status:200,contentType:"text/javascript",body:""})});
 return c}
async function land(c,url,pre){const p=await c.newPage();const errs=[];p.on("pageerror",e=>errs.push(e.message));
 if(pre){await p.goto("https://funnel.digitalonline.co.il/nlp/a5s2.html?x=0",{waitUntil:"commit"});await p.evaluate(v=>localStorage.setItem("nlp_v2",v),pre)}
 await p.goto("https://funnel.digitalonline.co.il/nlp/"+url,{waitUntil:"load"});await p.waitForTimeout(300);
 const u=new URL(p.url());const r={page:u.pathname.split("/").pop(),exp:u.searchParams.get("exp"),v:await p.evaluate(()=>document.documentElement.dataset.variant),qs:u.search,hash:u.hash,ls:await p.evaluate(()=>localStorage.getItem("nlp_v2")),errs};await p.close();return r}
// 1. go.html: 20 דפדפנים חדשים - כולם לגרסה 2
let b=0,e=0;for(let i=0;i<20;i++){const c=await ctx();const r=await land(c,"go.html?utm_source=facebook&utm_medium=paid&utm_campaign=lenatzeach_w40&utm_content=w2_ben&aff=");
 if(r.page==="a5s2.html"&&r.exp==="a5s_v2"&&r.v==="a5s2"&&r.ls==="1")b++;e+=r.errs.length;
 if(i===0)ok("go.html: go=1 ו-utm נשמרים, בלי v2 בכתובת",/go=1/.test(r.qs)&&/utm_content=w2_ben/.test(r.qs)&&!/v2=/.test(r.qs),r.qs);await c.close()}
ok("go.html: 20 דפדפנים חדשים כולם ב-a5s2 עם exp=a5s_v2",b===20,{b});ok("go.html: בלי שגיאות JS",e===0,{e});
// 2. מי ששובץ קודם ל-v1 (nlp_v2=0 בדפדפן) - עובר לגרסה 2
{const c=await ctx();const r=await land(c,"go.html?utm_source=facebook&utm_medium=paid",null);await c.close();
 const c2=await ctx();const r2=await land(c2,"go.html?utm_source=facebook&utm_medium=paid","0");ok("go.html: דפדפן שהיה ב-v1 עובר ל-a5s2 ו-nlp_v2=1",r2.page==="a5s2.html"&&r2.exp==="a5s_v2"&&r2.ls==="1",r2);await c2.close();
 const c3=await ctx();const r3=await land(c3,"a5s.html?utm_source=facebook&utm_medium=paid&utm_campaign=lenatzeach_w40","0");ok("a5s ישיר: דפדפן שהיה ב-v1 עובר ל-a5s2",r3.page==="a5s2.html"&&r3.exp==="a5s_v2"&&/utm_campaign=lenatzeach_w40/.test(r3.qs),r3);await c3.close()}
// 3. קישור ישיר ל-a5s.html (W40, משווקים, מיילים) - לגרסה 2, כולל עוגן
b=0;for(let i=0;i<10;i++){const c=await ctx();const r=await land(c,"a5s.html?utm_source=facebook&utm_medium=paid&utm_campaign=lenatzeach_w40&utm_content=w2_ben");
 if(r.page==="a5s2.html"&&r.exp==="a5s_v2"&&/utm_content=w2_ben/.test(r.qs)&&!/v2=/.test(r.qs))b++;await c.close()}
ok("a5s ישיר: 10 דפדפנים כולם ב-a5s2 עם exp=a5s_v2 ו-utm",b===10,{b});
{const c=await ctx();const r=await land(c,"a5s.html?aff=rami&utm_medium=affiliate#offer");ok("a5s ישיר עם aff ועוגן: a5s2 עם aff ו-#offer",r.page==="a5s2.html"&&/aff=rami/.test(r.qs)&&r.hash==="#offer",r);await c.close()}
{const c=await ctx();const r=await land(c,"go.html?utm_source=mail#offer");ok("go.html עם עוגן: a5s2 עם #offer",r.page==="a5s2.html"&&r.hash==="#offer",r);await c.close()}
// 4. v2=0 (בדיקות בלבד) משאיר בגרסה 1; a5s2 ישיר נשאר; ig_org ו-cold לא נוגעים
{const c=await ctx();const r=await land(c,"go.html?v2=0&internal=1");ok("go.html?v2=0: נשאר ב-a5s עם exp=a5s_v1, בלי v2 בכתובת הסופית",r.page==="a5s.html"&&r.exp==="a5s_v1"&&!/v2=/.test(r.qs)&&r.ls==="0",r);
 const r2=await land(c,"go.html?internal=1");ok("אחרי v2=0, ביקור רגיל חוזר ל-a5s2 (אין דביקות ל-v1)",r2.page==="a5s2.html"&&r2.exp==="a5s_v2",r2);await c.close()}
{const c=await ctx();const r=await land(c,"a5s.html?v2=0&internal=1");ok("a5s.html?v2=0: נשאר ב-a5s עם exp=a5s_v1",r.page==="a5s.html"&&r.exp==="a5s_v1"&&!/v2=/.test(r.qs),r);await c.close()}
{const c=await ctx();const r=await land(c,"a5s2.html?utm_source=x");ok("a5s2 ישיר: נשאר ב-a5s2, בלי שגיאות",r.page==="a5s2.html"&&r.v==="a5s2"&&r.errs.length===0,r);await c.close()}
{const c=await ctx();const r=await land(c,"go.html?utm_source=instagram&utm_medium=bio");ok("ig_org: route=ig_org נשמר ומגיע לגרסה 2 (כמו היום דרך a5s)",r.page==="a5s2.html"&&/route=ig_org/.test(r.qs),r);await c.close()}
{const c=await ctx();const r=await land(c,"a5s.html?exp=cold_2211&utm_campaign=lenatzeach_cold");ok("exp=cold_2211 נשמר במעבר לגרסה 2",r.exp==="cold_2211",r);await c.close()}
await br.close();console.log(`\n${n-f}/${n} passed`);process.exit(f?1:0)})();
