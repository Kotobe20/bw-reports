import re
CSS=open('/workspace/vsl_sop_dec6/build.py').read()
CSS=CSS[CSS.index('CSS="""')+7:]; CSS=CSS[:CSS.index('"""')]
CSS+="""
.flow{display:flex;flex-wrap:wrap;gap:6px;align-items:stretch;margin:6px 0 10px}
.st{background:#121a25;border:1px solid #1f2a3b;border-radius:10px;padding:7px 9px;flex:1 1 120px;min-width:110px;font-size:11px}
.st b{display:block;color:#FBBF24;font-size:10.5px;letter-spacing:.05em;text-transform:uppercase;margin-bottom:2px}
.ar{align-self:center;color:#78DBFF;font-size:15px}
.kpi{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:6px 0 10px}
.k{background:#0f2236;border:1px solid #1d4a72;border-radius:10px;padding:8px 9px;text-align:center}
.k .n{font-size:20px;color:#fff;font-weight:700}.k .l{font-size:10.5px;color:#9db4cc}
.ok{color:#6ee7a8}.dr{color:#FBBF24}.hu{color:#fda4af}
img.fr{width:100%;border-radius:10px;border:1px solid #1f2a3b}
@media(max-width:640px){.kpi{grid-template-columns:1fr 1fr}}
"""
def tbl(head,rows):
    return '<table><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
H=f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Speed to lead call bridge whiteboard · Biscayne Water</title><style>{CSS}</style></head><body><div class="c">
<p class="brand">Biscayne Water · whiteboard for Steven · Sun Dec 6, 2026 (America/New_York) · from the reel Steven posted in HSM V3 (msg 188069)</p>
<h1>Speed to lead call bridge: the reel, mapped to Biscayne Water</h1>

<div class="note"><b>TL;DR</b><br>
1. 📱 The reel shows a <b>call bridge</b>: a new lead comes in, the system rings person #1, then person #2, and if nobody answers it <b>drops a voicemail and sends a text</b>, all inside 60 seconds.<br>
2. 📉 Our own Close data says we are far from that. Only <b>11%</b> of new leads got a real conversation inside 10 minutes. The median first call took <b>105 minutes</b>.<br>
3. 🛠️ I built the bridge (code plus tests) and a dry run planner. <b>Nothing calls or texts a real lead yet.</b> Going live needs a Twilio account (about $25 to $50 a month), rep cell numbers and Steven's OK.<br>
4. 🧪 Proof comes from a split test: half the leads get the bridge, half don't, for 4 to 6 weeks.</div>

<h2>1. What the reel is</h2>
<div class="two"><div class="box">
<div class="lab">Reel</div>
<p class="copy"><b>John Cameron | Contractor Marketing Mastermind</b> (@thejohncameron), posted Dec 6 2026 10:08 AM ET, 76 seconds. Caption: "Comment TRAINING and I'll send you a link to our free Facebook Ads course."</p>
<p class="copy">He draws a flow chart called <b>Speed to Lead</b>: New lead comes in, call bridge rings Person #1, no answer rings Person #2, nobody picked up gives a <b>voicemail drop plus a text to the lead</b>. Result: "every lead feels like they've been called, and they've definitely been texted within 60 seconds."</p>
<p class="dim">Tool: he never names it. His site sits on HighLevel's file CDN, so it is probably GoHighLevel (BW left GHL on Nov 13). That is my guess, not something the reel shows.</p>
</div><div class="box">
<div class="lab">His exact words (whisper transcript, trimmed)</div>
<p class="copy" style="font-size:11px">"The lead comes in, it'll call a first person. So maybe that's you... if you don't answer, then it will call the next person in line... if that person answers, great, they can start the outbound call so we still have the fastest speed to lead. If neither of you are able to answer, then we do a voicemail drop... as if you had called them, they will have a missed call. 'Hey, I saw you just reached out to us on Facebook about a remodeling project. Just wanted to give you a call here to set up a time for me to come by and give you a quote. I'll send you a text here as well.' And then it'll drop a text. And this is all automated."</p>
</div></div>
<img class="fr" src="reel_frames.jpg" alt="reel frames">
<p class="dim">Frames every 6 seconds: flow chart, two phone screens (lead alert, then missed call), a voicemail transcript card, an auto text card, and a "new leads: called, texted" list. Full transcript: reel_transcript.txt in this folder.</p>

