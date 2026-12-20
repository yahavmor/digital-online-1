# ב167: מוסיף לדשבורד הלידים של בן (dashboard.html בשורש) כרטיס "הסרטונים במשפך" מלשונית Video בגיליון dashboard_metrics,
# ומוסיף את "בן" לרשימת המשווקים (הוצאות). שימוש: python3 patch_dash.py <מקור> <פלט>
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:70], s.count(old))
    s = s.replace(old, new)

rep('     ב155.2 (15.12): כרטיס "שאלון לפני השיחה" מלשונית Quiz באותו גיליון - ספירות תשובות לפי יום ומשווק, בלי טקסט חופשי ובלי פרטים אישיים. -->',
    '     ב155.2 (15.12): כרטיס "שאלון לפני השיחה" מלשונית Quiz באותו גיליון - ספירות תשובות לפי יום ומשווק, בלי טקסט חופשי ובלי פרטים אישיים.\n'
    '     ב167 (20.12): כרטיס "הסרטונים במשפך" מלשונית Video באותו גיליון - לכל סרטון: הגיעו, התחילו, 3/10/30 שניות, עד הסוף; ובקשות שיחה ושאלון. לפי יום כניסה וגרסת סרטונים (v1 = הנוכחיים).\n'
    '     הוצאות (20.12): "בן" נוסף לרשימת המשווקים. -->')

rep('  .qz .empty{font-size:16px;color:var(--muted);padding:6px 0 2px}\n</style>',
    '  .qz .empty{font-size:16px;color:var(--muted);padding:6px 0 2px}\n'
    '  /* ב167: כרטיס הסרטונים */\n'
    '  .vd .grid{margin-bottom:12px}\n'
    '  .vd h3{font-size:16px;font-weight:700;margin:14px 0 6px;line-height:1.35}\n'
    '  .vd .tw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:0 -4px}\n'
    '  .vd table{border-collapse:collapse;width:100%;min-width:430px;font-size:14px;font-variant-numeric:tabular-nums}\n'
    '  .vd th,.vd td{padding:7px 6px;text-align:center;border-bottom:1px solid var(--line);white-space:nowrap}\n'
    '  .vd th{font-size:12.5px;color:var(--sub);font-weight:700;background:#f7f8fb}\n'
    '  .vd td:first-child,.vd th:first-child{text-align:right;font-weight:700}\n'
    '  .vd td b{display:block;font-size:16px;font-weight:800}\n'
    '  .vd td small{color:var(--muted);font-size:12px}\n'
    '  .vd .note{font-size:13.5px;color:var(--muted);margin:10px 0 0;line-height:1.4}\n'
    '  .vd .empty{font-size:16px;color:var(--muted);padding:6px 0 2px}\n'
    '</style>')

rep('    שאלון לפני השיחה = 6 השאלות שעונים עליהן אחרי בקשת שיחה במשפך הסרטונים (מ-15.12). ליד חם מאוד = ענה על כל השאלון (ב161).\n  </div>',
    '    שאלון לפני השיחה = 6 השאלות שעונים עליהן אחרי בקשת שיחה במשפך הסרטונים (מ-15.12). ליד חם מאוד = ענה על כל השאלון (ב161).<br>\n'
    '    הסרטונים במשפך = כמה הגיעו לכל סרטון, כמה התחילו, כמה צפו 3 / 10 / 30 שניות ועד הסוף (מ-10.12; שניות מדויקות מ-20.12).\n  </div>')

rep('var SHEET="1BH9ek3TUQYyeTqPfxuW6Sio1dkt-Jari688owyiSRtM", TAB="LeadFunnel", START="2026-11-22", QTAB="Quiz"; /* ב155.2 */',
    'var SHEET="1BH9ek3TUQYyeTqPfxuW6Sio1dkt-Jari688owyiSRtM", TAB="LeadFunnel", START="2026-11-22", QTAB="Quiz", VTAB="Video"; /* ב155.2, ב167 */')
rep('  var Q=null, qFailed=false;', '  var Q=null, qFailed=false, V=null, vFailed=false; /* ב167 */')
rep('["shahar","שחר"],["shira","שירה"]]; /* ב123: קרלין; ב141: משווקי מ73 */',
    '["shahar","שחר"],["shira","שירה"],["ben","בן"]]; /* ב123: קרלין; ב141: משווקי מ73; 20.12: בן */')
rep("+tiles(sum(null))+'</section>'+quizCard();", "+tiles(sum(null))+'</section>'+quizCard()+videoCard();")

