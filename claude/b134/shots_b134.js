const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const DIR=__dirname;
const srv=http.createServer((req,res)=>{const u=req.url.split('?')[0];
 if(u==='/nlp/lesson.html'){res.writeHead(200,{'content-type':'text/html; charset=utf-8'});return fs.createReadStream(path.join(DIR,'lesson.html')).pipe(res);}
 if(u==='/nlp/assets/ben.webp'){res.writeHead(200,{'content-type':'image/webp'});return fs.createReadStream('/home/user/digital-online-1/nlp/assets/ben.webp').pipe(res);}
 res.writeHead(404);res.end();});
(async()=>{await new Promise(r=>srv.listen(0,r));const base='http://127.0.0.1:'+srv.address().port;
 const br=await chromium.launch();
 for(const [name,vp] of [['mobile',{width:390,height:844}],['desktop',{width:1280,height:900}]]){
  const ctx=await br.newContext({viewport:vp,deviceScaleFactor:2});
  await ctx.route(/hook\.eu1|clarity\.ms|connect\.facebook|drive\.google/,r=>r.fulfill({status:200,body:''}));
  const p=await ctx.newPage(); await p.goto(base+'/nlp/lesson.html'); await p.waitForTimeout(1200);
  await p.screenshot({path:`shots/01-lesson-${name}-before.png`,fullPage:true});
  await p.fill('#n','ישראל ישראלי');await p.fill('#e','demo@example.com');await p.fill('#p','0501234567');await p.check('#c');await p.click('#b');await p.waitForTimeout(1500);
  await p.screenshot({path:`shots/02-lesson-${name}-after.png`,fullPage:true});
  await ctx.close();
 }
 await br.close();srv.close();console.log(fs.readdirSync('shots'));})();
