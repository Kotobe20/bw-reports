> For clean Markdown of any page, append .md to the page URL.
> For a complete documentation index, see https://help.close.com/llms.txt.
> For AI client integration (Claude Code, Cursor, etc.), connect to the MCP server at https://help.close.com/_mcp/server.

# Inbound Lead Response

> Respond to inbound leads within minutes. Why speed-to-lead matters, when to call vs. email, and how to capture, route, and surface new leads in Close.

An inbound lead is someone who has indicated an interest in your service by filling out a form, requesting a demo, or downloading a guide. They've already decided they want to talk. The window in which that decision is still active is measured in minutes, not hours. This article covers what fast inbound response looks like and how to set things up in Close so the first response happens reliably.

## What the research says about response time

Two studies anchor this conversation:

* The MIT Lead Response Management study (InsideSales / XANT) found that the odds of qualifying a lead are **roughly 21 times higher when contacted within 5 minutes** versus 30 minutes. The connect rate at 5 minutes is roughly 100 times the connect rate at 30 minutes.
* Harvard Business Review's follow-up research found that companies responding within **1 hour are 7 times more likely to have a meaningful conversation** with a decision-maker compared to those waiting longer.

The pattern holds across industries: response speed predicts conversion better than rep skill, lead quality, or follow-up persistence.

A practical target for most B2B teams:

* **5 minutes during business hours.** First-call attempt within the window.
* **1 hour as the outer limit.** Past this, conversion drops sharply.
* **Next business morning for after-hours leads,** with an immediate auto-acknowledgement email so the lead knows they're in the queue.

## Call first, email second

For inbound leads, call before you email. The connect rate on a first-touch call to a fresh inbound is roughly 5 times higher than the response rate on a first-touch email. Why: the lead has the form, the website, and your company top-of-mind.

Send the email if the call doesn't connect - ideally within 2 minutes of the missed call, while the lead still has the context in mind. Reference the form they filled out by name, and propose a specific time to talk.

## Persistence beats one perfect attempt

Most reps quit too early. The accepted benchmark for inbound persistence is 6 to 8 attempts before declaring a lead unreachable, mixed across call, email, and SMS. The first two attempts compress into the first 24 hours; the remaining attempts spread over the following 1–2 weeks.

Here's a reasonable first-week pattern:

| Time            | Touch                      |
| --------------- | -------------------------- |
| Within 5 min    | Call + voicemail           |
| Within 10 min   | Email referencing the form |
| Day 2 morning   | Call + voicemail           |
| Day 2 afternoon | SMS                        |
| Day 4           | Email                      |
| Day 6           | Call                       |
| Day 10          | Final email                |

## Setting this up in Close

Speed-to-lead has two halves: the lead has to land in Close fast, and the right rep has to be alerted fast. Close has features for both.

### Capture and routing

Use Close [Forms](/feature-guide/forms) for inbound lead capture. Build the form under **Settings > Connect > Forms**, then either embed the generated HTML on your website or share the direct link in an email or SMS. Submissions create Lead and Contact records in Close with no integration layer in between.

Three Forms capabilities that matter for speed-to-lead:

* **Pre-mapped field templates** for common fields (name, email, phone, company) so admins skip manual field mapping during setup.
* **URL parameter tracking** for UTM and custom parameters, captured with every submission. This is useful for measuring speed-to-lead by source.
* **Email notifications on submission** to alert the team in real time, alongside the in-app workflow trigger. Do this within your Form's settings.

If the form has to live somewhere other than a Close-hosted page, send submissions to Close via webhook or Zapier instead. The goal is the same either way: zero manual data entry between form submission and a lead record existing in Close.

Once the lead is in Close, use a [Workflow](/feature-guide/workflows) triggered on lead creation to run the first-week cadence above. Workflow tasks created within the first minute give the assigned rep an actionable to-do, not just a notification.

For team distribution, use [Groups](/account-management/plans-and-billing/groups) to define the rep pool that handles a given lead source. Assign by source, geography, or product line so the right rep gets the right lead.

### Surfacing leads to reps

