const {chromium}=require("playwright");const path=require("path");
(async()=>{const b=await chromium.launch();for(const f of ["nlp/dashboard.html","nlp/campaign.html"]){const p=await b.newPage();const errs=[];p.on("pageerror",e=>errs.push(String(e.message).slice(0,120)));
await p.route("**/*",r=>{const u=r.request().url();if(u.startsWith("file://"))return r.continue();r.fulfill({status:200,contentType:"application/json",body:"{}"})});
await p.goto("file://"+path.resolve(process.argv[2],f),{waitUntil:"load"});await p.waitForTimeout(1500);
const r=await p.evaluate(()=>["e34_auto","e34_anchors","e34_child","e34_notyou","ben_energy","p25","zzz"].map(k=>k+"="+(typeof crName==="function"?crName(k):"NO_FN")));
console.log(f,"| pageerrors:",errs.length,errs.slice(0,3).join(" ; "),"|",r.join(" | "));await p.close()}await b.close()})();
