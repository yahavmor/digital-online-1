#!/usr/bin/env python3
"""ב191 (30.12): כרטיס "המסע אחרי השארת הפרטים" בדשבורד - מדידה בשלבים: השאירו פרטים, נכנסו למשפך הסרטונים, התחילו לצפות,
הגיעו לסרטון 2/3/4, סיימו את סרטון 4, פתחו/סיימו שאלון, ביקשו שיחה, רכישות. מהנתונים שכבר בגיליון (LeadFunnel + Video), בלי שינוי ב-Make.
שימוש: python3 claude/b191/patch_dash_b191.py <dashboard.html מ-main> <פלט>"""
import sys
src, dst = sys.argv[1], sys.argv[2]
h = open(src, encoding='utf-8').read()
def rep(old, new):
    global h
    assert h.count(old) == 1, 'anchor: ' + old[:80]
    h = h.replace(old, new, 1)
rep("     הוצאות (20.12): \"בן\" נוסף לרשימת המשווקים. -->",
    "     הוצאות (20.12): \"בן\" נוסף לרשימת המשווקים.\n     ב191 (30.12): כרטיס \"המסע אחרי השארת הפרטים\" - שלבי המסע מהטופס ועד הרכישה, מאותם נתונים (LeadFunnel + Video), אחוז מכל שלב מהשלב הקודם ומהלידים. -->")
rep("    var h='<section class=\"card sum\"><div class=\"head\"><h2>כל הקמפיינים</h2></div>'+tiles(sum(null))+'</section>'+quizCard()+videoCard();",
    "    var h='<section class=\"card sum\"><div class=\"head\"><h2>כל הקמפיינים</h2></div>'+tiles(sum(null))+'</section>'+journeyCard()+quizCard()+videoCard();")
rep("  /* ב155.2: שאלון לפני השיחה - ספירות בלבד */",
    """  /* ב191 (30.12): המסע אחרי השארת הפרטים - שלב אחרי שלב. לידים ורכישות מ-LeadFunnel (כל הדפים), המשפך והשאלון מלשונית Video (לפי יום כניסה) */
  function journeyCard(){
    var h='<section class="card jr" id="journey"><div class="head"><h2>המסע אחרי השארת הפרטים</h2></div><p class="why">כמה מהלידים ממשיכים בכל שלב: מהטופס, דרך 4 הסרטונים והשאלון, עד בקשת השיחה והרכישה. האחוז הגדול - מתוך מי שנכנסו למשפך הסרטונים; הקטן - כמה נשארו מהשלב הקודם.</p>';
    if(vFailed&&!V)return h+'<div class="empty">לא הצלחנו לטעון את נתוני המסע.</div></section>';
    if(!V)return h+'<div class="empty">טוען...</div></section>';
    var G=vsum(),ks=Object.keys(G),T={l:0,c:0,qs:0,qd:0,v:[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]};
    ks.forEach(function(k){var o=G[k];T.l+=o.l;T.c+=o.c;T.qs+=o.qs;T.qd+=o.qd;o.v.forEach(function(a,i){a.forEach(function(n,j){T.v[i][j]+=n})})});
    var all=sum(null),leads=all.l,buys=all.n;
    if(!leads&&!T.l)return h+'<div class="empty">עוד אין נתונים בתקופה הזו.</div></section>';
    var steps=[["השאירו פרטים (כל הדפים)",leads,null],["נכנסו למשפך הסרטונים",T.l,leads],["התחילו לצפות בסרטון 1",T.v[0][1],T.l],["הגיעו לסרטון 2",T.v[1][0],T.v[0][1]],["הגיעו לסרטון 3",T.v[2][0],T.v[1][0]],["הגיעו לסרטון 4",T.v[3][0],T.v[2][0]],["סיימו את סרטון 4",T.v[3][5],T.v[3][0]],["פתחו את השאלון",T.qs,T.l,"מהנכנסים"],["סיימו את השאלון",T.qd,T.qs],["ביקשו שיחה",T.c,T.l,"מהנכנסים"],["רכישות (כל המשפך)",buys,leads,"מהלידים"]];
    var base=T.l||leads;
    steps.forEach(function(s,i){var v=s[1],prev=s[2],na=v==null;var pb=base&&!na?Math.round(v/base*100):0;
      h+='<div class="row jrow"><span>'+s[0]+'</span><span class="n">'+(na?'עוד אין נתון':nf(v))+(!na&&i>0&&i<10?' <small>'+pb+'%</small>':'')+(!na&&prev?' <small class="prev">'+Math.round(v/prev*100)+'% '+(s[3]||'מהקודם')+'</small>':'')+'</span><span class="bar"><i style="width:'+(na?0:Math.min(100,pb))+'%"></i></span></div>'});
    return h+'<p class="note">"השאירו פרטים" ו"רכישות" - מכל דפי המשפך (גיליון הלידים והמכירות); שאר השלבים - משפך 4 הסרטונים בלבד, לפי יום הכניסה. רכישה עדיין לא מקושרת לליד ולסרטון, לכן האחוז שלה הוא מכלל הלידים.</p></section>'}
  /* ב155.2: שאלון לפני השיחה - ספירות בלבד */""")
rep(".qz .row{", ".qz .row,.jr .row{")
rep(".qz .row .n{", ".qz .row .n,.jr .row .n{")
rep(".qz .bar{", ".qz .bar,.jr .bar{")
rep(".qz .bar i{", ".qz .bar i,.jr .bar i{")
rep("</style>", "  .jrow small.prev{color:var(--muted);margin-inline-start:6px}\n</style>")
open(dst, 'w', encoding='utf-8').write(h)
print('ok', dst, len(h))
