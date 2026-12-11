import re
css=open('/workspace/bw-reports/hormozi-vsl-dec11/index.html').read()
css=css[css.find('<style>'):css.find('</style>')+8]
H=f"""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>ACQ VSL Masterclass vs our customer journey, Dec 11</title>{css}
<style>td.c{{white-space:nowrap;font-weight:700}} .tag{{font-size:9.5px;color:#94a3b8}}</style><body>
<h1>ACQ VSL Masterclass: where VSLs go in our customer journey, and how ours grade</h1>
<div class=sub>Biscayne Water · for Steven, Doug and Alex · Fri Dec 11, 2026 (ET) · source: ACQ Vantage Skool, Classroom › Fast ROI › Marketing › <b>🔴 VSL Masterclass</b> (Alex Hormozi, 47:32 Loom, posted May 20 as "VSLs Training"), read in full from the lesson's own transcript (275 timestamped lines, 22 chapters) · our videos transcribed from the site's own video files and YouTube captions</div>

<div class=box><b>The short version</b><ol>
<li><b>The rule:</b> a VSL goes "before every customer interaction that is repeated between customers" [Record the Repeated Part, 06:00]. Each one sells only the next step: "you're selling schedule and then you're selling show and then you're selling offer" [Sell the Schedule, the Show, Then the Offer, 28:56]. He names home services directly: "before they come out in person, we want to make sure that they watch a VSL" [Sandwich Every Sales Call, 14:20].</li>
<li><b>We have 10 VSLs in the funnel</b> (plus 9 FAQ shorts and 8 customer call clips). Coverage is better than most: a cold VSL on the lander, 4 avatar VSLs on the quiz, a pre-visit VSL, an in-home VSL and a post-sale welcome VSL.</li>
<li><b>The biggest problem is mismatch, not missing videos.</b> 6 of our 10 still sell the old phone-consult model ("we handle consultations over the phone", "no kitchen table") and old numbers ($3,492, $3,200, $99/mo, "lifetime" warranty), while we now sell a free in-home test. A VSL that promises one thing and then a rep shows up at the house breaks the frame it's meant to set.</li>
<li><b>The booked-lead video is the wrong one.</b> The 24-hour text and the Doug confirmation email link youtu.be/yiJ_DuuLkyw, which is the same 4:50 cold lander VSL. It tells a lead who already booked to "pick up our call" or "click the button to schedule", and has 13 YouTube views. The masterclass says each later VSL must answer the next step's questions [Sandwich Every Sales Call Between VSLs, 12:30 to 12:46].</li>
<li><b>Biggest gap: no VSL after an unsold visit.</b> That's the "think about it" or "getting other quotes" stage, the closest one to money. The masterclass covers exactly this: a second VSL before the second conversation [12:40], and changing the scale off price [Three Estimates? Stop Being Apples to Apples, 42:04 to 43:19].</li>
<li><b>Other gaps:</b> no Spanish VSL (Spanish leads get Spanish texts that link an English video), no post-install VSL, a welcome VSL that only goes out when a rep remembers to send it, and no hiring VSL.</li>
<li><b>Cheapest wins this week:</b> swap the link in the 24-hour text and email to the visit video, add "did you watch Doug's video?" to Amanda's confirm call and the rep's opener [12:52 to 13:12], and send the welcome video automatically when a deal is won.</li>
</ol></div>

<h2>1. The masterclass framework</h2>
<p class=small>One lesson, 47:32, 22 chapters. No attachments or resources are listed in the lesson. Chapter names are used as citations below. Times are transcript times. The chapter start times in the lesson description run about a minute ahead of the transcript.</p>
<table><tr><th style="width:24%">Principle</th><th>What he says (verbatim where quoted)</th><th style="width:17%">Chapter, time</th></tr>
<tr><td>What a VSL must change</td><td>Make leads more likely to schedule, show and buy (and buy faster), and make "the bad people opt out." He judges it on cost per sale, not cost per call.</td><td>Four Buyer Behaviors, 02:35 to 03:02</td></tr>
<tr><td>Cold vs hot is information</td><td>Cold means they know little about you. A VSL "microwaves" a cold lead fast.</td><td>Cold vs. Hot Leads, 03:35 to 05:05</td></tr>
<tr><td>Where they go</td><td>"before every customer interaction that is repeated." If it takes 2 conversations to sell, that's 2 VSLs, plus 1 before onboarding and 1 before any exit meeting. Record "the portion that's the most repeated" once, so the rep only has to cover "the last 10 yards."</td><td>Record the Repeated Part, 06:00 to 07:26</td></tr>
<tr><td>Opening</td><td>The 5 P's: Promise, Pain, Proof, Plan, Picture. "Optimize for clear over clever."</td><td>Open With 5 P's, 08:26 to 09:19</td></tr>
<tr><td>Mechanism</td><td>Old way vs new way: "This is how most people do it. This is why it doesn't work... this is the new way."</td><td>Old Way, New Way, 09:33</td></tr>
<tr><td>Rest of the VSL</td><td>Work out why people don't buy, then answer each objection with "what they think... why it's wrong, what's right, and then proof," using stories or statistics. His example is a remodeler and a customer named Sandy. Then the CTA.</td><td>Belief-Breaking Formula, 09:40 to 12:18</td></tr>
<tr><td>Multi-step sales</td><td>The 2nd VSL answers the 2nd set of questions and still restates the core promise: people "need to be reminded more than they need to be taught." Have them watch it as close to the conversation as you can.</td><td>Sandwich Every Sales Call, 12:30 to 12:52</td></tr>
<tr><td>Make sure they watch</td><td>If they didn't watch: "I'm going to go grab a cup of coffee. If you watch the seven minute video, save us like 20 minutes." The same works on phone sales: put them on hold.</td><td>Sandwich Every Sales Call, 13:03; Skipped Videos, 21:16</td></tr>
<tr><td>Local and in-person</td><td>Local can schedule first and send the VSL after, because "if you're local, this one might be too aggressive to put before you schedule." Home services: a VSL before the in-person visit. Waiting-room example: when "they're in person, you have them pretty captive."</td><td>Sandwich, 13:41 to 15:15; Q&amp;A 17:39; Why Phone Over Zoom, 34:29</td></tr>
<tr><td>Post-sale</td><td>Buyers back out in "the first 24 hours. They get cold feet. So we want to resell." The onboarding VSL is the "reinforce" step of CLOSER: more proof plus what happens next.</td><td>Skipped Videos and Cold Feet, 21:39 to 22:17; Most Businesses Miss, 15:31 to 16:01</td></tr>
<tr><td>Hiring</td><td>A VSL on the careers page tells candidates the truth about the job, so the wrong ones opt out.</td><td>Onboarding and Hiring, 16:12 to 16:55; Honest Hiring VSL, 27:31 to 28:06</td></tr>
<tr><td>Avatars and proof</td><td>"people cannot over consume proof." Basic version: one core VSL with avatar-specific proof added at the end. Better version: avatar proof woven into the argument itself.</td><td>Same Argument, New Proof, 18:05 to 19:35</td></tr>
<tr><td>Length and price</td><td>Bigger ticket and colder traffic mean a longer sale. To get a booking, "I typically stick to like under 10" minutes. Long proof sections are fine if you tell people. "Now I just say the price of everything. unless it's custom, in which case ranges work well."</td><td>How Long, 19:45 to 20:56; Say the Price, 24:16 to 25:45</td></tr>
<tr><td>Getting it watched</td><td>A better promise and curiosity in the headline. Also: "inside we'll explain the next step in the process."</td><td>Earn the Watch, 26:02 to 26:42; Sell the Schedule, 29:33</td></tr>
<tr><td>Price shoppers</td><td>"They only ask price because they don't know their questions to ask." Give them more ways to measure value. With 3 estimates: "we're apples and oranges." Win on risk, speed and ease.</td><td>Change the Scale, 31:00 to 32:08; Three Estimates, 42:04 to 43:19</td></tr>
<tr><td>Page and polish</td><td>Page: "headline sub headline video, click button, and then pops up scheduler." Proof points matter more than layout. "Production quality. Don't think it matters very much." Put the transcript under the video. YouTube is fine if you only want them to watch. If you want them to act, put it on a page with the action highlighted.</td><td>Clarity Over Polish, 37:02 to 37:41; 43:36 to 43:59; 46:05</td></tr>
<tr><td>Diagnose friction</td><td>Lots of leads but few qualified: VSL above the form. Qualified but no intent: after the scheduler. Not enough leads: form above, video below. Unqualified is a marketing problem. Qualified but not buying is a sales problem.</td><td>Above the Fold or After, 32:50 to 33:23; Where to Add Friction, 44:45 to 45:18</td></tr>
<tr><td>The 80/20</td><td>"Take all the recordings, plug them into ACQ AI, ask for common buying objections," script the answers, then match proof to each objection. Also: "change neighborhood names" for hyperlocal leads.</td><td>Turn Call Recordings Into Your Script, 44:07 to 44:23; 32:17</td></tr>
</table>

<h2 class=pb>2. Our customer journey, step by step</h2>
<table><tr><th style="width:17%">Step</th><th style="width:28%">What the masterclass wants here</th><th style="width:30%">What we have today</th><th>Status</th></tr>
<tr><td>Ad (cold)</td><td>The ad warms them up. Variety of hooks, then a VSL with the core offer.</td><td>Meta and Google ads. Hooks are covered in the Dec 10 hook report.</td><td class=tag>out of scope</td></tr>
<tr><td>VSL lander, before booking</td><td>Local can book first. Diagnose before choosing above or below the form.</td><td>Doug "Quick question" VSL, 4:50, autoplays muted at the top of /vsl-lander/.</td><td class=y>have, C+</td></tr>
<tr><td>Quiz results (Instagram)</td><td>A different VSL for each avatar.</td><td>4 avatar VSLs, 6 to 10 min: Scrubber's House, Bottled Water Trap, Apples to Oranges, Kitchen Table Trap.</td><td class=y>have, off model</td></tr>
<tr><td>Website form, before Amanda's call</td><td>A VSL before the set.</td><td>Doug /thank-you/ VSL, 3:06: "keep your phone nearby... about 15 minutes".</td><td class=y>have, off model</td></tr>
<tr><td>Lead-form or missed leads, before Amanda's call</td><td>A VSL before the set.</td><td>No video before her call that I could find. Worth checking which page the Meta form's Calendly link sends people to.</td><td class=r>gap</td></tr>
<tr><td>Booked, before the visit (show rate)</td><td>Sell the show. Answer the visit questions. Watch it close to the visit.</td><td>/vsl-thank-you/ VSL, 1:20 (Doug, "thank you for inviting us into your home"). But the email and 24-hour text link the 4:50 cold lander VSL on YouTube.</td><td class=y>have, mixed</td></tr>
<tr><td>Reminders and confirm</td><td>Make sure they watch: ask, and play it on the spot if they haven't.</td><td>IH4 text asks "did u get a chance to watch doug's 5 min video?" Nothing in Amanda's call or the rep's opener.</td><td class=y>partial</td></tr>
<tr><td>In home, before the quote</td><td>A VSL before the in-person close, while the homeowner is captive.</td><td>"Before Your Appointment," 3:03 (YouTube azNlx8Kkw5g). The rep plays it in the house only, per Steven's Dec 7 rule.</td><td class=g>have, B-</td></tr>
<tr><td>Unsold, before the follow-up</td><td>A 2nd VSL before the 2nd conversation. Change the scale for anyone collecting 3 estimates.</td><td>None.</td><td class=r>gap #1</td></tr>
<tr><td>Won, first 24 hours</td><td>Reinforce: resell, more proof, what happens next.</td><td>Welcome VSL, 4:08, at /welcome/. Only sent by hand through the "Tentative Booking SMS" template.</td><td class=g>have, B (manual)</td></tr>
<tr><td>Install day</td><td>A VSL before the onboarding conversation.</td><td>Covered by the welcome VSL and FAQ #8.</td><td class=g>covered</td></tr>
<tr><td>After install (salt, filters, Biscayne Care)</td><td>For active customers, a VSL "prior to" each meeting to frame it. A VSL "around how to consume the product, and reselling them."</td><td>None.</td><td class=r>gap</td></tr>
<tr><td>Reviews and referrals</td><td>Not covered directly. The closest is the "exit meeting" VSL [06:23].</td><td>None.</td><td class=r>gap (our extension)</td></tr>
<tr><td>Spanish leads</td><td>A VSL matched to each avatar.</td><td>No Spanish VSL. The Spanish texts link the English YouTube video.</td><td class=r>gap</td></tr>
<tr><td>Hiring (reps, installers)</td><td>An honest hiring VSL on the careers page.</td><td>None.</td><td class=r>gap</td></tr>
</table>

<h2>3. Grades for our current VSLs, against the masterclass</h2>
<p class=small>Criteria: placed before a repeated conversation; sells only the next step; 5 P's opening; old way vs new way; belief-breaking with proof; states the price or a range; amount of proof; clear CTA; length; matches what actually happens next. Letter grades are my own, measured against those criteria.</p>
"""
grades=[
("Lander VSL, \"Quick question\" (Doug), 4:50","/vsl-lander/ hero, autoplay muted, before booking","C+",
 ["Good: opens on the problem (\"Lead With the Problem\" 37:08), strong old way vs new way (the same carbon plus softener \"they would sell in somewhere like Bentonville, Arkansas\" vs the Floridian's dedicated stages), hard product proof (NSF 53, 99.82%, the 2,500x Miami line).",
  "Missing: no promise or plan in the first 20 seconds (5 P's). No customer story in the video, though the page has 8 call clips lower down. No price or range (Say the Price, 24:58). No belief-breaking on the top objections (\"do I have to buy\", \"a 3 hour pitch\", price).",
  "Wrong CTA: the close says \"Someone from our team is going to reach out... when you see our call please pick up\", <i>or</i> click the button. Lander leads book themselves in Calendly, so one clear CTA: book your free test.",
  "Fix: re-cut the first 20s as Promise (\"in 4 minutes you'll know what's in Miami water that a softener can't touch\"), Pain, Proof, Plan. Splice in 2 call clips (eczema, the $8k quote). Add one range line and \"$0 down, as low as $69/mo\". Replace the closing with \"tap the button below and pick a time.\""]),
("Pre-visit VSL on /vsl-thank-you/ (Doug), 1:20","Right after booking on the lander. The proposed instant text links here too.","C+",
 ["Good: the right placement (sells the show). Thanks them, says what the tech does, asks for decision makers and access to the main line.",
  "Missing: no proof, nothing on how long the visit takes or what it costs, no price range, no guarantee, no \"reply YES\". Nothing answers the questions people bring to the visit (do I have to buy, will it be a 3 hour pitch). The page around it does have a chart, steps and call clips.",
  "Fix: grow it to about 2 to 3 minutes using belief-breaking on the 3 visit objections, each backed by a call clip. Add one curiosity line (\"at the visit I'll show you the one number on your report that matters most\", Earn the Watch 26:02). End on \"reply YES to the text we just sent.\" Then use this one video everywhere for booked leads."]),
("Booked-lead link in the Doug email (IH2) and 24-hour text (IH4): youtu.be/yiJ_DuuLkyw, 4:50","Email at 15 min after booking, text at day 1. It's the same video as the lander VSL.","D",
 ["It sends the cold pre-booking video to someone who already booked, and it tells them to wait for a call or book a visit. That breaks \"selling schedule, then show, then offer\" (28:56). 13 views on YouTube.",
  "YouTube links don't carry an action. He says to put the video on a page with the action highlighted if you want them to act (37:02).",
  "Fix: point both at biscaynewater.com/vsl-thank-you/ (or the improved visit VSL). It's a link swap in 2 Close templates, plus the Spanish ones."]),
("In-home VSL, \"Before Your Appointment\" (Doug), 3:03","The rep plays it in the house before the recommendation","B-",
 ["Good: the right spot (before the in-person close, homeowner captive, 34:29). Best mechanism in the library: \"most water systems look identical from the outside\", Bentonville, independent testing, Floridian stages, 2,500x. Honest tone.",
  "Missing: no customer story, no guarantee, no price or financing frame, and no belief-breaking on what stalls closes (spouse, other quotes, think about it). It ends with \"ask about the costs\", which hands the hardest part back to the rep.",
  "Fix: add a 60-second tail with 2 call clips (\"I could have gone cheaper\", \"after they had my money\"), the same-day refund guarantee, \"$0 down, as low as $69/mo\", and 3 vectors that aren't price: certified PFAS stage, local service for as long as you own the home, and the 15 year warranty (never \"lifetime\"). Confirm reps actually play it: YouTube shows 3 views, so they may play a downloaded copy. Ask."]),
("Welcome VSL (Doug), 4:08","/welcome/, sent by hand after the sale","B",
 ["Good: this is exactly the \"reinforce\" VSL (21:57). Thanks them, re-sells the decision (\"you took control of your water\"), sets up install day, and includes a price-match promise against cheap ads.",
  "Weak: only goes out when a rep sends the template, so many buyers likely never see it. The page says 75 Google reviews while the funnel says 92. The scam-ad teardown (\"based in India\") runs long.",
  "Fix: send it automatically within 1 hour of Close won or the HCP job being created. Trim the teardown to 20 seconds. Add a 10 second clip of a customer on install day."]),
("Quiz avatar VSLs: Scrubber's House 6:01, Bottled Water Trap 9:18, Apples to Oranges 9:38, Kitchen Table Trap 6:10","/quiz/ results (organic Instagram)","C",
 ["Good: the most advanced structure we have. One per avatar (18:44), named traps that create curiosity (26:11), old way vs new way, a value stack, the guarantee, and a stated price. Apples to Oranges is a strong \"change the scale\" script (42:04).",
  "Off model: all 4 sell phone consults and attack in-home visits (\"instead of sending someone to your house... we handle our consultations over the phone\", \"kitchen table trap\"). We now sell an in-home test. They also quote $3,492, about $99/mo and a \"lifetime\" warranty, and mention a \"this month\" offer.",
  "Fix: re-record the last minute of each with today's offer: free in-home test, a price range, $69/mo, and the 15 year warranty. Reframe \"no 3 hour kitchen table pitch\" as \"a 45 to 60 minute test at your sink, no obligation\". Re-use the Apples to Oranges body as the unsold-visit VSL (see section 4)."]),
("Website thank-you VSL (Doug), 3:06","/thank-you/ after website forms, before Amanda's call","C",
 ["Good: the right spot (before the set). Has the decision-maker ask, a stated price, the same-day refund guarantee and \"as soon as tomorrow\".",
  "Off model: \"we can handle most consultations right over the phone\" and \"$34.92\" (meaning $3,492). The Dec 8 notes say Standard has been $3,992 since Nov 20.",
  "Fix: re-shoot as \"Amanda will call to book your free in-home test\" and keep the rest."]),
("Homepage hero VSL (Doug), 1:38","biscaynewater.com home hero","C-",
 ["Clear and short, but says \"starts around $3,200\" and \"lifetime parts warranty\". Both are out of date."]),
("FAQ shorts (9, 8 to 30s) and customer call clips (8, 48 to 74s)","/thank-you/ FAQ, and lander plus thank-you pages","B",
 ["The call clips are our best proof (\"people cannot over consume proof\", 18:22). Right now they sit at the bottom of the pages. Splice 5 to 10 second cuts into every VSL above.",
  "The FAQ shorts are ready-made belief-breaking pieces, but #1 (cost: \"over the phone\", $3,492), #2 (\"right now\" Biscayne Care) and #9 ($99/mo) are out of date."]),
]
for name,where,g,pts in grades:
    cls='g' if g.startswith(('A','B')) else ('y' if g.startswith('C') else 'r')
    H+=f"<div class=sec><h3>{name} <span class={cls}>· {g}</span></h3><div class=small>{where}</div><ul>"+"".join(f"<li>{p}</li>" for p in pts)+"</ul></div>\n"

