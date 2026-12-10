CSS='''@page{size:Letter;margin:13mm}
body{background:#0b1220;color:#e2e8f0;font-family:Helvetica,Arial,sans-serif;margin:0;padding:0 4px;font-size:11.5px;line-height:1.42;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html{background:#0b1220}
h2,h3{page-break-after:avoid}h1{color:#fff;font-size:22px;margin:0 0 4px}h2{color:#fff;font-size:15.5px;margin:0 0 8px}h3{color:#93c5fd;font-size:10.5px;text-transform:uppercase;letter-spacing:.06em;margin:10px 0 3px}
.sub{color:#94a3b8;margin-bottom:12px}
table{border-collapse:collapse;width:100%;margin:6px 0}th{background:#16213a;color:#93c5fd;text-align:left;padding:5px 6px;font-size:10px}
td{border-bottom:1px solid #1e293b;padding:5px 6px;font-size:10.5px;vertical-align:top}
.g{color:#4ade80;font-weight:700}.y{color:#fbbf24;font-weight:700}.r{color:#f87171;font-weight:700}
.box{background:#111b30;border:1px solid #243049;border-radius:8px;padding:9px 12px;margin:8px 0}
.sec{background:#0f1a2e;border:1px solid #243049;border-radius:10px;padding:11px 14px;margin:12px 0}
.nb{page-break-inside:avoid}
li{margin:3px 0}.small{color:#94a3b8;font-size:10px}a{color:#7dd3fc}
.tag{display:inline-block;background:#16213a;color:#fde68a;border-radius:4px;padding:1px 6px;font-size:9.5px}'''
def T(head,rows):
    return '<table><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
