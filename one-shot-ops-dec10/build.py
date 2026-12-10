CSS='''@page{size:Letter;margin:14mm}
body{background:#0b1220;color:#e2e8f0;font-family:Helvetica,Arial,sans-serif;margin:0;padding:0 4px;font-size:12px;line-height:1.45;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html{background:#0b1220}
h1{color:#fff;font-size:22px;margin:0 0 4px}h2{color:#fff;font-size:16px;margin:0 0 8px}h3{color:#93c5fd;font-size:11px;text-transform:uppercase;letter-spacing:.06em;margin:10px 0 3px}
.sub{color:#94a3b8;margin-bottom:14px}
table{border-collapse:collapse;width:100%;margin:6px 0}th{background:#16213a;color:#93c5fd;text-align:left;padding:6px;font-size:10.5px}
td{border-bottom:1px solid #1e293b;padding:6px;font-size:11px;vertical-align:top}
.g{color:#4ade80;font-weight:700}.y{color:#fbbf24;font-weight:700}.r{color:#f87171;font-weight:700}
.box{background:#111b30;border:1px solid #243049;border-radius:8px;padding:10px 12px;margin:8px 0}
.sec{background:#0f1a2e;border:1px solid #243049;border-radius:10px;padding:12px 14px;margin:14px 0}
.f{font-family:Menlo,Consolas,monospace;background:#16213a;padding:4px 8px;border-radius:5px;color:#fde68a;display:inline-block}
li{margin:3px 0}.small{color:#94a3b8;font-size:10.5px}tr{page-break-inside:avoid}'''
G='<span class=g>WORKS</span>';Y='<span class=y>BUILT, UNTESTED</span>';R='<span class=r>MISSING</span>'
H=f'''<!doctype html><meta charset=utf-8><title>One shot scheduling and dispatching</title><style>{CSS}</style><body>
<h1>One shot scheduling and dispatching: honest status and plan</h1>
<div class=sub>Biscayne Water · for Steven (ops group #205042 to #205059, HSM V3 #205071) · Dec 10, 2026 ET · plan only, nothing changed live</div>

<div class=box><b>The short version</b><ol>
<li><b>Most of the plumbing is already live.</b> The moment a consult meeting exists in Close, 6 automations fire on their own: stamp the lead fields, post to #in-home-appointments, create the night before and morning of confirm tasks, schedule the 24h, 12h and 3h reminder texts, tag Cortana, and clean up if it cancels.</li>
<li><b>What is missing is the front door.</b> Nobody and nothing turns "book X for thu 2pm" into those writes in one go. Today Amanda texts me, I do the steps by hand, and it takes minutes, not seconds.</li>
<li><b>Google Calendar is not connected to anything I can use.</b> That is the one hard gap. Everything else I can build with the access we already have.</li>
<li><b>Dispatching is the weakest link.</b> BW Dispatch only watches and flags. It cannot write. Assigning a tech on an existing HCP job is not tested yet.</li></ol></div>

<div class=sec><h2>1. What exists today</h2>
<h3>Teammate bots (all report to Grok Bot, none text customers)</h3>
<table><tr><th>Bot</th><th>Job</th><th>Can write?</th></tr>
<tr><td>BW Dispatch</td><td>Evening list of tomorrow's installs and consults, flags unassigned jobs, double bookings, out of area, missing address, unconfirmed. Tracks no-shows. Drafts confirm messages for me.</td><td class=y>Read only by design (HCP key, Close, Slack). Last output files on the box are Dec 8 and 9.</td></tr>
<tr><td>BW Sales Coach</td><td>Grades recorded calls in Close against the playbook.</td><td>Read only</td></tr>
<tr><td>BW Security</td><td>Watch and flag. Never changes access or contacts outsiders.</td><td>Read only</td></tr>
<tr><td>BW Bookkeeper, AP and Receipts, Cash Applications, Collections and Billing, Fractional CFO</td><td>Books in QuickBooks, receipts, deposits, open invoices (drafts follow ups, never sends), cash forecast.</td><td>Not part of scheduling</td></tr>
<tr><td>BW Inventory</td><td>Stock of tanks, filters, media against upcoming HCP installs.</td><td>Read only. Useful later for "do we have parts for Thursday".</td></tr></table>

<h3>Routines and live automations that touch scheduling</h3>
<table><tr><th>Item</th><th>What it does</th><th>Status</th></tr>
<tr><td>iMessage @Grok replies</td><td>Zapier relay forwards group texts to me. I send an instant "got it" and then do the work.</td><td class=g>Live. Replies when someone says Grok.</td></tr>
<tr><td>Slack @Grok replies</td><td>Same for Slack, with an eyes reaction first.</td><td class=g>Live</td></tr>
<tr><td>CRM hygiene sweep</td><td>Listens to calls, checks notes against every call, text, email and Slack ask. Morning sweep ran at 9:00 AM today.</td><td class=y>Live. I see evening sweep folders only through Dec 6, worth checking.</td></tr>
<tr><td>Sales sync audit (HCP vs Close)</td><td>Hourly pull of HCP and Close, ledger of mismatches (sync_agent scripts).</td><td class=g>Live, reports only, fixes nothing</td></tr>
<tr><td>Amanda line rotation</td><td>Tick every 10 min Mon to Sat 8:00 AM to 8:10 PM, daily health at 7:30 AM. Last run today 7:37 AM.</td><td class=g>Live</td></tr>
<tr><td>Close in-home booking chain (6 Zapier workflows)</td><td>Meeting booked: stamp fields, Slack #in-home-appointments, night before and morning of tasks, 24h/12h/3h texts. Canceled: delete pending texts and tasks. Calendly booking also tags Cortana by funnel.</td><td class=g>All enabled</td></tr>
<tr><td>Sold card to HCP</td><td>Classic Sold zap makes the HCP job. A second workflow waits 2 min and, if the install date changed on a republished card, moves the HCP job schedule (notify off) and restamps the lead. Hourly sweep fixes dead HCP job IDs. HCP complete posts back to Close.</td><td class=g>Enabled</td></tr>
<tr><td>Speed to lead, missed call text back, 5 min text reply task, duplicate lead and contact guards, daily 8:30 PM scoreboard</td><td>Lead intake and follow up</td><td class=g>Enabled</td></tr>
<tr><td>Call bridge (Twilio)</td><td>Ring Amanda in seconds on a new lead</td><td class=y>Approved, blocked on Twilio sign up phone</td></tr></table></div>

<div class=sec><h2>2. What each system really allows</h2>
<table><tr><th>System</th><th>Read</th><th>Write</th><th>Notes</th></tr>
<tr><td>Close</td><td class=g>Yes. Box key is the info@ user, designated read only.</td><td class=g>Yes, through the Zapier Close connection (raw API request, 90 actions). Used for phone changes, lead fields, merges, statuses, tasks, SMS.</td><td>That connection is the RevPilot team user. A direct full access key from an owner would let me skip Zapier. Optional.</td></tr>
<tr><td>Housecall Pro</td><td class=g>Yes. Box key sees 431 jobs, 359 customers, 10 field techs, 8 admins.</td><td class=g>Yes. A separate write key is on the box and in Zapier ("hcp_write"). Actions: create customer and job with techs and tags (hcp_book_install_job), reschedule (hcp_reschedule_job), raw PUT on job schedule.</td><td>Reschedule never notifies the customer. Assigning or changing a tech on an existing job is {Y}.</td></tr>
<tr><td>Slack</td><td class=g>Yes, every BW channel</td><td class=g>Yes, post, reply, react. Also Zapier Slack as info@.</td><td>Standing OK to post without a draft. ZZTEST never goes to rep channels.</td></tr>
<tr><td>Calendly</td><td class=g>Yes, token live (biscaynewater-info)</td><td class=g>Zapier actions: book meeting for invitee, cancel event, find event, mark no show. Cancel was used live on Dec 5.</td><td>Booking a new consult through Calendly is {Y}.</td></tr>
<tr><td>Google Calendar</td><td class=r>No</td><td class=r>No</td><td>Zapier shows zero Google Calendar connections and I have no calendar tool. Nothing can read or write it today.</td></tr>
<tr><td>iMessage groups (ZeroSettle)</td><td class=g>Yes, the groups the line is in</td><td class=g>Yes, send, reply, polls, PDFs</td><td>Cannot see reps' personal phones or groups the line is not in. Only Grok Bot sends from this line.</td></tr>
<tr><td>Customer texts and emails</td><td class=g>Close history</td><td class=y>Send through Close from the rep's own number</td><td>Owner OK required before anything goes to a customer.</td></tr></table></div>

<div class=sec><h2>3. What "one shot" means</h2>
<div class=box><b>Amanda texts the group:</b> <span class=f>grok book john smith thu 2pm</span> (consult) or <span class=f>grok install maria g fri 8am jeiler</span> (install)<br>
<b>Target: within about 60 seconds Grok does everything below, reads each write back, and replies once with a checklist.</b></div>
<h3>Consult booking, step by step</h3>
<table><tr><th>#</th><th>Step</th><th>Today</th><th>What it needs</th></tr>
<tr><td>1</td><td>Parse the text, find the one Close lead (phone, name), stop if two match, or ZZTEST, STOP, DNC, out of area</td><td class=g>Works, by me, manually</td><td>Guard rules written down</td></tr>
<tr><td>2</td><td>Check the slot is free (Calendly availability, Close meetings, HCP crew)</td><td class=g>Reads work</td><td>One combined check</td></tr>
<tr><td>3</td><td>Create the booking</td><td class=y>Calendly "book meeting for invitee" exists, never run live. Close meeting create via API should work.</td><td>One ZZTEST test booking. Decision: book through Calendly so Cortana and the closer's calendar invite fire like a self booking.</td></tr>
<tr><td>4</td><td>Close meeting, lead status Booked In-Home, appt fields, owner</td><td class=g>Automatic once the meeting exists</td><td>Nothing</td></tr>
<tr><td>5</td><td>Slack #in-home-appointments post</td><td class=g>Automatic</td><td>Nothing</td></tr>
<tr><td>6</td><td>Reminder sequence (night before and morning of tasks, 24h, 12h, 3h texts)</td><td class=g>Automatic</td><td>Known issue from Dec 6: older reminders said "tomorrow" or "today" for visits days out. The v2 lanes split by days out, verify on the test booking.</td></tr>
<tr><td>7</td><td>Google Calendar event for the closer</td><td class=r>Missing</td><td>See owner asks. If Calendly is linked to the closer's Google Calendar it may already create the event.</td></tr>
<tr><td>8</td><td>Confirm back in the group with links and read back</td><td class=g>Works</td><td>Nothing</td></tr></table>
<h3>Install booking and dispatch, step by step</h3>
<table><tr><th>#</th><th>Step</th><th>Today</th><th>What it needs</th></tr>
<tr><td>1</td><td>Close Sold card with install date makes the HCP job. Republish moves it.</td><td class=g>Automatic</td><td>Nothing</td></tr>
<tr><td>2</td><td>Create a job from scratch with techs, tags, line items</td><td class=y>Built Dec 8, tested on test jobs</td><td>One ZZTEST run end to end</td></tr>
<tr><td>3</td><td>Assign or change the tech, dispatch</td><td class=y>Untested on an existing job</td><td>Test on a ZZTEST job. Steven's rule for default tech by zone or day.</td></tr>
<tr><td>4</td><td>Tech heads up</td><td class=r>Off by default (notify pro false)</td><td>Steven: should the tech get the HCP notification, yes or no</td></tr>
<tr><td>5</td><td>Double booking, crew capacity, parts check</td><td class=y>BW Dispatch flags it the evening before</td><td>Run the same check at booking time, add BW Inventory for parts</td></tr>
<tr><td>6</td><td>Slack #dispatching post and Google Calendar event</td><td class=y>Slack works. Calendar missing.</td><td>Calendar connection</td></tr>
<tr><td>7</td><td>Customer confirmation text or email</td><td class=r>No install confirm sequence</td><td>Owner approves one template, sent from the rep's own number</td></tr></table></div>

<div class=sec><h2>4. Gaps and exactly what each one needs</h2>
<table><tr><th>#</th><th>Gap</th><th>Fix</th><th>Who and what to provide</th></tr>
<tr><td>1</td><td class=r>Google Calendar not connected</td><td>Connect it in Zapier so I can read and write events</td><td><b>AG or Steven:</b> tap the connect link I will send by DM and sign in with the Google account that owns the closers' calendar and the install crew calendar. Tell me which calendars are the source of truth. No password in chat.</td></tr>
<tr><td>2</td><td class=r>No single "book it" front door</td><td>Build one workflow: parse, guard, check, write, read back, confirm. First version runs as me in the group. Second version is a Zapier or worker flow so it is seconds, not minutes.</td><td><b>Steven:</b> OK to build and test with ZZTEST leads only. About 1 day for version 1.</td></tr>
<tr><td>3</td><td class=y>Calendly booking and HCP tech assignment never tested live</td><td>One ZZTEST booking and one ZZTEST job, read back, then delete</td><td><b>Steven:</b> OK to run those tests (private test channel only, no rep Slack channels, no real customer notice).</td></tr>
<tr><td>4</td><td class=y>Tech notification and default tech rules</td><td>Decide the rule once</td><td><b>Steven:</b> notify tech yes or no, and who is the default tech by zone or day.</td></tr>
<tr><td>5</td><td class=r>No install confirmation to the customer</td><td>One template, English and Spanish</td><td><b>Steven or AG:</b> approve the wording. It sends from the rep's own number.</td></tr>
<tr><td>6</td><td class=y>BW Dispatch cannot write, runs only in the evening</td><td>Keep it read only. Have it run the double booking check at booking time and hand me the result.</td><td>Nothing from owners</td></tr>
<tr><td>7</td><td class=y>Close writes go through the RevPilot Zapier user</td><td>Optional: a full access Close API key for Grok Bot. Faster, no Zapier hop, clearer audit trail.</td><td><b>An owner with Close admin:</b> Settings, Developer, API Keys, create "Grok Bot write", all scopes. Do not paste it in chat, I will send a private form.</td></tr>
<tr><td>8</td><td class=y>"Text group chats" (Steven #205071)</td><td>I read every group the Grok line is in. I cannot see reps' personal phones or groups it is not in. Add the line to any group you want synced.</td><td><b>Steven:</b> tell me which groups.</td></tr>
<tr><td>9</td><td class=y>"Instant" speed</td><td>Group text to my reply is an instant ack, then about 1 to 5 min of work. Seconds needs gap 2 version 2.</td><td>Nothing, build time</td></tr></table></div>

<div class=sec><h2>5. Plan, in order</h2><ol>
<li><b>Today, no build:</b> Amanda texts me in the group for what works now (section 6). I do the steps by hand with read back.</li>
<li><b>Same day, tests with ZZTEST only:</b> run one Calendly booking, one Close meeting, one HCP job with tech, check every downstream post and text, then delete the test records. Nothing in rep channels.</li>
<li><b>Day 1:</b> version 1 of "book it" as a written checklist I run every time, with guard rules and a single confirm message. Add the double booking and crew check.</li>
<li><b>After Google Calendar is connected:</b> add the calendar event and the free or busy check.</li>
<li><b>Week 1:</b> version 2 as an automatic workflow (seconds), BW Dispatch checks at booking time, install confirm template live after OK.</li>
<li><b>Proof it works:</b> a nightly read back of every booking made that day across Close, HCP, Calendly, Slack and the calendar, posted to #admin. Any gap shows up as a miss, the same way the paper trail role works.</li></ol>
<h3>Not changed</h3><div class=small>Nothing live was touched for this report. All checks were reads: Zapier connection lists, HCP employee and job counts, Calendly user lookup, Close user lookup.</div></div>

<div class=sec><h2>6. What Amanda can text Grok right now</h2><ol>
<li>"grok cancel [name]'s in home on calendly, reason: ..." (done before for Francisco)</li>
<li>"grok move [name]'s install to fri 8am" (moves the HCP job, no customer notice)</li>
<li>"grok what's on for tomorrow" (installs and consults, techs, flags)</li>
<li>"grok add a note to [name]", "grok disqualify [name]", "grok take [name] out of smart views"</li>
<li>"grok post to #dispatching: ..." or "grok who is double booked thursday"</li>
<li>"grok book [name] thu 2pm": I will do it and read each step back. Since the Calendly booking is untested, I will tell her if a step needs a manual click.</li></ol></div>
</body>'''
open('index.html','w').write(H)
