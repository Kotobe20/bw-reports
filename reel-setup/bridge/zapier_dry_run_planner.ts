import { defineDurable } from "@zapier/zapier-durable";
import { createZapierSdk } from "@zapier/zapier-sdk";
import { z } from "zod";

const sdk = createZapierSdk();
// DRY RUN ONLY. Never calls or texts a lead. The only write is one post to private #zz-grok-tests.
const TEST_CH = "C0CPXACB59C";
const REP_CH = new Set(["C0C39PZD66L", "C0C3S69PLE8", "C0CMHF17C8K", "C0CPDMN12RM"]);
const BOOKED = "custom.cf_0b7HQwhdE0VMFWGIP4LW1ikl7FIwn6KENYBsRt08UkB";
const LEAD_TYPE = "custom.cf_H8UGiYh8eH8NeYcU4ah690Os6iCFHT060rbQ7AY04Xv";
// Proposed ring order. Steven confirms who is on shift. Phones live in the worker's ROSTER_JSON secret, not here.
const ROSTER: Record<string, string[]> = { en: ["Amanda", "Ramani"], es: ["Eddie"] };

const Input = z.object({ lead_id: z.string(), now: z.string().nullable().optional() }).loose();

function body(res: any): any {
  const r = Array.isArray(res?.data) ? res.data[0] : (res?.data ?? res);
  const resp = r?.response ?? r;
  let b = resp?.data ?? resp?.body ?? resp;
  if (typeof b === "string") { try { b = JSON.parse(b); } catch { /* keep */ } }
  if (Number(resp?.status ?? 200) >= 400) throw new Error(`API ${resp?.status}: ${JSON.stringify(b)}`);
  return b;
}
const cf = (lead: any, key: string, dotted: string) => String(lead?.custom?.[key] ?? lead?.[dotted] ?? "").trim();
function isTest(lead: any): boolean {
  if (/zztest/i.test(String(lead?.display_name || ""))) return true;
  for (const c of lead?.contacts ?? []) for (const p of c.phones ?? [])
    if (/^\+1\d{3}5550\d{3}$/.test(String(p.phone || "").replace(/[^\d+]/g, ""))) return true;
  return false;
}

export default defineDurable({
  name: "bw-speed-to-lead-bridge-planner-dry-run",
  inputSchema: Input,
  run: async (ctx, raw) => {
    const input = Input.parse(raw);
    const lead = await ctx.step("get-lead", async () =>
      body(await sdk.runAction({ appKey: "CloseIOCLIAPI", actionType: "write", actionKey: "_zap_raw_request", connection: "close_bw",
        inputs: { url: `https://api.close.com/api/v1/lead/${input.lead_id}/`, fail_on_errors: "true" } })));
    const calls = await ctx.step("get-calls", async () =>
      body(await sdk.runAction({ appKey: "CloseIOCLIAPI", actionType: "write", actionKey: "_zap_raw_request", connection: "close_bw",
        inputs: { url: "https://api.close.com/api/v1/data/search/", method: "POST", fail_on_errors: "true", headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ query: { type: "and", queries: [
            { type: "object_type", object_type: "activity.call" },
            { type: "field_condition", field: { type: "regular_field", object_type: "activity.call", field_name: "lead_id" }, condition: { type: "reference", reference_type: "lead", object_ids: [input.lead_id] } },
          ] }, _limit: 20 }) } })));
    const hour = await ctx.step("et-hour", async () => {
      const d = input.now ? new Date(input.now) : new Date();
      return Number(new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", hour: "numeric", hour12: false }).format(d)) % 24;
    });
    const booked = cf(lead, "In-home appt booked?", BOOKED).toLowerCase() === "yes";
    const lang = cf(lead, "Lead Type", LEAD_TYPE).toLowerCase().includes("spanish") ? "es" : "en";
    const test = isTest(lead);
    const outbound = (calls?.data ?? []).filter((c: any) => c.lead_id === input.lead_id && c.direction === "outbound");
    const inHours = hour >= 8 && hour < 20;
    let action = "bridge", reason = "";
    if (booked) { action = "skip"; reason = "already-booked"; }
    else if (outbound.length) { action = "skip"; reason = "already-called-" + outbound.length; }
    else if (/not interested|not qualified|bad data|do not call/i.test(String(lead.status_label || ""))) { action = "skip"; reason = "status-" + lead.status_label; }
    else if (!test && !inHours) { action = "text-only"; reason = "outside-8a-8p-et"; }
    const legs = action === "bridge" ? ROSTER[lang] : [];
    const dbg = { seen: (calls?.data ?? []).length, distinct_leads: new Set((calls?.data ?? []).map((c: any) => c.lead_id)).size, has_more: calls?.has_more };
    const plan = { dbg, lead_id: input.lead_id, name: lead.display_name, lang, test, action, reason, ring_order: legs, then: action === "bridge" ? "voicemail drop + Close text" : "none", dry_run: true };
    const text = [
      "SPEED-TO-LEAD BRIDGE (DRY RUN, no call or text was made)",
      `Lead: ${plan.name} (${plan.test ? "TEST" : "real"})  Lang: ${lang}`,
      `Decision: ${action}${reason ? " (" + reason + ")" : ""}`,
      `Ring order: ${legs.length ? legs.join(" > ") + " > voicemail drop + text" : "-"}`,
    ].join("\n");
    if (REP_CH.has(TEST_CH)) throw new Error("test channel must not be a rep channel");
    await ctx.step("post-test-channel", async () =>
      sdk.runAction({ appKey: "SlackCLIAPI", actionType: "write", actionKey: "_zap_raw_request", connection: "slack_info",
        inputs: { url: "https://slack.com/api/chat.postMessage", method: "POST", headers: { "Content-Type": "application/json" }, fail_on_errors: "false",
          body: JSON.stringify({ channel: TEST_CH, text, link_names: false, unfurl_links: false }) } }));
    return plan;
  },
});
