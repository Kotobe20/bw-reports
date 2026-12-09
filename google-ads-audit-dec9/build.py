css=open('/tmp/css_base.txt').read()
css=css[:css.rfind('}')+1] if not css.strip().endswith('}') else css
html=f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Biscayne Water Google Ads audit + GA4 setup, Dec 9 2026</title><style>{css}
.flow{{display:none}} td b,li b,p b{{color:#fff}} .pb{{page-break-before:always}}
</style></head><body><div class="c">
<span class="badge">Google Ads 348-175-8548</span><span class="badge">Read only audit</span><span class="badge">Dec 9 2026</span>
<h1>Google Ads audit: how Stryker has it set up, plus GA4 now live</h1>
<div class="sub">Data window: last 30 days = Nov 9 to Dec 8 2026, month to date = Dec 1 to 9. Pulled straight from the Google Ads UI exports (campaigns, keywords, 1,875 search terms, ads, locations, conversions, 263 change history rows) and the Close API (381 leads created since Nov 9). No campaigns, bids or budgets were touched.</div>

<div class="cards">
<div class="card"><div class="num">$3,868</div><div class="lbl">spend, last 30 days (Search only)</div></div>
<div class="card"><div class="num">325</div><div class="lbl">clicks, CPC $11.90, CTR 4.43%</div></div>
<div class="card"><div class="num y">24</div><div class="lbl">Google Ads "conversions", $161 each</div></div>
<div class="card"><div class="num r">8</div><div class="lbl">leads tagged Google PPC in Close ($484 each)</div></div>
<div class="card"><div class="num g">2</div><div class="lbl">sold / contract sent, $7,484 contract value (~1.9x)</div></div>
</div>

<h2>1. What is live now (changed today)</h2>
<table><tr><th>Item</th><th>Status</th><th>Detail</th></tr>
<tr><td><b>GA4 property</b></td><td><span class="tag t-ok">LIVE</span></td><td>Account "Biscayne Water" 397513484, property 541095168, web stream 15052048318, measurement ID <b>G-Y6PLHDVHZS</b>. Owned by info@biscaynewater.com.</td></tr>
<tr><td><b>GA4 on biscaynewater.com</b></td><td><span class="tag t-ok">LIVE</span></td><td>/assets/ga4.v1.js on all 290 pages (Cloudflare Pages deploy a3e6e5e0, built from the live files, b9012bc not shipped; repo commit 6cf4330). Fires page_view, generate_lead (successful /api/lead POST), quiz_complete (quiz lead), calendly_booked (Calendly event_scheduled). Meta pixel and Cortana untouched.</td></tr>
<tr><td><b>GA4 on go.biscaynewater.com + biscayne-water-concept-2.netlify.app</b></td><td><span class="tag t-ok">LIVE</span></td><td>No Netlify edit needed. Added G-Y6PLHDVHZS as a destination inside the existing Google tag AW-18408524249 (Tag Manager container version 2, published Dec 9 9:34 AM ET). Verified page_view hits on go.biscaynewater.com, /#whole-home and /#softeners in a clean browser. AW tag and conversion tag unchanged.</td></tr>
<tr><td><b>Key events</b></td><td><span class="tag t-ok">LIVE</span></td><td>generate_lead, quiz_complete, calendly_booked (plus existing close_convert_lead, qualify_lead, purchase).</td></tr>
<tr><td><b>GA4 linked to Google Ads</b></td><td><span class="tag t-ok">LINKED</span></td><td>Link to 348-175-8548 created Dec 9, personalized ads on. GA4 events were <b>not</b> imported as Ads conversions (Stryker's bidding goals unchanged).</td></tr>
<tr><td><b>Search Console</b></td><td><span class="tag t-ok">VERIFIED</span></td><td>Domain property biscaynewater.com already existed (set up Jun 9, gabi.zander@stryker-digital.com has Full access). info@biscaynewater.com is now a <b>verified Owner</b> (auto verified by the existing DNS record). Sitemap resubmitted Dec 9: Success, 157 pages. Linked to GA4.</td></tr>
<tr><td><b>Verification</b></td><td><span class="tag t-ok">PASS</span></td><td>GA4 Realtime showed 6 to 9 active users with page_view, session_start, first_visit, form_start. Note: about 10 stubbed test events (generate_lead, quiz_complete, calendly_booked, debug mode) from my tests are in today's GA4 data. No real lead forms were submitted.</td></tr>
</table>

<h2>2. Access and who runs what</h2>
<ul>
<li><b>Users:</b> info@biscaynewater.com (Admin) and gage@onepercentconsulting.com (Admin, invited Aug 24). 2-Step Verification is not on for info@ yet. Google will require it from <b>Dec 21</b>, or the account gets locked out.</li>
<li><b>Manager:</b> Stryker Digital Master Account 649-899-7748, linked Oct 12, not owner. We keep admin.</li>
<li><b>Changes:</b> 259 of 263 changes in the last 30 days are by jakob.davis@stryker-digital.com, mostly through "Google Ads API | getviktor.com". 2 are by seth@stryker-digital.com.</li>
</ul>

<div class="pb"></div><h2>3. Campaigns, budgets, bidding (last 30 days)</h2>
<table><tr><th>Campaign</th><th>Status</th><th>Budget</th><th>Bidding</th><th>Spend</th><th>Clicks</th><th>Conv.</th></tr>
<tr><td>Whole Home</td><td>Enabled</td><td>$75/day</td><td>Max Conversions</td><td>$2,541</td><td>208</td><td>16</td></tr>
<tr><td>Water Softeners</td><td>Enabled</td><td>$22/day</td><td>Max Conversions</td><td>$838</td><td>62</td><td>3</td></tr>
<tr><td>Reverse Osmosis</td><td>Paused Nov 16</td><td>n/a</td><td>n/a</td><td>$302</td><td>n/a</td><td>2</td></tr>
<tr><td>Branded</td><td>Enabled, limited by bid</td><td>$10/day</td><td>Max Clicks</td><td>$90</td><td>21</td><td>3</td></tr>
<tr><td>PFAS</td><td>Enabled</td><td>$30/day</td><td>Max Clicks</td><td>$97</td><td>2</td><td>0</td></tr>
<tr><td>BW City Water</td><td>Paused</td><td>$200/day</td><td>n/a</td><td>$0</td><td>0</td><td>0</td></tr>
</table>
<p>Enabled budgets total <b>$137/day</b>. There are no PMax, Local Services or Display campaigns. <b>Month to date:</b> $742, 39 clicks, CPC <b class="r">$19.04</b>, 3 conversions, $247 each. <b>Last 7 days:</b> CPC $20.59. Impression share fell from 56% to 43% while Leaf Home rose from 20% to 36% and Culligan from 16% to 31%. SpringWell started showing too.</p>

<h2>4. Locations: only 30 ZIPs</h2>
<p>We sell across Miami-Dade, Broward and Palm Beach, but the account targets only <b>30 ZIP codes</b>: Homestead / South Dade, Kendall, Hollywood / Pembroke Pines / Miramar, Plantation 33317, and Palm Beach 33414, 33463, 33467, 33470 and 33472. <b>Missing:</b> most of Miami, Coral Gables, Miami Beach, Fort Lauderdale, Boca, Weston, Doral and more. Top ZIP spend is 33024 ($701), 33463 ($534) and 33032 ($327). The location option was changed to "presence" Nov 16 to 24. That is correct, so keep it.</p>

<div class="pb"></div>
<h2>5. Waste: search terms and keywords</h2>
<div class="cards">
<div class="card"><div class="num r">$1,784</div><div class="lbl">of $2,009 visible search term spend had 0 conversions</div></div>
<div class="card"><div class="num r">$2,480</div><div class="lbl">keyword spend with 0 conversions</div></div>
<div class="card"><div class="num y">$1,859</div><div class="lbl">spend hidden from the search terms report</div></div>
<div class="card"><div class="num y">0</div><div class="lbl">account level negative keywords</div></div>
</div>
<table><tr><th>Waste bucket (search terms, 30 days)</th><th>Spend</th><th>Conv.</th><th>Examples</th></tr>
<tr><td>DIY and small products</td><td>$231 across 178 terms</td><td>0</td><td>faucet filter, sink filter, shower filter</td></tr>
<tr><td>Research terms</td><td>$220</td><td>0</td><td>best, top, consumer reports</td></tr>
<tr><td>Other brands</td><td>$181</td><td>0</td><td>Puronic, Aquasense, Pure Life, Radiant Life, Amiad, Boroux, HWT, Flotilla, EWS, Puroflo</td></tr>
<tr><td>Spanish terms to English pages</td><td>$91</td><td>0</td><td>We have /es/ Spanish pages (e.g. /es/mejor-empresa-filtracion-agua-miami/, /es/contacto/). They are not in the sitemap and no ads point to them.</td></tr>
<tr><td>Out of area</td><td>$34</td><td>0</td><td>"soft water city sycamore illinois"</td></tr>
<tr><td>Close variants (overall)</td><td>$1,602</td><td>mixed</td><td>phrase and exact keywords matching loose variants</td></tr>
</table>
<table><tr><th>Worst keywords (30 days)</th><th>Spend</th><th>Clicks</th><th>Conv.</th></tr>
<tr><td>water filtration system</td><td>$463</td><td>40</td><td>0</td></tr>
<tr><td>home water filtration</td><td>$457</td><td>33</td><td>0</td></tr>
<tr><td>home water softener</td><td>$218</td><td>n/a</td><td>0</td></tr>
<tr><td>water filtration companies</td><td>$141</td><td>n/a</td><td>0</td></tr>
<tr><td>water softener and filtration system</td><td>$127</td><td>n/a</td><td>0</td></tr>
</table>
<p>There are 368 keywords (286 phrase, 82 exact, 263 enabled). "whole house water filtration system" rarely shows because of a low Quality Score. Jakob added about 5,176 campaign level negatives through the API (110 change rows), but there are no shared or account level negative lists, and brand and DIY terms still get through. A pending "Add broad match" recommendation should be <b>declined</b>.</p>

<h2>6. Ads and landing pages</h2>
<ul>
<li>There are 34 responsive search ads. <b>97% of spend lands on biscayne-water-concept-2.netlify.app</b> (whole-home $2,445, softeners $729, reverse osmosis $471, root $93). Only $97 went to go.biscaynewater.com/#compare-systems. A raw netlify URL in the final URL hurts trust and Quality Score. Point the ads at go.biscaynewater.com, which serves the same page.</li>
<li>Only 3 ads have a UTM final URL suffix. PFAS has a tracking template. The paused City Water ads point to biscayne.everydaywater.co.</li>
<li><b>Copy that conflicts with our offer</b> (flagged only, not edited): "Lifetime Warranty" (we sell a 15 year warranty), "Whole-Home Water $3,200", "52% Off", "Save up to 40%", "Offer For First 20 Homes", and "No in-home pitch" (we sell through in-home consults).</li>
</ul>

<div class="pb"></div>
<h2>7. Conversion tracking: what Smart Bidding is optimizing to</h2>
<table><tr><th>Conversion action</th><th>Type</th><th>Goal</th><th>30d conv.</th><th>Issue</th></tr>
<tr><td>Lead Form Submit - go.biscaynewater.com</td><td>Website tag AW-18408524249</td><td>Primary</td><td>12</td><td><span class="tag t-bad">Needs attention</span> enhanced conversions setup issue. Window changed from 30 to 90 days by Seth on Nov 16. $1 value.</td></tr>
<tr><td>Call from Ads</td><td>Call</td><td>Primary</td><td>3</td><td></td></tr>
<tr><td>First Time Phone Call</td><td>CallRail import</td><td>Primary</td><td>3</td><td></td></tr>
<tr><td>Local actions (directions 7, other engagements 47, website visits 1)</td><td>GBP</td><td><span class="tag t-bad">Primary</span></td><td>55</td><td>Mixed in with leads. They are not real leads and they inflate "conversions".</td></tr>
<tr><td>Purchase</td><td>Import from clicks (offline)</td><td>Secondary</td><td>1 ($3,492, Sylkia)</td><td><span class="tag t-bad">Misconfigured</span> last recorded Nov 29</td></tr>
<tr><td>Form Capture</td><td>Website</td><td>Secondary (Seth, Nov 16)</td><td>13</td><td></td></tr>
<tr><td>Repeat Phone Call</td><td>CallRail</td><td>Secondary</td><td>1</td><td><span class="tag t-bad">Misconfigured</span></td></tr>
</table>
<p>The goals summary says "4 goals have no primary action". Auto-tagging is on, call reporting and recording are on, and auto-apply is on for "optimized ad rotation + 3 more" recommendation types.</p>

<h2>8. Tie-out to Close (leads created since Nov 9)</h2>
<ul>
<li>Close has only <b>8 leads with Marketing Campaign = Google PPC</b>, while Google Ads reports 12 form and 6 call conversions. <b>None of the 8 has a Google Click ID</b>, so offline conversion import cannot match sales back to clicks. That is why Purchase shows as misconfigured.</li>
<li>Sold or contract sent: <b>Desiree Prieto $3,992</b> (Install Scheduled / Contract Sent) and <b>Sylkia $3,492</b> (Customer). Total $7,484 against $3,868 spend, about <b>1.9x on contract value</b>. Cost per sale is about $1,934.</li>
<li>Others: Brad Williamson (qualified), William Amador, Barbara, Nancy, jorge sosa, Abu (not interested). No Calendly meetings were logged on PPC leads, because they are worked by phone.</li>
<li>Google SEO brought 33 leads in the same window. Search Console shows 329 clicks and 33.5K impressions in the last 28 days, average position 16.7. "biscayne water" got 65 clicks and "biscayne water reviews" got 88 impressions.</li>
</ul>

<h2>9. Fixes to make with Stryker (ranked)</h2>
<ol>
<li><b>Fix offline conversions:</b> capture gclid, gbraid and wbraid into the Close "Google Click ID" field on every form, then send Close stages (qualified, appointment, sold with value) back as offline conversions. Make Purchase or Qualified the bidding goal instead of $1 form fills.</li>
<li><b>Clean up the primary goals:</b> move GBP local actions to secondary, and fix the enhanced conversions issue on Lead Form Submit.</li>
<li><b>Add account level negative lists:</b> competitor brands, DIY and small products, research terms, jobs, out of state. Decline broad match.</li>
<li><b>Expand ZIP coverage</b> to the full tri-county service area, or at least Miami, Coral Gables, Doral, Fort Lauderdale, Weston and Boca. Add bid adjustments by ZIP using the lead data.</li>
<li><b>Final URLs on go.biscaynewater.com</b> instead of the netlify subdomain, plus a UTM final URL suffix on every campaign so Close and GA4 attribute correctly.</li>
<li><b>Cut or restructure zero conversion keywords</b> ($2,480): "water filtration system", "home water filtration", "home water softener".</li>
<li><b>Fix ad copy</b> that conflicts with the real offer: lifetime warranty, fixed $3,200 price, "no in-home pitch". This one should get Steven's sign off.</li>
<li><b>Spanish:</b> build a Spanish ad group pointing to the /es/ pages, and add the /es/ pages to the sitemap.</li>
<li><b>Turn on 2-Step Verification</b> for info@biscaynewater.com before Dec 21.</li>
<li><b>Recheck auto-apply recommendations</b> so Google cannot add broad match or change ads on its own.</li>
</ol>
<div class="box red"><b>Not changed:</b> no campaigns, bids, budgets, keywords, ads or conversion actions were edited. All campaign fixes above need AG's go-ahead before they are made with Stryker.</div>
<div class="small">Sources are saved on the box: /workspace/gads_audit_dec9 (Ads CSV exports and the Close pull) and /workspace/ga4_deploy_dec9 (GA4 loader, deploy log, tests).</div>
</div></body></html>"""
open('google_ads_audit_dec9.html','w').write(html)
