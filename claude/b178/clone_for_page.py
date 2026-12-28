#!/usr/bin/env python3
"""ב178 (28.12): מכין בלופרינט לתרחיש 'לידים מטופסי פייסבוק' לדף של משווק, מתוך הבלופרינט של 9442722 (הדף של גל).
שימוש: python3 clone_for_page.py <blueprint_9442722.json> <page_id> <code> "<page_name>" [<form_id:code,...>] > out.json
- מחליף את מזהה הדף, הקוד (pages), שם הדף והתוויות "(גל)" → "(<שם>)"; מעדכן את קוד מודול 2 מ-fb_lead_code.js (כולל forms/consent_forms);
- מוסיף custom_disclaimer_responses לשדות הטריגר אם חסר; מאפס את ההוק (__IMTHOOK__) - ההוק נוצר ב-Make על הדף של המשווק (חיבור 14344273 של בן, אחרי שהמשווק שיתף את הדף עם העסק של בן בהרשאת לידים).
- הפלט הוא בלופרינט ל-scenario_create (כבוי). ההפעלה - אחרי ליד בדיקה ו'מאשר' של יהב.
"""
import json, sys, os
src, page_id, code, page_name = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
forms = sys.argv[5] if len(sys.argv) > 5 else ""
journey = sys.argv[6] if len(sys.argv) > 6 else "0"   # "0" = לקוח עם דף משלו: בלי מייל ובלי SMS (בן 28.12); "1" = מסע מלא
bp = json.load(open(src, encoding="utf-8"))
bp = bp.get("response", {}).get("blueprint", bp.get("blueprint", bp))
here = os.path.dirname(os.path.abspath(__file__))
js = open(os.path.join(here, "fb_lead_code.js"), encoding="utf-8").read()
OLD_PAGE, OLD_CODE, OLD_NAME = "809936088879584", "galba", "הכנסה בעידן הדיגיטלי (גל)"
def walk(flow):
    for m in flow:
        if m["module"] == "facebook-lead-ads:NewLeadMultiple":
            m["parameters"]["__IMTHOOK__"] = None
            if "custom_disclaimer_responses" not in m["parameters"]["fields"]:
                m["parameters"]["fields"].append("custom_disclaimer_responses")
            m["metadata"]["designer"]["name"] = f"ליד חדש מטופס פייסבוק - הדף של {page_name} ({page_id})"
        if m["module"] == "code:ExecuteCode":
            m["mapper"]["codeEditorJavascript"] = js
            names = {i["name"] for i in m["mapper"]["input"]}
            for i in m["mapper"]["input"]:
                if i["name"] == "page_id": i["value"] = "{{ifempty(8.pageId; \"%s\")}}" % page_id
                if i["name"] == "page_name": i["value"] = page_name
                if i["name"] == "pages": i["value"] = f"{page_id}:{code}"
            for extra, val in (("forms", forms), ("consent_forms", ""), ("form_id", "{{8.formId}}"), ("journey", journey)):   # journey=0: לקוח עם דף משלו - בלי מייל ובלי SMS (בן 28.12)
                if extra not in names: m["mapper"]["input"].append({"name": extra, "value": val})
            m["metadata"]["designer"]["name"] = f"פענוח הליד, זיהוי המשווק לפי הדף ({page_name} → {code}) או הטופס, הסכמה לפי תיבת ה-disclaimer, ספק ליד מנג'ר (ב171) - claude/b178/fb_lead_code.js"
        for key in ("mapper", "metadata"):
            if key in m:
                s = json.dumps(m[key], ensure_ascii=False).replace("(גל)", f"({page_name})").replace("הדף של גל", f"הדף של {page_name}")
                m[key] = json.loads(s)
        for r in m.get("routes", []): walk(r["flow"])
walk(bp["flow"])
bp["name"] = f"ב178 - לידים מטופסי פייסבוק: הדף של {page_name} ({page_id}) אל מסע הליד + ליד מנג'ר (כבוי - מחכה לליד בדיקה ולמאשר)"
s = json.dumps(bp, ensure_ascii=False)
assert OLD_PAGE not in s and f"{OLD_PAGE}:{OLD_CODE}" not in s
print(s)
