#!/usr/bin/env python3
# ב169 - תכשיטי סיני: דפים מקדימים לגוגל (טיוטות לבדיקה, לא מקושרות, noindex).
# גרסה 7 (22.12, לפי 10 העקרונות מהדוגמאות של צ'אט תכשיטי סיני: שמנת + כחול-לילה, "קבעו פגישה" בכותרת, וואטסאפ צף, פס פגישה, רצועת אמון, צורות יהלום, "החל מ-") על בסיס גרסה 6 (22.12, בן: יוקרתי יותר - גופן Bona Nova, טופס עם מסגרת זהב ועומק, כפתור עם ברק עדין, כניסה רכה) על בסיס גרסה 5 (22.12, בקשת בן דרך יהב: לשדרג לפני שעולים, לא מוציאים כסף על קמפיין עד שהדפים ממירים).
#  המבנה לכל 5 הדפים (השראה מדף מתחרה - מבנה בלבד, בלי טקסט, תמונות או עיצוב משם):
#  1. לוגו בראש (מהאתר שלה, רקע שחור). 2. מסך ראשון: משפטי כוח וביטחון + טופס מיד (שם וטלפון).
#  3. כפתור ראשי "לתיאום שיחת ייעוץ", משני "לקטלוג" -> גלריה בתוך הדף. 4. וואטסאפ וטלפון בכל דף (ראש, פס תחתון).
#  5. מתחת לטופס: "אחרי שתשאירו פרטים ניצור קשר לשיחה קצרה לבדיקת התקציב והעלויות".
#  6. מחירי יצרן, ניקיון לכל החיים, שינוי מידה לכל החיים - מסומנים "לאישור מלי". 7. תמונות גדולות - זמנית מהאתר שלה (img/).
#  8. תחתית: כתובת (מקום שמור - לא נמצאה באתר), שעות מהאתר, ניווט, "כל הזכויות שמורות". 9. סריף עברי, שחור/שמנת/זהב.
#  מגרסה 4 (נשאר): דפי תודה לכל קהל (sinai_thanks_*.html), קליטת לידים ל-FORM_HOOK (ריק = טיוטה), אירועי מדידה.
#  22.12 (יהב, גוגל אנליטיקס): תג GTM-NDGNQ6SF בכל 9 הדפים לפי ההתקנה הידנית + gtag ישיר ל-G-RF2JQ91N50 לבדיקה;
#    אירועים בשמות המדויקים generate_lead / whatsapp_click / phone_click עם page ו-audience בלבד. אם יוגדר תג GA4 בתוך
#    ה-Tag Manager לאותו נכס - לרוקן GOOGLE_TAG_ID כדי לא לספור פעמיים.
# גרסה 8 (24.12, סקירת מלי לפני גוגל + הפתק של מלי 23.12, דרך ראשי): בכל דף רק המוצר שלו, מחירים/הוכחה חברתית/שעות/חניה מוסתרים עד שמלי שולחת,
#   בלי הטבות מעורפלות ובלי 'חינם', וואטסאפ צף עם הודעה לפי דף, נישואין: זהב/רוחב/חריטה/מחיר לזוג במקום צורת היהלום, כותרות לפי החיפוש, בלוק הגעה עם הכתובת.
# גרסה 12 (25.12, התשובות של מלי דרך ראשי): כרטיס הטבעת להצעה עם "חצי קראט, זהב 14 קראט", שורת חניה בבלוק ההגעה, דף הנישואין לא מקושר (מלי לא מוכרת כרגע; הקובץ נשאר, noindex).
# הרצה: python3 claude/b169/mk_pages.py  -> כותב 5 דפים, 4 דפי תודה ו-privacy.html לתיקייה הזו. התמונות: img/.
import os, re, html, json

HERE = os.path.dirname(os.path.abspath(__file__))

# מקומות שמורים - המספרים ממלי ויהודה (ספרות בלבד, בינלאומי: 9725XXXXXXX). יהב מעביר.
# 23.12 (מאשר יהב דרך ראשי): פריסה לבדיקה של מלי - בלי תוויות פנימיות, המספר של העסק מהאתר שלה (tel/wa.me באתר sinai-jewelry.com).
PUBLIC = True        # True = בלי "לאישור מלי"/"טיוטה"/"ממלי" על הדף; מקומות שמורים בנוסח ניטרלי. False = גרסת העבודה עם התוויות.
PHONES = {"mali": "972542203069", "yehuda": ""}   # המספר של העסק מהאתר שלה (23.12). מספר שני (יהודה) - ריק עד שיהב מעביר.
NAMES = {"mali": "מלי", "yehuda": "יהודה"}
TRACK_HOOK = ""      # ריק בטיוטה. הוק מדידה (התראה), רק אחרי "מאשר".
META_PIXEL_ID = ""   # מקום שמור - פיקסל מטא של מלי. ריק = לא נטען.
GOOGLE_TAG_ID = "G-RF2JQ91N50"   # מזהה המדידה של נכס גוגל אנליטיקס "דפי נחיתה - תכשיטי סיני" (ראשי 22.12 09:21). gtag ישיר, לבדיקה.
GTM_ID = "GTM-NDGNQ6SF"          # תג גוגל / Tag Manager לפי ההתקנה הידנית (יהב 22.12). ריק = לא נטען.
FORM_HOOK = "https://hook.eu1.make.com/e5iol36dawf3ai4hc7iluxy3gpl79dou"   # ב169: Make 9351104 → גיליון בדרייב של יהב + מייל התראה. ריק = טיוטה, הטופס לא שולח.
SITE_URL = "https://sinai-jewelry.com"   # האתר - קישור רק בדף התודה.
INSTAGRAM_URL = "https://www.instagram.com/sinai_diamond_jeweller_/"   # מהאתר שלה - קישור רק בדף התודה.
ADS_LABELS = {"form_submit": "", "wa_click": "", "call_click": ""}  # תוויות המרה Google Ads (AW-XXXX/yyyy). ריק = בלי.
WA_MSG = "היי, הגעתי מהאתר ואשמח לפרטים על {what}"
WA_MSG_QUOTE = "היי, ראיתי את הטבעות באתר ואשמח להצעת מחיר לטבעת אירוסין. התקציב שלי בערך: "   # גרסה 16 (31.12, הצעת סיני פרק 2, נוסח מדויק דרך ראשי 16:18): הודעה מוכנה להצעת מחיר בדפי האירוסין
PROPOSAL = {   # גרסה 16: הנוסחים המדויקים מההצעה של צ'אט סיני (ראשי 16:18) - רק טענות שכבר בדפים/אצל מלי
    "h1": "טבעת אירוסין החל מ-1,000 ₪ - ישירות מהסדנה בבורסת היהלומים",
    "sub": "עיצוב אישי, מחירי יצרן ותעודה לכל תכשיט. 40 שנות ניסיון.",
    "trust": ["מחירי יצרן", "תעודה לכל תכשיט", "סקיצה ואישור לפני הייצור", "ניקוי לכל החיים", "שינוי מידה בלי תשלום"],   # 16:27: יהודה אישר (דרך יהב) סקיצה ואישור, ניקוי לכל החיים, שינוי מידה בלי תשלום
    "wa_btn": "וואטסאפ - קבלו הצעת מחיר", "call_btn": "חיוג",
    "reasons": ["שלחו לנו תמונה של טבעת שאהבתם - נחזור עם הצעת מחיר לפי התקציב שלכם.", "יהלום טבעי או יהלום מעבדה - נסביר את ההבדל במחיר בשיחה קצרה.", "פגישה פרטית בבורסה או בבית שלכם, בתיאום מראש.", "סקיצה ואישור לפני הייצור, ניקוי לכל החיים ושינוי מידה בלי תשלום."],
    "price_row": "טבעת להצעה: יהלום מעבדה חצי קראט, זהב 14 קראט - החל מ-1,000 ₪",
    "price_row2": "טבעת עם יהלום טבעי - החל מ-1,500 ₪", "price_note": "המחיר משתנה לפי גודל, צבע וניקיון האבן",   # 16:27: יהודה, דרך יהב
    "reason4": "סקיצה ואישור לפני הייצור, ניקוי לכל החיים ושינוי מידה בלי תשלום.",   # 16:27
    "lab_anchor": "יהלום מעבדה חצי קראט מ-1,000 ₪",
    "budget_opts": ["עד 2,000 ₪", "2,000-5,000 ₪", "5,000 ₪ ומעלה"],
}   # בחוץ עד אישור מלי: "לא משלמים על משהו שלא ראיתם", "שינוי מידה אחרי ההצעה עלינו"   # גרסה 8: הודעה מוכנה לפי הדף (what של הדף)
IMG = "img/"         # התמונות (זמנית מהאתר שלה; עד שמלי שולחת מקור)

BIZ = "תכשיטי סיני"
APPROVE = "" if PUBLIC else "לאישור מלי"
ADDRESS = "בורסת היהלומים, תובל 23, בניין נועם, חדר 7-16, רמת גן"   # גרסה 11 (24.12): הכתובת המלאה לפי כתב היד של מלי
ADDRESS_NOTE = "" if PUBLIC else "הכתובת המדויקת (בניין וקומה) - " + APPROVE
HOURS = "א'-ה' 10:00-21:00, בתיאום מראש"   # גרסה 11 (24.12): ממלי
PARKING = "מי שמגיע אלינו מצטרף להסדר החניה של בניין נועם, עם 30% הנחה. נסביר בתיאום הפגישה."   # גרסה 12 (25.12): ממלי, מילה במילה
BY_APPOINTMENT = "בתיאום פגישה מראש"
HOME_VISIT = "אפשר לתאם פגישה אישית גם בבית הלקוח, בתיאום מראש"   # גרסה 14 (25.12): המשפט של מלי מילה במילה - רצועת האמון, תיבת ההגעה
NAV_URL = "https://www.google.com/maps/search/?api=1&query=" + "תכשיטי+סיני+תובל+23+רמת+גן"   # גרסה 11: עם הרחוב
PRIMARY = "לתיאום שיחת ייעוץ"
SECONDARY = "לקטלוג"
AFTER_FORM = "אחרי שתשאירו פרטים ניצור קשר לשיחה קצרה לבדיקת התקציב והעלויות."
NO_COMMIT = "ללא התחייבות לרכישה."
# סעיף 6 - כולם "לאישור מלי"
PROMISES = ["פגישה אישית בבורסת היהלומים, רמת גן", "40 שנות ניסיון", "מחירי יצרן", "תעודה לכל תכשיט", "סקיצה אישית ואישור מראש לפני הייצור", "אפשר לתאם פגישה אישית גם בבית הלקוח, בתיאום מראש"]   # גרסה 14 (25.12, מלי): בלי "חנות"; המשפט של מלי מילה במילה  # גרסה 9 (24.12): מלי אישרה "מחירי יצרן" ו"תעודה לכל תכשיט"
TERMS_PLACEHOLDER = "" if PUBLIC else "התנאי העיקרי של ההטבה - נוסח ממלי (מקום שמור). חובה לפי חוק הגנת הצרכן וכללי גוגל."
PRODUCT_SLOTS = 3
# גרסה 8 - מקומות שמורים שמוסתרים עד שמלי שולחת (לא ממציאים מספרים או ביקורות):
# גרסה 15 (31.12, יהודה בקבוצה 15:56, דרך ראשי): "from_price" לדף - שורת "החל מ-" במסך הראשון (אירוסין: טבעות אירוסין החל מ-1,000 ₪; מתנה ולעצמך: תליונים החל מ-800 ₪). בלי מחירים לפריטים אחרים.
PRICES = {}            # "החל מ-" לכל דגם, לפי slug: {"engagement": ["4,900", "", ""]} - ריק = שורת המחיר לא מוצגת
BUDGET_EXAMPLES = []   # דף התקציב: 3 דוגמאות לפי טווח, [("עד 5,000 ₪", "תיאור קצר"), ...] - ריק = הבלוק לא מוצג
SOCIAL = {"since": "", "reviews": [], "customers_img": "",
          # גרסה 12.1 (25.12): 4 הודעות וואטסאפ מלקוחות שמלי שלחה (חתוכות, בלי שמות ותמונות פרופיל), כתמונות, בלי כוכבים; הכותרת "מה כתבו לנו זוגות"
          "shots": [("review-1.jpg", 595, 315), ("review-2.jpg", 715, 525), ("review-3.jpg", 745, 515), ("review-4.jpg", 645, 295)],
          "shots_title": "מה כתבו לנו זוגות"}   # הוכחה חברתית: שנת התחלה ("1998"), ביקורות [("שם פרטי", "טקסט")], תמונת לקוחות (קובץ ב-img/) - ריק = הבלוק לא מוצג
WEDDING_SPECS = [("סוגי זהב", ""), ("רוחב הטבעת", ""), ("חריטה", ""), ("מחיר לזוג", "")]   # נישואין: הפרטים ממלי; ריק = "יתווסף בקרוב"
PHOTO_NOTE = "" if PUBLIC else "התמונות זמנית מהאתר של תכשיטי סיני, עד שמלי שולחת מקור - " + APPROVE

