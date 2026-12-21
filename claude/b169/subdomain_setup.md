# ב169 - הוראה למנהל/ת הדומיין של sinai-jewelry.com (טיוטה, יהב מעביר אחרי הפגישה)

## מה מבקשים
להוסיף תת-דומיין אחד לדפי הנחיתה של הקמפיין בגוגל. האתר הראשי (sinai-jewelry.com ו-www) לא משתנה.

**תת-הדומיין (ראשי 21.12 09:50, שם כללי - גם לדפים עתידיים):** `go.sinai-jewelry.com`

## איזו רשומה להוסיף
בניהול ה-DNS של הדומיין (אצל הרשם או אצל ספק ה-DNS, למשל GoDaddy / Namecheap / Cloudflare / ספק האחסון של האתר):

| סוג | שם (Host) | ערך (Points to) | TTL |
|---|---|---|---|
| CNAME | `go` | `yahavmor.github.io` | ברירת מחדל (או 3600) |

- רשומת CNAME אחת בלבד. לא להוסיף רשומות A לתת-הדומיין הזה.
- ב-Cloudflare: מצב "DNS only" (ענן אפור), לא Proxied, כדי שגוגל-פייג'ס ינפיק תעודת HTTPS.
- אין צורך לשנות NS, MX או כל רשומה אחרת של הדומיין.

## מה קורה אחרי זה (בצד שלנו, לא של מנהל הדומיין)
1. הדפים מתפרסמים ב-GitHub Pages בריפו נפרד (כמו האתר שלנו ב-funnel.digitalonline.co.il, שגם הוא GitHub Pages עם CNAME ל-yahavmor.github.io). ריפו אחד של GitHub Pages תומך בדומיין מותאם אחד, לכן הדפים של סיני יושבים בריפו משלהם. יהב אישר ריפו חדש (21.12 09:50).
   **הריפו ליצירה (יהב, בחשבון yahavmor):** שם `sinai-pages`, פרטי (private) או ציבורי - שניהם עובדים עם Pages, ברירת מחדל ציבורי; ענף `main`; בלי תבנית. אחרי היצירה: Settings → Pages → Source: Deploy from a branch, Branch: main, folder: / (root); Custom domain: `go.sinai-jewelry.com`; Enforce HTTPS. בשורש הריפו צריך קובץ `CNAME` עם השורה `go.sinai-jewelry.com` (הבנייה מוסיפה אותו עם הדפים).
2. בהגדרות ה-Pages של הריפו מזינים `go.sinai-jewelry.com` כ-Custom domain ומסמנים Enforce HTTPS (התעודה מונפקת אוטומטית, עד שעה אחרי שה-DNS מתעדכן).
3. בדיקה: `https://go.sinai-jewelry.com/engagement.html` נפתח עם מנעול.

## זמנים
עדכון DNS בדרך כלל תוך דקות, לעיתים עד 24 שעות. אפשר לבקש ממנהל הדומיין לשלוח צילום מסך של הרשומה אחרי ההוספה.

## הערות
- הקבצים שיעלו: engagement.html, engagement-price.html, wedding.html, privacy.html (שמות סופיים ייקבעו עם בן). דפים עתידיים (מתנות, לעצמן) ייכנסו לאותו ריפו ולאותה רשומה.
- עד שהדפים עולים לתת-הדומיין, הטיוטות נבדקות רק בקישורי התצוגה הפרטיים.
