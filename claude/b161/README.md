# ב161 (16.12) - שמות השלבים + "ליד חם מאוד" למי שמילא את כל השאלון

## 1. פס השלבים במשפך החדש
נבדק באוויר (16.12 12:00, workbench): הנקודות בפס השלבים של landing_option2_warmup.html (md5 d27ef8bc) ושל דף הבדיקה lp2w-test-c5a112.html
כבר מציגות "ההזדמנות | השיטה | ההוכחות | מתחילים" (STAGE_NAMES בקוד). "מבפנים" ו"התוצאות" לא קיימות בדף; "החשיפה" מופיעה רק בכפתור
ההמשך של שלב 1 ("גלו איך החשיפה הופכת להכנסה"). גם הכותרות בתוך הסרטונים (w38_2_v1, w38_3_v1) כבר "השיטה" ו"ההוכחות". אין מה לשנות.

## 2. ליד חם מאוד = מילא את כל השאלון (how=done בשלב 15)
- מייל לבן (6589166 מודול 5): `mk_subject.py` (workbench) מחליף רק את הכותרת: done -> "🔥 ליד חם מאוד - מילא את כל השאלון: <שם>",
  דילוג -> "📝 תשובות לפני השיחה: <שם> (דולג, N%)". קידומת "🧪 בדיקה - " לשם עם "בדיקה" נשארת. הפילטר (שלב 15, done/skip) לא משתנה.
- דשבורד (dashboard.html): `patch_dash.py <main> <out>` - האריח השני בכרטיס השאלון: "🔥 ליד חם מאוד - מילאו את כל השאלון" (ירוק כשיש), הסבר בראש הכרטיס והערת שוליים.
  בדיקות: `node claude/b155/quiz/t_dash_quiz.js claude/b161/dashboard.html` (14/14), `node claude/b161/t_b161.js claude/b161/dashboard.html` (8/8). צילום: quiz_card.png.
- סיכום יומי: `quiz_line.py <quiz.json> "<עכשיו>"` - שורה (יא): אתמול/מצטבר פתחו, מילאו הכול (ליד חם מאוד), דילגו, ולפי משווק. quiz.json = GET values/Quiz!A1:B2.
  אחרי האישור: להוסיף להוראות הסיכום היומי (trig_01UqEFmoo9GUMag2bN8HRi9f) את שורה (יא) ואת ההורדה של הסקריפט.

## פריסה (אחרי "מאשר ב161")
```
git fetch origin main && git checkout -q --detach origin/main
git show claude/kind-mayer-iyil3m:claude/b161/dashboard.html > dashboard.html
git commit -am "ב161: ליד חם מאוד בכרטיס השאלון" && git push -q origin HEAD:main && git checkout -q claude/kind-mayer-iyil3m
```
ואז mk_subject.py ב-workbench, ועדכון הוראות הסיכום היומי. אימות: md5 של dashboard.html באוויר = f7073502, כותרת מודול 5 ב-GET של הבלופרינט.

## פריסה בפועל - 16.12 ~12:15 ("מאשר ב161" של יהב)
- dashboard.html ב-main: קומיט 9d24de57, באוויר md5 f7073502 (אומת ב-workbench: הטקסט החדש קיים, "ענו עד הסוף" נעלם).
- Make 6589166 מודול 5: הכותרת החדשה, lastEdit 2026-12-16T10:15:33Z, התרחיש פעיל, 4 מודולים ופילטר ללא שינוי. הערה: ה-SmartDict של ה-workbench
  מחזיר עותק בכל גישה - חובה json.loads(json.dumps(...)) לפני שינוי; PATCH בלי השדה scheduling (עם 'immediately' מתקבל 400).
- הוראות הסיכום היומי (trig_01UqEFmoo9GUMag2bN8HRi9f): שורה (יא), הורדת quiz_line.py, GET Quiz!A1:B2 -> quiz.json.
