import json, csv, html, collections, subprocess, datetime as dt
S = json.load(open('/workspace/bw_books_daily/out/latest_summary.json'))
QS = json.load(open('/workspace/bw_books_daily/inputs/qbo_snapshot.json'))
NOV_NI = QS['pl']['2026-11-01..2026-11-30']['net_income']
R = list(csv.DictReader(open('/workspace/bw_books_daily/out/ledger_line_items.csv')))
for r in R: r['amount'] = float(r['amount']) if r['amount'] else 0.0
def m(x, d=2): return (f"-${abs(x):,.{d}f}" if x < 0 else f"${x:,.{d}f}")
def pct(a, b): return f"{100*a/b:.1f}%" if b else "n/a"
E, D, CP, QB = S['expenses'], S['deposits'], S['cash_proof'], S['qbo_booked']
nov = S['completeness']['2026-11']
bsacc = (S.get('bs') or {}).get('accounts', {})
qnov_exp, qnov_inc = QB['nov_expenses'], QB['nov_income']
cash_proxy = round(nov['digest_in'] - nov['digest_out'], 2)
hcp_only = [r for r in R if r['qbo_match'] == 'hcp_only_not_in_qbo']
noinv = [r for r in R if r['qbo_match'] == 'no_invoice_found']
unm_total = D['unmatched_total']
top = S['top_expenses'][:12]
acc = S['by_suggested_account'][:10]
F = S['flags']
def f(k): return F.get(k, {'count': 0, 'amount': 0})
topups = [r for r in R if r['payee'] in ('Viktor', 'xAI')]
tech = [r for r in R if r['payee'].startswith('TechLine')]
agency = [r for r in R if r['payee'] in ('David Parrottino', 'Stryker Design')]
sellos = [r for r in R if r['payee'].startswith('Sellos')]
contr = [r for r in R if 'NEEDS_W9_1099' in r['flags'].split(';')]
today = dt.datetime.now().strftime('%a %b %-d, %Y')

CSS = """@page{size:letter;margin:0.42in;background:#0b0f14}
*{box-sizing:border-box;-webkit-print-color-adjust:exact!important;print-color-adjust:exact!important}
html,body{margin:0;background:#0b0f14;color:#e6edf3;font-family:Poppins,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font-size:12px;line-height:1.45}
.c{max-width:920px;margin:0 auto;padding:8px 10px 18px}
h1{font-size:21px;color:#fff;margin:0 0 4px;line-height:1.2;background:linear-gradient(135deg,#053659,#0b2238);border:1px solid #1d4a72;border-radius:12px;padding:12px 14px}
h1+p{color:#b9d7f0;font-size:11px}
h2{font-size:16px;color:#FAB3B4;border-left:3px solid #FBBF24;padding-left:10px;margin:18px 0 8px;page-break-after:avoid}
h3{font-size:13px;color:#fff;margin:12px 0 5px;page-break-after:avoid}
a{color:#78DBFF}p{margin:0 0 6px;color:#cbd5e1}strong,b{color:#fff}li{color:#cbd5e1;margin:0 0 4px}
code{background:#16202d;color:#FBBF24;padding:0 4px;border-radius:4px;font-size:10.5px}
table{border-collapse:collapse;width:100%;margin:4px 0 10px;font-size:10.5px}
th,td{border:1px solid #1f2a3b;padding:5px 6px;vertical-align:top;color:#cbd5e1;text-align:left}
th{background:#16202d;color:#fff}tr{page-break-inside:avoid}td.n,th.n{text-align:right;white-space:nowrap}
.kpi{display:flex;gap:8px;margin:10px 0}.kpi div{flex:1;background:#121a25;border:1px solid #1f2a3b;border-radius:10px;padding:8px 10px}.kpi b{display:block;font-size:20px;color:#78DBFF}.kpi b.r{color:#fda4af}.kpi b.y{color:#FBBF24}.kpi span{font-size:10px;color:#9fb3c8}
.rule{background:#1a1420;border:1px solid #3b1d2a;border-left:4px solid #FBBF24;border-radius:10px;padding:10px 14px;margin:8px 0;color:#e6edf3;font-size:12.6px;line-height:1.5}
.p{display:inline-block;padding:1px 8px;border-radius:8px;font-weight:700;font-size:10.5px}.ok{background:#0f3d2a;color:#6ee7b7}.bad{background:#4a1520;color:#fda4af}.mid{background:#43320c;color:#fcd34d}
small,.small{color:#8ea3bb;font-size:10px}"""

