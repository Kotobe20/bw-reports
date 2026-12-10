CSS='''@page{size:Letter;margin:14mm}
body{background:#0b1220;color:#e2e8f0;font-family:Helvetica,Arial,sans-serif;margin:0;padding:0 4px;font-size:12px;line-height:1.45;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html{background:#0b1220}
h1{color:#fff;font-size:22px;margin:0 0 4px}h2{color:#fff;font-size:16px;margin:0 0 8px}h3{color:#93c5fd;font-size:11px;text-transform:uppercase;letter-spacing:.06em;margin:10px 0 3px}
.sub{color:#94a3b8;margin-bottom:14px}
table{border-collapse:collapse;width:100%;margin:6px 0}th{background:#16213a;color:#93c5fd;text-align:left;padding:6px;font-size:10.5px}
td{border-bottom:1px solid #1e293b;padding:6px;font-size:11px;vertical-align:top}
.g{color:#4ade80;font-weight:700}.y{color:#fbbf24;font-weight:700}.r{color:#f87171;font-weight:700}
.box{background:#111b30;border:1px solid #243049;border-radius:8px;padding:10px 12px;margin:8px 0}
.sec{background:#0f1a2e;border:1px solid #243049;border-radius:10px;padding:12px 14px;margin:14px 0;page-break-inside:avoid}
.f{font-family:Menlo,Consolas,monospace;background:#16213a;padding:4px 8px;border-radius:5px;color:#fde68a;display:inline-block}
li{margin:3px 0}.small{color:#94a3b8;font-size:10.5px}'''
def sec(n,title,what,formula,today,target,gap,levers):
    return f'''<div class=sec><h2>{n}. {title}</h2>
<h3>What it is (5th grade)</h3><div>{what}</div>
<h3>Formula</h3><div class=f>{formula}</div>
<h3>Where we are today</h3><div>{today}</div>
<h3>Target</h3><div>{target}</div>
<h3>Gap</h3><div>{gap}</div>
<h3>Top levers</h3><ol>{''.join(f'<li>{l}</li>' for l in levers)}</ol></div>'''
S=[]
S.append(sec(1,'Gross profit (GP)',
 'You sell a water system for money. You had to pay for the tank, the parts and the installer. What is left in your pocket after that is gross profit. Gross margin is the same thing as a percent of the price.',
 'Gross profit = revenue − COGS &nbsp; where COGS = equipment + install labor + install materials + reworks',
 'Install-only GP is <b>57% to 65%</b> across the four packages (list and prepay), about <b>63% at list</b>. Per package at list: MIN 63.6%, DUAL 62.0%, LITE 65.2%, PRO 61.2%. At prepay: MIN 59.0%, DUAL 57.7%, LITE 61.3%, PRO 57.3%. Install labor + materials is $590 per install (Nov actual was 13.2% of revenue) plus $81 rework. WH-RO is only an estimate (69%) because no real quote exists.<br><span class=small>Not in these numbers: card or financing fees (about 1% of revenue in Nov), warranty reserve. ACQ AI says warranty repairs and freight are COGS and financing fees are not.</span>',
 'To land a 40% contribution margin with CAC + commission at about 25% of revenue you need about <b>65% to 70% GP on the install</b> (ACQ AI).',
 'About 2 to 7 points short on the install, and MIN and DUAL fail the 40% contribution test at list. At prepay LITE fails too.',
 ['Price and mix: push buyers up from MIN and DUAL. Minimum price for 40% contribution is $5,307 for MIN and $6,380 for DUAL (list is $4,492 and $5,992).','Cost: equipment quotes on MIN, LITE and PRO still use sheet plugs, so get real invoices. Hold install labor at about $500 to $590 and keep rework under $81.']))
