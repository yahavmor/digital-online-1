// ב142: לכל קוד משווק - Lead יורה פעם אחת לפיקסל של המשווק/ברירת המחדל (track:Lead) ופעם אחת לפיקסל NLP (trackSingle). בלי קוד - בלי NLP. הכול מדומה.
// node t_b142.js <dir with landing_option2.html, pixels.js, params.js, marketers.json>
const {chromium,devices}=require("playwright"),fs=require("fs");const D=process.argv[2],NLP="1651086743466533";
const MJ=JSON.parse(fs.readFileSync(D+"/marketers.json","utf8"));let fails=0;const ok=(n,c,x)=>{console.log((c?"ok   ":"FAIL ")+n+(c?"":"  <- "+JSON.stringify(x)));if(!c)fails++};
(async()=>{const br=await chromium.launch();
const run=async(qs)=>{const c=await br.newContext({...devices["iPhone 13"]});const errs=[];
 await c.route("**/*",r=>{const u=new URL(r.request().url());
  if(u.hostname==="funnel.digitalonline.co.il"){
   if(u.pathname.endsWith("/landing_option2.html"))return r.fulfill({status:200,contentType:"text/html; charset=utf-8",body:fs.readFileSync(D+"/landing_option2.html","utf8")});
   if(/^\/shared\/(pixels|params)\.js$/.test(u.pathname))return r.fulfill({status:200,contentType:"text/javascript",body:fs.readFileSync(D+"/"+u.pathname.split("/").pop(),"utf8")});
   if(u.pathname==="/marketers/marketers.json")return r.fulfill({status:200,contentType:"application/json",body:JSON.stringify(MJ)});
   if(/\.js$/.test(u.pathname))return r.fulfill({status:200,contentType:"text/javascript",body:""});
   return r.fulfill({status:200,contentType:"text/html",body:"<html>stub</html>"})}
  if(u.hostname==="connect.facebook.net")return r.fulfill({status:200,contentType:"text/javascript",body:"/* stub */"});
  if(/googletagmanager|google-analytics|clarity|fonts\.g/.test(u.hostname))return r.fulfill({status:200,contentType:"text/javascript",body:""});
  if(u.hostname.endsWith("make.com"))return r.fulfill({status:200,contentType:"application/json",body:"{}"});
  return r.fulfill({status:204,body:""})});
 const p=await c.newPage();p.on("pageerror",e=>errs.push(e.message));
 await p.goto("https://funnel.digitalonline.co.il/landing-pages/landing_option2.html"+(qs?"?"+qs:""),{waitUntil:"load"});await p.waitForTimeout(800);
 const inits=[...new Set(await p.evaluate(()=>Array.from((window.fbq&&window.fbq.queue)||[]).map(x=>[].slice.call(x).map(String).join(":")).filter(x=>x.startsWith("init:")).map(x=>x.slice(5))))];
 await p.evaluate(()=>openPopup());await p.waitForTimeout(200);
 await p.fill("#fName","בדיקה ב142");await p.fill("#fPhone","0500000142");await p.fill("#fEmail","b142@example.com");await p.check("#legalBox");
 const rec=[];await p.exposeFunction("__rec",x=>rec.push(x));
 await p.evaluate(()=>{const o=window.fbq;window.fbq=function(){window.__rec([].slice.call(arguments).map(String).join(":"));return o.apply(this,arguments)}});
 await p.evaluate(()=>submitForm());await p.waitForTimeout(1200);await c.close();
 return {inits,leads:rec.filter(x=>/Lead$/.test(x)),nlpInit:rec.filter(x=>x==="init:"+NLP).length,errs}};
const codes=["rami","yahel","yosef","rachel","amir","galba","karlen","yahav"];
for(const k of codes){const r=await run("marketer="+k);
 ok(k+": page loads one pixel before submit, not NLP",r.inits.length===1&&r.inits[0]!==NLP,r.inits);
 ok(k+": track:Lead once (marketer/default pixel)",r.leads.filter(x=>x==="track:Lead").length===1,r.leads);
 ok(k+": trackSingle NLP Lead once",r.leads.filter(x=>x==="trackSingle:"+NLP+":Lead").length===1&&r.nlpInit===1,r.leads);
 ok(k+": no other Lead calls, no JS errors",r.leads.length===2&&r.errs.length===0,[r.leads,r.errs]);}
const n=await run("");
ok("no code: default pixel only, Lead once, no NLP",n.inits.length===1&&n.leads.length===1&&n.leads[0]==="track:Lead"&&n.nlpInit===0&&n.errs.length===0,[n.inits,n.leads,n.errs]);
const a=await run("aff=rami");ok("aff=rami: NLP Lead too (marketer resolved from aff)",a.leads.filter(x=>x==="trackSingle:"+NLP+":Lead").length===1&&a.leads.length===2,a.leads);
console.log("TOTAL "+(codes.length*4+2-fails)+"/"+(codes.length*4+2));await br.close();process.exit(fails?1:0)})();
