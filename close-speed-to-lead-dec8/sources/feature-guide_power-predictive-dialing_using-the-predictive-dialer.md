> For clean Markdown of any page, append .md to the page URL.
> For a complete documentation index, see https://help.close.com/llms.txt.
> For AI client integration (Claude Code, Cursor, etc.), connect to the MCP server at https://help.close.com/_mcp/server.

# Using the Predictive Dialer

> Set up and use the Predictive Dialer in Close. Record an abandonment message, turn on predictive mode, manage the call queue, and find abandoned calls.

The Predictive Dialer calls several Leads in a Smart View at the same time and connects you only when a person answers. Voicemails, busy signals, and unanswered calls never reach you. For background on predictive dialing and when it fits a sales process, see [our predictive dialer guide](https://www.close.com/guide/predictive-dialer).

> **Plan requirement**
>
> The Predictive Dialer is available on the Scale plan. The Growth plan includes the [Power Dialer](/feature-guide/power-predictive-dialing/using-the-power-dialer) but not the Predictive Dialer. On plans without the Predictive Dialer, the setup page shows a step to upgrade your plan.

## Set up predictive calling

1. On any Smart View, click the **Call** dropdown and select **Manage**.
2. Click the dialer settings icon next to **Start calling** to open **Dialer options**.
3. Select **Predictive dialer**.

The first time your organization uses predictive calling, you complete the setup steps below.

### Set the caller ID

Predictive calling dials from the system, not from a specific user, so it needs a number anyone in your organization can call from. Choose a number with **Allow anyone in your organization to use this number as caller ID** turned on.

If none of your numbers has this setting on, an admin can turn it on in **Settings > Phone > Phone numbers**. Select the number and turn on the setting in the **Members** section. See [Outbound Caller ID](/feature-guide/calling/outbound-caller-id).

![Panel showing instructions to set a group caller ID and a notice that no phone numbers are available for predictive calling.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/power-predictive-dialing/using-the-predictive-dialer/set_caller_id_panel_bc94bd.png)

You can also set the caller ID to **Local Presence**. Close then picks a number for each call: the number that last connected with the contact, otherwise the closest number in the contact's country. See [Local Presence](/feature-guide/calling/outbound-caller-id#local-presence).

> **Use different numbers for different teams.**
>
> Each Smart View can use a different caller ID. If your calling teams each have their own number, assign each team's number to their predictive calling Smart Views.

### Record an abandonment message

An abandoned call is one a Lead answers when no user is free to take it. When this happens, the Lead hears your abandonment message. Regulations require the message, and it must include:

* Your organization's name
* A phone number the Lead can call

Your organization has one abandonment message. You can change it at any time under **Settings > Phone > Dialer**.

Sample message:

> This is an automated call from \[Business Name]. Unfortunately, due to a technical error, no agent is available to speak to you at this time. You do not need to take any action as we will call back at another time. If you wish to receive no further calls from us, please call \[number] and we will be happy to remove you from our calling list. Thank you.

### Choose the Smart View's caller ID

After setup, select **Predictive dialer** in **Dialer options** on any Smart View, then pick a number under **Call from**. The number applies to everyone dialing that Smart View in predictive mode.

When **Power dialer** is selected instead, each user's personal phone settings decide the caller ID.

## Call in predictive mode

### The Dialer page

The Dialer page for a Smart View shows:

* **Leads being called:** calls ringing right now
* **Call history:** every call made from the Smart View, grouped by day, with the Lead, the Contact, who called, and how the call ended. A **New Dialer run** line separates calls from different runs.
* **Today:** the number of calls made today and the Predictive Dialer stats
* **In this dialer:** each user dialing the Smart View and their status

The dialer adjusts how many Leads it calls at once based on:

* The number of users available to take calls
* The average number of dials before someone answers
* The answer rate and abandonment rate
* The average conversation length

### Leads the dialer skips

The dialer skips Leads that were:

* Called in the last hour
* Abandoned in the last 72 hours

When every Lead in the Smart View has been called, click **Start Over** to start a new run. You can't call abandoned Leads with the Predictive Dialer until 72 hours have passed.

### Connecting to a call

When a Lead answers, their Lead page opens and Close adds a call note to it.

After the call ends, take notes and update the Lead as usual. The dialer doesn't put you back in the queue while you're editing. Use **Pause** or **Call Next Lead** in the call bar to step away or rejoin.

## Find abandoned calls

To find Leads that received your abandonment message, filter a Smart View by Call disposition **Abandoned**:

![Smart View filter showing a Call Activity disposition set to "Abandoned".](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/power-predictive-dialing/using-the-predictive-dialer/find_leads_abandoned_filter_2d1083.png)

Abandoned calls appear in the Lead's activity as outgoing call attempts.

## Limitations

**Built for multiple callers:** The dialer routes each answered call to the next available user. If you're the only user in a session, the dialer rarely calls more than 1 Lead at a time, to keep the abandonment rate within compliance limits. The more users join the session, the more Leads it calls at once. If you dial alone, the [Power Dialer](/feature-guide/power-predictive-dialing/using-the-power-dialer) may be a better fit.

**Primary contact and number only:** The Power and Predictive Dialers call the primary number (listed first) of the primary contact (listed first). The **Call** button at the top of the Lead page works the same way. The dialers can't call the same number more than once, call multiple numbers on one contact, or call multiple contacts.

**Lead Visibility:** The Predictive Dialer isn't compatible with [Lead Visibility](/account-management/roles-permissions/lead-visibility). If you start dialing from a role with Lead Visibility turned on, you see this error:

![](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/power-predictive-dialing/using-the-predictive-dialer/predictive_dialing_error_b0f28e.png)