S.append(sec(2,'LTV (lifetime gross profit)',
 'How many dollars you keep from one customer over their whole life with you, after paying the cost of each thing you sold them. The install, plus salt and filter refills, plus a Biscayne Care plan, plus friends they send you.',
 'LTV = GP of install + GP of refills + GP of Care plan + GP from referrals',
 'Install-only LTV is about <b>$3,965 to $4,317</b> per customer ($3,965 = 63% of the $6,293 booked average order; $4,317 is the earlier working number, 68.6%). <b>True lifetime LTV is unknown.</b> Refills, Care plans and referrals are small and not tracked per customer today, so I will not guess them.<br><span class=small>ACQ AI worked example only, not our data: $200 a year of refill GP for 5 years, $400 a year of Care GP for 3 years, 0.3 referrals per customer. That example gives about $3,490 on top of the install.</span>',
 'LTV high enough that LTV ÷ CAC is at least 3.',
 'At today’s CAC ($1,549) we need LTV of $4,647. That is $330 to $680 more per customer than install-only.',
 ['Start tracking recurring GP per customer: one HCP or QBO tag for refills, Care plan, and referral source on every customer.','Sell a Care plan or salt and filter plan at install. ACQ AI first reply on this (Dec 9) called $600 to $800 of extra lifetime GP a realistic goal.']))
S.append(sec(3,'CAC (cost to get a customer), including commissions',
 'How much money you spend to win one new customer. If you would stop spending it the day you stopped wanting new customers, it belongs in CAC: ads, tools, and the commission you pay the setter and closer.',
 'CAC = (ad spend + tools + commissions [+ agency fees + sales payroll]) ÷ new customers',
 'Blended CAC <b>$1,549</b> per new booking (Nov 26 to Dec 9): $20,135 ÷ 13 bookings. That is ads $14,504 (Meta $12,705, Google $1,263, Yelp $180, CallRail $355) plus commissions $5,632. Marketing-only is $1,075. <b>It is not fully loaded:</b> agency fees and sales payroll are not in it.<br><span class=small>Sensitivity: the funnel check counts 12 verified closes ($74,812 sold), not 13 bookings ($81,804 booked). On 12 the CAC is $1,678.</span>',
 'CAC that gets LTV ÷ CAC to 3 or better: at most about $1,320 to $1,440 on install-only LTV.',
 'About $110 to $230 per customer too high (more once agency fees and payroll are added).',
 ['Speed to lead and contact rate. Median time to first call was 1h 24m over 14 days (31m to 40m over the last 7 days). Faster calls turn the same ad spend into more booked appointments.','Count commission once. ACQ AI and the blended CAC both include commission inside CAC, so Steven’s contribution formula must not subtract commission a second time.']))
S.append(sec(4,'LTV : CAC ratio',
 'For every $1 you spend to get a customer, how many $ of gross profit do you get back over their life? At 3 to 1 you get $3 back for $1. Below that, growth eats your cash.',
 'LTV:CAC = LTV (lifetime gross profit) ÷ CAC',
 'Install-only: <b>2.6x to 2.8x</b> ($3,965 to $4,317 ÷ $1,549). On 12 closes (CAC $1,678): 2.4x to 2.6x. True lifetime ratio: <b>not known</b> until recurring GP is tracked.',
 '<b>3:1 minimum</b>; ACQ AI says 3.5 to 4:1 is a good growth target. Their reason: businesses that could not scale were almost always under 3:1, and once above 3:1 they took off ($100M Leads p.145 to 146).',
 'Below the minimum by 0.2x to 0.4x. Two ways to close it: raise LTV $330 to $680, or cut CAC $110 to $230.',
 ['Add recurring GP (Care plan, salt, filters) and referrals to LTV.','Cut CAC through speed to lead, show rate and close rate, not by cutting ad spend blindly.']))
