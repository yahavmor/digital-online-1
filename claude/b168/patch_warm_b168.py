# ב168: דף החימום מזהה ליד שהגיע מהמייל (?lid=... מהקישור האישי) - שואל את Make לפרטי הליד לפי ה-lid ושומר אותם מקומית,
# כך שהצפייה, בקשת השיחה והשאלון נרשמים על אותו ליד. מוחל על הגרסה של ב167. שימוש: python3 patch_warm_b168.py <מקור> <פלט>
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:70], s.count(old))
    s = s.replace(old, new)
rep("var TRACK_HOOK = 'https://hook.eu1.make.com/4l5p9w6f2mwbk4zhdvovv1nmlha88w6q';",
    "var TRACK_HOOK = 'https://hook.eu1.make.com/4l5p9w6f2mwbk4zhdvovv1nmlha88w6q';\n"
    "var RESOLVE_HOOK = 'https://hook.eu1.make.com/9x64jvj7qv3zl6qqy3qapk83kwoazh5y';   /* ב168: lid מהקישור במייל -> פרטי הליד (תרחיש 9306393) */")
rep("saveLead();\nvar mkCode = (function(){",
    "saveLead();\n"
    "/* ב168: מי שהגיע מהמייל \"המדריך שביקשת\" במכשיר אחר - אין פרטים מקומיים, רק lid בכתובת. משלימים מ-Make לפי ה-lid (מזהה אקראי, בלי פרטים אישיים בכתובת). */\n"
    "(function resolveFromMail(){\n"
    "  var k = (qs.get('lid') || '').replace(/[^a-f0-9]/g, '').slice(0, 24);\n"
    "  if (lead.phone || k.length !== 24) return;\n"
    "  try {\n"
    "    fetch(RESOLVE_HOOK, { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({ lid: k }) })\n"
    "      .then(function(r){ return r.json(); })\n"
    "      .then(function(j){ if (!j || !j.ok || !j.phone) return;\n"
    "        lead.phone = j.phone; lead.name = j.name || ''; lead.email = j.email || ''; if (!lead.marketer) lead.marketer = j.marketer || ''; lead.src = lead.src || 'guide_mail';\n"
    "        saveLead(); track('mail_resolved'); syncLead('mail_open'); })\n"
    "      .catch(function(){});\n"
    "  } catch(e) {}\n"
    "})();\n"
    "var mkCode = (function(){")
rep("   ב167 (20.12): מדידה לכל סרטון - 3/10/30 שניות (video_s3/s10/s30 לגיליון, vt_N ברשומת המאגר) + תיוג גרסת סרטונים (vver) בכל אירוע ורשומה. */",
    "   ב167 (20.12): מדידה לכל סרטון - 3/10/30 שניות (video_s3/s10/s30 לגיליון, vt_N ברשומת המאגר) + תיוג גרסת סרטונים (vver) בכל אירוע ורשומה.\n"
    "   ב168 (20.12): כניסה מהמייל \"המדריך שביקשת\" (?lid=) - השלמת פרטי הליד מ-Make לפי ה-lid, כדי שההמשך יירשם על אותו ליד. */")
open(dst, 'w', encoding='utf-8').write(s)
print("ok", len(s))
