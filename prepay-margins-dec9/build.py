import html
items=[('MIN (Standard)',4492,3992,964.15,590,'COGS: Nov 6 WPS quotes + sheet plug (no newer invoice)'),
('DUAL (dual 10x54)',5992,5393,1608.15,590,'COGS: Leo E46075 Nov 30 ($1,129 kit + $190 RO + $30 freight, 7% tax) + sheet plug'),
('FLO-LITE',7492,6743,1937.20,590,'COGS: sheet 11/9 build ($167 plug unverified)'),
('FLO-PRO',10992,9992,3595.20,590,'COGS: sheet 11/9 build ($759 plug unverified)'),
('WH-RO (ESTIMATE)',34492,29992,9000,1500,'COGS NOT KNOWN: estimate, see notes')]
REW=81; CACA=1549; ADCAC=1116; COMM=0.10
def m(x): return f'${x:,.0f}' if x>=0 else f'−${-x:,.0f}'
def cls(p): return 'g' if p>=.4 else ('y' if p>=.37 else 'r')
rows='';rowsB='';mins=''
for n,p,pp,c,l,src in items:
    L=l+REW
    for lab,price in (('list',p),('prepay',pp)):
        gp=price-c-L; a=gp-CACA; b=gp-ADCAC-COMM*price
        rows+=f'<tr><td><b>{n}</b> {lab}</td><td class=n>{m(price)}</td><td class=n>{m(c)}</td><td class=n>{m(L)}</td><td class=n>{m(gp)}</td><td class=n>{gp/price*100:.1f}%</td><td class=n>{m(CACA)}</td><td class=n>{m(a)}</td><td class="n {cls(a/price)}">{a/price*100:.1f}%</td><td class="{cls(a/price)}">{"PASS" if a/price>=.4 else "FAIL"}</td></tr>'
        rowsB+=f'<tr><td><b>{n}</b> {lab}</td><td class=n>{m(price)}</td><td class=n>{m(ADCAC)}</td><td class=n>{m(COMM*price)}</td><td class=n>{m(b)}</td><td class="n {cls(b/price)}">{b/price*100:.1f}%</td><td class="{cls(b/price)}">{"PASS" if b/price>=.4 else "FAIL"}</td></tr>'
    mins+=f'<tr><td><b>{n}</b></td><td class=n>{m((c+L+CACA)/0.6)}</td><td class=n>{m((c+L+ADCAC)/0.5)}</td><td class=n>{m(p)}</td><td class=n>{m(pp)}</td><td>{html.escape(src)}</td></tr>'
