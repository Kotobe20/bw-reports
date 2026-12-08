import json, html, subprocess, re
F = json.load(open('/workspace/bw_books_daily/out/forecast_13wk.json'))
S = json.load(open('/workspace/bw_books_daily/out/latest_summary.json'))
src = open('build.py').read()
CSS = re.search(r'CSS = """(.*?)"""', src, re.S).group(1)
def m(x, d=0): return (f"-${abs(x):,.{d}f}" if x < 0 else f"${x:,.{d}f}")
def tbl(head, rows, nums=()):
    h = ''.join(f'<th class="{"n" if i in nums else ""}">{c}</th>' for i, c in enumerate(head))
    b = ''.join('<tr>' + ''.join(f'<td class="{"n" if i in nums else ""}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<table><tr>{h}</tr>{b}</table>'
A, U, W = F['assumptions'], F['unit_economics'], F['weeks']
bots = tbl(['#', 'Bot', 'Owns, end to end', 'Daily and weekly', 'Needs AG OK for'], [
 ['1', '<b>BW Bookkeeper</b><br><small>existing bot, upgraded</small>', 'categorization and QuickBooks booking, P&amp;L, balance sheet, month end close', 'daily: read the 8 AM audit, rebuild proposed entries, cash proof. weekly: booked vs bank. monthly: close in days 1 to 5', 'any QuickBooks write, closing a month, rule changes'],
 ['2', '<b>BW Cash Applications</b>', 'deposits to invoices (HCP, QuickBooks, Avvance, Affirm, Synchrony), processor and lender fees, Undeposited Funds', 'twice daily: match and explain deposits. weekly: Undeposited Funds cleanup', 'any write off, receive payment, deposit or fee entry'],
 ['3', '<b>BW AP and Receipts</b>', 'vendor bills (Leo and others), receipt capture, W-9 and 1099, payroll and commission tie out', 'daily: receipt search, bill register, duplicates. Friday: Gusto, commission and installer tie out', 'any vendor or contractor message, bill entry, payee or payroll change'],
 ['4', '<b>BW Collections and Billing</b>', 'open invoices, financing funding status, deposits owed, invoice errors, follow up drafts', 'daily: open invoice and funding list, next 3 days of installs. weekly: AR aging', 'every customer or lender message, any invoice change, refund or credit'],
 ['5', '<b>BW Fractional CFO</b>', '13 week cash forecast, unit economics, inventory and reorder points, monthly owner review', 'weekly: forecast and reorder list. monthly: owner review after the close', 'any purchase, supplier message, or sharing outside the owners']])
perm = """<ul><li>Every bot is <b>read only by default</b>. Its only writes are files, proposals and drafts in /workspace.</li>
<li><b>AG approves</b> any QuickBooks write (until a booking path is picked), any payment, refund, credit or bank change, and any message to a customer, vendor, contractor or lender. Steven, Doug and other bots do not count as approval.</li>
<li>Bots re-read their manual every night and flag conflicts. They cannot edit it. Only the process owner can.</li>
<li><b>Three week onboarding, from the article:</b> week 1 (Dec 8 to 14) observe and shadow. Week 2 (Dec 15 to 21) propose, AG approves. Week 3 (Dec 22 to 28) run routine work with escalations.</li>
<li><b>Escalate right away:</b> gaps over $1,000, unknown payees over $1,500, clawbacks, owner or related party lines, disputes, any tax or classification question.</li></ul>"""
live = tbl(['Live today (Dec 8)', 'Status'], [
 ['Daily line item audit, 289 Mercury transactions since Nov 1, flags, new or changed rows only', '<span class="p ok">live, 8 AM daily from tomorrow</span>'],
 ['Prepared November and December expense entries, 221 lines on accounts that already exist in the chart, with source and confidence', '<span class="p ok">prepared, NOT imported, private</span>'],
 ['Books health check (Dec 8): 4.5% of expense lines tie to QuickBooks, 54.7% of deposits tie to an invoice', '<span class="p mid">books are not fixed yet</span>'],
 ['First pass 13 week cash forecast and unit economics (below)', '<span class="p mid">first pass, assumptions labeled</span>'],
 ['Five manuals and bot profiles written', '<span class="p ok">done</span>'],
 ['Bots 2 to 5 created and onboarding started', '<span class="p mid">being created now</span>'],
 ['Mercury feed (API or CSV)', '<span class="p bad">missing, ask 1</span>'],
 ['Booking into QuickBooks', '<span class="p bad">waiting on AG, ask 2</span>']])
rows = []
for w in W:
    b = (m(w['end_cash_booked_only']) if w['week'] <= 4 else 'n/a')
    rows.append([w['week'], f"{w['start'][5:]} to {w['end'][5:]}", m(w['booked_in']), m(w['runrate_in']), m(w['payroll']), m(w['amanda'] + w['other_out']), m(w['end_cash_runrate']), b])
fc = tbl(['Wk', 'Dates', 'Booked installs in', 'Run rate in', 'Payroll (Gusto)', 'Other cash out', 'End cash, run rate', 'End cash, booked only (stress)'], rows, nums=(2, 3, 4, 5, 6, 7))
assump = f"""<ul>
<li><b>Opening cash {m(F['opening_cash_est'])}</b> is an estimate: Dec 4 balance screenshot ($3,002.24) plus Mercury alerts since. Replace it with the real balance and the forecast tightens.</li>
<li><b>Run rate in</b> = trailing 5 full weeks (Nov 2 to Dec 6) of deposits, {m(A['deposits_per_week'])} a week. It assumes new sales keep closing at the November pace. Nothing in the books proves that.</li>
<li><b>Booked installs in</b> = HCP scheduled jobs with a balance owed, collected the week of the install, less 3% for processor or lender fees (observed 1.5% to 4.5%), plus recent open HCP invoices in week 2. Total booked pipeline {m(F['booked_pipeline_total'])}, about 1.8 weeks of cash out.</li>
<li><b>Payroll</b> {m(A['payroll_amount'])} on Fri Dec 11 and every 14 days after (assumed from the 15 day gap between the Nov 12 and Nov 27 Gusto debits), plus a {m(A['payroll_tax_debit'])} tax debit 4 days later. These are the average of November's debits, not Gusto's number.</li>
<li><b>Other cash out</b> = trailing 5 week average of checking outflows plus IO card payments, minus Gusto, plus Amanda at {m(A['amanda_per_week'])} a week. It includes one time lumps (TechLine $13,000, agency charges $18,403, supplier stock ups). The IO card balance today is unknown, so the next card payment is a risk.</li>
<li><b>Booked only (stress)</b> keeps costs at run rate with no new sales. It is not a prediction, it shows how much the next 13 weeks depend on sales that are not booked yet.</li></ul>"""
ue = U['per_install']
unit = tbl(['Per install, Nov 1 to Dec 8', 'Amount', 'Note'], [
 ['Installs sold (invoices over $2,500, not voided)', U['installs_sold'], 'HCP'],
 ['Average ticket', m(U['avg_ticket'], 2), ''],
 ['Materials purchased', m(ue['materials'], 2), 'purchases, not usage. Includes stock ups. No stock counts exist yet'],
 ['Installer labor', m(ue['installer_labor'], 2), 'ACH to installers'],
 ['Commissions', m(ue['commissions'], 2), 'Amanda'],
 ['Ads', m(ue['ads'], 2), 'Facebook, Google, Yelp, CallRail'],
 ['Processing fees', m(ue['processing_fees'], 2), 'QuickBooks Payments and Housecall Pro fees'],
 ['<b>Contribution per install</b>', f"<b>{m(U['contribution_before_agency_payroll'], 2)}</b> ({100*U['contribution_before_agency_payroll']/U['avg_ticket']:.0f}%)", 'before Gusto payroll ($263), agency and consulting ($922), software ($312)']], nums=(1,))
inv = """<ul><li><b>Demand:</b> next 14 days of booked installs by package, converted to parts (RO unit, faucet, Clack valve, softener and carbon tanks, MetSorb and carbon media, PFAS cartridges). Nine of nine jobs in the Dec 7 file need an RO.</li>
<li><b>Reorder point</b> = daily demand x supplier lead time + safety stock. Lead times on file: Pentair cartridges about 2 weeks, ASM-10-HP media 10 days, Leo to confirm. Freight about $145 per Leo delivery.</li>
<li><b>Not possible yet:</b> there are no stock counts. Housecall Pro has no inventory, QuickBooks has zero inventory items, the Items sheet reorder points are blank. First step is a count in the Counts tab.</li></ul>"""
asks = """<div class="rule"><b>Two things needed from AG</b><br>1. A <b>read only Mercury API token</b>, or a <b>weekly Mercury transactions CSV</b> (Transactions, Export). Today the bots work from Mercury alert emails, which cover 95.3% of November.<br>2. An <b>OK on the booking path</b>: (a) QuickBooks CSV import of the prepared entries, or (b) Mercury's QuickBooks sync. Until then every bot only proposes.</div>"""
body = f"""<div class="c"><h1>Grok bookkeeper setup: five bots, one job each</h1>
<p>Dec 8, 2026. Modeled on Grok's article "Building an accounting team with Grok Bot": each bot owns one scoped job end to end, has an operating manual, reads freely, writes only where allowed, and asks a person for anything sensitive. Requested by Doug (#196137, #196143, #196150) after Steven's #196038.</p>
{asks}
<h2>1. The five bots</h2>{bots}
<h2>2. Permissions, approvals, onboarding</h2>{perm}
<h2>3. What is live today</h2>{live}
<h2>4. Fractional CFO: first pass 13 week cash forecast</h2>{fc}{assump}
<h2>5. Unit economics per install</h2>{unit}
<h2>6. Inventory and reorder points</h2>{inv}
<p class="small">Manuals: /workspace/bw_books_daily/OPERATING_MANUAL.md and bots/*/MANUAL.md. The forecast is a first pass built only from the Mercury ledger, Housecall Pro jobs and invoices, and the labeled assumptions above. It is not a promise and the books are not fixed yet.</p></div>"""
open('grok_bookkeeper_setup_dec8.html', 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Grok bookkeeper setup</title><style>{CSS}</style></head><body>{body}</body></html>')
subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--print-to-pdf=grok_bookkeeper_setup_dec8.pdf', 'file:///workspace/bw-reports/books-daily/grok_bookkeeper_setup_dec8.html'], check=True, capture_output=True, timeout=120)
print('built')
