# ב169 - תת-דומיין לדפי סיני: go.sinai-jewelry.com

מצב הדומיין (נבדק 21.12 10:05): ה-DNS של sinai-jewelry.com מנוהל ב-GoDaddy
(ns61/ns62.domaincontrol.com). האתר עצמו יושב ב-Vercel (76.76.21.21). הרשומה go עדיין לא קיימת.
תת-הדומיין החדש לא נוגע באתר הקיים - רק רשומה אחת נוספת.

## א. רשומות DNS - למנהל הדומיין (להעתקה, שורה לכל רשומה)

ב-GoDaddy: My Products → Domain → DNS → Add New Record.

| סוג  | שם (Name/Host)                       | יעד (Value/Points to)            | TTL          |
|------|--------------------------------------|----------------------------------|--------------|
| CNAME | go                                   | yahavmor.github.io               | 1 Hour (ברירת מחדל) |
| TXT   | _github-pages-challenge-yahavmor     | קוד האימות מ-GitHub (ראו ב')     | 1 Hour       |

שורות להעתקה:

    CNAME   go                                   yahavmor.github.io
    TXT     _github-pages-challenge-yahavmor     <קוד אימות - יהב מעביר בזום>

הערות:
- ה-CNAME הוא הרשומה היחידה שחובה. בלי Proxy/CDN (ב-GoDaddy אין כזה, פשוט רשומה רגילה).
- אם GoDaddy כבר מציג רשומה בשם go (לא אמור) - לערוך אותה במקום להוסיף.
- ה-TXT הוא אימות בעלות של GitHub Pages על הדומיין (מומלץ, לא חובה): מונע ממישהו אחר
  "לתפוס" תתי-דומיין של sinai-jewelry.com ב-GitHub Pages. את הקוד רואה רק יהב:
  github.com → Settings → Pages → Add a domain → sinai-jewelry.com → GitHub מציג שם רשומה וקוד.
  אם לא עושים אימות - פשוט לדלג על שורת ה-TXT.
- הפצה: בדרך כלל דקות, עד שעה.

## ב. הריפו ב-GitHub (יהב) - מה ליצור

חשבון: yahavmor (אותו חשבון של funnel.digitalonline.co.il, כי היעד הוא yahavmor.github.io).

1. ריפו חדש: שם **sinai-pages**, Public (GitHub Pages בחינם דורש Public בחשבון אישי),
   בלי README/.gitignore/License (נדחוף תוכן מוכן).
2. אחרי היצירה: לחבר אותו לסשן (add_repo) או לכתוב לי שנוצר - אני דוחף את תוכן
   claude/b169/sinai-pages/ לענף main (כולל קובץ CNAME עם go.sinai-jewelry.com).
3. Settings → Pages: Source = Deploy from a branch, Branch = main, Folder = / (root).
4. באותו מסך: Custom domain = go.sinai-jewelry.com → Save. (אפשר לפני שהרשומה קיימת;
   GitHub יראה "DNS check" עד שה-CNAME מתפשט.)
5. כשהבדיקה ירוקה: לסמן Enforce HTTPS (התעודה מגיעה תוך דקות עד שעה).
6. אופציונלי (לאימות ה-TXT): Settings (של החשבון) → Pages → Add a domain → sinai-jewelry.com.

## ג. תוכן הריפו (מוכן ב-claude/b169/sinai-pages/, נבנה ע"י mk_repo.py)

    engagement.html         https://go.sinai-jewelry.com/engagement.html
    engagement-price.html   https://go.sinai-jewelry.com/engagement-price.html
    wedding.html            https://go.sinai-jewelry.com/wedding.html
    privacy.html            מדיניות פרטיות (טיוטה - לאישור מלי)
    index.html              מפנה ל-engagement.html
    CNAME                   go.sinai-jewelry.com (לא למחוק - בלעדיו הדומיין מתנתק)
    .nojekyll

הדפים כרגע טיוטה (noindex, מקומות שמורים לתמונות, לטלפון ולתנאי ההטבה). דפים עתידיים
(מתנות, לעצמן) נכנסים לאותו ריפו ולאותה רשומה, בלי שינוי DNS.

## ד. בדיקה אחרי הזום

    curl -sI https://go.sinai-jewelry.com/engagement.html | head -1   → HTTP/2 200
