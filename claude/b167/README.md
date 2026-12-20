# ב167 - מדידה לכל סרטון במשפך (20.12)

מה נמדד לכל סרטון (1-4) במשפך החימום (landing_option2_warmup): הגיעו, התחילו, צפו 3 / 10 / 30 שניות, צפו עד הסוף;
ולכל יום כניסה: נכנסו, ביקשו שיחה, פתחו שאלון, סיימו שאלון. מעבר בין שלבים = "הגיעו" לסרטון הבא. לפי גרסת סרטונים (vver) -
היום v1 בלבד; כשיאושרו הגרסאות החדשות, חצי-חצי לפי VIDEO_VER עם תיוג.

## קבצים
- `landing_option2_warmup.html` - הדף אחרי `patch_warm.py` על origin/main: VIDEO_VER, SEC_MARKS, state.sec, noteSec(), vver + vt_1..vt_4 ברשומת המאגר ובאירועים, סנכרון גם בסוף סרטון. **פריסה ל-main רק אחרי "מאשר ב167".**
- `agg_video.js` - הקוד של מודול 15 (Code) בתרחיש 8745278: מסכם לפי יום + גרסה, בלי פרטים אישיים. `t_agg_video.js` - בדיקה (node), 11/11.
- `dashboard.html` - דשבורד הלידים של בן אחרי `patch_dash.py` על origin/main: כרטיס "הסרטונים במשפך" מלשונית Video + "בן" ברשימת המשווקים. **פריסה רק אחרי אישור יהב.**
- `agg_mk_ben.js`, `agg_quiz_mk_ben.js` - הקוד של מודולים 9 ו-12 אחרי הוספת "בן" למיפוי (כבר ב-Make).
- `t_warm.js`, `t_dash_video.js` - בדיקות Playwright (iPhone 13), 12/12 ו-14/14. `shots/dash_video.png` - צילום.

## מה שונה ב-Make (כבר באוויר, 20.12 10:50)
- 8745278: מודול 1 מושך גם שלבים 11-14; מודול 2 מוסיף vver, vt_1..4, video_pct_1..4, call_requested; מודולים 9 ו-12: "בן" במיפוי;
  מודולים חדשים 15 (Code = agg_video.js), 16 (Video!B2), 17 (Video!B1). לשונית Video נוספה לגיליון dashboard_metrics.
- עד שהדף החדש יעלה, 3/10/30 שניות מחושבים מאחוז הצפייה × אורך הסרטון (102/122/65/75 שנ').

## מה לא מחובר
- רכישות לפי סרטון: בגיליון המכירות אין מזהה ליד, אז אין חיבור בין רכישה לסרטון. אפשר להוסיף בהמשך אם יישמר טלפון/lid בשורת המכירה.

## עדכון בן 20.12 12:17 (ראשי): הסט החדש רק לרמי - תיקיית `v2/`
במקום חצי-חצי: הסט החדש של ע48 (v2) מוצג רק ללידים עם `marketer=rami` (או ליד שנשמר עם המשווק rami). קרלין, רחל ושאר הקודים נשארים על הסט הקיים (v1). התיוג `vver` נשלח בשני הסטים, והלשונית "Video" בדשבורד מפצלת לפי גרסה אוטומטית (השוואה כיוונית בלבד - קהלים ומודעות שונים).
- `v2/w38_{1..4}_v2_720p.mp4` + `v2/w38_{1..4}_v2_poster.jpg`: הסט החדש מהתיקייה של ע38 בדרייב (גרסה 3 לפי ההנחיות של בן, 20.12), מקודד כמו הסט הקיים (720p, crf 23, faststart). אורכים: 87, 89, 67, 74 שניות. **סרטון 2 יוחלף** כשהעריכה תספק את הגרסה המתוקנת (לקודד שוב רק אותו: אותה פקודת ffmpeg מ-`claude/b134/compress_b134.sh`, שם `w38_2_v2_720p.mp4`, ולעדכן `dur`).
- `v2/patch_v2.py` על הגרסה של ב168 (`claude/b168/landing_option2_warmup.html`, שכוללת את ב167) -> `v2/landing_option2_warmup.html`: `VIDEO_SETS {v1, v2}`, `V2_MARKETERS = ['rami']`, בחירת הסט אחרי זיהוי המשווק; `?vver=v1|v2` מכריח גרסה (לבדיקות); דף הבדיקה מציג v2 כברירת מחדל.
- `v2/lp2w-test-c5a112.html`: דף הבדיקה (זה שהדף המקדים לבדיקה `lp2p-test-9d4e71.html` מפנה אליו - "דף התצוגה" שנשלח לחן) נוצר מחדש מהדף המעודכן עם `claude/b155/mk_testpage.py`, מציג את הסט החדש. `?vver=v1` מציג את הישן.
- `v2/t_v2.js` 15/15; גם `b167/t_warm.js` 12/12 ו-`b168/t_warm_b168.js` 9/9 עוברים על הדף המשולב.

**פריסה (אחרי שסרטון 2 המתוקן בפנים, בן מאשר את הסט, ויש "מאשר ב167"):**
```
git checkout --detach origin/main && \
git checkout claude/kind-mayer-iyil3m -- claude/b167/v2 claude/b167/dashboard.html && \
cp claude/b167/v2/landing_option2_warmup.html landing-pages/landing_option2_warmup.html && \
cp claude/b167/v2/lp2w-test-c5a112.html landing-pages/lp2w-test-c5a112.html && \
cp claude/b167/v2/w38_*_v2_* landing-pages/ && cp claude/b167/dashboard.html dashboard.html && \
git add landing-pages dashboard.html && git commit -m "ב167: מדידה לכל סרטון, סט v2 לרמי, ב168 lid; לשונית Video בדשבורד" && git push origin HEAD:main
```
(הדף המשולב כולל גם את ב168 - זיהוי lid מהמייל; זה לא שולח כלום בעצמו עד שתרחיש 9306393 פעיל.)
