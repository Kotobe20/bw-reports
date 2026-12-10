import html
CSS=open('/workspace/bw-reports/acq-gp-explainer-dec10/build.py').read().split("CSS='''")[1].split("'''")[0]
CSS+='''
img{max-width:100%;border-radius:8px;border:1px solid #243049;display:block;margin:6px auto}
.two{display:flex;gap:10px}.two>div{flex:1}
.q{border-left:3px solid #93c5fd;padding:4px 10px;color:#cbd5e1;margin:6px 0;background:#0d1628}
.pb{page-break-before:always}
.kpi{display:inline-block;background:#16213a;border:1px solid #243049;border-radius:8px;padding:6px 10px;margin:3px;font-size:11px}
.kpi b{color:#fff;font-size:15px;display:block}
a{color:#93c5fd}
'''
def E(s): return s
S=[]
S.append('''<h1>VSL lander + thank-you page: full grade, speed, and the CTR question</h1>
<div class=sub>Biscayne Water · for Steven · Thu Dec 10, 2026 (ET) · pages audited live today: biscaynewater.com/vsl-lander/ and /vsl-thank-you/ · grades from ACQ AI (3 questions today) plus my own audit, Meta Ads data, Close CRM and Lighthouse</div>
<div class=box><b>The short version</b><ol>
<li><b>The 5% is not our outbound CTR.</b> Our VSL ads' outbound CTR is <b>2.49%</b> (Nov 30 to Dec 10), and on these website ads it's the same as link CTR. CTR (all), which also counts likes, profile taps and video expands, is <b>3.39%</b>. Only small ads hit about 5% CTR (all): CEO vs Sales at 5.5% on $15 of spend, and Miami-Dade 2500x at 4.7% on $69.</li>
<li><b>Measure link CTR, which equals outbound CTR for these ads.</b> Mark Builds Brands says to use CTR (link) and CPC (link), with a 3% minimum and 4% ideal. We're under that at 2.49%, and the last 2 days fell to 1.6 to 1.7%.</li>
<li><b>Speed is not the big leak.</b> 88% of link clicks become a landing page view (12% drop-off). Mark's red line is a 10 to 20% drop-off. Lighthouse mobile: lander 88, thank-you page 79.</li>
<li><b>The page and form are the big leak.</b> About 7% of landing page views become a CRM lead, and 1.9% book. ACQ AI's target is 20 to 25% lead per view, and 50 to 60% of leads booking.</li>
<li><b>ACQ AI overall grade: C+, "usable, not scalable".</b> The thank-you VSL also gets <b>C+</b>. ACQ wants about 3 minutes; ours is 79 seconds.</li>
<li><b>Tracking gap.</b> The ad set optimizes on the "Lead" pixel, which only fires after a qualified step 2. That's just 6 events in 11 days. No Schedule event fires when someone books, so Meta can't learn who books.</li></ol></div>''')

S.append('''<div class=sec><h2>1. What Grok and ACQ AI said before (Dec 8 to 10)</h2><ol>
<li><b>Dec 8:</b> I graded Doug's 7 VSLs with ACQ frameworks. Lander VSL: 5.6 (C). Thank-you VSL: 6.9 (B-). Gaps across all 7: no customers on camera, a guarantee in only one, no urgency, and the best hook (Miami-Dade 2,500x PFAS) buried.</li>
<li><b>Dec 8 to 10, ACQ AI on the lander:</b> drop the top banner and phone, keep headline, video, button and proof above the fold, cut a form question, and merge "Sound familiar?" and "3 simple steps" into one Pain, Plan, CTA block. ACQ graded the thank-you VSL 6/10 (C+): add proof, sell the visit as a checkup, make a stronger decision-maker ask, add a CTA.</li>
<li><b>Still open from before:</b> the "Sound familiar" + "3 steps" merge is not live (still two blocks with a double heading). Calendly still asks for the phone again. The thank-you VSL hasn't been re-recorded. The lander VSL edits haven't been made. A separate ACQ answer today (already sent to you) says to copy the thank-you "us vs them" chart to the lander and move "Meet the Floridian" down.</li></ol></div>''')

