import html
CSS=open('/workspace/bw-reports/speed-to-lead/speed_to_lead_dec7.html').read().split('<style>')[1].split('</style>')[0]
D='<span class="tag t-ok">DONE</span>';P='<span class="tag t-info">IN PROGRESS</span>';N='<span class="tag t-bad">NOT STARTED</span>';B='<span class="tag t-unk">BLOCKED / WAITING</span>'
G='<span class="tag t-info">GROK</span>'
# (task, owner, deadline, source, status, grok, evidence)
LA=[
("P&amp;L deep dive on the dream team call","Steven, Doug, AG","Dec 7 call","Steven #187308 (Dec 6): \"P&amp;L deep dive tomorrow during dream team\"",N,"","No P&amp;L doc, deck or Slack post found since Dec 6 (Drive and Slack searched). No proof it happened."),
("Make Grok run every department: connect all systems, right logic from day 1","AG researches, Grok builds","none stated","Steven #187308 and #187311: \"connect every single department together... It can literally handle all of our admin\"",P,G,"AG #196025 to #196033 (Dec 8): \"2 more tweaks and ima give yall access... connected to literally everything with API's... has GrokBot in it\". Steven asked how we make sure it is accurate (#196028), no answer yet."),
("Work through the open items list on the call","Steven, Doug, AG","Dec 7 call","Steven #190281: \"let's work through this list on the meeting\" (list = Grok's #190200, 20 items, section B)",P,G,"Items in section B: 1 of 20 done, 5 in progress, 3 blocked on a decision or approval, 11 not started."),
("Put the apps on David's iPad and add 5G / LTE before handing it to the rep","AG","Dec 7 to 8 (iPad to warehouse 8 AM Dec 8)","Steven #194985: \"did you add the apps to the iPad like we discussed in the meeting\"",P,"","AG #194989: iPad is WiFi only, \"we have to buy a plan\"; AG #194997 \"my bad I should've done that\". Steven #195011 \"I'm on it\" (Starlink). Not confirmed done. Grok's earlier rec: T-Mobile hotspot plan."),
]
LB=[
("Metricool: fresh connect link, approve BW YouTube and Facebook","AG, Doug","none","#190200 item 1",N,"","Open since Nov 23. Tracker: no fresh link used."),
("Meta custom audience terms (or OK to leave VD_Whitelisting_Doug)","AG, Doug","none","#190200 item 2",N,"","Open since Nov 23."),
("Turn on Conversion Leads for the High AOV pixel in Events Manager","AG","none","#190200 item 3",N,"","Open since Nov 22."),
("Palm Beach AEO pages yes or no","AG","none","#190200 item 4",N,"","Open since Nov 22. Warranty half was answered (15 years)."),
("Foreplay: keep or cancel ($175/mo after trial)","AG","trial ended about Nov 29","#190200 item 5",N,"","Open since Nov 22. Still billing risk."),
("786 807 8273 as Amanda's primary and shared number in Close","Amanda, Close Support","none","#190200 item 6",N,"","Tracker: still personal to Amanda, texts still from 3955."),
("Rotate the HCP API key in the Sold zap","AG","none","#190200 item 7",N,"","Open since Nov 22. No proof of rotation."),
("Eddie commission dashboard","Grok, AG","none","#190200 item 8",P,G,"Dashboard is up (#190942): 4 paid sales at 10% = $1,789.60 plus $309.52 override. Payout history blocked until Viktor has Mercury again."),
("Fortunato reply: Lex confirms 15 yr warranty, brass ws1.5, carbon size, NSF 58 RO","Lex, Grok","none","#190200 item 9",N,G,"Open since Dec 1. No reply sent to the customer found."),
("Spanish value add touches for Luciano","AG says \"build it\"","none","#190200 item 10",B,"","Waiting on AG's go."),
("Call Leo: deposit and FloPlus tracking","AG","\"today\" (Dec 7)","#190200 item 11; AG #190583 and #190584",P,"","AG talked to Leo Dec 7. No tracking number: Leo to ask Pentair and call back. Doug asked for a confirm date (#190572), none given."),
("15 yr warranty everywhere, move the STOP line in SMS","Grok","none","#190200 item 12; Steven #180498",P,G,"STOP line removed from follow-ups, kept on first text, tested (#195596, #195599). Close texts and emails already say 15 years. Website 15 year update is built, waits on a Cloudflare OK."),
("Scheduling system for confirmed installs and in homes","AG","\"asap\" (AG: \"built today\" Dec 4)","#190200 item 13; AG #182325",N,"","Open 4 days. Grok sent a Claude Code prompt (#182361). No build shown."),
("30 day written non renewal notice to David and Stryker","AG, Doug","30 days before renewal","#190200 item 14; Doug #181667",N,"","No notice sent that I can find."),
("Add Doug to company Claude and Grok business accounts","AG","none","#190200 item 15",P,"","AG #196025 (Dec 8): \"2 more tweaks and ima give yall access\"."),
("Connect VSL funnel bookings to Cortana","AG, Grok","none","#190200 item 16; AG #186649",P,G,"Cortana side done (#190942). Lander goes live once AG OKs Cloudflare and picks qualified only or all leads."),
("In home closer listing live on Indeed","AG, Doug","none","#190200 item 17",D,"","Live and sponsored (~$56/day, #190407). Applicants arriving: Steven #195979, AG #195988 (Meta leads)."),
("Are \"water\" commenters going to the right lander?","AG","none","#190200 item 18; Doug #188130",N,"","No answer to Doug found."),
("HEPA vacuum and N95s to the warehouse","Grok","none","#190200 item 19; AG #181570",B,G,"Not ordered. Needs AG's OK and quantity (Ridgid 14 gal HEPA $478, 3M 8210 box of 20 $21)."),
("Matt and Eddie roles for predictive dialer caller ID","Grok","none","#190200 item 20; Steven #185282",B,G,"Close cannot do predictive plus hidden in home leads (#190998). Role not changed. Waiting on Steven to pick one."),
]
LC=[
("Restore Viktor's access to Mercury","AG, Grok","none","Steven #190305 (Dec 7)",N,G,"No confirmation. Blocks Eddie payout history and bank checks."),
("Order tanks for the Floridians","AG","none","AG #190595; Doug #190590",N,"","Open. AG: cash was tight, \"we gotta order tanks\"."),
("Did we pay Leo for the 1.5 in tanks?","AG","none","Doug #190010",P,G,"Supplier check (#196070): we paid Leo $43,609 in 15 payments since Oct 21; 54 units paid Nov 12. Tank line not split out yet."),
("Pay Josh $10k","Doug","Dec 7 \"today\"","Doug #190542, #190590",D,"","AG #195018: \"close to 30k including paying Josh\". Doug paid by ACH (#195860)."),
("PipeBoard $99 plan, connect Grok, ACQ Meta ads playbook, run ads","Grok","none","AG #192876",B,G,"Waiting on the card Secure Form."),
("Test the fal HappyWan post","Grok","\"today\" (Dec 8)","Doug #194927; AG #194992",B,G,"No FAL key. FAL_KEY secret requested, nothing posted."),
("Duplicate the in home closer listing on ZipRecruiter","Grok","none","AG #196000 (Dec 8)",N,G,"Asked 1:00 PM today. No work or reply found."),
("Flex Net 60 card application","Grok, AG","Friday payroll (will not help)","AG #195872 \"fill this out\"",B,G,"Prepped. Needs who signs (asked in HSM V3), a signer SSN form and a Plaid link. Flex takes 1 to 30 days."),
("Bookkeeping agent: optimize every day, track every expense line","Grok","daily, no days off","Steven #196038 (Dec 8)",P,G,"Acked #196050. Ongoing daily job."),
("Supplier and COGS scan versus Leo","Grok","none","Steven #195917, #195952",P,G,"First pass sent #196070. Dealer quotes (Nelsen, US Water Systems, Coast Pump) still to do."),
("Keep Amanda's line rotation reminders going and fix her caller ID slips","Grok","every 10 min, Mon to Sat","Steven #195920",D,G,"Live: rotation and 7:30 AM health routines on; fixed M1 fallback at #196047. Ongoing."),
]
def rows(L):
    o=''
    for i,(t,ow,dl,src,st,g,ev) in enumerate(L,1):
        o+=f'<tr><td>{i}</td><td><b>{t}</b></td><td>{ow}</td><td>{dl}</td><td>{src}</td><td>{st}</td><td>{g}</td><td>{ev}</td></tr>'
    return o
