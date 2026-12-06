#!/usr/bin/env python3
# ב143 (06.12): ניסוי חצי-חצי בדף הלידים (landing_option2.html) - אחרי שליחת הטופס: 'funnel6' = פאנל 6 כמו היום,
# 'video' = דף הסרטון + בקשת שיחה (landing_option2_call.html). הגרסה נשלחת לקליטה (148094, שדה variant) ולהתראה,
# ובגרסת video הפרטים עוברים ב-sessionStorage ולא בכתובת. בדיקה/כפייה: ?lp2v=video או ?lp2v=funnel6.
# שימוש: python3 patch_b143.py <path to landing_option2.html>
# הגנת hash: נעצר אם הקובץ אינו אחת הגרסאות שנבדקו: main (497eb85dd200e25d), main+ב142 (ae008147ad852960) או main+ב142+ב141 (82a016414010a0e0, החי מ-06.12 14:00).
import sys, hashlib, pathlib
LP = pathlib.Path(sys.argv[1]); sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()[:16]
KNOWN = {"497eb85dd200e25d": "main 25.11-06.12", "ae008147ad852960": "main + ב142", "82a016414010a0e0": "main + ב142 + ב141 (חי 06.12 14:00-15:15)"}  # נפרס 06.12 15:15 -> 48f124f41f11eb9f; אחרי עדכון marketers.json (ב141, 15:50) הדף החי הוא 91b307ea084bd756 (כבר כולל את הטלאי)
h = sha(LP)
if h not in KNOWN: sys.exit(f"STOP: {LP} hash {h} not in {sorted(KNOWN)}")
s = LP.read_text(encoding="utf-8")

def rep(old, new):
    global s
    assert s.count(old) == 1, "anchor not found exactly once: " + old[:70]
    s = s.replace(old, new)

# 1. הגרסה נקבעת פעם אחת לכל שליחה (אחרי זיהוי המשווק), נשמרת ב-sessionStorage כדי שרענון לא יחליף אותה
rep("  var mkCode = (p.marketer || '').toLowerCase();\n",
    "  var mkCode = (p.marketer || '').toLowerCase();\n"
    "  /* ב143 (06.12): ניסוי חצי-חצי אחרי הטופס - 'funnel6' (פאנל 6, כמו היום) מול 'video' (דף הסרטון + בקשת שיחה).\n"
    "     ?lp2v=video / ?lp2v=funnel6 כופה גרסה (בדיקות, SMS). הגרסה נשמרת ב-sessionStorage כדי שרענון לא יחליף אותה. */\n"
    "  var lp2Variant = (function(){\n"
    "    var f = ((new URLSearchParams(location.search).get('lp2v')) || '').toLowerCase();\n"
    "    if (f === 'video' || f === 'funnel6') return f;\n"
    "    try { var sv = sessionStorage.getItem('lp2_variant'); if (sv === 'video' || sv === 'funnel6') return sv; } catch(e) {}\n"
    "    var v = Math.random() < 0.5 ? 'video' : 'funnel6';\n"
    "    try { sessionStorage.setItem('lp2_variant', v); } catch(e) {}\n"
    "    return v;\n"
    "  })();\n")

# 2. הגרסה נשלחת להתראה (8737914) ולקליטה (6589166 -> 148094.variant)
rep("        marketer: mkCode,\n        supplier: resolvedSupplier,\n",
    "        marketer: mkCode,\n        variant: lp2Variant,\n        supplier: resolvedSupplier,\n")
rep("stage: 1, stage_label: 'landing', page: 'landing_option2', marketer: mkCode}),",
    "stage: 1, stage_label: 'landing', page: 'landing_option2', marketer: mkCode, variant: lp2Variant}),")

# 3. ההפניה: גרסת video -> דף הסרטון, הפרטים ב-sessionStorage (לא בכתובת); גרסת funnel6 -> בדיוק כמו היום
rep("  var sep2 = location.search ? '&' : '?';\n",
    "  var sep2 = location.search ? '&' : '?';\n"
    "  if (lp2Variant === 'video') {\n"
    "    /* ב143: הפרטים לדף הסרטון עוברים ב-sessionStorage בלבד - הכתובת נשארת בלי טלפון ומייל */\n"
    "    try { sessionStorage.setItem('lp2_lead', JSON.stringify({name: name, phone: phone, email: email, marketer: mkCode, variant: 'video', src: p.src || '', ts: Date.now()})); } catch(e) {}\n"
    "    window.location.href = 'landing_option2_call.html' + location.search;\n"
    "    return;\n"
    "  }\n")

LP.write_text(s, encoding="utf-8"); print("patched", LP, f"({KNOWN[h]})", "->", sha(LP))
