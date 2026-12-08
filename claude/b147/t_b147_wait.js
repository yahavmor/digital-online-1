// ב147: האם המעבר לדף הבא מחכה לבקשות לליד מנג'ר (LM) ולמסע הליד (ING)? מודדים זמן מ-submitForm עד הניווט, עם עיכוב מדומה בהוקים.
const {chromium,devices}=require("playwright"),fs=require("fs");const D=process.argv[2];
const LM="j4ktylebkczp1tgvlj0h4tfbxb77q9b1",ING="9nycxwodyby36g30ezp05idn0rqihnlh";
(async()=>{const br=await chromium.launch();
async function run(label,delayMs,hang,variant){const c=await br.newContext({...devices["iPhone 13"]});let nav=null,t0=0;const hooks={};
 await c.route("**/*",async r=>{const u=new URL(r.request().url());
  if(u.hostname==="funnel.digitalonline.co.il"){
   if(u.pathname.endsWith("/landing_option2.html"))return r.fulfill({status:200,contentType:"text/html; charset=utf-8",body:fs.readFileSync(D+"/landing_option2.html","utf8")});
   if(/\/shared\/(pixels|params)\.js$/.test(u.pathname))return r.fulfill({status:200,contentType:"text/javascript",body:fs.readFileSync(D+"/"+u.pathname.split("/").pop(),"utf8")});
   if(u.pathname==="/marketers/marketers.json")return r.fulfill({status:200,contentType:"application/json",body:fs.readFileSync(D+"/marketers.json","utf8")});
   if(/\.js$/.test(u.pathname))return r.fulfill({status:200,contentType:"text/javascript",body:""});
   if(t0&&!nav){nav={t:Date.now()-t0,path:u.pathname}} return r.fulfill({status:200,contentType:"text/html",body:"<html>next</html>"})}
  if(u.hostname.endsWith("make.com")){const k=u.pathname.includes(LM)?"LM":u.pathname.includes(ING)?"ING":"other";hooks[k]=(hooks[k]||0)+1;
   if(k!=="other"&&hang){return}  // לא עונים בכלל
   if(k!=="other"&&delayMs)await new Promise(x=>setTimeout(x,delayMs));return r.fulfill({status:200,contentType:"application/json",body:"{}"})}
  return r.fulfill({status:200,contentType:"text/javascript",body:""})});
 const p=await c.newPage();const errs=[];p.on("pageerror",e=>errs.push(e.message));
 await p.goto("https://funnel.digitalonline.co.il/landing-pages/landing_option2.html?marketer=rami"+(variant?"&lp2v="+variant:""),{waitUntil:"load"});await p.waitForTimeout(800);
 await p.evaluate(()=>openPopup());await p.fill("#fName","בדיקה ב147");await p.fill("#fPhone","0500000147");await p.fill("#fEmail","b147@example.com");await p.check("#legalBox");
 t0=Date.now();await p.evaluate(()=>{submitForm()});await p.waitForTimeout(8000);
 console.log(label,"| נווט אחרי",nav?nav.t+" ms ל-"+nav.path:"לא נווט","| LM:",hooks.LM||0,"ING:",hooks.ING||0,"| errs",errs.length);await c.close()}
 await run("הוקים עונים מיד           ",0,false,"");
 await run("הוקים עונים אחרי 2.5 ש'    ",2500,false,"");
 await run("הוקים לא עונים (תקיעה)     ",0,true,"");
 await run("lp2v=video, עונים אחרי 2.5 ש'",2500,false,"video");
 await br.close()})();
