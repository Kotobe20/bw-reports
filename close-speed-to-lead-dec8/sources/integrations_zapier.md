> For clean Markdown of any page, append .md to the page URL.
> For a complete documentation index, see https://help.close.com/llms.txt.
> For AI client integration (Claude Code, Cursor, etc.), connect to the MCP server at https://help.close.com/_mcp/server.

# Zapier

> Connect Close to other apps with Zapier. Learn how Zaps work, find the available Close triggers and actions, set up your first Zap, and use templates.

[Zapier](https://zapier.com/) connects Close to 10,000+ apps so work moves between them without manual data entry. A Zap runs whenever something happens in one of your apps, on a schedule, or from a webhook, like "when a new lead comes in from a form, create it in Close and assign a task." You can build Zaps yourself in Zapier's editor, or describe what you want to an AI tool like Claude or ChatGPT and it builds the Zap for you.

![Zapier workflow showing trigger and two Close actions in a vertical sequence.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/integrations/zapier/zapier/zapier_workflow_steps_12fc52.png)

## Why do we use it?

We use Zapier at Close to give our customers more flexibility with the tools they can connect to Close and to create unique automations within Close. What's great about Zapier is that you can create simple or complex automated workflows yourself without any knowledge of coding language and without getting your dev team involved.

#### **Build a Zap from your AI tool**

Describe the workflow you want in plain language, and your AI tool builds the Zap, tests it, and turns it on. Zapier runs it from then on, even after the chat ends, and keeps a history of every run.

For example, you could ask:

* "When an opportunity in Close moves to Won, send our contract in DocuSign and post the deal to #wins in Slack."

* "When someone books a meeting in Calendly, find the lead in Close by email, or create one if it doesn't exist."

* "When a lead's status changes to Qualified in Close, create an opportunity for it."

* "When a contact finishes a Workflow in Close, subscribe them to our 90-day nurture Workflow."

**Set it up**

1. Add Zapier MCP to your AI tool, such as Claude, ChatGPT, Gemini, or Cursor. Start at [`<u>`mcp.zapier.com`</u>`](http://mcp.zapier.com).

2. Tell your AI tool to use the zapier:build-workflows skill, then describe the Zap: what should start it and what should happen in Close and your other apps.

3. If Close isn't connected to Zapier yet, you'll be asked to connect it. Sign in to Close and click Allow. Zapier handles each app's login, so you never paste an API key.

4. Review the plan your AI tool proposes, let it test the Zap, then approve it. If a run fails later, Zapier can find the problem and suggest a fix for you to approve.

Building a Zap from your AI tool is available on select Zapier plans and is rolling out in stages. For current availability and how to get access, see [`<u>`Get started with Next Gen Zaps`</u>`](https://help.zapier.com/hc/en-us/articles/48391476448141-Get-started-with-Next-Gen-Zaps) in the Zapier Help Center.

**Already using the Close MCP server?** The [`<u>`Close MCP server`</u>`](/integrations/close-mcp-server) lets you work with your Close data from your AI assistant. When you want that work to happen every day, or every time something changes in another app, add Zapier MCP to the same AI tool and ask it to build a Zap. Your AI tool builds it. Zapier keeps it running.

## Getting Started with Zapier

When setting up a new Zap in Zapier, there are a few things you need to know. Each Zap is made up of **Triggers**, **Actions**, and/or **Searches**. You can mix and match Triggers, Actions, and Searches to build out unique workflows.

The Trigger is the event within a tool that kicks off the Zap. The Actions are the steps that follow or what the zap is actually performing.

You can also add Searches to "Find" the lead in Close you want, based on the criteria of the trigger, when using other applications as a trigger to connect to Close.

Let's say that every time a person submits your Wufoo form on your website, you want to create a new Lead in Close. In this example, the Wufoo Form Submission is the Trigger and the Create New Lead in Close is the action.

You can build two-step or multi-step Zaps depending on the type of process you want to automate.

> **Become an Expert**
>
> Check out Zapier's [guides](https://zapier.com/resources/guides) for more in-depth training on Zapier.

## **See what Close can do in Zapier**

For the full list of Close triggers, actions, and searches, go to [`<u>`Close on Zapier`</u>`](https://zapier.com/apps/close/integrations). Pick a second app on that page to see what the two can do together. If you build from your AI tool, you can also just ask it what's possible with Close and the apps you use.

![Zapier dashboard prompt asking which two apps you want to connect with side-by-side app search fields.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/integrations/zapier/zapier/zapier_app_picker_70b143.png)

*Zapier Dashboard*

Once you select the two applications you would like to connect, you will see a drop-down list of all the possible actions and triggers between the two products.

For a list of Close actions and triggers take a look at [Close Integrations at Zapier](https://zapier.com/apps/closeio/integrations).

## Set up your first Zap

The best way to learn how to use Zapier is to practice setting up Zaps. Once you've setup a few simple zaps, the process should start to make sense and you will be building more complex Zaps in no time!

We encourage you to setup a sample Zaps to get an idea of how the tool works - even if it doesn't make sense for your specific sales process.

## Zapier templates

Zapier templates are pre-made recipes for commonly used zaps. They will streamline the process for you, by hiding unnecessary options and allowing you to use just the ones you need.

To review the available Zap templates for the apps you are interested in, go to [Zapier's template directory](https://zapier.com/templates). There you can search for and add the applications you want to link. Once selected, the respective app tags will show below the search section.

For commonly used, Close-specific Zaps, [click here to review and use Close's zap templates.](https://zapier.com/apps/closeio/integrations) If you can't find what you need, reach out to us at [support@close.com](mailto:support@close.com).

### **For AI agents**

Use Zapier when a Close user wants work to run on its own: on a Close event, on a schedule, or from a webhook, including steps in other apps. Close triggers on Zapier include New Lead, New Lead in Status, New Opportunity in Status, New Inbox Item, and New or Updated Workflow Subscription. Close actions and searches include:

* Create Lead
* Create Opportunity
* Create Task
* Create Note
* Subscribe Contact to Workflow
* Find Lead.

To build one, connect the Zapier MCP server ([https://mcp.zapier.com/api/v1/connect](https://mcp.zapier.com/api/v1/connect)) to the MCP client, load the zapier:build-workflows skill, and describe the Zap. Close connects to Zapier with OAuth. For one-off reads and writes in Close, the Close MCP server ([https://mcp.close.com/mcp](https://mcp.close.com/mcp)) is also available.