# טקסט חלופי לתמונות (נגישות, ת"י 5568). כשמלי תשלח תמונות אמיתיות - לעדכן כאן.
IMG_ALT = {
    "collection.jpg": "מבחר טבעות יהלומים, צמיד ושרשרת זהב על משטח שיש שחור",   # לא בשימוש מגרסה 8 (מוצרים מעורבים)
    "necklace.jpg": "שרשרת יהלומים מזהב עם תליון טיפה על צוואר של אישה",
    "pendant.jpg": "תליון יהלום עגול על שרשרת זהב",
    "bracelet.jpg": "צמיד טניס יהלומים מזהב על פרק יד",
    "earrings.jpg": "זוג עגילי יהלומים בצורת טיפה על מעמד קטיפה שחור",
    # גרסה 10 (24.12): התמונות של מלי (01-07, 11-12), מכווצות ל-150KB ומטה
    "ring-emerald.jpg": "טבעת אירוסין עם יהלום אמרלד על יד",
    "ring-round.jpg": "טבעת אירוסין עם יהלום עגול על יד",
    "ring-oval-marquise.jpg": "טבעת אירוסין עם יהלום אובל ומרקיזות בצדדים על יד",
    "ring-oval-yellow.jpg": "טבעת אירוסין מזהב צהוב עם יהלום אובל על יד",
    "ring-radiant-yellow.jpg": "טבעת אירוסין מזהב צהוב עם יהלום רדיאנט על יד",
    "ring-round-thin-yellow.jpg": "טבעת אירוסין עדינה מזהב צהוב עם יהלום עגול על יד",
    "lab-ring-hand.jpg": "טבעת זהב צהוב עם יהלום מעבדה עגול על יד",
    "lab-ring-white.jpg": "טבעת זהב צהוב עם יהלום מעבדה עגול על רקע לבן",
    "couple-hands.jpg": "ידיים של זוג, יד על יד, עם טבעת",
    "couple-hands-cactus.jpg": "זוג מרים ידיים משולבות מול השמיים",
    # גרסה 11 (24.12): 09 ו-10 - הזוגות הסכימו (מלי)
    "couple-proposal.jpg": "הצעת נישואין על ברך אחת בשקיעה, עם נרות ופרחים לבנים",
    "couple-ring-face.jpg": "יד עם טבעת אירוסין על לחי של גבר מחייך, על רקע הים",
}
# גרסה 16.1 (31.12 16:35, ראשי): 9 צילומים אמיתיים מהחנות + סרטון 5 שניות בלי קול (תיקיית Drive של יהב). WebP 900px, הסרטון 576x1024 בלי שמע. בלי תמונות בינה מלאכותית, בלי זוגות/לקוחות.
REAL = ("מהסדנה שלנו בבורסה", [
    ("real-video-vine-halo-ring.mp4", "טבעת הילה בסדנה"),
    ("real-09-vine-halo-ring-sinai-cards.webp", "טבעת הילה - עם הכרטיסים שלנו"),
    ("real-02-bracelet-and-rings-over-sketches.webp", "צמיד וטבעות על הסקיצות - סקיצה ואישור לפני הייצור"),
    ("real-01-oval-and-square-rings.webp", "טבעת אובל וטבעת מרובעת"),
    ("real-04-emerald-cut-ring-closeup.webp", "יהלום אמרלד מקרוב"),
    ("real-06-radiant-ring-closeup.webp", "יהלום רדיאנט מקרוב"),
    ("real-07-two-rings-square-and-pear.webp", "שתי טבעות - מרובעת וטיפה"),
    ("real-03-ring-store-display.webp", "טבעת מול תצוגת החנות"),
    ("real-05-ring-on-hand-table.webp", "טבעת על היד, בסדנה"),
    ("real-08-ring-at-display-case.webp", "טבעת ליד הוויטרינה"),
])
# 16:42 (ראשי): 3 צילומי צמידים אמיתיים - צמידי החוט ליד "צמידים החל מ-900 ₪" (מתנה ולעצמך), צמיד הטניס בגלריה
REAL_MORE = {   # 16:46 (ראשי): עוד 18 צילומים - טבעות לדפי האירוסין, צמידים ושרשרת היד למתנה ולעצמך, צמיד הגבר למתנה. כפילויות - גרסה אחת בכל דף, בלי כיתוב על התמונה
    "engagement": [("all-12-model-oval-ring.webp", "טבעת אובל על היד"), ("all-02-two-rings-table.webp", "טבעת אובל וטבעת שתי אבנים"), ("all-01-band-ring-hand.webp", "טבעת שורה משובצת"),
                   ("all-22-proposal-desert-night.webp", "הרגע של ההצעה"), ("all-25-hand-display-with-text.webp", "טבעות מול הוויטרינה"), ("all-24-model-round-ring.webp", "טבעת עגולה על היד")],
    "engagement-price": [("all-20-model-oval-ring-b.webp", "טבעת אובל על היד"), ("all-14-two-rings-table-b.webp", "טבעת אובל וטבעת שתי אבנים"), ("all-13-eternity-band-finger.webp", "טבעת איטרניטי"),
                         ("all-03-marquise-ring-red-box-small.webp", "טבעת מרקיזה בקופסה"), ("all-24-model-round-ring.webp", "טבעת עגולה על היד"), ("all-22-proposal-desert-night.webp", "הרגע של ההצעה")],
}
REAL_SMALL = {"all-03-marquise-ring-red-box-small.webp"}   # 16:55 (ראשי): הקובץ הקטן - רק כאריח קטן
CORDS = [("real-10-black-cord-bracelet-diamond.webp", "צמיד חוט שחור עם יהלום"), ("real-11-pink-cord-bracelet-diamond.webp", "צמיד חוט ורוד עם יהלום")]
REAL_ALT = {"all-01-band-ring-hand.webp": "טבעת זהב עם שורת יהלומים על אצבע", "all-02-two-rings-table.webp": "יד עם טבעת יהלום אובל וטבעת שתי אבנים", "all-03-marquise-ring-red-box-small.webp": "טבעת זהב עם יהלום מרקיזה בקופסה אדומה",
    "all-04-star-hand-chain-sinai-bag.webp": "שרשרת יד זהב עם מגן דוד, לצד שקית וקופסה של תכשיטי סיני", "all-06-bracelet-rings-sofa.webp": "יד עם צמיד זהב, טבעת אובל וטבעת שורה על ספה", "all-12-model-oval-ring.webp": "טבעת יהלום אובל על יד, מקרוב",
    "all-13-eternity-band-finger.webp": "טבעת איטרניטי משובצת על אצבע", "all-14-two-rings-table-b.webp": "יד עם טבעת יהלום אובל וטבעת שתי אבנים על שולחן", "all-20-model-oval-ring-b.webp": "טבעת יהלום אובל על יד",
    "all-21-bracelet-rings-sofa-b.webp": "יד עם צמיד זהב ושלוש טבעות", "all-22-proposal-desert-night.webp": "הצעת נישואין במדבר בלילה, ענידת טבעת", "all-24-model-round-ring.webp": "טבעת יהלום עגול על יד",
    "all-25-hand-display-with-text.webp": "יד עם שלוש טבעות יהלום מול ויטרינה בחנות", "all-27-star-hand-chain-marble.webp": "שרשרת יד זהב עם מגן דוד וטבעת, על שיש", "all-28-man-black-tennis-bracelet.webp": "גבר עם צמיד טניס שחור וטבעת",
    "real-10-black-cord-bracelet-diamond.webp": "צמיד חוט שחור עם יהלום קטן וסוגר זהב", "real-11-pink-cord-bracelet-diamond.webp": "צמיד חוט ורוד עם יהלום על כף יד", "real-12-black-tennis-bracelet-from-video.webp": "צמיד טניס זהב עם אבנים שחורות ויהלומים על כף יד",
    "real-01-oval-and-square-rings.webp": "יד עם טבעת יהלום אובל וטבעת יהלום מרובעת, בסדנה", "real-02-bracelet-and-rings-over-sketches.webp": "יד עם צמיד זהב ושתי טבעות מונחת על דפי סקיצות של תכשיטים",
    "real-03-ring-store-display.webp": "יד עם טבעת יהלום מול תצוגת שרשראות בחנות", "real-04-emerald-cut-ring-closeup.webp": "תקריב של טבעת יהלום אמרלד על אצבע", "real-05-ring-on-hand-table.webp": "יד עם טבעת יהלום ליד שולחן העבודה",
    "real-06-radiant-ring-closeup.webp": "תקריב של טבעת יהלום רדיאנט על אצבע", "real-07-two-rings-square-and-pear.webp": "יד עם טבעת יהלום מרובע וטבעת יהלום טיפה", "real-08-ring-at-display-case.webp": "יד עם טבעת יהלום ליד ויטרינת החנות",
    "real-09-vine-halo-ring-sinai-cards.webp": "יד עם טבעת הילה משובצת, ברקע כרטיסי ביקור של תכשיטי סיני", "real-video-poster.webp": "טבעת הילה משובצת על יד, בסדנה"}
IMG_ALT.update(REAL_ALT)
MOMENT = ("הרגע שאחרי ה'כן'", ["couple-proposal.jpg", "couple-ring-face.jpg", "couple-hands.jpg", "couple-hands-cactus.jpg"])   # גרסה 14: גם 11 ו-12 (היו רק בדף הנישואין)   # גרסה 11: שורה בדף האירוסין, בלי שמות ובלי "לקוחות"
# גרסה 10: גלריית 6 הטבעות על היד בדף האירוסין - כיתוב רק לפי מה שרואים (בלי מחיר, בלי "מהקולקציה שלנו")
RINGS = [("ring-emerald.jpg", "אמרלד"), ("ring-round.jpg", "עגול"), ("ring-oval-marquise.jpg", "אובל עם מרקיזות"),
         ("ring-oval-yellow.jpg", "אובל בזהב צהוב"), ("ring-radiant-yellow.jpg", "רדיאנט בזהב צהוב"), ("ring-round-thin-yellow.jpg", "עגול עדין בזהב צהוב")]
LAB_TEXT = "טבעת להצעה - יהלום מעבדה חצי קראט, זהב 14 קראט, החל מ-1,000 ₪"   # גרסה 12 (25.12): מילה במילה כמו שמלי כתבה; המחיר כטקסט בדף, לא בתמונה
IMG_TALL = {"couple-hands-cactus.jpg", "real-02-bracelet-and-rings-over-sketches.webp"}   # תמונות לאורך - נחתכות 4:5 במקום 16:10
# גרסה 13 (25.12, ראשי): תמונות המתנה ולעצמך ממלי (תיקיית Drive gift-*), WebP ברוחב 1200 ואיכות 75. כיתוב לפי הצורה בלבד, טקסט חלופי לפי מה שרואים.
CATALOG = {
    "all-04-star-hand-chain-sinai-bag.webp": ("שרשרת יד עם מגן דוד", "שרשרת יד זהב עם מגן דוד, לצד שקית וקופסה של תכשיטי סיני"), "all-27-star-hand-chain-marble.webp": ("שרשרת יד עם מגן דוד", "שרשרת יד זהב עם מגן דוד וטבעת, על שיש"),
    "all-06-bracelet-rings-sofa.webp": ("צמיד זהב וטבעות", "יד עם צמיד זהב, טבעת אובל וטבעת שורה על ספה"), "all-21-bracelet-rings-sofa-b.webp": ("צמיד זהב וטבעות", "יד עם צמיד זהב ושלוש טבעות"), "all-28-man-black-tennis-bracelet.webp": ("צמיד טניס שחור לגבר", "גבר עם צמיד טניס שחור וטבעת"),   # 16:46
    "real-12-black-tennis-bracelet-from-video.webp": ("צמיד טניס שחור עם יהלומים", "צמיד טניס זהב עם אבנים שחורות ויהלומים על כף יד"),   # 16:42
    "real-02-bracelet-and-rings-over-sketches.webp": ("צמיד על הסקיצות - סקיצה ואישור לפני הייצור", "יד עם צמיד זהב ושתי טבעות מונחת על דפי סקיצות של תכשיטים"),   # גרסה 16.1: צילום אמיתי מהחנות (ראשי 16:35)
    "gift-03-tennis-oval.webp": ("צמיד טניס", "צמיד טניס עם אבנים אובליות על פרק יד"),
    "gift-11-pendant-green.webp": ("תליון טיפה", "תליון טיפה עם אבן ירוקה ומסגרת אבנים קטנות על שרשרת דקה"),
    "gift-13-earrings-sapphire.webp": ("עגילי פרח", "עגיל פרח עם אבן כחולה במרכז ואבנים קטנות מסביב, על אוזן"),
    "gift-09-earrings-princess.webp": ("עגילים צמודים", "עגיל צמוד עם אבן מרובעת על אוזן"),
    "gift-12-pendant-circle.webp": ("תליון עיגול", "תליון עיגול משובץ אבנים קטנות על צוואר"),
    "gift-04-bracelet-marquise.webp": ("צמיד מרקיזה", "צמיד דק עם אבן מרקיזה אחת על פרק יד"),
    "gift-01-bracelet-letters.webp": ("צמיד אותיות - בהתאמה אישית", "צמיד שרשרת כפול עם שלוש אותיות משובצות על פרק יד"),
    "birth-mom-02-pendant-mom.webp": ("תליון אמא - מתנה ליולדת", "תליון עם האותיות MOM משובצות אבנים קטנות, על שרשרת דקה"),
    "gift-10-ring-heart-red.webp": ("טבעת לב", "טבעת עם אבן לב אדומה ומסגרת אבנים קטנות על אצבע"),
    "gift-06-ring-emerald-heart.webp": ("טבעת שתי אבנים - מלבן ולב", "טבעת פתוחה עם שתי אבנים, מלבנית ולב, על אצבע"),
    "gift-05-ring-eternity-pear.webp": ("טבעת איטרניטי - טיפות", "טבעת עם שורת אבנים בצורת טיפה על אצבע"),
    "gift-08-ring-sapphire-pear.webp": ("טבעת טיפה", "טבעת עם אבן טיפה כחולה ומסגרת אבנים קטנות על אצבע"),
    "gift-02-bracelets-set.webp": ("סט צמידים", "כמה צמידים דקים, בכל אחד אבן בצורה אחרת, על פרק יד"),
    "gift-07-bracelet-yellow-gold.webp": ("צמיד משובץ", "צמיד קשיח משובץ אבנים עגולות ומלבניות על פרק יד"),
    # גרסה 14 (25.12, מלי): מתנת לידה (לאבא) והמקבץ הישראלי (בלי 06 - הכיתוב בתליון משובש)
    "birth-dad-01-bracelet-feet-man.webp": ("צמיד כפות רגליים", "צמיד עם שתי כפות רגליים משובצות, לבנה ושחורה, על פרק יד של גבר"),
    # גרסה 14.1 (25.12, מלי): 3 תמונות חדשות (צולמו לאורך, נחתכו לריבוע סביב הצמיד) וצמיד האותיות 01 (אותיות של אבא, אמא והילדה - מלי)
    "birth-mom-04-bracelet-i-love-mom-real.webp": ("צמיד I love MOM", "צמיד עם הכיתוב I love MOM באותיות משובצות ושורת אבנים, על פרק יד"),
    "birth-mom-03-bracelet-hamsa-names.webp": ("צמיד חמסות עם שמות הילדים - בהתאמה אישית", "צמיד זהב עם לוחיות שמות וחמסות משובצות לסירוגין, על פרק יד"),
    "birth-mom-05-bracelet-three-names.webp": ("צמיד שמות - בהתאמה אישית", "צמיד זהב עם שלושה עיגולים, אבן בכל אחד ושם חרוט, על שרשרת דקה"),
    "birth-mom-01-bracelet-i-love-mom.webp": ("צמיד אותיות של המשפחה - בהתאמה אישית", "צמיד קשיח עם אותיות ולבבות משובצים, על פרק יד"),
    "israeli-01-flag.webp": ("תליון דגל ישראל", "תליון בצורת דגל ישראל משובץ אבנים לבנות וכחולות, על שרשרת זהב"),
    "israeli-02-golani-gold.webp": ("תליון ״גולני שלי״", "תליון זהב בצורת עץ עם הכיתוב גולני שלי, על שרשרת דקה"),
    "israeli-07-paratroopers.webp": ("כנפי הצנחנים", "תליון כסף בצורת כנפי צנחנים, על שרשרת דקה"),
    "israeli-03-yemin-hashem.webp": ("תליון עיגול - ״ימין השם״", "תליון עיגול משובץ עם כיתוב, על שרשרת דקה"),
    "israeli-04-shield-sword-wings.webp": ("תליון מגן - חרב וכנפיים", "תליון כסף בצורת מגן עם חרב וכנפיים, על צוואר"),
    "israeli-05-israel-map.webp": ("תליון מפת ישראל", "תליון זהב בצורת מפת ישראל עם מגן דוד, על שרשרת דקה"),
    "israeli-08-collection.webp": ("המקבץ", "מבחר תליונים מזהב ומכסף - מגן דוד, חי, חמסה, פרסה ו״גולני שלי״"),
}
IMG_ALT.update({k: v[1] for k, v in CATALOG.items()})
# גרסה 14 (25.12, מלי): כל 13 תמונות המתנה בשני הדפים ([0] = המסך הראשון); תליון אמא עבר למקבץ "מתנת לידה"
GIFT_IMGS = ["gift-03-tennis-oval.webp", "real-02-bracelet-and-rings-over-sketches.webp", "real-12-black-tennis-bracelet-from-video.webp", "all-04-star-hand-chain-sinai-bag.webp", "all-06-bracelet-rings-sofa.webp", "all-28-man-black-tennis-bracelet.webp", "gift-11-pendant-green.webp", "gift-13-earrings-sapphire.webp", "gift-09-earrings-princess.webp", "gift-12-pendant-circle.webp",
             "gift-04-bracelet-marquise.webp", "gift-01-bracelet-letters.webp", "gift-10-ring-heart-red.webp", "gift-02-bracelets-set.webp", "gift-05-ring-eternity-pear.webp",
             "gift-06-ring-emerald-heart.webp", "gift-07-bracelet-yellow-gold.webp", "gift-08-ring-sapphire-pear.webp"]
SELF_IMGS = ["gift-06-ring-emerald-heart.webp", "real-02-bracelet-and-rings-over-sketches.webp", "real-12-black-tennis-bracelet-from-video.webp", "all-27-star-hand-chain-marble.webp", "all-21-bracelet-rings-sofa-b.webp", "gift-05-ring-eternity-pear.webp", "gift-08-ring-sapphire-pear.webp", "gift-10-ring-heart-red.webp", "gift-02-bracelets-set.webp",
             "gift-07-bracelet-yellow-gold.webp", "gift-09-earrings-princess.webp", "gift-13-earrings-sapphire.webp", "gift-12-pendant-circle.webp", "gift-01-bracelet-letters.webp",
             "gift-03-tennis-oval.webp", "gift-04-bracelet-marquise.webp", "gift-11-pendant-green.webp"]
BIRTH = ("מתנת לידה", [   # גרסה 14: מקבץ קטן בדף המתנה, אחרי הגלריה; גרסה 14.1: "לאמא" 5 פריטים לפי הסדר של ראשי, "לאבא" כמו שהיה
    ("לאמא", [("birth-mom-02-pendant-mom.webp", "תליון אמא"), ("birth-mom-04-bracelet-i-love-mom-real.webp", "צמיד I love MOM"),
              ("birth-mom-03-bracelet-hamsa-names.webp", "צמיד חמסות עם שמות הילדים - בהתאמה אישית"), ("birth-mom-05-bracelet-three-names.webp", "צמיד שמות - בהתאמה אישית"),
              ("birth-mom-01-bracelet-i-love-mom.webp", "צמיד אותיות של המשפחה - בהתאמה אישית")]),
    ("לאבא", [("birth-dad-01-bracelet-feet-man.webp", "צמיד כפות רגליים")]),
])
ISRAELI_IMGS = ["israeli-01-flag.webp", "israeli-02-golani-gold.webp", "israeli-07-paratroopers.webp", "israeli-03-yemin-hashem.webp", "israeli-04-shield-sword-wings.webp",
                "israeli-05-israel-map.webp", "israeli-08-collection.webp"]   # גרסה 14: דף נפרד, לא מקושר מדפי הפרסום
