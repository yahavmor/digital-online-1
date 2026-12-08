# ב147 (בנייה, 08.12): בדיקה של התיקון בדף הלידים - המתנה לליד מנג'ר לפני המעבר

הראשי (בסשן של יהב) העלה ל-main את הקומיט 3445cf2c: landing_option2.html מחכה עד 6 שניות לבקשות
לליד מנג'ר (LM Submit Relay, 6599073) ולמסע הליד (9nycx...) לפני המעבר לדף הבא. הבנייה בדקה את הגרסה החיה (main 5b0c1f32).

## בדיקה 1 - רגרסיה (claude/b146/t_b146.js על קבצי main)
5/5 בלי שגיאות: marketer=ben/yahav/rami/בלי קוד/aff=ben - פיקסל, Lead, התראה, קליטה ו-lm_supplier כמו לפני התיקון.

## בדיקה 2 - תזמון המעבר (t_b147_wait.js, הוקים מדומים)
| מצב ההוקים | המעבר לדף הבא | LM | ING |
|---|---|---|---|
| עונים מיד | 39 ms | 1 | 1 |
| עונים אחרי 2.5 ש' | 2,535 ms | 1 | 1 |
| לא עונים בכלל | 6,033 ms (קאפ 6 ש') | 1 | 1 |
| lp2v=video, עונים אחרי 2.5 ש' | 2,533 ms | 1 | 1 |
0 שגיאות JS. המסקנה: הדף מחכה לתשובת ליד מנג'ר ולמסע הליד, ובתקיעה ממשיך אחרי 6 שניות (keepalive נשאר).

## דפים נוספים עם אותו דפוס (main, קריאה בלבד)
ההוק של ליד מנג'ר (j4kt...) נקרא מ-22 דפים נוספים בלי המתנה: landing_option1/3/4/5/6, landing_option2_v2/_video1/_video2/_ch92127,
landing_option_26071(+curiosity)/26072, landing_tiktok, extra/whatsapp.html, ו-9 דפי funnel (funnel-d-4, funnel-d-v2-4, two-page-funnel*-2).
לפי הלוח כל המשווקים על landing_option2, ולכן לא תוקנו. אפשר להכין אותו תיקון לדפים שבשימוש אחרי "מאשר".

## הרצה
node claude/b146/t_b146.js <תיקייה עם landing_option2.html, pixels.js, params.js, marketers.json מ-main>
node claude/b147/t_b147_wait.js <אותה תיקייה>
