// ב134: בדיקות מקומיות לדף השיעור החינמי. node t_b134.js  (NOMP4=1 -> בלי קובץ וידאו, בודק את הגיבוי מדרייב)
const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const DIR=__dirname, NOMP4=!!process.env.NOMP4; let hooks=[]; let pass=0,fail=0;
const TESTMP4=path.join(DIR,'test/assets/lesson/lesson_720p.mp4');
if(!fs.existsSync(TESTMP4)){ fs.mkdirSync(path.dirname(TESTMP4),{recursive:true}); require('child_process').execSync(`ffmpeg -loglevel error -y -f lavfi -i testsrc=size=320x180:rate=10 -f lavfi -i sine=frequency=440 -t 2 -c:v libx264 -pix_fmt yuv420p -c:a aac "${TESTMP4}"`); }
function ok(c,m){ if(c){pass++;console.log('PASS',m);} else {fail++;console.log('FAIL',m);} }
const srv=http.createServer((req,res)=>{
  const u=req.url.split('?')[0];
  if(u==='/nlp/lesson.html'){res.writeHead(200,{'content-type':'text/html; charset=utf-8'});return fs.createReadStream(path.join(DIR,'lesson.html')).pipe(res);}
  if(u==='/nlp/assets/lesson/lesson_720p.mp4'){ if(NOMP4){res.writeHead(404);return res.end();} const f=TESTMP4; const st=fs.statSync(f); res.writeHead(200,{'content-type':'video/mp4','content-length':st.size,'accept-ranges':'bytes'}); if(req.method==='HEAD') return res.end(); return fs.createReadStream(f).pipe(res);}
  if(u==='/nlp/assets/ben.webp'){res.writeHead(200,{'content-type':'image/webp'});return res.end();}
  res.writeHead(200,{'content-type':'text/html'});res.end('<html><body>stub '+u+'</body></html>');
});
(async()=>{
  await new Promise(r=>srv.listen(0,r)); const port=srv.address().port; const base='http://127.0.0.1:'+port;
  const br=await chromium.launch(); const ctx=await br.newContext({viewport:{width:390,height:844}});
  await ctx.route(/hook\.eu1\.make\.com|connect\.facebook\.net|clarity\.ms|fonts\.g|drive\.google\.com/,async route=>{
    const r=route.request(); const u=r.url();
    if(/hook\.eu1/.test(u)){ hooks.push({u:u.split('/').pop(), body:r.postData()||''}); return route.fulfill({status:200,body:'{"ok":true}',headers:{'access-control-allow-origin':'*'}}); }
    if(/fbevents/.test(u)) return route.fulfill({status:200,contentType:'application/javascript',body:'window.__fbqCalls=((window.fbq&&window.fbq.queue)||[]).map(function(a){return [].slice.call(a)});window.fbq=function(){window.__fbqCalls.push([].slice.call(arguments))};'});
    if(/drive\.google/.test(u)) return route.fulfill({status:200,contentType:'text/html',body:'<html><body>drive stub</body></html>'});
    return route.fulfill({status:200,body:''});
  });
  const page=await ctx.newPage(); const errors=[]; page.on('pageerror',e=>errors.push(String(e)));
  await page.goto(base+'/nlp/lesson.html?utm_source=test_src&utm_campaign=camp1&utm_content=cr1&aff=rachel');
  await page.waitForTimeout(500);
  ok((await page.locator('#f').isVisible()),'הטופס מוצג');
  ok((await page.locator('#cover').isVisible()),'הכיסוי של הסרטון מוצג לפני ההרשמה');
  ok(!(await page.locator('#player').isVisible()),'הנגן מוסתר לפני ההרשמה');
  ok(hooks.some(h=>/axjt5wu2/.test(h.u)&&/ev=lesson_view/.test(h.body)&&/variant=lesson/.test(h.body)),'אירוע lesson_view נשלח לגיליון');
  // ולידציה
  await page.click('#b'); ok((await page.textContent('#err')).includes('שם'),'שגיאה: שם חסר');
  await page.fill('#n','בדיקה בדיקה'); await page.click('#b'); ok((await page.textContent('#err')).includes('מייל'),'שגיאה: מייל חסר');
  await page.fill('#e','test@example.com'); await page.click('#b'); ok((await page.textContent('#err')).includes('טלפון'),'שגיאה: טלפון חסר');
  await page.fill('#p','12345'); await page.click('#b'); ok((await page.textContent('#err')).includes('טלפון'),'שגיאה: טלפון לא תקין');
  await page.fill('#p','050-1234567'); await page.click('#b'); ok((await page.textContent('#err')).includes('התיבה'),'שגיאה: בלי הסכמה');
  ok(!hooks.some(h=>/bxex3ks8/.test(h.u)),'ההוק לא נשלח לפני טופס תקין');
  await page.check('#c'); await page.click('#b'); await page.waitForTimeout(1200);
  const sign=hooks.find(h=>/bxex3ks8/.test(h.u)); ok(!!sign,'ההוק של השיעור נשלח');
  if(sign){ const p=new URLSearchParams(sign.body);
    ok(p.get('name')==='בדיקה בדיקה'&&p.get('email')==='test@example.com'&&p.get('phone')==='0501234567'&&p.get('consent')==='1','שם, מייל, טלפון והסכמה בהוק');
    ok(p.get('src')==='test_src'&&p.get('campaign')==='camp1'&&p.get('cr')==='cr1'&&p.get('aff')==='rachel'&&p.get('page')==='lesson','utm, aff ו-page בהוק');
    ok(p.get('int')==='1','ביקור בדיקה מסומן int=1');
    ok(!!p.get('sid')&&!!p.get('vid'),'sid ו-vid בהוק'); }
  ok(hooks.some(h=>/axjt5wu2/.test(h.u)&&/ev=lesson_lead/.test(h.body)),'אירוע lesson_lead לגיליון');
  const fb=await page.evaluate(()=>window.__fbqCalls||[]);
  ok(!fb.some(c=>c[0]==='track'&&c[1]==='Lead'),'ביקור בדיקה (int): Lead לא נשלח לפיקסל (__noPix)');
  ok(!(await page.locator('#f').isVisible())&&(await page.locator('#ok').isVisible()),'הטופס נעלם וכרטיס האישור מוצג');
  await page.waitForTimeout(800);
  ok((await page.locator('#player').isVisible()),'הנגן מוצג אחרי ההרשמה');
  if(!NOMP4){ ok((await page.locator('#player video').count())===1,'נגן mp4 מהאתר');
    const src=await page.getAttribute('#player video','src'); ok(/assets\/lesson\/lesson_720p\.mp4$/.test(src||''),'מקור הווידאו נכון'); }
  else { ok((await page.locator('#player iframe').count())===1,'גיבוי: iframe של דרייב'); const src=await page.getAttribute('#player iframe','src'); ok(/drive\.google\.com\/file\/d\/1nkxKJhAP9gfrqaPOw_t8V8iQdPUuPKgq\/preview/.test(src||''),'קישור הדרייב נכון'); ok(hooks.some(h=>/ev=lesson_play/.test(h.body)&&/src%3Ddrive|src=drive/.test(h.body)),'lesson_play עם src=drive'); }
  ok((await page.locator('.more').getAttribute('href')).includes('go.html?utm_source=lesson'),'קישור להמשך ל-go.html עם utm_source=lesson');
  // מבקר חוזר
  const p2=await ctx.newPage(); hooks=[]; await p2.goto(base+'/nlp/lesson.html'); await p2.waitForTimeout(900);
  ok(!(await p2.locator('#f').isVisible())&&(await p2.locator('#player').isVisible()),'מבקר חוזר: בלי טופס, הנגן פתוח');
  ok(!hooks.some(h=>/bxex3ks8/.test(h.u)),'מבקר חוזר: בלי שליחה חוזרת להוק');
  // ביקור רגיל (לא בדיקה): Lead לפיקסל עם eventID
  const ctx2=await br.newContext(); await ctx2.route(/hook\.eu1\.make\.com|connect\.facebook\.net|clarity\.ms|fonts\.g|drive\.google\.com/,route=>{ const u=route.request().url(); if(/drive\.google/.test(u)) return route.fulfill({status:200,contentType:'text/html',body:'<html></html>'}); if(/fbevents/.test(u)) return route.fulfill({status:200,contentType:'application/javascript',body:'window.__fbqCalls=((window.fbq&&window.fbq.queue)||[]).map(function(a){return [].slice.call(a)});window.fbq=function(){window.__fbqCalls.push([].slice.call(arguments))};'}); return route.fulfill({status:200,body:'{}',headers:{'access-control-allow-origin':'*'}}); });
  const p3=await ctx2.newPage(); await p3.goto(base+'/nlp/lesson.html?utm_source=instagram'); await p3.waitForTimeout(300);
  await p3.fill('#n','דני כהן'); await p3.fill('#e','a@b.co'); await p3.fill('#p','0521111111'); await p3.check('#c'); await p3.click('#b'); await p3.waitForTimeout(1200);
  const fb3=await p3.evaluate(()=>window.__fbqCalls||[]);
  const lead=fb3.find(c=>c[0]==='track'&&c[1]==='Lead');
  ok(!!lead&&lead[2]&&lead[2].content_name==='nlp_lesson'&&lead[3]&&lead[3].eventID,'ביקור רגיל: Lead לפיקסל עם content_name ו-eventID');
  ok(fb3.filter(c=>c[0]==='init').length===2,'שני הפיקסלים של בן מאותחלים');
  const html=fs.readFileSync(path.join(DIR,'lesson.html'),'utf8'); const emailOn=/const EMAIL_LINK = true;/.test(html);
  const okLead=await p3.textContent('#okLead'); ok(emailOn? /למייל/.test(okLead) : !/למייל/.test(okLead),'משפט המייל תואם ל-EMAIL_LINK='+emailOn);
  // קישור מהמייל: watch=1 פותח את הנגן בלי טופס, מסומן בגיליון, בלי Lead ובלי הוק הרשמה
  const ctx4=await br.newContext(); let hooks4=[]; await ctx4.route(/hook\.eu1\.make\.com|connect\.facebook\.net|clarity\.ms|fonts\.g|drive\.google\.com/,route=>{ const r=route.request(),u=r.url(); if(/hook\.eu1/.test(u)){ hooks4.push({u:u.split('/').pop(),body:r.postData()||''}); } if(/fbevents/.test(u)) return route.fulfill({status:200,contentType:'application/javascript',body:'window.__fbqCalls=((window.fbq&&window.fbq.queue)||[]).map(function(a){return [].slice.call(a)});window.fbq=function(){window.__fbqCalls.push([].slice.call(arguments))};'}); if(/drive\.google/.test(u)) return route.fulfill({status:200,contentType:'text/html',body:'<html></html>'}); return route.fulfill({status:200,body:'{}',headers:{'access-control-allow-origin':'*'}}); });
  const p4=await ctx4.newPage(); p4.on('pageerror',e=>errors.push('watch: '+String(e)));
  await p4.goto(base+'/nlp/lesson.html?watch=1&utm_source=mail&utm_medium=email&utm_campaign=lesson_seq&utm_content=mail1'); await p4.waitForTimeout(1000);
  ok(!(await p4.locator('#f').isVisible())&&(await p4.locator('#ok').isVisible())&&(await p4.locator('#player').isVisible()),'watch=1: בלי טופס, הנגן פתוח');
  ok(/מהמייל/.test(await p4.textContent('#okLead')),'watch=1: טקסט "הגעתם מהמייל"');
  const v4=hooks4.find(h=>/axjt5wu2/.test(h.u)&&/ev=lesson_view/.test(h.body));
  ok(!!v4&&/utm_source%3Dmail|utm_source=mail/.test(v4.body)&&/watch%3D1|watch=1/.test(new URLSearchParams(v4.body).get('x')||''),'watch=1: lesson_view עם utm_source=mail ו-watch=1 ב-x');
  ok(!hooks4.some(h=>/bxex3ks8/.test(h.u)),'watch=1: בלי הוק הרשמה');
  const fb4=await p4.evaluate(()=>window.__fbqCalls||[]); ok(!fb4.some(c=>c[0]==='track'&&c[1]==='Lead')&&fb4.some(c=>c[0]==='track'&&c[1]==='PageView'),'watch=1: PageView כן, Lead לא');
  const p4b=await ctx4.newPage(); await p4b.goto(base+'/nlp/lesson.html'); await p4b.waitForTimeout(900);
  ok(!(await p4b.locator('#f').isVisible())&&(await p4b.locator('#player').isVisible()),'אחרי watch=1: ביקור חוזר בלי פרמטר רואה את הנגן ישר');
  ok(errors.length===0,'בלי שגיאות JS: '+JSON.stringify(errors));
  await br.close(); srv.close(); console.log(`\n${pass}/${pass+fail} PASS`); process.exit(fail?1:0);
})();
