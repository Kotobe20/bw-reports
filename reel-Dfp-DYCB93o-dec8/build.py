CSS=open('/workspace/bw-reports/speed-to-lead/speed_to_lead_dec7.html').read().split('<style>')[1].split('</style>')[0]
CSS+='''.pb{page-break-before:always} .idea{background:#131a26;border:1px solid #1f2a3b;border-radius:10px;padding:9px 12px;margin:8px 0;page-break-inside:avoid}
.idea h3{margin:0 0 4px;font-size:13px;color:#fff} .meta{color:#94a3b8;font-size:10px} .lbl2{color:#93c5fd;font-weight:700}
.strip{width:100%;border-radius:8px;border:1px solid #243247} .src{color:#fde68a}'''
def row(*c): return '<tr>'+''.join(f'<td>{x}</td>' for x in c)+'</tr>'

ideas=[
dict(n=1,title="Lost deal autopsy: ask AI why we lost every deal",reel='Reel #7 "give AI every bid you lost and ask it why"',
 imp="High",eff="Low",
 why="Close has <b>61 opportunities marked Deal Lost, about $222k</b> in value (Close export Dec 7). <b>Only 2 of the 61 have a note</b>, and 37 were marked lost on the same day (Nov 30), which looks like a cleanup, not a real reason. The sales coach grades single calls and the objection list covers calls Nov 4 to 20, but nobody has tied each lost deal to its full trail and asked why.",
 grok="For every lost deal, pull the raw trail: Close call recordings and transcripts, texts, notes, the PandaDoc agreement (sent, viewed, expired), HCP job if any, and Slack. Tag the real reason (price, spouse, competitor quote, financing declined, timing, ghosted after agreement, service). Compare lost vs won deals on the same points: price tier, rep, lead source, days from visit to follow up, how many touches. Output the top 3 reasons with dollars attached and one fix per reason for Steven.",
 tool="Close (calls, SMS, notes, opportunities), PandaDoc, HCP, Slack, saved coach transcripts",
 first="Pull the 61 lost opps live, attach each one's calls and texts, and tag reasons for the 20 biggest by dollar value."),
dict(n=2,title="Follow up every unsigned agreement, with a draft written from their own words",reel='Reel #2 "ask AI to write follow-ups for every bid you sent but never heard back on"',
 imp="High",eff="Low",
 why="PandaDoc (export Dec 7): <b>64 customers got an installation agreement, 17 signed, 47 never signed</b>. Several got 2 to 4 versions (Rivka 4, Roberto 3, Ramiro 3, Marsha 3). Close had <b>100 open \"Contract sent\" tasks</b> (Dec 6). The Dec 6 Lex follow up list ranked 15 unclosed visits by hand. What is missing is a daily list driven by the agreement itself, plus a draft that answers what that person actually said.",
 grok="Each morning: list agreements in Sent or Viewed with no signature, merge duplicates per customer, and drop anyone who signed another version, is installed, canceled, said STOP or is a test. Split into <b>viewed but not signed</b> (warm, they read it) and <b>never opened</b> (check the email or phone is right). For each, read their calls and texts and draft a follow up in their language (English or Spanish) that answers their stated objection and offers a clear next step (sign, pick an install date, financing link). Drafts go to Amanda or Lex in Close for review.",
 tool="PandaDoc (document status, viewed), Close (smart view, drafts, tasks), sales coach transcripts",
 first="Build today's unsigned agreement list from live PandaDoc, match to Close, and draft follow ups for the 5 warmest for Amanda to review."),
dict(n=3,title="Agreement check before it goes out",reel='Reel #3 "have AI triage your contracts before you sign anything"',
 imp="High",eff="Low",
 why="Real case today: <b>Sarah B got two agreements on Dec 7 that both say Dec 11, but her install is Dec 18</b> in HCP and Close. Wrong dates, prices or packages on a contract cause resigns, delays and disputes. This is a pre send check on our own outgoing agreements, not legal review of contracts others send us.",
 grok="Before an agreement is sent, compare it field by field with Close and HCP: customer name, address, package, add ons, price, deposit, install date, financing. Also check the required wording (3 business day cancellation notice, warranty term 15 years) and flag if an older unsigned version is still open for the same customer. Post a pass or fail with the exact mismatch to the person sending it.",
 tool="PandaDoc (document fields), Close, HCP",
 first="Run the check read only on every agreement sent since Dec 5 and list any mismatches."),
dict(n=4,title="AI answers the calls nobody picks up, mostly during the day",reel='Reel #1 "let an AI agent pick up when a client calls you at 9pm"',
 imp="High",eff="Medium to high",
 why="Our data flips the reel's angle. Missed calls deep dive (Dec 6): <b>119 missed of 320 inbound calls in 31 days. 110 were in business hours, only 4 after hours.</b> Worst stretch 3 to 6 PM (about half missed). <b>41 missed callers got no callback, text or answered redial.</b> An after hours text back was being turned on, so the gap is the live daytime overflow: Amanda on the dialer, on another call, or away.",
 grok="AI voice agent is the <b>backup ring</b>, not the first ring. If no person answers in about 15 to 20 seconds, the AI picks up, asks the basics (city or well, ZIP, timeline, homeowner), offers real Calendly in home slots, books it, logs the call and a note in Close, and posts to Slack. Existing customers and service calls get routed to a person or a callback task.",
 tool="Close phone numbers, Calendly (in home consult event), a voice AI layer, Slack",
 first="From the 41 unrecovered missed calls, count how many were real homeowners and when they called, to size the win before picking a voice tool."),
dict(n=5,title="One Biscayne Water brain (our version of the reel's \"Mebbian\")",reel='Reel #8 "use Mebbian for your firm" (caption: "last one is the most important")',
 imp="Medium to high",eff="Medium",
 why="Mebbian is preconstruction AI for general contractors and architects (bids, drawing redlines), about $3,000 a month per a LinkedIn post by its founder. Not a fit for us. The useful idea is its \"company brain\": one memory of how the firm works that every AI agent uses. We already see the cost of not having one: the Dec 8 Hormozi report found <b>3 live VSLs with an old price, a phone consult or a lifetime warranty</b> instead of $3,992, in home and 15 years.",
 grok="Keep one approved fact file: packages and current prices, warranty, service area, financing options, cancellation wording, Spanish lane owner, banned or outdated claims. Every Grok bot (lead tracking, coach, dispatch, ads, bookkeeping) reads it before writing anything customer facing, and a weekly check flags anything live that contradicts it.",
 tool="Shared file on the box, Close, PandaDoc template, website, Slack",
 first="List every place a price or warranty is stated (VSLs, site, Close templates, PandaDoc, texts) and mark which ones disagree."),
dict(n=6,title="\"While you're at it\" add on, written before the installer leaves",reel='Reel #5 "have an AI write your change orders before you leave the driveway"',
 imp="Medium",eff="Medium",
 why="On install day the customer sometimes asks for more (fridge hookup, extra faucet, a repair). HCP has one job labeled <b>\"Add-on: extra work\"</b> (Leonore P., $4,142 total, Nov 23). If it is not written down and signed on site, it becomes free work or a payment fight later. Our ads promise \"no upsell\", so this only covers extras the customer asks for.",
 grok="Installer sends a voice note or text from the driveway: \"customer wants X\". Grok turns it into a short add on agreement with the price from the approved price list, sends it for e signature, and adds the line to the HCP job once signed. Nothing is priced by guess: if the item has no approved price, it goes to an owner.",
 tool="HCP (job line items), PandaDoc (short add on doc), Close",
 first="Ask Lex which extras customers ask for on install day and get the approved prices for each."),
dict(n=7,title="Record our best installer into a knowledge base",reel='Reel #6 "sit your best foreman down, record everything he knows"',
 imp="Medium",eff="Medium",
 why="Lex owns installer training and install quality (role list Dec 3). New installers are coming in (Rafael hired as a plumber Dec 6, installer offer letters in PandaDoc Dec 7). The role scorecard tracks \"installers signed off on the standard install checklist\" and \"callbacks in first 30 days\", with no target set yet.",
 grok="Record Lex walking through each package install (Standard, Dual Tank, Floridian Lite and Pro, well) and the problems he has fixed (like yellow water after install). Transcribe, turn into a step checklist per package plus a short Q&amp;A new installers can ask in Slack (\"what do I do if...\"), answered from Lex's own words.",
 tool="Phone video or voice memo, Whisper transcription, Slack, HCP job notes",
 first="Book 30 minutes with Lex to record one full install walkthrough."),
dict(n=8,title="Spanish on the job site",reel='Reel #4 "use an AI translator if your crew speaks Spanish and your client doesn\'t"',
 imp="Low to medium",eff="Low",
 why="Spanish leads already go to Eddie in Close, and Spanish follow ups are drafted (Luciano). The gap the reel points at is <b>live, on site</b>: an installer and a homeowner who do not share a language during the install walkthrough or handoff.",
 grok="Give installers a simple setup: phone on speaker with live translation for the walkthrough and handoff instructions, plus a one page Spanish and English install handoff sheet (care, bypass valve, filter change timing) generated from the knowledge base in idea 7.",
 tool="Phone live translate app, knowledge base from idea 7",
 first="Ask Lex and the installers how often language is a problem on site."),
]