ISRAELI_TEXT = "המקבץ הישראלי המיוחד. תכשיטים שנולדו מתוך אהבה לארץ ולאנשים שלה. תליוני גולני שלי וכנפי הצנחנים נתרמו במלחמת חרבות ברזל לחיילים הפצועים, כמחווה קטנה של תודה והוקרה. כי יש תכשיטים שמספרים סיפור, ויש כאלה שנושאים אותו על הלב."   # גרסה 15 (29.12): הנוסח של מלי מילה במילה (דרך ראשי 09:26); עד גרסה 14 היה רק המשפט על התרומה
IMG_NOTE = "התמונות להמחשה."   # גרסה 13: שורה קטנה מתחת לכל גלריה
# גרסה 13: רוחב וגובה לכל תמונה (מהקבצים עצמם) - למניעת קפיצות בטעינה
IMG_SIZE = {
    "all-01-band-ring-hand.webp": (900, 1200), "all-02-two-rings-table.webp": (896, 1195), "all-03-marquise-ring-red-box-small.webp": (215, 464), "all-04-star-hand-chain-sinai-bag.webp": (900, 1125), "all-06-bracelet-rings-sofa.webp": (896, 1195),
    "all-12-model-oval-ring.webp": (896, 1195), "all-13-eternity-band-finger.webp": (900, 1200), "all-14-two-rings-table-b.webp": (896, 1195), "all-20-model-oval-ring-b.webp": (896, 1195), "all-21-bracelet-rings-sofa-b.webp": (896, 1195),
    "all-22-proposal-desert-night.webp": (900, 503), "all-24-model-round-ring.webp": (896, 1195), "all-25-hand-display-with-text.webp": (896, 1194), "all-27-star-hand-chain-marble.webp": (900, 1125), "all-28-man-black-tennis-bracelet.webp": (555, 1200),
    "real-10-black-cord-bracelet-diamond.webp": (900, 900), "real-11-pink-cord-bracelet-diamond.webp": (675, 1200), "real-12-black-tennis-bracelet-from-video.webp": (888, 1200),
    "real-01-oval-and-square-rings.webp": (900, 1200), "real-02-bracelet-and-rings-over-sketches.webp": (900, 1200), "real-03-ring-store-display.webp": (900, 1200), "real-04-emerald-cut-ring-closeup.webp": (900, 1200),
    "real-05-ring-on-hand-table.webp": (900, 1200), "real-06-radiant-ring-closeup.webp": (900, 1200), "real-07-two-rings-square-and-pear.webp": (900, 1200), "real-08-ring-at-display-case.webp": (675, 1200), "real-09-vine-halo-ring-sinai-cards.webp": (900, 1200),
    "ring-emerald.jpg": (1100, 820), "ring-round.jpg": (1100, 949), "ring-oval-marquise.jpg": (1100, 908), "ring-oval-yellow.jpg": (1100, 908),
    "ring-radiant-yellow.jpg": (1100, 825), "ring-round-thin-yellow.jpg": (1100, 935), "couple-hands.jpg": (1100, 733), "couple-hands-cactus.jpg": (600, 900),
    "couple-proposal.jpg": (675, 900), "couple-ring-face.jpg": (675, 900), "necklace.jpg": (1024, 1024), "bracelet.jpg": (1024, 1024), "earrings.jpg": (1024, 1024), "pendant.jpg": (1024, 1024),
    "gift-03-tennis-oval.webp": (1200, 1200), "gift-11-pendant-green.webp": (1200, 930), "gift-13-earrings-sapphire.webp": (1200, 1200), "gift-09-earrings-princess.webp": (1200, 944),
    "gift-12-pendant-circle.webp": (1200, 930), "gift-04-bracelet-marquise.webp": (1200, 884), "gift-01-bracelet-letters.webp": (1200, 1600), "birth-mom-02-pendant-mom.webp": (1200, 1125),
    "gift-10-ring-heart-red.webp": (1200, 976), "gift-06-ring-emerald-heart.webp": (1200, 976), "gift-05-ring-eternity-pear.webp": (1200, 796), "gift-08-ring-sapphire-pear.webp": (1200, 976),
    "gift-02-bracelets-set.webp": (1200, 892), "gift-07-bracelet-yellow-gold.webp": (1200, 1600),
    "birth-dad-01-bracelet-feet-man.webp": (1200, 960), "birth-mom-03-bracelet-hamsa-names.webp": (1040, 1040), "birth-mom-04-bracelet-i-love-mom-real.webp": (1040, 1040),
    "birth-mom-05-bracelet-three-names.webp": (1040, 1040), "birth-mom-01-bracelet-i-love-mom.webp": (1200, 976), "israeli-01-flag.webp": (1200, 976), "israeli-02-golani-gold.webp": (1200, 1050), "israeli-03-yemin-hashem.webp": (1200, 1020),
    "israeli-04-shield-sword-wings.webp": (1200, 1020), "israeli-05-israel-map.webp": (1200, 675), "israeli-07-paratroopers.webp": (1120, 2000), "israeli-08-collection.webp": (1200, 675),
}
def img_wh(f, default=(1024, 1024)):
    return 'width="%d" height="%d"' % IMG_SIZE.get(f, default)

# גרסה 7: אייקוני קו דק לרצועת האמון ולצורות היהלום (inline SVG, בלי קבצים)
_SVG = '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">%s</svg>'
TRUST_ICONS = [
    _SVG % '<path d="M4 28h24M6 28V12l10-7 10 7v16M12 28v-8h8v8"/>',                                   # חנות
    _SVG % '<rect x="5" y="6" width="22" height="20" rx="2"/><path d="M9 12h14M9 16h14M9 20h8"/>',     # תעודה
    _SVG % '<path d="M16 4l6 6-6 18-6-18 6-6zM10 10h12M13 10l3 18M19 10l-3 18"/>',                    # יהלום
    _SVG % '<circle cx="16" cy="18" r="8"/><path d="M12 8l4-4 4 4"/><path d="M16 14v4l3 2"/>',         # ניקוי/מידה
]
TRUST_ICONS.insert(1, _SVG % '<path d="M5 17V6h11l11 11-11 11z"/><circle cx="10" cy="11" r="2"/>')          # מחירי יצרן (תג מחיר)
TRUST_ICONS.insert(1, _SVG % '<path d="M9 4h14M9 28h14M11 4v5l5 7-5 7v5M21 4v5l-5 7 5 7v5"/>')   # גרסה 11: 40 שנות ניסיון (שעון חול)
DIAMOND_SHAPES = [   # גרסה 9 (24.12): 12 צורות מהתמונה של מלי, חתוכות ל-img/shape-*.jpg (220px), במקום ציורי הקו
    ("round", "עגול"), ("oval", "אובל"), ("princess", "פרינסס"), ("cushion", "קושן"),
    ("emerald", "אמרלד"), ("asscher", "אשר"), ("marquise", "מרקיזה"), ("pear", "טיפה"),
    ("heart", "לב"), ("radiant", "רדיאנט"), ("baguette", "בגט"), ("taper", "טייפר"),
]
RINGS_SVG = '<svg viewBox="0 0 120 80" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="44" cy="44" r="26"/><circle cx="76" cy="44" r="26"/><path d="M44 18l-6-8h12z M76 18l-6-8h12z"/></svg>'   # מקום שמור: זוג טבעות
DIAMOND_SVG = _SVG % '<path d="M16 4l6 6-6 18-6-18 6-6zM10 10h12M13 10l3 18M19 10l-3 18"/>'


def social_html(show_shots=False):
    """גרסה 8: הוכחה חברתית - שנה, ביקורות, תמונת לקוחות. מוצג רק כשיש חומר אמיתי ממלי (ריק = כלום)."""
    if not (SOCIAL.get("since") or SOCIAL.get("reviews") or SOCIAL.get("customers_img") or (SOCIAL.get("shots") and show_shots)):
        return ""
    parts = []
    if SOCIAL.get("shots") and show_shots:   # גרסה 12.1: צילומי הודעות וואטסאפ, בלי שינוי בטקסט
        parts.append('    <div class="shots">\n' + "\n".join('      <figure><img src="%s%s" alt="הודעת וואטסאפ מלקוחות, %d מתוך %d" loading="lazy" width="%d" height="%d"></figure>' % (IMG, f, i + 1, len(SOCIAL["shots"]), w, h) for i, (f, w, h) in enumerate(SOCIAL["shots"])) + '\n    </div>')
    if SOCIAL.get("since"):
        parts.append('    <p class="since">מאז %s בבורסת היהלומים</p>' % html.escape(SOCIAL["since"]))
    if SOCIAL.get("reviews"):
        parts.append('    <div class="grid3">\n' + "\n".join('      <blockquote>%s<cite>%s</cite></blockquote>' % (html.escape(t), html.escape(n)) for n, t in SOCIAL["reviews"][:3]) + '\n    </div>')
    if SOCIAL.get("customers_img"):
        parts.append('    <div class="grid" style="margin-top:14px"><figure class="big"><img src="%s%s" alt="לקוחות של %s" loading="lazy"></figure></div>' % (IMG, SOCIAL["customers_img"], html.escape(BIZ)))
    title = SOCIAL.get("shots_title") if (SOCIAL.get("shots") and show_shots) else "מה אומרים עלינו"
    return '<section class="social gut rv" id="reviews">\n  <div class="wrap">\n    <h2 class="sec">%s</h2>\n' % html.escape(title) + "\n".join(parts) + '\n  </div>\n</section>\n'


SHAPES_HTML = ('    <div class="shapes" role="group" aria-label="בחירה לפי צורת היהלום">\n      <p>לפי צורת היהלום - בוחרים, ונדבר על זה בשיחה:</p>\n      <div class="row">\n'
               + "\n".join('        <button type="button" class="shape" data-shape="%s" aria-pressed="false"><img src="%sshape-%s.jpg" alt="%s" width="220" height="220" loading="lazy"><span>%s</span></button>' % (k, IMG, k, n, n) for k, n in DIAMOND_SHAPES)
               + '\n      </div>\n      <p class="lab">יהלום טבעי או יהלום מעבדה - לבחירתכם.</p>\n    </div>')

LAB_CARD = ('    <div class="labcard" id="labring">\n      <div class="pics">\n'
            '        <img src="%slab-ring-hand.jpg" alt="%s" width="900" height="863" loading="lazy">\n'
            '        <img src="%slab-ring-white.jpg" alt="%s" width="900" height="863" loading="lazy">\n'
            '      </div>\n      <p class="labtxt">%s</p>\n'
            '      <a href="#leadForm" data-act="lab_click">לפרטים ולתיאום פגישה ›</a>\n    </div>'
            % (IMG, html.escape(IMG_ALT["lab-ring-hand.jpg"]), IMG, html.escape(IMG_ALT["lab-ring-white.jpg"]), html.escape(LAB_TEXT).replace("החל מ-1,000 ₪", '<span style="white-space:nowrap">החל מ-1,000 ₪</span>')))

PAGES = {
    "sinai_engagement.html": {
        "slug": "engagement", "hero_ctas": True, "budget_field": True, "price_block": True, "wa_what": "טבעת אירוסין", "index": True, "audience": "engagement",
        "title": "טבעת אירוסין בעיצוב אישי, בבורסת היהלומים | תכשיטי סיני", "kicker": "טבעות אירוסין · בורסת היהלומים",
        "h1": PROPOSAL["h1"], "sub": PROPOSAL["sub"], "trust": PROPOSAL["trust"],   # גרסה 16 (הצעת סיני): כותרת עם המחיר, שורת משנה, 3 סימני אמון; הנקודות = סיבות לפנות
        "power": PROPOSAL["reasons"],
        "offer": "", "has_offer": False,   # גרסה 16: "שינוי מידה אחרי ההצעה עלינו" בחוץ עד אישור מלי; "ניקוי לכל החיים מתנה" עבר לסימני האמון   # גרסה 13: בלי "סקיצה אישית..." (כבר בנקודה 3)
        "what": "טבעות אירוסין", "imgs": ["ring-round.jpg"], "hero_alt": IMG_ALT["ring-round.jpg"],
        "rings": RINGS, "lab_card": "shapes",   # גרסה 16 (31.12, הצעת סיני): "shots": False - הבלוק "מה כתבו לנו זוגות" מוסתר עד שיש ביקורות אמיתיות   # גרסה 10: גלריית 6 הטבעות, הכרטיס ליד "יהלום טבעי או יהלום מעבדה"
        "gallery_title": "מהקטלוג שלנו", "products": False, "shapes": True, "moment": True, "shots": False, "real": True,   # גרסה 12.3 (25.12, ראשי): בלוק הדגמים "יתווספו בקרוב" הוסר; hero-ring.jpg (רקע שחור, לא ממלי) לא באתר   # גרסה 11: מלי אישרה שאלה הדגמים שלהם; שורת הזוגות
    },
    "sinai_engagement_price.html": {
        "slug": "engagement-price", "hero_ctas": True, "budget_field": True, "price_block": True, "wa_what": "טבעת אירוסין לפי התקציב שלי", "index": True, "audience": "engagement",
        "title": "טבעת אירוסין לפי תקציב, בבורסת היהלומים | תכשיטי סיני", "kicker": "טבעות אירוסין לפי תקציב · בורסת היהלומים",
        "h1": PROPOSAL["h1"], "sub": PROPOSAL["sub"], "trust": PROPOSAL["trust"],   # גרסה 16: כמו דף האירוסין
        "power": PROPOSAL["reasons"],
        "offer": "", "has_offer": False,   # גרסה 16   # גרסה 13: במקום "התאמה אישית והצעת מחיר..." (כפול לנקודה 1)
        "what": "טבעת אירוסין בתקציב שלי", "imgs": ["ring-oval-yellow.jpg"], "hero_alt": IMG_ALT["ring-oval-yellow.jpg"],   # גרסה 12.3: תמונה של מלי במקום hero-ring.jpg
        "lab_card": "top", "shots": False, "og_point": 0,   # גרסה 16: הבלוק "מה כתבו לנו זוגות" מוסתר   # גרסה 10: הכרטיס "טבעת להצעה" בראש הדף, מיד אחרי המסך הראשון
        "gallery_title": "מהקטלוג", "products": False, "shapes": True, "budget": True, "real": True,   # גרסה 12.3: בלי בלוק הדגמים
    },
    "sinai_wedding.html": {
        "slug": "wedding", "audience": "wedding",
        "title": "טבעות נישואין בעיצוב אישי, בבורסת היהלומים | תכשיטי סיני", "kicker": "טבעות נישואין · בורסת היהלומים",
        "h1": "טבעות נישואין בבורסת היהלומים - עיצוב אישי לזוג, בפגישה פרטית.",
        "power": ["זוג טבעות שמתאימות לכם, ואחת לשנייה", "עיצוב וייצור בסדנה שלנו, בבורסת היהלומים", "פגישה פרטית, בתיאום מראש, בקצב שלכם"],
        "offer": "זוג טבעות שמתאימות לכם, ואחת לשנייה. כל הפרטים בשיחה קצרה.", "has_offer": False,
        "what": "טבעות נישואין", "imgs": ["couple-hands.jpg", "couple-hands-cactus.jpg"], "hero_alt": IMG_ALT["couple-hands.jpg"],
        "prod_imgs": [],   # גרסה 10: 11 ו-12 תמונות אווירה (מסך ראשון + גלריה), בלי כיתוב "לקוחות"; בלוק הדגמים כמו קודם (אייקונים)
        "gallery_title": "הדגמים", "products": True, "wedding": True,
    },
    "sinai_selfgift.html": {
        "slug": "self-gift", "from_price": "תליונים החל מ-800 ₪ · צמידים החל מ-900 ₪", "cords": True, "index": True, "audience": "selfgift",
        "title": "תכשיט יהלום לעצמך, בבורסת היהלומים | תכשיטי סיני", "kicker": "תכשיטים לנשים · בורסת היהלומים",
        "h1": "תכשיט יהלום לעצמך, בבורסת היהלומים - בעיצוב אישי ובפגישה פרטית.",
        "power": ["תכשיט שמתאים לך, לא למישהי אחרת", "עיצוב וייצור בסדנה שלנו, בבורסת היהלומים", "פגישה פרטית, בתיאום מראש, בלי לחץ"],
        "offer": "" if PUBLIC else "ההצעה לדף הזה (אם תהיה) - נוסח ממלי, מקום שמור.", "has_offer": False,   # גרסה 13: בלי השורה "שומרים לך את הפרטים..."
        "what": "תכשיט לעצמי", "imgs": SELF_IMGS, "hero_alt": CATALOG[SELF_IMGS[0]][1], "catalog": True, "og_point": 0,   # גרסה 13: התמונות של מלי, גלריה עם כיתוב
        "gallery_title": "מהקטלוג שלנו", "products": False,   # גרסה 12.2 (25.12, ראשי): בלוק הדגמים "יתווספו בקרוב" מוסתר עד שמלי שולחת תמונות של תכשיטים שאינם טבעות
    },
    "sinai_gift.html": {
        "slug": "gift", "from_price": "תליונים החל מ-800 ₪ · צמידים החל מ-900 ₪", "cords": True, "index": True, "audience": "gift",
        "title": "מתנה לאישה מבורסת היהלומים - תכשיט בעיצוב אישי | תכשיטי סיני", "kicker": "מתנה לאישה · בורסת היהלומים",
        "h1": "מתנה לאישה מבורסת היהלומים - תכשיט יהלום בעיצוב אישי, בפגישה פרטית.",
        "power": ["מספרים לנו עליה - ועוזרים לבחור", "עיצוב וייצור בסדנה שלנו, בבורסת היהלומים", "אפשר להחליף מידה אחר כך"],
        "offer": "" if PUBLIC else "ההצעה לדף הזה (אם תהיה) - נוסח ממלי, מקום שמור.", "has_offer": False,   # גרסה 13: בלי השורה "שומרים לך את הפרטים..."
        "what": "מתנה לאישה", "imgs": GIFT_IMGS, "hero_alt": CATALOG[GIFT_IMGS[0]][1], "catalog": True, "og_point": 0,   # גרסה 13: התמונות של מלי, גלריה עם כיתוב
        "gallery_title": "מהקטלוג שלנו", "products": False, "birth": True,   # גרסה 12.2 (25.12, ראשי): כמו בתכשיט לעצמך; גרסה 14: מקבץ מתנת לידה
    },
    # גרסה 14 (25.12, מלי): דף נפרד, לא מקושר מ-4 דפי הפרסום ולא בגוגל (הקישור נשלח למלי). בלי מחירים ובלי מילות מבצע.
    "sinai_israeli.html": {
        "slug": "israeli", "audience": "israeli",
        "title": "המקבץ הישראלי | תכשיטי סיני", "kicker": "המקבץ הישראלי · בורסת היהלומים",
        "h1": "המקבץ הישראלי",
        "power": [], "offer": ISRAELI_TEXT, "has_offer": False, "offer_class": "story",
        "what": "המקבץ הישראלי", "imgs": ISRAELI_IMGS, "hero_alt": CATALOG[ISRAELI_IMGS[0]][1], "catalog": True,
        "gallery_title": "מהקטלוג שלנו", "products": False,
    },
}

