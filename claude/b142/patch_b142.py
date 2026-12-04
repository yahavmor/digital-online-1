#!/usr/bin/env python3
# ב142 (04.12, יהב אישר 14:33 בצ'אט הראשי "מאשר קדימה"): בדף הלידים לשלוח Lead גם לפיקסל NLP - Digital Online (1651086743466533)
# לכל קוד marketer, לא רק ל-amir (ב124). שום שינוי אחר בדף. שימוש: python3 patch_b142.py <path to landing_option2.html>
# הגנת hash: נעצר אם הקובץ אינו הגרסה שנבדקה (main 25.11-04.12, 497eb85dd200e25d).
import sys, hashlib, pathlib
LP = pathlib.Path(sys.argv[1]); sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()[:16]
if sha(LP) != "497eb85dd200e25d": sys.exit(f"STOP: {LP} hash {sha(LP)} != 497eb85dd200e25d")
s = LP.read_text(encoding="utf-8")
old = "  try { if(typeof fbq==='function' && mkCode==='amir'){ fbq('init','1651086743466533'); fbq('trackSingle','1651086743466533','Lead'); } } catch(e) {}\n"
new = ("  /* ב142 (04.12): Lead גם לפיקסל NLP - Digital Online לכל קוד משווק, לא רק amir (ב124) - קמפייני הלידים של המשווקים (מ73) מתמטבים עליו. פעם אחת לכל שליחה. */\n"
       "  try { if(typeof fbq==='function' && mkCode){ fbq('init','1651086743466533'); fbq('trackSingle','1651086743466533','Lead'); } } catch(e) {}\n")
assert s.count(old) == 1, "anchor line not found exactly once"
LP.write_text(s.replace(old, new), encoding="utf-8"); print("patched", LP, "->", sha(LP))