S.append(sec(5,'Blended conversion rate',
 'Out of every 100 people who raise their hand (leads), how many do the thing we want, across all channels combined (Meta, Google, SEO, Instagram, referrals). The thing we want can be a real talk, a booked visit, or a sale. The denominator is always <b>all leads</b>.',
 'Blended conversion = people who reached the stage ÷ total leads (all channels)',
 'Nov 26 to Dec 9, <b>174 new leads</b> (verified, tests removed):<br>• Lead to a real conversation: <b>26%</b> (46 leads with a call of 120s or more) to <b>39%</b> (67 leads with a call of 30s or more). At least numbers, from transcribed recordings.<br>• Lead to booked in-home: <b>9.8%</b> (17 Close meetings, 3 canceled).<br>• Lead to close: <b>6.9%</b> (12 of 174).<br>• Show rate: <b>not known</b>. Only 4 attended in-homes are proven, and 3 of those sold.<br><span class=small>Close does not mark attended reliably, so show rate and show-to-close need tracking before they can be trusted.</span>',
 '<b>35% to 40%</b> blended. <b>Open question:</b> ACQ AI says it almost certainly means lead to a real conversation (call or in-home), not lead to sale. ACQ AI stage benchmarks for paid home-service leads: lead to appointment 35 to 55%, appointment to show 60 to 80%, show to sold 20 to 35%, which multiplies to about 4 to 15% lead to sold. Please confirm with Alex and Doug which stage they meant.',
 'If 35 to 40% means real conversations, we are at the low end to on target (26% to 39%). Lead to booked is the big gap: 9.8% vs 35 to 55%. Lead to close at 6.9% is inside the 4 to 15% benchmark.',
 ['Booked-appointment rate: speed to lead, the VSL lander and setter follow-up. This is where the biggest gap sits.','Track show rate: add an attended or no-show field in Close or HCP for every in-home.']))
S.append(sec(6,'80% gross profit (long term)',
 'Keep 80 cents of every dollar after paying to deliver. For a business that sells a product and installs it, this is a very high bar, so it only makes sense as a lifetime number across install, plans and refills.',
 'Gross margin % = gross profit ÷ revenue (lifetime: all purchases together)',
 'Install-only <b>57% to 65%</b>. Lifetime gross margin is not known.',
 '<b>80% long term.</b> ACQ AI reads this as <b>lifetime</b> gross margin, not the install alone: install at 65 to 70%, then Care plans, refills and referrals pull the lifetime number toward 80%.',
 'My math, not ACQ AI: at 63% install GP on a $6,293 order, reaching 80% lifetime needs about <b>$11,000 of recurring revenue per customer</b> at a 90% margin. Refills and Care plans will not do that. So 80% is probably not reachable by refills alone. It needs a much higher install margin, a big financing or service margin, or it means something else. <b>Ask Alex and Doug exactly what they mean by 80%.</b> The number that is required for 40% contribution is 65% to 70% on the install.',
 ['Raise the install GP to 65% to 70% first (price, mix, equipment cost). That is what pays for the 40% contribution.','Build recurring GP with Care plans and salt and filters and measure it, then see how far the lifetime margin really moves.']))
