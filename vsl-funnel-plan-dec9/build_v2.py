import html
BASE=open('/workspace/bw-reports/speed-to-lead/speed_to_lead_dec7.html').read().split('<style>')[1].split('</style>')[0]
CSS=BASE+'''
.pb{page-break-before:always}
.q{color:#fde68a;font-style:italic}
td b{color:#fff}
.ok{color:#4ade80;font-weight:700}.no{color:#f87171;font-weight:700}.pt{color:#fbbf24;font-weight:700}
img.s{max-height:300px;border:1px solid #243247;border-radius:8px}
.lock{border:1px solid #14532d;background:#0c1a12;border-radius:10px;padding:9px 12px;margin:8px 0}
.lock b{color:#86efac}
'''
def e(x): return html.escape(x)
H=[]
H.append(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>VSL lander funnel: what Steven asked for and the step by step change plan</title><style>{CSS}</style></head><body><div class="c">
<span class="badge">Biscayne Water</span><span class="badge">Wed Dec 9, 2026 · updated 9:50 PM ET</span><span class="badge">For Steven (HSM V3 #203025)</span><span class="badge">PLAN ONLY · nothing changed</span>
<h1>VSL landing page funnel: everything Steven asked for, and the step by step change plan</h1>
<div class="sub">Built from every text from Steven in HSM V3 and the Steven/AG/Grok chat, Nov 24 to Dec 9, plus the live pages fetched at 8:55 PM ET tonight. Steven's words are quoted exactly. Nothing was changed, deployed, published or submitted. Waiting for the go ✅.</div>

<div class="cards">
<div class="card"><div class="num">20</div><div class="lbl">numbered changes, grouped by page</div></div>
<div class="card"><div class="num g">1</div><div class="lbl">already done: mobile fit (video + button on one screen, Dec 8)</div></div>
<div class="card"><div class="num y">4</div><div class="lbl">decided tonight, ready on go (fold, form order, phone ask, thank you gate)</div></div>
<div class="card"><div class="num g">2</div><div class="lbl">conflicts settled by Steven at 9:43 PM (IG number, phone on page 1)</div></div>
<div class="card"><div class="num r">10</div><div class="lbl">open questions / conflicts still for Steven (section 4)</div></div>
</div>

<div class="lock"><b>LOCKED decisions so far</b>
<table><tr><th style="width:22%">Decided</th><th>What</th></tr>
<tr><td>Steven #203044, 8:54 PM ET</td><td><b>Form question order:</b> 1. zip code · 2. city or well · 3. what bugs you most · 4. when would you want it installed. "I like this order for the questions but let's remove the question 'can everyone who decides be at the visit'. Our setter can ask that." The decision maker question moves to the setter call script.</td></tr>
<tr><td>Steven #203191, 9:43 PM ET</td><td><b>Top banner off on every funnel page.</b> "get rid of those banners at the top of each page that are taking prime real estate." Pages that have the top strip ("Free in-home water tests" + (305) 846-7352) live tonight: <b>/vsl-lander</b> (the popup form step 1 and step 2 sit on top of this same page) and <b>/vsl-thank-you</b>. Checked and no strip: /quiz, /thank-you, /waterreport, go.biscaynewater.com.</td></tr>
<tr><td>Steven #203191, 9:43 PM ET</td><td><b>No phone number on the first page.</b> "Also do not include our phone number on that first page right after a lead clicks our ad link." So the lander shows no (305) 846-7352 at all: not in the strip, and not the "Rather talk? Call (305) 846-7352" line on the calendar screen inside the lander's popup.</td></tr>
<tr><td>Steven #203191, 9:43 PM ET</td><td><b>Instagram proof: "12,000 followers on Instagram"</b>, under the video next to the Google review bar.</td></tr>
</table>

<h2>1. TL;DR: the 5 biggest changes</h2>
<ol>
<li><b>Above the fold becomes HEADLINE / VIDEO / PROOF.</b> Remove the top "Free in-home water tests" strip, keep the headline, put a much bigger video right under it (no bullets), then the Google review bar plus Instagram follower stats.</li>
<li><b>Cut friction in the form.</b> Final order: zip, city or well, what bugs you most, when would you want it installed. Drop "can everyone who decides be at the visit" (setter asks it). Reword the install timing question.</li>
<li><b>Stop asking for the phone number twice.</b> The lander collects it in step 1, then Calendly asks again. Carry it over.</li>
<li><b>Thank you page: kill the "booked but NOT confirmed, watch to confirm" gate.</b> Plain thank you page with the VSL optional. The setter sends the thank you page VSL after they qualify.</li>
<li><b>Measure it.</b> Land to booked rate has to be 30% or more. If it is lower, "too much friction likely." Nobody has answered Steven's "What's our CTR?" yet.</li>
</ol>

<h2>2. Summary of what Steven asked for, by theme, with dates</h2>
<p class="small">Message dates are from the message ids (ET): #139xxx to #145xxx = Nov 24 to 25, #162xxx = Nov 30, #166xxx to #170xxx = Dec 1 to 2, #184xxx = Dec 5, #197xxx = Dec 8 evening, #199xxx to #201xxx = Dec 9 daytime, #202xxx to #203xxx = Dec 9 evening.</p>
''')

def theme(title, items):
    H.append(f'<h3 style="color:#fff;font-size:13px;margin:12px 0 4px">{e(title)}</h3><table><tr><th style="width:11%">When</th><th style="width:9%">Msg</th><th>Steven said</th></tr>')
    for w,m,t in items:
        H.append(f'<tr><td>{e(w)}</td><td>{e(m)}</td><td class="q">{e(t)}</td></tr>')
    H.append('</table>')

theme('A. Build the funnel: kill the Meta lead form, new lander', [
 ('Nov 24-25','#141215-141216','"need new funnel asap" / "meta lead forms" / "bye bye"'),
 ('Nov 24-25','#141220','"what do you guys need from me to help make that lander"'),
 ('Nov 24-25','#141227','"ACQ AI made the landing page copy and layout for us based on what they do and what they advise their customers to do. ill upload this to Vik in Slack and tag you guys"'),
 ('Nov 24-25','#141588','"Copy needs a turn of work but this is the outline of the funnel"'),
 ('Dec 1','#166973-166976','"Was that new funnel launched with the new creatives" / "We need that up asap" / "More friction on the front end = higher quality leads on the backend >>" / "This is the way bros"'),
 ('Dec 1','#166988-166998','"That is the god funnel" / "The video FAQs …" / "Also make sure you can select multiple things" / "On what bugs you most" / "Other than that and thank you page VSL this looks insane dude"'),
 ('Dec 1','#167868','"Where we at on new funnel + creatives. Do we want to launch today with 20% of the total budget?"'),
 ('Dec 1','#167901, #167923','"multiple choice on the what bugs you question" / "This will be the Chad funnel that they talk about for centuries in home services"'),
])
theme('B. VSLs and the thank you page', [
 ('Nov 24-25','#139251-139252','"Doug - are the VSLs ready?" / "I want to add them to our auto text message sequence"'),
 ('Nov 25','#142134-142140','"Pre sales VSL" / "Add to auto SMS / Email" / "Give them a reason to click on that" / "For New-Leads"'),
 ('Nov 25','#145583, #145785','"Also AG can we make that pre sales VSL into an unlisted YT video" / "This is everything. We need to VSL maxx"'),
 ('Dec 1-2','#167882, #167906','"Does it send you to the thank you page VSL ?" / "Yeah let\'s get that thank you page VSL and we chilling"'),
 ('Dec 2','#170652-170663','"15 year tank and valve warranty*" / "Don\'t we need a thank you page VSL" / "NVM" / "\'Thank you for inviting us in your home\'" / "The redirect is solid. Loads for a little too long but I don\'t think people will notice. If we could get that down a little bit that\'d be good. Can\'t be having people click off"'),
 ('Dec 2','#174351-174353','"AG and Grok can you make this as an unlisted YT video link" / "This is not the pre sales VSL" / "It\'s the in home IPAD one"'),
 ('Dec 5','#184814-184819','"We need more VSLs family" / "Before the first convo" / "Before the second convo" / "After the 2nd convo"'),
 ('Dec 8','#197822','"Ask ACQ AI where it suggests we put VSLs (setter / in home closer model) / and what each VSL should include and why / and what purpose it serves throughout the funnel / and when auto SMS / emails should send the same VSL to someone in case they missed it / VSL SANDWICH MAXXING"'),
 ('Dec 9','#200893, #201107','"And VSL placements" / "More proof in VSLs"'),
])
theme('C. Scale it, track it, route it', [
 ('Dec 2','#170061','"we also need a sub agent who\'s sole job is to make sure Close CRM, Cortana, and Meta are all synced. This is how we train our new pixel."'),
 ('Dec 5','#184876-184940','"can you double check that 20% of our total as spend is being ran to our new VSL sales funnel instead of a Meta lead form?" / "We can\'t have any tech issues while we are training our new pixel" / "the old pixel is done. It\'s dead. We only use the new pixel now" / "anyone who fills out the VSL lander page gets routed in there"'),
 ('Dec 8','#197885-197890','"how do we set up an automation that dials Amanda\'s phone the second a new lead fills out the form" / "Why are we not spending more on the VSL funnel" / "Fuck the meta lead form"'),
 ('Dec 8','#197903, #197916','"I\'ll have multiple ACQ advisors look at the VSL funnel and give feedback" / "If they say fuck yeah that\'s money" / "We go all in"'),
 ('Dec 9','#199455-199464','"Doug I think a helpful meeting ... you showing them what ads we are running and what funnels we are running" / "It has to be uniform throughout. We need to make it easy as fuck to by from us by being very clear" / "Our messaging everywhere needs to be congruent / Discrepancies confuse buyers / Confused buyers don\'t buy"'),
 ('Dec 9','#199530, voice #199737','"Grok make sure these leads from this funnel only get touted to Amanda . Nobody else." Voice note: only Amanda, SMS + email + Slack reminders kept, no other rep can see or call them in Close.'),
])
theme('D. Tonight: ACQ advisor feedback on the lander (Dec 9, 8:00 to 8:54 PM ET)', [
 ('Dec 9 PM','#202203-202218','"Got feedback on above the fold" (photo) / "Remove that top little line strip that says free in home tests . Taking up prime real estate for no good reason" / "Keep headline" / "Video under headline not those bullet points" / "Also make the video bigger" / "So it takes up more space" / "Then we need the proof Google review bar above the fold" / "And maybe add some insta follower stats there to flex even more" / "HEADLINE / VIDEO / PROOF" / "that\'s what goes above the fold"'),
 ('Dec 9 PM','#202472-202486','"He said remove these questions because they assume the person is ready for an install right then and there" (2 photos) / "The when you wanna install question" / "And the can everyone be at the visit" / "He didn\'t really watch the VSL so take that with a grain of salt" / "He said to run super TOF ads" / "Like PFA report" / "Cheap ass leads then ee take them through a custom landing page based on the ad" / "He\'s saying match the content in the ad with the landing page you take them to" / "It\'s gotta be congruent"'),
 ('Dec 9 PM','#202762-202791','"Land to booked rate minimum 30%" / "Start with lower friction" / "Setter calls and sends thank you page VSL" / "Nurture sequence 3 days" / "24 hours before"'),
 ('Dec 9 PM','#202842','"2 hour before / Text at time of the appointment"'),
 ('Dec 9 PM','#202906-202919','"VSL: Zip code / City or well / What bugs you most / Can everyone who decides be at the visit / When would you want it installed" / "We can leave it for now just switch the words up" / "What\'s our CTR ? This guy said land (landed on landing page) to book (booked a calendar slot) should be 30% minimum" / "If it\'s less than that, too much friction likely"'),
 ('Dec 9 PM','#202924','"Remove this part where we ask for the number again. It\'s redundant and we can assume these people are from US" (photo)'),
 ('Dec 9 PM','#203006, #203024','(photo) / "Giving them an un neccesary extra step / task / Let\'s just send them to a normal thank you page VSL if they choose to watch cool, if not our setter can send them the VSL after they qualify"'),
 ('Dec 9 8:54 PM','#203044','"I like this order for the questions but let\'s remove the question \'can everyone who decides be at the visit\'. Our setter can ask that."  → LOCKED, see top.'),
])

H.append('''<p class="small"><b>What I could not open:</b> the photos in #202203, #202472 (2), #202924 and #203006 (the image links need a ZeroSettle API token I do not have through the connector), and Steven's voice notes #139471, #142492, #142494, #174537, #182351, #184410 and #199517. Everything above is from his typed text, his captions and the live pages. Steven's Dec 8 to 9 voice note #199737 was already transcribed.</p>

<h2 class="pb">3. Step by step change list (nothing below has been done, waiting for the go)</h2>
<p class="small">Who: <b>Grok</b> = does the edit and QA. <b>Viktor</b> = any branded design or logo work (Grok gives him copy, a prompt and a rough layout idea only). <b>Owners</b> = AG / Doug / Steven decide or supply. Status is checked against the live pages fetched Dec 9, 8:55 PM ET.</p>
<img class="s" src="live_fold_m390_dec9.png" alt="live fold"><div class="small">Live /vsl-lander on a 390 px phone tonight: strip, eyebrow, 3 bullets, video only 247 px wide, Google rating is below the button and off screen.</div>
''')

rows=[]
def r(n,page,what,why,who,status,cls='no'):
    rows.append((n,page,what,why,who,status,cls))

# lander fold
r(1,'EVERY funnel page · top','Remove the top banner/strip ("Free in-home water tests" + (305) 846-7352) from <b>/vsl-lander</b> (the step 1 and step 2 popup form is on this same page) and from <b>/vsl-thank-you</b>. Also remove every phone number from the lander: the strip number and the "Rather talk? Call (305) 846-7352" line on the calendar screen in the lander popup. <b>DECIDED #203191.</b>','"Remove that top little line strip that says free in home tests . Taking up prime real estate for no good reason" #202204','Grok','NOT STARTED. Live: strip is still there, 34 px tall at the top on a phone.')
r(2,'/vsl-lander · hero','Keep the headline "What\'s hiding in your tap water?". Take the 3 pain bullets out of the fold. I will not delete the lines: they move further down the page (for example the 3 steps section) so the copy is kept.','"Keep headline" #202205 / "Video under headline not those bullet points" #202206','Grok','NOT STARTED. Live: 3 bullets sit between the headline and the video.')
r(3,'/vsl-lander · hero','Make the video much bigger, full width of the phone, directly under the headline.','"Also make the video bigger" #202207 / "So it takes up more space" #202208','Grok (design stays as is; no new branding)','NOT STARTED. Live: video is 247 px wide on a 390 px phone.')
r(4,'/vsl-lander · hero','Put proof right under the video: the Google review bar (5.0 stars, 92 Google reviews) plus the Instagram proof, worded <b>"12,000 followers on Instagram"</b> (Steven #203191). Order on the fold: HEADLINE / VIDEO / PROOF.','"Then we need the proof Google review bar above the fold" #202214 / "And maybe add some insta follower stats there to flex even more" #202216 / "HEADLINE / VIDEO / PROOF" #202217','Grok builds. Number decided by Steven: 12,000. Viktor only if a new branded badge is wanted.','NOT STARTED. Live: the review bar is under the button, below the fold. No Instagram stats exist on the page.')
r(5,'/vsl-lander · hero','Decide where the book button goes (see question 4) and re-test the fold at 360, 375, 390, 414 and desktop so video + proof (+ button) fit.','The team (#198544): "the button needs to be under the VSL but just have the VSL and button all able to be seen without scrolling"','Grok','PARTLY DONE. Dec 8 fix put the video and button on one screen (#198558). Needs a redo with the bigger video and the proof row.','pt')
# form
r(6,'/vsl-lander · popup step 2','Rebuild step 2 to exactly 4 questions in this order: 1 zip code, 2 city or well, 3 what bugs you most (still multi-select), 4 when would you want it installed.','"I like this order for the questions" #203044 / "Also make sure you can select multiple things / On what bugs you most" #166994-166996','Grok','NOT STARTED, decided. Live order: own a single-family home, ZIP, when installed, what bugs you, can everyone who decides be there, city or well.')
r(7,'/vsl-lander · popup step 2','Remove "Can everyone who decides be at the visit?" from the form and add it to the setter call script and confirmation text instead. Also stop sending the decision_makers field to Close and Slack.','"let\'s remove the question \'can everyone who decides be at the visit\'. Our setter can ask that." #203044','Grok (form, Close mapping) + Grok drafts the script line for Steven to approve; Amanda uses it','NOT STARTED, decided.')
r(8,'/vsl-lander · popup step 2','Reword the install timing question and its answers so it does not assume they are ready to install now. Keep the question (it is in the locked list). I will propose 2 or 3 wordings for Steven to pick.','"He said remove these questions because they assume the person is ready for an install right then and there" #202472 then "We can leave it for now just switch the words up" #202910','Grok drafts words, Steven picks','NOT STARTED. Live wording: "When do you want it installed?" with This week / Within 30 days / 1 to 3 months / Just researching.')
r(9,'/vsl-lander · popup','Remove the redundant phone ask. Step 1 already takes the mobile number, then Calendly asks again. Pass the phone into the Calendly screen (prefill) or drop that Calendly question, and default the country to US. Check the Close lead still gets the phone.','"Remove this part where we ask for the number again. It\'s redundant and we can assume these people are from US" #202924. Earlier: "a lot of these people book on Calendly but there no phone number attached" #148342','Grok + owners (Calendly admin)','NOT STARTED. Live code passes only name and email to Calendly, not the phone.')
r(10,'Form qualification logic','After the question changes, re-check what counts as qualified. Today fit = owns a single-family home + ZIP in range + not "Just researching". The Meta Lead event fires only on a qualified step 2 submit, so removing or rewording questions changes what trains the pixel. Get Steven or AG to confirm the rule before it ships.','"We can\'t have any tech issues while we are training our new pixel" #184899','Grok proposes, owners confirm','NOT STARTED.')
# thank you
r(11,'/vsl-thank-you','Remove the "booked but NOT confirmed" gate: the 75% progress bar, "Please watch this short video to confirm your appointment" and "Tap to play & confirm". Make it a normal thank you page; the VSL stays on it, optional.','"Giving them an un neccesary extra step / task / Let\'s just send them to a normal thank you page VSL if they choose to watch cool" #203024','Grok (text + logic only; any new visual goes to Viktor)','NOT STARTED. Live: page says "Your appointment is booked, but NOT confirmed" and confirms after the video plays.')
r(12,'Setter script + Close','Setter calls after qualifying, books, and sends the thank you page VSL link by text. Add the decision maker question and the "everyone who decides is there" ask to the same call.','"Setter calls and sends thank you page VSL" #202784 / "if not our setter can send them the VSL after they qualify" #203024','Grok drafts script + Close SMS template for approval. Amanda runs it.','NOT STARTED.')
r(13,'Nurture + reminders','Build the nurture sequence: 3 days of nurture, a text 24 hours before, 2 hours before, and a text at the time of the appointment.','"Nurture sequence 3 days / 24 hours before" #202785-202786 / "2 hour before / Text at time of the appointment" #202842','Grok drafts exact copy for Steven to approve first; then builds in Close','NOT STARTED in this form. Today reminders are 24h, 12h and 3h (set Nov 24). See question 7.','pt')
r(14,'/vsl-thank-you','Change "10-year tank & valve warranty" to 15 years (with the asterisk Steven used).','"15 year tank and valve warranty*" #170652. AG also confirmed 15 years, update everywhere (open items #164800).','Grok','NOT STARTED. Live thank you page still says 10-year.')
r(15,'/vsl-thank-you','Speed up the redirect and page load.','"Loads for a little too long ... Can\'t be having people click off" #170663','Grok','UNKNOWN. Needs a fresh timing test.','pt')
# VSL + congruence
r(16,'Lander VSL (video itself)','Add more proof inside the VSLs. Apply the ACQ Dec 8 edits to the lander VSL: move the 2,575x PFAS line from 3:20 into the first 30 seconds, replace "someone from our team is going to reach out" with "tap the button right below this video and book...", add a mid-roll CTA. A reshoot or re-cut is needed.','"More proof in VSLs" #201107. ACQ verdict in HSM #198053.','Owners reshoot or re-cut (Doug/AG). Grok writes the lines and proof list. Viktor only for branding.','NOT STARTED. Live VSL (4:50) still says "Someone from our team is going to reach out" at 4:07. ACQ fixes 1, 2, 3 and 5 were never approved (only fix 4, mobile, was).')
r(17,'Offer name (page + ads)','ACQ also said "free water test" is what every Florida company says and to rename it "Floridian Home Water Checkup". Not decided. Hold until Steven says yes or no.','HSM #198053 item 2','Steven decides','WAITING ON STEVEN.','pt')
r(18,'Ads to lander','Make each ad match its landing page ("congruent"): super top of funnel ads like a PFAS report, cheap leads, then a custom lander built from the ad. Keep one promise everywhere: free in-home water test.','"match the content in the ad with the landing page you take them to" #202484 / "It\'s gotta be congruent" #202486 / "Our messaging everywhere needs to be congruent" #199464','Owners pick ads, Grok builds lander variants, Viktor for any new branded design','PARTLY DONE. Dec 9: I paused 3 ads that said "no home visits" (#199450). About 11 more ads that said "over the phone" were flagged and still need a pass.','pt')
r(19,'Measurement','Answer "What\'s our CTR?" with the real land to booked rate (landing page views to Calendly bookings), last 7 and 14 days, by ad. Target 30% or more. If lower, cut friction further.','"land (landed on landing page) to book (booked a calendar slot) should be 30% minimum" #202917 / "too much friction likely" #202919','Grok (GA4 and Meta numbers)','NOT STARTED. Steven\'s #202917 is unanswered. Dec 5 data point: about $200 per booked appointment (#184808).')
r(20,'Release + safety','One deploy after Steven\'s go, with before/after screenshots, a test lead sent only to a private test channel (never the rep Slack channels), a check that Cortana, the new pixel and Close still get the lead and the booking, and a rollback ready.','Standing rules: test leads never post in rep channels; new pixel only; Cortana sync (#170061)','Grok','NOT STARTED. Routing, partial leads and Cortana lead events were already done (Dec 5 to 7) and must keep working.')

H.append('<table><tr><th style="width:3%">#</th><th style="width:12%">Where</th><th style="width:30%">What to change</th><th style="width:24%">Why (his words)</th><th style="width:13%">Who</th><th style="width:18%">Status (proof)</th></tr>')
for n,page,what,why,who,status,cls in rows:
    H.append(f'<tr><td><b>{n}</b></td><td>{page}</td><td>{what}</td><td class="q">{why}</td><td>{who}</td><td class="{cls}">{status}</td></tr>')
H.append('</table>')

H.append('''<h3 style="color:#fff;font-size:13px;margin:12px 0 4px">Already done earlier (keep working, do not break)</h3>
<table><tr><th>Item</th><th>Proof</th></tr>
<tr><td>Mobile: video and button fit on one screen</td><td>Live Dec 8, HSM #198558</td></tr>
<tr><td>Google reviews count 92 on lander and thank you page</td><td>HSM #198593; live pages show 92 tonight</td></tr>
<tr><td>Lander leads go only to Amanda in #in-home-appointments; partial leads only tag Amanda</td><td>HSM #199539, #185051</td></tr>
<tr><td>New pixel only on every page; old pixel removed</td><td>HSM #185021</td></tr>
<tr><td>Cortana gets a Lead for each lander lead (zap 01a24dc3), lander booking tracking fix live</td><td>Dec 6 to 7 (commit 6e416ac). Quiz and website forms still have the gap.</td></tr>
<tr><td>Hard rule: the "Before Your Appointment" video is never sent before the visit; only the rep plays it in the home</td><td>Steven Dec 7</td></tr>
</table>

<h2 class="pb">4. Conflicts and open questions between his texts (2 resolved, 10 still open)</h2>
<table><tr><th style="width:3%">#</th><th style="width:30%">Conflict or question</th><th>What he said</th><th style="width:26%">My suggestion</th></tr>
<tr><td>1</td><td><b>Friction: more or less?</b></td><td class="q">Dec 1: "More friction on the front end = higher quality leads on the backend" (#166975). ACQ Dec 8: keep the 2 step qualifier, "good friction". Tonight: "Start with lower friction" (#202770) and "If it\'s less than that, too much friction likely" (#202919).</td><td>Do the tonight cuts (items 6 to 9), then judge by the 30% land to book rate.</td></tr>
<tr><td>2</td><td><b>Install timing question: remove or keep?</b></td><td class="q">"remove these questions... The when you wanna install question" (#202472-202473), then "We can leave it for now just switch the words up" (#202910), then it is in the locked 4 (#203044).</td><td>Treated as keep, reworded. Please pick one of my 2 or 3 wordings.</td></tr>
<tr><td>3</td><td><b>Homeowner question is not in the locked order</b></td><td class="q">The locked 4 do not include "Do you own a single-family home in South Florida?". It is part of today\'s qualified rule.</td><td>Keep it as a first yes/no tap or drop it? Needs a yes or no.</td></tr>
<tr><td>4</td><td><b>Where does the book button go?</b></td><td class="q">Steven: "HEADLINE / VIDEO / PROOF" (#202217). Team, Dec 8: "the button needs to be under the VSL" and all visible without scrolling (#198544).</td><td>Headline, big video, then one compact line of proof and the button together. Needs OK.</td></tr>
<tr><td>5</td><td><b>Eyebrow and "Watch before you buy a water system" line</b></td><td class="q">He only named the strip and the bullets.</td><td>Keep both unless told otherwise (they are small).</td></tr>
<tr><td>6</td><td><b>Phone on Calendly</b></td><td class="q">Dec 2: bookings with "no phone number attached" (#148342). Tonight: remove the second ask (#202924).</td><td>Prefill the phone so it is not asked twice and not lost.</td></tr>
<tr><td>7</td><td><b>Reminder times</b></td><td class="q">Tonight: 24 hours, 2 hours, and at appointment time (#202786, #202842). Live since Nov 24: 24h, 12h, 3h plus night before and morning of confirm calls.</td><td>Replace with the new 3, or add 2h and at-time? Needs a pick.</td></tr>
<tr><td>8</td><td><b>Which VSL does the setter send?</b></td><td class="q">Tonight: the "thank you page VSL" (#202784, #203024). Nov 25 and Dec 7: the 5 minute pre sales VSL (#145583, #197588). Dec 2: the iPad in home one is a different video (#174352).</td><td>Thank you page VSL for new leads after qualify; pre sales VSL for the 3 day nurture. Confirm.</td></tr>
<tr><td>9</td><td><b>"Booked but NOT confirmed" page</b></td><td class="q">Dec 2 he loved it ("We lit", #170659). Tonight: remove, it is an extra step (#203024).</td><td>Latest wins: remove it.</td></tr>
<tr><td>10</td><td><b class="ok">RESOLVED: Instagram stats</b></td><td class="q">"maybe add some insta follower stats" (#202216).</td><td>Steven #203191: "Grok - 12,000 followers on Instagram". Proof reads "12,000 followers on Instagram".</td></tr>
<tr><td>11</td><td><b class="ok">RESOLVED: phone on page 1</b></td><td class="q">The strip was the only tap to call number above the fold.</td><td>Steven #203191: "do not include our phone number on that first page". No phone on the lander. Open small point: keep the phone on the thank you page (after booking)? Needs a one word answer.</td></tr>
<tr><td>12</td><td><b>Advisor caveat</b></td><td class="q">"He didn\'t really watch the VSL so take that with a grain of salt" (#202480).</td><td>Apply the structure changes, but still check the VSL edits with ACQ.</td></tr>
</table>

<h2>5. What happens on your go ✅</h2>
<ol>
<li>I answer the open questions in section 4 with your picks, and send you the 2 or 3 wordings for the install question and the setter line for the decision maker question.</li>
<li>I make items 1 to 9, 11, 14 in one version, screenshot before and after on phone and desktop, and send it to you before it goes live (unless you say push live).</li>
<li>Items 12, 13 (setter script and sequences) come as exact copy first, nothing sends until you read it.</li>
<li>Item 16 needs Doug or AG to re-cut the VSL. Viktor only gets involved if you want new branded visuals.</li>
</ol>
</div></div></body></html>''')
open('vsl_funnel_plan_dec9.html','w').write('\n'.join(H))
print('ok')