CSS='''body{background:#0b1220;color:#e2e8f0;font-family:Helvetica,Arial,sans-serif;margin:28px;font-size:12px}
h1{color:#fff;font-size:22px;margin:0 0 4px}h2{color:#fff;font-size:15px;margin:22px 0 6px}.sub{color:#94a3b8;margin-bottom:14px}
table{border-collapse:collapse;width:100%;margin:6px 0}th{background:#16213a;color:#93c5fd;text-align:left;padding:6px;font-size:10.5px}
td{border-bottom:1px solid #1e293b;padding:6px;font-size:11px}.n{text-align:right;white-space:nowrap}th.n{text-align:right}
.g{color:#4ade80;font-weight:700}.y{color:#fbbf24;font-weight:700}.r{color:#f87171;font-weight:700}.box{background:#111b30;border:1px solid #243049;border-radius:8px;padding:10px 12px;margin:8px 0}
li{margin:4px 0}.small{color:#94a3b8;font-size:10.5px}'''
H=f'''<!doctype html><meta charset=utf-8><title>Prepay and save margins</title><style>{CSS}</style>
<h1>Gross and contribution margin at the new prices, plus prepay and save</h1>
<div class=sub>Biscayne Water · for Steven (HSM V3 #202269) · Dec 9, 2026 ET · Steven's framework: gross profit = revenue − COGS − install labor (incl. materials and reworks). Contribution = gross profit − CAC − rep commission. Target 40%.</div>
<div class=box><b>Prices read from the photo (zoomed and checked):</b> MIN $4,492 → prepay $3,992 ($500 off) · DUAL $5,992 → $5,393 (10% off) · FLO-LITE $7,492 → $6,743 (10% off) · FLO-PRO $10,992 → $9,992 ($1,000 off) · WH-RO $34,492 → $29,992 ($5,000 off, but $34,492 − $5,000 = $29,492; the note says $29,992, so I used $29,992 as written).</div>
<h2>1. Main result: CAC $1,549 per booking (already includes commissions)</h2>
<div class=small>Blended CAC Nov 26 to Dec 9 = ads + tools + commissions ÷ 13 new bookings = $20,135 ÷ 13 (report blended-cac-dec9). Because commissions are already inside it, no extra commission line is added here, so nothing is counted twice.</div>
<table><tr><th>Package</th><th class=n>Price</th><th class=n>COGS</th><th class=n>Install labor + materials + rework</th><th class=n>Gross profit $</th><th class=n>Gross %</th><th class=n>CAC (incl. comm.)</th><th class=n>Contribution $</th><th class=n>Contribution %</th><th>vs 40%</th></tr>{rows}</table>
<h2>2. Check: ad CAC $1,116 plus a full 10% rep commission</h2>
<div class=small>Ads + Yelp + CallRail only = $14,504 ÷ 13 = $1,116, then the sheet's full 10% commission on the price. Stricter, because the real blended commission last 14 days was about 6.9% of booked revenue.</div>
<table><tr><th>Package</th><th class=n>Price</th><th class=n>Ad CAC</th><th class=n>Commission 10%</th><th class=n>Contribution $</th><th class=n>Contribution %</th><th>vs 40%</th></tr>{rowsB}</table>
<h2>3. Minimum price for a 40% contribution margin</h2>
<table><tr><th>Package</th><th class=n>Min price, main case</th><th class=n>Min price, 10% commission check</th><th class=n>New list</th><th class=n>Prepay</th><th>COGS source</th></tr>{mins}</table>
<div class=small>Formula: main = (COGS + labor + $1,549) ÷ 0.60. Check = (COGS + labor + $1,116) ÷ 0.50.</div>
<h2>Cost assumptions and sources</h2><ol>
<li><b>COGS (inventory and equipment).</b> From the BW MARGINS 2.0 sheet COGS Build tab (WPS quotes Oct to Nov) and Leo invoices E46075 (Dec 2 refresh for Dual 10x54). Standard, Lite and Pro have no newer invoice, so they use the Nov 6 quotes plus the sheet's "other" plug (Standard −$58, Lite +$167, Pro +$759), which is not tied to any quote. Tax 7% and freight included. Work file: /workspace/margins_acq_dec8.</li>
<li><b>Install labor + materials: $590 per install.</b> Nov actual, $19,578 (26 installer payments $14,182 + $5,396 Home Depot/Lowe's) over the roughly 33 installs in Nov = 13.2% of revenue. Frank's latest payment was $550 (Mercury ACH Dec 3). Installer payments Nov 1 to Dec 8 had a median of $500. The sheet used $400 to $550, which was low. One flat number for all four packages; the bigger packages probably cost more labor (not modeled).</li>
<li><b>Rework: $81 per install</b> (the sheet's own Sep to Nov average, was $0 in the Margins tab).</li>
<li><b>CAC $1,549</b> per booking, 14 days Nov 26 to Dec 9, Meta-only override (Steven's rule). It is not fully loaded (agency fees and sales payroll are not in it).</li>
<li><b>Commission:</b> sheet rule is 10% of price at full commission. Actual last 14 days $5,632 on $81,804 booked (6.9%), made up of Amanda 5%, Eddie 10% own sale, Matt 12%, plus the 2% Eddie override on Amanda's Meta sales.</li>
<li><b>Not included:</b> card or financing fees (about 1% of revenue in Nov), warranty reserve, David split, sales payroll. The prepay price may save some financing fees, but I did not credit that.</li>
<li><b>WH-RO is an estimate, not a cost we know.</b> No quote or invoice exists and the sheet has it blank. I used COGS $9,000 (a whole-house RO unit with storage tank and booster pump, roughly $4,000 to $8,000 retail at public sellers like Crystal Quest, plus Floridian Pro style pretreatment about $3,600) and $1,500 labor. Send me the real quote and I will fix it. Range tested: at $12,000 COGS the main case contribution at $34,492 is still about 56%, so it passes either way.</li>
<li><b>Prepay math note:</b> the prepay column assumes the same COGS, labor and CAC. The commission in check 2 is 10% of the lower prepay price.</li></ol>
<div class=small>Sheet formulas were not changed. Prior work: margins_acq_dec8 (Dec 8) and blended-cac-dec9.</div>'''
open('index.html','w').write(H)
