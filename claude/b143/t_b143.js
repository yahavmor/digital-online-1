// ב143: ניסוי חצי-חצי אחרי טופס דף הלידים. הכול מדומה (שום בקשה לא יוצאת).
// node t_b143.js <dir with landing_option2.html (patched), landing_option2_call.html, pixels.js, params.js, marketers.json>
const {chromium,devices}=require("playwright"),fs=require("fs");const D=process.argv[2];
const CALL="ec63y3j4ti1tesk2a7yfkfxijkt56m89",INGEST="9nycxwodyby36g30ezp05idn0rqihnlh",ALERT="78f809msf3m36h2r8g2q4s6khabqj8vs";
const MJ=JSON.parse(fs.readFileSync(D+"/marketers.json","utf8"));let fails=0;const ok=(n,c,x)=>{console.log((c?"ok   ":"FAIL ")+n+(c?"":"  <- "+JSON.stringify(x)));if(!c)fails++};
const file=n=>fs.readFileSync(D+"/"+n,"utf8");
(async()=>{const br=await chromium.launch();
const mp4={fail:null};
const ctx=async()=>{const c=await br.newContext({...devices["iPhone 13"]});const errs=[],posts=[];mp4.fail=null;
 await c.route("**/*",r=>{const u=new URL(r.request().url());
  if(u.hostname==="funnel.digitalonline.co.il"){
   if(u.pathname.endsWith("/landing_option2.html"))return r.fulfill({status:200,contentType:"text/html; charset=utf-8",body:file("landing_option2.html")});
   if(u.pathname.endsWith("/landing_option2_call.html"))return r.fulfill({status:200,contentType:"text/html; charset=utf-8",body:file("landing_option2_call.html")});
   if(/^\/shared\/(pixels|params)\.js$/.test(u.pathname))return r.fulfill({status:200,contentType:"text/javascript",body:file(u.pathname.split("/").pop())});
   if(u.pathname==="/marketers/marketers.json")return r.fulfill({status:200,contentType:"application/json",body:JSON.stringify(MJ)});
   if(/\.mp4$/.test(u.pathname)){mp4.fail=()=>r.fulfill({status:404,body:""}).catch(()=>{});return}  /* בקשת הסרטון מוחזקת; mp4.fail() מכשיל אותה - לבדיקת הנפילה למקום השמור */
   if(/\.(jpg|png)$/.test(u.pathname))return r.fulfill({status:200,contentType:"image/jpeg",body:""});
   if(/\.js$/.test(u.pathname))return r.fulfill({status:200,contentType:"text/javascript",body:""});
   return r.fulfill({status:200,contentType:"text/html",body:"<html><body>stub "+u.pathname+"</body></html>"})}
  if(u.hostname.endsWith("make.com")){let b=null;try{b=JSON.parse(r.request().postData()||"null")}catch(e){b=r.request().postData()}posts.push({hook:u.pathname.slice(1),body:b});return r.fulfill({status:200,contentType:"application/json",body:"{}"})}
  if(/connect\.facebook|googletagmanager|google-analytics|clarity|fonts\.g|youtube|vimeo/.test(u.hostname))return r.fulfill({status:200,contentType:"text/javascript",body:""});
  return r.fulfill({status:204,body:""})});
 const p=await c.newPage();p.on("pageerror",e=>errs.push(e.message));
 return {c,p,errs,posts}};
const fbqQ=p=>p.evaluate(()=>Array.from((window.fbq&&window.fbq.queue)||[]).map(x=>[].slice.call(x).map(String).join(":")));
const LP="https://funnel.digitalonline.co.il/landing-pages/landing_option2.html";
const submitLP=async(p,qs)=>{await p.goto(LP+(qs?"?"+qs:""),{waitUntil:"load"});await p.waitForTimeout(500);
 await p.evaluate(()=>openPopup());await p.fill("#fName","בדיקה ב143");await p.fill("#fPhone","0500000143");await p.fill("#fEmail","b143@example.com");await p.check("#legalBox");
 await Promise.all([p.waitForNavigation({waitUntil:"load"}).catch(()=>{}),p.evaluate(()=>submitForm())]);await p.waitForTimeout(600)};

// 1. גרסת video כפויה, עם משווק
{const {c,p,errs,posts}=await ctx();await submitLP(p,"marketer=rami&lp2v=video&utm_source=fb");
 const u=new URL(p.url());
 ok("video: redirected to landing_option2_call.html",u.pathname.endsWith("/landing-pages/landing_option2_call.html"),u.href);
 ok("video: URL carries marketer/lp2v/utm but no phone/email",u.searchParams.get("marketer")==="rami"&&u.searchParams.get("lp2v")==="video"&&u.searchParams.get("utm_source")==="fb"&&!u.search.includes("0500000143")&&!u.search.includes("example.com"),u.search);
 const ing=posts.filter(x=>x.hook===INGEST);
 ok("video: ingest stage 1 carries variant=video",ing.some(x=>x.body&&x.body.stage===1&&x.body.variant==="video"&&x.body.marketer==="rami"),ing);
 ok("video: alert hook carries variant=video",posts.some(x=>x.hook===ALERT&&x.body.variant==="video"),posts.filter(x=>x.hook===ALERT));
 ok("video: call page reports stage 2 call_video to ingest",ing.some(x=>x.body&&x.body.stage===2&&x.body.stage_label==="call_video"&&x.body.phone==="0500000143"&&x.body.variant==="video"),ing);
 ok("video: no 'entry panel 6' for this lead",!posts.some(x=>x.body&&x.body.metric==="entry"&&x.body.panel==="6"),posts.filter(x=>x.body&&x.body.metric==="entry"));
 ok("video: name+phone prefilled from sessionStorage",await p.inputValue("#cName")==="בדיקה ב143"&&await p.inputValue("#cPhone")==="0500000143",[await p.inputValue("#cName"),await p.inputValue("#cPhone")]);
 {const vi=await p.evaluate(()=>{const v=document.querySelector("#videoBox video");return v?{src:v.getAttribute("src"),poster:v.getAttribute("poster"),controls:v.controls,ph:document.getElementById("videoPh").style.display}:null});
  ok("video: mp4 player mounted with ע32 file + poster, placeholder hidden",vi&&vi.src==="media/e32_full_v1_web_720p.mp4"&&vi.poster==="media/e32_full_v1_poster.jpg"&&vi.controls&&vi.ph==="none",vi);}
 const inits=(await fbqQ(p)).filter(x=>x.startsWith("init:"));
 ok("video: call page loads rami's pixel only",inits.length===1&&inits[0]==="init:"+MJ.rami.fb_pixel,inits);
 await p.evaluate(()=>submitCall());await p.waitForTimeout(300);
 ok("video: submit without call_time -> error shown, nothing sent",await p.isVisible("#eWhen")&&!posts.some(x=>x.hook===CALL));
 await p.selectOption("#cWhen","היום בערב (16-20)");await p.evaluate(()=>submitCall());await p.waitForTimeout(600);
 const call=posts.filter(x=>x.hook===CALL);
 ok("video: one call_request to ב143 hook with name/phone/email/marketer/variant/call_time",call.length===1&&call[0].body.event==="call_request"&&call[0].body.name==="בדיקה ב143"&&call[0].body.phone==="0500000143"&&call[0].body.email==="b143@example.com"&&call[0].body.marketer==="rami"&&call[0].body.variant==="video"&&call[0].body.call_time==="היום בערב (16-20)"&&call[0].body.page==="landing_option2_call",call);
 ok("video: success shown, form hidden",await p.isVisible("#successMsg")&&!(await p.isVisible("#callForm")));
 const q2=await fbqQ(p);ok("video: fbq Contact fired once",q2.filter(x=>x==="track:Contact").length===1,q2);
 await p.evaluate(()=>submitCall());await p.waitForTimeout(200);
 ok("video: second submit does nothing",posts.filter(x=>x.hook===CALL).length===1);
 if(mp4.fail)mp4.fail();await p.waitForTimeout(800);
 ok("video: when the mp4 fails to load - placeholder is back and video_error pushed",await p.isVisible("#videoPh")&&!(await p.$("#videoBox video"))&&await p.evaluate(()=>(window.dataLayer||[]).some(x=>x&&x.event==="video_error")));
 ok("video: 0 JS errors",errs.length===0,errs);await c.close()}

// 2. גרסת funnel6 כפויה - בדיוק כמו היום
{const {c,p,errs,posts}=await ctx();await submitLP(p,"marketer=rachel&lp2v=funnel6");
 const u=new URL(p.url());
 ok("funnel6: redirected to two-page-funnel-1 with panel=6 and phone/email (as today)",u.pathname.endsWith("/funnels/two-page-funnel/two-page-funnel-1.html")&&u.searchParams.get("panel")==="6"&&u.searchParams.get("phone")==="0500000143"&&u.searchParams.get("email")==="b143@example.com"&&u.searchParams.get("marketer")==="rachel",u.href);
 ok("funnel6: ingest stage 1 carries variant=funnel6",posts.some(x=>x.hook===INGEST&&x.body.stage===1&&x.body.variant==="funnel6"),posts.filter(x=>x.hook===INGEST));
 ok("funnel6: 'entry panel 6' tracked",posts.some(x=>x.body&&x.body.metric==="entry"&&x.body.panel==="6"));
 ok("funnel6: 0 JS errors",errs.length===0,errs);await c.close()}

// 3. בלי כפייה - חלוקה אקראית, שתי הגרסאות מופיעות, הגרסה נשמרת לרענון
{const seen={video:0,funnel6:0};let stickyOK=true,errsAll=[];
 for(let i=0;i<30;i++){const {c,p,errs,posts}=await ctx();await submitLP(p,"marketer=amir");
  const v=(posts.find(x=>x.hook===INGEST&&x.body.stage===1)||{body:{}}).body.variant;if(v in seen)seen[v]++;
  const sv=await p.evaluate(()=>{try{return sessionStorage.getItem("lp2_variant")}catch(e){return null}});
  if(sv!==v)stickyOK=false;errsAll=errsAll.concat(errs);await c.close()}
 ok("random: both variants appear in 30 leads (each >= 6)",seen.video>=6&&seen.funnel6>=6&&seen.video+seen.funnel6===30,seen);
 ok("random: variant stored in sessionStorage = variant sent",stickyOK);
 ok("random: 0 JS errors",errsAll.length===0,errsAll);}

// 4. דף הסרטון נפתח ישירות (בלי sessionStorage) - שדות ריקים, בלי שגיאות, בלי שליחת שלב 2
{const {c,p,errs,posts}=await ctx();await p.goto("https://funnel.digitalonline.co.il/landing-pages/landing_option2_call.html?marketer=yahav",{waitUntil:"load"});await p.waitForTimeout(500);
 ok("direct: fields empty",await p.inputValue("#cName")===""&&await p.inputValue("#cPhone")==="");
 ok("direct: no stage-2 ingest without a lead",!posts.some(x=>x.hook===INGEST));
 await p.fill("#cName","בדיקה ב143");await p.fill("#cPhone","050-000-0143");await p.selectOption("#cWhen","מחר");await p.evaluate(()=>submitCall());await p.waitForTimeout(500);
 const call=posts.filter(x=>x.hook===CALL);
 ok("direct: call_request sent with typed details, marketer from URL",call.length===1&&call[0].body.phone==="050-000-0143"&&call[0].body.marketer==="yahav"&&call[0].body.email==="",call);
 ok("direct: 0 JS errors",errs.length===0,errs);await c.close()}

const total=26;console.log("TOTAL "+(total-fails)+"/"+total);await br.close();process.exit(fails?1:0)})();
