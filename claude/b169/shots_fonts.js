const { chromium, devices } = require('playwright');
const fs=require('fs');
const F=[['frank','Frank Ruhl Libre'],['bellefair','Bellefair'],['noto','Noto Serif Hebrew']];
(async()=>{
  const b=await chromium.launch(); const out=process.argv[2];
  for(const [k,name] of F){
    for(const [dev,ctxOpts,label] of [['phone',{...devices['iPhone 13'],viewport:{width:390,height:1000},deviceScaleFactor:2},'טלפון'],['desktop',{viewport:{width:1440,height:900},deviceScaleFactor:2},'מחשב']]){
      const ctx=await b.newContext(ctxOpts); const p=await ctx.newPage();
      await p.goto(`http://127.0.0.1:8310/${k}/engagement.html`,{waitUntil:'networkidle'});
      await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(1800);
      await p.addStyleTag({content:'.hero .text,.hero .formcol,.hero .photo{animation:none!important;opacity:1!important;transform:none!important}'});
      await p.waitForTimeout(200);
      const loaded=await p.evaluate(n=>document.fonts.check('20px "'+n+'"'),name);
      const f=`${out}/${name} - ${label}.png`; await p.screenshot({path:f,fullPage:false});
      console.log('OK',f,'font loaded:',loaded); await ctx.close();
    }
  }
  await b.close();
})();