def idea_html(i):
    return f'''<div class="idea"><h3>{i["n"]}. {i["title"]}</h3>
<div class="meta">{i["reel"]} &nbsp;·&nbsp; Impact: <b class="{'g' if i['imp'].startswith('High') else 'y'}">{i['imp']}</b> &nbsp;·&nbsp; Effort: <b>{i['eff']}</b></div>
<p style="margin-top:5px"><span class="lbl2">Why for us:</span> {i['why']}</p>
<p><span class="lbl2">What Grok would do:</span> {i['grok']}</p>
<p><span class="lbl2">Tools:</span> {i['tool']}</p>
<p><span class="lbl2">First step:</span> {i['first']}</p></div>'''

reel_rows=[
("1","answering the phone after hours","Let an AI agent pick up when a client calls you at 9pm at night.","Idea 4: AI as the backup ring, mostly for daytime overflow"),
("2","following up on every bid","Ask AI to write follow ups for every bid you sent but never heard back on.","Idea 2: unsigned agreement follow ups"),
("3","reading the contract first","Have AI triage your contracts before you sign anything.","Idea 3: agreement check before send"),
("4","translating on site","Use an AI translator if your crew speaks Spanish and your client doesn't.","Idea 8: Spanish on the job site"),
("5","the \"while you're at it\" change order","If your clients frequently say \"while you're at it,\" have an AI write your change orders before you leave the driveway.","Idea 6: add on written before the installer leaves"),
("6","recording your best foreman","Sit your best foreman down, record everything he knows before he retires and create a knowledge base of it.","Idea 7: record Lex"),
("7","asking why you lost","Give AI every bid you lost and ask it why.","Idea 1: lost deal autopsy"),
("8","using Mebbian for your firm","And finally, use Mebbian for your firm and follow for more.","Idea 5: our own BW brain, not Mebbian"),
]