THANKS = {
    "engagement": {"file": "sinai_thanks_engagement.html", "repo": "thanks-engagement.html",
                   "kicker": "טבעות אירוסין · בורסת היהלומים", "you": "אליכם", "plural": True, "what": "טבעות אירוסין",
                   "offer": "סקיצה אישית ואישור מראש לפני הייצור. ניקוי לכל החיים מתנה, ושינוי מידה אחרי ההצעה עלינו.", "img": "ring-round.jpg"},   # גרסה 13: בלי "שמור לכם:" (כבר בכותרת)
    "wedding": {"file": "sinai_thanks_wedding.html", "repo": "thanks-wedding.html",
                "kicker": "טבעות נישואין · בורסת היהלומים", "you": "אליכם", "plural": True, "what": "טבעות נישואין",
                "offer": "שומרים לכם את הפרטים ואת הדגמים שביקשתם.", "img": ""},
    "selfgift": {"file": "sinai_thanks_selfgift.html", "repo": "thanks-self-gift.html",
                 "kicker": "תכשיטים לנשים · בורסת היהלומים", "you": "אלייך", "plural": False, "what": "תכשיט לעצמי",
                 "offer": "" if PUBLIC else "ההטבה לדף הזה (אם תהיה) - נוסח ממלי, מקום שמור.", "img": "gift-06-ring-emerald-heart.webp"},   # גרסה 13: בלי הבלוק "שמור לך" (אין בקשת דגמים בטופס)
    "gift": {"file": "sinai_thanks_gift.html", "repo": "thanks-gift.html",
             "kicker": "מתנה לאישה · בורסת היהלומים", "you": "אליך", "plural": False, "what": "מתנה לאישה",
             "offer": "" if PUBLIC else "ההטבה לדף הזה (אם תהיה) - נוסח ממלי, מקום שמור.", "img": "gift-03-tennis-oval.webp"},   # גרסה 13: בלי הבלוק "שמור לך"
    "israeli": {"file": "sinai_thanks_israeli.html", "repo": "thanks-israeli.html",
                "kicker": "המקבץ הישראלי · בורסת היהלומים", "you": "אליכם", "plural": True, "what": "המקבץ הישראלי",
                "offer": "", "img": "israeli-01-flag.webp"},   # גרסה 14
}
THANKS_BY_AUDIENCE = {k: v["repo"] for k, v in THANKS.items()}