rep('  function qparse(txt){',
'''  /* ב167: הסרטונים במשפך - סיכומים לפי יום כניסה וגרסת סרטונים, מלשונית Video */
  var VN=["הגיעו","התחילו","3 שנ'","10 שנ'","30 שנ'","עד הסוף"];
  function vsum(){var r=range(),G={};
    (V||[]).forEach(function(x){if(x.d<r[0]||x.d>r[1])return;var o=G[x.ver]||(G[x.ver]={l:0,c:0,qs:0,qd:0,v:[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]});
      o.l+=x.l;o.c+=x.c;o.qs+=x.qs;o.qd+=x.qd;x.v.forEach(function(a,i){a.forEach(function(n,j){o.v[i][j]+=n})})});return G}
  function pct(a,b){return b?'<small>'+Math.round(a/b*100)+'%</small>':''}
  function videoCard(){
    var h='<section class="card vd" id="video"><div class="head"><h2>הסרטונים במשפך</h2></div><p class="why">לכל סרטון: כמה הגיעו אליו, כמה התחילו לצפות, כמה צפו 3, 10 ו-30 שניות וכמה עד הסוף. האחוזים - מתוך מי שהגיעו לאותו סרטון. לפי יום הכניסה למשפך.</p>';
    if(vFailed&&!V)return h+'<div class="empty">לא הצלחנו לטעון את נתוני הסרטונים.</div></section>';
    if(!V)return h+'<div class="empty">טוען...</div></section>';
    var G=vsum(),ks=Object.keys(G).sort();if(!ks.length)return h+'<div class="empty">עוד אין נתונים בתקופה הזו.</div></section>';
    var T={l:0,c:0,qs:0,qd:0};ks.forEach(function(k){T.l+=G[k].l;T.c+=G[k].c;T.qs+=G[k].qs;T.qd+=G[k].qd});
    h+='<div class="grid">'+tile("נכנסו למשפך הסרטונים",nf(T.l))+tile("ביקשו שיחה",nf(T.c),T.l?Math.round(T.c/T.l*100)+"% מהנכנסים":"",T.c?"good":"")
      +tile("פתחו את השאלון",nf(T.qs))+tile("סיימו את השאלון",nf(T.qd),T.qs?Math.round(T.qd/T.qs*100)+"% ממי שפתחו":"")+'</div>';
    ks.forEach(function(k){var o=G[k];if(ks.length>1)h+='<h3>גרסה '+esc(k)+' - '+nf(o.l)+' נכנסו, '+nf(o.c)+' ביקשו שיחה</h3>';
      h+='<div class="tw"><table><thead><tr><th>סרטון</th>';VN.forEach(function(n){h+='<th>'+n+'</th>'});h+='</tr></thead><tbody>';
      o.v.forEach(function(a,i){h+='<tr><td>סרטון '+(i+1)+'</td>';a.forEach(function(n,j){h+='<td><b>'+nf(n)+'</b>'+(j?pct(n,a[0]):'')+'</td>'});h+='</tr>'});
      h+='</tbody></table></div>'});
    return h+'<p class="note">"הגיעו" לסרטון 2-4 = עברו שלב במשפך. 3 / 10 / 30 שניות נמדדות מ-20.12; לפני כן - לפי אחוז הצפייה. רכישות לפי סרטון - עדיין לא מחובר (בגיליון המכירות אין קישור לליד).</p></section>'}
  function vparse(txt){
    var j=JSON.parse(txt.slice(txt.indexOf("{"),txt.lastIndexOf("}")+1)),rows=(j.table&&j.table.rows)||[],cell=function(r){var c=rows[r]&&rows[r].c&&rows[r].c[1];return c&&c.v!=null?String(c.v):""};
    var out=[];cell(1).split("\\n").forEach(function(l){var a=l.split("\\t");if(!/^\\d{4}-\\d{2}-\\d{2}$/.test(a[0])||a.length<30)return;
      var v=[];for(var i=0;i<4;i++)v.push(a.slice(3+i*6,9+i*6).map(function(x){return +x||0}));
      out.push({d:a[0],ver:a[1]||"v1",l:+a[2]||0,v:v,c:+a[27]||0,qs:+a[28]||0,qd:+a[29]||0})});V=out}
  function vload(){
    fetch("https://docs.google.com/spreadsheets/d/"+SHEET+"/gviz/tq?tqx=out:json&headers=0&range=A1:B2&sheet="+encodeURIComponent(VTAB)+"&t="+Date.now(),{cache:"no-store"})
      .then(function(r){if(!r.ok)throw new Error(r.status);return r.text()}).then(function(t){vparse(t);vFailed=false;render()})
      .catch(function(){vFailed=true;render()})}
  function qparse(txt){''')
rep('  load();qload();setInterval(load,5*60*1000);setInterval(qload,5*60*1000);',
    '  load();qload();vload();setInterval(load,5*60*1000);setInterval(qload,5*60*1000);setInterval(vload,5*60*1000);')
open(dst, 'w', encoding='utf-8').write(s)
print("ok", len(s))