body=''.join(S)
stack='''<table><tr><th>Line</th><th>Today (about)</th><th>Target</th><th>Note</th></tr>
<tr><td>Revenue</td><td>100%</td><td>100%</td><td>$6,293 booked average order</td></tr>
<tr><td>COGS (equipment + install + rework)</td><td>about 37%</td><td>30% to 35%</td><td>from the Dec 9 margins report</td></tr>
<tr><td><b>Gross profit</b></td><td><b>about 63%</b> (57 to 65)</td><td>65% to 70%</td><td>needed for 40% contribution</td></tr>
<tr><td>CAC incl. commission</td><td>24.6% ($1,549 ÷ $6,293)</td><td>about 25%</td><td>not fully loaded</td></tr>
<tr><td><b>Contribution</b></td><td><b>about 38%</b> (44% on the $4,317 figure)</td><td>40%</td><td>MIN and DUAL fail, LITE and PRO pass at list</td></tr>
<tr><td>Fixed costs</td><td class=y>not measured here</td><td>20%</td><td>rent, admin, owner pay, software</td></tr>
<tr><td><b>Net</b></td><td class=y>not known</td><td>20%</td><td>if fixed is 20%, net would be about 18%</td></tr></table>
<div class=small>Formula check from ACQ AI: contribution = gross margin − (CAC + commission). With CAC + commission at 25% of revenue, you need 65% gross margin to reach 40% contribution; at 30% you need 70%.</div>'''
H=f'''<!doctype html><meta charset=utf-8><title>Gross profit, LTV, CAC from first principles</title><style>{CSS}</style><body>
<h1>Gross profit, LTV, CAC and conversion from first principles</h1>
<div class=sub>Biscayne Water · for Steven (HSM V3 #204169) · Dec 10, 2026 ET · explained at a 5th grade level, with real numbers from Nov 26 to Dec 9 · framework explanations from ACQ AI (advice, checked against our own data)</div>
<div class=box><b>The one-minute version</b>
<ol><li><b>Gross profit</b> is price minus what it costs to deliver. Today about 63%, need 65% to 70%.</li>
<li><b>LTV</b> is all the gross profit one customer gives you. Install-only about $4.0k to $4.3k. Refills, Care and referrals are not tracked yet.</li>
<li><b>CAC</b> is what it costs to win a customer, commissions included. $1,549 today, not fully loaded.</li>
<li><b>LTV:CAC</b> today is 2.6x to 2.8x. The minimum is 3x.</li>
<li><b>Blended conversion</b>: 26% to 39% reach a real conversation, 9.8% book an in-home, 6.9% close. Need to confirm what 35 to 40% means.</li>
<li><b>80% gross profit</b> only works as a lifetime number and looks out of reach for a product installer without something big. Confirm what Alex and Doug mean.</li></ol></div>
<table><tr><th>Metric</th><th>Today</th><th>Target</th><th>Gap</th></tr>
<tr><td>Gross profit % (install)</td><td class=y>57% to 65% (about 63%)</td><td>65% to 70% (80% lifetime)</td><td class=y>2 to 7 pts</td></tr>
<tr><td>LTV (install only)</td><td class=y>$3,965 to $4,317</td><td>at least $4,647 at today's CAC</td><td class=y>$330 to $680</td></tr>
<tr><td>CAC incl. commissions</td><td class=y>$1,549 (not fully loaded)</td><td>$1,320 to $1,440 or less</td><td class=y>$110 to $230</td></tr>
<tr><td>LTV : CAC</td><td class=y>2.6x to 2.8x</td><td>3x minimum</td><td class=r>0.2x to 0.4x</td></tr>
<tr><td>Blended conversion</td><td class=y>26% to 39% real talk; 9.8% booked; 6.9% closed</td><td>35% to 40% (definition to confirm)</td><td class=y>depends on definition</td></tr>
<tr><td>Contribution margin</td><td class=y>about 38% (29% to 47% by package)</td><td>40%</td><td class=y>about 2 pts</td></tr></table>
{body}
<div class=sec><h2>7. How it all fits the 40 / 20 / 20 stack</h2>
<h3>Plain version</h3><div>Take each $100 of sale. Pay to deliver it (COGS). What is left is gross profit. Pay to win it (CAC and commission). What is left is contribution. Pay the fixed bills. What is left is net profit. 3:1 LTV:CAC and the gross margin targets are the same ladder seen from two sides.</div>
{stack}</div>
<div class=sec><h2>What we do not know yet, and what to track</h2><ol>
<li><b>Lifetime LTV.</b> Track refill, Care plan and referral GP per customer in HCP or QBO. Until then LTV is install-only.</li>
<li><b>Fully loaded CAC.</b> Add agency fees and sales payroll to the numerator.</li>
<li><b>Show rate.</b> Add attended or no-show on every in-home appointment (Close meeting outcome or HCP).</li>
<li><b>Package-level COGS.</b> Real invoices for MIN, LITE, PRO and a real WH-RO quote replace the sheet plugs and the estimate.</li>
<li><b>Fixed costs and net.</b> Not measured in this report.</li>
<li><b>Meaning of the 35 to 40% and 80% targets.</b> Confirm with Alex and Doug.</li></ol></div>
<div class=sec><h2>Sources</h2><ul class=small>
<li>ACQ AI (advisor chat), Dec 10: first-principles explanations (/workspace/acq_ai/answers/20261210_024456.md), install cost in GP (20261210_023332.md), LTV:CAC floor of 3:1 and 3.5 to 4:1 growth target (Dec 9 answer).</li>
<li>Margins by package: prepay-margins-dec9 (COGS from WPS quotes and Leo invoice E46075, labor $590, rework $81).</li>
<li>CAC: blended-cac-dec9 (Meta, Google, Yelp, CallRail, commissions; 13 bookings, $81,804 booked, booked AOV $6,293).</li>
<li>Funnel: funnel_verify_dec9 (174 leads, 17 booked in-homes, 12 closes for $74,812, call lengths from Close recordings).</li></ul></div>
</body>'''
open('index.html','w').write(H)
print('ok')
