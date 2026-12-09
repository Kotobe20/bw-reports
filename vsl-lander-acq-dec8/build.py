import html
BASE=open('/workspace/bw-reports/speed-to-lead/speed_to_lead_dec7.html').read().split('<style>')[1].split('</style>')[0]
CSS=BASE+'''
.pb{page-break-before:always}
pre.raw{white-space:pre-wrap;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:8.4px;line-height:1.35;color:#cbd5e1;background:#0f1520;border:1px solid #1f2a3b;border-radius:8px;padding:8px 10px;margin:4px 0 10px}
.copy{background:#0f1f17;border:1px solid #1f5a3a;border-radius:10px;padding:9px 12px;margin:6px 0}
.copy .lab{color:#4ade80;font-size:9.5px;font-weight:700;text-transform:uppercase;letter-spacing:.04em}
.copy .now{color:#94a3b8;font-size:10px;margin-top:2px}
.copy .new{color:#fff;font-size:11.5px;margin-top:3px}
.warn{border:1px solid #7f1d1d;background:#1a1114;border-radius:10px;padding:9px 12px;margin:8px 0;page-break-inside:avoid}
.warn b{color:#fca5a5}
.note{border:1px solid #6b5316;background:#1d1a10;border-radius:10px;padding:9px 12px;margin:8px 0;page-break-inside:avoid}
.note b{color:#fde68a}
td b, li b{color:#fff}
h3{font-size:12.5px;color:#fff;margin:10px 0 4px;page-break-after:avoid}
.imgrow{display:flex;gap:10px;align-items:flex-start;margin:6px 0}
table.lay{width:100%;border-collapse:separate;border-spacing:8px 0;margin:4px 0} table.lay>tbody>tr>td, table.lay>tr>td{width:50%;border:none;padding:0;vertical-align:top}
table.heros>tbody>tr>td, table.heros>tr>td{width:25%;font-size:9.6px}
table.shots img{width:100%;border:1px solid #1f2a3b;border-radius:8px} table.shots td{vertical-align:top}
.imgrow figure{margin:0;flex:1}
.imgrow img{width:100%;border:1px solid #1f2a3b;border-radius:8px}
figcaption{color:#94a3b8;font-size:9px;margin-top:3px}
.k{color:#fde68a}
'''
def raw(fn): return html.escape(open(fn).read().strip())
def row(*c): return '<tr>'+''.join(f'<td>{x}</td>' for x in c)+'</tr>'
e=html.escape

