import re
src=open('/workspace/bw-reports/reel-Dd4CFzZPnFt-dec8/reel_Dd4CFzZPnFt_dec8.html').read()
CSS=src.split('<style>')[1].split('</style>')[0]
CSS+='''
@page{size:8.5in 11in;margin:0.45in}
.clause{background:#0f1a14;border:1px solid #22c55e;border-left:5px solid #22c55e;border-radius:8px;padding:12px 14px;margin:8px 0;color:#e6edf3;font-family:Georgia,"Times New Roman",serif;font-size:12.5px;line-height:1.5}
.clause .h{font-family:inherit;font-weight:700}
.old{background:#1a1114;border:1px solid #7f1d1d;border-left:5px solid #ef4444;border-radius:8px;padding:10px 14px;margin:8px 0;color:#e6edf3;font-family:Georgia,"Times New Roman",serif;font-size:12px;line-height:1.5}
.reel{background:#1c1a0c;border:1px solid #a16207;border-left:5px solid #facc15;border-radius:8px;padding:10px 14px;margin:8px 0;color:#fef9c3;font-family:Georgia,"Times New Roman",serif;font-size:12px;line-height:1.5}
.imgs{display:flex;gap:14px;align-items:flex-start}.imgs figure{margin:0;page-break-inside:avoid}.imgs{page-break-inside:avoid;justify-content:center}.imgs img{width:auto;max-width:100%;max-height:330px}.imgs img{width:100%;border:1px solid #334155;border-radius:8px}
figcaption{color:#94a3b8;font-size:9.5px;margin-top:4px}
.lbl2{font-size:9.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#94a3b8;margin-bottom:4px}
'''
def row(*c): return '<tr>'+''.join(f'<td>{x}</td>' for x in c)+'</tr>'
h=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Contract clause from Steven's reel: attorney's fees (Dec 8)</title><style>{CSS}</style></head><body><div class="c">
<span class="badge">Biscayne Water</span><span class="badge">Contracts · Tue Dec 8, 2026</span><span class="badge">For Steven (HSM V3 #197740)</span>
<h1>The "steal this contract clause" reel: attorney's fees for the winner</h1>
<div class="sub">Reel: instagram.com/reel/DejqfnuBqSv by @tinothegc (Tino LaBoy), posted Oct 16, 2026. Downloaded raw, audio transcribed with Whisper, every frame read. Compared against our PandaDoc template "Biscayne Water - Installation Agreement (Updated Sep, 2026)" (3QotUTPVorMKW3jf2NKtBd), read only, through two agreements made from it today (Zion, Bob). Nothing in the template was changed.</div>

<div class="cards">
<div class="card"><div class="num y">Short version</div><div class="lbl">we already have the idea, as 1 sentence in Section 16</div></div>
<div class="card"><div class="num g">Drafted</div><div class="lbl">full reel clause, adapted to our agreement + Florida law</div></div>
<div class="card"><div class="num">Section 16</div><div class="lbl">where it goes: page 8, right after the arbitration step</div></div>
<div class="card"><div class="num">0</div><div class="lbl">template edits made. Waiting on an owner's go</div></div>
</div>

<div class="box"><b>TL;DR</b>
<ol>
<li><b>The reel's clause is an attorney's fees clause.</b> If we have to take a customer who won't pay to court or arbitration and we win, the customer also pays our attorney's fees and costs.</li>
<li><b>We already have a short version.</b> Section 16 says: "The prevailing party is entitled to reasonable attorney's fees and costs." It covers any dispute, but it does not mention appeals, collecting on a judgment or award, arbitration fees, or expert fees.</li>
<li><b>Draft below</b> upgrades that one sentence to the reel's full wording, uses our defined terms (Contractor / Customer), and adds one line so it never charges a customer who uses the 3 business day cancellation right (Fla. Stat. 501.021 to 501.055).</li>
<li><b>It goes both ways, on purpose.</b> If a customer sues us and wins, we pay their fees. Florida already makes a one sided fee clause two sided (Fla. Stat. 57.105(7)), and the reel's own clause is two sided.</li>
<li><b>Lawyer flags</b> (Section 3): arbitration vs court conflict between Sections 16 and 17, and our cancellation notice does not use the exact wording Florida requires in 501.031.</li>
</ol></div>

<h2>1. What the reel says</h2>
<div class="imgs">
<figure><img src="reel_frame.png"><figcaption>Reel frame: "Construction Services Agreement, Page 4 of 6". Section 15 "Attorneys' Fees and Costs" is highlighted in yellow.</figcaption></figure>
<figure><img src="agreement_page8_top.png"><figcaption>Our agreement, page 8 (footer 07): Section 16 "If There's a Dispute" already ends with the short prevailing party sentence.</figcaption></figure>
</div>
<table>
{row('<b>Spoken (0:00 to 0:25)</b>','"If you own a construction company and you don&#39;t have this in your contracts, you&#39;re a buffoon and here&#39;s why. If you have to take a client to court because they won&#39;t pay a bill, if you win, you&#39;re still gonna get less than what you should have because you had to pay for attorneys. By having this simple clause in your contracts, if you have to take a client to court and you win the case, you&#39;re not only gonna get your money, but you&#39;re gonna get all your attorney fees back. Having contracts in construction is great. They can protect you, but if you don&#39;t have clauses like this, you&#39;re doing yourself a huge disservice."')}
{row('<b>Caption</b>','"This should be mandatory to have in your contracts in construction." (plus a "comment BUILD" lead magnet)')}
{row('<b>On screen clause</b>','See box below. It is a <b>prevailing party</b> clause: whoever wins gets fees from whoever loses.')}
{row('<b>Engagement</b>','2,583 likes, 84 comments (views not exposed).')}
</table>
<div class="lbl2">Clause shown in the reel (transcribed from the frame)</div>
<div class="reel"><b>15. ATTORNEYS' FEES AND COSTS.</b> In the event that any dispute arising out of or relating to this Agreement results in litigation, arbitration, or any other legal proceeding, the prevailing party shall be entitled to recover from the non-prevailing party all reasonable attorneys' fees, court costs, expert witness fees, and other expenses incurred, including those incurred on appeal and in the enforcement or collection of any judgment, in addition to any other relief to which such party may be entitled.</div>

<h2>2. What our agreement has today</h2>
<table>
<tr><th style="width:26%">Spot</th><th>Current wording</th><th style="width:30%">Read</th></tr>
{row('<b>Section 16 "If There&#39;s a Dispute"</b> (page 8)','"Before filing any lawsuit, the parties agree to: Attempt direct resolution within 30 days / Submit to mediation in Miami-Dade County, Florida / If still unresolved, binding arbitration under American Arbitration Association rules. <b>The prevailing party is entitled to reasonable attorney&#39;s fees and costs.</b> Customer waives the right to participate in class action lawsuits against Contractor."','<span class="tag t-unk">close, but short</span> Same idea as the reel. Missing: appeals, enforcing or collecting a judgment or award, arbitration and expert fees.')}
{row('<b>Section 05 Payment</b> (page 2)','"The lien remains until the outstanding balance, including late fees and associated legal costs, is paid in full."','Mentions legal costs only inside the lien. Does not give a right to recover fees.')}
{row('<b>Section 08 Your Right to Cancel</b> (page 5) + Notice of Cancellation (page 9)','"You may cancel this agreement within three (3) business days ... Without penalty or obligation, in accordance with Florida Statute §501.025."','Keep as is. The new clause carves this out.')}
</table>
<div class="lbl2">The sentence we would replace in Section 16</div>
<div class="old">The prevailing party is entitled to reasonable attorney&#39;s fees and costs.</div>

<h2>3. Drafted clause (replaces that one sentence in Section 16)</h2>
<div class="clause"><b>Attorneys' Fees and Costs.</b> If any dispute arising out of or relating to this Agreement results in litigation, arbitration, a construction lien action, or any other legal proceeding, the prevailing party shall be entitled to recover from the non-prevailing party all reasonable attorneys' fees and costs, including court costs, arbitration and mediation fees, expert witness fees, and other expenses incurred, including those incurred on appeal and in the enforcement or collection of any judgment, arbitration award, or lien, in addition to any other relief to which the prevailing party may be entitled. This paragraph does not apply to Customer's cancellation of this Agreement under Section 08 (Your Right to Cancel) or the Notice of Cancellation, and Customer will not owe any attorneys' fees or costs for exercising that right.</div>

<table>
<tr><th style="width:26%">Change vs the reel</th><th>Why</th></tr>
{row('<b>Added "a construction lien action"</b>','Section 05 already uses a lien as our collection tool for nonpayment after 30 days. Florida also gives the prevailing party fees in lien cases by law (Fla. Stat. 713.29).')}
{row('<b>Added "arbitration and mediation fees" and "arbitration award ... or lien"</b>','Section 16 sends disputes to binding AAA arbitration, so the award (not just a court judgment) needs to be covered.')}
{row('<b>Added the cancellation carve out (last sentence)</b>','Florida gives in home buyers 3 business days to cancel "without any penalty or obligation" (Fla. Stat. 501.025). This keeps the clause from ever being read as a penalty on that right. It does not weaken the clause for nonpayment or any other dispute.')}
{row('<b>Kept "prevailing party" (two sided)</b>','Matches the reel. Florida makes one sided fee clauses two sided anyway (Fla. Stat. 57.105(7)), so a one sided version would not protect us more.')}
</table>

<h2>4. Where it goes</h2>
<div class="box">
<b>Section 16 "If There's a Dispute", page 8.</b> Replace the single sentence "The prevailing party is entitled to reasonable attorney&#39;s fees and costs." with the drafted clause above, as its own short paragraph with the bold lead in "Attorneys' Fees and Costs." Leave the next sentence, "Customer waives the right to participate in class action lawsuits against Contractor.", as is. No renumbering needed. Section 05 is left alone.
</div>

<h2>5. Lawyer review flags</h2>
<table>
<tr><th style="width:6%">#</th><th>Flag</th><th style="width:22%">Why it matters</th></tr>
{row('1','<b>Arbitration vs court.</b> Section 16 says unresolved disputes go to "binding arbitration under American Arbitration Association rules". Section 17 says "Any disputes arising under this Agreement will be resolved in the courts of Miami-Dade County, Florida."','These point two ways. A lawyer should pick one path and make both sections match, or say court is only for enforcing an award or a lien.')}
{row('2','<b>Cancellation notice wording.</b> Fla. Stat. 501.031(2) requires a statement under the caption "BUYER&#39;S RIGHT TO CANCEL" with set wording ("This is a home solicitation sale... the seller may not keep all or part of any cash down payment."). Our Section 08 is headed "Your Right to Cancel" and uses different words; page 9 is headed "Notice of Cancellation".','Worth a lawyer check that our notice meets the statute. Not changed here.')}
{row('3','<b>Broad "other expenses".</b> Same as the reel.','Fine as drafted; a lawyer can tighten what counts as costs if wanted.')}
{row('4','<b>Pre dispute steps.</b> Section 16 requires 30 days of direct talks, then mediation, before arbitration.','Lawyer can confirm the fee clause also covers fees from the mediation stage if wanted. The draft includes mediation fees.')}
</table>
<div class="small">Not legal advice. Draft for owner review. The PandaDoc template was not edited.</div>
</div></body></html>'''
open('reel_DejqfnuBqSv_dec8.html','w').write(h)