HEAD = """<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<link rel="icon" type="image/png" sizes="64x64" href="{img}favicon.png">
<link rel="apple-touch-icon" href="{img}apple-touch-icon.png">
{og_tags}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bona+Nova:ital,wght@0,400;0,700;1,400&family=Assistant:wght@300;400;500;600&display=swap">
<!-- תגי המדידה: המזהים ב-mk_pages.py (META_PIXEL_ID, GOOGLE_TAG_ID); ריקים = לא נטען כלום. -->
<script>
window.SINAI_TAGS={{meta:'{meta_id}', google:'{google_id}', gtm:'{gtm_id}'}};
window.dataLayer=window.dataLayer||[];
(function(T){{
  if(T.gtm){{ /* Google Tag Manager - ההתקנה הידנית של גוגל */
    (function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
    j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer',T.gtm);
  }}
  if(T.google){{ var s=document.createElement('script'); s.async=true; s.src='https://www.googletagmanager.com/gtag/js?id='+T.google; document.head.appendChild(s);
    window.gtag=function(){{window.dataLayer.push(arguments);}}; gtag('js',new Date()); gtag('config',T.google); }}
  if(T.meta){{ !function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};
    if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    fbq('init',T.meta); fbq('track','PageView'); }}
}})(window.SINAI_TAGS);
</script>
<style>
/* ב169 גרסה 7 - שמנת חמה, כחול-לילה אחד, זהב מושתק (לפי העקרונות מהדוגמאות, 22.12). גרסה 6 - סריף עברי אלגנטי (Bona Nova) לכותרות, Assistant לגוף. עומק עדין: מסגרת זהב לטופס, ברק עדין בכפתור, כניסה רכה למקטעים (מכבד הפחתת תנועה). מובייל קודם. */
:root{{
  --bg:#f6f1e8; --paper:#fdfaf4; --ink:#1b1a17; --black:#152030; --black-2:#1d2a3d; --muted:#6a655c; --line:#e3dac9;  /* גרסה 7: --black = כחול-לילה (הצבע הכהה היחיד) */
  --gold:#b8955a; --gold-deep:#8d7040; --gold-text:#6a5430; --gold-pale:#e9dcc3; --cream:#f4eee4;  /* gold-text: זהב לטקסט על רקע בהיר, ניגודיות 5.9+ (נגישות) */
  --display:"Bona Nova","Frank Ruhl Libre","David Libre","Times New Roman",serif;
  --body:"Assistant","Heebo",system-ui,-apple-system,"Segoe UI",Arial,sans-serif;
  --gold-glow:rgba(184,149,90,.35);
}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:var(--bg);color:var(--ink);font-family:var(--body);font-size:17px;line-height:1.55;font-weight:300}}
html{{font-variant-numeric:lining-nums}}  /* גרסה 12.3 (25.12, ראשי): ספרות רגילות בכל האתר (Bona Nova מציג ספרות בסגנון ישן) */
body{{padding-bottom:calc(84px + env(safe-area-inset-bottom,0px))}}
b,strong{{font-weight:500}}
.gut{{padding-left:max(18px,env(safe-area-inset-left,0px));padding-right:max(18px,env(safe-area-inset-right,0px))}}
.wrap{{max-width:1080px;margin:0 auto}}
.draft{{background:#2b2520;color:#d9c9a8;font-size:12px;text-align:center;padding:5px 10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
/* ראש: לוגו + וואטסאפ וחיוג */
.hdr{{background:var(--black);color:var(--gold)}}
.hdr .wrap{{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 0}}
.hdr img{{display:block;height:56px;width:auto;mix-blend-mode:lighten}}  /* הלוגו על רקע שחור - lighten מעלים את השחור על הכחול */
.hdr .acts{{display:flex;align-items:center;gap:14px}}
.hdr .book{{display:inline-block;background:var(--gold);color:var(--ink);border-radius:5px;padding:9px 14px;font:600 14px/1.1 var(--body);text-decoration:none;white-space:nowrap}} .hdr .book:hover{{background:#c4a46a;color:var(--ink)}}
.hdr a,.hdr button{{background:none;border:0;color:var(--gold);font:400 14px var(--body);text-decoration:none;cursor:pointer;padding:6px 0;letter-spacing:.02em}}
.hdr .call{{display:inline-flex;align-items:center;gap:6px}} .hdr .call svg{{width:16px;height:16px}}
.hdr a:hover,.hdr button:hover{{color:#d7bb86}}
/* מסך ראשון: שמנת חמה, תמונה גדולה, משפטי ביטחון, טופס */
.hero{{background:var(--bg);color:var(--ink)}}
.hero .wrap{{display:grid;gap:22px;padding-block:18px 36px}}
.hero .photo{{margin:0;aspect-ratio:4/3;max-width:100%;overflow:hidden;background:#000;border-radius:6px;border:1px solid rgba(184,149,90,.35);box-shadow:0 18px 40px rgba(21,32,48,.14)}}
.hero .photo img{{width:100%;height:100%;object-fit:cover;display:block}}
.kicker{{font-size:12px;letter-spacing:.16em;color:var(--gold-text);margin:0 0 12px;text-transform:uppercase;display:flex;align-items:center;gap:10px}} .kicker::before{{content:"";width:26px;height:1px;background:var(--gold)}}
h1{{font-family:var(--display);font-weight:400;font-size:clamp(32px,7.8vw,48px);line-height:1.12;margin:0 0 16px;text-wrap:balance;color:var(--black);letter-spacing:.005em}}
.power{{list-style:none;margin:0 0 18px;padding:0;display:grid;gap:10px}}
.power li{{display:flex;gap:12px;align-items:baseline;font-size:17px;color:#33302a}}
.power li::before{{content:"◇";color:var(--gold);font-size:12px;flex:0 0 auto}}
.from{{margin:-6px 0 14px;font-size:18px;font-weight:500;color:var(--gold-text)}}
.cords{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:-6px 0 16px;max-width:360px}} .cords figure{{margin:0;border-radius:5px;overflow:hidden;border:1px solid rgba(184,149,90,.25);background:var(--paper)}} .cords figure img{{width:100%!important;height:auto!important;max-height:none;aspect-ratio:1/1!important;object-fit:cover;display:block;border-radius:0}} .cords figcaption{{font:400 13px/1.3 var(--body);color:var(--ink);text-align:center;padding:6px 4px}}   /* 16:42: צמידי החוט ליד שורת המחיר */
/* גרסה 16 (31.12, הצעת סיני): שני כפתורים במסך הראשון (וואטסאפ להצעת מחיר ראשי, חיוג משני) ובלוק המחיר */
.sub2{{margin:-4px 0 10px;font-size:17px;line-height:1.5;color:#33302a}} .trustline{{margin:0 0 16px;font-size:15px;color:var(--gold-text);font-weight:500}}
.ctas{{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 16px}} .ctas .btn{{flex:1 1 220px;width:auto}} .ctas .btn2{{flex:1 1 130px;width:auto;margin-top:0;display:flex;align-items:center;justify-content:center;gap:8px}} .ctas .btn2 svg{{width:16px;height:16px}}
.priceblk{{padding-block:22px 10px}} .priceblk .pb{{display:grid;gap:8px;margin-top:12px}} .priceblk .pbrow{{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:12px 14px;background:var(--paper);border:1px solid rgba(184,149,90,.45);border-radius:8px}}
.priceblk .pbnote{{margin:-2px 0 0;font-size:13px;color:#6b6457}} .priceblk .pbrow b{{font-weight:500;color:var(--black)}} .priceblk .pbrow span{{color:var(--gold-text);font-weight:500;white-space:nowrap}} .priceblk .pblink{{display:block;margin:10px 0 14px;color:var(--gold-text);font-size:16px}} .priceblk .pbnote{{margin:12px 0 14px;color:var(--muted);font-size:15px;line-height:1.6}} .priceblk .btn{{max-width:360px}}
.offer{{margin:0;font-size:15px;color:var(--muted)}} .offer.story{{font-size:17px;line-height:1.6;color:#33302a}}   /* גרסה 14: המשפט על התרומה */
.offer a,.offer .lnk{{color:var(--gold-text)}} .lnk{{background:none;border:0;padding:0;font:inherit;text-decoration:underline;cursor:pointer}}
.badge{{display:inline-block;vertical-align:middle;font-size:11px;border:1px solid var(--gold-text);color:var(--gold-text);border-radius:999px;padding:1px 9px;margin-inline-start:6px;white-space:nowrap;font-weight:400}}
footer .badge,.thx .badge,.band .badge{{border-color:var(--gold);color:var(--gold)}} .thx a{{color:var(--gold)}}
.terms{{display:none;margin-top:10px;font-size:13px;color:var(--muted);border:1px dashed #c9bda7;border-radius:8px;padding:10px}}
.terms.on{{display:block}}
/* הטופס */
.form{{position:relative;background:linear-gradient(168deg,#fffdf8 0%,var(--paper) 50%,#f1e9da 100%);color:var(--ink);border:1px solid rgba(184,149,90,.6);border-radius:8px;padding:26px 22px 20px;box-shadow:0 22px 50px rgba(21,32,48,.16),0 2px 6px rgba(21,32,48,.08),inset 0 1px 0 rgba(255,255,255,.8)}}
.form::before{{content:"";position:absolute;inset:6px;border:1px solid rgba(184,149,90,.32);border-radius:5px;pointer-events:none}}
.form h2{{font-family:var(--display);font-weight:400;font-size:26px;margin:0 0 6px}} .form h2::after{{content:"";display:block;width:36px;height:1px;background:var(--gold);margin-top:8px}}
.form .sub{{margin:0 0 12px;font-size:14px;color:var(--muted)}}
label{{display:block;font-size:13px;font-weight:400;color:var(--muted);margin:10px 0 4px;letter-spacing:.02em}}
input{{width:100%;border:1px solid #d6cbb6;border-radius:5px;background:rgba(255,255,255,.6);font:300 18px var(--body);padding:11px 12px;color:var(--ink);box-shadow:inset 0 1px 3px rgba(0,0,0,.06);transition:border-color .2s,box-shadow .2s}}
input:focus{{outline:none;border-color:var(--gold);background:#fff;box-shadow:0 0 0 3px var(--gold-glow),inset 0 1px 3px rgba(0,0,0,.04)}}
input::placeholder{{color:#7f7462}}
.btn{{display:block;position:relative;overflow:hidden;width:100%;border:0;border-radius:6px;background:linear-gradient(180deg,#d4b47a 0%,var(--gold) 55%,#a8864f 100%);color:var(--ink);font:600 17px/1.2 var(--body);padding:15px 16px;text-align:center;text-decoration:none;cursor:pointer;letter-spacing:.03em;margin-top:20px;box-shadow:0 8px 20px var(--gold-glow),inset 0 1px 0 rgba(255,255,255,.5);transition:transform .2s ease,box-shadow .2s ease}}
.btn::after{{content:"";position:absolute;top:-30%;bottom:-30%;width:34%;left:-70%;background:linear-gradient(100deg,rgba(255,255,255,0) 0%,rgba(255,255,255,.55) 50%,rgba(255,255,255,0) 100%);transform:skewX(-20deg);animation:shine 5s ease-in-out 1.4s infinite;pointer-events:none}}
@keyframes shine{{0%{{left:-70%}}22%{{left:140%}}100%{{left:140%}}}}
.btn:hover{{transform:translateY(-1px);box-shadow:0 12px 26px rgba(184,149,90,.45),inset 0 1px 0 rgba(255,255,255,.55)}} .btn:active{{transform:translateY(0);background:linear-gradient(180deg,#c4a46a,#a8864f)}} .btn[disabled]{{opacity:.7;cursor:default;transform:none}}
.btn2{{display:block;width:100%;border:1px solid var(--gold);border-radius:6px;background:transparent;color:var(--gold-text);font:400 16px/1.2 var(--body);padding:13px 16px;text-align:center;text-decoration:none;margin-top:10px}}
.after{{font-size:14px;color:var(--muted);margin:14px 0 0;text-align:center;line-height:1.5}}
a:focus-visible,button:focus-visible,input:focus-visible{{outline:3px solid var(--gold);outline-offset:2px}}
.skip{{position:absolute;top:-60px;right:12px;background:var(--gold);color:var(--ink);padding:8px 14px;border-radius:4px;z-index:9;text-decoration:none;font-weight:500}} .skip:focus{{top:8px}}
/* תנועה עדינה: מסך ראשון נכנס בטעינה; מקטעים נכנסים בגלילה (רק כשיש JS; בלי JS הכול גלוי). מכבד prefers-reduced-motion. */
@keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
.hero .text{{animation:up .7s ease-out both}} .hero .formcol{{animation:up .7s .18s ease-out both}} .hero .photo{{animation:up .9s .05s ease-out both}}
html.js .rv{{opacity:0;transform:translateY(16px);transition:opacity .65s ease,transform .65s ease}} html.js .rv.in{{opacity:1;transform:none}}
/* פס כחול-לילה מתחת למסך הראשון: הכול מוביל לפגישה */
.band{{background:var(--black);color:var(--cream)}}
.band .wrap{{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 20px;padding-block:16px}}
.band p{{margin:0;font-family:var(--display);font-size:20px;line-height:1.3}}
.band .btn{{width:auto;margin:0;padding:11px 20px;font-size:15px;flex:0 0 auto}}
/* רצועת אמון (רק מה שמלי מאשרת) */
.promise{{padding-block:26px 8px;border-bottom:1px solid var(--line)}}
.promise li svg{{width:26px;height:26px;flex:0 0 auto;color:var(--gold-text);transform:translateY(5px)}}
.promise ul{{list-style:none;margin:0;padding:0;display:grid;gap:14px}}
.promise li{{font-family:var(--display);font-size:19px;line-height:1.3;display:flex;gap:12px;align-items:flex-start}}
.promise .note{{font-size:13px;color:var(--muted);margin:14px 0 0}}
/* גלריה - תמונות גדולות */
.gallery{{padding-block:34px}}
h2.sec{{font-family:var(--display);font-weight:400;font-size:30px;margin:0 0 6px}}
.gallery .lead{{margin:0 0 18px;color:var(--muted);font-size:15px}}
.grid{{display:grid;gap:12px}}
.grid figure{{margin:0;overflow:hidden;border-radius:5px;background:#000;box-shadow:0 10px 26px rgba(23,20,15,.12);border:1px solid rgba(184,149,90,.25)}}
.grid figure.big{{grid-column:1/-1}}
.grid img{{width:100%;height:100%;object-fit:cover;display:block;aspect-ratio:1/1;max-width:100%}}
.grid figure.big img{{aspect-ratio:16/10}}
.grid figcaption{{display:none}}
.grid.rings{{grid-template-columns:repeat(2,1fr);margin-bottom:22px}} .grid.rings figure{{background:var(--paper);display:grid;grid-template-rows:auto auto}}
.grid.rings figcaption{{display:block;font:400 14px/1.3 var(--body);color:var(--ink);text-align:center;padding:8px 6px}}   /* גרסה 10: כיתוב רק לפי מה שרואים */
.grid figure.tall{{grid-column:1/-1;justify-self:center;width:min(100%,520px)}} .grid figure.tall img{{aspect-ratio:4/5}}
.real{{margin:4px 0 22px}} .real h2{{margin-bottom:4px}} .real .realnote{{margin:0 0 12px;font-size:14px;color:#6b6457}} .real .grid.rings img,.real .grid.rings video{{aspect-ratio:3/4;width:100%;height:auto;object-fit:cover;display:block;background:#000}} .real .grid.rings figure.sm{{width:min(100%,150px);justify-self:center;align-self:start}} .real .grid.rings figure.sm img{{aspect-ratio:auto}} .real .grid.rings figure.sm figcaption{{font-size:12px}}   /* גרסה 16.1 */
.imgnote{{margin:-12px 0 22px;font-size:13px;color:var(--muted)}}   /* גרסה 13: "התמונות להמחשה." מתחת לכל גלריה */
.labcard{{background:var(--paper);border:1px solid rgba(184,149,90,.5);border-radius:8px;padding:14px;margin:18px 0 6px;box-shadow:0 10px 26px rgba(23,20,15,.1)}}
.labcard .pics{{display:grid;grid-template-columns:1fr 1fr;gap:10px}} .labcard .pics img{{width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;border-radius:5px;display:block;max-width:100%}}
.labcard .labtxt{{margin:12px 0 4px;font-family:var(--display);font-size:21px;line-height:1.3;color:var(--black)}} .labcard a{{color:var(--gold-text);font-size:15px}}
.labtop{{padding-block:0 6px}} .labtop .labcard{{margin:-10px 0 14px}}
.birth{{margin:4px 0 22px}} .birth h2{{margin-bottom:6px}} .birth h3{{margin:10px 0 10px;font-family:var(--display);font-weight:400;font-size:22px;color:var(--black)}} .birth .grid.rings{{margin-bottom:8px}}   /* גרסה 14: מתנת לידה; 14.1: לאמא / לאבא */
.moment{{margin:4px 0 22px}} .moment h2{{margin-bottom:12px}} .moment .grid{{grid-template-columns:repeat(2,1fr)}} .moment .grid img{{aspect-ratio:3/4}}   /* גרסה 11: הזוגות */
/* בחירה לפי צורת היהלום - אייקונים קטנים */
.shapes{{margin:0 0 18px}} .shapes p{{margin:0 0 8px;font-size:14px;color:var(--muted)}}
.shapes .row{{display:flex;flex-wrap:wrap;gap:8px}}
.shape{{display:flex;flex-direction:column;align-items:center;gap:4px;min-width:64px;border:1px solid var(--line);border-radius:6px;background:var(--paper);padding:8px 6px;font:400 12px var(--body);color:var(--ink);cursor:pointer;transition:border-color .2s,box-shadow .2s}}
.shape img{{width:54px;height:54px;border-radius:4px;display:block}} .shape:hover{{border-color:var(--gold)}} .shapes .lab{{margin:10px 0 0;font-size:14px;color:var(--ink)}}
.shape[aria-pressed="true"]{{border-color:var(--gold);box-shadow:0 0 0 2px var(--gold-glow);background:#fff}}
.picked{{font-size:14px;color:var(--gold-text);margin:6px 0 0;min-height:1.4em}}
.products{{display:grid;gap:12px;margin-top:20px}}
.prod{{display:grid;grid-template-columns:96px 1fr;gap:14px;align-items:center;background:var(--paper);border:1px solid var(--line);border-radius:6px;padding:10px;box-shadow:0 6px 18px rgba(23,20,15,.07)}}
.prod img{{width:96px;height:96px;object-fit:cover;border-radius:3px;max-width:100%}}
.prod b{{display:block;font-family:var(--display);font-size:18px;font-weight:500}} .prod span{{display:block;font-size:14px;color:var(--muted)}}
.prod .price{{color:var(--gold-text);font-weight:500}} .prod .price small{{font-weight:300;color:var(--muted)}}
/* קריאה שנייה */
.cta2{{padding-block:10px 40px;text-align:center}}
.cta2 p{{font-family:var(--display);font-size:24px;margin:0 0 14px}}
.cta2 .btn{{max-width:360px;margin:0 auto}}
/* תחתית */
footer{{background:var(--black);color:#bdb2a0;padding-block:30px calc(96px + env(safe-area-inset-bottom,0px));font-size:14px}}   /* גרסה 13: מקום לכפתורים הצפים מתחת לשורת הזכויות במובייל */
footer .wrap{{display:grid;gap:8px;text-align:center}}
footer img{{height:44px;width:auto;margin:0 auto 6px;display:block;mix-blend-mode:lighten}}
footer a{{color:var(--gold);text-decoration:none}} footer a:hover{{text-decoration:underline}}
footer .rights{{font-size:12px;color:#a3977f;margin-top:10px}}
/* וואטסאפ צף עם כיתוב + חיוג - בכל הדפים */
.fab{{position:fixed;left:max(14px,env(safe-area-inset-left,0px));bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:6;display:flex;align-items:center;gap:8px}}
.fab a{{display:inline-flex;align-items:center;gap:8px;text-decoration:none;border-radius:999px;box-shadow:0 10px 24px rgba(21,32,48,.28);font:500 15px var(--body);transition:transform .2s}}
.fab a:hover{{transform:translateY(-1px)}}
.fab .wa{{background:#167346;color:#fff;padding:14px 20px 14px 16px;font-size:16px;font-weight:600;box-shadow:0 10px 24px rgba(21,32,48,.28),0 0 0 0 rgba(22,115,70,.45);animation:wapulse 2.6s ease-out 1.2s infinite}} .fab .wa svg{{width:24px;height:24px}}
@keyframes wapulse{{0%{{box-shadow:0 10px 24px rgba(21,32,48,.28),0 0 0 0 rgba(22,115,70,.45)}}60%{{box-shadow:0 10px 24px rgba(21,32,48,.28),0 0 0 14px rgba(22,115,70,0)}}100%{{box-shadow:0 10px 24px rgba(21,32,48,.28),0 0 0 0 rgba(22,115,70,0)}}}}
.fab .ph{{background:var(--black);color:var(--gold);width:48px;height:48px;justify-content:center;border:1px solid rgba(184,149,90,.5)}} .fab .ph svg{{width:20px;height:20px}}
.fab .wa{{width:48px;height:48px;padding:0;justify-content:center}} .fab .wa span{{display:none}} .fab .wa svg{{width:24px;height:24px}}   /* גרסה 13: במובייל וואטסאפ עגול עם אייקון בלבד, כמו הטלפון */
.sheet{{position:fixed;inset:0;z-index:8;display:none;background:rgba(14,12,10,.6);align-items:flex-end;justify-content:center}}
.sheet.on{{display:flex}}
.sheet .box{{width:100%;max-width:520px;background:var(--paper);border-radius:10px 10px 0 0;padding:16px 18px calc(16px + env(safe-area-inset-bottom,0px));color:var(--ink)}}
.sheet h3{{margin:0 0 10px;font-family:var(--display);font-size:20px;font-weight:500}}
.sheet .opt{{display:flex;align-items:center;justify-content:space-between;width:100%;border:1px solid var(--line);border-radius:4px;background:#fff;padding:12px 14px;margin-top:8px;font:400 16px var(--body);color:var(--ink);text-decoration:none;cursor:pointer}}
.sheet .x{{display:block;width:100%;border:0;background:none;color:var(--muted);font:300 14px var(--body);padding:10px;margin-top:4px;cursor:pointer}}
.toast{{position:fixed;left:50%;bottom:calc(80px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);background:#2b2520;color:#f3e9d8;font-size:13px;padding:8px 14px;border-radius:999px;opacity:0;pointer-events:none;transition:opacity .2s;max-width:90vw;text-align:center;z-index:9}}
.toast.on{{opacity:1}}
/* דף תודה */
.thx{{background:var(--black);color:var(--cream)}} .thx .kicker{{color:var(--gold)}} .thx h1{{color:#fff}}
.thx .wrap{{padding-block:34px 40px;display:grid;gap:14px}}
.okmark{{width:52px;height:52px;border-radius:50%;border:1px solid var(--gold);color:var(--gold);display:grid;place-items:center;font-size:24px}}
.thx .lead{{font-size:19px;margin:0;color:#e9e1d3}} .thx .lead b{{color:#fff;font-weight:500}}
.thx .small{{font-size:14px;color:#bdb2a0;margin:0}}
.card{{background:var(--paper);border:1px solid rgba(184,149,90,.4);border-radius:8px;padding:18px;margin-top:16px;box-shadow:0 10px 30px rgba(23,20,15,.08)}}
.card h2{{font-family:var(--display);font-weight:500;font-size:22px;margin:0 0 10px}}
.steps{{margin:0;padding-inline-start:20px;display:grid;gap:8px}}
.links{{display:grid;gap:10px}}
.links a,.links span{{display:flex;align-items:center;gap:8px;border:1px solid var(--gold);border-radius:4px;padding:12px 14px;color:var(--gold-text);text-decoration:none;font-size:16px}}
.links span{{color:var(--muted);border-style:dashed}}
/* גרסה 8: מקום שמור לתמונה כשאין תמונה של המוצר (נישואין) - בלי תמונה של מוצר אחר */
.photo.ph{{display:grid;place-items:center;background:var(--black);color:var(--gold)}} .photo.ph svg{{width:38%;height:auto;max-width:220px}}
.prod .ph{{width:96px;height:96px;border-radius:3px;background:var(--cream);display:grid;place-items:center;color:var(--gold)}} .prod .ph svg{{width:40px;height:40px}}
/* דוגמאות לפי טווח (דף התקציב) והוכחה חברתית - מוצגים רק כשיש חומר ממלי */
.budget,.social{{padding-block:8px 30px}} .budget .grid3,.social .grid3{{display:grid;gap:12px;margin-top:14px}}
.budget .ex{{background:var(--paper);border:1px solid var(--line);border-radius:6px;padding:16px}} .budget .ex b{{display:block;font-family:var(--display);font-size:20px;color:var(--gold-text)}}
.social blockquote{{margin:0;background:var(--paper);border:1px solid var(--line);border-radius:6px;padding:16px;font-size:16px}} .social blockquote cite{{display:block;font-style:normal;color:var(--muted);font-size:14px;margin-top:8px}}
.social .since{{font-family:var(--display);font-size:22px;margin:0}}
/* גרסה 12.1: צילומי הודעות וואטסאפ מלקוחות - 2 בשורה במובייל, 4 בדסקטופ; הכיוון של הצילום כמו במקור */
.social .shots{{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;margin-top:14px}} .social .shots figure{{margin:0;background:var(--paper);border:1px solid var(--line);border-radius:6px;padding:6px}} .social .shots img{{display:block;width:100%;height:auto;border-radius:3px}}
/* נישואין: זהב, רוחב, חריטה ומחיר לזוג (הפרטים ממלי) */
.specs{{display:grid;gap:10px;margin:0 0 18px}} .spec{{background:var(--paper);border:1px solid var(--line);border-radius:6px;padding:12px 14px}}
.spec b{{display:block;font-family:var(--display);font-size:18px;font-weight:500}} .spec span{{font-size:14px;color:var(--muted)}}
/* בלוק הגעה */
.visit{{padding-block:10px 34px}} .visit .box{{background:var(--paper);border:1px solid rgba(184,149,90,.45);border-radius:8px;padding:20px 18px;display:grid;gap:8px}}
.visit .box p{{margin:0}} .visit .addr{{font-family:var(--display);font-size:21px;color:var(--black)}} .visit .appt{{color:var(--gold-text);font-weight:500}}
.visit a{{color:var(--gold-text)}} .visit .meta{{font-size:14px;color:var(--muted)}}
@media (min-width:860px){{
  body{{padding-bottom:0}} .bar{{display:none}}
  footer{{padding-bottom:70px}} .fab .wa{{width:auto;height:auto;padding:14px 20px 14px 16px}} .fab .wa span{{display:inline}} .fab .wa svg{{width:22px;height:22px}}
  .specs{{grid-template-columns:repeat(4,1fr)}} .budget .grid3,.social .grid3{{grid-template-columns:repeat(3,1fr)}} .social .shots{{grid-template-columns:repeat(4,1fr);align-items:start}}
  .hdr img{{height:76px}} .hdr a,.hdr button{{font-size:15px}}
  /* מסך ראשון במחשב: מימין הטקסט ומיד הטופס, משמאל התמונה לגובה שניהם */
  .hero .wrap{{grid-template-columns:1fr 1fr;grid-template-rows:auto 1fr;align-items:start;column-gap:52px;row-gap:26px;padding-block:44px 54px}}
  .hero .text{{grid-column:1;grid-row:1;padding-top:8px}}
  .hero .formcol{{grid-column:1;grid-row:2}}
  .hero .photo{{grid-column:2;grid-row:1/3;margin:0;aspect-ratio:auto;height:100%;min-height:520px;border-radius:6px}}
  h1{{font-size:46px}}
  .grid{{grid-template-columns:repeat(2,1fr);gap:16px}} .grid.rings{{grid-template-columns:repeat(3,1fr)}} .moment .grid{{grid-template-columns:repeat(4,1fr)}} 
  .labcard{{display:grid;grid-template-columns:minmax(0,420px) 1fr;column-gap:24px;align-items:center;padding:18px}} .labcard .labtxt{{grid-column:2;margin:0 0 8px;font-size:26px}} .labcard a{{grid-column:2}} .labcard .pics{{grid-row:1/3}}
  .promise ul{{grid-template-columns:repeat(3,1fr);gap:24px}}   /* גרסה 11: 6 פריטים - 2 שורות של 3 */
  .band .btn{{min-width:220px}}
  .products{{grid-template-columns:repeat(3,1fr)}}
  .prod{{grid-template-columns:1fr;text-align:center}} .prod img{{width:100%;height:auto;aspect-ratio:1/1}}
  footer .wrap{{grid-template-columns:1fr 1fr 1fr;text-align:center;align-items:start}}
}}
@media (prefers-reduced-motion:reduce){{ .toast,.btn,input{{transition:none}} .btn::after{{display:none;animation:none}} .fab .wa{{animation:none}} .hero .text,.hero .formcol,.hero .photo{{animation:none}} html.js .rv{{opacity:1;transform:none;transition:none}} }}
</style>
</head>
"""

