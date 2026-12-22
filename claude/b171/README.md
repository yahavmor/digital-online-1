# ב171 - אמיר, יהל וגל למשפך החדש (כמו רמי, ב164): קישורים ובדיקת המיפוי

בקשת ראשי 22.12 10:2x (בן אישר להעביר את אמיר ויהל, ואחריהם גל וקרלין; הממומן מכין קמפיינים). קריאה בלבד - שום דף חי לא השתנה.

## הקישורים (דף מקדים → משפך 4 הסרטונים אוטומטית עם הקוד)
| משווק | קוד | דף מקדים | משפך 4 הסרטונים (ישיר, אם צריך) |
|---|---|---|---|
| אמיר | `amir` | `https://funnel.digitalonline.co.il/landing-pages/landing_option2_pre.html?marketer=amir` | `https://funnel.digitalonline.co.il/landing-pages/landing_option2_warmup.html?marketer=amir` |
| יהל | `yahel` | `https://funnel.digitalonline.co.il/landing-pages/landing_option2_pre.html?marketer=yahel` | `https://funnel.digitalonline.co.il/landing-pages/landing_option2_warmup.html?marketer=yahel` |
| גל | `galba` | `https://funnel.digitalonline.co.il/landing-pages/landing_option2_pre.html?marketer=galba` | `https://funnel.digitalonline.co.il/landing-pages/landing_option2_warmup.html?marketer=galba` |
| קרלין (קיים) | `karlen` | `https://funnel.digitalonline.co.il/landing-pages/landing_option2_pre.html?marketer=karlen` | `https://funnel.digitalonline.co.il/landing-pages/landing_option2_warmup.html?marketer=karlen` |

- חובה `marketer=` (לא `aff=`): הפיקסל נבחר רק לפי marketer= (ב141). מותר להוסיף `utm_*`.
- לגל להשתמש ב-`galba`. הכינוי `gal` עובד (הדפים ממירים ל-galba), אבל בדוח היומי התווית תוצג "gal" במקום "גל".

## מה נבדק (22.12, קבצי main = האתר החי, md5 זהה ל-4 הקבצים)
- `marketers.json`: amir (ספק 49217), yahel (49695), galba (48240), karlen (43121) - כולם קיימים עם פיקסל. אין קוד שנופל לברירת המחדל (35213) כמו שקרה ליוסף ב-04-06.12.
- `t_b171.js work` (נגזר מ-t_b164.js): 49/50 - לכל קוד: פיקסל אחד (של המשווק), PageView, Lead פעם אחת, ליד מנג'ר עם הספק הנכון, ההתראה והקליטה (148094) עם הקוד, מעבר למשפך עם הקוד, 0 שגיאות JS. ה"כישלון" היחיד: עם הכינוי `gal` כתובת המשפך נושאת `marketer=gal` (משפך החימום ממיר ל-galba בעצמו).
- Make (קריאה בלבד): דוח יומי 8737928, התראת בקשת שיחה 9010593, מייל השאלון 6589166 (מודול 5), רשת הביטחון 6589166 (מודול 8 - ספקים), סיכומי הדשבורד 8745278 (מודולים 9, 12) ודשבורד הלידים (MK) - כולם מזהים amir/אמיר, galba/gal/גל, yahel/יהל, karlen/קרלין. התראת הליד הקר 8737914 כבויה מ-10.12 לבקשת בן (ב149) - לא קשור.

## מה חסר / להחלטה (לממומן ולבן)
- **פיקסל:** אמיר → הפיקסל של אמיר (992417836756468), גל → של גל (2132624993950622), קרלין → של קרלין (1653243919627695). יהל ורמי → NLP - Digital Online (1651086743466533, של בן). אם הקמפיינים של אמיר/גל/קרלין ירוצו "כמו של רמי" מחשבון המודעות של בן על פיקסל NLP - הדף לא ישלח להם Lead ומטא לא תתמטב. פתרון: שינוי `fb_pixel` ב-`marketers.json` לקודים האלה ל-NLP (שורה לכל קוד, דף חי → רק אחרי "מאשר"). אם הקמפיינים ירוצו מהחשבונות של המשווקים עצמם - להשאיר.

