# ב155.2: מוסיף ל-dashboard.html (דשבורד הלידים של בן) כרטיס "שאלון לפני השיחה" מתוך לשונית Quiz בגיליון dashboard_metrics.
# שימוש: python3 patch_dash.py <dashboard.html מקור> <פלט>
import sys, re
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:60], s.count(old))
    s = s.replace(old, new)
rep("  .load{color:var(--muted);font-size:16px;padding:20px 0;text-align:center}\n",
    "  .load{color:var(--muted);font-size:16px;padding:20px 0;text-align:center}\n"
    "  /* ב155.2: כרטיס השאלון */\n"
    "  .qz .grid{margin-bottom:12px}\n"
    "  .qz h3{font-size:16px;font-weight:700;margin:14px 0 6px;line-height:1.35}\n"
    "  .qz .row{display:grid;grid-template-columns:1fr auto;gap:2px 10px;align-items:center;font-size:14.5px;padding:4px 0}\n"
    "  .qz .row .n{color:var(--sub);font-weight:700;font-variant-numeric:tabular-nums;white-space:nowrap}\n"
    "  .qz .bar{grid-column:1/-1;height:7px;background:#eceef4;border-radius:4px;overflow:hidden}\n"
    "  .qz .bar i{display:block;height:100%;background:var(--accent);border-radius:4px}\n"
    "  .qz .note{font-size:13.5px;color:var(--muted);margin:10px 0 0;line-height:1.4}\n"
    "  .qz .empty{font-size:16px;color:var(--muted);padding:6px 0 2px}\n")
rep('     גיליון "הוצאה יומית - משפך הלידים (ב119)" (הממומן) ולשונית "מכירות" בגיליון הפרטי (יהב). -->',
    '     גיליון "הוצאה יומית - משפך הלידים (ב119)" (הממומן) ולשונית "מכירות" בגיליון הפרטי (יהב).\n'
    '     ב155.2 (15.12): כרטיס "שאלון לפני השיחה" מלשונית Quiz באותו גיליון - ספירות תשובות לפי יום ומשווק, בלי טקסט חופשי ובלי פרטים אישיים. -->')
rep('  var SHEET="1BH9ek3TUQYyeTqPfxuW6Sio1dkt-Jari688owyiSRtM", TAB="LeadFunnel", START="2026-11-22";',
    '  var SHEET="1BH9ek3TUQYyeTqPfxuW6Sio1dkt-Jari688owyiSRtM", TAB="LeadFunnel", START="2026-11-22", QTAB="Quiz"; /* ב155.2 */\n'
    '  var QS=[["העיסוק כיום",["שכיר/ה","עצמאי/ת או בעל/ת עסק","בתקופת מעבר / מחפש כיוון"]],\n'
    '    ["חשיפה לשינויים (טכנולוגיה, אוטומציה, AI)",["מודע, עוד לא יודע למנף","עוקב ומחפש להשתלב","כבר משתמש בכלים","עדיין לא חשוף"]],\n'
    '    ["הכשרה או ליווי בעבר",["עדיין לא","למד/ה באופן עצמאי","קורס או הכשרה","ליווי אישי"]],\n'
    '    ["מה חסר כדי לבנות הכנסה דיגיטלית",["ידע וכלים","שיטה ותוכנית עבודה","ליווי מקצועי"]],\n'
    '    ["המטרה המרכזית",["הכנסה נוספת לצד העיסוק","גמישות ושליטה בזמן","מקור הכנסה מרכזי"]],\n'
    '    ["זמן ביום ללמידה ולבנייה",["חצי שעה עד שעה","שעה עד שעתיים","יותר משעתיים","עדיין לא בטוח"]]];\n'
    '  var Q=null, qFailed=false;')
# render: quiz card after the summary card
rep("    var h='<section class=\"card sum\"><div class=\"head\"><h2>כל הקמפיינים</h2></div>'+tiles(sum(null))+'</section>';",
    "    var h='<section class=\"card sum\"><div class=\"head\"><h2>כל הקמפיינים</h2></div>'+tiles(sum(null))+'</section>'+quizCard();")
