const {chromium}=require("playwright");const path=require("path");
const W=process.argv[2];
const Q=["utm_source=instagram&utm_medium=dm&utm_campaign=ig_comment&utm_content=e34_auto",
"utm_source=instagram&utm_medium=comment&utm_campaign=ig_comment&utm_content=e34_auto",
"utm_source=ig&utm_medium=dm&utm_campaign=ig_comment&utm_content=ben_energy",
"utm_source=instagram&utm_medium=dm&utm_campaign=manychat&utm_content=mc_default"];
(async()=>{const b=await chromium.launch();for(const q of Q){const p=await b.newPage();let fin="";
await p.route("**/*",r=>{const u=r.request().url();if(/go\.html/.test(u))return r.continue();fin=u;r.fulfill({status:200,contentType:"text/html",body:"<html></html>"})});
await p.goto("file://"+path.resolve(W,"nlp/go.html")+"?"+q);await p.waitForTimeout(800);
const u=new URL(fin||p.url());console.log(q.replace(/utm_/g,""),"=>",path.basename(u.pathname),"route="+(u.searchParams.get("route")||"-"),"exp="+u.searchParams.get("exp"),"campaign="+u.searchParams.get("utm_campaign"));await p.close()}await b.close()})();