<h2>2. Where Biscayne Water is today (raw Close data, Dec 6 pull)</h2>
<div class="kpi"><div class="k"><div class="n">11%</div><div class="l">new leads with a live talk (30s+) inside 10 min</div></div><div class="k"><div class="n">105 min</div><div class="l">median time to the first call</div></div><div class="k"><div class="n">12%</div><div class="l">first call inside 1 minute (21 of 175)</div></div><div class="k"><div class="n">40%</div><div class="l">of new leads arrive 8pm to 8am ET</div></div></div>
<ul>
<li>186 new leads since Nov 22 (test leads removed). 175 got an outbound call at some point. 82 of those calls came inside an hour, 67 leads waited more than an hour for any touch.</li>
<li>The first <b>text</b> is fast but not instant: median 5.2 min, none inside 1 minute. Close workflows start the text at 60 seconds, then a filter pushes it out.</li>
<li>Reps get a Slack alert, but the zap <b>waits 90 seconds</b> on purpose (to let Calendly stamp "booked" first). So the alert is already 90 seconds old.</li>
<li>There is <b>no automatic call and no voicemail drop</b>. A rep has to see the alert and dial. 324 of 1,458 calls are external dials that log as 0 seconds with no recording, so we also cannot prove what happened.</li>
<li>Close is on the Scale plan, so Voicemail Drop, Workflows, Local Presence and the predictive dialer are already paid for. Close does <b>not</b> auto dial a rep first, and it cannot try a second phone number on its own (Close help says so). That is the missing piece.</li>
</ul>
<div class="note"><b>Honest caveat on "speed pays"</b>: in our own data, leads touched inside 5 minutes booked <i>less</i> (2%) than 5 to 60 min (30%). That is not proof speed does not work. The fast touch today is an automatic text, not a conversation, many fast leads are too new to have booked, and the sample is small. It is exactly why the split test below is the real proof. The famous "21x" stat is real but narrow: it measures odds of <i>qualifying</i>, from six companies in 2007, not closing. The 2011 HBR study of 1.25 million leads is stronger: firms that tried within an hour were about 7x likelier to qualify than firms that waited another hour.</div>

<h2>3. The idea, mapped to our funnel</h2>
<div class="flow">
<div class="st"><b>T+0s</b>Form lands in Close (Meta lead form, quiz, lander, PPC)</div><div class="ar">▶</div>
<div class="st"><b>T+3s</b>Planner checks: booked? already called? test? 8am to 8pm ET?</div><div class="ar">▶</div>
<div class="st"><b>T+5s</b>Rings rep 1 (Amanda). Whisper: "New lead, Maria. Press 1." Press 1 bridges the lead</div><div class="ar">▶</div>
<div class="st"><b>T+23s</b>No press or no answer: rings rep 2 (Ramani, or Eddie for Spanish)</div><div class="ar">▶</div>
<div class="st"><b>T+45s</b>Nobody: voicemail drop to the lead after the beep, plus Close text from the rep number</div><div class="ar">▶</div>
<div class="st"><b>Always</b>Every leg writes a Close call and note. Slack tells reps the result</div>
</div>
<p><b>Why the "press 1" step matters:</b> a rep's own voicemail would otherwise answer the bridge and connect the lead to a mailbox. The gate fixes that.</p>
<p><b>Out of hours (40% of our leads):</b> no call. Text only, plus an 8:00 AM task at the top of the rep's queue. Florida bars sales calls before 8am or after 8pm in the lead's time zone, and our own audit found 31 rep calls outside that window.</p>

