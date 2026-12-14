# Claude Code prompt: migrate Biscayne Water into a fresh GoHighLevel (GHL) account we own, and build it right

Prepared Dec 14, 2026 (ET) by Grok Bot for Alexander Gebrail (AG) and Steven. Paste everything below the line into Claude Code. It is self-contained. Appendix A holds everything the ACQ advisors said, near-verbatim, and the build spec in section 9 is the merged, de-duplicated version of it. Where two ACQ messages disagree, Steven's definitive 7-item checklist (message #228342) wins.

This prompt contains no secrets and no customer data. It has counts only.

---

# ROLE AND GOAL

You are the migration and build engineer for Biscayne Water (BW), a South Florida home water filtration company. Your job:

1. Stand up a **fresh GoHighLevel agency and sub-account that only Biscayne Water owns and has access to**.
2. **Migrate** BW's CRM history, call recordings, setup and automations into it from the sources listed in section 6, without losing any history and without sending anything to any customer.
3. **Build** the speed-to-lead machine in it exactly per the merged spec in section 9 (it comes from ACQ, Acquisition.com's advisors).
4. **Prove** it is right with the reconciliation and QC checklist in section 5, then stop and wait for the owner to say "flip it" before anything goes live.

Why it matters: BW's CAC is about $2,556 against about $2,973 gross profit per sale. The goal is CAC around $850 to $1,300. The advisors' diagnosis: median first dial on a new lead is 3h 31m, only 2% of leads get a call inside 60 seconds, 14% of leads got no dialer call in 7 days, appointments are about 16% of leads (target about 30%), and 8 of 14 past appointments have no logged show or no-show. Speed to lead, a call bridge, newest-leads-first dialing, forced dispositions and show/no-show logging fix those. Every design choice should serve that.

Owners: Alexander Gebrail (AG, co-owner, the person pasting this), Steven (co-owner), Doug Grindstaff (co-owner). Only an owner's explicit OK counts as approval. Nobody else's does.

---

# 1. OWNERSHIP (non-negotiable)

- The new agency and sub-account must be owned by BW and accessible **only** to BW people. Agency owner login: info@biscaynewater.com (AG).
- Users in the new sub-account, and nobody else:
  - info@biscaynewater.com: Admin
  - amanda@biscaynewater.com (Amanda Mollica): Admin
  - eddie@biscaynewater.com (Eddie Sellos): User
  - matt@biscaynewater.com (Matt Maloney): User
- **Not** allowed on the new agency or sub-account: Matt Colin or anyone from The Trade School (the current agency), SendBlue, RevPilot, or any vendor or former employee. Steven and Doug do not currently have their own logins (removed on Dec 14 by AG's instruction). Add them only if an owner says so.
- After the move, run an access audit (agency users, sub-account users, private integration tokens, API keys, OAuth connections, connected Facebook pages, Zapier connections, white-label/SaaS settings). Write the result into the final report. List every token that touched the old account so the owner can rotate it.

---

# 2. HARD RULES (read twice)

1. **Never edit, pause or delete any existing Zapier zap, Close automation, Close sequence, or existing GHL workflow.** Only **duplicate** them, and **leave every duplicate OFF** (GHL: draft, not published; Zapier: disabled; Close: untouched). This is AG's rule: "don't touch my zaps or automations, just duplicate them and leave them off." Zapier originals stay on Close code and keep running.
2. **Close stays active and is not cancelled.** Close is the live system of record for history and the live dialer until the owner says "flip it". Use the Close API key read-only: GET requests only. Never POST, PUT, PATCH or DELETE to Close.
3. **Nothing customer-facing goes out without an owner's explicit OK.** That means no text, call, email, voicemail drop, DM, review request or appointment invitation to any real person. Importing data must not enrol, trigger, notify or message anyone. Before every write session, list the published workflows and campaigns in the target and abort if anything could fire on contact created, contact changed, tag added, note added, task created, opportunity created or moved, appointment created, or inbound message. In a fresh account nothing should be published until cutover.
4. **Tests use ZZTEST contacts only** (name prefix "ZZTEST", phones and emails that belong to BW). **Never post a test or a test lead into the rep Slack channels** #new-lead, #new-lead-sp, #in-home-appointments, #partial-submit-leads. They distract the reps. Route tests to a private test channel or skip Slack. If a stray test post lands, delete it right away.
5. **Florida FTSA (the Florida Telephone Solicitation Act) limits.** Texts and sales calls only between **8:00am and 8:00pm ET** (the ACQ material says 9pm; we use 8pm to be safe, per Steven and AG), **at most 3 marketing texts per lead per rolling 24 hours**, every marketing text includes STOP opt-out language, honor STOP/DND instantly and everywhere. BW also has an internal text cap that ACQ calls "6/4" (the exact definition is not in our files; ask Steven for it and encode it; until then never exceed 3 per 24h and keep the total small). Opted-out leads stay opted out (see section 8, phase 2). Never set DND to false on anyone.
6. **Cortana Meta URL parameters.** Any Meta ad or link we create or edit must carry Cortana's full parameter string, exactly: utm_source=Meta+Ads&utm_medium={{adset.name}}&utm_campaign={{campaign.name}}&utm_content={{ad.name}}&campaign_id={{campaign.id}}&medium_id={{adset.id}}&content_id={{ad.id}} . Use utm_source=Meta+Ads (not "meta"). Hardcoded UTMs without campaign_id, medium_id and content_id fail Cortana's check.
7. **Every Biscayne Water sale (purchase) must reach Meta through Cortana's CAPI.** For every sale, open it in Cortana (app.usecortana.ai) and click "Meta CAPI" if it has not already gone. Cortana sometimes misses ad-driven sales when the buyer clicked other things. Do not resend one that already went. After cutover, any new "Sold" event in GHL must still end up in Cortana and be checked there.
8. **Never print, log, commit, paste into chat, or put in any file a password, token, API key, 2FA code, or card number.** Credentials come from environment variables the owner sets in the shell (section 4: names only). If a secret is missing, stop and ask. Never read the owner's browser cookies or session storage to get access. Never create a file that contains a secret. Never put customer PII (names, phones, emails, addresses) in any report that will be pasted into chat or published; use counts and IDs only.
9. **Never ask the owner for credentials or details you already have or can read from an env var.** Use what is provided. When a human step is truly required (a login code sent to info@biscaynewater.com, a captcha, a card entry in a payment form, an approval click), say exactly which step and wait.
10. **Copy changes need Steven's approval.** All customer-facing text and email copy in section 9 and in the sequence files is a draft. The first text after a missed call and the partial-submit and in-home-booker first texts are explicitly NOT yet approved. Build them as drafts with the approval flag unset.
11. **Lead texts go out from the same rep number that has been texting that lead** (and that the lead replied to), not a different number (Steven, Dec 7).
12. **Triple-check before you say done.** Mistakes in reminders, bookings or CRM cost real money. Every phase ends with the evidence in section 5, produced by a second, independent method (not the same script that wrote the data).
13. **Do not do branding or visual design for customer-facing PDFs.** If a task needs a branded document, hand the copy, prompt and rough layout to Viktor (he has the BW brand and logo).
14. **When in doubt, stop and ask.** A paused migration costs nothing. A wrong text to a customer does.

---

# 3. WORKING STYLE

- Work in a repo folder named ghl-migration/ with: scripts/, ledger/ (the idempotent ledger, section 8 phase 2), reports/ (one markdown report per phase, counts only), and a README with how to resume.
- Prefer the GHL API (private integration token, API v2) for everything it can do. Use the browser UI only for what section 11 says is UI-only, and only with the owner signed in and present. Never script around a login, captcha, 2FA or an approval prompt.
- Keep every script idempotent and resumable. Log every write to the ledger. Back up (export) anything before you change it.
- Rate limits: GHL allows about 100 requests per 10 seconds per location and about 200,000 per day. Run about 5 requests per second, batches of 50, with retry and backoff on 429 and 5xx.
- At the end of each phase print a short status: done, not done, blocked, ETA.

---

# 4. ENVIRONMENT VARIABLES NEEDED (names only, owner sets the values)

Set these in your shell before you start. Never echo them.

- CLOSE_API_KEY: Close CRM API key, **read-only use**.
- GHL_OLD_LOCATION_ID: y6Tgib2lYp5shS3ws4PV (the current sub-account, not a secret). GHL_OLD_COMPANY_ID: BoQG7bHJmwBmpbNCDwW2.
- GHL_OLD_PIT: private integration token for the **old** sub-account, **read-only scopes** (contacts, opportunities, conversations, workflows, calendars, custom fields, users, locations). Needed to read history before and during transfer.
- GHL_NEW_AGENCY_PIT: agency-level token for the new BW-owned agency (create sub-accounts, snapshots, users).
- GHL_NEW_COMPANY_ID, GHL_NEW_LOCATION_ID: set after phase 1.
- GHL_NEW_PIT: private integration token for the new sub-account (full scopes for the objects you will write).
- CLOUDFLARE_API_TOKEN, CLOUDFLARE_ACCOUNT_ID: for the R2 bucket bw-call-recordings and the worker of the same name (call recordings).
- ZAPIER credentials or Zapier MCP access (to read zaps and create **disabled** copies).
- SLACK_BOT_TOKEN: for the one private test channel only (never the rep channels).
- HCP_API_KEY (Housecall Pro, read-only), CALENDLY_TOKEN, CORTANA_API_KEY, META_PAGE_ACCESS_TOKEN or Meta app credentials (lead form retrieval, page webhooks), CALLRAIL_API_KEY.
- Humans handle: GHL login codes (sent to info@biscaynewater.com), A2P/EIN details, card entry, DNS changes at the biscaynewater.com registrar.

---

# 5. SUCCESS CRITERIA AND QC CHECKLIST

Done means all of these are true and each has evidence (counts, ids, screenshots with no PII) in reports/final.md.

**A. Ownership and safety**
- [ ] Only the 4 BW users exist on the new agency and sub-account. No Trade School or vendor access. Token and connection audit attached.
- [ ] Zero customer messages sent during migration and build (check the new account's conversations for outbound messages; check workflow execution logs; both must show zero except ZZTEST).
- [ ] Zero published workflows in the new account until the owner says "flip it". Every duplicate of an old automation is OFF.
- [ ] Close was touched with GET only (show the request log method counts). Close is not cancelled. No Zapier original was edited, paused or deleted (compare zap list before and after: ids, names, on/off state identical).

**B. Data reconciliation against Close and the old GHL.** Close is still live, so **re-pull the live Close counts at run time** and reconcile to them (the numbers below are the Dec 13 to Dec 14 snapshot for sanity checking, not targets to hard-code):
- [ ] Contacts: Close had 1,725 leads (14 are ZZTEST) and 1,732 contacts (6 leads have more than one contact). On Dec 13 the old GHL held 1,686 contacts tagged close-import-2026-12 (46 merged by GHL's email/phone dedupe, 1,732 minus 46). Plus 8 catch-up leads from Dec 14. Every Close contact must map to exactly one GHL contact or to a documented merge. Report: unmatched count must be 0.
- [ ] Opt-outs: 44 Close leads are opted out (29 inbound STOP-type texts, 15 "SMS Opt-out = Yes", overlapping); they were 46 DND contacts in GHL after merges. The new account must have **at least** those DND, plus one more Close lead who texted STOP on Dec 14 (already marked do-not-text in the old account). Zero DND may be lost.
- [ ] Opportunities: Close had 244 opportunities (pipeline "Sales": Install Scheduled/Contract Sent 75 ($304,353), Contract Signed 17 ($62,680), Job Not Complete Follow Up 19 ($38,186), Job Complete [won] 72 ($288,439), Deal Lost [lost] 61 ($222,255); total about $915,913). In old GHL, pipeline "Sales (Close)" holds 232 real opportunities worth $871,845 and 12 more ($44,068) exist only as notes (extra opps per contact, one merged duplicate). Reconcile stage counts and values and the 12 exceptions.
- [ ] Notes and history: Close had 329 notes, 15,154 calls (14,138 out, 1,016 in), 10,714 SMS (8,427 out, 2,287 in), 2,506 emails, 110 meetings, 3,411 custom-activity records (Qual Call Sold, Qual Call Not Sold, Agreement Status, Job Complete, Job Not Complete, New Activity), 1,531 status changes. Old GHL has per-contact history notes (1,746 plus 1 plus 1 extra). Every call, SMS, email, meeting, note and custom activity must be findable on the contact with its original timestamp, direction, user, and text. Spot-check 20 leads end to end (5 Customers, 5 Booked In-Home or Qualified, 5 Potential, 3 DND, 2 multi-contact).
- [ ] Tasks: Close had 1,172 tasks (251 open, 921 done). Old GHL got the 251 open tasks. Confirm where the 921 completed tasks live (history notes) and that open tasks match 251 plus anything new since.
- [ ] Call recordings: Close had 11,694 recording or voicemail files (11,631 recordings plus 63 voicemails). 11,693 are in Cloudflare R2 bucket bw-call-recordings (3,737,259,448 bytes); 1 is unrecoverable (4 second call, Close storage returned 403). 11,371 R2 keys are linked from history notes; 323 are orphans (calls on leads not in the export). In the new account every linkable recording must play (HTTP 200, audio/mpeg). Spot-check at least 14 links by duration and checksum.
- [ ] Custom fields: Close has 69 lead fields, 1 contact field, 1 opportunity field (Payment Source), 17 shared, 38 activity-level. Old GHL has 78 created fields plus 5 DATE fields. Every field present, same options, filled counts equal (use Close's fill counts).
- [ ] Templates: 43 email templates and 84 SMS templates present (SMS ones live in a reference workflow in the old account because GHL has no SMS-template create API).
- [ ] Sequences and automations: the 22 Close sequences exist as OFF draft workflows. The 35 Close-touching Zapier workflows exist as OFF copies (or rewritten GHL equivalents, OFF).
- [ ] Users and numbers: the 3 LC Phone numbers (786-730-8629 default, 786-613-4714, 786-462-5599 linked to Amanda) are in the new account, each with A2P status verified, assigned per section 8 phase 1.
- [ ] Smart lists: 69 saved smart lists rebuilt or confirmed present (3 are not expressible as contact filters: "My Tasks" Today, Tomorrow, After Tomorrow; rebuild those as task views or document).

**C. Build (section 9)**
- [ ] Every item in the merged spec exists, is configured, and is OFF or draft. Each has a ZZTEST run recorded in reports/tests.md with what fired, what was sent (should be "recorded, not sent" or a send to a ZZTEST number owned by BW only after owner OK).
- [ ] Dashboards show the KPIs in section 9.H.

**D. Final handover report** (reports/final.md): done list, not-done list, risks, the exact "flip it" runbook (order of turning things on), the rollback runbook, and the list of tokens to rotate.

---

# 6. SOURCES AND CURRENT STATE (what you migrate from)

**Close CRM** (live; system of record for history; read-only key). 1,725 leads, 1,732 contacts, 244 opportunities in one pipeline, 56 smart views, 22 sequences (13,948 subscriptions), 28 webhooks (27 active), 28 phone numbers, 21 users, 22 dialer sessions, 84 SMS and 43 email templates. Ownership lives in the custom field "Sales Lead Owner" (Amanda 910, Eddie 210, Matt 97, info@ 2, blank 506), not a Close lead-owner field. Close users not in GHL (Ramani, Abu, Bogdan, Danielle, David Parrottino, Fiorella, Indira, Jesse, Leonel, Mike Goldberg, Mike Zappa) are recorded as text "Close Owner (legacy)", not as GHL users.

**Current GHL sub-account** y6Tgib2lYp5shS3ws4PV, company BoQG7bHJmwBmpbNCDwW2, under agency **The Trade School** (agency admin: Matt Colin). Facts as of Dec 14:
- 1,687 Close imports plus 8 catch-up leads; pipeline "Sales (Close)" 5 stages, 233 opportunities (one is ZZTEST), $871,846; 117 workflows (9 published, mostly the old "Meta Opt-In" family that texts Facebook form leads via SendBlue, which is a live risk, plus Kit and lander workflows); 23 Close-copy drafts; 6 "[STL v1, OFF]" draft workflows plus a ZZTEST dry run; 43 email templates; 78 custom fields plus 5 date fields; 55 "close-hist-*" snapshot tags (14,698 tag adds); 12 stl-* tags; 69 smart lists; 4 users after cleanup (info@, Amanda admins; Eddie, Matt Maloney users) plus Matt Colin (agency admin, cannot be removed from our side).
- ACQ build in progress there (all inactive): pipeline "Sales" with 9 stages (New lead never dialed, Working contacted no appointment, Appointment set Phone/Zoom, Appointment set In-home, Appointment completed result pending, No-show, Presented price Thinking, Closed won, Closed lost / DNC); tags (no booking, no show, no close, fu-0-7, appt-booked, live-convo, long-term-drip, dead, morning-priority-callback, lang-es, outcome-booked, outcome-dead, self-booked, mark-show-pending, hot-lead and the stl-* set); custom fields (County, Install urgency, Financing interest, Call outcome, Time to first contact (min), Call type, Appointment type, Appointment source, Appointment setter, Appointment closer, and more, reusing existing fields for Language, Water source, Decision-maker, Lead source); four inactive calendars (Phone/Zoom Consult, Phone/Zoom Consult ES, In-Home Visit, In-Home Visit ES). Workflows for the ACQ build were not finished.
- Texting is **currently blocked** in the old account, not by us: every text since Oct 16 (99 attempts) failed with "Agency Wallet Balance is low, contact agency" and inbound calls fail too. That is The Trade School's agency wallet. Our own sub-account wallet had about $23. The sub-account subscription shows "canceled".
- A2P: brand **Approved**, campaign **C3FQ85A verified**, all 3 numbers tagged A2P verified (786-730-8629, 786-613-4714, 786-462-5599). The 3 numbers are LC Phone numbers (GHL's own Twilio-backed phone system).
- No email sending domain is set up. Calendly bookings currently land as GHL contacts or appointments in the old account. GHL is also the Facebook and Instagram DM inbox the reps use.

**Twilio** (a separate direct account): the business profile was rejected Dec 13 with error 18602 (EIN and legal name mismatch). The decision is to **drop Twilio** and use LC Phone. Lesson for A2P: the legal business name must match the IRS EIN letter (CP 575) character for character.

**Call recordings:** Cloudflare R2 bucket bw-call-recordings, served by a worker also named bw-call-recordings (GET /r/<40-hex-key>.mp3, token-gated upload route). 11,693 of 11,694 uploaded.

**Zapier:** 59 Next-Gen workflows, 35 touch Close (28 on, 7 off). 35 GHL zap copies were created, all **off**, still containing Close steps (GHL is not connected in Zapier). Classic zaps cannot be listed by the MCP; they need the Zapier web UI.

**Other systems:** Housecall Pro (jobs and payments; HCP job ids live on Close leads), Calendly (booking in-home consults), Cortana (app.usecortana.ai, Meta attribution and CAPI), Meta lead forms (page 1098257600041526 and the Spanish forms), CallRail (swap.js number pool on BW pages; only 6 numbers, so keep test page loads to a minimum or block swap.js), Slack (rep channels listed in hard rule 4, plus #admin and #invoicing), Cloudflare, Mercury (banking), Kit.

**Working files from Grok (ask the owner for them, they are on the owner's Grok box and contain customer data, so they are NOT published):** ghl_audit_dec14/ (status audit), ghl_migration/ (plan.md with the full Close to GHL mapping, smart_lists.md click-by-click specs for the 69 lists, progress.log, work/*.jsonl id maps, recordings/ manifest and ledger, export/ with raw Close, GHL and Zapier backups), ghl_stl_v1/ (REPORT.md, created.json: 6 STL workflows), ghl_acq_build/ (created.json, workflow definitions), ghl_sequences_dec13/ (106-message follow-up plan, PDF at https://kotobe20.github.io/bw-reports/ghl-sequences-dec13/bw_ghl_sequences_dec13.pdf), ghl_catchup_dec14/. If you do not get them, regenerate from the sources above: the mapping rules are in section 8 phase 2.

---

# 7. MIGRATION FACTS AND THE DECISION (phase 0)

Steven asked for "a fresh account on GHL that only we own and have access to." There are two ways. **Recommend A. Ask the owner to choose, then follow only that branch.** If the owner has not decided, do the parts common to both and stop at the gate.

**Option A: transfer the existing sub-account into our own new agency (recommended, cleanest).**
- We create our own GHL agency (Starter plan, $97/month, is enough; it includes the sub-accounts, workflows and two-way SMS we need, so we do not need the $297 or $497 plans). The owner buys the plan (card entry is a human step).
- The Trade School (agency admin Matt Colin) starts the sub-account transfer to **our agency's Relationship Number**; our agency approves it. GHL doc: https://help.gohighlevel.com/support/solutions/articles/155000002031
- Moves: contacts, conversations, workflows, opportunities, calendars, users. LC Phone numbers and A2P move too if both agencies use LC Phone (they do). GHL says it moves as soon as the transfer is approved, with no stated number of days, so the wait depends on Matt.
- Does **not** move: smart lists, integrations (Facebook, Calendly, etc.), SaaS settings. Rebuild the 69 smart lists (specs in smart_lists.md) and reconnect integrations.
- Risks: whatever is wrong in the old account comes with it. The 9 published workflows (including the Meta Opt-In texters) move too: right after the transfer, in the new account only, review them and unpublish (never delete) the ones that text leads. Never edit anything in the old Trade School account while it is theirs. Users move as well, including Matt Colin, so run the access audit and remove everyone who is not one of the 4 BW users immediately after the transfer.
- Before the transfer: take a full read-only backup of the old location (contacts, notes, opportunities, workflows definitions, custom fields, calendars, users) so rollback is possible. Do not ask Trade School to change anything else.

**Option B: fresh agency, fresh sub-account, copy everything in.**
- Setup via an agency-side snapshot (workflows, pipelines, custom fields, calendars, templates, tags, and reportedly smart lists; verify what actually copies). Contacts, notes, conversations and appointments do **not** come in a snapshot: copy them by API. Do not use CSV export for notes: it keeps only the latest note truncated at 255 characters.
- Numbers: GHL support moves LC Phone numbers between agencies, typically 1 to 2 business days once they have everything they ask for. The owner opens that ticket (human step).
- A2P does **not** carry over with a number move. Re-register brand and campaign in the new account. Estimates from GHL's published timelines (not guaranteed): brand several business days, campaign up to about 3 working days, carriers up to 3 more. Texting from those numbers waits on that: roughly 1 to 2 weeks. Use the exact legal name and EIN from the IRS CP 575 letter.
- Data: about 1 day of work if you reuse the Dec 13 scripts and id maps (the Dec 13 Close import took about 1 hour for fields, 1,732 contacts, opportunities, tasks, notes and templates; smart-list tags about 45 minutes; recordings were already on our storage). Add time to rebuild 69 smart lists by UI and for QC.

**Fastest way to text today either way:** fund the agency wallet. The old failures are the Trade School agency wallet, not our sub-account wallet. In our own agency, **we** fund the LC Phone wallet and set auto-recharge. The owner must do this (card entry).

**Gate:** write reports/phase0.md: chosen option, who does which human step, dates. Do not proceed to phase 1 without the choice.

---

# 8. PHASED PLAN

## Phase 0: decide A or B (section 7)
Plus a **read-only baseline** that costs nothing and answers the advisor's first check: in Close, take the 158 leads the advisor analysed (or all recent leads), split by time to first real dial (under 5 minutes, 5 to 60 minutes, over 1 hour) and compare conversation rate and appointment rate per bucket. Save the numbers to reports/baseline.md. If the fast bucket does not book better, tell the owner the talk track is the problem, not speed. Advisor: "about an hour in Close".

## Phase 1: agency, sub-account, users, numbers, A2P
1. (Human) Create the BW agency (owner info@biscaynewater.com), Starter plan, enable LC Phone and two-way SMS. Create your agency PIT.
2. Option A: obtain our agency's Relationship Number, give it to the owner to hand to Matt Colin, wait for the transfer, verify the sub-account appears. Option B: create sub-account "Biscayne Water" (timezone America/New_York, business name exactly per CP 575), apply the snapshot.
3. Users per section 1. Remove everyone else. For Amanda save her cell and set 786-462-5599 as her line (saving a phone number on a user asks for a code sent to info@biscaynewater.com, a human step). Assign 786-730-8629 as the default outbound and keep 786-613-4714; do not link either to a user until the owner decides (they were linked to Steven before he was removed).
4. Location settings to set: contactUniqueIdentifiers = [email, phone], allowDuplicateContact = false, timezone, business hours (section 9.A), calendar notification defaults **off** during build (the in-home calendar had autoConfirm and Google invitation emails ON in the old account, which creates real invites; turn that off for the build, back on at cutover only if the owner wants).
5. Numbers and A2P: Option A confirm they moved and A2P still shows Approved and verified. Option B run the number move ticket and the A2P re-registration (human steps for legal data) and track status; text sending is not tested until A2P is approved.
6. Email: set up a sending domain for GHL email (DNS changes are human). biscaynewater.com already passes SPF and DKIM for Google Workspace (117 of 117 DMARC reports passed on Dec 11 to Dec 13, reports go to info@). Do not break that: add the GHL records alongside, check DMARC alignment after.
7. Fund the LC Phone wallet (human).
8. Create a private Slack test channel for workflow tests (never the rep channels).

## Phase 2: data migration with an idempotent ledger
**Ledger:** one append-only JSONL, one line per write: {object_type, source_system, source_id, target_id, op, status(ok|skip|error|dry), payload_hash, ts, error}. Before any write look up source_id in the ledger and skip if done. Resumable after any crash. Never delete from the target to "retry"; fix forward.

Order of operations (Option A: only run the parts the transfer did not already cover, and use the ledger to reconcile what did arrive; Option B: run all):
1. Re-check published workflows and campaigns in the target. Abort if anything could fire (hard rule 3).
2. Custom field folder "Close" and one field per Close field (types: text to TEXT, LARGE_TEXT for Last Reply Text, Agreement Link, EWG Lines; single choice to SINGLE_OPTIONS with identical choices; multi to MULTIPLE_OPTIONS; date to DATE; datetime to DATE plus a companion TEXT field with the full ET timestamp; number to NUMERICAL, Sales Price to MONETORY; user fields to assignedTo plus a TEXT field with the user email). Reuse an existing field only if the meaning is identical. Create identity fields "Close Lead ID" and "Close Contact ID" (text) on every migrated contact. Tag every migrated contact "close-import-2026-12". Create tags close-status-<slug> and a field "Close Lead Status" (7 values: Potential 660, Qualified 515, Not Interested/Not Qualified 368, Customer 71, Deal Lost 50, Booked In-Home 43, Bad Data 18).
3. Pipeline "Sales (Close)" with the Close stages (Install Scheduled/Contract Sent, Install Scheduled/Contract Signed, Job Not Complete Follow Up, Job Complete [won], Deal Lost [lost]), plus the ACQ pipeline "Sales" from section 9.C. Do not mix them.
4. **Dry run on 3 ZZTEST records**: A (lead with opportunity, notes, calls, SMS, task), B (multi-contact lead), C (opt-out so DND). Check: no conversation message, no email, no SMS, no workflow enrolment (compare workflow execution stats before and after), fields, DND flags, note formatting. Keep them tagged ZZTEST. Owner OK before the full run.
5. Contacts: Upsert Contact (matches email then phone) in batches of 50. One GHL contact per Close contact; lead display name to companyName only when a lead has more than one contact; extra emails and phones to additional fields, but a phone already on another contact goes into a note. Address from lead address, else Close "Customer Address" and "Zip Code" fields. Source "Close import", original Close source kept in a field. assignedTo from Sales Lead Owner. **DND is applied in the same upsert, before any other write to that contact**: dnd=true and dndSettings for Call, Email, SMS, WhatsApp, GMB, FB all "active", plus tag "dnc". (Known quirk: dndSettings keys must be exactly what the API accepts; "SMS" as a key failed with 422 for one lead on Dec 14. Use the documented DND object shape, then re-read the contact to verify.) Never add tag "kit-lead" (it triggers a published workflow in the old account that texts and emails the contact owner).
6. Opportunities (244, one per contact; extras to notes), with monetaryValue, Close note, confidence, date won, user, lostReason, Payment Source.
7. Tasks: open 251 as tasks (title, due date, assignee, completed=false). Completed ones: tasks with completed=true if the API accepts it, else notes.
8. Notes, ~25,000 writes: Close notes, custom activities (all fields as structured text), meetings (as notes: **never create GHL appointments for history**, because calendars auto-confirm and send invites), calls (one note per call: direction, from, to, duration, user, disposition, Close note text, recording link to our R2 bucket), SMS as per-day per-contact digests (outbound has no record-only API, and importing inbound messages fires "customer replied" triggers and rep push notifications, so default is notes only; the owner may later opt into inbound-thread import via a custom conversation provider), emails (subject, from, to, date, plain text), status-history note per contact. Prefix every note with the original timestamp: "[Close note YYYY-MM-DD HH:MM ET, by <user>]" because GHL stamps import time.
9. Recordings: do not re-upload; reuse the R2 bucket (11,693 files). If the owner wants the bucket in a new Cloudflare account, copy bucket to bucket and re-point the worker, keeping the same keys so existing note links keep working.
10. Templates: 43 email templates (via API), 84 SMS templates (no create API: reference workflow or UI snippets). Verbatim copy, no softening.
11. Close sequences: 22 draft workflows named "[Close copy] <name>", no trigger, nobody enrolled; steps not representable as GHL actions are listed in sequence_copies.md and noted in the draft.
12. Smart lists: the 69 in smart_lists.md (UI only; use the close-hist-* tags and DATE fields as documented; note that the tags are a one-time snapshot, frozen windows must be re-dated).
13. **Delta passes:** Close is live, so new leads, texts, calls, notes and tasks keep arriving. Run a delta pass (by date_updated since last pass) at the end of phase 2 and again right before cutover. Report remaining diff counts. No ongoing sync exists; after cutover Close history is frozen and referenced.

## Phase 3: build per the merged spec (section 9)
Build everything OFF or draft. Use workflow names prefixed "[ACQ v2, OFF]". Keep the existing "[STL v1, OFF]" drafts as references (6 workflows: EN new lead call Amanda plus first text; ES new lead call Eddie plus first text; partial submit call Amanda plus first text; in-home booker call Amanda plus first text; hot lead text reply alert; hot lead inbound call alert) and fold them into the spec rather than duplicating.

## Phase 4: integrations (all OFF until cutover)
- **Meta lead forms** to GHL: one "New Lead - Meta" trigger. Reconnect the Facebook page integration in the new account (OAuth, human). The old account's "Meta Opt-In" and "(Spanish) Meta Opt-In" workflows text leads through SendBlue: do not recreate them. If both the old and new accounts or Close and GHL listen to the same form, leads get double-texted. Plan the switch so exactly one system texts.
- **Calendly vs GHL calendars:** decide with the owner. Default: GHL calendars (section 9.D) become the booking source, and the Calendly links on pages and ads get replaced at cutover only. Until then Calendly keeps feeding Close.
- **Zapier rewrites** (originals untouched; create **disabled** copies pointed at GHL; HighLevel is not yet connected in Zapier, owner connects it). The GB-337 list, with the live Close zap behind each:
  1. Speed To Lead Slack (Lead Type plus booked guard) to #new-lead / #new-lead-sp
  2. In-home booking to Slack #in-home-appointments
  3. Calendly booked/rescheduled and Calendly canceled (in-home funnel zaps)
  4. VSL lander partial submit (no Calendly booked) to Slack #partial-submit-leads
  5. Calendly booked to Cortana "Appointment Booked" plus funnel source tag
  6. Sold / HCP sync: Sold card republished syncs HCP job schedule and lead install date; Sold card creates opportunity
  7. Communication Complete (Sold), owner write with an info@ guard
  8. Communication Complete (Not Sold), no owner write
  9. Housecall Pro Job Complete to Close (becomes to GHL)
  10. Lander source: set Marketing Campaign from the lander SOURCE (new leads, fill-only)
  11. Daily speed-to-lead scoreboard to #admin at 8:30 PM ET
  12. Hourly sweep of stale (deleted) HCP Job IDs on leads
  13. In-home hourly sweep
  14. In-home meeting zaps: Close meeting booked/moved/canceled, stamp in-home appointment fields when a meeting is booked
  15. 45-day salt reminder plus Biscayne Care upsell (text and email), currently in TEST MODE until AG OKs
  The full 35 are in export/zapier/nextgen_summary.json and nextgen_workflows_full.json. Also covered: lead identity guard (one lead per person, auto-merge duplicates), nurture stop guard, text reply to 5-minute call task, missed inbound call text-back plus callback task, hot inbound flag, AI reply reader, and the SMS reply relay and call-bridge Cloudflare workers (bw-sms-reply-relay, bw-call-bridge). Classic zaps need the Zapier web UI.
- **HCP, Cortana, CallRail:** keep HCP job ids on contacts; every sale still reaches Cortana (hard rule 7); keep CallRail swap.js as is.
- **Slack:** alerts that pointed at Steven now go to Amanda and info@.

## Phase 5: ZZTEST end-to-end tests
For each lane (EN, ES, partial submit, in-home booker, after-hours, no answer, answered and booked, answered and dead, STOP reply, no-show, thinking, missed inbound call): create a ZZTEST contact, run it through with the workflow in test mode or run once on a ZZTEST number owned by BW **with owner OK for any real send**, capture the execution log, and record pass or fail in reports/tests.md. Verify caps (3 per 24h), the 8am to 8pm window (test at 7:59am and 8:01pm by faking the clock or using the workflow's time-window action), STOP handling, and that sequences stop on book, DNC or Dead. Test Slack only in the private channel.

## Phase 6: cutover only on the owner's "flip it"
Nothing is turned on before an owner (AG, Steven or Doug) writes "flip it". Prepare a runbook in reports/cutover.md and wait. Planned order once flipped: (1) final delta from Close, (2) hot-lead alerts, (3) English then Spanish speed to lead, (4) partial-submit and in-home lanes, (5) follow-up and rescue sequences, (6) the Zapier GHL copies one at a time with the Close original turned off only by the owner, (7) Meta lead forms and calendars repointed, (8) Cortana CAPI check on the next sale. Close stays active for history and fallback; leads must never be double-texted (one system texting at a time). Rollback runbook: re-enable the Close automations the owner turned off, unpublish the new workflows, repoint forms.

---

# 9. THE BUILD SPEC (merged from ACQ, Steven's #228342 wins on conflicts)

Sources: ACQ AI's 7-part GHL setup (#228297, #228305 which re-sent the tail), Steven's definitive 7-item checklist (#228342), and Matt Beaudreau's advisor message on speed to lead (#228257). Full text is in Appendix A. Page references from ACQ ($100M Playbook Lead Nurture and Marketing Machine) are kept in brackets.

**Conflict resolutions (applied below):**
- Hours: ACQ says 8am to 9pm and a 9am to 9pm phone target. Steven's checklist says business hours 8am to 9pm local. **We use 8am to 8pm ET for any outbound text or sales call** (Florida FTSA safety, owner decision). Calendars may offer slots as wide as we can staff (target 9am to 9pm for phone consults); automated outbound still stops at 8pm.
- Follow-up: ACQ #228297 says days 0 to 3 are 2 touches a day (double dial plus 1 SMS) and days 4 to 7 are 1 touch a day. Steven's #228342 is more specific and wins: **days 0 to 3: 2 call tasks per day plus 1 SMS; days 4 to 7: 1 call task per day plus 1 SMS every other day**, all inside FTSA and the internal 6/4 cap.
- Pipeline: ACQ has 8 stages with No-show and Presented price Thinking; Steven says "at least" 6. **Build the union (9 stages, below).**
- Call bridge: ACQ says bridge the top setter or ring all; Steven adds roll to the next setter and a 5-minute Hot lead task. **Use Steven's version.**
- Required fields on appointments: from Steven's #228342 item 5.

## 9.A Lead capture and call bridge (the non-negotiable)
- Connect **all** Meta lead forms (English and Spanish) into GHL with one trigger "New Lead - Meta". Every form, VSL lander and Calendly must write the custom fields in 9.B so routing and nurture are smart. [Page 19, 28]
- Business hours 8am to 9pm local per ACQ and Steven; **outbound automations restricted to 8am to 8pm ET** (see above). Set GHL business hours accordingly and use workflow time-window logic.
- Workflow, on a new lead **during hours**: instantly call-bridge the top setter (or ring group). If no answer, roll to the next setter. If nobody answers, create a "Hot lead" task due in 5 minutes. Target: first dial inside 60 seconds. ES leads route to the Spanish lane (Eddie); EN to Amanda first (the Dec 14 STL v1 drafts already do this).
- If no answer: double-dial, then **one** compliant SMS. Copy direction from ACQ: "hey it's _ about ur water test, when's a good time today to chat? reply 1/2/3". It must include STOP language and obey FTSA. **This first text and the partial-submit and in-home-booker first texts need Steven's approval before they can ever be turned on.** Texts come from the rep number the lead has been dealing with.
- **Outside hours:** drop the lead into a "Morning priority callback" queue (tag morning-priority-callback) with a task due at the start of the next business day (8:00am ET).
- Auto-create a task in the "New lead" stage until a live conversation happens.
- Custom field **"Time to first contact"** (minutes) written on first outbound call or text, so the dashboard can show the % hit under 60 seconds and under 5 minutes. [Page 11, 19]

## 9.B Custom fields (no fluff)
- Lead source (Meta campaign/adset): reuse Cortana and Facebook fields (First Attributable Campaign, campaign_id, adset_id, Contact Source)
- Language (EN / ES): reuse "Lead Type" English/Spanish
- County (Miami-Dade / Broward / Palm Beach)
- Water source (City / Well)
- Decision-maker present? (Yes / No / Needs spouse)
- Install urgency (Today / 1 to 3 days / 1 to 2 weeks / Just shopping)
- Financing interest (Yes / No)
- Call outcome (No answer / VM / Connected booked / Connected no book dead): **required on every logged call**
- Time to first contact (min)
- Call type (Setting call / Confirmation call)
- Appointment type (Phone/Zoom / In-home), Appointment source (Self-booked online / Setter booked / Inbound call / Referral), Appointment setter, Appointment closer, Appointment status (Show / No-show / Canceled before)
All forms, landers and bookings write these fields. Lead scoring (best leads to best closers) runs off them. [Page 28]

## 9.C Pipeline, stages and dispositions
One "Sales" pipeline (union of ACQ and Steven):
1. New lead, never dialed
2. Working, contacted, no appointment yet
3. Appointment set, Phone/Zoom
4. Appointment set, In-home
5. Appointment completed, result pending
6. No-show
7. Presented price, Thinking
8. Closed won
9. Closed lost / DNC
Tags for failure-point automations: **No Booking, No Show, No Close.** Build the CRM and follow-up around those three drop-offs, not random tags. [Page 11]
**Dispositions:** "Call outcome" is required on every logged call.
- Connected, booked: move to Appointment set (Phone/Zoom or In-home by appointment type).
- Connected, no book (dead): move to Closed lost and tag "Dead".
- No answer / VM: stay in New lead or Working per rules in 9.E.
This enforces the rule from Matt Beaudreau: **every conversation ends in a booked time or a dead tag.** Workflows move deals between New lead, Working and Appointment set automatically when a call is logged or a calendar is booked.

## 9.D Calendars and availability (Pillar I: availability)
- Separate calendars: **Phone/Zoom Consult** and **In-Home Visit**, each EN and ES (four calendars exist inactive in the old account).
- Time blocks 7 days a week, as wide as we can staff; target 9am to 9pm local for phones.
- EN vs ES round-robin so the best bilingual closers get Spanish by default.
- Every calendar event must carry: appointment type, language, source, setter, closer.
- Required status field on every appointment: Show / No-show / Canceled before.
- When the appointment time passes, ping the rep: "Mark Show or No-show". The task cannot close until one is picked. This turns "8 of 14 past appointments have no logged result" into zero. [Page 9]
- Appointments self-booked at opt-in are logged as "Confirmation call" type; all other calls are "Setting call" (see 9.F). Note the advisor: 20 of 25 appointments came from leads booking themselves at opt-in, reps set only 5.

## 9.E Power dialer, queues and 0 to 7 day follow-up
- Turn on GHL power dialer for setters. **Default queue sort: newest leads first (Created Date descending).** [Page 34]
- Filters: exclude stage "Closed lost / DNC / Not eligible" and any "Dead" tag.
- **Separate EN and ES queues** (use the Language field).
- Automatic re-queue so every lead is called **multiple times over 7 days**, not once and forgotten. (14% of leads, about 22 of 158, got no dialer call in 7 days.) [Page 34, 45]
- Follow-up workflow for any lead still in New or Working with no appointment: **days 0 to 3: 2 call tasks per day plus 1 SMS; days 4 to 7: 1 call task per day plus 1 SMS every other day.** Respect FTSA and the internal 6/4 cap. **Stop immediately** when they book, go DNC, or are marked Dead. [Page 10, 45]
- Appointment set: leads move stage automatically when a calendar is booked.

## 9.F Scripts and call types
- Two call-type picklists: **"Setting call"** and **"Confirmation call"**, different from each other.
- Store both scripts as GHL Snippets or script notes pinned in the call UI. Advisor: the script BW posted is a **confirmation** script for someone who already booked; a separate **setting script** is needed for people who talk to a rep and do not book. Do not write either script from scratch without Steven; use the existing BW setter and closer scripts and the sales objection playbook as sources and mark them draft for approval.
- If the event was self-booked at opt-in, calls are logged as "Confirmation"; all others as "Setting".

## 9.G Show / no-show and rescue automations
- **No-show:** when an appointment is marked No-show, auto-fire a **3-day rescue sequence**: call plus SMS plus an "easy reschedule" link, then drop into the long-term drip if still dead.
- **Presented price, Thinking:** if not moved after X days (ask Steven for X; default 3), trigger a proof-heavy 7 to 30 day nurture (reviews, before and afters, PFAS education, financing reminder) plus weekly tasks for reps.
- All of it is a lifecycle engine: ads bring them in once, the machine keeps them warm. [Page 9]

## 9.H Dashboards and KPIs (last 30 and 90 days, by rep and by source, one screen)
- Leads
- Leads to contacts reached; **% reached inside 60 seconds and inside 5 minutes**
- Conversations / leads
- Appointments set / conversations (and appointments as % of leads; baseline about 16%, advisor target about 30%)
- Appointments set to sits (shows / appointments)
- Sits to sales (closes / shows)
- Average ticket, financed vs cash
- CAC vs AOV (enter spend manually for now). Baseline: CAC about $2,556 against gross profit about $2,973; goal about $850 to $1,300.
- The time-to-first-dial buckets (under 5 minutes, 5 to 60 minutes, over 1 hour) against conversation rate and appointment rate.
Until these numbers live on one screen, "you're guessing which leak GHL is actually fixing."

## 9.I Advisor sequence (what to do first)
Advisor's order: **first get new leads dialed inside 60 seconds; take the call bridge live; change the power dialer queue so the newest leads come first.** Do not change the offer yet (self-booking at opt-in says the front end works). Then the show-rate fixes: log show or no-show on every appointment. Treat the numbers as direction, not proof (158 leads, 25 appointments, 5 closes).

---

# 10. WHAT THE FOLLOW-UP COPY IS BASED ON
A 106-message sequence plan already exists (EN and ES texts and emails, days, caps, stop rules) at https://kotobe20.github.io/bw-reports/ghl-sequences-dec13/bw_ghl_sequences_dec13.pdf, with the live copies from Close. Build workflows from it **but keep every message as a draft until Steven approves it** and keep ACQ's wording for the first missed-call text plus opt-out language.

---

# 11. API vs UI-ONLY: WHEN TO STOP AND ASK A HUMAN

**Do through the API (verified Dec 13 to Dec 14 on the old account via the HighLevel connector and private integration tokens):** custom fields and folders, tags, contacts (upsert), notes, tasks, opportunities, pipelines and stages, calendars (create inactive), users, workflow **drafts** (create, read definitions, copy), email templates, location settings reads, DND flags, bulk tag adds.

**UI only, or no public API. Stop, tell the owner exactly which screen, and wait:**
- Saved **smart lists** (69).
- **SMS templates / snippets** and script snippets pinned in the call UI.
- **Power dialer** setup, queue sort (newest first) and filters; call disposition requirements (use a workflow and field as a guard if there is no native required disposition; tell the owner what GHL could not enforce).
- **Dashboards / custom reports** (build in GHL reporting if the widgets allow by rep, by source, and time buckets; if not, build the same KPIs from the API into a sheet and say so).
- A2P brand and campaign registration; LC Phone number moves (support ticket); wallet funding; plan purchase; agency settings; sending domain DNS.
- Facebook and Instagram page connection (OAuth), Facebook lead form trigger setup, Google calendar sync, Calendly connection.
- Publishing a workflow (also blocked for Grok by an approval prompt on Dec 14; publishing is a cutover step anyway). Setting a workflow trigger filter such as "Direction = Incoming" on a call trigger.
- Login codes sent to info@biscaynewater.com, captchas, card entry.
- Classic Zapier zaps (list and duplicate in the Zapier UI).
- Any action that sends a real message to a real person (needs the owner's OK first).

**Never:** read browser cookies or tokens to bypass a prompt; share a screenshot containing PII or a secret.

---

# 12. HOW TO REPORT
At the end of each phase and whenever blocked, print:
1. Done (with counts)
2. Not done / blocked, and by whom (a human step, a GHL limit, missing env var)
3. QC evidence (section 5 items checked)
4. ETA for the next phase
5. Questions for the owner, each answerable with one word
Keep reports free of customer names, phones, emails and addresses.

---


# APPENDIX A: EVERYTHING ACQ SAID (near-verbatim, copied from the GHL build iMessage group)

These are the exact texts Steven pasted into the group chat (iMessage chat "GHL build", members Steven and AG). Formatting (bullets, numbering) was flattened by iMessage; the text is otherwise unchanged. Message ids are iMessage ids. ACQ AI and the Skool advisors are Acquisition.com's advisors. The merged, de-duplicated requirements are in section 9; if anything here conflicts with section 9's conflict resolutions, section 9 wins, and Steven's #228342 wins over #228297.

## A.0 Steven's framing messages
**#228201 (Steven):** Grok what are the remaining steps to have GHL fully operational. Specifically the Speed to Lead call bridge

**#228256 (Steven):** Grok this IMessage thread is going to be a running list of everything you need to build in GHL today. Optimize for SPEED and QUALITY

**#228329 (Steven):** Grok how long would it take to copy everything over  (reply to #228297)

**#228364 (Steven, the request this prompt answers):** Grok let’s say we do transfer everything over to a fresh account on GHL that only we own and have access to, make sure we give Alex’s Claude Code the right prompt for this. That prompt needs to include everything ACQ has been saying that I’ve sent in here

## A.1 #228257: Matt Beaudreau (Skool advisor), speed to lead advice
> Grok
> 
> “Matt Beaudreau
>  (https://www.skool.com/@matt-beaudreau-8505)7:58pm
> Hey Brother- Kevin routed to me, but would love to see you post in the main feed so all advisors can get eyes on it, and so that you get responses quickly.
> 
> Do option 2 first: get new leads dialed inside 60 seconds. Take the call bridge live, and change the power dialer queue so the newest leads come first. Here's why, and what I'd check before you commit.
> 
> 1. Your data points at timing. 20 of the 25 appointments came from leads booking themselves at opt-in, when intent is highest. Your reps set 5. Median first real dial is 3h 31m, and only 2% of leads get a call inside 60 seconds. By the time a rep reaches a lead, the lead has cooled, and I'd bet that's a big part of your 18% conversation-to-appointment rate. One check before you commit, about an hour in Close: split the 158 leads by time to first dial (under 5 minutes, 5 to 60 minutes, over an hour) and compare conversation rate and appointment rate. If the fast bucket doesn't book better, the problem is the talk track, and we switch to scripts.
> 
> 2. The script you posted won't fix this one. It's a confirmation call for someone who already booked. That helps your other leak, which is shows: of 25 appointments, 6 canceled; the proven show rate is 14% (about 43% counting likely shows), and 8 of the 14 past appointments have no logged result. You still need a separate setting script for the people who talk to a rep and don't book, plus a rule that every conversation ends in a booked time or a dead tag.
> 
> 3. Don't change the offer yet. Self-booking at opt-in says the front end works. Changing it now resets the one thing that's working, before you've fixed the phone side.
> 
> Two free wins while the bridge goes live: 14% of leads (about 22) got no dialer call in 7 days, so make sure every lead gets dialed. And log show or no-show on every appointment, so you can see where the 25 become 5.
> 
> One word of caution for what it's worth: 158 leads, 25 appointments and 5 closes is a small sample, so treat this as direction. It's not solid proof yet. At a $2,556 CAC against $2,973 gross profit, your 2-3x goal means getting CAC down to roughly $850-$1,300. That takes appointments moving from 16% of leads toward 30% and a better show rate vs. more spend.”

## A.2 #228297: ACQ AI's 7-part GHL setup (first message)
> Grok ACQ AI said to set up GHL like this:
> 
> “Here’s what I’d have Grok build in GHL, in this order. This is the minimum viable machine to fix your week‑1 sales constraint and stop leads from dying.
>     1    Map the 3 failure points into one clean pipeline 
> Stages (single “Leads / Sales” pipeline): 
>     •    New lead (never contacted) 
>     •    Contacted / Qualifying 
>     •    Appointment set – Phone/Zoom 
>     •    Appointment set – In‑home 
>     •    No‑show 
>     •    Presented price – Thinking 
>     •    Closed won 
>     •    Closed lost / DNC 
> Tags for failure-point automations: No Booking, No Show, No Close. 
> This matches the play of building CRM & follow-up around the main drop-offs instead of random tags. 
>     1    Custom fields Grok MUST add (no fluff) 
>     •    Lead source (Meta campaign/adset) 
>     •    Language (EN / ES) 
>     •    County (Miami‑Dade / Broward / Palm Beach) 
>     •    Water source (City / Well) 
>     •    Decision-maker present? (Yes / No / Needs spouse) 
>     •    Install urgency (Today / 1–3 days / 1–2 weeks / “Just shopping”) 
>     •    Financing interest (Yes / No) 
> Every form, VSL lander, and Calendly in GHL must write into these fields so routing and nurture can be smart, not generic. Lead scoring / best leads to best closers runs off this. [$100M Playbook Lead Nurture, Page 28] 
>     1    Calendars & availability built for show rate 
>     •    Separate calendars: Phone/Zoom Consult and In‑Home Visit. 
>     •    Time blocks 7 days a week as wide as you can staff (target 9am–9pm local for phones). 
>     •    EN vs ES round‑robin routing so best bilingual closers get Spanish by default. 
> This is Pillar I (availability) implemented: more slots, more shows. [$100M Playbook Lead Nurture, Page 45] 
>     1    Speed‑to‑lead workflow in GHL (non‑negotiable) 
> Trigger: new Meta lead → 
>     •    Immediately call-bridge top setter (or ring-all setters). 
>     •    If no answer: double-dial, then 1 compliant SMS (“hey it’s _ about ur water test, when’s a good time today to chat? reply 1/2/3”) respecting FTSA: 8am–9pm, max 3 marketing texts / 24h, include STOP. 
>     •    Auto-create a task in the “New lead” stage until live conversation happens. 
> Your current “under 60 seconds” standard lives here. That’s Pillar II: speed. [$100M Playbook Lead Nurture, Page 11] 
>     1    0–7 day follow-up sequence tied to stages, not vibes 
> For leads that have not yet booked or sat: 
>     •    Days 0–3: 2 touches/day (double dial + 1 SMS), inside your internal 6/4 SMS cap and FTSA limit. 
>     •    Days 4–7: 1 touch/day. 
>     •    Workflows move the deal between New lead, Contacted, and Appointment set automatically when a call is logged or a calendar is booked. 
> Volume + personalization is what moves 30‑day show rate; GHL enforces it so reps can’t “forget.” [$100M Playbook Lead Nurture, Page 10] 
>     1    No‑show and no‑close automations 
>     •    When an appointment is marked No‑show: auto‑fire a 3‑day rescue sequence (call + SMS + “easy reschedule” link), then drop into long‑term drip if still dead. 
>     •    When marked Presented price – Thinking and not moved after X days: trigger a proof‑heavy 7–30 day nurture (reviews, before/afters, PFAS education, financing reminder) plus weekly tasks for reps. 
> This is your lifecycle engine: ads bring them in once, machine keeps them warm. [$100M Playbook Marketing Machine, Page 9] 
>     1    Reporting Grok must build in GHL 
> Dashboards by source and by rep for last 30 / 90 days: 
>     •    Leads → Contacts reached 
>     •    Contacts → Appointments set 
>     •    Appointments set → Sits 
>     •    Sits → Sales 
>     •    Avg ticket and financed vs cash 
> Until these numbers live on one screen, you’re guessing which leak GHL is actually fixing.
> If Grok does nothing else, but wires these 7 things tightly, you’ll know exactly where Meta leads die, reps will be forced to execute the week‑1 system, and you can scale spend without the wheels coming off.”

## A.3 #228305: second send of the same thread
Steven re-sent the second half "in case anything got cut out". It begins mid-item 2 ("Every form, VSL lander, and Calendly...") and is word for word the same as the tail of A.2 from that sentence onward (checked: no differences), so it is not repeated here.

## A.4 #228342: Steven's definitive 7-item checklist ("it's critical you set up our GHL instance the right way"; wins on conflicts)
> Grok it’s critical you set up our GHL instance the right way. See below:
> 
> “Here’s the exact checklist I’d hand Grok. This is all pointed at one thing: fix speed‑to‑lead and conversation‑to‑appointment.
> 	1	Lead capture & call‑bridge setup 
> 	•	Connect all Meta lead forms directly into GHL with a single “New Lead – Meta” trigger. 
> 	•	Create business hours (8am–9pm local) for sales. 
> 	•	Workflow: on new lead during hours → instant call‑bridge to top setter / ring group; if no answer → roll to next setter; if none answer → create “Hot lead” task due in 5 minutes. 
> 	•	Outside hours: drop them into a “Morning priority callback” queue with task due at start of day. 
> 	•	Track “Time to first contact” as a custom field so you can see % hit under 60 seconds. [$100M Playbook Lead Nurture, Page 19] 
> 	1	Power dialer / queues 
> 	•	Turn on GHL power dialer for setters. 
> 	•	Default queue sort: newest leads first (Created Date DESC). 
> 	•	Filters: exclude stages “Closed lost / DNC / Not eligible” and any “Dead” tag. 
> 	•	Separate queues: EN and ES (use Language field). 
> 	•	Configure automatic re‑queue rules so every lead gets called multiple times over 7 days, not once and forgotten. [$100M Playbook Lead Nurture, Page 34] 
> 	1	Pipelines, stages, and dispositions 
> 	•	Create one “Sales” pipeline with at least: 
> 	•	New lead – never dialed 
> 	•	Working – contacted, no appointment yet 
> 	•	Appointment set 
> 	•	Appointment completed – result pending 
> 	•	Closed won 
> 	•	Closed lost / DNC 
> 	•	Make “Call outcome” a required disposition on every logged call: No answer / VM / Connected – booked / Connected – no book (dead). 
> 	•	Automate: 
> 	•	“Connected – booked” → move to Appointment set. 
> 	•	“Connected – no book (dead)” → move to Closed lost + tag “Dead”. 
> 	•	This enforces the rule: every conversation ends in a booked time or a dead tag. [$100M Playbook Lead Nurture, Page 11] 
> 	1	0–7 day follow‑up automation 
> 	•	Workflow for any lead still in “New” or “Working” with no appointment: 
> 	•	Days 0–3: auto‑create 2 call tasks/day, plus 1 SMS (respect FTSA + your internal 6/4 caps). 
> 	•	Days 4–7: 1 call task/day, plus 1 SMS every other day. 
> 	•	Stop the sequence immediately when they book, go DNC, or are marked Dead. 
> 	•	This handles the “14% got no dialer call in 7 days” problem by design. [$100M Playbook Lead Nurture, Page 45] 
> 	1	Appointment & show/no‑show logging 
> 	•	Force every calendar event to have these fields: appointment type, language, source, setter, closer. 
> 	•	Add required status field: Show / No‑show / Canceled before. 
> 	•	Build a simple automation: when the time passes, GHL pings rep: “Mark Show or No‑show” and won’t close the task until one is picked. 
> 	•	This turns “8 of 14 past appointments have no logged result” into zero. [$100M Playbook Lead Nurture, Page 9] 
> 	1	Scripts & call types inside GHL 
> 	•	Create two call‑type picklists: “Setting call” and “Confirmation call” (different from each other). 
> 	•	Store both scripts as GHL Snippets / Script notes and pin them in the call UI. 
> 	•	Workflow: if event was self‑booked at opt‑in → calls logged as “Confirmation”; all others as “Setting.” 
> 	•	This enforces what the advisor said: your current script is confirmation, not a setting script. 
> 	1	Dashboards & KPIs 
> Grok builds a dashboard for last 30/90 days, by rep and by source: 
> 	•	Leads 
> 	•	% reached inside 60 seconds and inside 5 minutes 
> 	•	Conversations / leads 
> 	•	Appointments set / conversations 
> 	•	Shows / appointments 
> 	•	Closes / shows 
> 	•	CAC vs AOV (you can enter spend manually for now) 
> This lets you see if faster buckets (under 5 minutes vs over an hour) actually book better. [$100M Playbook Lead Nurture, Page 42] 
> If Grok checks every box above, your GHL instance will force the behavior the advisor is asking for instead of hoping reps “remember” to do it.”
