#!/usr/bin/env python3
# ב141 - גרסת הפריסה (06.12, "מאשר ב141" של יהב בצ'אט הבנייה). מותאם למצב אחרי ב142 (Lead ל-NLP לכל קוד כבר באוויר - צעד 5 של patch_b141 ירד).
# שימוש: python3 patch_b141b.py <repo_root> [new_marketers.json]
#   new_marketers.json (אופציונלי): {"yahel": {"lm_supplier": 0, "fb_pixel": "..."}, ...} - נוסף רק כשיש פיקסל או ספק; בלי קובץ - marketers.json לא משתנה.
# מה הטלאי עושה:
#   1. marketers/marketers.json - קודים חדשים (רק אם ניתן קובץ ורק קודים שלא קיימים).
#   2. landing-pages/landing_option2.html - הכינויים gal->galba, karlin->karlen חלים גם על marketer= (היום רק על aff=).
#   3. shared/pixels.js - הפיקסל לפי marketer=, ואם אין - לפי aff= (עם אותם כינויים). היום aff= לא משפיע על הפיקסל.
#   4. claude/b141/agg.js (הקוד של מודול 9 ב-8745278, מועתק מ-Make) - MK מזהה גם rami, yahel, yehudit, yosef, shahar, shira (וגם בעברית).
#   6. dashboard.html (דשבורד הלידים של בן) - כרטיסים לרמי, יהל, יהודית, יוסף, שחר, שירה.
# הגנת hash על הקבצים החיים (main 06.12 אחרי ב142).
import sys, json, hashlib, pathlib
root = pathlib.Path(sys.argv[1]); newmk = json.load(open(sys.argv[2], encoding="utf-8")) if len(sys.argv) > 2 else {}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()[:16]
LP = root/"landing-pages/landing_option2.html"; PX = root/"shared/pixels.js"; MJ = root/"marketers/marketers.json"; AGG = pathlib.Path(__file__).parent/"agg.js"  # הקוד של מודול 9 ב-8745278 כפי שהוא ב-Make (כולל ב123), לא העותק הישן ב-claude/b119; DASH = root/"dashboard.html"
EXPECT = {LP: "ae008147ad852960", PX: "45c65b0a37ddd386", MJ: "59566538d950eea9", DASH: "f910d71685026b3c"}
for p, h in EXPECT.items():
    if sha(p) != h: sys.exit(f"STOP: {p} hash {sha(p)} != expected {h} (the live file changed since the check; re-check before patching)")
def rep(p, old, new):
    s = p.read_text(encoding="utf-8"); assert s.count(old) == 1, ("anchor not found exactly once", p.name, old[:60]); p.write_text(s.replace(old, new), encoding="utf-8")
# 1. marketers.json
mk = json.load(open(MJ, encoding="utf-8")); added = []
for k, v in newmk.items():
    if k in mk or (not v.get("fb_pixel") and not v.get("lm_supplier")): continue
    mk[k] = {"lm_supplier": int(v.get("lm_supplier") or mk["yahav"]["lm_supplier"]), "fb_pixel": str(v.get("fb_pixel") or mk["yahav"]["fb_pixel"])}; added.append(k)
if added: MJ.write_text(json.dumps(mk, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
# 2. landing_option2: aliases also for marketer=
rep(LP, "  if (!p.marketer && affQ) p.marketer = AFFMAP[affQ] || affQ;\n",
    "  if (!p.marketer && affQ) p.marketer = AFFMAP[affQ] || affQ;\n"
    "  /* ב141: אותם כינויים גם כשהקישור משתמש ב-marketer= (marketer=karlin -> karlen, marketer=gal -> galba) */\n"
    "  if (p.marketer && AFFMAP[String(p.marketer).toLowerCase()]) p.marketer = AFFMAP[String(p.marketer).toLowerCase()];\n")
# 3. pixels.js: marketer= or aff= (with aliases)
rep(PX, "  const marketer = p.get('marketer') || '';\n",
    "  /* ב141: הפיקסל לפי marketer=, ואם אין - לפי aff= (קישורי המשפך הנמכר). gal/karlin הם galba/karlen ב-marketers.json */\n"
    "  const ALIAS = {gal: 'galba', karlin: 'karlen'};\n"
    "  let marketer = (p.get('marketer') || p.get('aff') || '').toLowerCase().replace(/[^a-z0-9_-]/g, '');\n"
    "  marketer = ALIAS[marketer] || marketer;\n")
# 4. agg.js MK (בפריסה 06.12 הקובץ claude/b141/agg.js כבר כולל את השינוי; הצעד רץ רק אם העוגן הישן קיים)
if 'ב141: המשווקים של מ73' not in AGG.read_text(encoding="utf-8"): rep(AGG, 'if (m === "karlen" || m === "karlin" || m === "קרלין") return "karlen"; /* ב123 */ return "other"; };',
    'if (m === "karlen" || m === "karlin" || m === "קרלין") return "karlen"; /* ב123 */\n'
    '  /* ב141: המשווקים של מ73 */ if (m === "rami" || m === "רמי") return "rami"; if (m === "yahel" || m === "יהל") return "yahel";\n'
    '  if (m === "yehudit" || m === "יהודית") return "yehudit"; if (m === "yosef" || m === "יוסף") return "yosef";\n'
    '  if (m === "shahar" || m === "shacharca" || m === "שחר") return "shahar"; if (m === "shira" || m === "שירה") return "shira"; return "other"; };')
# 6. dashboard.html cards
rep(DASH, 'var MK=[["rachel","רחל"],["amir","אמיר"],["gal","גל"],["karlen","קרלין"]]; /* ב123: קרלין */',
    'var MK=[["rachel","רחל"],["amir","אמיר"],["gal","גל"],["karlen","קרלין"],["rami","רמי"],["yahel","יהל"],["yehudit","יהודית"],["yosef","יוסף"],["shahar","שחר"],["shira","שירה"]]; /* ב123: קרלין; ב141: משווקי מ73 */')
print("patched. marketers added:", added, "| now:", {p.name: sha(p) for p in (LP, PX, MJ, AGG, DASH)})
# תוצאה בפריסה 06.12 (main 5ce81bf8): landing_option2.html 82a016414010a0e0, pixels.js 6d843816dbeb0d5b, dashboard.html 50b865f1bcd142aa; marketers.json לא שונה (אין עדיין פיקסלים/ספקים למשווקים החדשים).
