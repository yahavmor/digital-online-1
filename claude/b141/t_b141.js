// ב141: לכל קוד משווק - איזה פיקסל נטען, איזה marketer ו-supplier נשלחים להתראה, לקליטה ול-LeadManager. הכול מדומה.
const {chromium,devices}=require("playwright"),fs=require("fs"),path=require("path");const D=process.argv[2];
const MJ=JSON.parse(fs.readFileSync(D+"/marketers.json","utf8"));
(async()=>{const br=await chromium.launch();const rows=[];
const run=async(qs)=>{const c=await br.newContext({...devices["iPhone 13"]});const hooks=[],errs=[];
 await c.route("**/*",r=>{const u=new URL(r.request().url());
  if(u.hostname==="funnel.digitalonline.co.il"){
   if(u.pathname.endsWith("/landing_option2.html"))return r.fulfill({status:200,contentType:"text/html; charset=utf-8",body:fs.readFileSync(D+"/landing_option2.html","utf8")});
   if(/^\/shared\/(pixels|params)\.js$/.test(u.pathname))return r.fulfill({status:200,contentType:"text/javascript",body:fs.readFileSync(D+"/"+u.pathname.split("/").pop(),"utf8")});
   if(u.pathname==="/marketers/marketers.json")return r.fulfill({status:200,contentType:"application/json",body:JSON.stringify(MJ)});
   if(/\.js$/.test(u.pathname))return r.fulfill({status:200,contentType:"text/javascript",body:""});
   return r.fulfill({status:200,contentType:"text/html",body:"<html>stub</html>"})}
  if(u.hostname==="connect.facebook.net")return r.fulfill({status:200,contentType:"text/javascript",body:"/* stub */"});
  if(/googletagmanager|google-analytics|clarity|fonts\.g/.test(u.hostname))return r.fulfill({status:200,contentType:"text/javascript",body:""});
  if(u.hostname.endsWith("make.com")){hooks.push({path:u.pathname,body:r.request().postData()||""});return r.fulfill({status:200,contentType:"application/json",body:"{}"})}
  return r.fulfill({status:204,body:""})});
 const p=await c.newPage();p.on("pageerror",e=>errs.push(e.message));
 await p.goto("https://funnel.digitalonline.co.il/landing-pages/landing_option2.html"+(qs?"?"+qs:""),{waitUntil:"load"});await p.waitForTimeout(1000);
 const inits=[...new Set(await p.evaluate(()=>Array.from((window.fbq&&window.fbq.queue)||[]).map(x=>[].slice.call(x).map(String).join(":")).filter(x=>x.startsWith("init:")).map(x=>x.slice(5))))];
 await p.evaluate(()=>openPopup());await p.waitForTimeout(200);
 await p.fill("#fName","בדיקה ב141");await p.fill("#fPhone","0500000141");await p.fill("#fEmail","b141@example.com");await p.check("#legalBox");
 const rec=[];await p.exposeFunction("__rec",x=>rec.push(x));
 await p.evaluate(()=>{const o=window.fbq;window.fbq=function(){window.__rec([].slice.call(arguments).map(String).join(":"));return o.apply(this,arguments)}});
 await p.evaluate(()=>submitForm());await p.waitForTimeout(1200);
 const al=hooks.find(h=>/lead_form/.test(h.body)),ing=hooks.find(h=>h.path.includes("9nycxwodyby36g30ezp05idn0rqihnlh")),lm=hooks.find(h=>h.path.includes("j4ktylebkczp1tgvlj0h4tfbxb77q9b1"));
 const lmq=lm?new URLSearchParams(JSON.parse(lm.body).qs):null;
 rows.push({qs,pixel_init:inits.join("+"),lead_to:rec.filter(x=>/Lead$/.test(x)).join(" | "),alert_marketer:al?JSON.parse(al.body).marketer:"-",alert_supplier:al?String(JSON.parse(al.body).supplier):"-",ingest_marketer:ing?JSON.parse(ing.body).marketer:"-",lm_supplier:lmq?lmq.get("lm_supplier"):"-",errs:errs.length});
 await c.close()};
const codes=["rami","yahel","yehudit","yosef","shahar","shacharca","shira","karlin","karlen","amir","rachel","galba","gal","yahav",""];
for(const k of codes){await run(k?"marketer="+k:"");}
for(const k of ["rami","yahel","yehudit","yosef","shahar","shira","karlin","karlen","amir","rachel","gal","galba"]){await run("aff="+k);}
console.log(["qs","pixel_init","lead_to","alert_marketer","alert_supplier","ingest_marketer","lm_supplier","errs"].join("\t"));
for(const r of rows)console.log([r.qs||"(none)",r.pixel_init,r.lead_to,r.alert_marketer,r.alert_supplier,r.ingest_marketer,r.lm_supplier,r.errs].join("\t"));
await br.close()})();
