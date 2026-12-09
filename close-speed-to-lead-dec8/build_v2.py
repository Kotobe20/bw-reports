import re
src=open('close_speed_to_lead_dec8.html').read()
def row(*c): return '<tr>'+''.join(f'<td>{x}</td>' for x in c)+'</tr>'
def table(head, rows):
    return '<table><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join(row(*r) for r in rows)+'</table>'
EX='<span class="t-ok">already exists</span>'
BD='<span class="t-info">needs building</span>'
AG='<span class="t-unk">needs AG / Steven</span>'

NEW=f'''
<h2 class="pb">v2 add on: the BCB Partners GoHighLevel speed to lead playbook, mapped to our stack (Steven HSM V3 #198793, #198794)</h2>
<div class="sub">Steven: "Grok tell me how you can create this with Zapier and the systems we already have", pointing at https://speed-to-lead-bcbpartners.lovable.app/. Page read in full Dec 8, 11:56 PM ET. Our side re-checked read only tonight: Close workflows, smart views, lead statuses, custom fields, Zapier workflow list. Nothing built or changed.</div>

<div class="box"><b>What the page says.</b> BCB Partners sells a done for you "Speed to Lead Playbook": "Only 7% of home service businesses respond to a lead in 5 minutes." Claims: 391% higher close rate under 1 minute (HBR), under 60 sec from form to CSR + prospect live, $490K → $808K one season. <b>Four movements:</b> (1) <b>Instant capture:</b> lead submits (Facebook, Google, website), GHL rings the assigned CSR: "You have a new lead. Press 1 to connect." (2) <b>Live bridge:</b> CSR presses 1, GHL dials the prospect, both live in under a minute. (3) <b>Auto follow up (no answer):</b> ringless voicemail drops automatically + immediate text from the rep's number + nurture at +3h, +24h, +72h. (4) <b>Hot inbound:</b> any reply moves the lead to "Hot Inbound", the first column reps work in the morning. No reply = ghosted, moved out. <b>Their stack:</b> GoHighLevel (automation, pipeline, 2 year nurture) + Jobber/HCP/ServiceTitan + Zapier (won lead GHL → FSM).</div>

<div class="cards">
<div class="card"><div class="num g">4 of 4</div><div class="lbl">playbook steps we can run on Close + Zapier + the Dec 6 Twilio bridge + HCP. No GoHighLevel needed.</div></div>
<div class="card"><div class="num g">2</div><div class="lbl">steps mostly live already: nurture (+3h, +24h, +72h) and won → HCP (sold zap).</div></div>
<div class="card"><div class="num y">1</div><div class="lbl">piece missing to go live: Twilio account + card (AG), plus Amanda's cell and the backup rep (Steven).</div></div>
</div>

<h2>9. Step by step map: their playbook → our tools</h2>
{table(["Playbook step","Our tool","How it works for us","Status"],[
["<b>1. Instant capture.</b> Form → GHL rings assigned CSR, &quot;press 1 to connect&quot;","<b>Close</b> (lead record) + <b>Zapier</b> (Close lead.created trigger) + <b>Twilio bridge</b> (Dec 6 worker)","New lead lands in Close from Meta, quiz, website, Google. Zapier planner checks booked / already called / ZZTEST / 8 AM to 8 PM / language, then calls the bridge. Bridge rings Amanda's cell (~18 sec) with &quot;New Biscayne Water lead, Maria. Press 1 to connect.&quot;",f"{BD} bridge wired to Zapier. {AG} Twilio account + card, Amanda's cell, backup rep"],
["<b>2. Live bridge,</b> under 60 sec","<b>Twilio bridge</b> + <b>Close</b> logging","Amanda presses 1 → bridge dials the lead and merges. Every leg logged as a Close call + note. Backup rep if Amanda misses.",f"{BD} (code built, dry run, tests pass). {AG} same as step 1"],
["<b>3a. No answer: ringless voicemail</b>","<b>Twilio voicemail drop</b> (already in bridge code) <i>or</i> a dedicated RVM provider (e.g. Drop Cowboy)","Twilio can't do true ringless voicemail. It can call the lead, detect the voicemail beep (answering machine detection) and play Amanda's recorded message, so the lead's phone may ring once first. The bridge code already has this voicemail drop branch.",f"{BD} needs Amanda's recorded VM (EN) + Eddie (ES). {AG} consent check (see section 10)"],
["<b>3b. Immediate text from the rep's number</b>","<b>Close Workflow</b> [Blitz v2] EN (Amanda) and ES (Eddie)","First text goes out at <b>60 sec</b> from the lane sender (Amanda EN, Eddie ES). Close workflow delays start at 1 minute, so 60 sec is the floor inside Close. Optional: Zapier sends it within seconds via Close Create SMS with the same rep number.",EX+" (1 min). Faster = "+BD],
["<b>3c. Nurture +3h, +24h, +72h</b>","<b>Close Workflows</b> [Blitz v2] EN + ES, window 8 AM to 8 PM, 7 days","<b>EN:</b> SMS 1m, 1h, <b>3.8h</b>, <b>D1 (~26h)</b>, email D1, SMS D2, email D3, SMS D4, D7, D14.<br><b>ES:</b> SMS 1m, email 10m, SMS 1h, <b>3h</b>, <b>D1</b>, email D2, SMS D3, D5, email D7, SMS D9, D14.<br>Replies pause the run (Close workflow goals). Booked leads are excluded by trigger.",EX+" covers +3h and +24h. +72h = EN D2 / ES D3 (close, not exact)"],
["<b>4. Reply → Hot Inbound,</b> reps work it first","<b>Close smart views</b> ⚡ P0 Replies &amp; Callbacks (EN + SP), 📩 SMS REPLIES INBOX, 🧭 REPLIED NO OPEN TASK + <b>Zapier</b> BW AI reply reader + text reply 5 min task","On a reply the reply reader writes Reply Intent, creates a 5 min task for the owner and posts in the lane Slack channel (test leads → #zz-grok-tests). P0 Replies &amp; Callbacks is the hand raiser queue. Nurture Lane field already has a &quot;Hand raiser&quot; choice. There is no lead status named Hot Inbound.",EX+" in effect. Optional: "+BD+" one shared &quot;🔥 HOT INBOUND&quot; view on top of the dial party, or a Hot Inbound status"],
["<b>Won lead → FSM</b>","<b>Zapier sold zap</b> → <b>HCP</b>","Close Sold card → HCP job, plus the Dec 8 sold republish sync.",EX],
])}

<h2>10. Ringless voicemail: can we, and the catch</h2>
<ul>
<li><b>Twilio:</b> no native ringless voicemail. It can place a normal call and use answering machine detection (<code>MachineDetection=DetectMessageEnd</code>) to leave a message after the beep. That's a <b>voicemail drop</b>: the lead's phone may ring first. Our Dec 6 bridge already has this branch.</li>
<li><b>Dedicated RVM providers</b> (e.g. Drop Cowboy, which can use a Twilio number via BYOC) deposit into voicemail without a ring. Extra vendor and cost, and the same legal rule applies.</li>
<li><b>FCC (Nov 2022, FCC 22 85):</b> ringless voicemail to a cell phone is a "call" using an artificial or prerecorded voice under the TCPA, so it needs the consumer's prior express consent. <b>Florida 501.059</b> requires consent wording that covers automated calls and prerecorded messages; <b>501.616</b> caps sales calls at 3 per 24 hours.</li>
<li><b>Our call:</b> skip a separate RVM vendor. Use the Twilio voicemail drop already in the bridge, only for leads whose form consent covers calls/texts/voicemail, only 8 AM to 8 PM, and count it toward the 3 calls per 24 hours.</li>
</ul>

<h2>11. What's missing before go live</h2>
{table(["#","Item","Who","Blocks"],[
["1","Twilio account + card, one local 786 bridge number","AG","Steps 1, 2, 3a"],
["2","Amanda's cell number","Steven / Amanda","Steps 1, 2"],
["3","Backup rep + ring order + shift hours","Steven","Step 2 backup"],
["4","Recorded voicemail drop, EN (Amanda) and ES (Eddie), ~20 sec","Amanda, Eddie","Step 3a"],
["5","Check form consent text covers calls, texts, prerecorded voicemail","Steven / AG","Step 3a"],
["6","Decide: keep nurture as is, or add an exact +72h touch","Steven","Step 3c (optional)"],
["7","Decide: build a shared 🔥 HOT INBOUND view on top","Steven","Step 4 (optional)"],
])}
<div class="box"><b>Rules baked in:</b> texts to a lead from the same rep Close number the lead has been texting. ZZTEST leads never ring anyone and never post in rep Slack channels (#new-lead, #new-lead-sp, #in-home-appointments, #partial-submit-leads); tests ring only test phones and post to #zz-grok-tests. Calls only 8 AM to 8 PM ET. Nothing goes live without an owner's OK. <b>We don't need GoHighLevel.</b></div>

<h2>12. v2 sources</h2>
{table(["Source","URL / location","Used for"],[
["BCB Partners speed to lead playbook","https://speed-to-lead-bcbpartners.lovable.app/","The 4 steps and their stack"],
["FCC 22 85 ringless voicemail ruling","https://docs.fcc.gov/public/attachments/FCC-22-85A1.pdf","RVM = call, needs consent"],
["Twilio answering machine detection","https://www.twilio.com/docs/voice/answering-machine-detection","Voicemail drop after beep"],
["BW Close workflows, views, fields","Close API GET (Dec 8, 11:58 PM ET)","Nurture timing, reply queues, Hand raiser lane"],
["Zapier workflows","Zapier MCP list (read only)","Reply reader, 5 min reply task, sold zap, bridge planner draft"],
])}
'''
marker='<h2>8. Sources</h2>'
assert marker in src
out=src.replace(marker, NEW+'\n'+marker,1)
out=out.replace('<title>Close speed to lead: instant call to Amanda, Dec 8</title>','<title>Close speed to lead v2: BCB playbook mapped to our stack, Dec 8</title>')
out=out.replace('<span class="badge">Proposal only, nothing changed</span>','<span class="badge">Proposal only, nothing changed</span><span class="badge">v2 · BCB playbook map · Steven #198793</span>',1)
open('close_speed_to_lead_dec8_v2.html','w').write(out)
print('ok')
