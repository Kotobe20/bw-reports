> For clean Markdown of any page, append .md to the page URL.
> For a complete documentation index, see https://help.close.com/llms.txt.
> For AI client integration (Claude Code, Cursor, etc.), connect to the MCP server at https://help.close.com/_mcp/server.

# Using the Power Dialer

> Call through a Smart View with the Power Dialer in Close. Start, pause, resume, and restart sessions, and adjust dialer settings like ring time.

The best way to call a large number of Leads quickly is by using the Power Dialer. The Dialer will call through a Smart View without you having to manually click into each Lead to call.

## Starting a Power Dialer Session

To start a Dialer session, you'll first want to build the list of Leads that you intend to call. You'll need to first [build a Smart View that contains the right leads to call](/feature-guide/lead-filtering-and-smart-views/creating-smart-views-for-calling). Once you have the list ready, select the **Call** button at the top and your Power Dialer session will begin.

> **Plan Limitations**
>
> The Power Dialer is included with the Growth and Scale plans and is not available on Solo or Essentials plans. It can't be purchased as a separate add-on.
>
> Power/Predictive Dialer sessions can only be run on a computer (Mac or Windows) using the Close desktop app or a supported desktop browser. Tablets aren't supported.
>
> The Power Dialer uses Close's built-in calling and can't be routed through `tel:` links or an external calling app.

You'll notice that the Power Dialer will automatically begin to dial the first Lead. If the call is answered, you're able to take notes and make edits to the Lead before the dialer attempts to call the next Lead. [Consider enabling your call recording and the Call Assistant](/feature-guide/calling#call-transcriptions-and-note) to make writing notes a breeze, making sure you and your team don't miss a single detail.

### Which number will the Power Dialer call?

The Power Dialer calls the primary phone number on each Contact it processes. It doesn't automatically cycle through multiple phone numbers stored on a single Contact or Lead.

If you need the dialer to reach every number without duplicating Leads, create one Contact per phone number under the same Lead, then start your Power Dialer session from a Contact Smart View so the dialer calls each Contact's primary number in turn.

![CRM Smart View showing filtered new leads list for Power Dialer sessions.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/power-predictive-dialing/using-the-power-dialer/power_dialer_smart_view_876f59.gif)

> **New leads entering/leaving your Smart View**
>
> The Power Dialer checks the Smart View every 5 minutes or less for leads entering or leaving based on its query. Leads get slotted in at the appropriate spot based on your Smart View's sort parameter.
>
> When a lead enters at the top of the Smart View, they will be called next. When a lead enters at the end of the Smart View, it will be called after the dialer has attempted to call all other leads. Similarly, leads that are no longer in the Smart View will be removed from the call queue.
>
> For example, if you have `sort:-created` (newer Leads appearing first) as part of the Smart View filters, the newest lead will automatically be one of the next leads that gets called.
>
> **Share your Smart Views!**
>
> The Power Dialer is designed to prevent reps from calling the same lead in a shared Smart View.

## Pausing a Power Dialer Session

If you need to pause the Power Dialer for any reason, click the pause icon on the call bar. When you're ready to begin calling again, just select **Next Call**.

![Power Dialer call bar showing agent avatar, pause icon, and Next Call button.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/power-predictive-dialing/using-the-power-dialer/power_dialer_controls_087ff5.png)

## Resuming or Restarting a Power Dialer Session

If you get pulled away completely from Close during a Power Dialer session, you can pick up where you left off by returning to the Smart View and selecting the option to **Continue Calling**. This will continue to call through any lead in the list that has yet to be called, or has not been reached in the last hour.

![Dropdown menu showing Continue Calling, Start From Scratch, and Manage options for the Power Dialer.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/power-predictive-dialing/using-the-power-dialer/power_dialer_menu_2beb44.png)

Selecting **Start from Scratch** will dial all leads again, including any that leads that answered a recent call.

Close Pro Tip: Add Search Filters for a Better Power Dialer Smart View

If you don't want to call anyone twice in one day, try adding the filter **Calls → Date Created → is not: Today** to prevent recently dialed leads from showing in the Smart View.

## Adjusting Your Power Dialer Settings

While Power Dialing, your goal is likely to call as many leads as possible. We have two features that you can use to help you reach more people. In your Dialer dropdown menu, select **Manage** find the options to reduce your ring time, as well as share a link to your Dialer session.

![Power Dialer options panel showing predictive calling, phone number, and reduced ring time settings over the CRM dashboard.](https://close-prd-help-docs.s3.us-west-2.amazonaws.com/feature-guide/power-predictive-dialing/using-the-power-dialer/power_dialer_options_9a8f09.png)

**Local Presence:** If you enable Local Presence (or change its settings) while a Power Dialer session is already running, the change won't apply to that active session. Leave and rejoin (or restart) the dialer session for the change to take effect. To avoid interruptions, enable Local Presence before starting the Power Dialer.

### Reduced Ring Time

By default, the Dialer will ring the first Contact on each Lead for 32 seconds. This will let the call ring long enough to play the voicemail greeting, giving you time to leave a voicemail message or pre-recorded voicemail drop.

When you enable **Reduced Ring Time**, the dialer will reduce the ring time down to 20 seconds, decreasing the chance of hitting someone's voicemail inbox. Since you're spending less time per call, your call volume and reach rates should increase dramatically. The Reduced Ring Time option applies to both the Power and Predictive Dialers.