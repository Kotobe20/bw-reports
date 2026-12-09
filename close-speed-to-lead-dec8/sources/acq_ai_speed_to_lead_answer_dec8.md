# Q
Business: Biscayne Water, a residential water filtration installer in Miami-Dade, Broward and Palm Beach, Florida. Model: inbound leads from Facebook lead forms, a website quiz and Google fill out a form. A setter (Amanda) calls them and books an in-home water consultation. An in-home closer goes to the house and sells. CRM is Close (Scale plan). Close workflows auto-text new leads at about 60 seconds, and a Zapier Slack alert to reps is delayed about 90 seconds. Our data: daytime median first dial is about 3 minutes, but about 58% of leads come in at night and night leads wait until about 8:30 AM. 0 of 76 leads got an instant redial after a no answer. Florida law bans sales calls before 8 AM or after 8 PM and caps sales calls at 3 per 24 hours.

Question: how do we set up instant speed to lead so the setter's phone is dialed within seconds of a new lead filling out the form, and she is connected to the lead (a call bridge)? Please cover:
1. The exact flow and timing for the instant dial within seconds.
2. What happens when the setter misses it: double dial the lead, ring a second rep (round robin), SMS fallback.
3. After-hours leads: what to do at night and on weekends.
4. Cadence for the first 72 hours after that.
5. The KPIs to track.
Give concrete scripts for the rep's opener on a bridged call and for the fallback text. Keep it practical.

# A (ACQ AI)
You’re asking exactly the right question: your main constraint is week‑1 sales execution, and the biggest single unlock is sub‑60‑second contact. That’s literally the “Pillar II: Speed” play. 
$100M Playbook Lead Nurture, Page 19
$100M Playbook Lead Nurture, Page 24

I’ll give you one system you can actually build with Close + Zapier + any call‑bridge provider (Twilio / JustCall / Salesmsg, etc.).

1. Exact flow & timing for instant dial

Trigger window (legal): Only fire the bridge if local time is 8:00–7:55 p.m. to stay within Florida’s 8 a.m.–8 p.m. call window and leave room for a later attempt. [turn102833search7][turn102833search13][turn102833search16]

Flow:

Lead submits FB / quiz / Google form → hits Close as a new Lead with phone.
Close Workflow: trigger on “Lead created” + source in [Meta, Quiz, Google] + between 8:00–19:55.
Workflow → Zapier Webhook immediately (no 60‑sec delay).
Zapier step 1: log “Speed‑to‑lead attempt 1” on the Lead in Close.
Zapier step 2: POST to your call‑bridge API:
lead_phone
lead_name
setter_primary_phone (Amanda)
setter_backup_phone (Eddie / rep 2)

Bridge behavior (in your call tool):

Call Amanda first (15–20 sec ring).
When she answers, play short whisper (“New Biscayne Water lead, press 1 to call now.”).
On keypress, immediately dial the lead and merge the call.
This should all fire within ~5–15 seconds of form submit; target 60 seconds to live conversation. 
$100M Playbook Lead Nurture, Page 19
$100M Playbook Lead Nurture, Page 20
2. Missed setter logic: double dial, round‑robin, SMS

Within the same Zap / bridge config:

A. Amanda doesn’t pick up (no keypress)

After 15–20 sec, hang up and immediately ring backup rep (Eddie or round‑robin queue).
If backup also doesn’t pick in 15–20 sec, flag as “No rep answered” and skip calling the lead (no illegal robodial).

B. Lead doesn’t answer (first attempt)
Stay inside 3‑calls‑per‑24‑hours:

If call to lead rings out / VM: schedule immediate double dial 60–90 sec later (2nd call of the day). Double dialing is in the core cadence play. 
$100M Playbook Lead Nurture, Page 34
$100M Leads, Page 115
If 2nd attempt also no answer, stop calling for 2–3 hours.

C. SMS fallback (after 2nd attempt, still in 8 a.m.–8 p.m.)

Automated Close SMS:

“hey it’s amanda w/ biscayne water 👋 u just filled out the clean water form online. is now a bad time for a 2‑min checkup call about ur water? reply YES and i’ll ring u, or drop a better time today. reply STOP to opt out.”

Multiple channels, fast, is the point. 
$100M Leads, Page 116
$100M Playbook Lead Nurture, Page 26

3. After‑hours & weekends

For leads 8:00 p.m.–7:59 a.m.:

No calls or SMS. Just an instant email and thank‑you page.

Email:

“We got your request,” quick credibility line, plus a self‑book link (Calendly) for an in‑home consult.

At 8:05 a.m. local, Close Workflow batch‑triggers:

For each uncontacted after‑hours lead, fire the same call‑bridge flow (this becomes their Day‑0 attempt 1 + double dial).

Weekends: same 8 a.m.–8 p.m. rule; treat Saturday/Sunday as full sales days. 
$100M Playbook Lead Nurture, Page 45

4. 72‑hour cadence (respecting 3‑call / 24h)

Each “day” below is a rolling 24‑hour window from first call:

Day 0 (in‑hours lead or next‑morning bucket)

Call 1: instant call‑bridge.
Call 2: auto double dial 1–2 min later if no answer.
Call 3: manual Close call 2–3 hours later (setter task).
SMS: 2 total (after call 2 and after call 3 if still no contact).
Email: 1 initial “what’s going on with your water?” email.

Day 1

Call 4–5: two manual calls (late morning, early evening).
SMS: 1 nudge mid‑day (“still want help with the smell/taste?”).

Day 2

Call 6: one manual call.
SMS: 1 last “close the loop” text, then move to long‑term nurture.

Touch pattern is “double dial + text” up front, then taper, just like the standard sequence, but capped to stay compliant. 
$100M Playbook Lead Nurture, Page 34
$100M Leads, Page 116

5. KPIs to track

At the lead level:

% of in‑hours leads called within 60 seconds (goal: 90%+). 
$100M Playbook Lead Nurture, Page 19
Median speed to first contact (seconds).
Connect rate in first 15 minutes (% leads where you talked to a human).
Appointment set rate per lead contacted.
Show rate to in‑home consult.
Lead‑to‑sale % and revenue per lead.

At the rep level:

Speed‑to‑lead per rep.
Connect rate.
Set rate.
Revenue per lead, not just close %. 
$100M Playbook Lead Nurture, Page 42
Scripts
Bridged opener (Amanda)

Casual, fast, assumes context:

“hey [NAME], this is amanda w/ biscayne water. u just filled out that clean‑water form a sec ago. did i catch u for like 2 mins right now?”

[If yes]
“cool. what’s bugging u most about the water at ur place? taste, smell, spots, or something else?”

Then go into your normal 3–5‑minute qualification and book Lex for in‑home.

Missed‑call / fallback SMS

“hey [NAME], it’s amanda w/ biscayne water. i just tried calling about ur water test request. is now a bad time or should i try u at another time today? just text me a time + i’ll make it quick. reply STOP to opt out.”

Build this once, wire it into Close + Zapier + your bridge, then hold the team to the 60‑second standard every day. The system is boring; the money comes from actualy running it.
