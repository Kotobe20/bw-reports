import re,html
a3=open('acq/a3.txt').read()
script=a3.split('Calm, straightforward, no banned terms:')[1].split('Adjust [DAY]')[0].strip()
script=html.escape(script)
flags={'Most families choose one of our whole‑home packages and spread it out':'CONFIRM: share of buyers who finance','And you don’t pay a dollar until after your system is installed and running in your home.':'CONFIRM OR CUT: not a verified Biscayne policy',
 'in a day or two':'CONFIRM install timing',
 'safer, better‑tasting':'CONFIRM: health claim',
 'with strong long‑term warranties on the tank and control valve':'say "15-year tank and valve warranty"'}
for k,v in flags.items():
    ek=html.escape(k)
    assert ek in script, k
    script=script.replace(ek, f'<span class=r>{ek} [{v}]</span>')
paras=''.join(f'<p>{p.strip()}</p>' for p in script.split('\n') if p.strip())
a2=open('acq/a2.txt').read()
S=[]
S.append(f'''<div class="sec pb"><h2>6. Thank-you page VSL: ACQ AI review (Steven's ask)</h2>
<div class=box><b>Summary:</b> ACQ wants it about <b>180 seconds</b> (ours is 79). Its job: lock the appointment in their mind, get every decision maker there, frame the visit as a water check-up rather than a sales pitch, set expectations that we show 2 to 3 options with exact prices and 0% financing, pre-handle price, spouse and "just getting quotes", and end with a confirm action (add to calendar, reply YES). <b>Grade: C+.</b> Warm, non-pushy tone, but no proof, no price frame, a muddled decision-maker ask, and no CTA.</div>
<h3>Why 3 minutes (ACQ AI)</h3><div>"Long enough to hit pain, process, proof, price frame, and commitments. Short enough that mobile traffic actually watches most of it." It's one of several show-rate levers, not the whole show-rate plan ($100M Playbook Lead Nurture p.10 to 11, 32, 37).
<div class=small>Heads up: ACQ AI's Dec 10 morning answer said our 79 seconds was "fine" and suggested about 110 to 120 seconds. Today it says 180. Both say the current one is too short to cover proof, price and commitment. My suggestion: record about 2:30 to 3:00, and put the date and time, decision-maker ask, price frame and CTA in the first 90 seconds, so people who stop early still get them.</div></div>
<h3>Script outline (ACQ AI, 3:00)</h3><table><tr><th>Time</th><th>Section</th></tr>
<tr><td>0 to 15 s</td><td>Hook + confirm: "Your free in-home water test is booked for [DAY/TIME] at [ADDRESS]..."</td></tr>
<tr><td>15 to 45 s</td><td>Pain and why it matters (chlorine smell, white spots, PFAS/metals, hauling bottles)</td></tr>
<tr><td>45 to 85 s</td><td>Exactly what happens at the visit, step by step, and how long it takes</td></tr>
<tr><td>85 to 115 s</td><td>Authority and proof (1,000+ homes, 5.0 stars, South Florida water only), tech as the specialist</td></tr>
<tr><td>115 to 150 s</td><td>Price, payments and decision makers: 2 to 3 options with exact prices, 0% plans, so everyone who decides should be there</td></tr>
<tr><td>150 to 170 s</td><td>Risk and reassurance (only verified claims)</td></tr>
<tr><td>170 to 180 s</td><td>CTA: add to calendar under the video, reply YES to our text, reschedule instead of skipping</td></tr></table>
<h3>Grade of the current video (79 s), ACQ AI</h3><table><tr><th>Section</th><th>Score</th><th>Note</th></tr>
<tr><td>Hook / first 5 s</td><td>5</td><td>"Hey, it's Doug" is personable but not about their appointment</td></tr>
<tr><td>Congratulate / confirm</td><td>7</td><td>0:02 "thank you for inviting us into your home" works. No date or time.</td></tr>
<tr><td>Expectation setting</td><td>7</td><td>0:35 to 0:57 explains the process clearly. Missing: visit length, and that we present prices and payment options</td></tr>
<tr><td>Authority of the tech</td><td>4</td><td>Only "one of the founders"</td></tr>
<tr><td>Proof</td><td class=r>2</td><td>No numbers, reviews or customers</td></tr>
<tr><td>Decision-maker ask</td><td class=r>3</td><td>1:01 to 1:07 runs into the main-water-line request and is easy to ignore.</td></tr>
<tr><td>Price / financing pre-frame</td><td class=r>3</td><td>0:29 "thousands of dollars" hints at cost but doesn't normalize monthly payments</td></tr>
<tr><td>Objection handling</td><td>4</td><td>"Not just another tank" is good. Nothing on spouse, quotes, or "not now"</td></tr>
<tr><td>Risk reversal</td><td class=r>1</td><td>No warranty or "no obligation" in the video</td></tr>
<tr><td>Urgency / commitment</td><td class=r>2</td><td>No reply YES, no reschedule instruction</td></tr>
<tr><td>Call to action</td><td class=r>1</td><td>Ends with "see you soon"</td></tr>
<tr><td>Length</td><td>6</td><td>Easy to watch, too short for the jobs</td></tr></table>
<h3>ACQ AI rewrite, word for word (about 3:00). Red = don't record until an owner confirms</h3><div class=q>{paras}</div>
<div class=small>Other ACQ production notes: burn in big captions (assume muted), and make the first frame Doug chest-up with "Your Biscayne Water visit is booked for [DAY] [TIME], here's what happens". Under the video: Google/Apple/Outlook add-to-calendar buttons, "We just sent you a text from [LOCAL NUMBER], reply YES", and a proof strip. ACQ suggests a horizontal 16:9 master. Our live thank-you video and lander are vertical. Note that "reply YES to our text" only works if the setter or an automation actually sends that text. The Calendly event is set to 30 minutes, so any "30 to 45 minutes" line needs to match what Lex actually does.</div></div>''')