H+="""
<h2 class=pb>4. Missing VSLs, ranked by impact, with script outlines</h2>
<table><tr><th>#</th><th>Missing VSL</th><th>Why it ranks here</th><th>Lesson</th></tr>
<tr><td class=c>1</td><td>Unsold visit: "still deciding / getting other quotes"</td><td>It's the closest step to money and the most repeated follow-up conversation. Every unclosed quote needs one.</td><td>Sandwich Every Sales Call 12:30 to 12:46; Three Estimates 42:04 to 43:19</td></tr>
<tr><td class=c>2</td><td>One correct visit VSL for every booked lead (a fix, not a new shoot)</td><td>Show rate. Today booked leads get the cold lander video.</td><td>Sell the Schedule, the Show, Then the Offer 28:56</td></tr>
<tr><td class=c>3</td><td>Before Amanda's call, in-home version, for website, lead-form and quiz leads</td><td>The current one sells a phone quote. It also pairs with the speed-to-lead text.</td><td>Record the Repeated Part 06:13; Sandwich 14:03</td></tr>
<tr><td class=c>4</td><td>Spanish visit VSL (Spanish cut of #2)</td><td>Spanish leads already get Spanish texts that link an English video.</td><td>Same Argument, New Proof 18:44</td></tr>
<tr><td class=c>5</td><td>After install: care, Biscayne Care, review, referral</td><td>Lifetime value, plus Google reviews to feed the proof in every other VSL.</td><td>36:43 (how to consume, resell); 38:08 (frame active-customer contacts); 06:23 (exit meeting)</td></tr>
<tr><td class=c>6</td><td>Hiring VSL (setters, in-home reps, installers)</td><td>Fewer bad applicants and faster ramp for new reps.</td><td>Onboarding and Hiring 16:12; Honest Hiring VSL 27:31</td></tr>
</table>

<div class=sec><h3>Outline 1: "Before you decide" (unsold visit), 4 to 6 min, texted from the rep's line the same evening</h3><ol>
<li><b>Promise (0:00):</b> "You had us test your water today. In 5 minutes I'll show you the 3 questions to ask every company that quotes you, so you don't overpay or under-buy."</li>
<li><b>Pain:</b> quotes $3k apart, systems that "look identical from the outside" (taken from our in-home VSL).</li>
<li><b>Proof:</b> 2 call clips: "They quoted me $8k for a basic softener" and "I could have gone cheaper... I like your customer service."</li>
<li><b>Plan:</b> 3 questions (taken from the Apples to Oranges body): what's inside the tank and what is it certified for, total cost over 10 years, and who services it and who answers the phone.</li>
<li><b>Belief-breaking x3</b> (what they think, why it's wrong, what's right, proof): "cheaper is the same", "I'll wait till next year", "my spouse needs to see it". The answers lean on risk, speed and ease (43:12): same-day refund guarantee, install within days, 15 year warranty, $0 down and as low as $69/mo.</li>
<li><b>CTA:</b> "Send us any other quote and we'll go through it line by line" (the welcome VSL's price-match line), or "reply YES to lock today's install slot."</li></ol></div>

<div class=sec><h3>Outline 2: the visit VSL (one video for the TY page, instant text, email and 24-hour text), 2 to 3 min</h3><ol>
<li><b>Promise:</b> "Your free water test is booked. Here's exactly what happens at your sink, and the one number we'll show you first."</li>
<li><b>Plan:</b> 45 to 60 minutes. The tech tests at the kitchen sink, shows the results and your options. No cost, no obligation.</li>
<li><b>Belief-breaking:</b> "is this a 3 hour pitch?" (no, 45 to 60 min, plus a call clip), "do I have to buy?" (no), "what will it cost?" (give the range and $69/mo, Say the Price 24:58).</li>
<li><b>Picture:</b> a call clip of the result ("I finally feel clean").</li>
<li><b>Asks:</b> have every decision maker there, access to the main line, and "reply YES to the text we sent."</li></ol></div>

<div class=sec><h3>Outline 3: before Amanda's call (in-home version), 2 to 3 min, on /thank-you/ and in the speed-to-lead text</h3><ol>
<li><b>Promise:</b> "Amanda's calling you in the next few minutes from a 786 number. Here's what she'll ask and why it's worth 5 minutes."</li>
<li><b>Pain plus mechanism:</b> 30 seconds of the Bentonville vs Floridian contrast and the 2,500x line.</li>
<li><b>Plan:</b> she asks city or well water and what bugs you, then books the free test at your sink.</li>
<li><b>Proof:</b> 2 call clips and "5.0 on 92 Google reviews."</li>
<li><b>CTA:</b> "pick up the 786 call," or book here now.</li></ol></div>

<div class=sec><h3>Outline 5: after install, 2 min, sent 7 days after install</h3><ol>
<li>Thank them and remind them what changed (spots, smell, bottled water).</li>
<li>How to use it: salt, RO filters, and what to call about. The Biscayne Care offer.</li>
<li>Ask for a Google review with 1 tap, and "know a neighbor with white spots? send them this."</li></ol>
<p class=small>The review and referral ask is our extension. The masterclass only covers post-sale and active-customer VSLs in general terms.</p></div>

<h2>5. Process fixes from the masterclass (no new filming)</h2>
<ol>
<li><b>Make sure they watch:</b> Amanda's confirm call and the rep's opener both ask "did you get to watch Doug's video?" If not, the rep plays the in-home VSL on the spot ("grab a coffee", 13:03).</li>
<li><b>Lander placement test:</b> per "Above the Fold or After? Diagnose First" (32:50 to 33:23), we're short on leads (about 7% of landing page views become a lead and 1.9% book, per the Dec 10 grade). His rule for low lead flow is form above, video below, and local can book first (15:02). Test a version with the booking button and steps first and the VSL second, against today's page.</li>
<li><b>Transcript under each VSL</b> for people who'd rather read (46:05).</li>
<li><b>Hyperlocal:</b> swap the city name (Homestead, Hialeah, Boca) into the first line of the visit VSL or the page headline (32:17).</li>
<li><b>Build scripts from calls:</b> run the sales call transcripts we already have through ACQ AI for the top objections and match a call clip to each (44:07). Then re-cut the in-home VSL and Outline 1 from that list.</li>
<li><b>One fact sheet for all re-shoots:</b> owners confirm current price or range, "$0 down, 0% interest, as low as $69/mo", "extended 15 year warranty" (never "lifetime"), in-home test, and the guarantee wording. Then the 5 off-model videos get fixed in one filming session.</li>
</ol>

<h2>Sources</h2>
<p class=small>Masterclass: skool.com/acq/classroom/5515fe64 (module c14268ab…), 🔴 VSL Masterclass, Loom b0c024c1cff042cc94e3b15e0eb8eec4, 47:32. Read from the lesson's built-in transcript (it has transcription errors such as "BSL" for VSL), with chapter titles from the lesson description. The same video is pinned as the "VSLs Training" post (May 20). Its 23 comments were not reviewed.<br>
Our videos: site video files transcribed on the box with Whisper (small model), plus YouTube auto captions for azNlx8Kkw5g and yiJ_DuuLkyw. View counts are from YouTube, Dec 11. Sequence content is from the Close "[In-home v2]" export. The welcome send comes from the Close "Tentative Booking SMS" template and rep texts. The $3,992 price is from the Dec 8 VSL grade notes, and financing is AG's Nov 22 wording. Background music made a few seconds of some transcripts unclear. Quotes in this report were checked against clear passages only.</p>
</body></html>"""
open('out/index.html','w').write(H)
print(len(H))