<h2>4. Deeper, not bigger: the four lenses</h2>
"""+tbl(['Lens','What a top pro would do that nobody asked','What I did or set up'],[
['1. What a pro adds','Measure the real baseline before building. Log every call with a recording so there is no gap. Keep a holdout group. Never let the bridge hit a booked or already worked lead. Add a "press 1" gate. Respect calling hours and the 3 calls per 24 hours cap.','Baseline built from the raw pull. Gate, booked skip, already called skip, hours and test lead rules are in the code and tested. Event webhook for call by call logging is in the worker. Holdout design is in section 8.'],
['2. Rawest source','Close API calls, SMS and workflow definitions (not the audit summary). The reel itself, frame by frame. Close, Twilio and FCC and Florida statutes, not blog posts.','186 leads, 1,458 calls, 962 texts and 15 workflows pulled straight from Close. Reel downloaded, transcribed, frames read. Prices from Twilio pages, law from flsenate.gov and fcc.gov.'],
['3. Methods and tools','Twilio call legs with answering machine detection (AMD) for the beep, a stateless signed callback worker, Close external call logging for the record, a Zapier planner for the CRM side.','Cloudflare Worker with a fake Twilio test harness (the offline test suite passes). Zapier draft run against ZZTEST leads, output to the private test channel only.'],
['4. Outside check','A split test where chance decides who gets the bridge. A secret shopper lead timed with a stopwatch. A weekly match of Twilio call IDs to Close activities.','Designed below. The planner caught a real bug during testing (see section 7).'],
])+f"""

<h2>5. Step by step build</h2>
"""+tbl(['#','Step','Who','Cost','Status'],[
['0a','Record the Close Voicemail Drop for each rep (EN 20 sec, ES by Eddie). Script in section 9. Close: Settings, Communication, Phone and Voicemail, Voicemail Drop (Growth and Scale plans).','Amanda, Ramani, Eddie','$0','<span class="hu">needs a human voice</span>'],
['0b','Run the predictive dialer on the P1 SPEED TO LEAD views all day (steps already in the Dec 5 dialer PDF).','Amanda + Steven','$0','<span class="hu">needs Steven OK</span>'],
['0c','Cut the Slack alert wait from 90 seconds to about 30, and move the first Close text from 60 seconds to about 15.','Grok after Steven OK','$0','<span class="dr">drafted, not changed</span>'],
['1','Open a Twilio account, buy one local 786 number ("BW fast line"), put the card on it.','AG (money)','$1.15 per month + usage','<span class="hu">needs AG + card</span>'],
['2','Deploy the worker (free tier), add secrets, set DRY_RUN to 0 only after step 4.','Grok','$0','<span class="dr">code done, not deployed</span>'],
['3','Rep roster: cell numbers, who rings first, who is on shift. Spanish leads ring Eddie first.','Steven','$0','<span class="hu">needs Steven</span>'],
['4','Test with 3 ZZTEST leads using fake 555 numbers and Grok and Steven phones as the rep legs. Never a real lead, never a rep Slack channel.','Grok + Steven','pennies','<span class="dr">tests pass offline</span>'],
['5','Callbacks: point the Twilio number&#8217;s incoming calls at the Close group number so a lead who calls back reaches a person and Close logs it.','Grok','$0','to build after step 1'],
['6','Close logging: every worker event becomes a Close call activity with duration, recording link and a note (Steven&#8217;s no gaps rule, role 18).','Grok','Zapier tasks','to build after step 1'],
['7','Turn on for 50% of new leads (odd and even lead ID). Keep the old path for the other half. Read results weekly.','Grok + Steven','$0','after steps 1 to 6'],
['8','Spanish lane check with Eddie. After 4 weeks pick a winner, then roll to 100%.','Eddie, Steven','$0','later'],
])+f"""