rank_rows=[(str(i['n']),i['title'],i['imp'],i['eff'],i['first']) for i in ideas]

h=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Reel Dfp-DYCB93o: 8 ways to use AI, turned into ideas for Biscayne Water</title><style>{CSS}</style></head><body><div class="c">
<span class="badge">Biscayne Water</span><span class="badge">Reel ideas · Tue Dec 8, 2026</span><span class="badge">For Steven (HSM V3 #197745)</span>
<h1>Steven's AI reel, turned into 8 ideas for Biscayne Water</h1>
<div class="sub">Reel: instagram.com/reel/Dfp-DYCB93o by @ik_builds, 34 seconds, posted Nov 12, 2026, 535 likes, 9 comments. Downloaded raw, audio transcribed with Whisper, on screen captions and list read frame by frame. Ideas only. Nothing has been built or sent.</div>

<div class="cards">
<div class="card"><div class="num">8</div><div class="lbl">AI uses in the reel (title says "10/10", the list shows 8)</div></div>
<div class="card"><div class="num">61</div><div class="lbl">Close opps marked Deal Lost, about $222k, only 2 with a note</div></div>
<div class="card"><div class="num">47 / 64</div><div class="lbl">customers sent an agreement who never signed (PandaDoc, Dec 7)</div></div>
<div class="card"><div class="num">110 / 119</div><div class="lbl">missed calls were in business hours, only 4 after hours (Dec 6)</div></div>
</div>

<div class="box"><b>TL;DR</b>
<ol>
<li><b>The reel</b> is a talking head listing 8 niche ways a construction company can use AI, from an AI answering calls at 9pm to asking AI why you lost bids. The last one is an ad for Mebbian, a bid tool for general contractors.</li>
<li><b>Top 3 for us, all high impact and low effort:</b> (1) lost deal autopsy, (2) follow up every unsigned agreement with a draft built from the customer's own words, (3) check every agreement before it goes out.</li>
<li><b>The reel's after hours angle does not fit our data.</b> We miss calls in the day (110 of 119), so the AI should be a backup ring during business hours.</li>
<li><b>Skip buying Mebbian.</b> Take its "company brain" idea: one approved fact file every Grok bot reads.</li>
</ol></div>

<h2>1. What the reel says</h2>
<img class="strip" src="keyframes_strip.jpg">
<table>
<tr><th>#</th><th>On screen list item</th><th>Spoken</th><th>Our version</th></tr>
{''.join(row(*r) for r in reel_rows)}
</table>
<div class="small">Caption: "10/10 ways to implement AI in construction. (Last one is the most important)". On screen title: "10/10 ways to use AI in construction (niche edition)".</div>

<h2>2. Ranking: impact vs effort</h2>
<table>
<tr><th>#</th><th>Idea</th><th>Impact</th><th>Effort</th><th>First step</th></tr>
{''.join(row(*r) for r in rank_rows)}
</table>

<h2>3. The ideas in detail</h2>
{''.join(idea_html(i) for i in ideas)}

<h2>4. What we left out because we already do it</h2>
<ul>
<li>After hours text back (being turned on, Dec 6 missed calls report).</li>
<li>One text reply inbox and reply tasks (📩 SMS REPLIES INBOX, live Dec 6).</li>
<li>Daily call grading by the sales coach, and the objection list.</li>
<li>Spanish texts handled by Eddie in Close.</li>
<li>Attorney fee clause review (reel DejqfnuBqSv, earlier today).</li>
</ul>

<h2>5. Sources and caveats</h2>
<ul>
<li>Lost deals: Close opportunities export Dec 7 (/workspace/revenue_30d_dec7/close_opps.json). 37 of 61 lost on Nov 30 look like a bulk cleanup.</li>
<li>Unsigned agreements: PandaDoc export Dec 7. A live re pull today was cut off by the connector, so the 47 of 64 is as of Dec 7.</li>
<li>Missed calls: missed calls deep dive, Dec 6 (/workspace/bw-reports/call-routing/).</li>
<li>Mebbian: mebbian.ai and the founder's LinkedIn post.</li>
<li>Nothing here has been built, sent or bought. Every idea waits for a pick.</li>
</ul>
<div class="small">Raw reel files on the box: /workspace/reel_Dfp-DYCB93o/ (reel.mp4, reel.info.json, transcript_corrected.txt, frames/).</div>
</div></body></html>'''
open('reel_Dfp-DYCB93o_dec8.html','w').write(h)