S.append('''<div class="sec pb"><h2>2. The CTR question: which CTR, and what the 5% is</h2>
<h3>Meta's 3 CTRs (all use impressions as the denominator)</h3>
<table><tr><th>Metric</th><th>Counts</th><th>Our VSL ads, Nov 30 to Dec 10</th></tr>
<tr><td><b>CTR (all)</b></td><td>Every click: link clicks plus likes, comments, shares, profile or page-name taps, and expanding the video or photo</td><td>3.39% (334 clicks / 9,866 impressions)</td></tr>
<tr><td><b>CTR (link click-through rate)</b></td><td>Clicks on the ad's link to its destination. For instant-form ads this includes opening the form, which never leaves Meta.</td><td>2.49% (246 / 9,866)</td></tr>
<tr><td><b>Outbound CTR</b></td><td>Only clicks that take people <b>off</b> Facebook or Instagram to our website</td><td class=g>2.49% (246 / 9,866), the same as link CTR because the ad goes straight to the site</td></tr></table>
<div class=small>Meta definitions: <a href="https://www.facebook.com/business/help/284415655604125">About Link Clicks and Outbound Clicks</a> and <a href="https://en-gb.facebook.com/business/help/674769555983979">Clicks (all) vs Link clicks</a>. Warning: at <b>account</b> level, outbound CTR is only 0.27% and link CTR is 1.67%, because most of our spend is instant-form ads. Their clicks open a Meta form, so they count as link clicks but not outbound clicks. Never compare the VSL campaign to an account-wide CTR.</div>
<h3>What Mark Builds Brands says</h3><ul>
<li>X thread, "How to find why your Facebook ads are not profitable": the columns to set up are "amount spent, link clicks, content views, <b>cpc (link), CTR (link)</b>..." <a href="https://x.com/markbuildsbrand/status/1272905507309846535">x.com/markbuildsbrand/status/1272905507309846535</a></li>
<li>Same thread: "Link click to content view drop off is greater than 10-20%, your load speed is too slow... CTR is &lt;3%, your creative isn't getting people to click to your page." <a href="https://x.com/markbuildsbrand/status/1272906448067067911">x.com/markbuildsbrand/status/1272906448067067911</a></li>
<li>YouTube, "The Real Bottleneck in Every Ad Account": "For link CTR, aim for at least 3%. The absolute minimum, bro. 3%. Ideally 4%... native static 5 or 6%." CPC per link is "ultimately the main metric." <a href="https://www.youtube.com/watch?v=u52lxtAPsGU">youtube.com/watch?v=u52lxtAPsGU</a></li>
<li>YouTube, "i asked claude to find me a $1k/day product" (12:36 to 14:25): watch CPC, CTR and CPM. "This is your link CPC, just to be clear." Under a 3% CTR means "a serious creative issue". CPMs over $80 in the US are high. <a href="https://www.youtube.com/watch?v=1KrsOagtWgM">youtube.com/watch?v=1KrsOagtWgM</a></li>
<li>YouTube, "how to diagnose why you're losing money on ads": split ad problems (CPC, CTR, CPM) from funnel problems (page step rates). Conversion rate is a lagging indicator. <a href="https://www.youtube.com/watch?v=-PXEAz27dhw">youtube.com/watch?v=-PXEAz27dhw</a></li>
<li>Also: he judges CRO tests by earnings per view, not conversion rate. "copy my landing page template" <a href="https://www.youtube.com/watch?v=IIm60Qk4VEs">youtube.com/watch?v=IIm60Qk4VEs</a></li></ul>
<div class=small>I didn't find a post where he uses the words "outbound CTR". He says "link CTR" / "CTR (link)". For a website ad like ours, that's the same number as outbound CTR. His numbers are ecommerce benchmarks. Local high-ticket ads in 3 counties will have higher CPMs and CPCs, so treat them as directional. I couldn't search his Instagram (no access). The YouTube quotes come from transcripts and summaries.</div>
<h3>So what is the "5%"?</h3><ul>
<li>No CTR on the VSL campaign as a whole is 5%. Campaign CTR (all) is 3.39%. The best day was Dec 5 at 4.83% CTR (all).</li>
<li>At the ad level, CTR (all) is 5.52% on CEO vs Sales (163 impressions, $15) and 4.70% on Miami-Dade 2500x (404 impressions, $69). If someone read 5%, it was most likely <b>CTR (all) on one small ad or one day</b>. That number includes likes and video taps.</li>
<li>If "5%" meant the page's own click-through (visitors who become leads), that's about <b>7%</b> of landing page views (15 Meta leads in Close / 216 views).</li></ul>
<h3>The chain of metrics to watch (VSL campaign, Nov 30 to Dec 10, $1,295 spend)</h3>
<table><tr><th>Step</th><th>Metric</th><th>Now</th><th>Target</th></tr>
<tr><td>Ad</td><td>Outbound (link) CTR</td><td class=r>2.49% (1.6 to 1.7% last 2 days)</td><td>3% min, 4% ideal (Mark)</td></tr>
<tr><td>Ad</td><td>CPC (link) / CPM</td><td class=r>$5.26 / $131</td><td>as low as possible; Mark's $1.50 and $80 are ecommerce numbers</td></tr>
<tr><td>Load</td><td>Landing page views / link clicks</td><td class=g>88% (216/246)</td><td>80 to 90%+ (Mark: drop-off under 10 to 20%)</td></tr>
<tr><td>Page</td><td>Lead (step 1) / landing page view</td><td class=r>about 7% (15/216)</td><td>20 to 25% (ACQ AI)</td></tr>
<tr><td>Form</td><td>Qualified (step 2) / view</td><td class=y>2.8% (6 pixel Leads)</td><td>track it</td></tr>
<tr><td>Booking</td><td>Booked in-home / lead</td><td class=y>27% (4/15), 1.9% of views</td><td>50 to 60% of leads, 10 to 12% of views (ACQ AI)</td></tr>
<tr><td>Money</td><td>Cost per booked visit</td><td>about $324</td><td>cost per show and per sale next</td></tr></table>
<div class=small>Sources: Meta Ads API insights for campaign PD_PARTNERSHIP_WEB_FUNNEL_CBO (the only campaign whose ads send to /vsl-lander/). Close CRM: 21 leads since Nov 30 with the lander as First Landing Page, 15 of them with Meta parameters, and 4 with status Booked In-Home. The ad set optimizes for the pixel event LEAD with a 1-day click window. That event fires only for qualified step-2 submits: 6 events in 11 days.</div></div>''')