Create a [Smart View](/feature-guide/lead-filtering-and-smart-views) called something like **New inbounds today.** Filter for leads created in the last 24 hours, status = new inbound, assigned to current user. Reps can open this view first thing each morning to review new leads.

### Chloe as the first call

[Chloe](/feature-guide/chloe) is Close's AI Voice Agent. [Speed-to-lead is one of the two explicitly recommended Chloe use cases](/feature-guide/chloe/voice-agent-setup/chloe-use-cases), as she removes rep availability as the speed bottleneck entirely.

#### Setup

Configure a Voice Agent for speed-to-lead under Chloe › Voice Agents. Trigger her via Workflow on lead creation or form submission. Enable the Book Meeting Skill so she can book the next step directly on the call, with Send Scheduling Link as the fallback if the prospect needs to check their calendar. Optionally enable Alert Users to notify a rep in real time when a qualified lead is on the line, or Transfer Call to hand off live mid-conversation.

#### **What Chloe does on the call**

The Voice Agent's prompt structure follows the documented pattern: confirm the contact's interest and identity, ask one or two qualifying questions to route correctly, offer to book a next step before ending the call.

#### **What this means for the 5-minute window**

With Chloe configured for speed-to-lead, the median time from form submission to first call drops to seconds rather than minutes. Rep availability stops being the bottleneck. Reps spend their time on qualified handoffs from Chloe rather than dialing every inbound themselves.

#### **Compliance**

AI-generated voice calls are classified as artificial or prerecorded voice under TCPA, which requires prior express written consent for marketing calls in the US. For inbound leads, this typically means including consent language in the form itself (a checkbox or terms-of-submission statement covering AI voice contact). See [Chloe Compliance](/feature-guide/chloe/voice-agent-setup/chloe-compliance) for the full set of responsibilities.

#### **Measuring**

[Chloe Reporting](/feature-guide/chloe/using-voice-agents/chloe-reporting) gives per-Voice-Agent metrics: Answer rate, Engaged rate, Goal Met rate (the funnel from Human Reached → Engaged → Goal Met), Sentiment, and meeting-set rate. Track meeting set rate and time from lead creation to first call as the primary measures of speed-to-lead effectiveness.

## How to measure speed-to-lead

Close reports surface speed-to-lead data at different levels of granularity.

[**Call Reports**](/feature-guide/calling/call-reports) is the primary place to track inbound calling performance. Configure Call Outcomes under **Settings > Outcomes** first so pickup rate is meaningful. Filter by a Smart View of recent inbounds, the assigned users, and time range. The report surfaces total calls, calls by duration, calls by disposition, unique leads dialed, and pickup rate.

[**Activity Overview Report**](/feature-guide/reports/activity-overview-report) gives the per-rep view, and whether each rep made the expected call volume for their inbound load. Filter by the same Smart View used in Call Reports.

[**Workflow Reporting**](/feature-guide/workflows/workflow-reporting) surfaces how your inbound cadence Workflow is performing overall with metrics like Avg Response Time (days), Response Rate, Goal Met, and per-step breakdown.

Three numbers worth tracking:

* **Pickup rate on inbound calls.** Direct from Call Reports with Call Outcomes configured. Target: above 30% for inbound (higher than cold).
* **Calls per inbound lead in the first 24 hours.** Smart View of inbound leads from the past day, viewed in Activity Overview filtered to that view. Target: 2 attempts in the first 24 hours.
* **Median time from form submission to first call.** Not native. Use Explorer or CSV export. Target: under 5 minutes during business hours.

### Common mistakes

* **Treating inbound like outbound.** Inbound leads expect a faster, warmer first touch. Running them through a cold cadence drops conversion sharply.
* **Email-first on a hot inbound.** Calls connect better. Email is the fallback when the call misses, not the first move.
* **No after-hours plan.** Leads that come in at 7 PM Friday don't get reached until Monday afternoon. By then they're gone.
* **No connect-rate feedback loop.** If the rep doesn't see their own connect rate, they can't improve it.
* **Stopping after two attempts.** The 4th, 5th, and 6th attempts are where significant lead share is recovered.