HEADER = """<aside class="draft" aria-label="הערת טיוטה">טיוטה לבדיקה (ב169, גרסה 7) · לא מקושרת · הטופס לא שולח · תמונות זמנית מהאתר שלה · מספרים, כתובת והבטחות: {approve}</aside>
<header class="hdr gut">
  <div class="wrap">
    <a href="#top" aria-label="{biz}"><img src="{img}logo.jpg" alt="{biz}" width="640" height="354"></a>
    <div class="acts">
      <button type="button" class="call" id="callTop" data-act="call_click"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>חיוג</button>
      <a class="book" href="#leadForm" id="bookTop" data-act="book_click">קבעו פגישה</a>
    </div>
  </div>
</header>
"""

GTM_NOSCRIPT = """<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={gtm_id}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
"""

BODY = """<body id="top">
{gtm_noscript}<a class="skip" href="#main">דילוג לתוכן</a>
""" + HEADER + """
<main id="main">
<!-- מסך ראשון: תמונה גדולה, משפטי כוח וביטחון, ומיד הטופס -->
<section class="hero gut">
  <div class="wrap">
    {hero_html}
    <div class="text">
      <p class="kicker">{kicker}</p>
      <h1>{h1}</h1>
      {sub_html}
      {from_html}
      {ctas_html}
      <ul class="power">
{power_html}
      </ul>
      <p class="offer{offer_class}">{offer} <span class="badge">{approve}</span>{terms_link}</p>
      {terms_box}
    </div>
    <div class="formcol">
      <form class="form" id="leadForm" novalidate>
        <h2>השאירו פרטים</h2>
        <p class="sub">שיחה קצרה, בלי התחייבות.</p>
        <label for="name">שם</label>
        <input id="name" name="name" type="text" autocomplete="name" placeholder="איך קוראים לכם?" required aria-required="true">
        <label for="phone">טלפון</label>
        <input id="phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="05X-XXXXXXX" required aria-required="true">
        {budget_html_field}
        <input type="hidden" id="shape" name="shape" value="">
        <p class="picked" id="picked" aria-live="polite"></p>
        <button class="btn" type="submit" id="ctaForm">{primary}</button>
        <a class="btn2" href="#gallery" id="ctaCatalog" data-act="catalog_click">{secondary}</a>
        <p class="after">{after_form}</p>
      </form>
    </div>
  </div>
</section>
{lab_top}
<!-- פס תיאום פגישה (כחול-לילה) -->
<section class="band gut">
  <div class="wrap">
    <p>פגישה אישית בבורסת היהלומים, בתיאום מראש <span class="badge">{approve}</span></p>
    <a class="btn" href="#leadForm" id="bookBand" data-act="book_click">קבעו פגישה</a>
  </div>
</section>

{price_html}
<!-- רצועת אמון - רק מה שמלי מאשרת -->
<section class="promise gut rv">
  <div class="wrap">
    <ul>
{promise_html}
    </ul>
    <p class="note">{promise_note}</p>
  </div>
</section>
{social_html}
<!-- הקטלוג: גלריה בתוך הדף, תמונות גדולות -->
<section class="gallery gut rv" id="gallery">
  <div class="wrap">
    <h2 class="sec">{gallery_title}</h2>
    <p class="lead">{photo_note}</p>
{shapes_html}
{gallery_html}
{products_html}
  </div>
</section>
{budget_html}
<!-- בלוק הגעה (גרסה 8): הכתובת, בתיאום פגישה מראש; שעות וחניה מוצגים רק כשמלי שולחת -->
<section class="visit gut rv" id="visit">
  <div class="wrap">
    <h2 class="sec">איך מגיעים</h2>
    <div class="box">
      <p class="addr">{address}</p>
      {hours_line}{parking_line}<p class="meta">{home_line}</p>
      <p><a href="{nav_url}" target="_blank" rel="noopener" data-act="nav_click">ניווט אלינו ›</a></p>
    </div>
  </div>
</section>

<section class="cta2 gut rv">
  <div class="wrap">
    <p>רוצים לראות מקרוב?</p>
    <a class="btn" href="#top" id="ctaBottom" data-act="cta_bottom">{primary}</a>
  </div>
</section>
</main>

<footer class="gut">
  <div class="wrap">
    <div><img src="{img}logo.jpg" alt="{biz}" width="640" height="354"><div>{biz}</div></div>
    <div>{address}<br><span style="font-size:13px">{address_note}</span><br><a href="{nav_url}" target="_blank" rel="noopener" data-act="nav_click">ניווט אלינו ›</a></div>
    <div>{hours_footer}<a href="privacy.html" id="privacyLink">מדיניות פרטיות</a> · <a href="accessibility.html">הצהרת נגישות</a></div>
    <div class="rights" style="grid-column:1/-1">© 2026 {biz}. כל הזכויות שמורות.</div>
  </div>
</footer>

<nav class="fab" aria-label="יצירת קשר מהירה">
  <a href="#" class="wa" id="waFab" data-act="wa_click" aria-label="דברו איתנו"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 12 12 0 0 0 4.6 4c1.7.7 2.1.6 2.8.5a2.4 2.4 0 0 0 1.6-1.1 2 2 0 0 0 .1-1.1c0-.1-.2-.2-.5-.3z"/></svg><span>דברו איתנו</span></a>
  <a href="#" class="ph" id="callFab" data-act="call_click" aria-label="חיוג"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg></a>
</nav>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-labelledby="sheetH"><div class="box"><h3 id="sheetH">למי לפנות?</h3><div id="sheetOpts"></div><button class="x" type="button" id="sheetX">ביטול</button></div></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
"""

THANKS_BODY = """<body id="top">
{gtm_noscript}<a class="skip" href="#main">דילוג לתוכן</a>
""" + HEADER + """
<main id="main">
<section class="thx gut">
  <div class="wrap">
    <p class="kicker">{kicker}</p>
    <div class="okmark" aria-hidden="true">✓</div>
    <h1>קיבלנו, תודה!</h1>
    <p class="lead">הפנייה {your} התקבלה. <b>נחזור {you} בהקדם.</b></p>
    <p class="small">{hours_thanks}</p>
  </div>
</section>
<section class="gut">
  <div class="wrap">
    <div class="card">
      <h2>מה קורה עכשיו</h2>
      <ol class="steps">
        <li>מלי או יהודה חוזרים {you} בשיחה קצרה לבדיקת התקציב והעלויות.</li>
        <li>קובעים פגישה פרטית בבורסה או {home}, או ממשיכים בוואטסאפ.</li>
        <li>מגיעים, רואים, ומחליטים בנחת. {nocommit}</li>
      </ol>
    </div>
{offer_card}    <div class="card links">
      <h2 style="margin:0">בינתיים, להתרשם</h2>
      <a href="{site_url}" target="_blank" rel="noopener" data-act="site_click">האתר של {biz} ›</a>
{ig_link}
    </div>
{thx_fig}
  </div>
</section>
</main>
<footer class="gut" style="margin-top:30px">
  <div class="wrap">
    <div><img src="{img}logo.jpg" alt="{biz}" width="640" height="354"><div>{biz}</div></div>
    <div>{address}<br><a href="{nav_url}" target="_blank" rel="noopener" data-act="nav_click">ניווט אלינו ›</a></div>
    <div>{hours_footer}<a href="privacy.html">מדיניות פרטיות</a> · <a href="accessibility.html">הצהרת נגישות</a></div>
    <div class="rights" style="grid-column:1/-1">© 2026 {biz}. כל הזכויות שמורות.</div>
  </div>
</footer>
<nav class="fab" aria-label="יצירת קשר מהירה">
  <a href="#" class="wa" id="waFab" data-act="wa_click" aria-label="דברו איתנו"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 12 12 0 0 0 4.6 4c1.7.7 2.1.6 2.8.5a2.4 2.4 0 0 0 1.6-1.1 2 2 0 0 0 .1-1.1c0-.1-.2-.2-.5-.3z"/></svg><span>דברו איתנו</span></a>
  <a href="#" class="ph" id="callFab" data-act="call_click" aria-label="חיוג"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg></a>
</nav>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-labelledby="sheetH"><div class="box"><h3 id="sheetH">למי לפנות?</h3><div id="sheetOpts"></div><button class="x" type="button" id="sheetX">ביטול</button></div></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
"""

SCRIPT = """
<script>
(function(){{
  /* כניסה רכה למקטעים (גרסה 6): בלי JS או בלי IntersectionObserver - הכול גלוי */
  try{{ if('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches){{
    document.documentElement.classList.add('js');
    var io=new IntersectionObserver(function(es){{ es.forEach(function(e){{ if(e.isIntersecting){{ e.target.classList.add('in'); io.unobserve(e.target); }} }}); }},{{rootMargin:'0px 0px -8% 0px'}});
    document.querySelectorAll('.rv').forEach(function(el){{ io.observe(el); }});
  }} }}catch(e){{}}
  var PHONES={phones_json}, NAMES={names_json}, HOOK='{hook}', PAGE='{slug}', AUD='{audience}';
  var WA_MSG='{wa_msg}', ADS={ads_json};
  var T=window.SINAI_TAGS||{{}};
  function qs(k){{ try{{ return new URLSearchParams(location.search).get(k)||''; }}catch(e){{ return ''; }} }}
  function track(act, extra){{
    var d={{event:'sinai_'+act, page:PAGE, audience:AUD, ts:new Date().toISOString()}};
    if(extra) for(var k in extra) d[k]=extra[k];
    window.dataLayer.push(d);
    /* אירועי גוגל (שמות מדויקים, רק שם הדף והקהל): whatsapp_click, phone_click - ל-dataLayer (Tag Manager) ול-gtag (ישיר).
       generate_lead נשלח מדף התודה (leadEvent) - התג אוגר אירועים כ-5 שניות, ובמעבר דף הוא עלול ללכת לאיבוד */
    try{{
      var GA={{wa_click:'whatsapp_click', call_click:'phone_click'}}[act];
      if(GA){{
        window.dataLayer.push({{event:GA, page:PAGE, audience:AUD}});
        if(T.google&&window.gtag) gtag('event',GA,{{page:PAGE,audience:AUD}});
        if(T.meta&&window.fbq) fbq('track','Contact',{{content_name:GA}});
      }}
      if(T.google&&window.gtag&&ADS[act]) gtag('event','conversion',{{send_to:ADS[act]}});
    }}catch(e){{}}
    if(HOOK){{ try{{ navigator.sendBeacon(HOOK, JSON.stringify(d)); }}catch(e){{}} }}
    else if(window.console) console.log('track', d);  /* טיוטה: אין שליחה */
  }}
  /* generate_lead: נקרא בדף התודה, פעם אחת לכל ליד (lid), עם שם הדף שממנו הגיע הטופס והקהל - בלי פרטים אישיים */
  function leadEvent(from, lid){{
    try{{ if(lid&&sessionStorage.getItem('sinai_lead_'+lid)) return; if(lid) sessionStorage.setItem('sinai_lead_'+lid,'1'); }}catch(e){{}}
    try{{
      window.dataLayer.push({{event:'generate_lead', page:from, audience:AUD}});
      if(T.google&&window.gtag) gtag('event','generate_lead',{{page:from,audience:AUD}});
      if(T.meta&&window.fbq) fbq('track','Lead',{{content_name:'generate_lead'}});
      if(T.google&&window.gtag&&ADS.form_submit) gtag('event','conversion',{{send_to:ADS.form_submit}});
    }}catch(e){{}}
  }}
  var toast=document.getElementById('toast'), tt;
  function say(m){{ toast.textContent=m; toast.classList.add('on'); clearTimeout(tt); tt=setTimeout(function(){{toast.classList.remove('on');}},2200); }}
  function href(act, who){{ var n=PHONES[who]; return act==='wa_click' ? 'https://wa.me/'+n+'?text='+encodeURIComponent(WA_MSG) : 'tel:+'+n; }}
  var sheet=document.getElementById('sheet'), opts=document.getElementById('sheetOpts');
  function openSheet(act){{
    opts.innerHTML='';
    Object.keys(PHONES).forEach(function(who){{
      if(!PHONES[who]) return;
      var a=document.createElement('a'); a.className='opt'; a.href=href(act,who);
      if(act==='wa_click'){{ a.target='_blank'; a.rel='noopener'; }}
      a.innerHTML='<span>'+(act==='wa_click'?'וואטסאפ ל':'חיוג ל')+NAMES[who]+'</span><span>›</span>';
      a.addEventListener('click', function(){{ track(act,{{who:who}}); sheet.classList.remove('on'); }});
      opts.appendChild(a);
    }});
    sheet.classList.add('on');
  }}
  document.getElementById('sheetX').addEventListener('click', function(){{ sheet.classList.remove('on'); }});
  document.addEventListener('keydown', function(e){{ if(e.key==='Escape' && sheet.classList.contains('on')) sheet.classList.remove('on'); }});
  sheet.addEventListener('click', function(e){{ if(e.target===sheet) sheet.classList.remove('on'); }});
  var have=Object.keys(PHONES).filter(function(k){{return PHONES[k];}});
  document.querySelectorAll('[data-act]').forEach(function(a){{
    var act=a.getAttribute('data-act');
    a.addEventListener('click', function(e){{
      if(act!=='wa_click'&&act!=='call_click'){{ track(act); return; }}  /* קישורים רגילים, רק נספרים */
      e.preventDefault();
      if(have.length===0){{ track(act,{{who:'none'}}); say('המספר יתווסף כשמלי ויהודה יעבירו אותו'); return; }}
      /* גרסה 14.3 (בקשת יהודה 27.12): חיוג - יהודה, וואטסאפ - מלי. בלי בחירה. אם המספר של אחד חסר - השני */
      var who=(act==='call_click'?'yehuda':'mali'); if(!PHONES[who]) who=have[0];
      track(act,{{who:who}}); var h=href(act,who); if(act==='wa_click') window.open(h,'_blank','noopener'); else location.href=h;
    }});
  }});
{script_tail}
}})();
</script>
</body>
</html>
"""