def grab(a,start,end):
    return a.split(start)[1].split(end)[0].strip()
S.append(f'''<div class="sec pb"><h2>7. Paste-ready rewrites (ACQ AI follow-up)</h2>
<div class=small>I told ACQ to use only claims we can prove (free in-home test, 5.0 on 92 Google reviews, 1,000+ homes, 15-year tank and valve warranty, 0% for 36 months OAC, no obligation).</div>
<h3>Hero headline options</h3><table><tr><th></th><th>Headline</th><th>Subhead</th></tr>
<tr><td>A (test first)</td><td><b>Free South Florida Home Water Test</b></td><td>We come to your home, test your tap water in front of you, show your local water report, and explain options. 5.0 stars on 92 Google reviews, 1,000+ South Florida homes serviced. No obligation to buy.</td></tr>
<tr><td>B</td><td><b>What's Really In Your Tap Water?</b></td><td>Get a free in-home water test from a local South Florida team. We run the tests at your sink, review your area's water report, and go over options with 0% financing for 36 months with approved credit. No obligation.</td></tr>
<tr><td>C</td><td><b>Fix South Florida's Hard, Smelly Water</b></td><td>Book a free in-home water test. We show you real results on your own water, share local reports, and explain systems backed by 15-year tank and valve warranties and 0% financing for 36 months with approved credit.</td></tr></table>
<div class=small>My note: those subheads are 30 to 40 words, about 5 to 6 lines on a phone, which would push the video down. Trim to 1 line on mobile (for example "Tested at your sink. 5.0 stars, 92 Google reviews. No obligation.").</div>
<h3>CTA button + microcopy</h3><table><tr><th></th><th>Button</th><th>Under it</th></tr>
<tr><td>1 (ship first)</td><td><b>Book My Free Water Test</b></td><td>Pick a day and time, we come to your home, test your water, and explain options with no obligation to buy.</td></tr>
<tr><td>2</td><td><b>Check My Home's Water</b></td><td>Choose a visit slot, a local tech runs the tests at your sink and walks you through results and pricing options.</td></tr>
<tr><td>3</td><td><b>See My Water Results</b></td><td>Reserve your free in-home test now; you'll see live results, your local report, and possible system options in one visit.</td></tr></table>
<h3>Lander VSL: new first 30 seconds (for Doug)</h3><div class=q>{html.escape(grab(a2,'Opening 30 seconds script','(That should')).replace(chr(10)+chr(10),'<br><br>')}</div>
<h3>Lander VSL: new closing CTA (replaces "someone will reach out")</h3><div class=q>{html.escape(grab(a2,'Closing CTA lines (end of VSL)','$100M Playbook Lead Nurture, Page 17')).replace(chr(10)+chr(10),'<br><br>')}</div>
<div class=small>ACQ: "Ship the new hero (headline, subhead, and primary CTA) this week, because it touches 100% of cold visitors."</div></div>''')