def tbl(L): return '<table><tr><th>#</th><th style="width:19%">Task</th><th>Owner</th><th>Deadline</th><th style="width:17%">Source</th><th>Status</th><th>Grok</th><th style="width:28%">Evidence</th></tr>'+rows(L)+'</table>'
allL=LA+LB+LC
cnt=lambda s,L:sum(1 for x in L if s in x[4])
grok=sum(1 for x in allL if x[5])
h=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Biscayne Water: Dream team tasks, Dec 7</title><style>{CSS}</style></head><body><div class="c">
<span class="badge">Biscayne Water</span><span class="badge">Dream team, Mon Dec 7, 2026</span><span class="badge">Read only</span>
<h1>Dream team call, Dec 7: key tasks and where each one stands</h1>
<div class="sub">For Steven (HSM V3 #196015). Statuses checked Tue Dec 8, about 1:30 PM ET, against the HSM V3 and ops chats (to #196070), Slack, Drive, Gmail and the open items tracker (updated 10:06 AM ET). Nothing was sent or changed to build this.</div>
<div class="box red"><b>Read this first: there is no transcript, Gemini notes email or recording of the Dec 7 call.</b> I searched info@biscaynewater.com (the only inbox on the Gmail connector) including spam and trash, Drive (docs, recordings, anything modified since Dec 6) and Slack, and there is nothing. The last Gemini notes in the inbox are Nov 9 and Nov 16 (Dream Team) and Dec 3 (Daily Sales Team Training). Doug's Dec 2 invite moved Dream team call to a weekly Thursday 12 to 1 on Meet yvj-fmhp-rcx, so Monday looks ad hoc. Gemini notes go to the person who runs the recording, so if Doug or Steven recorded it, the notes are in their mailbox, not info@.<br><br>So the list below is <b>rebuilt from the chat trail</b>, not from what was said on the call. Every row cites a message id. The deadline column says "none" where nobody gave one. <b>To make it exact, forward the Gemini notes email to info@ or tell me what else was agreed.</b></div>
<div class="cards">
<div class="card"><div class="num">{len(allL)}</div><div class="lbl">tasks tracked</div></div>
<div class="card"><div class="num g">{cnt("DONE",allL)}</div><div class="lbl">done with proof</div></div>
<div class="card"><div class="num y">{cnt("IN PROGRESS",allL)}</div><div class="lbl">in progress</div></div>
<div class="card"><div class="num r">{cnt("NOT STARTED",allL)}</div><div class="lbl">not started</div></div>
<div class="card"><div class="num y">{cnt("BLOCKED",allL)}</div><div class="lbl">blocked or waiting on someone</div></div>
<div class="card"><div class="num">{grok}</div><div class="lbl">are Grok's</div></div>
</div>
<h2>Proof the call happened</h2>
<ul><li>Steven #187308 (Dec 6): "P&amp;L deep dive tomorrow during dream team. Let's talk about getting G-rok actually implemented in our business."</li>
<li>Steven #190281 (Dec 7): "boys let's work through this list on the meeting. we have a bunch of pending items" (reply to Grok's 20 item list #190200).</li>
<li>Steven #194985 (Dec 8): "did you add the apps to the iPad like we discussed in the meeting".</li>
<li>Doug #190294 (Dec 7): "I talked to Lex this morning." AG #190498: "I was just on the phone with Lex for an hour."</li></ul>
<h2>A. Called out as meeting items</h2>{tbl(LA)}
<h2>B. The 20 item open list that was the agenda (#190200)</h2>{tbl(LB)}
<h2>C. New asks since the call (Dec 7 to 8)</h2>{tbl(LC)}
<h2>What Grok does next</h2>
<ol><li><b>Grok owns now, no one blocking:</b> Fortunato reply, ZipRecruiter listing, supplier dealer quotes, Viktor Mercury restore (with AG), bookkeeping daily run, website 15 year update (needs Cloudflare OK).</li>
<li><b>Grok is blocked on one answer each:</b> HEPA and N95 (AG OK and qty), Matt and Eddie roles (Steven: predictive or hidden in home leads), PipeBoard (card form), fal test (FAL_KEY), Flex Net 60 (who signs).</li>
<li><b>Waiting on AG:</b> Metricool, Meta terms, Conversion Leads, Palm Beach pages, Foreplay, HCP key, scheduling system, water commenters, Luciano touches, tanks, iPad plan.</li>
<li><b>Waiting on Doug and AG:</b> the David and Stryker non renewal notice.</li></ol>
<div class="small">Sources: Gmail info@biscaynewater.com; Google Drive; Slack search; ZeroSettle HSM V3 and ops threads; /workspace/hsm-tracker/open_items.md; Close and HCP evidence quoted from tracker notes (no new writes). Statuses move fast, so treat this as of 1:30 PM ET Dec 8.</div>
</div></body></html>'''
open('dream_team_tasks_dec7.html','w').write(h)
print(len(allL),cnt("DONE",allL),cnt("IN PROGRESS",allL),cnt("NOT STARTED",allL),cnt("BLOCKED",allL),grok)
