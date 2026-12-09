> For clean Markdown of any page, append .md to the page URL.
> For a complete documentation index, see https://help.close.com/llms.txt.
> For AI client integration (Claude Code, Cursor, etc.), connect to the MCP server at https://help.close.com/_mcp/server.

# Workflow Steps

> Every Workflow step in Close, including email, SMS, call, and update steps. Add, remove, and reorder steps, change delays, and edit active Workflows.

Steps are the individual actions that take place within a Workflow. This includes sending email or SMS, updating Leads, creating Opportunities, or assigning Tasks.

Here is a list of the current available Workflow steps:

| **Step**           | **Type**      |
| ------------------ | ------------- |
| Email              | Communication |
| Call               | Communication |
| SMS                | Communication |
| Assign User        | Operational   |
| Task               | Operational   |
| Create Opportunity | Operational   |
| Update Lead        | Operational   |
| Update Opportunity | Operational   |
| Filter             | Operational   |

## Adding or Removing Steps to a Workflow

To add a new Step to a Workflow, click on the "Add Step" icon in the Workflow "Edit" tab and choose a Step from the list:

![Workflow editor showing a trigger card and an Add Step button on a blank canvas.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/workflow_editor_canvas_2273c7.gif)

To remove a Step, click on the specific Step on the Editor and click the Trash icon at the bottom left of the Step editor pane.

## Updating Steps on an Active Workflow

When a Workflow is updated, any saved changes are reflected immediately on any new or future steps on active Runs. This includes newly added steps, removed steps, or changes in step delays.

### Changing a Step Delay

If you change the step delay on a Workflow where there are active Runs, the new delay will be used for any pending or future steps that have yet to be completed.

For example:

* There is an active Workflow Run with a pending Email step in a 2-day delay.
* A team member changes the step delay on that Email step to a 1-hour delay.
* The Email step will be updated and set to run within an hour after the changes are saved.

## Workflow Artifacts

As a Workflow processes its Trigger and Steps, each one emits "Artifacts", or individual fields that become available for use later in the Run.

On any supported Step field, click the `{}` icon or type `{` to open the artifact menu and insert a reference to an Artifact:

![Update Lead step editor showing Lead Source field with artifact inserted](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/update_lead_step_6f7afc.png)

Example: If a Workflow is triggered by a Call activity, you could reference a field from the Call activity to update a Lead Custom Field on a later "Update Lead" step.

## Email

Email steps can be used to automate outreach to new leads or notify a Contact when a given event takes place. An Email step requires the following items:

* Recipient — A Contact that will receive the email. There can only be one Recipient contact per Workflow. You can select the Workflow's Recipient contact by clicking on "Recipient & Schedule" on the top right of the Workflow editor.
* Send from — The user that the email will be sent from. This can be changed on a per Email step basis within a Workflow.
* Template — The email template being used to fill in the content of the email.

### Send from

An email step has three distinct sender options:

1. Creator or Enrolling User — The email will be sent from the Workflow Owner or the User who triggered the Workflow manually.
2. Specific User — The email will be sent from the User that is selected in a list of active users.
3. Assigned User in a Custom Field — The email will be sent from the User that is listed in a selected User Custom Field (Lead, Contact, or Opportunity).

