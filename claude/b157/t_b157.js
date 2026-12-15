// ב157: החלק הראשון של a5s2 לפי שם המודעה. node t_b157.js <work/a5s2.html> [shots]
const {chromium,devices}=require("playwright"),fs=require("fs");const [P,SHOTS]=process.argv.slice(2);
let n=0,f=0;const ok=(m,c,i)=>{n++;if(!c){f++;console.log("FAIL",m,JSON.stringify(i)||"")}else console.log("ok  ",m)};
const ORIG=fs.readFileSync("/home/user/digital-online-1/nlp/a5s2.html","utf8");
(async()=>{const br=await chromium.launch();
async function page(qs){const c=await br.newContext({...devices["iPhone 13"]});const errs=[],track=[];
 await c.route("**/*",r=>{const u=new URL(r.request().url());
  if(u.hostname==="funnel.digitalonline.co.il"){if(u.pathname.endsWith("a5s2.html"))return r.fulfill({status:200,contentType:"text/html; charset=utf-8",body:fs.readFileSync(P,"utf8")});
   if(/\.(webp|jpg|png|svg|mp4)$/.test(u.pathname)){try{const ext=u.pathname.split(".").pop(),ct={svg:"image/svg+xml",webp:"image/webp",jpg:"image/jpeg",png:"image/png",mp4:"video/mp4"}[ext];return r.fulfill({status:200,contentType:ct,body:fs.readFileSync("/home/user/digital-online-1/nlp"+u.pathname.replace(/^\/nlp/,""))})}catch(e){return r.fulfill({status:204,body:""})}}
   return r.fulfill({status:204,body:""})}
  if(u.hostname.endsWith("make.com")){const b=r.request().postData()||"";if(u.pathname.includes("axjt5wu2"))track.push(Object.fromEntries(new URLSearchParams(b)));return r.fulfill({status:200,body:"ok"})}
  return r.fulfill({status:200,contentType:"text/javascript",body:""})});
 const p=await c.newPage();p.on("pageerror",e=>errs.push(e.message));await p.addInitScript(()=>{try{localStorage.setItem("nlp_int","1")}catch(e){}});
 await p.goto("https://funnel.digitalonline.co.il/nlp/a5s2.html?internal=1&claude=b157"+(qs?"&"+qs:""),{waitUntil:"load"});await p.waitForTimeout(900);
 const st=await p.evaluate(()=>({h1:document.querySelector('[data-b157="h1"]').textContent.trim(),sub:document.querySelector('[data-b157="sub"]').textContent.trim(),
   ident:[...document.querySelectorAll('[data-b157="ident"] li')].map(e=>e.textContent),cta:document.querySelector('[data-cta="hero_main"] .ct-t').textContent.trim(),
   key:document.documentElement.getAttribute("data-b157"),hero:window.__b157,ov:document.documentElement.scrollWidth>document.documentElement.clientWidth,
   h1px:getComputedStyle(document.querySelector("h1.promise")).fontSize}));
 return {c,p,errs,track,st}}
// מה לא השתנה: שאר הדף זהה חוץ מההדר (sec 1) ושורת xstr
{const strip=s=>s.replace(/<header class="hero9"[\s\S]*?<\/header>(\n<script>\/\* ב157[\s\S]*?<\/script>)?/,"HDR").replace(/ if\(window\.__b157\) p\.x=\(p\.x\?p\.x\+";":""\)\+"hero="\+window\.__b157;/,"");
 ok("שאר הדף זהה למקור (מחוץ להדר)",strip(ORIG)===strip(fs.readFileSync(P,"utf8")));}
// 1. ברירת מחדל (בלי utm_content)
{const X=await page("");ok("ברירת מחדל: כותרת א",/זה לא אתה שמחליט/.test(X.st.h1)&&/האוטומט/.test(X.st.h1),X.st.h1);
 ok("4 שורות פתיחה, האחרונה מודגשת",X.st.ident.length===4&&/אותו אוטומט/.test(X.st.ident[3]),X.st.ident);
 ok("כפתור ראשון: נוסח חדש + מחיר",/לנצח את האוטומט/.test(X.st.cta)&&/297/.test(X.st.cta),X.st.cta);
 ok("hero=a באירוע view",X.track.some(t=>t.ev==="view"&&/hero=a/.test(t.x)),X.track.filter(t=>t.ev==="view").map(t=>t.x));
 ok("בלי גלילה אופקית",!X.st.ov);ok("בלי שגיאות JS",X.errs.length===0,X.errs);
 if(SHOTS)await X.p.screenshot({path:SHOTS+"/default_a.png"});await X.c.close()}
// 2. אפשרויות ב ו-ג (לבחירת בן) דרך b157=
for(const k of ["b","c"]){const X=await page("b157="+k);ok("אפשרות "+k+" מוצגת",X.st.key===k&&X.st.hero===k&&X.st.h1.length>10,X.st);if(SHOTS)await X.p.screenshot({path:SHOTS+"/default_"+k+".png"});await X.c.close()}
// 3. לפי שם המודעה
const ADS={m79_old1:/זה לא אתה\. זה האוטומט/,m79_old2:/מי באמת מחליט/,m79_old3:/אין לך כוח לפעול/,m79_01:/הפחד מוכר לך תירוצים/,m79_02:/הטמעה כן/,m79_03:/רק הרגש השתנה/,m79_04:/הגישה באה לפני הכישרון/,m79_07:/מהישרדות לחזון/,m79_08:/כל הצדקה עולה לך/};
for(const [k,re] of Object.entries(ADS)){const X=await page("utm_source=instagram&utm_medium=paid&utm_campaign=m79_sales_lab&utm_content="+k);
 ok(k+": כותרת ממשיכה את הרילס",re.test(X.st.h1)&&X.st.key===k,X.st.h1);
 ok(k+": פתיחה וכפתור כמו ברירת המחדל",X.st.ident.length===4&&/לנצח את האוטומט/.test(X.st.cta));
 ok(k+": hero="+k+" ב-view",X.track.some(t=>t.ev==="view"&&t.x.includes("hero="+k)));
 ok(k+": בלי שגיאות JS ובלי גלילה",X.errs.length===0&&!X.st.ov,X.errs);
 if(SHOTS)await X.p.screenshot({path:SHOTS+"/"+k+".png"});await X.c.close()}
// 4. מודעה שעוד אין לה טקסט (m79_09), ערך זבל, ומודעה ישנה (w2_ben) -> ברירת מחדל
for(const q of ["utm_content=m79_09","utm_content=%3Cb%3Ex","utm_content=w2_ben"]){const X=await page(q);
 ok(q+" -> ברירת מחדל",X.st.key===null&&X.st.hero==="a"&&/זה לא אתה שמחליט/.test(X.st.h1),[X.st.key,X.st.h1]);ok(q+": בלי שגיאות",X.errs.length===0,X.errs);await X.c.close()}
// 5. אותיות גדולות בשם המודעה
{const X=await page("utm_content=M79_02");ok("M79_02 (אותיות גדולות) -> m79_02",X.st.key==="m79_02",X.st.key);await X.c.close()}
await br.close();console.log(`\n${n-f}/${n} passed`);process.exit(f?1:0)})();
