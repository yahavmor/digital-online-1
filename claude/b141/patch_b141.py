#!/usr/bin/env python3
# ב141 - הכנה בלבד, לא הופעל על main. מריצים רק אחרי "מאשר ב141" של יהב, עם הפיקסלים ומספרי ה-lm_supplier של המשווקים החדשים.
# שימוש: python3 patch_b141.py <repo_root> <new_marketers.json> [nlp_lead_codes]
#   nlp_lead_codes (אופציונלי): קודים, מופרדים בפסיק, שגם שולחים Lead לפיקסל NLP - Digital Online של בן (ברירת מחדל: amir,rami,yahel,yehudit,yosef,shahar,shira).
#   new_marketers.json: {"yahel": {"lm_supplier": 0, "fb_pixel": "..."}, "yehudit": {...}, "yosef": {...}, "shahar": {...}, "shira": {...}}
#   (lm_supplier 0 = אין ספק בליד מנג'ר - הדף ישאיר את ספק ברירת המחדל של yahav; fb_pixel ריק = הפיקסל של yahav).
# מה הטלאי עושה:
#   1. marketers/marketers.json - מוסיף את הקודים החדשים (רק קודים שלא קיימים; הקיימים לא משתנים).
#   2. landing-pages/landing_option2.html - הכינויים gal->galba, karlin->karlen חלים גם על marketer= (היום רק על aff=).
#   3. shared/pixels.js - הפיקסל נבחר לפי marketer=, ואם אין - לפי aff= (עם אותם כינויים). היום aff= לא משפיע על הפיקסל.
#   4. claude/b119/agg.js (ואותו קוד במודול 9 של 8745278) - MK מזהה גם rami, yahel, yehudit, yosef, shahar, shira (ושמותיהם בעברית בגיליון ההוצאה).
#   5. landing_option2.html - אירוע Lead לפיקסל NLP (1651086743466533) לא רק ל-amir (ב124) אלא לכל הקודים ב-nlp_lead_codes, כי קמפייני הלידים של מ73 מתמטבים על NLP - Digital Online.
# הגנת hash: הטלאי נעצר אם הקבצים החיים לא זהים לגרסה שנבדקה (ב124/ב123).
import sys, json, hashlib, re, pathlib
root = pathlib.Path(sys.argv[1]); newmk = json.load(open(sys.argv[2], encoding="utf-8"))
NLP_CODES = [c.strip().lower() for c in (sys.argv[3] if len(sys.argv) > 3 else "amir,rami,yahel,yehudit,yosef,shahar,shira").split(",") if c.strip()]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()[:16]
LP = root/"landing-pages/landing_option2.html"; PX = root/"shared/pixels.js"; MJ = root/"marketers/marketers.json"; AGG = root/"claude/b119/agg.js"
EXPECT = {LP: "497eb85dd200e25d", PX: "45c65b0a37ddd386", MJ: "59566538d950eea9"}
for p, h in EXPECT.items():
    if sha(p) != h: sys.exit(f"STOP: {p} hash {sha(p)} != expected {h} (the live file changed since the check; re-check before patching)")
# 1. marketers.json
mk = json.load(open(MJ, encoding="utf-8")); added = []
for k, v in newmk.items():
    if k in mk: continue
    if not v.get("fb_pixel") and not v.get("lm_supplier"): continue
    mk[k] = {"lm_supplier": int(v.get("lm_supplier") or mk["yahav"]["lm_supplier"]), "fb_pixel": str(v.get("fb_pixel") or mk["yahav"]["fb_pixel"])}; added.append(k)
MJ.write_text(json.dumps(mk, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
# 2. landing_option2: aliases also for marketer=
s = LP.read_text(encoding="utf-8")
old = "  if (!p.marketer && affQ) p.marketer = AFFMAP[affQ] || affQ;\n"
new = old + "  /* ב141: אותם כינויים גם כשהקישור משתמש ב-marketer= (marketer=karlin -> karlen, marketer=gal -> galba) */\n  if (p.marketer && AFFMAP[String(p.marketer).toLowerCase()]) p.marketer = AFFMAP[String(p.marketer).toLowerCase()];\n"
assert s.count(old) == 1; LP.write_text(s.replace(old, new), encoding="utf-8")
# 3. pixels.js: marketer= or aff= (with aliases)
s = PX.read_text(encoding="utf-8")
old = "  const marketer = p.get('marketer') || '';\n"
new = ("  /* ב141: הפיקסל לפי marketer=, ואם אין - לפי aff= (קישורי המשפך הנמכר). gal/karlin הם galba/karlen ב-marketers.json */\n"
       "  const ALIAS = {gal: 'galba', karlin: 'karlen'};\n"
       "  let marketer = (p.get('marketer') || p.get('aff') || '').toLowerCase().replace(/[^a-z0-9_-]/g, '');\n"
       "  marketer = ALIAS[marketer] || marketer;\n")
assert s.count(old) == 1; PX.write_text(s.replace(old, new), encoding="utf-8")
# 5. landing_option2: Lead to NLP pixel for all מ73 codes (not only amir)
s = LP.read_text(encoding="utf-8")
old = "  try { if(typeof fbq==='function' && mkCode==='amir'){ fbq('init','1651086743466533'); fbq('trackSingle','1651086743466533','Lead'); } } catch(e) {}\n"
new = ("  /* ב141: Lead לפיקסל NLP - Digital Online לכל המשווקים שקמפיין הלידים שלהם מתמטב עליו (מ73), לא רק amir */\n"
       "  var NLP_LEAD = " + json.dumps(NLP_CODES) + ";\n"
       "  try { if(typeof fbq==='function' && NLP_LEAD.indexOf(mkCode)>=0){ fbq('init','1651086743466533'); fbq('trackSingle','1651086743466533','Lead'); } } catch(e) {}\n")
assert s.count(old) == 1; LP.write_text(s.replace(old, new), encoding="utf-8")
# 4. agg.js MK
s = AGG.read_text(encoding="utf-8")
old = 'if (m === "karlen" || m === "karlin" || m === "קרלין") return "karlen"; /* ב123 */ return "other"; };'
new = ('if (m === "karlen" || m === "karlin" || m === "קרלין") return "karlen"; /* ב123 */\n'
       '  /* ב141: המשווקים של מ73 */ if (m === "rami" || m === "רמי") return "rami"; if (m === "yahel" || m === "יהל") return "yahel";\n'
       '  if (m === "yehudit" || m === "יהודית") return "yehudit"; if (m === "yosef" || m === "יוסף") return "yosef";\n'
       '  if (m === "shahar" || m === "shacharca" || m === "שחר") return "shahar"; if (m === "shira" || m === "שירה") return "shira"; return "other"; };')
assert s.count(old) == 1; AGG.write_text(s.replace(old, new), encoding="utf-8")
print("patched. marketers added:", added, "| now:", {p.name: sha(p) for p in (LP, PX, MJ, AGG)})
