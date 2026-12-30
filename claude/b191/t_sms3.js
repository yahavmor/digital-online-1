const fs=require('fs'); const code=fs.readFileSync(__dirname+'/sms_code_v3.js','utf8');
const run=input=>new Function('input',code)(input);
const base={token:"tok",phone:"0500000001",name:"בדיקה",lid:"a".repeat(24),blocked:"",sender:"0505226181",
 template:"פרסומת: הסרטון שלך לפני השיחה: [קישור] להסרה: [קישור הסרה]",
 template_a:"פרסומת מבן נחום: ההדרכה מחכה לך: [קישור] להסרה: [קישור הסרה]",
 template_b:"פרסומת מבן נחום: מי משלם ועל מה? [קישור] להסרה: [קישור הסרה]",
 holidays:"2027-04-22,2027-04-28,2027-06-11,2027-10-02,2027-10-03,2027-10-11,2027-10-16,2027-10-23"};
const show=(n,r)=>console.log(n,r.ok,r.reason,r.send_at,r.variant_used,r.msg.length,r.segments);
show("default",run({...base}));
show("A",run({...base,variant:"מסע-א"}));
show("B",run({...base,variant:"מסע-ב"}));
show("gate no 23:30",run({...base,variant:"מסע-א",test_now:"2026-12-30 23:30"}));
const g={...base,hours_gate:"yes"};
show("wed 23:30",run({...g,test_now:"2026-12-30 23:30"}));      // -> 31.12 08:00
show("thu 07:00",run({...g,test_now:"2026-12-31 07:00"}));      // -> 31.12 08:00
show("thu 12:00",run({...g,test_now:"2026-12-31 12:00"}));      // open
show("fri 13:59",run({...g,test_now:"2027-01-01 13:59"}));      // open
show("fri 14:00",run({...g,test_now:"2027-01-01 14:00"}));      // -> sun 03.01
show("sat 10:00",run({...g,test_now:"2027-01-02 10:00"}));      // -> sun 03.01
show("erev pesach 15:00",run({...g,test_now:"2027-04-21 15:00"})); // -> 23.04 (fri) 08:00
show("pesach 10:00",run({...g,test_now:"2027-04-22 10:00"}));   // -> 23.04
show("erev RH fri 13:00",run({...g,test_now:"2027-10-01 13:00"})); // open
show("RH1 sat",run({...g,test_now:"2027-10-02 10:00"}));        // -> 04.10 (mon? 03.10 sun is RH2) -> 2027-10-04
show("sun 21:00",run({...g,test_now:"2027-01-03 21:00"}));      // -> mon 04.01
show("no token",run({...g,token:"",test_now:"2026-12-31 12:00"}));
