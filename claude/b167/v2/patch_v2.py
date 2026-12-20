# ב167 (עדכון בן 20.12 12:17): הסט החדש של ע48 (v2) רק ללידים של רמי (marketer=rami); קרלין, רחל ושאר הקודים נשארים על הסט הקיים (v1).
# במקום חצי-חצי. התיוג vver נשלח בשני הסטים (ב167). ?vver=v1/v2 מכריח גרסה לבדיקות; דף הבדיקה (__TESTPAGE) מציג v2 כברירת מחדל.
# מוחל על הגרסה של ב168 (שכוללת את ב167). שימוש: python3 patch_v2.py <מקור> <פלט>
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:70], s.count(old))
    s = s.replace(old, new)
rep("""var VIDEOS = {
  1: {type:'mp4', src:'w38_1_v1_720p.mp4', poster:'w38_1_v1_poster.jpg', vtt:'', dur:102, vert:1},
  2: {type:'mp4', src:'w38_2_v1_720p.mp4', poster:'w38_2_v1_poster.jpg', vtt:'', dur:122, vert:1},
  3: {type:'mp4', src:'w38_3_v1_720p.mp4', poster:'w38_3_v1_poster.jpg', vtt:'', dur:65, vert:1},
  4: {type:'mp4', src:'w38_4_v11_720p.mp4', poster:'w38_4_v11_poster.jpg', vtt:'', dur:75, vert:1}
};""",
"""var VIDEO_SETS = {
  v1: {   /* הסט הקיים (ע38) */
    1: {type:'mp4', src:'w38_1_v1_720p.mp4', poster:'w38_1_v1_poster.jpg', vtt:'', dur:102, vert:1},
    2: {type:'mp4', src:'w38_2_v1_720p.mp4', poster:'w38_2_v1_poster.jpg', vtt:'', dur:122, vert:1},
    3: {type:'mp4', src:'w38_3_v1_720p.mp4', poster:'w38_3_v1_poster.jpg', vtt:'', dur:65, vert:1},
    4: {type:'mp4', src:'w38_4_v11_720p.mp4', poster:'w38_4_v11_poster.jpg', vtt:'', dur:75, vert:1}
  },
  v2: {   /* הסט החדש לפי ההנחיות של בן (ע48, 20.12; סרטון 2 = גרסה 4) - כרגע רק ללידים של רמי */
    1: {type:'mp4', src:'w38_1_v2_720p.mp4', poster:'w38_1_v2_poster.jpg', vtt:'', dur:87, vert:1},
    2: {type:'mp4', src:'w38_2_v2_720p.mp4', poster:'w38_2_v2_poster.jpg', vtt:'', dur:90, vert:1},
    3: {type:'mp4', src:'w38_3_v2_720p.mp4', poster:'w38_3_v2_poster.jpg', vtt:'', dur:67, vert:1},
    4: {type:'mp4', src:'w38_4_v2_720p.mp4', poster:'w38_4_v2_poster.jpg', vtt:'', dur:74, vert:1}
  }
};
var VIDEOS = VIDEO_SETS.v1;   /* נקבע סופית אחרי זיהוי המשווק (למטה) */""")
rep("""/* ב167: מדידה לכל סרטון - שניות צפייה (3/10/30) ותיוג גרסת הסרטונים. כשיעלו הגרסאות החדשות: VIDEO_VER לפי החלוקה (חצי-חצי), וה-src ב-VIDEOS לפי הגרסה. */
var VIDEO_VER = 'v1';             /* גרסת הסרטונים שמוצגת (v1 = הסרטונים הנוכחיים). נשלח בכל אירוע ובכל רשומה במאגר */""",
"""/* ב167: מדידה לכל סרטון - שניות צפייה (3/10/30) ותיוג גרסת הסרטונים (vver) בכל אירוע ורשומה, בשני הסטים. */
var VIDEO_VER = 'v1';             /* גרסת הסרטונים שמוצגת. נקבע לפי המשווק אחרי mkCode (למטה) */
var V2_MARKETERS = ['rami'];      /* החלטת בן 20.12: הסט החדש (v2) רק ללידים של רמי; כל שאר הקודים על v1. להוסיף קוד = להרחיב את v2 */""")
rep("""  return (lead.marketer || '').toLowerCase();
})();
""",
"""  return (lead.marketer || '').toLowerCase();
})();
/* ב167 (החלטת בן 20.12 12:17): איזה סט מוצג - v2 רק למשווקים ב-V2_MARKETERS (רמי); ?vver=v1/v2 מכריח (לבדיקות); דף הבדיקה מציג v2. ההשוואה בלשונית הסרטונים כיוונית בלבד (קהלים ומודעות שונים). */
(function(){
  var f = (qs.get('vver') || '').toLowerCase();
  if (VIDEO_SETS[f]) VIDEO_VER = f;
  else if (V2_MARKETERS.indexOf(mkCode) >= 0 || window.__TESTPAGE) VIDEO_VER = 'v2';
  VIDEOS = VIDEO_SETS[VIDEO_VER] || VIDEO_SETS.v1;
})();
""")
rep("""   ב168 (20.12): כניסה מהמייל "המדריך שביקשת" (?lid=) - השלמת פרטי הליד מ-Make לפי ה-lid, כדי שההמשך יירשם על אותו ליד. */""",
"""   ב168 (20.12): כניסה מהמייל "המדריך שביקשת" (?lid=) - השלמת פרטי הליד מ-Make לפי ה-lid, כדי שההמשך יירשם על אותו ליד.
   ב167 (עדכון 20.12 12:17): שני סטים של סרטונים - v2 (ע48, לפי ההנחיות של בן) רק ללידים של רמי, v1 לכל השאר. */""")
open(dst, 'w', encoding='utf-8').write(s); print('ok', len(s))