When an Email step is processed and the User selected is unable to send an email (no connected email account, ["Send As" is disabled for the user](/feature-guide/workflows#sending-communication-on-a-users-behalf-via-workflows)) or there is no User value, the step will error and the reason can be found in the [Runs view](/feature-guide/workflows#runs-view).

Users can select the email account to be used in Workflows by going to [Settings > Email](https://app.close.com/settings/email/) and selecting an email account from "Default Account for Automated Workflows". The "Auto-select email" option is recommended because Close will automatically select a connected account when the Email step is processed to ensure delivery.

### Using Templates in Email steps

A shared [Email Template](https://app.close.com/settings/templates/email/) is required for all Workflow Email steps. You can select an existing shared Email Template or create a new one by selecting "New template" or "New template from existing" at the bottom of the Template dropdown.

### Send Options

![Workflow email template preview with send options to send automatically or create draft for review.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/email_step_send_options_b3f4d4.png)

**Send Automatically**

By default, an Email step is sent automatically when the step is processed. The *exact* send time is determined by the Workflow's [Communication Window](/feature-guide/workflows#communication-windows) and current status of the email account's [Sending Limits](/technical-support/email-deliverability/email-sending-limits).

**Create Draft for Review**

When selected, a draft of the email will be created for the assigned user when the step is processed and the draft can be accessed in the "Emails" tab within the assigned user's Inbox or on the Lead Activity Feed associated with the Recipient contact.

When a draft email is created, the user must explicitly send the email. When the user sends the email, it will be queued to send like any manual email and the Workflow's Communication Window will not be applied. Once the email has been sent, the Workflow will continue.

### Ignore Workflow's Communication Schedule and Blackout Dates

When selected, the Email step will be processed immediately and ignore the Workflow's Communication Schedule and Blackout Dates. This is meant to handle situations where you would like a specific Email step to be sent regardless of what day or time it is, but you'd like the rest of the communication steps to be processed according to the Workflow's Communication Schedule and Blackout Dates.

## Call

Call steps create a Call Task that can be assigned to one or many users. A Call Step requires the following items:

* Recipient — A Contact that will be receiving a call. There can only be one Recipient contact per Workflow. You can select the Workflow's Recipient contact by clicking on "Recipient & Schedule" on the top right of the Workflow editor.
* Assigned User or Group — The user(s) that will be assigned a Call Task to make the call to the Recipient contact.

### Marking a Call step optional

By default, a Call activity associated with the Recipient contact that is completed by the assigned user(s) is required before the Run can continue. If you prefer to make the Call step optional, select "Optional" and specify how many days the Call Task should remain pending before moving on to the next Step:

![Modal showing Call step settings with required or optional selection and an allow 3 days field.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/call_step_options_63df2e.png)

### Call assignment options

There are four options for assigning a Call Task:

**1. Creator or Enrolling User** — If the Workflow Run is triggered manually, the User who triggered the Run will be assigned. If the Run was triggered automatically, the Workflow Owner will be assigned.\
**2. Specific User**— Select an active User from your organization.\
**3. Specific Group** — Select a User Group from your organization. Each member of the Group will be assigned. When one of the assigned users completes the Call Task, the task will be removed for the other assigned users automatically.\
**4. Assigned User in a Custom Field** — Select a User Custom Field and the Call Task will be assigned to the user stored in that field.\
**5. Assigning calls to Chloe** – When a Call step is assigned to Chloe, she will make the call automatically, and no rep involvement is required.

#### Assigning a Call step to Chloe

To assign a Call step to Chloe, select **Chloe** from the "Assign to" dropdown in the Call step configuration.

![Workflow editor showing Assign To field set to Chloe and Agent Type set to Chloe's Pizza.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/assign_user_step_92a566.png)

* Chloe will call the Recipient contact using the phone number configured in the Chloe Agent assigned to this step.
* The call is placed automatically when the step is processed, subject to your organization's concurrent call limit.
* After the call, the Workflow advances based on the call's outcome or disposition, the same as any other Call step.
* Call steps assigned to Chloe support required and optional behavior. If set to required, the Workflow will wait for the call to complete before advancing. If set to optional, the step will time out and the Workflow will move on after the configured number of days.

> **Chloe is limited to the US.**
>
> The Recipient contact must have a valid US phone number.

For more on setting up and configuring Chloe, see [Setup & Implementation](/v1/docs/setup-implementation).

### Making Calls assigned to you via Workflows

On the Workflows list, any incomplete Call Tasks assigned to you will appear as a badge under the "To Do" column:

![List of workflows showing names, step icons, to-do counts, and stats with a New Workflow button.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/workflows_list_view_079626.png)

You can filter, view, or start calling the list of incomplete Call Tasks assigned to you on the Workflow Overview:

![Dashboard listing workflows with columns for name, status, stats, last activity, and owner.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/workflows_list_view_18bdbc.gif)

By default, the Filters are configured to match the Workflow's [Communication Window](/feature-guide/workflows#communication-windows). Once you adjust the Filters, Close will remember your previous settings. When you select "View Contacts", you will be taken to a filtered Contact search that displays all of the Contacts where there is an incomplete Call Step based on your filters. When you select "Start Calling", Close will initiate a [Power Dialer](/feature-guide/power-predictive-dialing/using-the-power-dialer) session in the same filtered Contact search.

### Managing and completing Call Tasks

Call Tasks represent an intent to call a Contact. A Call Task will be automatically marked as **complete** when the assigned user makes a call to one of the Contact's phone numbers and the call ends with a "Completed" status. Calls logged manually using [Log a call](/feature-guide/calling#logging-a-call-manually) will also mark the Call Task as complete.

If a call is attempted but ends with a failed status (Busy, No Answer, Cancel, Failed, etc.), the Call Task will be automatically marked as **Skipped**, which will also skip the linked Workflow Step. This allows the Workflow to continue to the next step.

A Call Task will also be marked as Skipped when:

* The Contact doesn't have a phone number
* The Call step was set to "optional" and the allotted time expires

### Ignore Workflow's Communication Schedule and Blackout Dates

When selected, the Call step will create a Call Task immediately and set the Call Task due date to the same time the step was processed. This is meant to handle situations where you would like a specific Call step to be due immediately, but you'd like the rest of the communication steps to be processed according to the Workflow's Communication Schedule and Blackout Dates.

### Mark as Responded

On any Call Activity associated with a Contact that is a Recipient in an active Workflow Run(s), a "Mark as Responded" (or "Mark all as Responded" if the Contact is associated with multiple active Runs) option will appear at the bottom of the Call Activity:

![Call activity editor showing outcome set to Qualified with a note about calling Peter Gibbons.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/call_activity_note_64c882.png)

If you reached the Contact and want to pause the Workflow Run(s), select "Mark as Responded". This will pause the Run and mark the Contact as converted via [Workflow Goals](/feature-guide/workflows#workflow-goals).

If you want to resume the Workflow Run, you can manually resume it on the Call Activity by selecting "Resume Workflow":

![In-app notification showing a call paused the workflow with a Resume Workflow button.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/paused_workflow_notice_107389.png)

## SMS

SMS steps can be used to automate outreach to new leads or notify a Contact when a given event takes place. An SMS step requires the following items:

* Recipient — A Contact that will receive the SMS. There can only be one Recipient contact per Workflow. You can select the Workflow's Recipient contact by clicking on "Recipient & Schedule" on the top right of the Workflow editor. The Contact's primary number (the first phone number listed) will receive the SMS. There is no way to send the SMS step to all phone numbers for a given Contact.
* Send from — The user that the SMS will be sent from. This can be changed on a per SMS step basis within a Workflow.
* Template — The SMS template being used to fill in the content of the SMS.

### Send from

An SMS step has three distinct sender options:

1. Creator or Enrolling User — The SMS will be sent from the Workflow Owner or the User who triggered the Workflow manually.
2. Specific User — The SMS will be sent from the User that is selected in a list of active users.
3. Assigned User in a Custom Field — The SMS will be sent from the User that is listed in a selected User Lead Custom Field.

If the phone number is not SMS enabled, an error will occur and the SMS step will be skipped.

**Which number a Workflow text sends from.** When you enroll leads by hand, you choose the send-from number at enrollment; your caller ID is the default. If it's Local Presence, each contact's number is chosen when the message sends. When leads are enrolled automatically, the text uses the caller ID setting of the sending user — including [Local Presence](/feature-guide/calling/outbound-caller-id#local-presence).

> **🌎 Sending SMS to different countries**
>
> If the Recipient Contact's phone number is from a different country than the sending user's phone number, Close will attempt to send the SMS from a matching phone number (if one is available).

### Using Templates in SMS steps

A shared [SMS Template](https://app.close.com/settings/templates/sms/) is required for all Workflow SMS steps. You can select an existing shared SMS Template or create a new one by selecting "New template" or "New template from existing" at the bottom of the Template dropdown.

### Send Options

**Send Automatically**

By default, an SMS step is sent automatically when the step is processed. The *exact* send time is determined by the Workflow's [Communication Window](/feature-guide/workflows#communication-windows) and current status of the email account's [Sending Limits](/technical-support/email-deliverability/email-sending-limits).

**Create Draft for Review**

> **Warning**
>
> 👀\
> *This functionality is in development and will be available soon.*

When selected, a draft of the SMS will be created for the assigned user when the step is processed and the draft can be accessed in the "SMS" tab within the assigned user's Inbox or on the Lead Activity Feed associated with the Recipient contact.

When a draft SMS is created, the user must explicitly send the SMS. When the user sends the SMS, it will be queued to send like any manual SMS and the Workflow's Communication Window will not be applied. Once the SMS has been sent, the Workflow will continue.

### Ignore Workflow's Communication Schedule and Blackout Dates

When selected, the SMS step will be processed immediately and ignore the Workflow's Communication Schedule and Blackout Dates. This is meant to handle situations where you would like a specific SMS step to be sent regardless of what day or time it is, but you'd like the rest of the communication steps to be processed according to the Workflow's Communication Schedule and Blackout Dates.

### MMS support

At this time, MMS messages containing photos and attachments are not supported in SMS steps. You can still send photos and attachments to your contacts by manually sending an SMS from the Lead page.

### Telephony usage in SMS steps

SMS sent as part of a Workflow will incur the same [telephony usage costs](/account-management/variable-usage-costs-calling-sms-phone-numbers-ai-tools) as any other SMS sent from Close.

## Assign User

The Assign User step can assign or unassign Users to a Lead via a User Custom Field. You can assign a specific user or randomly assign a user from within a [Group](/account-management/plans-and-billing/groups).

Assign User supports three action types:

1. Assign User (Only if empty) — Only adds a user to the Custom Field when it is empty.
2. Assign User (Overwrite existing) — Adds or replaces a user to the Custom Field.
3. Unassign User — Clears the User from the selected Custom Field.

### Random Assignment Logic

![Workflow editor Assign User step options with assignment field, action, and random user selection.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/assign_user_step_b8a76d.png)

Adding the same user to multiple Groups does not increase their chances of being assigned Leads. When using multiple Groups in a Workflow step (e.g., for email senders or lead assignment), Close expands those groups into a single list of unique, active users and randomly selects from that pool. A user appearing in more than one group will still only be included once in the final selection set.

For example, if Group A contains Alex, Group B also contains Alex, and Group C contains Jordan — the system will treat Alex and Jordan as equally likely to be selected. Alex will not be favored despite appearing in multiple groups.

### Assign Users to Leads dynamically

In situations where you want to assign a User to a Lead based on an activity they created (ex: published a Custom Activity, created an Opportunity, made a Call with a certain Outcome, etc), you can use the Update Lead step to update the User Custom Field by referencing data from the trigger event using the artifact menu:

![Workflow editor panel for an Update Lead step showing Sales Rep field and artifact menu.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/update_lead_step_325e4f.png)

### Round Robin Lead Assignment

The Assign User step does not support round robin or rotation assignment at this time. In order to accomplish this, we recommend using Zapier and Google Sheets. Here is a [video tutorial](https://www.loom.com/share/33b977ed88344534a8ae1c91fdc8d82d) and [Google Sheet template](https://docs.google.com/spreadsheets/d/1Cjd4hmGqgl8kTES0xXrq1SFOIn6BBu4NS8CV3g94OLY/edit?usp=sharing) with step-by-step instructions:

## Task

Task steps are used to create and assign Lead Tasks. A Task step requires the following items:

* Description — A description of the Task (ex: "Follow up")

* Due Date — Select when the Task due date should be. Chose from "immediately" (when the step is processed) or X minutes, hours, or days after the step is processed.

* Assign To — The user the Task will be assigned to. Assign To has three options for assigning the Task:

  * Creator or Enrolling User — The Task will be assigned to the Workflow Owner or the User who triggered the Workflow manually.

  1. Specific User — The Task will be assigned to the User that is selected from a list of active users.
  2. Assigned User in a Custom Field — The Task will be assigned to the User that is listed in a selected User Lead Custom Field.

### Marking Tasks as optional

By default, the Task must be completed by the assigned User in order for the Workflow Run to continue. When "Optional" is selected, the Run will continue immediately after the Task is created (regardless of the task's due date):

![Workflow task step editor showing description, due date options, required vs optional, and assignee selection.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/task_step_editor_3eff18.png)

## Create Opportunity

The Create Opportunity step will create a new Opportunity on the Lead associated with the trigger. When selected, all of an Opportunity's standard fields (Value, Note, Status, etc) will appear. To an Opportunity Custom Field, select "Add Custom Field".

Fields can be dynamically filled in by referencing data from the trigger. On any supported field, click the `{}` icon to the right of the field to open the artifact menu and any supported options will appear:

![Workflow step editor showing artifact insertion menu for trigger fields and assigned user.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/workflow_artifact_menu_0f5742.png)

## Update Lead

The Update Lead step will update any selected fields on the Lead associated with the trigger. One or multiple fields can be updated in a single step, and fields can be updated using static values, dynamically using reference data from the trigger event, or via Enrichment.

### Field options

At the bottom of the step, there are two options to review:

* Overwrite existing values — When enabled, this will replace any existing data in the fields. When disabled, only the empty fields will be updated.
* Add selected values to Choice fields if they don't exist — When enabled, new options will be automatically added to Choice fields if they don't already exist as choices. This option only appears if one of the selected fields is a Choice (single or multi) field.

Here is what you can expect to happen based on how the Field options are configured on the Step:

| Field options configuration                                                              | Expected Behavior                                                                                                                                                                                                                  |
| ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ☑️ Overwrite existing values ☑️ Add selected values to choice fields if they don't exist | 1. For any choice field (single or multi), add any nonexistent value(s) to the list of choices. 2. For all selected fields, replace any existing values with the specified value(s).                                               |
| ◽ Overwrite existing values ◽ Add selected values to choice fields if they don't exist   | 1. Don't update any fields that have existing values. 2. If a specified value doesn't exist as a choice on a choice field (single or multi), the step fails.                                                                       |
| ◽Overwrite existing values ☑️ Add selected values to choice fields if they don't exist   | 1. For any choice field (single or multi), add any nonexistent value(s) to the list of choices. 2. If there is an existing value on a single choice field, the step fails. 3. Append new values to any multi-select choice fields. |
| ☑️ Overwrite existing values ◽Add selected values to choice fields if they don't exist   | 1. For all selected fields, replace any existing values with the specified value. 2. If a specified value doesn't exist as a choice on a choice field (single or multi), the step fails.                                           |

### Update Fields using **Enrichment**

When supported, the **Enrichment** icon will appear as an option for updating the field. To use **Enrichment** for a specific field, click on the icon to the right of the field:

![Workflow editor panel showing the Update Lead step with Lead Description field and Enrichment artifact selected.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/update_lead_step_61c42a.png)

## Update Opportunity

The Update Opportunity step will update any selected fields on a specific Opportunity on the Lead associated with the trigger.

### Selecting which Opportunity to update

![Modal for updating an opportunity with a dropdown to select opportunity source and an add delay option.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/update_opportunity_step_3ebe2a.png)

When the Opportunity event trigger is selected, there are three choices for which Opportunity you can update:

1. The Opportunity that triggered the Workflow
2. The newest Opportunity on the Lead (by date created)
3. The oldest Opportunity on the Lead (by date created)

For all other trigger types, you can update the newest Opportunity on the Lead or the oldest Opportunity on the Lead (by date created).

### Field options

At the bottom of the step, there are two options to review:

* Overwrite existing values — When enabled, this will replace any existing data in the fields. When disabled, only the empty fields will be updated.
* Add selected values to Choice fields if they don't exist — When enabled, new options will be automatically added to Choice fields if they don't already exist as choices. This option only appears if one of the selected fields is a Choice (single or multi) field.

Here is what you can expect to happen based on how the Field options are configured on the Step:

| Field options configuration                                                              | Expected Behavior                                                                                                                                                                                                                  |
| ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| ☑️ Overwrite existing values ☑️ Add selected values to choice fields if they don't exist | 1. For any choice field (single or multi), add any nonexistent value(s) to the list of choices. 2. For all selected fields, replace any existing values with the specified value(s).                                               |
| ◽ Overwrite existing values ◽ Add selected values to choice fields if they don't exist   | 1. Don't update any fields that have existing values. 2. If a specified value doesn't exist as a choice on a choice field (single or multi), the step fails.                                                                       |
| ◽Overwrite existing values ☑️ Add selected values to choice fields if they don't exist   | 1. For any choice field (single or multi), add any nonexistent value(s) to the list of choices. 2. If there is an existing value on a single choice field, the step fails. 3. Append new values to any multi-select choice fields. |
| ☑️ Overwrite existing values ◽Add selected values to choice fields if they don't exist   | 1. For all selected fields, replace any existing values with the specified value. 2. If a specified value doesn't exist as a choice on a choice field (single or multi), the step fails.                                           |

## Filter

![Workflow editor showing a Filter step and the filter configuration panel with conditions.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/workflow_filter_panel_fdf75f.png)

Add a Filter step anywhere in your Workflow to check conditions on the Trigger or Lead. If the Filter conditions are met, the Run will continue. If the Filter conditions are not met, the Run will be paused.

The step is best used for situations like:

* My Workflow triggers when an event occurs (Call, Custom Activity, Meeting, etc), but I only want the Workflow to continue on Leads where the current Lead Status is "Customer".
* I want to trigger a Workflow on a Contact, but I want to check certain conditions on the Lead before the Workflow continues.

### Configuring Filter conditions

To add a Filter condition, start by selecting a field. The Filter step supports all fields available in the artifact menu. Based on the field you select, you will be shown a list of available operators for that field ("is exactly", "greater than", "is present", etc). Once you have a field and operator selected, add the value you want the Filter step to check. If you'd like the value to be a field reference use the `{` shortcut or click the `{}` icon to the right of the field to insert a reference variable.

For example, here is what the Filter conditions should look like if you only want the Workflow to continue if the Lead Status is "Inquiry" and the "Budget" Lead Custom Field value is between `1000` and `5000`:

![Filter step settings showing Lead Status equals Inquiry and Lead Budget between 1000 and 10000.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/workflow_filter_step_1ee590.png)

### Filter steps in the Runs View

When a Filter step is present on a Workflow, the Runs view will display the full conditions before it has processed. Once the step has processed, the results will be displayed in the Step details.

If the conditions were met, the step will display a **PASSED** status and the Run will continue to the next step:

![Workflow editor showing a Filter step with conditions that passed for Lead Status and Lead Source.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/workflow_filter_step_16a938.png)

If the conditions were not met, the step will display a **FILTERED** status and the Run will be paused:

![Workflow editor showing a Filter step with conditions and pass/fail results.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/workflows/workflow-steps/workflow_filter_step_b24147.png)

### Resuming a Run after a Filtered step

If you would like a Run to resume after it was paused due to a

**FILTERED**

step, just navigate to the Run in the Runs view and click "Resume" from the Actions menu at the top left. The run will continue immediately and process the next step in the Workflow.