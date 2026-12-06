#!/usr/bin/env python3
# ב143: סיכום הניסוי לפי גרסה (video / funnel6) ומשווק, מתוך ייצוא רשומות מאגר 148094 (JSON: רשימה של רשומות,
# כל רשומה {"key":..., "data": {...}} או ישירות {...} עם phone/stage/variant/marketer/first_seen).
# פלט: לידים (שלב 1), הגיעו לדף הסרטון (שלב 2 call_video), צפו בסרטון הראשון של פאנל 6 (שלב 2 video_1),
# וואטסאפ (שלב 7), בקשות שיחה (שלב 8). בלי טלפונים ובלי שמות. שימוש: python3 -I report_b143.py <records.json> [YYYY-MM-DD מתאריך]
import json, sys, collections
recs = json.load(open(sys.argv[1], encoding="utf-8"))
since = sys.argv[2] if len(sys.argv) > 2 else "2026-12-06"
norm = lambda p: "".join(ch for ch in str(p or "") if ch.isdigit())[-9:]
rows = [r.get("data", r) for r in recs]
leads = {}   # phone -> (variant, marketer, day)
for d in rows:
    if str(d.get("stage")) == "1" and "בדיקה" not in str(d.get("name", "")):
        day = str(d.get("first_seen", ""))[:10]
        if day >= since and norm(d.get("phone")):
            leads[norm(d["phone"])] = (d.get("variant") or "לא מתויג", (d.get("marketer") or "ללא").lower(), day)
stages = collections.defaultdict(set)   # label -> phones
for d in rows:
    ph = norm(d.get("phone")); st = str(d.get("stage")); lb = d.get("stage_label") or ""
    if ph in leads and st in ("2", "7", "8"): stages[lb or st].add(ph)
G = collections.defaultdict(lambda: collections.Counter())
for ph, (v, mk, day) in leads.items():
    g = G[(v, mk)]; g["לידים"] += 1
    if ph in stages["call_video"]: g["הגיעו לדף הסרטון"] += 1
    if ph in stages["video_1"]: g["סרטון 1 (פאנל 6)"] += 1
    if ph in stages["whatsapp_join"]: g["וואטסאפ"] += 1
    if ph in stages["call_request"]: g["בקשות שיחה"] += 1
cols = ["לידים", "הגיעו לדף הסרטון", "סרטון 1 (פאנל 6)", "וואטסאפ", "בקשות שיחה"]
print("גרסה\tמשווק\t" + "\t".join(cols))
for (v, mk) in sorted(G): print(v + "\t" + mk + "\t" + "\t".join(str(G[(v, mk)][c]) for c in cols))
tot = collections.defaultdict(collections.Counter)
for (v, mk), g in G.items(): tot[v].update(g)
print("\nסה\"כ לפי גרסה:")
for v in sorted(tot):
    t = tot[v]; n = t["לידים"] or 1
    print(f"{v}: לידים {t['לידים']}, בקשות שיחה {t['בקשות שיחה']} ({t['בקשות שיחה']/n*100:.1f}%), וואטסאפ {t['וואטסאפ']} ({t['וואטסאפ']/n*100:.1f}%)")
