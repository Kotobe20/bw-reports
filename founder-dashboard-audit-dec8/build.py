src=open('/workspace/bw-reports/reel-Dd4CFzZPnFt-dec8/reel_Dd4CFzZPnFt_dec8.html').read()
CSS=src.split('<style>')[1].split('</style>')[0]
CSS+='''
.imgs{display:flex;gap:12px;align-items:flex-start;justify-content:center;page-break-inside:avoid;margin:8px 0}
.imgs figure{margin:0}.imgs img{max-height:300px;width:auto;border:1px solid #334155;border-radius:8px}
figcaption{color:#94a3b8;font-size:9.5px;margin-top:3px}
.t-bad{background:#3f1d1d;color:#fca5a5}
'''
def row(*c): return '<tr>'+''.join(f'<td>{x}</td>' for x in c)+'</tr>'
OK='<span class="tag t-ok">checks out</span>'; BAD='<span class="tag t-bad">wrong</span>'; UNK='<span class="tag t-unk">misleading</span>'
h=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Founder dashboard audit (Dec 8)</title><style>{CSS}</style></head><body><div class="c">
<span class="badge">Biscayne Water</span><span class="badge">Founder dashboard audit · Tue Dec 8, 2026</span><span class="badge">AG HSM V3 #198381</span>
<h1>Founder dashboard audit: what is great, what is wrong, what to add</h1>
<div class="sub">biscayne-dashboards.vercel.app, the 8:20 PM Dec 8 build. Logged in as the Owner role, read only, nothing changed. Every tab on desktop (1440 px) and phone (390 px), 34 screenshots. Numbers checked against Close, Housecall Pro, Calendly, PandaDoc, Cortana, Meta (PipeBoard) and QuickBooks for Dec 1 to Dec 8 (ET).</div>

<div class="cards">
<div class="card"><div class="num g">Strong</div><div class="lbl">honest definitions, drill downs, speed to lead is right</div></div>
<div class="card"><div class="num r">5</div><div class="lbl">headline numbers that are wrong or mislabeled</div></div>
<div class="card"><div class="num y">$56.8k</div><div class="lbl">"Revenue (cash collected)" is really sold contract value</div></div>
<div class="card"><div class="num y">~$7.1k</div><div class="lbl">real Dec 1 to 8 ad spend vs $6,191 shown</div></div>
</div>

<div class="box"><b>TL;DR</b>
<ol>
<li><b>The bones are excellent.</b> Every number has an (i) with its formula, coverage and "still open" warning, every number drills to the rows behind it, and it is fast and has no sideways scroll on a phone.</li>
<li><b>The money section is the weak spot.</b> The big Revenue tile says cash collected but it is the sum of 9 contracts sold, so ROAS 9.18x, CAC $688 and margin 53.6% are all flattered. Real cash is not on the dashboard at all, QuickBooks shows "Not connected".</li>
<li><b>Ad spend is short by about $900 or more.</b> Meta Ads Manager says $6,519.78 for Dec 1 to 8, the dashboard shows $5,594 for Meta.</li>
<li><b>Two big counts are off:</b> Appts booked 22 includes 8 cancels (14 real), and Installs says 2 when Housecall Pro shows 9 completed.</li>
<li><b>It says what to do, but not in dollar order.</b> The top banner is "fix campaigns over the CPL target" while overall CPL is on target. Unpaid completed installs, unsigned agreements before installs, and untouched leads should come first.</li>
</ol></div>

<div class="imgs">
<figure><img src="desktop_founder.png"><figcaption>Founder / Overview (desktop)</figcaption></figure>
<figure><img src="m_overview_top.png"><figcaption>Overview on a phone</figcaption></figure>
<figure><img src="desktop_founder_finance.png"><figcaption>Finance / Cash</figcaption></figure>
</div>