S.append('''<div class="sec pb"><h2>3. ACQ AI full grade: overall C+ ("usable, not scalable")</h2>
<table><tr><th>Section</th><th>Score</th><th>Why (ACQ AI)</th></tr>
<tr><td>Headline</td><td>7</td><td>Clear, but a generic fear headline instead of one concrete promise</td></tr>
<tr><td>Subhead</td><td>7</td><td>Pre-frames education but doesn't sell the outcome or the free test</td></tr>
<tr><td>VSL hook</td><td>7</td><td>Shower glass image is solid, but Promise, Pain, Proof, Plan, Picture aren't stacked in the first 30 to 60 seconds</td></tr>
<tr><td>VSL body</td><td>6</td><td>Good education. Founder intro comes only at 2:08, and objections aren't handled</td></tr>
<tr><td>VSL offer / CTA</td><td class=r>3</td><td>First CTA at 4:24, no urgency, no clear "what happens next"</td></tr>
<tr><td>Proof</td><td>8</td><td>92 reviews and 8 call clips are strong, maybe overused on the lander</td></tr>
<tr><td>Mechanism / table</td><td>8</td><td>Great differentiation, but 15 rows is overkill for cold traffic and belongs lower</td></tr>
<tr><td>3 steps section</td><td class=g>9</td><td>Very clean</td></tr>
<tr><td>CTA buttons</td><td>6</td><td>Enough buttons, but the copy is generic, not value-based</td></tr>
<tr><td>Booking flow</td><td class=r>5</td><td>Bottom sheet, 2 forms, phone asked twice, then Calendly</td></tr>
<tr><td>Speed</td><td>7</td><td>Lander is fine. The thank-you page is heavy for mobile</td></tr>
<tr><td>Thank-you page</td><td>6</td><td>No visible date and time, no add-to-calendar, no reconfirm</td></tr>
<tr><td>Tracking</td><td class=r>3</td><td>No Schedule event, and Lead fires only on qualified step 2, so Meta can't learn who books</td></tr></table>
<h3>ACQ AI's top 5 fixes, in order</h3><ol>
<li><b>Rebuild the booking flow:</b> calendar on the page, no bottom sheet, never ask for phone or email twice, and pass data through with hidden fields. Show the next 3 days only.</li>
<li><b>Rescript the VSL open and close:</b> the first 60 seconds in Promise, Pain, Proof, Plan, Picture order, plus an on-screen "Book your free in-home test" every 60 to 90 seconds.</li>
<li><b>Simplify the lander:</b> hero, 3 steps, pain bullets, a short mechanism, one proof block, risk reversal. Aim to triple the lead rate.</li>
<li><b>Fix tracking:</b> fire Lead on the step-1 submit, a custom QualifiedLead on step 2, and Schedule on Calendly confirmation.</li>
<li><b>Upgrade the thank-you page:</b> show the exact appointment details, add calendar buttons, and use the video to pre-handle price and "talk to my spouse".</li></ol>
<h3>Cut / add / order (ACQ AI)</h3><ul>
<li><b>Cut:</b> duplicate "us vs them" rows on both pages (keep the top 5). Keep only one proof block on the lander and move the other to the thank-you page. Replace the Instagram follower count above the fold with "Trusted in 1,000+ South Florida homes".</li>
<li><b>Add:</b> mini "what happens next" bullets right under the main CTA, and risk-reversal bullets.</li>
<li><b>Mobile order:</b> hero, 3 steps, pain bullets, Floridian with a 5-row table, one proof block, risk reversal and warranties, final CTA plus an FAQ snippet.</li></ul>
<div class=box><b>Compared with the ACQ answer already sent to you (chart move):</b> they <b>agree</b> on the big point: the free test is the hero, and "Meet the Floridian" moves down and gets shorter. They <b>differ</b> on 4 smaller points. (1) The earlier answer keeps reviews and call videos together; today's says only one proof block on the lander. (2) The earlier answer keeps the Instagram follower count; today's swaps it for 1,000+ homes. (3) The earlier answer keeps the full table with shorter copy; today's cuts it to 5 rows. (4) The earlier answer puts pain before the 3 steps; today's puts the 3 steps first. My call: ship the order already sent to you (hero, pain + 3 steps, what happens at your test, reviews + videos, chart, Floridian, CTA). Then A/B test the two deltas that matter: one proof block vs two, and the 5-row table.</div>
<div class=small>ACQ AI also suggested risk-reversal lines like "no money due until after install" and a "clean water guarantee". I haven't verified either as a real Biscayne policy, so don't use them until an owner confirms.</div></div>''')

