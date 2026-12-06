# BW speed to lead call bridge (draft, dry run only)

Source reel: instagram.com/reel/DgnI6SJPN0q (John Cameron, Contractor Marketing Mastermind).

- plan.js: pure rules (hours, test lead, language, ring order, signed state token)
- worker.js: Cloudflare Worker. rep 1 > rep 2 > voicemail drop. DRY_RUN is ON unless env.DRY_RUN is "0".
- test.mjs: `node test.mjs` simulates Twilio callbacks with a fake fetch (no network, no money)
- roster.example.json: ring order and phones. Real numbers go in the ROSTER_JSON secret, never in git.
- zapier_dry_run_planner.ts: the unpublished Zapier draft. Reads a Close lead, posts the plan to private #zz-grok-tests only.
- baseline_kpi.py: speed to lead baseline from the Dec 6 Close pull (run it inside the Close pull folder).

Not deployed. Needs a Twilio account (human + card), the secrets below, and Steven's OK.
Secrets: TWILIO_SID, TWILIO_TOKEN, BRIDGE_NUMBER, STATE_SECRET, START_SECRET, ROSTER_JSON, RESULT_WEBHOOK.