<h2>6. Tools and what it costs</h2>
"""+tbl(['Piece','What','Cost'],[
['Calls','Twilio programmable voice: $0.014 per minute out, answering machine detection $0.0075 per call, number $1.15 per month (twilio.com, Oct 2026 prices)','about $0.05 per lead with no talk, about $0.03 per talk minute'],
['Texts','Stay in <b>Close</b> (already registered, already threaded on the lead). No Twilio SMS and no new 10DLC registration.','$0 extra'],
['Worker','Cloudflare Workers free tier','$0'],
['Glue','Zapier (existing), Close Scale (existing)','existing tasks'],
['Total','at about 400 leads per month','<b>about $25 to $50 per month</b>. One extra $3,992 install per quarter pays for years.'],
])+f"""
<p class="dim">Alternatives I rejected: GoHighLevel (we left it Nov 13 and it would split the lead record again), Close alone (cannot dial a rep first or try a second number), CallRail (connected under RevPilot's login, not ours).</p>

<h2>7. What is live, drafted, and needs a human</h2>
<div class="two"><div class="box"><div class="lab ok">Live</div>
<p class="copy">Nothing new is live. No lead was called or texted. No setting in Close or the live zaps was changed. No post went to any rep channel.</p>
<div class="lab dr" style="margin-top:8px">Built and tested, not live</div>
<ul>
<li><b>Bridge worker</b> (rep 1, rep 2, voicemail drop, signed callbacks, DRY_RUN default on). the offline test suite passes offline: skip booked, skip already called, text only after hours, Spanish routing, test leads only ring the test rep, forged token and bad Twilio signature rejected, no dial in dry run.</li>
<li><b>Zapier draft</b> "DRAFT ONLY: BW Speed-to-Lead Call Bridge planner". Unpublished, manual only. Reads a Close lead, decides bridge, text only or skip, posts the plan to private #zz-grok-tests. Ran about a dozen times on ZZTEST and old test leads; the plan posts went only to the private test channel.</li>
<li><b>Baseline script</b> for the KPIs, repeatable weekly.</li>
</ul></div><div class="box"><div class="lab hu">Needs a human, a login or money</div>
<ol>
<li>AG: OK a Twilio account and card (about $25 to $50 per month).</li>
<li>Steven: yes or no on the split test, who rings first and second, rep cell numbers, who is on shift.</li>
<li>Amanda, Ramani, Eddie: record the Close voicemail drop (20 seconds).</li>
<li>Steven: OK to shorten the Slack wait (90s to 30s) and the first text (60s to 15s).</li>
<li>Check the Meta and quiz form consent language covers calls, texts and prerecorded voicemail (see risks).</li>
</ol>
<div class="lab" style="margin-top:8px;color:#fda4af">Bug the testing caught</div>
<p class="copy">Close ignores the <code>lead_id</code> filter on the plain calls list through Zapier and returns the org's latest 100 calls, so a naive "already called?" check would skip nearly every lead. The planner now uses Close's search endpoint, and I checked it against my own pull (2 calls found for a lead with 2, 0 for one with 0).</p></div></div>

<h2>8. KPIs and the outside check</h2>
"""+tbl(['KPI','Baseline now','Target','How it is measured'],[
['<b>Live talk (30s+) inside 10 min of the form</b> (main KPI)','10.8% (20 of 186)','35%+','Close calls joined to lead created time'],
['Median seconds to first rep or lead ring','105 min','under 45 sec','Twilio call log vs Close lead created'],
['First call inside 1 minute','12%','80%+ in hours','Same'],
['Booked in 7 days','about 10% (rough)','up 5 points','Close booked flag, per arm'],
['Voicemail drop to callback rate','not tracked','track','Inbound calls on bridge number within 24h'],
['Calls logged with duration and recording','0 of 324 external dials','100%','Twilio call SID matched to a Close activity weekly'],
])+f"""
<p><b>Outside check, not us grading ourselves:</b></p>
<ol>
<li><b>Split test.</b> Odd lead IDs get the bridge, even IDs keep today's flow. At about 12 leads a day, 4 weeks gives about 185 per arm: enough to see live talk go from 30% to 45% (rough power math, 80%). Booked rate needs about 6 weeks. Chance decides the groups, so nobody can claim the good leads got the bridge.</li>
<li><b>Secret shopper.</b> Once a week, at a random hour, Steven or Viktor submits a ZZTEST lead from a real phone and times the first ring with a stopwatch. Target under 30 seconds.</li>
<li><b>Ledger match.</b> Every Twilio call SID must have a Close activity. Any gap is a failure and gets fixed that week.</li>
</ol>

<h2>9. Copy (drafts, nothing sent)</h2>
<div class="two"><div class="box"><div class="lab">Whisper to the rep</div><pre class="t">EN: New Biscayne Water lead, Maria. Press one to connect.
ES: Nuevo cliente de Biscayne Water, Maria. Presione uno para conectar.</pre>
<div class="lab">Voicemail drop, English (rep records it, 20 sec)</div><pre class="t">Hey [first name], this is [rep] with Biscayne Water. I saw you just asked about water filtration for your home in [city]. I wanted to set up a time to get you an exact quote. I just sent you a text. Call me back when you can.</pre></div>
<div class="box"><div class="lab">Voicemail drop, Spanish (Eddie records it)</div><pre class="t">Hola [nombre], habla Eddie de Biscayne Water. Vi que acaba de pedir informacion sobre el filtro de agua para su casa. Quiero programar una visita para hacerle una cotizacion. Le acabo de mandar un texto. Llameme cuando pueda.</pre>
<div class="lab">Text sent from the rep's Close number at the same moment</div><pre class="t">EN: hey [first name], its [rep] with biscayne water. just tried you about your water filtration request. whats a good time to talk today? reply here and ill call you right back
ES: hola [nombre], soy [rep] de biscayne water. lo acabo de llamar por su solicitud del filtro de agua. a que hora le queda bien hoy? respondame aqui y lo llamo</pre></div></div>
<p class="dim">The reel's line says "set up a time for me to come by." Our quiz offer has no home visit for some leads, so the live version keeps the in-home wording for in-home leads only. Script lines stay as Steven and AG wrote them.</p>

<h2>10. Risks to know</h2>
<ul>
<li><b>Consent.</b> The FCC held in Nov 2022 that a ringless or dropped prerecorded voicemail to a cell phone is a "call" needing consent (written, for marketing). Florida's telephone sales law (501.059) lists "express request of the person called" as an exception and also requires written consent wording that covers automated calls, texts and prerecorded voicemail. A lead who fills our form asked to be contacted, but we should read the exact form checkbox text once and confirm it names calls, texts and voicemail. Close text messages need the same check.</li>
<li><b>Frequency.</b> Florida caps sales calls at 3 per 24 hours per person on the same subject (501.616). The bridge makes at most 1 lead facing voicemail leg and 1 live bridge, and checks Close for prior calls before it starts.</li>
<li><b>Caller ID.</b> The lead sees the Twilio "BW fast line", not the rep's own Close number, until Close BYOC or a verified caller ID is set up. Callbacks route to Close (step 5).</li>
<li><b>Rep behavior.</b> A bridge only helps if the rep picks up and presses 1. Reps who dodge it get logged in the ledger.</li>
</ul>
<p class="dim">Sources: reel DgnI6SJPN0q (downloaded and transcribed), help.close.com (calling setup, workflows, shared numbers), developer.close.com SMS API, twilio.com voice pricing and A2P fee pages, fcc.gov FCC 22 85, flsenate.gov 501.059 and 501.616, HBR March 2011 "The Short Life of Online Sales Leads", InsideSales and MIT Lead Response study summary. Code and tests: reel-setup/bridge/ in this repo.</p>
</div></body></html>"""
open('speed_to_lead_bridge_whiteboard.html','w').write(H)