PAGE_TAIL = """  var tl=document.getElementById('termsLink');
  if(tl) tl.addEventListener('click', function(e){{
    e.preventDefault(); var t=document.getElementById('terms'); var on=t.classList.toggle('on'); tl.setAttribute('aria-expanded', on?'true':'false'); track('terms_open');
  }});
  var FORM_HOOK='{form_hook}', THANKS_URL='{thanks_url}';
  /* בחירה לפי צורת היהלום (גרסה 7): נשמר בשדה נסתר ונשלח עם הליד */
  var shapeBtns=document.querySelectorAll('.shape'), shapeIn=document.getElementById('shape'), picked=document.getElementById('picked');
  shapeBtns.forEach(function(b){{ b.addEventListener('click', function(){{
    var on=b.getAttribute('aria-pressed')!=='true';
    shapeBtns.forEach(function(x){{ x.setAttribute('aria-pressed','false'); }});
    b.setAttribute('aria-pressed', on?'true':'false'); shapeIn.value=on?b.getAttribute('data-shape'):'';
    picked.textContent=on?('הצורה שבחרתם: '+b.querySelector('span').textContent+' - נדבר עליה בשיחה'):'';
    track('shape_pick',{{shape:shapeIn.value}});
  }}); }});
  var f=document.getElementById('leadForm'), btn=document.getElementById('ctaForm');
  f.addEventListener('submit', function(e){{
    e.preventDefault();
    var n=f.name.value.trim(), p=f.phone.value.replace(/\\D/g,'');
    if(!n){{ f.name.focus(); say('איך קוראים לכם?'); return; }}
    if(p.length<9||p.length>10){{ f.phone.focus(); say('בדקו את מספר הטלפון'); return; }}
    if(btn.disabled) return;
    var id=Date.now().toString(36)+Math.random().toString(36).slice(2,8);
    /* הליד: שם, טלפון, קהל, דף והמקור (מודעה) - רשומה אחת ל-FORM_HOOK */
    var lead={{lid:id, ts:new Date().toISOString(), audience:AUD, page:PAGE, name:n, phone:p,
      utm_source:qs('utm_source'), utm_medium:qs('utm_medium'), utm_campaign:qs('utm_campaign'), utm_content:qs('utm_content'), utm_term:qs('utm_term'),
      gclid:qs('gclid'), fbclid:qs('fbclid'), ref:document.referrer||'', ua:navigator.userAgent.slice(0,160), shape:(document.getElementById('shape')||{{}}).value||'', budget:((document.getElementById('budget')||{{}}).value||'').trim().slice(0,40)}};
    track('form_submit', {{plen:p.length, lid:id}});  /* בלי השם והטלפון עצמם; generate_lead נשלח בדף התודה */
    btn.disabled=true; btn.textContent='שולחים...';
    var gone=false;
    function go(){{ if(gone) return; gone=true; location.href=THANKS_URL+'?p='+encodeURIComponent(PAGE)+'&lid='+id; }}
    if(!FORM_HOOK){{ if(window.console) console.log('lead (draft, not sent)', lead); go(); return; }}
    /* נשלח כטופס (x-www-form-urlencoded): בלי preflight, ו-Make מפרק את השדות אוטומטית */
    var params=new URLSearchParams(); Object.keys(lead).forEach(function(k){{ params.append(k, lead[k]==null?'':String(lead[k])); }});
    var sent=false;
    try{{ sent=navigator.sendBeacon(FORM_HOOK, params); }}catch(err){{}}
    if(sent){{ go(); return; }}
    fetch(FORM_HOOK,{{method:'POST',mode:'no-cors',keepalive:true,headers:{{'Content-Type':'application/x-www-form-urlencoded'}},body:params.toString()}}).then(go,go);
    setTimeout(go,4000);
  }});
  track('view', {{utm_source:qs('utm_source'), utm_campaign:qs('utm_campaign'), utm_content:qs('utm_content')}});"""

THANKS_TAIL = """  track('thanks_view', {from:qs('p'), lid:qs('lid')});
  leadEvent(qs('p')||PAGE, qs('lid'));  /* generate_lead עם דף המקור והקהל, פעם אחת לכל ליד */"""  # לא עובר format - סוגריים בודדים

TEMPLATE = HEAD + BODY + SCRIPT
THANKS_TEMPLATE = HEAD + THANKS_BODY + SCRIPT


def publicize(out):
    """PUBLIC: מסיר את פס הטיוטה, תגי "לאישור מלי" הריקים והערות ריקות. לא נוגע בתוכן אחר."""
    if not PUBLIC:
        return out
    out = re.sub(r'<aside class="draft"[^>]*>.*?</aside>\n?', '', out, flags=re.S)
    out = re.sub(r' ?<span class="badge"[^>]*>\s*</span>', '', out)
    out = re.sub(r'<br><span style="font-size:13px"></span>', '', out)
    out = re.sub(r'\s*<p class="lead"></p>', '', out)
    out = re.sub(r'\s*<p class="offer">\s*</p>', '', out)   # גרסה 13: דפים בלי שורת הצעה
    out = re.sub(r'\s*<ul class="power">\s*</ul>', '', out)   # גרסה 14: דף בלי נקודות (המקבץ הישראלי)
    return out


def common(slug, audience, what):
    return dict(approve=html.escape(APPROVE), biz=html.escape(BIZ), img=IMG, address=html.escape(ADDRESS), gtm_id=GTM_ID,
                gtm_noscript=GTM_NOSCRIPT.format(gtm_id=GTM_ID) if GTM_ID else "",
                address_note=html.escape(ADDRESS_NOTE), nav_url=html.escape(NAV_URL), by_appt=html.escape(BY_APPOINTMENT),
                home_line=html.escape(HOME_VISIT),
                hours_line=('<p class="meta">שעות פתיחה: %s</p>\n      ' % html.escape(HOURS)) if HOURS else "",
                parking_line=('<p class="meta">חניה: %s</p>\n      ' % html.escape(PARKING)) if PARKING else "",
                hours_footer=('שעות פתיחה: %s<br>' % html.escape(HOURS)) if HOURS else "",
                hours_thanks=('בשעות הפעילות (%s). אחרי השעות - ביום העבודה הבא.' % html.escape(HOURS)) if HOURS else 'בשעות הפעילות. אחרי השעות - ביום העבודה הבא.',
                promise_note=html.escape(NO_COMMIT if PUBLIC else APPROVE + ": הנוסחים האלה יעלו רק אחרי שמלי מאשרת אותם. " + NO_COMMIT), nocommit=html.escape(NO_COMMIT), meta_id=META_PIXEL_ID, google_id=GOOGLE_TAG_ID,
                phones_json=json.dumps(PHONES), names_json=json.dumps(NAMES, ensure_ascii=False),
                hook=TRACK_HOOK, slug=slug, audience=audience, ads_json=json.dumps(ADS_LABELS),
                wa_msg=(WA_MSG_QUOTE.format(what=p["wa_what"]) if p.get("wa_what") else WA_MSG.format(what=what)).replace("'", "\\'"))


LIVE_BASE = "https://go.sinai-jewelry.com/"   # גרסה 13: תגיות שיתוף (וואטסאפ/פייסבוק) לכל דף, מהטקסט שכבר בדף
def og_tags(p):
    url = LIVE_BASE + p["slug"] + ".html"
    desc = (p["h1"].rstrip(".") + ". " + p["power"][p.get("og_point", 1)].rstrip(".") + ".") if p["power"] else (p["h1"] + " " + p["offer"])   # 16:55 (ראשי): בלי נקודה כפולה, נקודה ורווח בין הכותרת לנקודה   # גרסה 14: בלי נקודות - המשפט של הדף   # 25.12 (ראשי, ליטוש): בתקציב, מתנה ולעצמך - הנקודה הראשונה של הדף, בלי חזרה
    return ("<meta property=\"og:type\" content=\"website\">\n<meta property=\"og:site_name\" content=\"%s\">\n<meta property=\"og:locale\" content=\"he_IL\">\n"
            "<meta property=\"og:url\" content=\"%s\">\n<meta property=\"og:title\" content=\"%s\">\n<meta property=\"og:description\" content=\"%s\">\n<meta name=\"description\" content=\"%s\">\n"
            "<meta property=\"og:image\" content=\"%simg/og-%s.jpg\">\n<meta property=\"og:image:width\" content=\"1200\">\n<meta property=\"og:image:height\" content=\"630\">\n<meta property=\"og:image:alt\" content=\"%s\">\n"
            "<meta name=\"twitter:card\" content=\"summary_large_image\">\n") % (html.escape(BIZ), url, html.escape(p["title"]), html.escape(desc), html.escape(desc), LIVE_BASE, p["slug"], html.escape(p["hero_alt"]))


def build(name, p):
    power_html = "\n".join("        <li>%s</li>" % html.escape(t) for t in p["power"])
    promise_html = "\n".join("      <li>%s<span>%s <span class=\"badge\" style=\"border-color:var(--gold-text);color:var(--gold-text)\">%s</span></span></li>" % (TRUST_ICONS[i % len(TRUST_ICONS)], html.escape(t), html.escape(APPROVE)) for i, t in enumerate(PROMISES))
    # גרסה 8: בכל דף רק תמונות של המוצר של הדף. imgs[0] = המסך הראשון, השאר = גלריה; בלי תמונה - מקום שמור (בלי מוצר אחר)
    imgs = p["imgs"]
    if imgs:
        hero_html = '<div class="photo"><img src="%s%s" alt="%s" %s></div>' % (IMG, imgs[0], html.escape(p["hero_alt"]), img_wh(imgs[0]))   # גרסה 13: רוחב וגובה אמיתיים, בלי טעינה עצלה
    else:
        hero_html = '<div class="photo ph" role="img" aria-label="%s - התמונות יתווספו בקרוב">%s</div>' % (html.escape(p["hero_alt"]), RINGS_SVG)
    g = imgs[1:]
    captioned = p.get("rings") or (p.get("catalog") and [(f, CATALOG[f][0]) for f in g])   # גרסה 13: גם המתנה ולעצמך - גלריה עם כיתוב לפי הצורה
    if captioned:   # גרסה 10: גלריית הטבעות עם כיתוב גלוי (צורה וצבע בלבד)
        gallery_html = ('    <div class="grid rings">\n' + "\n".join('      <figure%s><img src="%s%s" alt="%s" loading="lazy" %s><figcaption>%s</figcaption></figure>'
                        % (' class="tall"' if f in IMG_TALL else "", IMG, f, html.escape(IMG_ALT.get(f, "")), img_wh(f, (1100, 900)), html.escape(c)) for f, c in captioned) + '\n    </div>\n    <p class="imgnote">%s</p>' % html.escape(IMG_NOTE))
    else:
        gallery_html = ('    <div class="grid">\n' + "\n".join('      <figure%s><img src="%s%s" alt="%s" loading="lazy" %s></figure>'
                        % (' class="tall"' if f in IMG_TALL else (' class="big"' if i == 0 else ""), IMG, f, html.escape(IMG_ALT.get(f, "")), img_wh(f)) for i, f in enumerate(g)) + '\n    </div>\n    <p class="imgnote">%s</p>' % html.escape(IMG_NOTE)) if g else ""
    if p.get("birth"):   # גרסה 14: מקבץ "מתנת לידה" אחרי הגלריה בדף המתנה
        gallery_html += '\n    <div class="birth">\n      <h2 class="sec">%s</h2>\n' % html.escape(BIRTH[0]) + "\n".join(
            '      <h3>%s</h3>\n      <div class="grid rings">\n' % html.escape(who) + "\n".join('        <figure><img src="%s%s" alt="%s" loading="lazy" %s><figcaption>%s</figcaption></figure>' % (IMG, f, html.escape(IMG_ALT[f]), img_wh(f), html.escape(c)) for f, c in items) + '\n      </div>'
            for who, items in BIRTH[1]) + '\n      <p class="imgnote">%s</p>\n    </div>' % html.escape(IMG_NOTE)
    if p.get("real"):   # גרסה 16.1: צילומים אמיתיים מהחנות + סרטון קצר (בלי קול, מתנגן בשקט)
        tiles = []
        for f, c in REAL[1] + REAL_MORE.get(p["slug"], []):
            if f.endswith(".mp4"):
                tiles.append('        <figure><video src="%s%s" poster="%sreal-video-poster.webp" muted autoplay loop playsinline preload="metadata" width="576" height="1024" aria-label="%s"></video><figcaption>%s</figcaption></figure>' % (IMG, f, IMG, html.escape(IMG_ALT["real-video-poster.webp"]), html.escape(c)))
            else:
                tiles.append('        <figure%s><img src="%s%s" alt="%s" loading="lazy" %s><figcaption>%s</figcaption></figure>' % (' class="sm"' if f in REAL_SMALL else "", IMG, f, html.escape(IMG_ALT[f]), img_wh(f), html.escape(c)))
        gallery_html += '\n    <div class="real">\n      <h2 class="sec">%s</h2>\n      <p class="realnote">צילומים מהסדנה שלנו בבורסת היהלומים.</p>\n      <div class="grid rings">\n' % html.escape(REAL[0]) + "\n".join(tiles) + '\n      </div>\n    </div>'
    if p.get("moment"):   # גרסה 11: שתי תמונות הזוגות בשורה עם הכותרת, אחרי הגלריה
        gallery_html += '\n    <div class="moment">\n      <h2 class="sec">%s</h2>\n      <div class="grid">\n' % html.escape(MOMENT[0]) + "\n".join('        <figure><img src="%s%s" alt="%s" loading="lazy" %s></figure>' % (IMG, f, html.escape(IMG_ALT[f]), img_wh(f)) for f in MOMENT[1]) + '\n      </div>\n    </div>'
    pimgs = p.get("prod_imgs", imgs)   # גרסה 10: תמונות בלוק הדגמים בנפרד מהגלריה (אירוסין: כמו בגרסה 9; נישואין: אייקונים)
    if p.get("has_offer") and not PUBLIC:
        terms_link = ' · <button type="button" id="termsLink" class="lnk" aria-expanded="false" aria-controls="terms">תנאי ההטבה</button>'
        terms_box = '<div class="terms" id="terms"><b>תנאי ההטבה:</b> %s</div>' % html.escape(TERMS_PLACEHOLDER)
    else:
        terms_link, terms_box = "", ""
    products_html = ""
    if p.get("products"):
        if PUBLIC:
            prices = PRICES.get(p["slug"], [])
            items = []
            for i in range(PRODUCT_SLOTS):
                pic = ('<img src="%s%s" alt="" loading="lazy">' % (IMG, pimgs[i])) if i < len(pimgs) else ('<div class="ph" aria-hidden="true">%s</div>' % DIAMOND_SVG)
                price = ('<span class="price">החל מ-%s ₪</span>' % html.escape(prices[i])) if i < len(prices) and prices[i] else ""   # מוסתר עד שמלי שולחת מספרים
                items.append('      <div class="prod">%s<div><b>דגם %d</b><span>פרטי הדגם יתווספו בקרוב</span>%s</div></div>' % (pic, i + 1, price))
            items = "\n".join(items)
            ptitle = "דגמים נבחרים" if p["gallery_title"] == "הדגמים" else "הדגמים"   # 23.12 (הערת ראשי): בלי כותרת כפולה בתכשיט לעצמך ובמתנה
            products_html = '    <h2 class="sec" style="margin-top:%s">%s</h2>\n    <div class="products">\n%s\n    </div>' % ("28px" if g else "6px", ptitle, items)
        else:
            items = "\n".join('      <div class="prod"><img src="%s%s" alt="" loading="lazy"><div><b>שם הדגם %d - ממלי</b><span>תיאור קצר - ממלי</span><span class="price">החל מ-[מחיר ממלי] ₪ <small>· לאישור מלי</small></span></div></div>'
                              % (IMG, g[(i + 1) % len(g)], i + 1) for i in range(PRODUCT_SLOTS))
            products_html = ('    <h2 class="sec" style="margin-top:28px">הדגמים <span class="badge" style="border-color:var(--gold-text);color:var(--gold-text)">%s: שמות, מחירים ותמונות אמיתיים</span></h2>\n'
                             '    <div class="products">\n%s\n    </div>\n    <p class="lead" style="margin-top:10px">מחיר "החל מ-" לכל דגם יוצג ברגע שמלי מעבירה דגמים ומחירים. אין כאן מבצע או הנחה עד שמלי מאשרת.</p>') % (html.escape(APPROVE), items)
    # גרסה 16 (31.12, הצעת צ'אט סיני פרקים 1-5 דרך ראשי, מאשר יהב): וואטסאפ להצעת מחיר (ראשי) + חיוג (משני) במסך הראשון, שדה תקציב לא חובה, בלוק מחיר עם עוגן לטבעת המעבדה
    sub_html = ""
    if p.get("sub"):
        sub_html = '<p class="sub2">%s</p>' % html.escape(p["sub"])
    if p.get("trust"):
        sub_html += '\n      <p class="trustline">%s</p>' % " · ".join(html.escape(t) for t in p["trust"])
    ctas_html = ('<div class="ctas"><a class="btn" href="#" data-act="wa_click" id="waQuote">%s</a>' % html.escape(PROPOSAL["wa_btn"]) +
                 '<a class="btn2" href="#" data-act="call_click" id="callHero"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>%s</a></div>' % html.escape(PROPOSAL["call_btn"])) if p.get("hero_ctas") else ""
    budget_field = ('<label for="budget">תקציב משוער <small>(לא חובה)</small></label>\n        <select id="budget" name="budget"><option value="">בחרו טווח</option>' + "".join('<option>%s</option>' % html.escape(o) for o in PROPOSAL["budget_opts"]) + '</select>') if p.get("budget_field") else ""
    price_html = ""
    if p.get("price_block"):
        price_html = ('<section class="priceblk gut rv" id="prices">\n  <div class="wrap">\n    <h2 class="sec">מחיר</h2>\n    <div class="pb">\n'
                      '      <div class="pbrow"><b>%s</b></div>\n' % html.escape(PROPOSAL["price_row"]) +
                      '      <div class="pbrow"><b>%s</b></div>\n      <p class="pbnote">%s</p>\n' % (html.escape(PROPOSAL["price_row2"]), html.escape(PROPOSAL["price_note"])) +
                      '    </div>\n    <a class="pblink" href="#labring" data-act="lab_anchor">%s ›</a>\n' % html.escape(PROPOSAL["lab_anchor"]) +
                      '    <a class="btn" href="#" data-act="wa_click" id="waPrices">%s</a>\n  </div>\n</section>\n' % html.escape(PROPOSAL["wa_btn"]))
    shapes_html = SHAPES_HTML if p.get("shapes") else ""
    lab_top = ""
    if p.get("lab_card") == "shapes":   # גרסה 10: הכרטיס מיד אחרי "יהלום טבעי או יהלום מעבדה - לבחירתכם"
        shapes_html += "\n" + LAB_CARD
    elif p.get("lab_card") == "top":   # גרסה 10: בראש דף התקציב, אחרי המסך הראשון
        lab_top = '<section class="labtop gut"><div class="wrap">\n' + LAB_CARD + '\n</div></section>'
    if p.get("wedding"):   # גרסה 8: במקום צורת היהלום - זהב, רוחב, חריטה ומחיר לזוג (הפרטים ממלי)
        shapes_html = '    <div class="specs">\n' + "\n".join('      <div class="spec"><b>%s</b><span>%s</span></div>' % (html.escape(k), html.escape(v) if v else "הפרטים יתווספו בקרוב") for k, v in WEDDING_SPECS) + '\n    </div>'
    budget_html = ""
    if p.get("budget") and BUDGET_EXAMPLES:   # מוסתר עד שמלי שולחת מספרים
        budget_html = ('<section class="budget gut rv">\n  <div class="wrap">\n    <h2 class="sec">3 דוגמאות לפי תקציב</h2>\n    <div class="grid3">\n'
                       + "\n".join('      <div class="ex"><b>%s</b><span>%s</span></div>' % (html.escape(a), html.escape(b)) for a, b in BUDGET_EXAMPLES[:3]) + '\n    </div>\n  </div>\n</section>\n')
    out = TEMPLATE.format(
        title=html.escape(p["title"]), kicker=html.escape(p["kicker"]), h1=html.escape(p["h1"]),
        power_html=power_html, sub_html=sub_html, ctas_html=ctas_html, budget_html_field=budget_field, price_html=price_html, from_html=(('<p class="from">%s</p>' % html.escape(p["from_price"])) + (('<div class="cords">' + "".join('<figure><img src="%s%s" alt="%s" %s loading="lazy"><figcaption>%s</figcaption></figure>' % (IMG, f, html.escape(IMG_ALT[f]), img_wh(f), html.escape(c)) for f, c in CORDS) + '</div>') if p.get("cords") else "")) if p.get("from_price") else "", offer=html.escape(p["offer"]), offer_class=(" " + p["offer_class"]) if p.get("offer_class") else "", terms_link=terms_link, terms_box=terms_box,
        primary=html.escape(PRIMARY), secondary=html.escape(SECONDARY),
        after_form=html.escape(AFTER_FORM), promise_html=promise_html, gallery_title=html.escape(p["gallery_title"]),
        photo_note=html.escape(PHOTO_NOTE), gallery_html=gallery_html, products_html=products_html, shapes_html=shapes_html,
        hero_html=hero_html, social_html=social_html(show_shots=bool(p.get("shots"))), budget_html=budget_html, lab_top=lab_top,
        script_tail=PAGE_TAIL.format(form_hook=FORM_HOOK, thanks_url=THANKS_BY_AUDIENCE[p["audience"]]), og_tags=og_tags(p),
        **common(p["slug"], p["audience"], p["what"]))
    out = publicize(out)
    if p.get("index"):   # גרסה 14.2 (27.12): 4 הדפים שאושרו פתוחים למנועי חיפוש; השאר noindex
        out = out.replace('<meta name="robots" content="noindex, nofollow">', '<meta name="robots" content="index, follow">', 1)
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
        fh.write(out)
    print("wrote", name, len(out), "bytes")


