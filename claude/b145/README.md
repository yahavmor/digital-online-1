# ב145 - "משווק: t" בהתראת רכישה (06.12 21:42, a5s2, תנועה של בן)

**מצב (07.12 13:15): ממצאים דווחו בלוח, בלי תיקון.** התיקון הוא בתרחישים האסורים לבנייה (7827398, 7827404) - יהב מדביק בממשק.

## מה נבדק (בלי לפתוח את 7827398/7827404)
- **הביקור בגיליון Events** (sid אחד, 21:41-21:42, a5s2, exp=a5s_v2, utm_campaign=lenatzeach_w40, utm_content=one_v1): בכתובת אין `aff` ואין פרמטר אחר שערכו "t". באירועי הדף (view, form_open, form_submit, checkout_details, checkout_pay_redirect) השדה x מכיל רק `form=…;cons=1;cl=…` - **אין `int=1`**, כלומר הדף לא סימן את הביקור כפנימי ולא היה אמור לשלוח `test=1` להוק הסליקה.
- **שורת הרכישה** (purchase, cardcom_webhook, 297): `x=aff=t`. גם **רשומת האפסייל** (upsell_purchase 21:44, 97 ₪) עם `aff=t`, ולכן upsell_line סופר אותה כ"עם משווק".
- **CAPI_log**: 200 בשתי הערכות ב-21:42:56 - כלומר מסנן הבדיקות של ב88 (שקורא את החלק השישי) לא זיהה דגל בדיקה.
- **7841387** (דף הנחיתה הישן של קארדקום, מותר): לא קשור - אין בו "משווק".
- **executions_get-detail של 7827404** מחזיר רק SUCCESS (כמו ב-ב121), ו-search-io-data דורש Pro.

## המקור
לפי התיעוד של ב88 (`claude/b88/MAKE_testflag.md`): ReturnValue = `variant|sid|utm_source|utm_campaign|aff|<t אם test=1>`, ומודול 50 של 7827404 קורא `get(split(ReturnValue; "|"); 5)` (הנוסחה של ב121).

**`split` של Make מוחק חלקים ריקים.** אומת בתרחיש זמני (bld_b145_rv_test, 9028701 + hook 4248991, נמחקו):

| ReturnValue | length(split) | חלק 5 |
|---|---|---|
| `a5s2|sid1|facebook|lenatzeach_w40||` | 4 | ריק |
| `a5s2|sid1|facebook|lenatzeach_w40||t` | **5** | **t** |
| `a5s2|sid1|facebook|lenatzeach_w40|yehudit|t` | 6 | yehudit |

כלומר כשאין משווק, כל ערך לא ריק שבא אחריו (לפי המבנה - דגל הבדיקה) זז למקום החמישי ונקרא כקוד משווק. מה בדיוק היה בחלק השישי ברכישה של 21:42 אפשר לראות רק בהיסטוריית ההרצה של 7827398 (19:42Z) - יהב.

## תיקון מוצע (7827404 מודול 50 בלבד; נבדק 8/8 בתרחיש זמני bld_b145_rv_test2, 9030352 + hook 4249427, נמחקו)
לפני ה-split להחליף כל חלק ריק ב-`~`, כך שהמיקומים נשמרים (רווח לא עובד - Make מוחק גם חלקים של רווחים בלבד):

```
aff:
{{substring(replace(replace(lower(trim(decodeURL(ifempty(get(split(replace(2.data.ReturnValue; "/\|(?=\||$)/g"; "|~"); "|"); 5); emptystring)))); "/^aff[=_]?(?=[a-z0-9])/"; emptystring); "/[^a-z0-9_-]/g"; emptystring); 0; 32)}}

החלק השישי (מסנני ה-t של ב88), באותה דרך:
{{replace(ifempty(get(split(replace(2.data.ReturnValue; "/\|(?=\||$)/g"; "|~"); "|"); 6); emptystring); "~"; emptystring)}}
```

תוצאות: `…||t` -> aff ריק, דגל t; `…||` -> ריק, ריק; `…|yehudit|` -> yehudit; `…|yehudit|t` -> yehudit, t; `a5s2|sid1||lenatzeach_w40|aff=rami|` -> rami; `…|affyehudit|` -> yehudit; `…|AFF%3DGal|t` -> gal, t; `a5s2|sid1|||` -> ריק.

**תצוגה:** בשורת "משווק" במייל ההתראה `{{ifempty(<aff>; "בן")}}` - בלי לשנות את aff עצמו (העמלה והגיליון נשארים על ריק).

**אחרי התיקון, באישור:** לתקן את שורת הרכישה של 06.12 בגיליון (x: `aff=t` -> ריק) ואת רשומת האפסייל.