S.append('''<div class="sec pb"><h2>4. My page audit (live, Dec 10)</h2>
<div class=two><div><h3>Lander, phone fold (390 x 844)</h3><img src="lander_m_fold.jpg"></div><div><h3>Thank-you page, phone fold</h3><img src="ty_m_fold.jpg"></div></div>
<h3>Lander findings</h3><ol>
<li><b>Above the fold is right:</b> headline, VSL, button and proof all fit on a 390 x 844 phone (button at 660 px).</li>
<li><b>The VSL contradicts the page.</b> At 4:08 to 4:44 Doug says "Someone from the team is going to reach out... when you see our call, please pick up". The page asks them to book now. The first spoken CTA comes at 4:24 of 4:50, and Doug introduces himself at 2:08. There are no customers in the video.</li>
<li><b>We can't see VSL engagement.</b> The video autoplays muted, and the VSLPlay event only fires when someone taps "Tap for sound". So we don't know how many people actually watch.</li>
<li><b>Redundancy:</b> "3 SIMPLE STEPS" plus "BETTER WATER STARTS WITH THREE SIMPLE STEPS" is two headings for one idea. "Sound familiar" and "3 steps" are still separate blocks (ACQ said merge them on Dec 10). Five identical "Book my free water test" buttons plus a sticky bar.</li>
<li><b>Fluff and length for cold traffic:</b> the 15-row Floridian table plus fine print takes about 1,100 px (1.3 phone screens) of product detail before any review. The page is about 6,300 px tall, roughly 7.5 phone screens.</li>
<li><b>The strongest proof is buried:</b> the 8 customer call videos start at about 5,370 px, near the bottom.</li>
<li><b>Desktop:</b> the VSL box shows a small vertical picture with blurred sides, and a large empty band sits under the fold (minor, since most Meta traffic is mobile).</li>
<li><b>Phone number line:</b> another job is removing it right now, at Steven's request. Not counted here.</li></ol>
<h3>Full page on a phone, top to bottom (left to right)</h3><img src="lander_m_full_cols.jpg">
<div class=small>The "Book my free water test" bar near the top of column 1 is the sticky bar, captured by the full-page screenshot.</div>
<h3 class=pb>Booking flow: tap, step 1, step 2, Calendly, Calendly details (test data)</h3><img src="flow.jpg">
<ol>
<li><b>About 5 screens</b> from tap to booked: step 1 (name, mobile, email, SMS consent checkbox), step 2 (5 tap questions plus ZIP), Calendly day and time, Calendly details, confirm.</li>
<li><b>The phone is asked twice.</b> Calendly's "Send text messages to" box can't be prefilled. Home Address is required in Calendly.</li>
<li><b>Mixed message:</b> the page says "free water test", but Calendly says "Book your In-Home Water <b>Consultation</b>" with a cartoon mascot. "Select a Day" sits below the fold inside the sheet.</li>
<li><b>Tracking:</b> after Calendly confirms, the lander only changes the heading to "You're booked". No Meta Schedule event fires. The thank-you page's own code comment says one fires on the lander, but the live code doesn't. Calendly then redirects to /vsl-thank-you/, which fires PageView only.</li></ol>
<h3>Thank-you page findings</h3><ol>
<li>No appointment date, time or tech name. No add-to-calendar. No "reply YES to confirm".</li>
<li>The 79-second video is one 10.9 MB MP4 that autoplays muted (one file, about 1.1 Mbps, not streamed). Lighthouse saw 6.1 MB of it download during load.</li>
<li>Good: it says "Your appointment is booked!", plus the 3-step visit, a "Before we arrive" checklist, the decision-maker ask, the us vs them chart, call videos, reviews, and a change-your-time phone line.</li></ol>
<h3>Full thank-you page on a phone</h3><img src="ty_m_full_cols.jpg">
<h3>Tracking found on both pages</h3>
<div class=small>Meta pixel 29342304545402779 (PageView; lander custom events VSLPlay, VSLComplete, FormOpen, LeadStarted, CallVideoPlay; Lead on qualified step 2), GA4 G-Y6PLHDVHZS, Cortana hub script (use.biscayne.everydaywater.co), Calendly. Also an "MGX" visitor-ID script from cdata.mpio.io (about 70 KB) with an unknown owner. Ask who added it and whether anyone uses it. No CallRail swap.js request showed up in my test loads. I blocked CallRail, Meta, GA and Cortana event calls in all of them.</div></div>''')