S.append('''<div class="sec pb"><h2>8. Prioritized fix list (ACQ AI + my audit)</h2><table><tr><th>#</th><th>Fix</th><th>Why</th><th>Effort</th></tr>
<tr><td>1</td><td><b>Tracking:</b> fire a Schedule pixel event (with the same event ID through Cortana/CAPI) on calendly.event_scheduled, and fire a standard event on the step-1 submit. Then decide with the owners whether the ad set should optimize on step 1 instead of qualified step 2 (6 events in 11 days is far too few for Meta to learn from). Changing the optimization event restarts learning.</td><td>Meta is flying blind on bookings</td><td>Small</td></tr>
<tr><td>2</td><td><b>Fix the VSL ending:</b> re-record the last 40 seconds so it says "tap the button below and pick a time", not "when you see our call, please pick up". Add the new first 30 seconds.</td><td>The video contradicts the page</td><td>Doug re-record</td></tr>
<tr><td>3</td><td><b>New hero copy</b> (headline A + 1-line subhead + CTA microcopy), then the section order already sent: pain + 3 steps merged, what happens at your test, reviews + calls, chart, Floridian (shorter), CTA</td><td>Lead/view is 7% vs a 20 to 25% target</td><td>Small</td></tr>
<tr><td>4</td><td><b>Booking friction:</b> calendar inline (not a sheet over a sheet), show the next 3 days, drop the duplicate phone (turn off Calendly SMS or move reminders to Close), rename the Calendly event to "Free In-Home Water Test"</td><td>About 5 screens, phone typed twice</td><td>Medium</td></tr>
<tr><td>5</td><td><b>Thank-you page:</b> show the booked date, time and address (Calendly passes them in the redirect), add-to-calendar buttons, a "reply YES" line, and re-record the video to about 2.5 to 3 minutes from the script above</td><td>Show rate</td><td>Medium + re-record</td></tr>
<tr><td>6</td><td><b>Ad CTR:</b> link CTR 2.49% is under 3% and fell to 1.6% in the last 2 days. Feed new concepts into the VSL campaign (Chlorine Test and Miami-Dade 2500x beat Garbage vs Ours on link CTR, 2.70% and 2.72% vs 2.48%, but got about 15% of the spend)</td><td>Fewer clicks for the same spend</td><td>Creative</td></tr>
<tr><td>7</td><td><b>Speed:</b> serve the thank-you video as HLS (or about 3 MB), delay the Google tag and MGX scripts, and remove MGX if nobody uses it</td><td>TY page 7.1 MB, TBT 650 ms</td><td>Small</td></tr>
<tr><td>8</td><td><b>Measure VSL watching:</b> fire a VSL25/50/75 event on muted autoplay progress too, not only after "tap for sound"</td><td>Today we can't tell if anyone watches</td><td>Small</td></tr></table></div>''')

S.append('''<div class=sec><h2>9. What I could not verify</h2><ol>
<li>Where Steven saw "5%". No campaign-level VSL CTR is 5%. Most likely it's CTR (all) on one small ad or one day, or the page's own lead rate (about 7%). I didn't check Cortana's dashboard.</li>
<li>Mark Builds Brands on Instagram: not searched (no access). I found no post where he says "outbound CTR". He says "link CTR" / "CTR (link)", which equals outbound CTR for our website ads. YouTube quotes come from transcripts and summaries.</li>
<li>ACQ AI's benchmarks (20 to 25% lead per view, 50 to 60% book per lead) are its own "internal benchmarks", not published numbers.</li>
<li>The lines "no money until after install", "clean water guarantee", "install in a day or two" and "safer water" come from ACQ AI, not from Biscayne. Don't use them unless an owner confirms.</li>
<li>Close lead counts: 15 Meta leads is based on the lander URL carrying Meta parameters, and 4 booked is the current Close status. A few could be organic or come from other campaigns.</li>
<li>The form-flow screenshots are from today's earlier QC run with test data. I didn't submit the form again, to avoid creating leads.</li>
<li>The speed numbers are Lighthouse lab numbers from the box, not real-user Chrome data. The PSI API was over its daily quota.</li>
<li>The page audit counts the phone line as already handled (another job is removing it now).</li></ol></div>
<div class=sec><h2>Sources</h2><ul class=small>
<li>ACQ AI, Dec 10: full funnel grade, rewrites follow-up, thank-you VSL review (saved under /workspace/acq_ai/answers/ 20261210_1840 to 1844 and /tmp/vslqc/acq/). Earlier chart-move answer: /tmp/acq_thankyou_move/acq_answer_1.md.</li>
<li>Meta Ads API (Pipeboard): campaign 120250405684260491, ad set optimization LEAD on pixel 29342304545402779, Nov 30 to Dec 10 insights.</li>
<li>Close CRM: leads created since Nov 30 with First Landing Page /vsl-lander/.</li>
<li>Lighthouse 12.x mobile (CallRail, Meta, GA and Cortana event calls blocked). Playwright screenshots at 390 x 844 and 1440 x 900, 4 page loads total.</li>
<li>Transcripts: faster-whisper small (lander VSL 4:50, thank-you VSL 1:19).</li>
<li>Mark Builds Brands: X thread 1272904783909847040 (Jun 16, 2020); YouTube u52lxtAPsGU, 1KrsOagtWgM, -PXEAz27dhw, IIm60Qk4VEs.</li></ul></div>''')
open('/tmp/vslqc/out/part2.html','w').write(''.join(S))
print('ok')
