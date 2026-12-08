# א40 (בנייה, 08.12): קודי הרילס של אוטומציות ManyChat על תגובות

בקשת הראשי בלוח (08.12 17:00): להוסיף את 5 הקודים ל-VIDEO_NAMES ולוודא ש-ig_comment נשאר ב-ig_org.

## מה בוצע (main, קומיט 69d12311)
VIDEO_NAMES ב-nlp/dashboard.html וב-nlp/campaign.html (אותה מפה בשני הקבצים) קיבלה 5 רשומות:
e34_auto, e34_anchors, e34_child, e34_notyou, ben_energy - בתווית "תגובות IG - <שם הסרטון>".
שינוי של מפת שמות בלבד, בלי שינוי בלוגיקה. דפי המכירה והסליקה לא נגעו.

בדיקה (t_video_names.js, Playwright, הרשת מדומה): שני הדפים נטענים בלי שגיאות JS, crName מחזיר את השם לכל קוד.

## ig_comment ו-ig_org (לא שונה, נבדק)
go.html (main) מסמן route=ig_org רק כש-utm_source הוא instagram או ig, utm_medium הוא bio או dm, ובלי aff ובלי utm_id.
utm_campaign לא משפיע. בדיקה (t_go_ig_comment.js):
- source=instagram, medium=dm, campaign=ig_comment -> a5s2.html, route=ig_org (כמו mc_default היום).
- source=ig, medium=dm -> route=ig_org.
- source=instagram, medium=comment -> בלי route (יוצא מ-ig_org).
בדשבורד source(): medium=dm או campaign שמכיל manychat -> "ManyChat"; ig_comment עם medium=dm נספר ב-"ManyChat" (לא ב"אינסטגרם אורגני").
לכן: הקישור באוטומציה צריך utm_source=instagram&utm_medium=dm (כמו הקישור הקיים של ManyChat). עד 17:08 עוד לא נרשמה כניסה עם ig_comment בגיליון.

## הרצה
node claude/a40_build/t_video_names.js <תיקיית main>
node claude/a40_build/t_go_ig_comment.js <תיקיית main>
