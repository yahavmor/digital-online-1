# ב137 - תרחיש Make 8902930 (כבוי) - מבנה

תזמון: weekly, ימים 0-5 (א-ו), 10:00. חיבור Google: 8946556. גיליון: 1b-xbuQ97QTIPiUgn0nowv8tSY1Jvw-H-s8iA7i9Vjj8.

| # | מודול | מה עושה |
|---|---|---|
| 1 | util:SetVariable2 | `micropay_token` = `PASTE_MICROPAY_TOKEN_HERE` (בן או יהב מחליפים) |
| 2 | google-sheets:filterRows | לשונית `הגדרות`, בלי כותרות, limit 50 |
| 3 | util:TextAggregator (feeder 2) | `{{2.0}}|{{2.1}}` בשורות |
| 4 | google-sheets:filterRows | לשונית `לידים`, בלי כותרות, limit 5000 |
| 5 | util:TextAggregator (feeder 4) | `{{4.__ROW_NUMBER__}}|{{4.0}}|{{4.5}}|{{4.6}}` |
| 6 | google-sheets:filterRows | לשונית `הסרות`, limit 5000 |
| 7 | util:TextAggregator (feeder 6) | `{{6.0}}` |
| 8 | code:ExecuteCode | הקוד ב-`code_module.js`; קלט: token, settings, leads, blocked |
| 9 | http:ActionSendData v3 | פילטר `{{8.result.ok}} = 1`; POST raw JSON `{{8.result.body}}` ל-`https://www.micropay.co.il/extApi/scheduleSms.php`, parseResponse |
| 10 | google-sheets:makeAPICall | פילטר `{{9.data.message}} = OK` או `{{9.data}}` מתחיל ב-OK; POST `spreadsheets/<id>/values:batchUpdate`, body = `replace(8.result.batchBody; "__TASK__"; ifempty(9.data.data.taskId; trim(replace(toString(9.data); "OK"; emptystring))))` |

הבלופרינט המלא נשלף תמיד מ-Make (scenarios_get 8902930); כאן רק המבנה.