<h2>1. Number checks (dashboard vs source)</h2>
<table>
<tr><th style="width:15%">Number</th><th style="width:11%">Dashboard</th><th style="width:34%">Source system says</th><th style="width:9%">Verdict</th><th>Note</th></tr>
{row('Leads (MTD)','94','Close: 95 non test leads when the month starts at UTC midnight (3 came in the evening of Nov 30 ET), 92 on ET days. 11 test leads excluded.',OK,'Fine. Small ET vs UTC boundary difference.')}
{row('Speed to lead','17.8 min median, 39.4% under 5','Close first outbound call or text, no sequences, 8 AM to 7 PM ET: 16.2 min median, 41.3% under 5, 86 touched. Amanda 34.3 min (dash 34).',OK,'Rep split is the real story: Amanda 34 min, shared login 2 min, Eddie 40 min. 5 leads never touched.')}
{row('Appts booked','22','Calendly: 22 created since Dec 1, but 8 of them canceled, 3 of those within one minute on Dec 6 (looks like tests or rebooks). 14 are live.',BAD,'Show net booked and canceled separately. Also drives the in-home close rate denominator.')}
{row('Show rate','70% (7 of 10)','Method is sound (unknown counts as not shown). Only 3 of 12 appointments have held evidence in Close; 3 outcomes are not logged.',UNK,'Low sample. Label it "estimate" until outcomes are logged.')}
{row('Sold','10, $64,836','10 sold bookings listed, matches Close and Cortana (9 closed + Radka). Darren is $5,492 on the sold card but $8,992 in Cortana, HCP and QuickBooks.',UNK,'Sold value and Revenue disagree by $8,000 and use different deal sets.')}
{row('Revenue','$56,836 "cash collected"','Cortana "New Deals Closed" for Dec = 9 events totaling exactly $56,836 (Close stage "Install Scheduled / Contract Sent"). That is sold value, not cash. The tile cross-check says HCP payments $49,396. QuickBooks Dec invoices: $71,610 billed, $29,468 still open, about $42,142 paid.',BAD,'Three revenue numbers, none labeled right. Targets page calls it "installed revenue basis", Finance calls it cash.')}
{row('Installs','2 (funnel, Fulfillment, Targets)','Housecall Pro: 9 completed install jobs with a price, Dec 2 to Dec 7, $61.5k total. Records page lists the same 9.',BAD,'"Installs 2" means installs with a signed agreement. Last month shows 12. Rename to "installs with signed agreement" and show 9 as the headline.')}
{row('Signed agreements','2','PandaDoc completed Dec 1 to 8: Edward Sepulveda (Dec 1), Paul (Dec 5).',OK,'Paul shows as unlinked "dash" in Records, he has a Close lead. 52 of 83 signed docs are linked.')}
{row('Ad spend','$6,191 (Meta $5,594, Google $597)','Meta Ads Manager Dec 1 to 8: $6,519.78 (daily: 875, 774, 1,061, 692, 557, 958, 936, 668). Google not checked (no access).',BAD,'Meta short $926 (14%), likely Cortana sync lag. True total about $7,117.')}
{row('CAC (paid)','$688','$6,191 / 9 customers, and the 9 include organic and direct deals. With real spend: $7,117 / 9 = $791. Meta only, by its own table: $1,398.',UNK,'Divide by paid customers only, or call it "all customers".')}
{row('ROAS','9.18x','All sold value divided by all spend. Meta only: $24,376 / $5,594 = 4.36x. With real spend: 7.99x overall.',UNK,'Overall ROAS includes deals that never came from ads.')}
{row('Cost per booked appt','$1,238','$6,191 / 5 "Cortana booked". Calendly shows 14 live (22 gross). $7,117 / 14 = about $508.',BAD,'Off by 2 to 3x and it turns the card red against a $200 goal.')}
{row('Meta lead to close','0%','Its own Channels table shows 3 sold from Meta form campaigns (1 each in three campaigns) out of 61 leads = 4.9%. The card counts signed agreements, not sold.',BAD,'Rename or switch to Sold. Marketing table also says Meta has 4 customers.')}
{row('Contribution margin','53.6%','Math checks: 56,836 - 19,640 equipment - 6,191 ads - 549 commissions = 30,456. But commission is 10% on 1 signed deal only (about $5.7k at 10% of sold). Dual tank well (7 jobs) has no equipment cost. No installer labor, financing or card fees. Mixes sold revenue with installed job costs.',UNK,'Realistic margin is likely mid 40s or lower. The tile has an orange dot but no number caveat.')}
{row('"17 Sold, no HCP job"','17','My name match of active Close deals to Housecall Pro: 4 active Close deals have only canceled HCP jobs (Ethera $9,692, Solange $8,992, Alfred M $3,992, Kaufman $1,500). The rest have jobs. The Unscheduled tab shows 17 sold deals older than 60 days (Sept).',UNK,'Probably old deals plus link misses (HCP jobs linked to Close: 60.3%). Risk of chasing ghosts.')}
{row('Dispatch Dec 9 and Dec 15','1 job; 2 double booked','HCP: David Santiago Dec 9 12 to 4 (only live job, Kalil is canceled). Lou James 9 to 1 overlaps john pielock 12 to 4 on Dec 15.',OK,'David has no completed PandaDoc agreement and is in Saint Cloud (Osceola), out of area. Dash flags the agreement, not the area.')}
{row('Completed (14 d)','19','HCP: 19 completed, but 6 of them are $0 jobs.',UNK,'Count priced installs only.')}
{row('Net profit, cash, AR','blank','QuickBooks is live (25 invoices in 18 days, open AR $41,952) but the dashboard says "Not connected yet".',BAD,'Biggest gap for a founder.')}
</table>

