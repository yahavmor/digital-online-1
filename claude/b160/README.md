# ב160 - קישור בדיקה לבן למשפך של קרלין מהדף המקדים + הלוגו בדפים שאחרי הדף המקדים (16.12)

## 1. קישור בדיקה (בלי ליד אמיתי, בלי התראות)
- `mk_testpre.py <landing_option2_pre.html מ-main> <out>` - עותק לא מקושר של הדף המקדים: `landing-pages/lp2p-test-9d4e71.html`.
  ההוקים של Make חסומים (fetch/sendBeacon), בלי GTM ובלי פיקסל, noindex, סימון "גרסה לבדיקה · לא נשלח כלום · לא מקושר",
  הזרוע נכפית ל-warmup, ואחרי הטופס המעבר ל-`lp2w-test-c5a112.html` (דף הבדיקה של המשפך מ-ב155.2, חסום באותה צורה).
  הדף המקדים החי (`landing_option2_pre.html`, md5 09394dd6) לא משתנה.
- הקישור לבן (רק בצ'אט): `https://funnel.digitalonline.co.il/landing-pages/lp2p-test-9d4e71.html?marketer=karlen`.
  הקישור לא מסמן את הדפדפן כבדיקה: הסימון (nlp_int ב-localStorage) נדלק רק כשבכתובת יש test/claude/internal - ולכן אין להוסיף פרמטר כזה.
  הטופס שומר את הפרטים ב-sessionStorage בלבד (כמו בדף החי); שום בקשה לא יוצאת ל-Make, לליד מנג'ר, למייל או לפיקסל.
- `t_b160.js` (iPhone 13): דף מקדים → טופס → דף המשפך → 4 שלבים → שאלון → מסך התודה והוואטסאפ, 0 בקשות החוצה, הדפדפן לא מסומן, לוגו בכל שלב. 25/25.
  `t_testpage.js` של ב155 על דף הבדיקה המחודש: 9/9. `t_b155.js` על המשפך המטולא: 95/95.

## 2. הלוגו
- היום: בדף המשפך (`landing_option2_warmup.html`) יש לוגו טקסט "D DIGITAL ONLINE" בסרגל העליון (עמוד אחד ל-4 השלבים, לשאלון ולמסך התודה) ושם החברה בכותרת ובפוטר. אין קובץ לוגו באתר (`assets/logo.png` ב-extra/content-page מחזיר 404). בדף המקדים אין לוגו (באנר בלבד).
- הלוגו הרשמי הורד מהאתר הראשי (digitalonline.co.il, logodigitalonline.png, 400x252, רקע שקוף) ל-`landing-pages/img/logo_digitalonline.png`.
- `patch_logo.py <landing_option2_warmup.html> <out>` - מחליף את לוגו הטקסט בתמונה (גובה 56px) בסרגל העליון; שאר הדף בלי שינוי. תוצאה: `claude/b160/landing_option2_warmup.html` (d27ef8bc).
  דף הבדיקה `lp2w-test-c5a112.html` נבנה מחדש מהגרסה המטולאת (0c69aed3), כך שגם בקישור של בן רואים את הלוגו.
- איפה הלוגו מופיע: בראש העמוד, מעל פס ההתקדמות, בכל 4 השלבים; השאלון ומסך התודה נפתחים באותו עמוד מתחת לשלב 4 (הסרגל לא צמוד למסך, אז בגלילה למטה הוא יוצא מהמסך). צילומים: `shots/`.

## פריסה (אחרי "מאשר ב160")
```
git fetch origin main && git checkout -q --detach origin/main
git show claude/kind-mayer-iyil3m:claude/b160/landing_option2_warmup.html > landing-pages/landing_option2_warmup.html
git checkout claude/kind-mayer-iyil3m -- landing-pages/lp2w-test-c5a112.html landing-pages/lp2p-test-9d4e71.html landing-pages/img/logo_digitalonline.png
git commit -m "ב160: לוגו דיגיטל אונליין בדף המשפך + דף בדיקה לדף המקדים" && git push origin HEAD:main
```
אימות באוויר: md5 של warmup d27ef8bc, lp2w-test 0c69aed3, lp2p-test f53a9882, הלוגו 200 image/png.

## פריסה בפועל - 16.12 ~10:20, "מאשר ב160" (יהב)
main 8e3398fb. אומת באוויר: warmup d27ef8bc (הלוגו בקובץ, לוגו הטקסט הוסר), lp2w-test 0c69aed3, lp2p-test f53a9882 (בלי GTM, __TESTPAGE, noindex, מעבר ל-lp2w-test), img/logo_digitalonline.png 20ee3981 (200, image/png).