# quiz functions + parse + load, inserted before function parse(
rep("  function parse(txt){",
    "  /* ב155.2: שאלון לפני השיחה - ספירות בלבד */\n"
    "  function qsum(){var r=range(),o={s:0,d:0,k:0,q:QS.map(function(x){return new Array(x[1].length+1).join(',').split(',').map(function(){return 0})})};\n"
    "    (Q||[]).forEach(function(x){if(x.d<r[0]||x.d>r[1])return;o.s+=x.s;o.d+=x.dn;o.k+=x.k;x.q.forEach(function(c,i){c.forEach(function(v,j){if(o.q[i][j]!=null)o.q[i][j]+=v})})});return o}\n"
    "  function quizCard(){\n"
    "    var h='<section class=\"card qz\" id=\"quiz\"><div class=\"head\"><h2>שאלון לפני השיחה</h2></div><p class=\"why\">מי שביקש שיחת היכרות במשפך הסרטונים עונה על 6 שאלות. כאן הספירות; התשובות של כל אחד - במייל \"תשובות לפני השיחה\".</p>';\n"
    "    if(qFailed&&!Q)return h+'<div class=\"empty\">לא הצלחנו לטעון את תשובות השאלון.</div></section>';\n"
    "    if(!Q)return h+'<div class=\"empty\">טוען...</div></section>';\n"
    "    var o=qsum();if(!o.s)return h+'<div class=\"empty\">עוד אין תשובות בתקופה הזו.</div></section>';\n"
    "    var part=o.s-o.d-o.k;\n"
    "    h+='<div class=\"grid\">'+tile(\"פתחו את השאלון\",nf(o.s))+tile(\"ענו עד הסוף\",nf(o.d),o.s?Math.round(o.d/o.s*100)+\"% ממי שפתחו\":\"\")+tile(\"דילגו\",nf(o.k),part?\"ועוד \"+nf(part)+\" עצרו באמצע\":\"\")+'</div>';\n"
    "    QS.forEach(function(qs,i){var c=o.q[i],tot=c.reduce(function(a,b){return a+b},0);if(!tot)return;h+='<h3>'+(i+1)+'. '+esc(qs[0])+'</h3>';\n"
    "      qs[1].concat([\"אחר\"]).forEach(function(lab,j){var v=c[j]||0;if(!v&&j===qs[1].length)return;var p=Math.round(v/tot*100);\n"
    "        h+='<div class=\"row\"><span>'+esc(lab)+'</span><span class=\"n\">'+nf(v)+' <small>('+p+'%)</small></span><span class=\"bar\"><i style=\"width:'+p+'%\"></i></span></div>'})});\n"
    "    return h+'<p class=\"note\">האחוזים - מתוך מי שענו על אותה שאלה. מי שבחר \"אחר\" כתב תשובה חופשית שמופיעה רק במייל.</p></section>'}\n"
    "  function qparse(txt){\n"
    "    var j=JSON.parse(txt.slice(txt.indexOf(\"{\"),txt.lastIndexOf(\"}\")+1)),rows=(j.table&&j.table.rows)||[],cell=function(r){var c=rows[r]&&rows[r].c&&rows[r].c[1];return c&&c.v!=null?String(c.v):\"\"};\n"
    "    var out=[];cell(1).split(\"\\n\").forEach(function(l){var a=l.split(\"\\t\");if(!/^\\d{4}-\\d{2}-\\d{2}$/.test(a[0]))return;\n"
    "      out.push({d:a[0],m:a[1],s:+a[2]||0,dn:+a[3]||0,k:+a[4]||0,q:a.slice(5,11).map(function(x){return String(x||\"\").split(\",\").map(function(v){return +v||0})})})});Q=out}\n"
    "  function qload(){\n"
    "    fetch(\"https://docs.google.com/spreadsheets/d/\"+SHEET+\"/gviz/tq?tqx=out:json&headers=0&range=A1:B2&sheet=\"+encodeURIComponent(QTAB)+\"&t=\"+Date.now(),{cache:\"no-store\"})\n"
    "      .then(function(r){if(!r.ok)throw new Error(r.status);return r.text()}).then(function(t){qparse(t);qFailed=false;render()})\n"
    "      .catch(function(){qFailed=true;render()})}\n"
    "  function parse(txt){")
rep("  load();setInterval(load,5*60*1000);", "  load();qload();setInterval(load,5*60*1000);setInterval(qload,5*60*1000);")
rep("    לידים חמים = ביקשו שיחה או הצטרפו לוואטסאפ. המספרים מתעדכנים כל חצי שעה.",
    "    לידים חמים = ביקשו שיחה או הצטרפו לוואטסאפ. המספרים מתעדכנים כל חצי שעה.<br>\n    שאלון לפני השיחה = 6 השאלות שעונים עליהן אחרי בקשת שיחה במשפך הסרטונים (מ-15.12).")
open(dst, 'w', encoding='utf-8').write(s); print('patched', len(s))