H=f'''<!doctype html><meta charset=utf-8><title>AI setter research for Biscayne Water</title><style>{CSS}</style><body>
<h1>AI setters: who is best for Biscayne Water</h1>
<div class=sub>For Steven (HSM V3 #205425) · Dec 10, 2026 ET · primary sources first (vendor docs, help centers, pricing pages, filings), then reviews. Pricing the vendor does not publish is marked <span class=tag>quote required</span>. Third party numbers are labeled as such.</div>

<div class=box><b>Bottom line</b><ol>
<li><b>Do not replace Amanda. Add an AI first touch next to her.</b> ACQ AI's view: we are high ticket, low volume (about 12 leads a day), trust heavy. Use AI to kill idle time, not to run the sale.</li>
<li><b>Our real gap is speed.</b> Median first call was 1h 24m over the last 14 days (31 to 40 min over the last 7). ACQ AI target is under 60 seconds on 80%+ of leads, under 5 minutes on all.</li>
<li><b>Top 3 for us:</b> (1) Close's own Chloe voice agent, (2) Avoca, (3) Hatch. Chloe is already in our CRM, so the pilot can start in days. Avoca is the strongest home service specialist but needs a quote and onboarding.</li>
<li><b>Cole Gordon:</b> verified. He does not have a pure AI setter. His product is <b>SalesKick</b>, an AI sales ops platform (confirmations, reminders, lead scoring, calendar). Built for online application funnels, not home services.</li>
<li><b>Biggest risks:</b> Spanish leads (Chloe is English only), consent and calling hours (Florida and TCPA), and a pilot sample that is small (directional, not proof).</li></ol></div>

<div class=sec><h2>1. Where we are today (our numbers)</h2>
{T(['Metric','Today','Source'],[
['New leads','174 in 14 days (Nov 26 to Dec 9), about 12 a day','funnel check in the Dec 10 gross profit report'],
['Median time to first call','1h 24m over 14 days (31m to 40m over last 7 days)','same report'],
['Lead to real conversation','26% to 39%','same report'],
['Lead to booked in-home','9.8% (17 meetings)','same report'],
['Lead to close','6.9% (12 of 174)','same report'],
['Show rate','<span class=y>not tracked reliably</span> (only 4 attended in-homes proven)','Close does not mark attended'],
['Blended CAC','$1,549 per booking, commissions included','Dec 10 report']])}
<div class=small>The ACQ AI targets Amanda should hear: first touch under 60 seconds on 80%+ of leads, lead to booked from 9.8% to 20%+ over 60 days.</div></div>

<div class="sec nb"><h2>2. What ACQ AI says (advisor chat, Dec 10; advice, checked against our data)</h2>
<ol>
<li><b>Augment, do not replace.</b> "You don't need an AI setter. You have an AI powered Amanda." At about 350 leads a month, going full robot gives up conversion where personalization wins ($100M Leads p.115).</li>
<li><b>What to automate first, in order:</b> (1) instant speed to lead touch that tees up Amanda, (2) confirmations and reminders (low risk, raises show rate), (3) the 0 to 7 day chase where AI sends the texts and humans keep the live calls, (4) no show recovery text 30 minutes after a miss, (5) old lead reactivation (leads 30 to 180 days old, weekly batches), (6) inbound overflow and after hours last.</li>
<li><b>Where AI setters fail:</b> voice AI trying to fully replace a setter on a high ticket sale (kids health, PFAS fear, spouse dynamics; one odd pause and the homeowner hangs up for good), over automation at low volume, and consent. Predictive or prerecorded voice without solid consent is a TCPA and Florida (FTSA) risk.</li>
<li><b>Vendor test in one sentence:</b> if they will not agree to a clean 50/50 A/B inside our CRM, raw event data, written pass or fail metrics and the right to turn it off instantly, we do not buy.</li></ol>
<div class=small>Full answers saved: acq_answer_1_role_and_order.md and acq_answer_2_pilot.md in this report folder.</div></div>

<div class=sec><h2>3. Avoca AI in depth</h2>
{T(['Question','What we verified','Source / status'],[
['What it is','"AI front office for service businesses": AI CSR for inbound calls, Speed to Lead (outbound calls and texts to new leads), Outbound campaigns (unsold estimates, reactivation, maintenance), Coach (scores every call), Hybrid human CSR backup.','avoca.ai; ServiceTitan marketplace listing'],
['Speed to lead','Leads POST to a Speed to Lead intake webhook and get queued for AI outreach; lead needs a valid phone and must match audience rules. Homepage demo shows "Respond &lt;15s". <span class=y>The 15 second claim is Avoca marketing, not independently tested.</span>','help.avoca.ai speed-to-lead overview and lead-intake webhook; avoca.ai'],
['Channels','Voice and SMS, inbound and outbound. Spanish voice demo exists in their help center (we must test Spanish texting and booking ourselves).','help.avoca.ai (demos, outbound)'],
['Home services focus','Yes: HVAC, plumbing, electrical, roofing, restoration, home improvement and more. Deepest integration is ServiceTitan (certified app).','avoca.ai; docs.avoca.ai integrations'],
['Integrations for us','<b>Housecall Pro: native</b> (API key; customer lookup, scheduling, job booking). Google Calendar: native. <b>Close: not on their native CRM list</b> (list: ServiceTitan, HCP, Jobber, HubSpot, Salesforce and others). <b>Calendly: not listed.</b> Workaround: Close webhook to Zapier to Avoca intake webhook; Avoca event webhooks (lead.created, lead.booking_created, voice_call.completed) back to Close; a pause webhook for leads that book outside Avoca; SMS opt out API.','help.avoca.ai provider integrations, webhooks'],
['Proof','Raised $125M+ at a $1B valuation (Series B, Apr 27, 2026; Meritech, General Catalyst, Kleiner Perkins). Site says 1,000+ service leaders; case study Granite Comfort (9 brands, 9 call centers to 1, Yost &amp; Campbell revenue +20% YoY). Testimonials claim booking 55% to 90% and "5 booked vs 43 booked". <span class=y>All customer results are Avoca published, not audited.</span>','Fortune and PR Newswire Apr 27, 2026; avoca.ai'],
['Reviews','No G2 or Capterra review base found (Capterra 0 reviews per two third party write ups). Reddit is mixed: some HVAC and plumbing owners say it took about 2 weeks to tune and now books after hours; others say "my customers just hated it" and some customers hang up on AI.','Toolbelt Index, Trade Picks AI, NextPhone (all third party; Reddit threads quoted via them)'],
['Pricing','<span class=tag>quote required</span> No pricing page (avoca.ai/pricing is a 404). Third party reports, <b>unconfirmed</b>: about $1,100 a month for 1,000 AI minutes plus $600 setup (from a competitor, Upfirst), overage about $1.15 a minute; overall range $1,000 to $3,500 a month. Coach about $200 per CSR.','BestBots, NextPhone, Trade Picks AI'],
['Contract terms','<span class=tag>quote required</span> Not published. Terms say billed in advance and cancel any time (per Trade Picks AI quoting the terms); one write up says custom annual contracts per location. Get the term, notice and auto renew in writing.','unverified'],
['Setup time','"Most customers live within 2 weeks of onboarding" (ServiceTitan listing). One owner said about 2 weeks to feel right.','ServiceTitan marketplace; Reddit via Toolbelt'],
['Limits for us','Sized for call centers and ServiceTitan shops. Our setter flow is Close plus Calendly, which they do not natively cover. We would run it through Zapier, so booking would land in HCP or Google Calendar and we sync to Close and Calendly. Needs A2P text registration (10DLC) for their texts.','our read of the docs']])}</div>

<div class="sec nb"><h2>4. Cole Gordon: verified</h2>
{T(['Item','Finding','Source'],[
['Closers.io','Sales training and a placement company for human setters and closers (coaching, consulting, agency offers). Not software.','closers.io/our-process; MentorExplorer'],
['SalesKick (saleskick.com)','<b>His software.</b> Cole wrote on LinkedIn (Oct 1, 2026): "Me and my CMO Spencer started SalesKick... It&#39;s at $5M a year now." Spencer Vann is listed as founder of SalesKick and CMO of Closers.io. Site: "AI Sales Ops Platform": forms, in form calendar booking (replaces Calendly and Typeform), AI lead scoring (TransUnion financial data), AI confirmations and reminders, "AI Lead Nurture Specialist", smart routing, show rate analytics. Claims: 200+ high ticket businesses, CAC down 20% on average, Closers.io 137% more live calls a day, one client show rate 55% to 70%. <span class=y>Vendor claims.</span>','saleskick.com; Cole Gordon LinkedIn; YouTube "How We Built a $5M/yr SaaS"'],
['Is it an AI setter?','<b>Not really.</b> It confirms, nurtures and scores people who already booked. In his own Jul 2026 course he says automate the first text and email (speed to lead under 5 minutes), use AI or SMS automation to rebook people who did not book, and keep human setters dialing. His model is for online application and booked call funnels.','Modern Creator course notes (Jul 16, 2026)'],
['Pricing','<span class=tag>quote required</span> Schedule a demo. (A $15 to $20 a month ITQlick listing looks like a different product, ignore it.)','saleskick.com'],
['Related','Dialer.io is a speed to lead dialer for human reps; Cole is a listed user. Ownership not verified.','dialer.io'],
['Fit for us','Low. It would replace Calendly and the funnel forms, and it is built for high ticket online offers, not in home visits. <b>Steal the ideas instead:</b> instant first text and email, booking window (cap how far out people can book), AI grading, double booking low grade slots.','our read']])}</div>

<div class=sec><h2>5. Other options, checked</h2>
{T(['Option','What it is','Fit with Close / Calendly / HCP','Price (public?)','Verdict'],[
['<b>Close Chloe Voice Agents</b> (built into Close)','AI calls new leads within minutes, asks qualifying questions, books meetings, sends a scheduling link, transfers to a rep, logs transcript and outcome in Close. Started via a Workflow, a batch or a task. GA Jun 9, 2026.','<b>Native in Close.</b> Calendly via scheduling link. HCP none needed. Voice only (no SMS), <b>English only</b>, US and Canada, outbound only, 3 calls at a time, always says it is AI and recorded, does not check Do Not Call.','Included on all plans; each call uses AI credits plus normal calling rates. Credits per plan 500 to 2,000 per user; extra credits $0.010 to $0.017 each. <span class=y>Credits per minute not found in the docs, ask Close.</span>','<span class=g>Pilot first</span>'],
['<b>Avoca</b>','See section 3','HCP yes; Close and Calendly via Zapier','<span class=tag>quote required</span>','<span class=g>Best specialist</span>'],
['<b>Hatch</b> (owned by Yelp since Feb 2026)','AI texts, emails and calls every lead; rehash of old estimates; one inbox. Strong in home improvement (windows, doors, baths, roofing). Voice in 40+ languages incl. Spanish.','Native CRMs: ServiceTitan, LeadPerfection, Jobber, HubSpot, Salesforce, JobNimbus, AccuLynx and more. <b>No Housecall Pro and no Close found.</b>','<span class=tag>quote required</span>. Annual agreement, per location, platform fee plus usage; outbound AI call to voicemail $0.20, no answer $0.10 (help center via NextPhone). Third party: about $600 a month per location to start (unverified). G2 4.3 from 77 reviews.','<span class=y>Strong 3rd</span>'],
['<b>Revin</b>','AI agents for home improvement call centers (appointment setting, confirmations, rehash). Case study: K&amp;P Remodeling ($25M) Revin sets 32% of appointments and its appointments demo 21% higher than the average CSR.','LeadPerfection, Salesforce, improveit 360, AccuLynx, Builder Prime, ServiceTitan. No Close or HCP found.','<span class=tag>quote required</span>','Watch'],
['<b>Sameday AI</b>','AI answers inbound calls and books jobs. English and Spanish.','Housecall Pro integration yes. Inbound, not a speed to lead setter.','Launch $449 a month (500 min), Scale $789 (1,000 min). Public.','Later, for after hours'],
['<b>Housecall Pro CSR AI</b>','HCP built in AI for calls, chats and texts.','Native to HCP.','CSR AI price not published. HCP plans start $59 a month billed yearly (third party).','Watch'],
['<b>Retell, Bland, Synthflow builds</b>','Voice agent platforms we wire to Close ourselves. Retell has multilingual agents.','Close via API or Zapier (a Close Synthflow Zapier connector exists). We build and own it.','Retell from $0.07 a minute; Bland Start $0.14 a minute, $0 platform fee (both public). Synthflow about $0.11 to $0.24 effective (third party).','Plan B if Chloe falls short'],
['Smith.ai, Goodcall','Receptionists (inbound), not setters','n/a','Smith.ai from $50 a month; Goodcall $79 / $129 / $299 a month.','No'],
['Conversica, 11x','Enterprise AI sales assistant and AI SDR (B2B)','No home service fit shown','G2: Conversica from $2,999 a month, 11x from $3,750 a month.','No'],
['<b>Air AI</b>','Voice AI company','n/a','FTC settlement Mar 24, 2026: banned from marketing business opportunities over deceptive earnings claims.','<span class=r>Avoid</span>'],
['Numa, Rilla','Numa is for car dealerships. Rilla records and coaches in home reps (not a setter).','n/a','Numa quote only','Not a setter'],
['ServiceTitan AI','Needs ServiceTitan. <span class=y>Not researched in depth because we run HCP.</span>','n/a','n/a','Skip']])}
<div class=small>One case study to ignore: a "Clear View Windows +89%" post from RapportAgent reads like a template (invented names, "261x ROI", $299 a month). I did not count it as proof.</div></div>

<div class="sec nb"><h2>6. Open source for Instagram DMs (what AG wanted)</h2>
<ol><li><b>OpenSetter</b> (github.com/xbirimensah/opensetter): MIT license, Instagram comment to DM plus an AI setter that replies in your voice, qualifies and sends the booking link. Draft mode or autopilot per thread, steps aside when a human replies, full audit log. Needs a Meta developer app, a public HTTPS webhook, Postgres and Redis. <span class=y>New and tiny: 2 GitHub stars, last update Oct 26, 2026.</span></li>
<li><b>ig-setter</b> (brodyautomates): n8n + Claude + Supabase dashboard. 29 stars, no license listed.</li>
<li><b>Zernio + Chatwoot + n8n DM responder</b> (GitHub): AI replies with human takeover. We already use Zernio.</li></ol>
<div class=small>Instagram DMs are not our main lead flow (Meta forms, Google, VSL are). This is a side project for organic IG, after the speed to lead pilot. The 24 hour Instagram reply window and Meta app review are the real blockers.</div></div>

<div class="sec nb"><h2>7. Top 3 for Biscayne Water</h2>
{T(['#','Pick','Why','Main risk','Next step'],[
['1','<b>Close Chloe</b> (pilot now)','Lives in Close, no integration, no new contract. Directly attacks the 1h 24m gap with a first call in minutes, transfers hot ones to Amanda, logs everything where Close notes already matter.','English only (we have Spanish leads), voice only, calls need written consent for AI voice, credit cost per minute unknown.','Build agent, test calls, run 14 day A/B (section 8)'],
['2','<b>Avoca</b>','Best home service specialist with real funding and big customers. Has speed to lead, SMS and voice, reactivation and unsold estimate campaigns, HCP native, Spanish demo.','No public price, no native Close or Calendly, about 2 weeks to onboard, call center sized, no real reviews.','Book demo this week. Ask for price, term, exit clause, Spanish, Zapier or webhook plan. Test call with our hardest lead.'],
['3','<b>Hatch</b>','Home improvement in home sales fit (rehash, estimate follow up, SMS plus voice plus email, 40+ languages). Yelp owned.','No HCP or Close integration found, annual per location agreement, quote only.','Ask for a quote and how it would connect to Close. Only after Chloe results.']])}
<div class=small>Not recommended now: SalesKick (wrong funnel), Air AI (FTC), Conversica and 11x (enterprise B2B). Plan B if Chloe is weak: Retell or Bland voice agent wired to Close.</div></div>

<div class=sec><h2>8. 14 day pilot plan</h2>
<h3>Design (from ACQ AI, adjusted for our volume)</h3>
<ol><li><b>Who:</b> new English speaking Meta lead form leads only. Keep Google, referrals and all Spanish leads fully human.</li>
<li><b>Split:</b> 50% AI first touch, 50% current process (Amanda), randomized by lead, same hours, same calendar.</li>
<li><b>AI cohort:</b> Chloe calls within 60 seconds during 9am to 8pm, texts follow from the existing Close cadence (Chloe is voice only), Amanda gets a transfer or a task on every interested lead.</li>
<li><b>Never:</b> quote price, system names or discounts. Hand to a human on contaminant or warranty questions, anger or legal talk, Spanish, or "I'm ready".</li>
<li><b>Caps (ACQ AI, our FTSA rules):</b> no outbound texts outside 9am to 8pm, no more than 3 texts in 24 hours, 6 English texts in the first 7 days. Honor STOP at once.</li></ol>
<h3>Days</h3>
{T(['When','What'],[
['Days minus 3 to 0','Pull the last 30 days of English Meta leads as the baseline. Add an attended or no show field in Close. Confirm Meta form consent covers AI calls and texts. Build the Chloe agent, test calls, set transfer to Amanda, set workflow time limits (batch calls stop at 6pm but workflow calls do not).'],
['Day 1','Turn on 50/50 routing. Same day: book the Avoca demo and request written quotes (Avoca, Hatch).'],
['Days 1 to 3','Daily review of 10 to 20 AI calls with Amanda. Fix only blatant script or compliance issues. No cadence changes.'],
['Days 4 to 10','Hands off. Log daily by cohort: new leads, median seconds to first touch, 24h contact, bookings, shows.'],
['Days 11 to 13','Read lead to booked and show by cohort. Start lead to sold on days 1 to 7 leads.'],
['Day 14','Freeze. Compute all metrics side by side and decide.']])}
<h3>Success metrics and pass lines</h3>
{T(['Metric','Today','AI passes if'],[
['Speed to lead (median to first touch)','1h 24m','60 seconds or less, and 30+ seconds faster than human'],
['Contact rate (2 way talk in 24h)','26% to 39% (real conversation, any time)','55% or more, no more than 5 points below human'],
['Lead to booked in-home (7 days)','9.8%','20% or more, or within 10% (relative) of human'],
['Show rate','not tracked','within 5 points of human or better'],
['Cost per booked appointment','not tracked per appointment (blended CAC $1,549 per close)','AI cost per booking at or below human'],
['Lead to sold (leading read)','6.9%','within 10% (relative) of human']])}
<h3>Day 14 decision (ACQ AI)</h3>
<ol><li><b>Scale</b> to 80 to 100% of new English Meta leads if every line above passes and there are zero serious compliance issues.</li>
<li><b>Iterate</b> 14 more days if speed and contact crush human but booked or sold is 10 to 25% worse.</li>
<li><b>Kill</b> if booked or sold is more than 25% worse, or any compliance or bad customer incident.</li></ol>
<div class=box><b>Honest limits:</b> at about 12 leads a day, English Meta leads may be about half, so each side gets roughly 40 leads. That is directional, not proof (<span class=y>pull the exact English Meta count first</span>). Close rate is slow, so the 14 day read is mainly speed, contact, booked and show. If the sample is too thin, run 21 days.</div></div>

<div class=sec><h2>9. What we need from you</h2>
<ol><li><b>Owner OK</b> to run the pilot (no calls or texts go out until you say go).</li>
<li><b>Consent wording:</b> OK to add "calls and texts, including AI voice" to the Meta lead form so AI calls are covered. Ask our lawyer if you want a second opinion.</li>
<li><b>Close access:</b> confirm our Close plan and AI credit balance, and a budget cap for credits.</li>
<li><b>Which number</b> Chloe calls from (a dedicated local number or Local Presence) and which Amanda backup picks up transfers.</li>
<li><b>Amanda, 30 minutes</b> for the call flow and handoff rules, plus her comp so we can price cost per booking.</li>
<li><b>Steven on the Avoca and Hatch demo calls</b> so we get written price, term and exit clause.</li></ol>
<div class=small>What I do: build and test the agent, set the 50/50 split, the daily tracking sheet, and the day 14 readout. Nothing contacts a lead until you say go.</div></div>

<div class=sec><h2>10. Not verified</h2><ul>
<li>Avoca and Hatch real prices and contract terms (quote only). All Avoca and Hatch customer results are vendor published.</li>
<li>Avoca's 15 second response claim, Spanish texting and booking, and how Zapier based Close intake behaves.</li>
<li>Chloe credits per minute and how good it sounds in Miami accents. Needs test calls.</li>
<li>Current Close plan and credit balance. I did not look inside the account.</li>
<li>ServiceTitan AI, Rilla and Numa not researched in depth (not our stack or not a setter).</li>
<li>Legal: consent and calling hours are from vendor docs and ACQ AI, not a lawyer.</li></ul></div>

<div class=sec><h2>Sources</h2><ul class=small>
<li>Avoca: avoca.ai; docs.avoca.ai/config/integrations; help.avoca.ai (provider integrations, speed to lead overview, lead intake webhook, outbound compliance, llms.txt); marketplace.servicetitan.com/partner/avoca-ai; Fortune Apr 27, 2026; PR Newswire Apr 27, 2026.</li>
<li>Avoca pricing and reviews (third party): bestbots.com/avoca-pricing; getnextphone.com/blog/avoca-alternative; tradepicksai.com/tools/avoca; toolbeltindex.com/tools/avoca; getmacha.com.</li>
<li>Cole Gordon: closers.io/our-process; saleskick.com and /products-sales-ops and /why/case-studies; linkedin.com/posts/cole-gordon (Oct 1, 2026); Spencer Vann on LinkedIn; dialer.io; moderncreator.app course notes Jul 16, 2026; YouTube KeL_PJtqoWU.</li>
<li>Close Chloe: help.close.com (Set up a Voice Agent; Chloe FAQ; AI Credits).</li>
<li>Hatch: usehatchapp.com/pricing and /product/voice-ai; getnextphone.com/blog/hatch-ai-review. Revin: revin.ai/case-studies/k-p-remodeling and /home-improvement. Sameday: sameday.ai/pricing. HCP AI Team: housecallpro.com/features/ai-team.</li>
<li>Voice platforms: retellai.com/pricing; bland.ai/pricing. Smith.ai and Goodcall pricing pages. G2 listings for Conversica and 11x.</li>
<li>Air AI: FTC complaint and Mar 24, 2026 settlement (ftc.gov; PYMNTS; TCPA.com).</li>
<li>Open source: github.com/xbirimensah/opensetter, brodyautomates/ig-setter.</li>
<li>ACQ AI advisor answers, Dec 10 (this folder).</li></ul></div>
</body>'''
open('index.html','w').write(H)
print('ok',len(H))
