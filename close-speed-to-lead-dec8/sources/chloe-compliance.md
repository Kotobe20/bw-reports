> For clean Markdown of any page, append .md to the page URL.
> For a complete documentation index, see https://help.close.com/llms.txt.
> For AI client integration (Claude Code, Cursor, etc.), connect to the MCP server at https://help.close.com/_mcp/server.

# Compliance: US and Canada

> Write a Voice Agent prompt for Chloe in Close. Define call context, goals, question flow, handling rules, skills, and variables, then test and iterate.

Chloe makes automated AI voice calls on your behalf. Before deploying Voice Agents to real leads, it is important to understand your responsibilities and the legal framework that applies to AI-powered calling in the US and Canada.

This page is informational only and does not constitute legal advice.

Laws governing AI voice calls, call recording, and telemarketing vary by jurisdiction and change frequently. Consult your legal team to confirm your obligations before using Chloe.

---

## What Close does

* **AI and recording disclosure**: By default, Chloe discloses at the start of every call that she is an AI and that the call is being recorded. If you edit your Voice Agent's opening, you're responsible for keeping these disclosures. See [AI Disclosure Requirements](https://help.close.com/feature-guide/chloe/voice-agent-setup/ai-disclosure-requirements).
* **Supported countries**: Chloe can call US and Canadian phone numbers. Calls placed to numbers outside these countries will error and will not connect.

---

## Your responsibilities as the customer

Close provides Chloe as a calling tool. You are solely responsible for ensuring your use of Chloe complies with all applicable laws and regulations, including but not limited to the requirements below.

### Consent

AI-generated voice calls are classified as "artificial or prerecorded voice" calls under the Telephone Consumer Protection Act (TCPA). The type of consent you need depends on the purpose of the call:

| Call type                                                                                       | Consent required (US)                    |
| ----------------------------------------------------------------------------------------------- | ---------------------------------------- |
| **Marketing**: promotes or encourages the purchase of goods or services                         | **Prior express written consent (PEWC)** |
| **Informational**: no promotional content, for example appointment reminders or account updates | **Prior express consent**                |

A call is generally **marketing** if any part of it encourages a purchase, rental or investment, or advertises the availability or quality of goods or services. If in doubt, treat the call as marketing.

**Prior express written consent** must:

* Be a written agreement signed by the person. Electronic signatures, such as a web form submission or checkbox, count.
* Clearly authorize your business to call them using an artificial or prerecorded voice at the number provided.
* State that consent is not a condition of purchase.
* Be affirmative. A pre-checked box is not valid consent.

In Canada, the CRTC's Unsolicited Telecommunications Rules require express consent before using an automatic dialing-announcing device for marketing calls.

You are responsible for obtaining, documenting, and retaining the appropriate level of consent before using Chloe to call any lead. Close does not verify consent on your behalf.

### Revoking consent

People can revoke consent in any reasonable way, including by telling Chloe during a call, replying to a text, or emailing you. You must honor revocation requests within **10 business days**. Chloe can create a follow-up task when a contact asks not to be called, but does not automatically add them to your internal Do Not Call list. Your team must action these requests promptly.

### Business identification

Under the TCPA, every AI-generated call must identify the business on whose behalf the call is being made at the start of the call, and provide a callback telephone number during the call. Configure your Voice Agent's instructions to state your company name and include a contact number at the appropriate point in the conversation.

### Opt-out mechanism

For marketing calls, the TCPA requires an automated, interactive opt-out mechanism, announced **within two seconds** of identifying your business, that lets the person opt out during the call. When someone opts out, the call should end and their number should be added to your Do Not Call list. If Chloe leaves a voicemail, it must include a toll-free number the person can call to opt out. Configure opt-out handling in your Voice Agent's instructions. See [AI Disclosure Requirements](https://help.close.com/feature-guide/chloe/voice-agent-setup/ai-disclosure-requirements) for sample opening language that includes an opt-out.

### Calling hours

The TCPA restricts calls to between 8:00 AM and 9:00 PM local time at the called party's location. Chloe's Batch call sessions respect an 8:00 AM – 6:00 PM window automatically. Calls triggered via Workflows or placed as one-off calls are not subject to the same automatic restriction. You are responsible for ensuring those calls are placed within permitted hours.

### Lead eligibility

Chloe should only be used to call leads who have given the required consent. Using Chloe for cold outbound calls to contacts who have not consented is not permitted under the TCPA for marketing calls and may expose your organization to significant legal risk.

### Do Not Call compliance

You are responsible for honoring Do Not Call requests and maintaining an internal Do Not Call list. Chloe does not automatically check the US [National Do Not Call Registry](https://www.ftc.gov/news-events/topics/do-not-call-registry) or the Canadian [National Do Not Call List](https://www.lnnte-dncl.gc.ca).

### Call recording laws

Recording consent requirements vary by jurisdiction. In the US, some states require all-party consent. In Canada, federal law permits one-party consent recording, but provincial laws, particularly in Quebec, may impose additional requirements. You are responsible for ensuring your use of Chloe complies with applicable recording laws in the jurisdictions where your leads are located.

### State and provincial laws

Many US states have their own telemarketing, automated-calling, and AI disclosure laws, and some are stricter than federal law, for example with shorter calling hours or additional registration requirements. Check the rules for every state or province you call into.

### Consent documentation

Keep records of who gave consent, when, how, and what they agreed to, along with any revocations. If a call is challenged, you will need to prove consent. Industry best practice is to retain these records for a minimum of five years.

### Prohibited uses

The [Close Terms of Service](https://close.com/tos) prohibit using Chloe or other AI features to make or materially influence significant decisions about people, for example in hiring, lending, insurance, housing, or healthcare, and prohibit configuring Chloe to claim to be a human. See the Terms for the full list.

---

## How to support compliant calling in Close

Close provides tools that can help you build compliant calling workflows:

* Use [**Custom Fields**](/feature-guide/custom-fields) to track consent status, date, and method for each contact
* Use [**Smart Views**](/feature-guide/lead-filtering-and-smart-views) to filter your lead lists to only contacts who have provided the required consent before running a Batch call
* Use [**Workflows**](/feature-guide/workflows) to automate consent tracking or exclude non-consented leads from Voice Agent call steps

These tools support your compliance process but do not guarantee compliance. You remain solely responsible for your use of Chloe and for ensuring every lead Chloe contacts has provided the required consent.

---

## Summary of responsibilities

| Area                                                                      | Close's responsibility                         | Your responsibility                                                   |
| ------------------------------------------------------------------------- | ---------------------------------------------- | --------------------------------------------------------------------- |
| AI and recording disclosure                                               | ✅ Included by default                          | ✅ Keep it if you edit your Voice Agent's opening                      |
| Supported countries (US and Canada)                                       | ✅ Enforced. Calls outside US/Canada will error | —                                                                     |
| Calling hours                                                             | ✅ Enforced for Batch calls (8 AM – 6 PM)       | ✅ Ensure Workflow and one-off calls are placed within permitted hours |
| Consent: PEWC for marketing, prior express consent for informational (US) | —                                              | ✅ Obtain and document before calling                                  |
| CRTC express consent (Canada)                                             | —                                              | ✅ Obtain and document before calling                                  |
| Revocation of consent                                                     | —                                              | ✅ Honor within 10 business days                                       |
| Business identification + callback number                                 | —                                              | ✅ Configure in Voice Agent instructions                               |
| Opt-out mechanism (marketing calls)                                       | —                                              | ✅ Configure in Voice Agent; action Do Not Call requests promptly      |
| Lead eligibility                                                          | —                                              | ✅ Only call leads who have consented                                  |
| Do Not Call compliance                                                    | —                                              | ✅ Maintain internal Do Not Call list                                  |
| Recording laws                                                            | —                                              | ✅ Ensure compliance for your leads' locations                         |
| State and provincial laws                                                 | —                                              | ✅ Check rules for each place you call                                 |
| Consent record keeping                                                    | —                                              | ✅ Retain records for minimum 5 years                                  |