def tbl(head, rows, nums=()):
    h = ''.join(f'<th class="{"n" if i in nums else ""}">{html.escape(c)}</th>' for i, c in enumerate(head))
    b = ''.join('<tr>' + ''.join(f'<td class="{"n" if i in nums else ""}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<table><tr>{h}</tr>{b}</table>'

verdict = f"""<div class="rule"><b>Are our books clean? No.</b> QuickBooks has {m(qnov_exp)} of expenses booked for all of November. Mercury shows {m(nov['digest_out'])} went out that month, so about <b>{100-100*qnov_exp/nov['digest_out']:.1f}% of spend is not in the books</b>. QuickBooks says November net income was {m(NOV_NI, 0)}; the bank view (money in minus money out) is about {m(cash_proxy, 0)}. Cash is also wrong: QuickBooks shows {m(CP['qbo_mercury_checking'], 0)} in Mercury checking, the bank math says about {m(CP['est_balance_now'], 0)}.</div>"""

kpis = f"""<div class="kpi">
<div><b class="r">{E['qbo_matched_pct']}%</b><span>of {E['count']} expense lines tie to QuickBooks (only Intuit fees, and only in total)</span></div>
<div><b class="y">{D['matched_pct']}%</b><span>of {D['count']} deposits tie to a QuickBooks invoice</span></div>
<div><b class="r">{m(E['qbo_missing_total'],0)}</b><span>of spend since Nov 1 with no QuickBooks entry</span></div>
<div><b class="r">{m(CP['qbo_minus_est'],0)}</b><span>QuickBooks Mercury cash is higher than the bank math</span></div></div>"""

cover = tbl(['Check', 'Lines', 'Dollars', 'Read it as'], [
    ['Expenses since Nov 1 (card + ACH + wires)', E['count'], m(E['total']), 'every Mercury outflow we can see, internal IO card payments excluded'],
    ['&nbsp;&nbsp;tie to QuickBooks', E['qbo_matched_count'], m(E['qbo_matched_total']), f"<span class='p bad'>{E['qbo_matched_pct']}%</span> Intuit ACH debits vs the QuickBooks Payments Fees line (month total only)"],
    ['&nbsp;&nbsp;not in QuickBooks', E['count'] - E['qbo_matched_count'], m(E['qbo_missing_total']), f"<span class='p bad'>{100-E['qbo_matched_pct']:.1f}%</span> the P&amp;L account for these has $0 in the month"],
    ['Deposits since Nov 1', D['count'], m(D['total']), 'customer money in: Intuit, Stripe, PayPal, Housecall Pro, merchant service'],
    ['&nbsp;&nbsp;tie to a QuickBooks invoice', D['matched_count'], m(D['matched_total']), f"<span class='p mid'>{D['matched_pct']}%</span> exact, net of 1.5 to 4.5% fee, or two invoices"],
    ['&nbsp;&nbsp;only a Housecall Pro invoice', len(hcp_only), m(sum(r['amount'] for r in hcp_only)), 'job is invoiced in Housecall Pro but missing from QuickBooks'],
    ['&nbsp;&nbsp;no invoice anywhere', len(noinv), m(sum(r['amount'] for r in noinv)), 'includes one $27,408.29 merchant service batch on Nov 10'],
    ['Lines with a category assigned by the audit rules', '', '', f"<span class='p ok'>{S['categorized_pct']}%</span> assigned by rule. Inside Mercury, 381 are still uncategorized"],
    ['Alert coverage of Mercury November totals', '', '', f"<span class='p ok'>{nov['in_cov']}%</span> in and {nov['out_cov']}% out versus Mercury's own digest ({m(nov['alerts_in'],0)} / {m(nov['alerts_out'],0)} of {m(nov['digest_in'],0)} / {m(nov['digest_out'],0)})"]], nums=(1, 2))

booked = tbl(['November', 'QuickBooks', 'Mercury', 'Gap'], [
    ['Money in / income', m(qnov_inc), m(nov['digest_in']), m(qnov_inc - nov['digest_in'])],
    ['Money out / expenses', m(qnov_exp), m(nov['digest_out']), m(qnov_exp - nov['digest_out'])],
    ['Net (QuickBooks net income vs cash view)', m(NOV_NI), m(cash_proxy), m(NOV_NI - cash_proxy)]], nums=(1, 2, 3))

topt = tbl(['#', 'Payee', 'Paid', 'Where it should land'], [[i + 1, html.escape(p), m(a_), html.escape(next((r['suggested_qbo_account'] for r in R if r['payee'] == p and r['direction'] == 'out'), ''))] for i, (p, a_) in enumerate(top)], nums=(2,))
acct = tbl(['Suggested QuickBooks account', 'Paid', 'Share'], [[html.escape(a_), m(v), pct(v, E['total'])] for a_, v in acc], nums=(1, 2))

flags = tbl(['Flag', 'Lines', 'Dollars', 'What it means / the fix'], [
    ['<span class="p bad">MISSING_IN_QBO</span>', f('MISSING_IN_QBO')['count'], m(f('MISSING_IN_QBO')['amount']), 'Spend and deposits with no QuickBooks entry. Run the bank feed catch up, then categorize by the vendor table'],
    ['<span class="p bad">DEPOSIT_UNMATCHED</span>', f('DEPOSIT_UNMATCHED')['count'], m(f('DEPOSIT_UNMATCHED')['amount']), 'Cash with no invoice. Biggest: $27,408.29 merchant service batch (Nov 10). Match each payout to its invoices and book the fee'],
    ['<span class="p bad">UNUSUAL_AMOUNT</span>', f('UNUSUAL_AMOUNT')['count'], m(f('UNUSUAL_AMOUNT')['amount']), 'Big or out of pattern: supplier orders, TechLine $13,000 (Dec 4 + Dec 7), agency card charges, Gusto, Sellos Capital'],
    ['<span class="p mid">OWNER_OR_PERSONAL_REVIEW</span>', f('OWNER_OR_PERSONAL_REVIEW')['count'], m(f('OWNER_OR_PERSONAL_REVIEW')['amount']), 'Second cardholder spend, agency and coaching charges, retail merchants. Needs a business reason on each'],
    ['<span class="p mid">MISSING_RECEIPT</span>', f('MISSING_RECEIPT')['count'], m(f('MISSING_RECEIPT')['amount']), 'We searched the inbox for that vendor and found no receipt or invoice. Turn on Mercury receipt forwarding'],
    ['<span class="p mid">RECEIPT_NOT_VERIFIED</span>', f('RECEIPT_NOT_VERIFIED')['count'], m(f('RECEIPT_NOT_VERIFIED')['amount']), 'Vendor not searched yet (>= $500). Gets checked in the next run as vendors are added'],
    ['<span class="p mid">NEEDS_W9_1099</span>', f('NEEDS_W9_1099')['count'], m(f('NEEDS_W9_1099')['amount']), 'Installers, reps and contract staff paid by ACH, wire or real-time payment. Collect W-9s, decide 1099 vs W-2'],
    ['<span class="p mid">AUTO_TOPUP_PATTERN</span>', f('AUTO_TOPUP_PATTERN')['count'], m(f('AUTO_TOPUP_PATTERN')['amount']), f"Viktor and xAI $100 top ups: {len(topups)} charges, {m(sum(r['amount'] for r in topups))} since Nov 1. Set one monthly plan or a cap"],
    ['<span class="p mid">DUPLICATE_SUSPECT</span>', f('DUPLICATE_SUSPECT')['count'], m(f('DUPLICATE_SUSPECT')['amount']), 'Daniel Cifuentes $525.00 twice in 24 hours (Nov 6 and Nov 7)'],
    ['<span class="p mid">UNCATEGORIZED</span>', f('UNCATEGORIZED')['count'], m(f('UNCATEGORIZED')['amount']), 'No safe home yet: merchant service debit $4,447.96, Payoneer, retail charges'],
    ['<span class="p bad">CLAWBACK_OR_CHARGEBACK</span>', f('CLAWBACK_OR_CHARGEBACK')['count'], m(f('CLAWBACK_OR_CHARGEBACK')['amount']), 'Merchant service pulled $4,447.96 by ACH on Dec 2. Find out which sale it reverses']], nums=(1, 2))

uf = bsacc.get('Undeposited Funds')
cash = tbl(['Cash proof', 'Amount', 'Note'], [
    ['Mercury checking, Nov 30 (Mercury digest)', m(CP['nov30_end']), 'bank figure'],
    ['Expected on Dec 4 at 4:09 PM (rolled forward from alerts)', m(CP['expected_at_spot']), 'start + deposits - payments - IO autopays'],
    ['Actual on Dec 4 at 4:09 PM (balance screenshot)', m(CP['actual_at_spot']), f"unexplained outflow {m(abs(CP['unexplained_gap_to_spot']))} with no alert"],
    ['Estimated Mercury checking now', m(CP['est_balance_now']), 'spot balance plus alerts since (estimate)'],
    ['QuickBooks "Mercury Checking" today', m(CP['qbo_mercury_checking']), f"<span class='p bad'>{m(CP['qbo_minus_est'])} too high</span>"],
    ['QuickBooks Mercury IO card', m(bsacc.get('Mercury IO Credit Card (1611)', 0)), 'a negative card balance is backwards, it should be a small amount owed'],
    ['QuickBooks Undeposited Funds', m(uf) if uf else 'n/a', 'was $35,548 on Nov 29, $110,276 on Dec 6. Payments marked received but never matched to a deposit'],
    ['QuickBooks net income, whole year', m(bsacc.get('Net Income', 0)), 'overstated until expenses are booked']], nums=(1,))

moves = """<ol>
<li><b>Get the raw bank data.</b> A read-only Mercury token or a weekly Mercury CSV into <code>/workspace/bw_books_daily/inputs</code>. Viktor was connected to Mercury on Dec 7, so ask what it can export.</li>
<li><b>Book the expenses first.</b> {n} lines, {tot} since Nov 1. Use the vendor to account table in <code>vendor_rules.json</code> (it only uses accounts that already exist in the chart). Add a Recruiting account, a Loan payable account for Sellos Capital, and payroll from Gusto.</li>
<li><b>Fix cash.</b> Match every Mercury deposit to its invoices and book lender and processor fees, then clear Undeposited Funds and the IO card sign.</li>
<li><b>Kill the invoice mismatches.</b> {h} Housecall Pro invoices ({hd}) are missing in QuickBooks, and the duplicate invoice numbers need cleanup.</li>
<li><b>Receipts and 1099s.</b> Forward receipts to Mercury, collect W-9s from {c} contractor lines, and put a business reason on the second cardholder and agency lines.</li></ol>""".format(n=E['count'] - E['qbo_matched_count'], tot=m(E['qbo_missing_total'], 0), h=len(hcp_only), hd=m(sum(r['amount'] for r in hcp_only), 0), c=len(contr))

body = f"""<div class="c">
<h1>Books health check: are our books clean?</h1>
<p>Run {today}. Window Nov 1 to Dec 8, 2026. Sources: every Mercury alert email in info@biscaynewater.com ({S['txn_rows']} transactions), Mercury's Oct and Nov cash flow digests, QuickBooks P&amp;L, balance sheet and invoices, live Housecall Pro invoices. Read only. Nothing was written to Mercury or QuickBooks.</p>
{verdict}{kpis}
<h2>1. Booked vs bank, November</h2>{booked}
<h2>2. Line by line coverage</h2>{cover}
<h2>3. Top expense lines since Nov 1</h2>{topt}
<h2>4. Where the spend should land</h2>{acct}
<h2>5. Flags</h2>{flags}
<h2>6. Cash proof</h2>{cash}
<h2>7. What fixes it</h2>{moves}
<h2>8. The daily audit</h2>
<p>A line item audit now exists at <code>/workspace/bw_books_daily/daily_audit.py</code>. Each morning it refreshes Mercury alerts, QuickBooks and Housecall Pro, rebuilds the ledger of every transaction, and shows only what is new or changed since the last run (state is kept per line). Baseline today: {S['txn_rows']} lines. From tomorrow the report lists just the new lines and any line whose category, match, receipt or flags changed.</p>
<p class="small">How it matches: Mercury has no API token or CSV on the box, so the source is Mercury's alert emails, which cover {nov['in_cov']}% of November money in and out versus Mercury's digest. Mercury's per transaction category is not in alerts. The QuickBooks connector has no chart of accounts, bank feed or expense transaction tool, so an expense counts as booked only if the matching P&amp;L account has activity that month (none did except fees). Deposits match invoices by amount. Receipts are searched in the info@ inbox for 19 vendors so far. Related party, personal and 1099 flags are review prompts, not conclusions.</p>
</div>"""
page = f'<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Biscayne Water books health check · {today}</title><style>{CSS}</style></head><body>{body}</body></html>'
open('books_health_check_dec8.html', 'w').write(page)
subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--print-to-pdf=books_health_check_dec8.pdf', 'file:///workspace/bw-reports/books-daily/books_health_check_dec8.html'], check=True, capture_output=True, timeout=120)
print('built')
