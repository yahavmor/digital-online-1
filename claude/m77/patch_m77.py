#!/usr/bin/env python3
"""מ77: הוספת סעיף הצגת מודעות למבקרי האתר (רימרקטינג) לשתי מדיניויות הפרטיות.
שימוש: python3 patch_m77.py <nlp_privacy_src> <extra_privacy_src> <outdir> "<תאריך nlp>" "<תאריך extra>"
לא נוגע ב-main. הפריסה רק אחרי 'מאשר'."""
import sys, pathlib
nlp_src, extra_src, outdir, d_nlp, d_extra = sys.argv[1:6]
out = pathlib.Path(outdir); out.mkdir(parents=True, exist_ok=True)

def rep(s, old, new):
    assert s.count(old) == 1, ("לא נמצא פעם אחת בדיוק:", old[:60])
    return s.replace(old, new)

# --- nlp/privacy.html (הדובר: "אנחנו", מופעל על ידי בן נחום) ---
s = pathlib.Path(nlp_src).read_text(encoding="utf-8")
s = rep(s, "עודכן לאחרונה: 5 בנובמבר 2026", "עודכן לאחרונה: " + d_nlp)
s = rep(s,
 'כך שאינם נשלחים כטקסט קריא.</p>\n',
 'כך שאינם נשלחים כטקסט קריא.</p>\n'
 '<p>בנוסף, אנחנו עשויים להשתמש במידע על הביקור שלכם באתר (באמצעות הפיקסל והעוגיות של Meta) כדי להציג לכם מודעות שלנו בפייסבוק ובאינסטגרם, וכדי לבנות קהלים דומים למבקרי האתר. אפשר להגביל זאת בהגדרות המודעות בחשבון Meta שלכם או בחסימת עוגיות בדפדפן.</p>\n')
s = rep(s, "<li>Meta - מדידת פרסום.</li>", "<li>Meta - מדידת פרסום והצגת מודעות למבקרי האתר.</li>")
(out / "nlp_privacy.html").write_text(s, encoding="utf-8")

# --- extra/privacy.html (הדובר: "החברה" = או די מסחר אונליין בע"מ) ---
e = pathlib.Path(extra_src).read_text(encoding="utf-8")
e = rep(e, "עודכן לאחרונה: <span>מרץ 2025</span>", "עודכן לאחרונה: <span>" + d_extra + "</span>")
e = rep(e,
 "לשיפור חווית המשתמש ומדידת ביצועים שיווקיים.</p>\n",
 "לשיפור חווית המשתמש ומדידת ביצועים שיווקיים.</p>\n"
 "  <p>בנוסף, החברה עשויה להשתמש במידע על הביקור באתר (באמצעות Facebook Pixel ועוגיות של Meta) כדי להציג למבקרי האתר מודעות של החברה בפייסבוק ובאינסטגרם, וכדי לבנות קהלים דומים. ניתן להגביל זאת בהגדרות המודעות בחשבון Meta או בחסימת עוגיות בדפדפן.</p>\n")
(out / "extra_privacy.html").write_text(e, encoding="utf-8")
print("ok:", out / "nlp_privacy.html", out / "extra_privacy.html")