## מוכן לפריסה מותנית (22.12 11:0x, אישור יהב דרך ראשי)
יהב אישר: אם הממומן כותב בלוח שקמפיין אמיר רץ מחשבון בן על פיקסל NLP - לשנות את `fb_pixel` של `amir` ל-1651086743466533 ב-`marketers/marketers.json` (main), לבדוק ולדווח בלוח לפני הפרסום.
- טיוטה מוכנה: `work_nlp/marketers.json` (רק amir שונה, ספק 49217 נשאר). `t_b171_nlp.js work_nlp`: 20/20 - עם NLP אמיר מקבל פיקסל אחד (NLP), Lead פעם אחת, ספק 49217, שיוך amir.
- פריסה: להעתיק את הקובץ ל-`marketers/marketers.json` ב-main, לדחוף, לאמת md5 מול האתר החי, זנב בלוח.

## נפרס (22.12 11:0x, מאשר יהב דרך ראשי)
הממומן: קמפיין אמיר רץ מהחשבון של אמיר, שרואה רק את הפיקסל של בן. `marketers/marketers.json` ב-main (f27a2293): `amir.fb_pixel` = 1651086743466533 (NLP - Digital Online), ספק 49217 ללא שינוי, שאר הקודים ללא שינוי. האתר החי הגיש את הגרסה החדשה אחרי כדקה (md5 027c7608); `t_b171_nlp.js` מול הקבצים שנמשכו מהאתר החי: 20/20 (אמיר ויהל: פיקסל NLP אחד, Lead פעם אחת, הספק הנכון, שיוך הקוד). גל וקרלין רצים מהחשבונות שלהם על הפיקסלים שלהם - תואם למיפוי, לא שונה.

## הסט החדש (v2) גם לאמיר, יהל וגל (22.12 11:4x, בן 11:33, מאשר יהב דרך ראשי)
`landing-pages/landing_option2_warmup.html` ב-main (cf6fdb4a): `V2_MARKETERS = ['rami', 'amir', 'yahel', 'galba', 'gal']` (שורה אחת; gal = הכינוי של galba). רחל, קרלין ושאר הקודים נשארים על v1. האתר החי הגיש את הדף החדש אחרי כדקה (md5 26884d17 = main).
`v2/t_v2_b171.js` (Playwright, iPhone 13) על הדף שנמשך מהאתר החי: 50/50 - rami/amir/yahel/galba/gal → v2 (קבצי w38_*_v2) ואירועים מתויגים vver=v2; rachel/karlen/karlin/yosef/ben/yahav/בלי קוד → v1; ליד שמור עם yahel → v2, עם rachel → v1; ?vver=v1 מכריח; **בשני הסטים, לכל הקודים שנבדקו (אמיר, יהל, גל, רמי = v2; רחל, קרלין = v1), אחרי בקשת השיחה בשלב 4 נפתח השאלון** (quizPanel on, 6 שאלות, שלב 15), ובקשת השיחה נשלחת עם קוד המשווק. 0 שגיאות JS.
מבנה בן (כולם): מודעה → דף מקדים (landing_option2_pre) → משפך 4 הסרטונים (landing_option2_warmup) → בקשת שיחה → שאלון. הדף המקדים מעביר למשפך עם הקוד (t_b171.js), והמשפך לא תלוי במשווק מלבד בחירת הסט.

## הקוד של בן (ב146/ב171, 22.12 12:0x, מאשר יהב דרך ראשי): בדיקת 7 ימים מהחשבון של בן
- **קישור לממומן:** `https://funnel.digitalonline.co.il/landing-pages/landing_option2_pre.html?marketer=ben` (עובר אוטומטית למשפך עם הקוד; מותר utm_*).
- **מיפוי (marketers.json החי):** `ben` → פיקסל NLP - Digital Online (1651086743466533, של בן) + ספק ליד מנג'ר **35213 = ברירת המחדל (של yahav)**. לבן אין ספק משלו בליד מנג'ר - הלידים שלו נכנסים לספק ברירת המחדל. `t_b171_nlp.js work_nlp` על ben: 10/10 (פיקסל NLP אחד, Lead פעם אחת, ספק 35213, שיוך ben בקליטה ובהתראה, מעבר למשפך).
- **הסט החדש:** `landing_option2_warmup.html` ב-main (c265ecab): `V2_MARKETERS` כולל `ben`. האתר החי מגיש (md5 3f306b39 = main); `t_v2_b171.js` מול הדף מהאתר החי: 54/54 (ben → v2, אירועים vver=v2, השאלון נפתח אחרי בקשת השיחה).
- **שיוך בדוח ובהתראות:** דוח יומי 8737928 "בן" (ב146), סיכומי הדשבורד 8745278 ודשבורד הלידים "בן" (20.12). התראת בקשת השיחה 9010593 (מודול 4) ומייל השאלון 6589166 (מודול 5) הציגו "ben" כמו שהוא - נוסף `ben → בן` לשני ה-switch (Make, כלל 23.11).