S.append('''<div class="sec pb"><h2>5. Speed (Lighthouse 12, mobile, simulated slow 4G, Dec 10)</h2>
<table><tr><th>Metric</th><th>Lander</th><th>Thank-you</th><th>Good</th></tr>
<tr><td>Performance score</td><td class=g>88</td><td class=y>79</td><td>90+</td></tr>
<tr><td>First contentful paint</td><td>1.8 s</td><td>1.6 s</td><td>under 1.8 s</td></tr>
<tr><td>Largest contentful paint (LCP)</td><td class=y>3.1 s (the VSL video)</td><td class=y>2.7 s (the video)</td><td>under 2.5 s</td></tr>
<tr><td>Total blocking time</td><td class=y>250 ms</td><td class=r>650 ms</td><td>under 200 ms</td></tr>
<tr><td>Layout shift (CLS)</td><td class=g>0</td><td class=g>0</td><td>under 0.1</td></tr>
<tr><td>Page weight</td><td>2.6 MB</td><td class=r>7.1 MB</td><td>under 2 to 3 MB</td></tr>
<tr><td>Video weight on load</td><td>1.6 MB of HLS segments (4:50 VSL, 720p or 432p)</td><td class=r>6.1 MB of a 10.9 MB single MP4 (79 s)</td><td></td></tr>
<tr><td>Server response</td><td>120 ms</td><td>120 ms</td><td>under 600 ms</td></tr></table>
<div class=small>Biggest scripts on both pages: Google tag 195 KB, Meta pixel config 107 KB plus fbevents 102 KB, Cortana 49 KB, and MGX 70 KB uncompressed. Real-world check from Meta: 88% of link clicks became landing page views, so slow load costs about 12% of clicks, which is inside Mark's 10 to 20% line. The PageSpeed Insights API was over its daily quota, so I used Lighthouse on the box with CallRail blocked. Fixes: serve the thank-you video as HLS like the lander (or at least compress it to about 3 MB), and delay the Google tag and MGX until after load.</div></div>''')

open('/tmp/vslqc/out/part1.html','w').write(''.join(S))
print('ok')