H=[]
H.append(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>ACQ AI teardown of /vsl-lander, Dec 8</title><style>{CSS}</style></head><body><div class="c">
<span class="badge">Biscayne Water</span><span class="badge">ACQ AI · Tue Dec 8, 2026</span><span class="badge">For AG (HSM V3 #197916)</span>
<h1>ACQ AI teardown of www.biscaynewater.com/vsl-lander</h1>
<div class="sub">AG asked: "Grok have ACQ analyze our www.biscaynewater.com/vsl-lander". Page rendered live in headless Chrome (desktop 1440x900, iPhone 390x844) and rechecked at 7:40 PM ET, no change. Hero VSL (Doug, 4:50) downloaded from the live page and transcribed. 3 ACQ AI messages in one chat: 1 teardown + 2 follow-ups for exact copy. Copy and structure only. Viktor owns the design. Nothing on the live page was changed.</div>

<div class="cards">
<div class="card"><div class="num g">8/10</div><div class="lbl">ACQ's page score. "This funnel is already a winner, but it's not 'go all in' yet. It's 'lock in the fundamentals, then slam the gas.'"</div></div>
<div class="card"><div class="num">&lt;$100</div><div class="lbl">per booked in-home today from this funnel. ~$400 CAC at 50% show and 50% close, vs ~$900 to $1,000 blended CAC</div></div>
<div class="card"><div class="num y">3 offers</div><div class="lbl">to test against the free water test: $250 "book by Sunday" credit first, then a $49 refundable deposit, then a ZIP risk report</div></div>
<div class="card"><div class="num r">3:20</div><div class="lbl">where the 2,500x PFAS line sits in the VSL. ACQ: move it into the first 30 seconds</div></div>
<div class="card"><div class="num r">30+</div><div class="lbl">booked visits ACQ wants before we trust the numbers (1 booking so far today)</div></div>
</div>

<h2>1. TL;DR</h2>
<ol>
<li><b>ACQ's verdict:</b> winner, 8/10, clear path to 9/10 once we fix CTA clarity, offer framing and mobile. The numbers justify scaling hard, but one day of data is not "all in". Ramp in steps and watch the 7 day cost per booked visit and CAC.</li>
<li><b>Offer:</b> "Free in-home water test" is "table stakes; everyone in Florida is screaming that." Rename and stack it as the <b>"Floridian Home Water Checkup"</b>: PFAS and metals risk report, hardness and chlorine tests, and a custom South Florida filtration plan, in one visit. Same visit, stronger name.</li>
<li><b>Biggest copy fix:</b> the VSL ends with "Someone from our team is going to reach out... when you see our call, please pick up." The page lets them book themselves. ACQ: cut it and say "tap the button right below this video and book your free Floridian Home Water Checkup. You pick a day and time."</li>
<li><b>Mobile:</b> on an iPhone sized screen the tall video pushes the hero button below the fold, and the sticky bottom bar sits over the bottom of the video.</li>
<li><b>Keep:</b> the 2 step qualifier (ACQ: "good friction, not no friction"), the headline "What's hiding in your tap water?", the line "We come to you. Free visit. No obligation to buy.", the comparison chart, reviews and the 8 customer call clips.</li>
</ol>

<h2>2. What the page is today (captured live, top to bottom)</h2>
<table>
<tr><th style="width:16%">Block</th><th>What's there</th><th style="width:24%">Notes</th></tr>
{row('Top strip','"Free in-home water tests" · (305) 846-7352','')}
{row('Hero','Eyebrow "For South Florida homeowners". <b>Headline: "What\'s hiding in your tap water?"</b> 3 checkmarked pains: hard water and white buildup · tap smells like a swimming pool · forever chemicals in Florida water. Kicker "Watch before you buy a water system". Hero VSL. CTA <b>"Book my free water test →"</b>. Under: "We come to you. Free visit. No obligation to buy." 5.0 ★, 88 Google reviews.','Desktop: CTA under the video is above the fold. Mobile: it is not (see sections 4 and 8).')}
{row('Hero VSL','Doug, cofounder. <b>4:50 long.</b> Autoplay, <b>muted</b>, loops, "Tap for sound" button. Desktop plays the 16:9 wide edit, phones the 9:16 tall edit (same audio). Burned-in captions are 1 to 3 small words.','Transcript in the appendix.')}
{row('3 simple steps','01 Book your free water test. 02 Find out what your water needs (hardness and chlorine test, local water report, options in plain English). 03 Enjoy better water throughout your home. + CTA','')}
{row('Us vs the others','"Meet the Floridian™. The first whole-home filtration designed for South Florida\'s water chemistry." Product photo + chart: Floridian Pro vs most competitors across chlorine, hardness, chloramine, 5 PFAS, 6 heavy metals, 7-stage RO. Fine print: PFAS Guard certified by IAPMO R&amp;T to NSF/ANSI 53. + CTA','')}
{row('Real Google reviews','"They had the same questions you do." 3 swipe rows of 4 reviews: the difference at home · the visit · the installation. "Read all 88 reviews on Google →"','')}
{row('Unscripted','"We called to ask: \'How\'s the water?\'" 8 customer call video clips (eczema, $8k quote, not a luxury, could have gone cheaper, finally feel clean, etc.)','')}
{row('Final CTA','"Ready to see what\'s in your water?" + CTA + "We come to you. Free visit. No obligation to buy."','')}
{row('Booking popup','"See if your home qualifies". <b>Step 1 of 2:</b> first name, mobile phone, email, SMS consent. <b>Step 2:</b> 6 questions (own a single-family home, ZIP, when to install, what bugs you, all decision makers at the visit, city or well). Then "You\'re a fit. Pick your visit time." with the in-home Calendly embedded (name and email are prefilled into Calendly). Not qualified: "We\'ll text you the water report for your area."','Booked screen is text only: "You\'re booked... Check your email for the confirmation."')}
</table>

<h3>Hero VSL, minute by minute</h3>
<table>
<tr><th style="width:12%">Time</th><th>What Doug says</th><th style="width:30%">ACQ view</th></tr>
{row('0:00 to 0:20','Hook: "Quick question, how many times have you cleaned your shower glass only to see that crusty white film come right back?" Pool smell, label reading parents, "when was the last time you checked what contaminants are coming through every faucet?"','Keep the shower glass line as the opener.')}
{row('0:20 to 1:00','Homeowners tired of scrubbing, bottled water from Publix, fridge and shower filters that don\'t fix it.','ACQ\'s new open replaces most of this with the founder intro and the 2,500x line.')}
{row('1:04 to 2:05','The invisible stuff: PFAS, arsenic, lead. "You need to know what the testing actually says." Thousands spent on tanks not certified for what you fear.','')}
{row('2:07','Doug introduces himself as founder.','ACQ moves the founder intro to 0:08.')}
{row('2:35 to 3:20','Floridian mechanism: catalytic carbon, softener, Metals Guard, PFAS Guard (NSF 53, up to 99.82% reduction).','Mid roll CTA goes right after this.')}
{row('3:20 to 3:29','<b>"One of those types of PFAS was found at over 2,500 times what health scientists recommend in Miami\'s water supply."</b> On screen card: PFHxS, 2,575x.','Move to the first 30 seconds.')}
{row('3:30 to 3:48','Other companies sell a basic system, "the exact same system they would sell in somewhere like Bentonville, Arkansas." 7 stage RO with remineralization.','Keep the Bentonville line; ACQ reuses it in the new close.')}
{row('4:07 to 4:48','<b>Close: "Someone from our team is going to reach out..." "if an in-home visit is the right next step..." "when you see our call, please pick up or just use the link below to schedule your own visit."</b>','Cut. Replace with "you pick a time, we show up."')}
</table>
<div class="small">The VSL never says price, financing, warranty, guarantee, reviews, or shows a customer.</div>
''')

H.append(f'''
<h2>3. ACQ's verdict, by area</h2>
<table>
<tr><th style="width:16%">Area</th><th>ACQ AI says</th></tr>
{row('Overall','"This funnel is already a winner, but it\'s not \'go all in\' yet. It\'s \'lock in the fundamentals, then slam the gas.\'" Page 8/10, path to 9/10.')}
{row('Offer strength','"\'Free in-home water test\' is table stakes; everyone in Florida is screaming that." Name it <b>"Floridian Home Water Checkup"</b>. Promise line: "Free in-home Floridian Home Water Checkup: PFAS &amp; metals risk report, hardness &amp; chlorine tests, and a custom South Florida filtration plan built around your tap water." Subline: "We bring the tests, you get the results, options, and prices in one visit. No obligation."')}
{row('Headline','Kept "What\'s hiding in your tap water?" in the hero it wants tested first (Hero A), and added a specific local subheadline.')}
{row('VSL','"Length 4:50 is fine. Muted autoplay with captions is fine. The problem is the hook and the soft \'someone will reach out\' close." Move 2,500x into the first sentence, add a mid roll CTA.')}
{row('Proof','"Very good base": Google stars, review carousels, raw unscripted clips, comparison chart. Missing: a guarantee and warranty block, hard numbers (homes treated), one before/after case.')}
{row('Booking friction','"Two step with qualification is correct for in home high ticket; you need good friction, not no friction." Keep both steps. Make sure contact info carries to Calendly (it does: name and email are prefilled).')}
{row('Mobile','"The video pushes the hero CTA below the fold and the sticky bar clips the bottom of the video. That\'s stealing money."')}
{row('Scale','"Economically, yes... But one day of data is not \'all in.\'" Ramp 30 to 50% every 3 to 4 days.')}
</table>

<h2>4. Top fixes, ranked by impact (ACQ's order, checked against the live page)</h2>
<table>
<tr><th style="width:4%">#</th><th style="width:24%">Fix</th><th>Why (ACQ)</th><th style="width:22%">Who / effort</th></tr>
{row('1','<b>Rewrite the VSL close</b> and make every CTA say "book your time now."','The video tells people to wait for a call on a page where they book themselves. ACQ: good CTAs say what to do, how, when, what they get, what happens next.','Doug pickup, ~40 sec. Edit only.')}
{row('2','<b>Rename the front end offer "Floridian Home Water Checkup"</b> and use it on the hero, steps, VSL and booking popup.','"Free water test" is what every competitor says. A named, outcome driven offer raises the dream outcome and the perceived likelihood.','Copy only.')}
{row('3','<b>Move the 2,500x PFAS line into the first 30 seconds</b> of the VSL, with the on screen card, and add a static top overlay for muted viewers.','The strongest fact sits at 3:20. Most muted cold viewers never get there.','Doug pickup for the open.')}
{row('4','<b>Mobile hero:</b> get the CTA above the fold and stop the sticky bar covering the video.','The button is the only action on the page and it is off screen on a phone.','Layout. Viktor.')}
{row('5','<b>Add one proof + guarantee block</b> (5.0 / 88 reviews, NSF/ANSI 53 certification, warranty, licensed plumbers).','Lots of proof, raw proof and third party proof, in one tight block near a CTA.','Copy. Guarantee is a draft for owner approval.')}
{row('6','<b>Booking popup:</b> rename steps around the checkup ("Start your free Floridian Home Water Checkup"), button "See my visit times →". Give "just researching" a lighter path (report + nurture) instead of a dead end.','Clearer next step; keeps leads that aren\'t ready.','Copy only.')}
{row('7','<b>Muted captions:</b> 3 to 5 word captions, bigger, held long enough to read.','Today 1 to 3 small words.','Edit only.')}
</table>
<div class="small">ACQ listed 5 items in its "before scaling" order: VSL close and CTAs, offer rename, mobile, booking UX, proof/guarantee block. Items 3 and 7 come from its VSL section and follow up 2.</div>

<h2>5. Exact copy rewrites (ACQ follow up 1 and 2, word for word)</h2>
<h3>Hero: ACQ says test Hero A first ("strongest combination of local fear + clear next step"), then B and C</h3>
<table class="lay heros"><tr><td><div class="copy"><div class="lab">Now (live page)</div><div class="new"><b>Eyebrow:</b> For South Florida homeowners<br><br><b><b>Headline</b>:</b> What's hiding in your tap water?<br><br><b>Subheadline:</b> (none; 3 pain bullets)<br><br><b>Bullets:</b> Tired of hard water and white buildup on every faucet? / Does your tap smell like a swimming pool? / Worried about forever chemicals in Florida water?<br><br><b>Kicker over video:</b> Watch before you buy a water system<br><br><b><b>CTA button</b>:</b> Book my free water test →<br><br><b>Under CTA:</b> We come to you. Free visit. No obligation to buy.<br><br></div></div></td><td><div class="copy"><div class="lab">Hero A (ACQ: test first)</div><div class="new"><b>Eyebrow:</b> For South Florida homeowners<br><br><b><b>Headline</b>:</b> <b>What's hiding in your tap water?</b><br><br><b>Subheadline:</b> Miami Dade, Broward and Palm Beach water has tested for "forever chemicals," metals and hard water. See exactly what's coming out of your taps before you spend thousands on a system.<br><br><b>Bullets:</b> Tired of hard water and white buildup on every faucet and shower door? / Does your tap or shower smell like a swimming pool? / Worried about forever chemicals and metals in Florida water?<br><br><b>Kicker over video:</b> Watch this before you buy a water system<br><br><b><b>CTA button</b>:</b> <b>Book my free Floridian Home Water&nbsp;Checkup&nbsp;→</b><br><br><b>Under CTA:</b> We come to you. Free visit. No obligation to buy.<br><br></div></div></td><td><div class="copy"><div class="lab">Hero B</div><div class="new"><b>Eyebrow:</b> Free Floridian Home Water Checkup<br><br><b><b>Headline</b>:</b> <b>What's hiding in your tap water?</b><br><br><b>Subheadline:</b> We test your home's hardness and chlorine, pull your local water report, and show you exactly which filtration options fit South Florida water chemistry.<br><br><b>Bullets:</b> See your real hardness and chlorine levels tested at your kitchen sink / Find out if PFAS and metals are a concern where you live / Get clear options and prices in plain English, in one visit<br><br><b>Kicker over video:</b> Watch before you buy a water system<br><br><b><b>CTA button</b>:</b> <b>Book my free water checkup →</b><br><br><b>Under CTA:</b> We come to you. Free visit. No obligation to buy.<br><br></div></div></td><td><div class="copy"><div class="lab">Hero C</div><div class="new"><b>Eyebrow:</b> Miami Dade • Broward • Palm Beach<br><br><b><b>Headline</b>:</b> <b>Is South Florida water ruining your skin, fixtures and peace of mind?</b><br><br><b>Subheadline:</b> Get a free Floridian Home Water Checkup: in home tests, your local water report, and a custom whole home plan built around your tap water.<br><br><b>Bullets:</b> Cut scrubbing: reduce white spots, scale and crusty glass / Stop guessing: understand what's actually in your water report / Feel the difference: softer water for skin, hair and better tasting drinking water<br><br><b>Kicker over video:</b> Watch before you buy a water system<br><br><b><b>CTA button</b>:</b> <b>Book my free Floridian checkup →</b><br><br><b>Under CTA:</b> We come to you. Free visit. No obligation to buy.<br><br></div></div></td></tr></table>
<div class="note"><b>Button length:</b> "Book my free Floridian Home Water Checkup →" is long for a phone button. ACQ's own answer 1 used the shorter "Book my free Floridian Checkup →". Viktor should check it fits on one line on mobile. ACQ also wrote the bottom CTA button as "BOOK MY FREE WATER TEST →" while the hero says checkup; pick one name for every button.</div>

<table class="lay"><tr><td>

<div class="copy"><div class="lab">3 simple steps, reframed</div>
<div class="new"><b>Better water starts with a free Floridian Home Water Checkup</b><br>
1. <b>Book your free home water checkup.</b> Pick a day and time that works for you and we'll come to your home in Miami Dade, Broward or Palm Beach.<br>
2. <b>See exactly what your water needs.</b> We test your hardness and chlorine at the tap, review your local water report, and explain your options in plain English.<br>
3. <b>Choose your plan and let us handle the install.</b> If it makes sense, you pick the system that fits your home and budget. Our licensed plumbers install it and you start enjoying better water throughout your home.<br>
CTA: <b>Book my free Floridian checkup →</b></div></div></td><td>
<div class="copy"><div class="lab">Bottom CTA section</div>
<div class="new"><b>Ready to see what's hiding in your tap water?</b><br>Get your free Floridian Home Water Checkup this week.<br>Button: Book my free water test →<br>We come to you. Free visit. No obligation to buy.</div></div>
</td></tr></table>
<table class="lay"><tr><td>

<div class="copy"><div class="lab">Proof + guarantee block</div>
<div class="new"><b>Why South Florida homeowners trust Biscayne Water</b><br>
• 5.0 stars with 88 Google reviews from local South Florida homeowners<br>
• PFAS Guard independently certified by IAPMO R&amp;T to NSF/ANSI 53 for key "forever chemical" reduction<br>
• Up to 15 year warranty on tanks and control valves for long term peace of mind<br>
• Licensed master plumbers handle your installation from start to finish<br>
• <i>Draft guarantee for owner approval:</i> "Clean water guarantee: if your hardness and chlorine levels don't drop after we install and test your system, we'll remove it and refund you."</div></div></td><td>

<div class="copy"><div class="lab">Booking popup</div>
<div class="new">Top headline (same): <b>See if your home qualifies</b><br>
Step 1 sub headline: <b>Start your free Floridian Home Water Checkup</b><br>
Step 1 button: <b>Next: 6 quick questions →</b><br>
Step 2 sub headline: <b>Answer 6 quick questions about your home</b><br>
Step 2 button (to Calendly): <b>See my visit times →</b><br>
Calendly header: <b>Pick your Floridian Home Water Checkup time.</b></div></div>
</td></tr></table>

<h2>6. VSL script rewrites (ACQ follow up 2, word for word)</h2>
<table class="lay"><tr><td>
<div class="copy"><div class="lab">New opening, 0:00 to 0:40</div>
<div class="new"><b>0:00 to 0:07</b> "Quick question… how many times have you cleaned your shower glass only to see that crusty white film come right back?"<br><br>
<b>0:08 to 0:18</b> "I'm Doug from Biscayne Water, and if you live in Miami Dade, Broward or Palm Beach, that white buildup is only part of the story."<br><br>
<b>0:19 to 0:30</b> "One of the 'forever chemicals' in Miami's tap water was found at over 2,500 times what health scientists recommend. Two thousand, five hundred times. And that's coming through every faucet in your home."<br><br>
<b>0:31 to 0:40</b> "So in the next few minutes, I'm going to show you what's actually hiding in your tap water, why most systems sold down here don't fix it, and how our Floridian system is built specifically for South Florida water."<br><br>
<span class="small">Then continue into the current "invisible stuff / PFAS, arsenic, lead" section.</span></div></div></td><td>
<div class="copy"><div class="lab">New close, last 30 to 40 seconds (replaces "someone will reach out")</div>
<div class="new"><b>4:05 to 4:15</b> "So if you've got crusty glass, chlorine smell, or you're just wondering what's in your family's water, here's what to do next."<br><br>
<b>4:16 to 4:28</b> "Tap the button right below this video and book your free Floridian Home Water Checkup. You pick a day and time that works for you."<br><br>
<b>4:29 to 4:40</b> "We'll come to your home, test your hardness and chlorine right at the tap, pull your local water report, and walk you through the exact options that fit South Florida water."<br><br>
<b>4:41 to 4:50</b> "Every other company will happily sell you the exact same system they would sell in Bentonville, Arkansas. We won't. We design around your home and your water. Tap the button, book your free checkup, and we'll see you soon."</div></div>
</td></tr></table>
<table class="lay"><tr><td>
<div class="copy"><div class="lab">Mid roll CTA (after the Floridian stages, ~3:20)</div>
<div class="new">"By the way, if you already know you want answers for your home, you don't have to wait. Tap the button below, book your free Floridian Home Water Checkup, and we'll come test your water this week."</div></div></td><td>
<div class="copy"><div class="lab">Muted viewers: on screen text</div>
<div class="new">Static top overlay, first 5 to 7 seconds: <b>"South Florida water tested 2,500x health guidelines for some 'forever chemicals'."</b><br>
Then big captions, 3 to 5 words each: "Sick of crusty glass?" · "Chlorine smell in your shower?" · "PFAS, arsenic, metals?" · "Most systems aren't certified" · "Built for Miami water" · "Free home water checkup" · "Tap to book your visit"</div></div>
</td></tr></table>
<div class="note"><b>Check before recording:</b> in the new close ACQ writes "Every other company will happily sell you the exact same system they would sell in Bentonville, Arkansas." The live VSL says "every other company is selling you a basic system... the exact same system they would sell in somewhere like Bentonville, Arkansas." Keep the meaning, don't name any brand. The 2,500x line should stay tied to one PFAS in Miami's supply (the on screen card shows PFHxS, 2,575x), not "South Florida water" in general.</div>

<h2>7. Front end offer: is the free water test enough?</h2>
<p>ACQ: no, not as a name. It is table stakes. Keep the visit free, rename it, and test stacked versions against it.</p>
<table>
<tr><th style="width:6%">Order</th><th style="width:26%">Offer</th><th>Exact line (ACQ)</th><th style="width:24%">ACQ note</th></tr>
{row('<b>Control</b>','Free Floridian Home Water Checkup','"Free in-home Floridian Home Water Checkup: PFAS &amp; metals risk report, hardness &amp; chlorine tests, and a custom South Florida filtration plan built around your tap water."','Rename of the current free test. No ops change.')}
{row('<b>Test 1st</b>','"Book this week" $250 install credit','"Book your free Floridian Home Water Checkup by Sunday and get a $250 credit toward any Floridian system if you decide to move forward."','Keeps the visit free, adds urgency, only costs us if they buy. <b>Owner approval needed: new price concession.</b>')}
{row('Test 2nd','$49 fully refundable deposit','"Lock in your Floridian Home Water Checkup with a $49 fully refundable deposit. We credit it toward any system you choose or hand it back at the visit if you decide not to move forward."','Only if no shows become painful. Trades volume for show rate.')}
{row('Test last','PFAS &amp; metals ZIP report + visit','"Get a free PFAS &amp; metals risk report for your ZIP code plus an in home Floridian Home Water Checkup so you can see exactly what your family is drinking."','More info product style, for colder traffic.')}
</table>
''')

H.append(f'''
<h2>8. Screenshots (live, Dec 8 ~7:30 PM ET)</h2>
<table class="lay shots"><tr>
<td style="width:50%"><img src="desktop_fold.jpg"><figcaption>Desktop 1440x900, first screen. Hero CTA is above the fold.</figcaption></td>
<td style="width:25%"><img src="mobile_fold.jpg" style="max-height:4.3in;width:auto;max-width:100%"><figcaption>iPhone 390x844, first screen. Sticky bar covers the bottom of the video; hero CTA is below the fold.</figcaption></td>
<td style="width:25%"><img src="mobile_form.jpg" style="max-height:4.3in;width:auto;max-width:100%"><figcaption>Booking popup, step 1 of 2 (mobile).</figcaption></td>
</tr></table>
<figure style="margin:8px 0"><img src="desktop_full_slices.jpg" style="width:100%;border:1px solid #1f2a3b;border-radius:8px"><figcaption>Desktop full page, top to bottom, cut into 4 columns.</figcaption></figure>
<figure style="margin:8px 0"><img src="mobile_full_slices.jpg" style="width:100%;border:1px solid #1f2a3b;border-radius:8px"><figcaption>Mobile full page, top to bottom, cut into 6 columns. The pink bar repeated across the slices is the fixed sticky CTA drawn at each capture point.</figcaption></figure>
''')

H.append(f'''
<h2>9. Do the numbers justify going all in? ACQ's scale plan</h2>
<div class="box"><b>ACQ:</b> "Economically, yes. A ~$400 CAC on a $5–7k ticket with ~38% gross margin is phenomenal. Even if CAC triples as you scale, you're still printing money. But one day of data is not 'all in.'" Ramp spend 30 to 50% every 3 to 4 days, not 5x overnight.</div>
<table>
<tr><th>Week</th><th>Daily budget (ACQ)</th><th>Goal</th><th>Move up only if</th></tr>
{row('<b>Week 1</b> stabilize','Days 1 to 7: <b>$100/day</b>','10 to 15 booked visits; cost per booked under $200','End of week: cost per booked &lt; $150 and ≥ 10 bookings → week 2')}
{row('<b>Week 2</b> first step up','Days 8 to 10: <b>$150/day</b><br>Days 11 to 14: <b>$200/day</b>','Another 10 to 15 bookings','7 day cost per booked ≤ $200 and CAC estimate ≤ $700; otherwise stay at $150 and fix creative/page')}
{row('<b>Week 3</b> controlled push','Days 15 to 17: <b>$250/day</b><br>Days 18 to 21: <b>$300/day</b>','Reach 40 to 50+ bookings','Last 14 days cost per booked ≤ $200, show ≥ 40%, close ≥ 40%, install capacity OK. If cost per booked is $200 to $250, hold at $250 and work creative and follow up')}
{row('After','+25 to 50% steps','','40 to 50+ bookings and 14 day CAC still below blended ($900 to $1,000)')}
</table>
<table>
<tr><th>Guardrail (7 day rolling, this funnel only)</th><th>Keep scaling if</th><th>If broken for a full 7 days</th></tr>
{row('Cost per booked in home','≤ $200','Hold or cut, fix')}
{row('Show rate (shown / booked)','≥ 40%','Tighten qualification, or test the $49 refundable deposit')}
{row('Close rate (sold / shown)','≥ 40%','Hold')}
{row('CAC (spend / sales)','≤ $700','Hold or cut, fix')}
{row('Install capacity','ACQ assumed ~15 installs/week','Throttle ads when scheduled visits would pass crew capacity')}
</table>
<div class="small">Data needed to trust it: minimum 30 booked in home visits from this funnel, better 50+. ACQ assumed we spend about $100/day now; we only know today produced 1 booking for just under $100.</div>

<h2>10. What we checked that ACQ didn't see, and claims to verify</h2>
<table>
<tr><th style="width:30%">Point</th><th>Check</th></tr>
{row('Mobile sticky bar','Confirmed on a 390x844 viewport: at the top of the page the sticky "Book my free water test" bar is on and covers the bottom of the tall video, and the hero button is below the fold. (In the full page capture the sticky bar is repeated mid page; that is a screenshot artifact.)')}
{row('Calendly prefill','The page code passes name and email into the Calendly embed, so ACQ\'s "never ask them to retype" is already handled for those two. Phone is not passed.')}
{row('"38% gross margin" and "~15 installs/week"','ACQ brought these up; we did not give them in the question. They likely come from Steven\'s ACQ portal profile. Check against the Dec 8 margins report before using them.')}
{row('Warranty wording','ACQ wrote "Up to 15 year warranty on tanks and control valves." Steven\'s rule is to say "extended 15 year warranty", never "lifetime". Use Steven\'s wording.')}
{row('Guarantee draft','ACQ\'s "Clean water guarantee" is new copy. Owners approve before anything goes live.')}
{row('$250 credit / $49 deposit','New offers that change price or add a payment step. Owner approval needed.')}
{row('Earlier Hormozi VSL notes (/workspace/bw-reports/hormozi-vsl-dec8)','Same direction: rescript the first 60 to 180 seconds, move 2,500x up, change the end CTA from "someone will reach out" to "book your free water test below", add a mid roll CTA, keep the qualifier. ACQ adds the offer rename and the budget ramp.')}
{row('Page changes','AG posted in HSM tonight that he is "making a big change" going live around 8:20 PM ET. It is not clear if that touches this page. This teardown covers the page as captured at 7:30 PM ET, rechecked unchanged at 7:40 PM ET. AG also asked whether to put a real photo of the Floridian on the funnel (#197926); the page already shows a Floridian Pro product photo in the "Meet the Floridian" section.')}
</table>

<h2>11. Where ACQ lines up with Halbert and Ogilvy (our ad copy standard)</h2>
<table>
<tr><th style="width:30%">ACQ idea</th><th>Halbert / Ogilvy principle</th><th style="width:14%">Match</th></tr>
{row('Keep "What\'s hiding in your tap water?", add a local specific subheadline (Miami Dade, Broward, Palm Beach)','Ogilvy: headlines carry the ad; localize, use news, keep it simple (HCATS #25 to 31). Halbert: specifics make it believable.','<span class="tag t-ok">Match</span>')}
{row('Move the 2,500x PFAS fact to the first 30 seconds','Halbert: interest comes from facts; exact details build believability (BL Ch. 16, 23). Ogilvy: give facts, not adjectives.','<span class="tag t-ok">Match</span>')}
{row('Cut "someone will reach out"; "you pick a time, we show up"','Halbert: close hard and clear, say exactly what to do, how, and why now (BL Ch. 16).','<span class="tag t-ok">Match</span>')}
{row('Named offer "Floridian Home Water Checkup" that stacks report + tests + plan','Halbert: the proposition is "the heart and soul" (BL Ch. 21). Ogilvy: one large, unique promise (HCATS #2).','<span class="tag t-ok">Match</span>')}
{row('"Book by Sunday, $250 credit"','Halbert: every deal needs a believable reason why. The line has a deadline but no reason why. Add a true reason if used.','<span class="tag t-unk">Partial</span>')}
{row('One proof + guarantee block near a CTA','Ogilvy: credible testimonials (Conf ch. 6). Risk reversal is checklist item 9.','<span class="tag t-ok">Match</span>')}
{row('Static top overlay + bigger captions for muted viewers','Ogilvy: pictures and captions sell; every caption is a mini ad (HCATS #33 to 37). Video: promise in first 5 seconds, captions.','<span class="tag t-ok">Match</span>')}
{row('Hero C: "Is South Florida water ruining your skin, fixtures and peace of mind?"','Ogilvy warns against negatives in headlines (HCATS #25 to 31). Skin claims need care. ACQ ranked it last.','<span class="tag t-unk">Weak</span>')}
{row('"Bentonville, Arkansas" contrast','Ogilvy: don\'t name competitors; category contrast is fine. This names a place, not a brand, so it is OK. Never strip it (owner rule).','<span class="tag t-ok">Match</span>')}
{row('Test A, then B, C; ramp budget in steps','Halbert: test small, then roll out (BL Ch. 22). Ogilvy: split run headlines, repeat winners.','<span class="tag t-ok">Match</span>')}
</table>

<h2 class="pb">Appendix A. ACQ AI raw answer 1 (full teardown)</h2>
<pre class="raw">{raw('acq_answer1.txt')}</pre>
<h2 class="pb">Appendix B. ACQ AI raw answer 2 (follow up 1: exact page copy)</h2>
<pre class="raw">{raw('acq_answer2.txt')}</pre>
<h2 class="pb">Appendix C. ACQ AI raw answer 3 (follow up 2: VSL script, offer alternatives, scale plan)</h2>
<pre class="raw">{raw('acq_answer3.txt')}</pre>
<h2 class="pb">Appendix D. Hero VSL transcript (live /vsl-lander, 4:50)</h2>
<pre class="raw">{raw('vsl_transcript_clean.txt')}</pre>
<div class="small">ACQ chat: portal.acquisition.com advisor, chatId cb41fe57. Answers were re-read from the advisor page with a read only script and match the saved files exactly. Working files: /workspace/vsl-lander-acq-dec8/.</div>
</div></body></html>''')
open('vsl_lander_acq_dec8.html','w').write('\n'.join(H))
print('ok')
