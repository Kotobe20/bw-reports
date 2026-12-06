import assert from "node:assert/strict";
import worker from "./worker.js";
import { decide, withinCallHours, isTestLead } from "./plan.js";

const roster = { en: [{ name: "RepA", phone: "3055550111" }, { name: "RepB", phone: "3055550112" }], es: [{ name: "RepES", phone: "3055550113" }], testLegs: [{ name: "TESTREP", phone: "3055550199" }] };
const env = { DRY_RUN: "0", TWILIO_SID: "ACx", TWILIO_TOKEN: "tok", BRIDGE_NUMBER: "+17865550100", STATE_SECRET: "s3", START_SECRET: "go", RESULT_WEBHOOK: "https://hook.test/r", ROSTER_JSON: JSON.stringify(roster) };
let log = [];
globalThis.fetch = async (url, opts = {}) => { log.push({ url: String(url), body: opts.body instanceof URLSearchParams ? Object.fromEntries(opts.body) : opts.body }); return new Response(JSON.stringify({ sid: "CA1" }), { status: 200 }); };
const events = () => log.filter((l) => l.url === env.RESULT_WEBHOOK).map((l) => JSON.parse(l.body).event);
const calls = () => log.filter((l) => l.url.includes("twilio.com") && l.url.endsWith("/Calls.json"));
const tok = (url) => new URL(url).searchParams.get("t");
const lead = (over = {}) => ({ id: "lead_1", display_name: "Maria Lopez", status_label: "Potential", custom: {}, contacts: [{ phones: [{ phone: "+13055550143x".replace("x", "") }] }], ...over });
const noon = "2026-12-07T17:00:00Z"; // 12:00 ET Monday
import { createHmac } from "node:crypto";
const post = (path, form, badSig) => { const f = new FormData(); for (const [k, v] of Object.entries(form || {})) f.append(k, v);
  const url = "https://b.test" + path; const data = Object.keys(form || {}).sort().reduce((a, k) => a + k + form[k], url);
  const sig = badSig ? "nope" : createHmac("sha1", env.TWILIO_TOKEN).update(data).digest("base64");
  return worker.fetch(new Request(url, { method: "POST", body: f, headers: { "x-twilio-signature": sig } }), env); };
const start = (l, now = noon) => worker.fetch(new Request("https://b.test/start", { method: "POST", headers: { authorization: "Bearer go" }, body: JSON.stringify({ lead: l, now }) }), env);

// hours
assert.equal(withinCallHours(new Date("2026-12-07T12:59:00Z")), false); // 7:59 ET
assert.equal(withinCallHours(new Date("2026-12-07T13:00:00Z")), true);  // 8:00 ET
assert.equal(withinCallHours(new Date("2026-12-08T01:00:00Z")), false); // 8:00pm ET
// test-lead detection uses the 555-0xxx fake range
assert.equal(isTestLead(lead()), true);
const real = lead({ display_name: "Real Person", contacts: [{ phones: [{ phone: "+13055590143" }] }] });
assert.equal(isTestLead(real), false);

// auth
assert.equal((await worker.fetch(new Request("https://b.test/start", { method: "POST", body: "{}" }), env)).status, 401);

// skips
assert.equal(decide({ lead: lead({ custom: { "In-home appt booked?": "Yes" } }), roster }).reason, "already-booked");
assert.equal(decide({ lead: real, roster, alreadyCalled: true }).reason, "already-called");
assert.equal(decide({ lead: real, roster, now: new Date("2026-12-07T03:00:00Z") }).action, "text-only");
assert.equal(decide({ lead: real, roster, now: new Date(noon) }).action, "bridge");
assert.equal(decide({ lead: { ...real, custom: { "Lead Type": "Spanish" } }, roster, now: new Date(noon) }).legs[0].name, "RepES");

// scenario 1: rep A no-answer -> rep B presses 1 -> lead answers. Test lead goes ONLY to the test rep.
log = [];
let r = await (await start(lead())).json();
assert.equal(r.action, "bridge"); assert.equal(r.legs.length, 1); assert.equal(calls()[0].body.To, "+13055550199");
// scenario 2 (real lead, real roster path): A no-answer -> B press 1 -> lead answers
log = []; r = await (await start(real)).json();
assert.equal(calls().length, 1); assert.equal(calls()[0].body.To, "+13055550111");
let t = tok(calls()[0].body.Url);
await post("/leg-status?t=" + t, { CallStatus: "no-answer" });
assert.equal(calls().length, 2); assert.equal(calls()[1].body.To, "+13055550112");
t = tok(calls()[1].body.Url);
const gate = await (await post("/gate?t=" + t, {})).text();
assert.match(gate, /press one to connect/i); assert.match(gate, /Real/);
const conn = await (await post("/connect?t=" + t, { Digits: "1" })).text();
assert.match(conn, /<Number>\+13055590143<\/Number>/);
await post("/dial-result?t=" + t, { DialCallStatus: "completed", DialCallDuration: "120" });
assert.deepEqual(events().slice(-2), ["rep-connected", "lead-answered"]);
assert.ok(events().includes("lead-answered")); assert.equal(calls().length, 2);

// scenario 3: both reps miss -> voicemail drop -> AMD beep -> message played
log = []; await start(real);
t = tok(calls()[0].body.Url);
await post("/leg-status?t=" + t, { CallStatus: "busy" });
t = tok(calls()[1].body.Url);
await post("/gate?t=" + t, {}); await post("/gate-miss?t=" + t, {}); // rep B answered but did not press 1 (rep voicemail)
const vm = calls()[2]; assert.equal(vm.body.To, "+13055590143"); assert.equal(vm.body.MachineDetection, "DetectMessageEnd");
await post("/amd?t=" + tok(vm.body.Url), { AnsweredBy: "machine_end_beep", CallSid: "CAvm" });
const upd = log.find((l) => l.url.endsWith("/Calls/CAvm.json")); assert.match(upd.body.Twiml, /this is Biscayne Water/); assert.ok(events().includes("voicemail-dropped"));

// scenario 4: rep connects but lead does not pick up -> voicemail drop
log = []; await start(real); t = tok(calls()[0].body.Url);
await post("/connect?t=" + t, { Digits: "1" }); await post("/dial-result?t=" + t, { DialCallStatus: "no-answer" });
assert.equal(calls()[1].body.To, "+13055590143");

// bad Twilio signature rejected
assert.equal((await post("/gate?t=" + t, {}, true)).status, 403);
// forged token rejected
assert.equal((await post("/gate?t=abc.def", {})).status, 400);
// dry run never dials
env.DRY_RUN = "1"; log = []; r = await (await start(real)).json(); assert.equal(r.started.dry_run, true); assert.equal(calls().length, 0);
console.log("all bridge tests passed");
