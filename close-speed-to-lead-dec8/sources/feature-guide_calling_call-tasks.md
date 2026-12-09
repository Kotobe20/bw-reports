> For clean Markdown of any page, append .md to the page URL.
> For a complete documentation index, see https://help.close.com/llms.txt.
> For AI client integration (Claude Code, Cursor, etc.), connect to the MCP server at https://help.close.com/_mcp/server.

# Call Tasks

> Create Call Tasks in Close to remind yourself or a teammate to call a Contact at a set time. Close marks them complete when the call happens.

You can assign Call Tasks to yourself or a member of the team as a reminder to a call a Contact at a specific date and time. Call Tasks are similar and appear on Leads and the Inbox in the same place as [Tasks](/v1/docs/tasks), but there are a few differences:

1. Call Tasks must have an associated Contact.

2. When created using Workflows (via the [Call step](/v1/docs/workflow-steps#call)), Call Tasks can be assigned to a Group.

3. Close will automatically mark Call Tasks complete when there is a Call between the associated Contact and an assigned User.

   1. A Call activity between the associated Contact and assigned User is required in order to mark a Call Task complete.

   2. Calls made before the Call Task is created will not retroactively mark that task as complete. The matching call activity must occur after the task is created.

## Creating Call Tasks

![Modal for creating a Call Task with title, assignee, date/time, and associated contact.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/calling/call-tasks/create_call_task_287c13.png)

Call Tasks can be created in the same ways regular Tasks are created:

1. On the Lead — Click the + icon next to Tasks and select the Call tab (pictured above).

2. Workflows — The [Call step](/v1/docs/workflow-steps#call) in Workflows creates Call Tasks.

   1. By default, the Call Task's due date will be set to the next available date and time according to the Workflow's Communication Schedule and Contact's local time. If you want the Call Task to ignore these rules, select "Ignore Workflow Communication Schedule & Blackout Dates" on the Call step and the Call Task due date will be set to when the Step is processed.

3. API/Zapier — Call Tasks can be created using the `/tasks` endpoint ([documentation](https://developer.close.com/resources/tasks/#create-a-task)) or the "Create Call Task" action in Zapier.

Call Tasks are currently not supported by Close's MCP server.

## Managing and completing Call Tasks

Call Tasks represent an intent to call a Contact. A Call Task will be automatically marked as **complete** when the assigned user makes a call to one of the Contact's phone numbers and the call ends with a "Completed" status. Calls logged manually using [Log a call](/feature-guide/calling#logging-a-call-manually) will also mark the Call Task as complete.

Only calls that happen after the Call Task is created can auto-complete it; earlier calls to the same Contact won't complete a newly created Call Task.

If you mark a Call Task as done in the Inbox or on the Lead, Close will automatically create a call activity.

## Managing Call Tasks in Inbox

Incomplete Call Tasks appear on the Lead's Tasks panel and in the **assigned user's** Inbox. They won't show up in another user's personal call queue unless the task (or the Workflow run that creates it) is assigned to that user.

If you need future Workflow-created communication steps (including Call Tasks) to go to a different user, reassign the active Workflow runs (Runs tab 3 bulk Reassign). If Call Tasks were already created, reassign those tasks using the task bulk-edit tool.

If you prefer not to see your assigned Call Tasks in your Primary inbox tab, deselect "Call Tasks" in your Primary Inbox settings:

![Modal showing Primary tab options with Call tasks unchecked and other items toggled on.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/calling/call-tasks/primary_tab_settings_0dbbb8.png)