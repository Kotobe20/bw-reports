> For clean Markdown of any page, append .md to the page URL.
> For a complete documentation index, see https://help.close.com/llms.txt.
> For AI client integration (Claude Code, Cursor, etc.), connect to the MCP server at https://help.close.com/_mcp/server.

# Tools

> Turn on Chloe's skills for a Voice Agent in Close: transfer calls, alert users, send scheduling links, book meetings, create tasks, and leave voicemails.

Tools are capabilities Chloe can use during a call. Each tool can be toggled on or off per Voice Agent from the **Tools** tab. All tools require configuration before they'll work, and tools with a gear icon have additional settings you can configure.

To access tools: go to **Chloe > Voice Agents**, open the Voice Agent, and click **Edit** and then the **Tools** tab. For guidance on referencing tools in your Voice Agent's prompt, see [Prompt Training](/feature-guide/agents/voice-agents/chloe-prompt-training).

![Tools tab listing toggleable Voice Agent features like Transfer Call, Alert Users, and Create Task.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/chloe/voice-agent-setup/chloe-skills/voice_agent_skills_6ae93a.png)

---

## Overview

| Tool                                              | What it does                                                                                      | Setup required                                 |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| [**Transfer Call**](#transfer-call)               | Transfers the call to a specified user, group, or number                                          | Choose transfer target and fallback            |
| [**Alert Users**](#alert-users)                   | Notifies team members when something notable happens on a call                                    | Choose users to notify                         |
| [**Send Scheduling Link**](#send-scheduling-link) | Sends a scheduling link to the contact via email or SMS after a call                              | Configure scheduling link and message template |
| [**Book Meeting**](#book-meeting)                 | Books a meeting directly in your calendar during the call                                         | Requires calendar booking permissions          |
| [**Create Task**](#create-task)                   | Creates a task for follow-up actions that were offered in the prompt and confirmed by the contact | Configure task description and assignee        |

---

## Transfer Call

When enabled, Chloe can transfer a live call to a specified user, group, or number during the conversation. The recipient receives the call as a standard inbound call transfer.

A transfer can be triggered:

* **By Chloe** — based on the call context and your instructions (for example: "Transfer the call if the contact asks to speak with someone")
* **By the contact** — if your prompt includes instructions to transfer when a contact requests a human, Chloe will attempt a transfer

**To configure:**

1. Toggle **Transfer Call** on in the Tools tab
2. Click the gear icon to open the configuration
3. Choose the transfer target (a specific user, a Group, or a phone number)
4. Configure a **fallback** in case the primary target doesn't answer

In your Voice Agent's instructions, specify when Chloe should offer or initiate a transfer. For example:

* "If the contact asks to speak with a human at any point, transfer them immediately."
* "If the contact is a strong fit and ready to book a demo, transfer to the sales team."

![Modal for configuring transfer call with transfer target, custom field, and fallback users](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/chloe/voice-agent-setup/chloe-skills/transfer_call_modal_537d52.png)

If no rep is available to take the transfer, the call falls through to your configured fallback.

---

## Alert Users

When enabled, Chloe can notify specific team members during or after a call when something notable happens - for example, a contact expresses strong interest, mentions a competitor, or asks to speak with someone from the team.

**To configure:**

1. Toggle **Alert Users** on in the Tools tab

2. Click the gear icon to open the configuration

3. Choose a routing mode:

   * **Specific users and groups** — select individual team members or groups to always notify
   * **Assigned user in custom field** — route the alert to whoever is assigned in a custom field on the lead. Useful when leads are owned by different reps. Set a fallback user or group for cases where the field is empty.

4. Optionally add context in your Voice Agent's instructions about when Chloe should trigger an alert; for example, "Alert the team if the contact mentions they have a budget approved and are ready to move forward"

Notified users receive an in-app notification with the lead name and a link to the call record.

![Modal for configuring alert users with options for who gets alerted and user group selection.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/chloe/voice-agent-setup/chloe-skills/alert_users_modal_a48041.png)

---

## Send Scheduling Link

When enabled, Chloe can send a scheduling link to the contact after a call - for example, to book a follow-up call or demo. The tool automatically tries SMS first if a number is available, then falls back to email. If neither can be delivered, Chloe creates a follow-up task instead.

**To configure:**

1. Toggle **Send Scheduling Link** on in the Tools tab
2. Click the gear icon to open the configuration
3. Select the **Scheduling link** to send and edit the default message template if needed

In your Voice Agent's instructions, tell Chloe when to use the tool. There's no need to specify the delivery channel, as it's handled automatically. For example: "If the contact agrees to a follow-up meeting, use the Send Scheduling Link tool."

![Panel showing SMS template, Email template, and Task description message templates with sample text.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/chloe/voice-agent-setup/chloe-skills/message_templates_panel_08c408.png)

The email address used for sending is configured in the Voice Agent's **Settings** tab. Make sure a connected email is assigned before going live.

![Modal showing Send Scheduling Link settings with link field, failure notify user, and message templates.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/chloe/voice-agent-setup/chloe-skills/send_scheduling_link_1d9492.png)

---

## Book Meeting

When enabled, Chloe can book a meeting directly during the call by checking calendar availability in real time and confirming the meeting with the contact before the conversation ends.

**Before enabling this tool**, go to **Settings > Connected Accounts** and confirm that booking permissions are active for your Google Calendar. This step is not included in the standard setup flow.

> **Use Book Meeting for high-intent conversations where booking in the moment increases conversion.**
>
> If the contact's schedule is uncertain, Send Scheduling Link gives them flexibility to book when ready.

**To configure:**

1. Toggle **Book Meeting** on in the Tools tab
2. Click the gear icon and select the **Calendar** to book into

Meeting duration, availability window, and buffer time are pulled from your **Close Scheduling settings** — configure these in **Settings > Scheduling Links** before going live.

Book Meeting currently supports **Google Calendar only**. Outlook is not supported at this time.

In your Voice Agent's instructions, tell Chloe when to offer to book a meeting; for example: "If the contact expresses interest in a demo, offer to book a call directly."

![Modal form for booking a meeting with calendar source, users, duration, type, name, and description fields.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/chloe/voice-agent-setup/chloe-skills/book_meeting_modal_5f68a2.png)

---

## Create Task

When enabled, Chloe creates a Close task for follow-up actions that were offered during the call and confirmed by the contact.

**To configure:**

1. Toggle **Create Task** on in the Tools tab

2. Click the gear icon to open the configuration

3. Configure:

   * **Task description** — Chloe generates this based on the call, or you can provide a template
   * **Assignee** — who the task should be assigned to

In your Voice Agent's instructions, specify when and what Chloe should create a task for — for example: "If the contact asks you to send information or follow up, create a task for the assigned rep."

![Modal showing Create Task settings with assign to, custom field, and fallback user options.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/chloe/voice-agent-setup/chloe-skills/create_task_modal_0670e9.png)

---

## Voicemail and Callback

Voicemail and callback behaviour are configured in the Voice Agent's **Settings** tab.

### Voicemail message

The voicemail message Chloe leaves when a call reaches voicemail can be customised in the **Settings** tab. You can use variables such as `{{organization.name}}` in the message text.

* Keep voicemail messages short and to the point - under 30 seconds is ideal
* Include a callback number or reference to an upcoming follow-up so contacts know what to do next

### Callback

Enable the **Chloe Callback** checkbox in the **Settings** tab to allow Chloe to offer a callback when a contact is busy or asks to be reached later.

When a contact indicates they can't talk, Chloe asks if they'd like a callback and, if so, confirms a time. If a callback-related Outcome is defined in the Voice Agent's Playbook, the callback request will be reflected in the call's Outcome.

> **Voicemail detection is functional but not perfect.**
>
> Some calls with automated attendants, call screeners, or unusual voicemail configurations may not be detected correctly.