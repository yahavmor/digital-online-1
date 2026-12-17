# ב163 (ראשי 17.12 12:57): בדשבורד - קמפיין אחד lesson_dm עם פירוט לפי utm_content.
# כרטיס "שיעור DM" במסך 01: משפך (כניסות לשיעור → הפעלה → 50% → 90% → הצעה → דף המכירה → קופה → רכישה) וטבלה לפי utm_content.
# שימוש: python3 patch_dash.py <nlp/dashboard.html מ-main> <פלט>. פריסה רק אחרי "מאשר" של יהב.
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:60], s.count(old))
    s = s.replace(old, new)
# 1. הכרטיס במסך 01, אחרי "איזה סרטון עובד"
rep('''utm_campaign</span></div><div class="tw"><table id="ovVideos"></table></div></div>
''', '''utm_campaign</span></div><div class="tw"><table id="ovVideos"></table></div></div>
    <div class="panel" id="ldm"><div class="panel-h"><h2>שיעור DM (ב163)</h2><span class="note">קמפיין אחד: utm_campaign=lesson_dm. כניסות לדף השיעור מהמניצ'אט, צפייה, לחיצה על ההצעה, ומה קרה בדף המכירה. פירוט לפי utm_content. בלי בדיקות</span></div><div class="tiles" id="ldmTiles"></div><div class="tw"><table id="ldmTable"></table></div></div>
''')
# 2. הפונקציה + הקריאה
rep('''function renderOverview(M,P,A,PA,B){
 renderVideos(M);''', '''/* ב163 (17.12): שיעור ה-DM - אירועי ldm_* (variant=lesson_dm) + ביקורים בדף המכירה עם utm_campaign=lesson_dm. מזהה מנוי (mc) לא מוצג. */
function ldmStats(M){const L={},byC={};const cnt=(c)=>byC[c]||(byC[c]={c,view:0,play:0,p50:0,p90:0,offer:0,sales:0,chk:0,buy:0});
 M.R.filter(r=>r.variant==="lesson_dm"&&r.sid).forEach(r=>{const o=L[r.sid]||(L[r.sid]={c:(qsObj(r.qs).get("utm_content")||"").trim().toLowerCase()||"(ללא utm_content)",view:0,play:0,p50:0,p90:0,offer:0});
  if(r.ev==="ldm_view")o.view=1;if(r.ev==="ldm_play")o.play=1;if(r.ev==="ldm_50")o.p50=1;if(r.ev==="ldm_90")o.p90=1;if(r.ev==="ldm_offer")o.offer=1});
 const T={view:0,play:0,p50:0,p90:0,offer:0,sales:0,chk:0,buy:0};
 Object.values(L).forEach(o=>{const c=cnt(o.c);["view","play","p50","p90","offer"].forEach(k=>{if(o[k]){c[k]++;T[k]++}})});
 M.sess.filter(s=>(s.cmp||"").trim().toLowerCase()==="lesson_dm").forEach(s=>{const c=cnt((s.p.get("utm_content")||"").trim().toLowerCase()||"(ללא utm_content)");c.sales++;T.sales++;if(s.chk){c.chk++;T.chk++}if(s.buy){c.buy++;T.buy++}});
 return {T,rows:Object.values(byC).sort((a,b)=>(b.view+b.sales)-(a.view+a.sales)||a.c.localeCompare(b.c))}}
function renderLessonDM(M){const {T,rows}=ldmStats(M);
 $("ldmTiles").innerHTML=[tile("כניסות לשיעור",fmt(T.view),"דף השיעור, אנשים (sid)"),tile("הפעילו",fmt(T.play),T.view?pf(pct(T.play,T.view))+" מהכניסות":""),tile("הגיעו ל-50%",fmt(T.p50),T.play?pf(pct(T.p50,T.play))+" מההפעלות":""),tile("הגיעו ל-90%",fmt(T.p90),T.play?pf(pct(T.p90,T.play))+" מההפעלות":""),tile("לחצו על ההצעה",fmt(T.offer),T.view?pf(pct(T.offer,T.view))+" מהכניסות":""),tile("דף המכירה",fmt(T.sales),"ביקורים עם utm_campaign=lesson_dm"),tile("קופה",fmt(T.chk),T.sales?pf(pct(T.chk,T.sales))+" מדף המכירה":""),tile("רכישות",fmt(T.buy),T.sales?pf(pct(T.buy,T.sales))+" מדף המכירה":"")].join("");
 const row=(lbl,o)=>'<tr><td>'+lbl+'</td><td class="num">'+fmt(o.view)+'</td>'+cell(o.play,o.view)+cell(o.p90,o.play)+cell(o.offer,o.view)+'<td class="num">'+fmt(o.sales)+'</td>'+cell(o.chk,o.sales)+cell(o.buy,o.sales)+'</tr>';
 const body=rows.map(o=>row(esc(o.c),o));if(rows.length>1)body.push(row('<b>סה"כ</b>',T));
 table($("ldmTable"),["utm_content","כניסות לשיעור","הפעלה","90%","לחיצה על ההצעה","דף המכירה","קופה","רכישה"],body,"עוד אין כניסות לשיעור ה-DM בתקופה הזו (הטסט עולה אחרי אישור בן)")}
function renderOverview(M,P,A,PA,B){
 renderVideos(M);renderLessonDM(M);''')
open(dst, 'w', encoding='utf-8').write(s); print('patched', len(s))
