// Cloudflare Worker: call bridge. rep1 -> rep2 -> ... -> voicemail drop. Stateless; state rides in a signed token.
// DRY_RUN defaults ON: nothing is dialed until env.DRY_RUN === "0" AND Twilio secrets exist.
import { decide, whisper, vmScript, sign, verify } from "./plan.js";

const x = (s) => String(s).replace(/[<>&"']/g, (c) => ({ "<": "&lt;", ">": "&gt;", "&": "&amp;", '"': "&quot;", "'": "&apos;" })[c]);
const twiml = (inner) => new Response(`<?xml version="1.0" encoding="UTF-8"?><Response>${inner}</Response>`, { headers: { "content-type": "text/xml" } });

async function twilio(env, path, params) {
  if (env.DRY_RUN !== "0") return { dry_run: true, path, params };
  const r = await fetch(`https://api.twilio.com/2010-04-01/Accounts/${env.TWILIO_SID}/${path}.json`, {
    method: "POST",
    headers: { Authorization: "Basic " + btoa(`${env.TWILIO_SID}:${env.TWILIO_TOKEN}`), "content-type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams(params),
  });
  return r.json();
}
async function emit(env, ev) {
  if (!env.RESULT_WEBHOOK) return;
  await fetch(env.RESULT_WEBHOOK, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ ...ev, at: new Date().toISOString() }) });
}
async function dialLeg(env, base, st) {
  const leg = st.legs[st.i];
  const t = await sign(env.STATE_SECRET, st);
  await emit(env, { lead_id: st.lead_id, event: "rep-ring", rep: leg.name, leg: st.i });
  return twilio(env, "Calls", {
    To: leg.phone, From: env.BRIDGE_NUMBER, Url: `${base}/gate?t=${t}`, Timeout: "18",
    StatusCallback: `${base}/leg-status?t=${t}`, StatusCallbackEvent: "completed",
  });
}
async function voicemailDrop(env, base, st) {
  const t = await sign(env.STATE_SECRET, st);
  await emit(env, { lead_id: st.lead_id, event: "voicemail-drop-start" });
  return twilio(env, "Calls", {
    To: st.leadPhone, From: env.BRIDGE_NUMBER, Url: `${base}/vm-wait?t=${t}`, Timeout: "30",
    MachineDetection: "DetectMessageEnd", AsyncAmd: "true", AsyncAmdStatusCallback: `${base}/amd?t=${t}`,
  });
}
async function advance(env, base, st) {
  const n = { ...st, i: st.i + 1 };
  return n.i < n.legs.length ? dialLeg(env, base, n) : voicemailDrop(env, base, n);
}
async function twilioSigOk(env, req, url, form) {
  if (env.DRY_RUN !== "0") return true;
  const data = Object.keys(form).sort().reduce((a, k) => a + k + form[k], url);
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(env.TWILIO_TOKEN), { name: "HMAC", hash: "SHA-1" }, false, ["sign"]);
  const mac = btoa(String.fromCharCode(...new Uint8Array(await crypto.subtle.sign("HMAC", k, new TextEncoder().encode(data)))));
  return mac === req.headers.get("x-twilio-signature");
}

export default {
  async fetch(req, env) {
    const u = new URL(req.url), base = `${u.protocol}//${u.host}`;
    if (u.pathname === "/start") {
      if (req.headers.get("authorization") !== `Bearer ${env.START_SECRET}`) return new Response("no", { status: 401 });
      const { lead, now, already_called } = await req.json();
      const roster = JSON.parse(env.ROSTER_JSON);
      const d = decide({ lead, now: now ? new Date(now) : new Date(), roster, alreadyCalled: !!already_called });
      if (d.action === "skip" || d.action === "text-only") { await emit(env, { lead_id: lead?.id, event: d.action, reason: d.reason }); return Response.json(d); }
      const first = String(lead.display_name || "").split(" ")[0] || "there";
      const st = { lead_id: lead.id, name: first, lang: d.lang, legs: d.legs, i: 0, leadPhone: d.leadPhone };
      const res = d.action === "bridge" ? await dialLeg(env, base, st) : await voicemailDrop(env, base, st);
      return Response.json({ ...d, started: res });
    }
    const form = req.method === "POST" ? Object.fromEntries(await req.formData()) : {};
    if (!(await twilioSigOk(env, req, req.url, form))) return new Response("bad sig", { status: 403 });
    const st = await verify(env.STATE_SECRET, u.searchParams.get("t"));
    if (!st) return new Response("bad token", { status: 400 });
    const t = u.searchParams.get("t");
    if (u.pathname === "/gate") // rep picked up: make them press 1 so rep voicemail never bridges the lead
      return twiml(`<Gather numDigits="1" timeout="6" action="${x(base)}/connect?t=${t}"><Say>${x(whisper(st.lang, st.name))}</Say></Gather><Redirect method="POST">${x(base)}/gate-miss?t=${t}</Redirect>`);
    if (u.pathname === "/gate-miss") { await emit(env, { lead_id: st.lead_id, event: "rep-no-press", rep: st.legs[st.i].name }); await advance(env, base, st); return twiml("<Hangup/>"); }
    if (u.pathname === "/connect") {
      if (form.Digits !== "1") { await advance(env, base, st); return twiml("<Hangup/>"); }
      await emit(env, { lead_id: st.lead_id, event: "rep-connected", rep: st.legs[st.i].name });
      return twiml(`<Dial callerId="${x(env.BRIDGE_NUMBER)}" timeout="25" answerOnBridge="true" action="${x(base)}/dial-result?t=${t}"><Number>${x(st.leadPhone)}</Number></Dial>`);
    }
    if (u.pathname === "/dial-result") {
      const ok = form.DialCallStatus === "completed";
      await emit(env, { lead_id: st.lead_id, event: ok ? "lead-answered" : "lead-no-answer", rep: st.legs[st.i].name, seconds: form.DialCallDuration });
      if (!ok) await voicemailDrop(env, base, st);
      return twiml("<Hangup/>");
    }
    if (u.pathname === "/leg-status") { // rep leg never answered
      if (["no-answer", "busy", "failed", "canceled"].includes(form.CallStatus)) { await emit(env, { lead_id: st.lead_id, event: "rep-" + form.CallStatus, rep: st.legs[st.i].name }); await advance(env, base, st); }
      return new Response("ok");
    }
    if (u.pathname === "/vm-wait") return twiml(`<Pause length="40"/>`);
    if (u.pathname === "/amd") {
      const a = form.AnsweredBy || "";
      await emit(env, { lead_id: st.lead_id, event: "amd", answered_by: a });
      if (a === "machine_end_beep" || a === "machine_end_silence" || a === "machine_end_other") {
        await twilio(env, `Calls/${form.CallSid}`, { Twiml: `<Response><Say>${x(vmScript(st.lang, st.name))}</Say><Hangup/></Response>` });
        await emit(env, { lead_id: st.lead_id, event: "voicemail-dropped" });
      } else if (a === "human") {
        await twilio(env, `Calls/${form.CallSid}`, { Twiml: `<Response><Say>${x(vmScript(st.lang, st.name))}</Say><Hangup/></Response>` });
        await emit(env, { lead_id: st.lead_id, event: "lead-picked-up-vm-leg" });
      }
      return new Response("ok");
    }
    return new Response("not found", { status: 404 });
  },
};