def build_thanks(aud, t):
    pl = t["plural"]
    ig_link = ('      <a href="%s" target="_blank" rel="noopener" data-act="ig_click">האינסטגרם של %s ›</a>' % (html.escape(INSTAGRAM_URL), html.escape(BIZ))) if INSTAGRAM_URL else \
              ('' if PUBLIC else '      <span>אינסטגרם - הקישור יתווסף (ממלי)</span>')
    out = THANKS_TEMPLATE.format(
        title="קיבלנו את הפנייה | " + html.escape(BIZ), kicker=html.escape(t["kicker"]),
        your="שלכם" if pl else "שלך", home="בבית שלכם" if pl else "בבית שלך", yl="לכם" if pl else "לך", you=html.escape(t["you"]), offer=html.escape(t["offer"]),
        site_url=html.escape(SITE_URL), ig_link=ig_link, script_tail=THANKS_TAIL, og_tags="",
        offer_card=('    <div class="card">\n      <h2>שמור %s <span class="badge" style="border-color:var(--gold-text);color:var(--gold-text)">%s</span></h2>\n      <p style="margin:0">%s</p>\n    </div>\n'
                    % ("לכם" if pl else "לך", html.escape(APPROVE), html.escape(t["offer"]))) if t["offer"] else "",   # גרסה 13: בלי הבלוק כשאין הצעה (מתנה, לעצמך)
        thx_fig=('    <div class="grid" style="margin-top:16px"><figure class="big"><img src="%s%s" alt="%s" %s></figure></div>' % (IMG, t["img"], html.escape(IMG_ALT.get(t["img"], "")), img_wh(t["img"]))) if t["img"] else "",
        **common(t["repo"].replace(".html", ""), aud, t["what"]))
    out = publicize(out)
    with open(os.path.join(HERE, t["file"]), "w", encoding="utf-8") as fh:
        fh.write(out)
    print("wrote", t["file"], len(out), "bytes")


PRIVACY = """<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>מדיניות פרטיות | {biz}</title>
<link rel="icon" type="image/png" sizes="64x64" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bona+Nova:wght@400;700&family=Assistant:wght@300;400;600&display=swap">
<style>
html{{font-variant-numeric:lining-nums}}
body{{margin:0;background:#f4eee4;color:#17140f;font-family:"Assistant","Heebo",system-ui,-apple-system,"Segoe UI",Arial,sans-serif;font-weight:300;font-size:16px;line-height:1.6;padding:16px}}
main{{max-width:560px;margin:0 auto}} h1{{font-family:"Bona Nova","Frank Ruhl Libre",serif;font-weight:400;font-size:28px;margin:8px 0 4px}} h2{{font-family:"Bona Nova","Frank Ruhl Libre",serif;font-weight:400;font-size:19px;margin:18px 0 4px}} p{{margin:6px 0}} ul{{margin:6px 0;padding-inline-start:20px}}
.badge{{display:inline-block;font-size:12px;border:1px solid #6a5430;color:#6a5430;border-radius:999px;padding:2px 10px;margin-bottom:10px}}
a{{color:#6a5430}}
</style>
</head>
<body><main>
{draft_badge}
<h1>מדיניות פרטיות</h1>
<p>{biz}, {address}.</p>
<h2>אילו פרטים נאספים</h2>
<p>בדפי הנחיתה שלנו נאספים רק הפרטים שאתם מוסרים בטופס: שם ומספר טלפון, יחד עם הדף והפרסומת שדרכם הגעתם. בנוסף נשמרים נתוני שימוש כלליים בדף (כניסות ולחיצות), בלי זיהוי אישי, לצורך מדידת הפרסום.</p>
<h2>למה משתמשים בהם</h2>
<p>כדי לחזור אליכם בטלפון או בוואטסאפ, להתאים לכם תכשיט ולתאם איתכם פגישה. הפרטים לא נמכרים ולא מועברים לגורם אחר, למעט ספקי שירות שמפעילים עבורנו את הטופס, את ההתראות ואת המדידה, ורק לצורך הזה.</p>
<h2>כמה זמן נשמרים</h2>
<p>כל עוד אנחנו בקשר איתכם, או עד שתבקשו למחוק אותם.</p>
<h2>הזכויות שלכם</h2>
<p>אפשר לבקש בכל עת לעיין בפרטים שנשמרו עליכם, לתקן אותם או למחוק אותם, ולבקש שלא נחזור אליכם - בפנייה אלינו בוואטסאפ או בטלפון 054-220-3069{privacy_mail}.</p>
<h2>עוגיות, מדידה ופרסום מותאם (רימרקטינג)</h2>
<p>הדפים משתמשים בקבצי עוגיות ובכלי מדידה של גוגל (Google Ads / Google Analytics) ושל מטא (פיקסל של פייסבוק ואינסטגרם). הכלים האלה אוספים נתוני גלישה כלליים - אילו דפים נצפו, מאיזה מכשיר ודפדפן, ואילו פעולות נעשו (למשל שליחת טופס או לחיצה על כפתור), בלי השם והטלפון שמסרתם בטופס.</p>
<p>המידע משמש אותנו לשני דברים: למדוד איזו פרסומת הביאה אתכם לדף, ולהציג למי שביקר בדפים שלנו פרסומות שלנו בגוגל, בפייסבוק ובאינסטגרם (פרסום מותאם, "רימרקטינג"). גוגל ומטא עשויות לשייך את נתוני הגלישה לחשבון שלכם אצלן, לפי המדיניות שלהן.</p>
<p>איך מבטלים:</p>
<ul>
<li>חסימת עוגיות או מחיקתן בהגדרות הדפדפן, או גלישה במצב פרטי.</li>
<li>פרסום מותאם של גוגל: <a href="https://adssettings.google.com" rel="noopener" target="_blank">adssettings.google.com</a>.</li>
<li>פרסום מותאם של מטא: הגדרות המודעות בחשבון הפייסבוק או האינסטגרם שלכם.</li>
<li>כלי כללי לביטול פרסום מותאם: <a href="https://www.youronlinechoices.com" rel="noopener" target="_blank">youronlinechoices.com</a>.</li>
</ul>
<p>ביטול הפרסום המותאם לא פוגע בשימוש בדפים.</p>
<p style="margin-top:18px;font-size:13px;color:#6f665b">עודכן: דצמבר 2026 · <a href="javascript:history.back()">חזרה לדף</a></p>
</main></body>
</html>
"""


ACCESSIBILITY = PRIVACY.split("<body><main>")[0].replace("מדיניות פרטיות | {biz}", "הצהרת נגישות | {biz}") + """<body><a class="skip" href="#main" style="position:absolute;top:-60px;right:12px;background:#b8955a;color:#17140f;padding:8px 14px;border-radius:4px;text-decoration:none">דילוג לתוכן</a><main id="main">
<h1>הצהרת נגישות</h1>
<p>{biz}, {address}. {by_appt}.</p>
<p>{biz} רואה חשיבות במתן שירות שוויוני לכל הלקוחות, ובכלל זה אנשים עם מוגבלות. דפי הנחיתה שלנו הונגשו בהתאם לתקנות שוויון זכויות לאנשים עם מוגבלות (התאמות נגישות לשירות), התשע"ג-2013, ולתקן הישראלי ת"י 5568 (הנחיות WCAG 2.0 ברמה AA).</p>
<h2>מה הותאם בדפים</h2>
<ul>
<li>טקסט חלופי לכל התמונות, וכותרות בסדר הגיוני.</li>
<li>ניגודיות צבעים של טקסט וכפתורים ביחס של 4.5:1 לפחות.</li>
<li>ניווט מלא במקלדת: קישור "דילוג לתוכן" בתחילת הדף, סימון מיקוד ברור, סגירת חלונות ב-Esc.</li>
<li>טופס עם תוויות לכל שדה, שדות חובה מסומנים, והודעות שגיאה מוקראות לקורא מסך.</li>
<li>הדפים מותאמים להגדלה עד 200% ולמסכי טלפון, בלי גלילה אופקית.</li>
<li>אפשר לפנות אלינו גם בטלפון ובוואטסאפ, לא רק דרך הטופס.</li>
</ul>
<h2>מה עוד לא מושלם</h2>
<p>הדפים חדשים ונבדקים. אם נתקלתם בבעיה או בקושי לגלוש - נשמח לדעת ולתקן.</p>
<h2>איש קשר לנגישות{a11y_badge}</h2>
<p>{a11y_contact}</p>
<p>פנייה בנושא נגישות תיענה בתוך 48 שעות עבודה. אפשר לפנות גם בוואטסאפ ובטלפון 054-220-3069.</p>
<h2>הסדרי נגישות בבניין</h2>
<p>{a11y_store}</p>
<p style="margin-top:18px;font-size:13px;color:#6f665b">ההצהרה עודכנה: דצמבר 2026 · <a href="javascript:history.back()">חזרה לדף</a></p>
</main></body>
</html>
"""


def build_accessibility():
    out = ACCESSIBILITY.format(biz=html.escape(BIZ), address=html.escape(ADDRESS), by_appt=html.escape(BY_APPOINTMENT),
                               a11y_badge="" if PUBLIC else ' <span style="display:inline-block;font-size:12px;border:1px solid #b8955a;color:#6a5430;border-radius:999px;padding:1px 9px;vertical-align:middle">פרטים ממלי - מקום שמור</span>',
                               a11y_contact='הטלפון שלנו: <a href="tel:0542203069">054-220-3069</a> (%s).' % html.escape(HOURS) if PUBLIC else 'שם: [שם רכז/ת הנגישות]<br>טלפון: [טלפון]<br>דוא"ל: [כתובת מייל]',
                               a11y_store="לפרטים על הנגישות בבניין - אפשר לפנות אלינו בטלפון לפני ההגעה." if PUBLIC else "[מקום שמור - פרטים ממלי: גישה לכיסא גלגלים, חניית נכים, מעלית, שירותים נגישים. אם החנות בבורסת היהלומים - הסדרי הנגישות של הבניין.]")
    with open(os.path.join(HERE, "accessibility.html"), "w", encoding="utf-8") as fh:
        fh.write(out)
    print("wrote accessibility.html", len(out), "bytes")


def build_privacy():
    out = PRIVACY.format(biz=html.escape(BIZ), address=html.escape(ADDRESS), draft_badge="" if PUBLIC else '<span class="badge">טיוטה - לאישור מלי</span>', privacy_mail="" if PUBLIC else ", או במייל (כתובת - לאישור מלי)")
    with open(os.path.join(HERE, "privacy.html"), "w", encoding="utf-8") as fh:
        fh.write(out)
    print("wrote privacy.html", len(out), "bytes")


if __name__ == "__main__":
    for n, p in PAGES.items():
        build(n, p)
    for aud, t in THANKS.items():
        build_thanks(aud, t)
    build_privacy()
    build_accessibility()