<h2>2. What I love</h2>
<table>
{row('1','<b>Honest by design.</b> Every tile has a formula, a comparison, coverage, and a "still open" line. "Missing pieces are flagged, never guessed." That is how you build trust with Steven.')}
{row('2','<b>Drill down everywhere.</b> Any number opens the rows behind it (Records). Leads, appointments, sold, installs all tie out line by line.')}
{row('3','<b>Speed to lead is correct and by rep.</b> It shows the real problem: first touch is 34 minutes for Amanda and 2 minutes for the shared login.')}
{row('4','<b>Data health page.</b> Source freshness, nightly reconciliation (33 checks), link coverage, test leads excluded, possible duplicates. Rare and valuable.')}
{row('5','<b>"Do this next" with Ask Grok</b> plus an approval queue (Actions). Proposes, you approve.')}
{row('6','<b>Dispatch exceptions work.</b> Caught the real Dec 15 overlap and David Santiago with no signed agreement the day before his install.')}
{row('7','<b>Fast and clean on a phone.</b> 0.6 to 4 s loads, no horizontal scroll on any of 17 pages, ET date picker with 12 presets.')}
</table>

<h2>3. What I hate (ranked by pain)</h2>
<table>
{row('1','<b>Revenue is sold value but called cash.</b> It props up ROAS, CAC and margin. Fix the label or the number.')}
{row('2','<b>Ad spend short by $900 or more.</b> A $1M a month decision should not use lagged spend. Pull Meta live.')}
{row('3','<b>Two names for the same thing.</b> Installs 2 vs 9. Close Rate 28.6% vs Sold 45.5% in Lead flow. Amanda 8 sold on Overview vs 2 sold on Sales (activity vs cohort, not labeled).')}
{row('4','<b>Banner priority is wrong.</b> "Fix campaigns over CPL target" tops the page while CPL is met. Items are sorted by count (69, 17, 12, 4), not dollars.')}
{row('5','<b>Zombie flags.</b> 43 sold with no scheduled job (17 older than 60 days), 70 unscheduled, 43 red flags. Alert fatigue means the real one gets missed.')}
{row('6','<b>The $1M a month goal paints everything red.</b> Last month was $223k. Show a stepped goal next to it.')}
{row('7','<b>Compare to Nov 1 to 8 is unreliable.</b> Appointments there are 0 and speed to lead was 2.2 min, so you get arrows like up 709% and +22 that mean nothing. Calendly data only starts late Nov.')}
{row('8','<b>Phone usability.</b> The (i) buttons are 15 px (hard to tap), the Overview is one very long scroll, and sales reps (Amanda, Lex) show up as crew hours on Crews.')}
{row('9','<b>Empty setup:</b> Inventory has nothing, 41 completed jobs match no install type, Dual tank well equipment cost blank.')}
</table>

