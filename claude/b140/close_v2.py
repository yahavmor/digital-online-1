# ב140 (03.12, אישור יהב 03.12 11:17 בצ'אט הראשי): סגירת ניסוי ב132 - כל התנועה של a5s לגרסה 2 (a5s2.html, exp=a5s_v2).
# מחליף את ההגרלה (nlp_v2) בשיבוץ קבוע "1", גם למי ששובץ קודם ל-v1. v2=0 בכתובת עדיין כופה את גרסה 1 (לבדיקות בלבד): go.html משאיר אותו בכתובת כדי ש-a5s.html יכבד אותו, ו-a5s.html מוריד אותו.
# שימוש: python3 close_v2.py go <go.html חי> <out>  |  python3 close_v2.py a5s <a5s.html חי> <out>  |  python3 close_v2.py dash <dashboard.html חי> <out> YYYY-MM-DD HH:MM
import sys
mode, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src, encoding="utf-8").read()
def rep(old, new):
    global s
    assert s.count(old) == 1, ("not found exactly once", old[:80])
    s = s.replace(old, new)
if mode == "go":
    rep('  /* ב132 ("מאשר" מיהב 28.11, מ-1.12): חלוקה 50/50 דביקה בין a5s (exp=a5s_v1) ל-a5s2 (exp=a5s_v2). v2=0/1 בכתובת כופה שיבוץ (לבדיקות) */\n'
        '  var v2=null; try{ v2=localStorage.getItem("nlp_v2"); }catch(e){} var fv=q.get("v2"); if(fv==="0"||fv==="1") v2=fv;\n'
        '  if(v2!=="0"&&v2!=="1") v2=Math.random()<0.5?"1":"0"; try{ localStorage.setItem("nlp_v2",v2); }catch(e){} q.delete("v2");',
        '  /* ב140 (אישור יהב 03.12): ניסוי ב132 נסגר - כל התנועה לגרסה 2 (a5s2, exp=a5s_v2), גם מי ששובץ קודם ל-v1. v2=0 בכתובת כופה את גרסה 1 (לבדיקות בלבד) */\n'
        '  var fv=q.get("v2"), v2=(fv==="0")?"0":"1"; try{ localStorage.setItem("nlp_v2",v2); }catch(e){} if(v2!=="0") q.delete("v2");')
elif mode == "a5s":
    rep('<script>/* ב132 ("מאשר" מיהב 28.11, מ-1.12): גם הקישורים הישירים (W40/W45, משווקים, מיילים) נכנסים לחלוקה 50/50 מול a5s2, דביק לדפדפן (nlp_v2). רץ לפני הכול, לפני ציור הדף */\n'
        '(function(){try{var q=new URLSearchParams(location.search),fv=q.get("v2"),v=null;try{v=localStorage.getItem("nlp_v2")}catch(e){}if(fv==="0"||fv==="1")v=fv;if(v!=="0"&&v!=="1")v=Math.random()<.5?"1":"0";try{localStorage.setItem("nlp_v2",v)}catch(e){}q.delete("v2");',
        '<script>/* ב140 (אישור יהב 03.12): ניסוי ב132 נסגר - כל הקישורים הישירים (W40/W45, משווקים, מיילים) עוברים לגרסה 2 (a5s2), גם מי ששובץ קודם ל-v1. v2=0 בכתובת משאיר בגרסה 1 (לבדיקות בלבד). רץ לפני הכול, לפני ציור הדף */\n'
        '(function(){try{var q=new URLSearchParams(location.search),fv=q.get("v2"),v=(fv==="0")?"0":"1";try{localStorage.setItem("nlp_v2",v)}catch(e){}q.delete("v2");')
elif mode == "dash":
    day, hm = sys.argv[4], sys.argv[5]
    rep('const CHANGELOG=[\n',
        'const CHANGELOG=[\n["' + day + '","' + hm + ' - ב140 (אישור יהב 03.12 11:17): ניסוי ב132 נסגר - כל התנועה של הדף הקצר (go.html והקישורים הישירים ל-a5s) עוברת לגרסה 2 (a5s2, הסכמה לא חובה, exp=a5s_v2), גם דפדפנים ששובצו קודם לגרסה 1. תוצאת הניסוי 30.11-03.12: גרסה 1 25 מבקרים / 0 טפסים, גרסה 2 37 / 1 טופס, 0 רכישות בשתיהן. a5s.html נשאר באתר (v2=0 לבדיקות)."],\n')
else:
    raise SystemExit("mode go|a5s|dash")
open(out, "w", encoding="utf-8").write(s)
print(mode, "ok", len(s))