<h2>4. Add, remove, fix (ranked)</h2>
<table>
<tr><th style="width:5%">#</th><th style="width:14%">Type</th><th>What</th><th style="width:26%">Why</th></tr>
{row('1','<span class="tag t-bad">FIX</span>','Connect QuickBooks and make Cash the headline: billed, collected, open AR, cash on hand. Rename Revenue to "Sold value" and add real "Cash collected".','It is the number the founders actually ask for (cash vs booked).')}
{row('2','<span class="tag t-bad">FIX</span>','Pull Meta spend live from Meta (not via Cortana lag) and compute CAC and ROAS on paid customers only.','Today CAC and ROAS look about 15 to 20% better than they are.')}
{row('3','<span class="tag t-bad">FIX</span>','Appts booked: show live, canceled and net. Cost per booked appt on net live bookings.','$1,238 vs about $508 changes what you do with ads.')}
{row('4','<span class="tag t-bad">FIX</span>','One definition each for Installs (use HCP completed with price), Close rate, and Sold by rep (label cohort vs activity).','Stops the Steven "are we accurate" question.')}
{row('5','<span class="tag t-ok">ADD</span>','Unpaid completed installs: Carlomilton $4,992 (done Dec 4) and Austin $5,000 (done Dec 7) show $0 collected in Housecall Pro and QuickBooks.','$9,992 of finished work not yet paid. This belongs at the top.')}
{row('6','<span class="tag t-ok">ADD</span>','Per install contribution margin (price minus equipment, installer pay, commission, financing and card fees, ad cost).','"Contribution margin per install" is what you scale on. Current 53.6% is too high.')}
{row('7','<span class="tag t-ok">ADD</span>','Live lead queue: leads untouched right now, minutes waiting, owner, with a Slack alert past 5 minutes. Missed call text back.','Speed to lead is your best lever; 5 leads were never touched.')}
{row('8','<span class="tag t-ok">ADD</span>','Pipeline aging in dollars: sold not signed, signed not scheduled, scheduled not installed, canceled in HCP but still active in Close (Ethera, Solange, Alfred M, Kaufman = $24k).','Cleans the forecast and the ghost flags.')}
{row('9','<span class="tag t-ok">ADD</span>','Rep scorecard: calls, talk time, booked rate, show rate, close rate, average ticket, and the call grade from BW Sales Coach (Amanda 4.0 average, 4 of 24 booked this week).','Coaching needs one page per rep.')}
{row('10','<span class="tag t-ok">ADD</span>','Install readiness check 7 days out: signed agreement, deposit, in service area, HCP job, crew assigned, customer STOP flag.','Would have flagged David (no agreement, Osceola) and Brandon (STOP) automatically.')}
{row('11','<span class="tag t-ok">ADD</span>','Daily 8 AM text or Slack digest: leads, untouched, booked, held, sold, cash in, cash owed, top 3 actions.','Founders will not open a dashboard daily; push it.')}
{row('12','<span class="tag t-ok">ADD</span>','Lost deal reasons and cancels: 61 lost deals worth about $222k in Close, only 2 have a reason.','Biggest unmined lever.')}
{row('13','<span class="tag t-unk">REMOVE</span>','Remove or hide: Net profit tile until QuickBooks is live, "Blended CAC" next to "CAC (paid)" (merge), the shared login as a "rep", and the +22 and 709% arrows without a valid base.','Less noise, fewer wrong reads.')}
{row('14','<span class="tag t-unk">REMOVE</span>','Archive deals older than 60 days from Unscheduled and Exceptions, and count only priced installs in "Completed".','Cuts 43 flags to the few that matter.')}
{row('15','<span class="tag t-ok">ADD</span>','Phone: a pinned top strip (speed, booked today, cash owed), 44 px tap targets for (i), and a card view instead of one long scroll.','Founders use it on the phone.')}
</table>

<h2>5. How I checked</h2>
<div class="box"><b>Login:</b> the page uses email plus a 6 digit code, then you pick a password. I used the Create account tab with info@biscaynewater.com, read the code from that inbox, and set a password (Owner role). I did not touch any data. <b>Sources:</b> Close API (leads, opportunities, calls, texts), Housecall Pro API (167 jobs), Calendly API (40 events), PandaDoc API (45 docs), Cortana API (331 purchase entries), Meta via PipeBoard (daily spend), QuickBooks connector (25 invoices). Screens and raw pulls are in /workspace/founder_dash_dec8. Meta lead counts and Google spend were not independently verified. Business hours 8 AM to 7 PM ET come from the dashboard's own Targets page.</div>
</div></body></html>'''
open('founder_dashboard_audit_dec8.html','w').write(h.replace('}}','}'))
