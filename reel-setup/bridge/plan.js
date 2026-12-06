// Biscayne Water speed-to-lead bridge: pure logic (no network). ES module, no build step.
export const ET = "America/New_York";

export function etParts(date) {
  const f = new Intl.DateTimeFormat("en-US", { timeZone: ET, hour: "numeric", hour12: false, weekday: "short" });
  const p = Object.fromEntries(f.formatToParts(date).map((x) => [x.type, x.value]));
  return { hour: Number(p.hour) % 24, weekday: p.weekday };
}

// Calls only 8am-8pm ET (Close audit found 31 rep calls outside that window).
export function withinCallHours(date, start = 8, end = 20) {
  const { hour } = etParts(date);
  return hour >= start && hour < end;
}

export function isTestLead(lead) {
  const name = String(lead?.display_name || "");
  if (/zztest/i.test(name)) return true;
  for (const c of lead?.contacts || []) {
    for (const p of c.phones || []) if (/^\+1\d{3}5550\d{3}$/.test(String(p.phone || "").replace(/[^\d+]/g, ""))) return true;
    for (const e of c.emails || []) if (/@mail\.grokbot\.com$/i.test(e.email || "") || /^zztest/i.test(e.email || "")) return true;
  }
  return false;
}

export function language(lead) {
  const t = String(lead?.custom?.["Lead Type"] || "").toLowerCase();
  return t.includes("spanish") ? "es" : "en";
}

export function e164(raw) {
  const d = String(raw || "").replace(/\D/g, "");
  if (d.length === 10) return "+1" + d;
  if (d.length === 11 && d[0] === "1") return "+" + d;
  return "";
}

// Decide what the bridge does for one new lead. Returns {action, reason, legs, lang, leadPhone}.
export function decide({ lead, now = new Date(), roster, alreadyCalled = false }) {
  if (!lead) return { action: "skip", reason: "no-lead" };
  const booked = String(lead.custom?.["In-home appt booked?"] || "").toLowerCase() === "yes";
  if (booked) return { action: "skip", reason: "already-booked" };
  if (alreadyCalled) return { action: "skip", reason: "already-called" };
  const status = String(lead.status_label || "");
  if (/not interested|not qualified|bad data|do not call/i.test(status)) return { action: "skip", reason: "status-" + status };
  const phone = e164(lead.contacts?.[0]?.phones?.[0]?.phone);
  if (!phone) return { action: "skip", reason: "no-valid-phone" };
  const lang = language(lead);
  const test = isTestLead(lead);
  if (!test && !withinCallHours(now)) return { action: "text-only", reason: "outside-8a-8p-et", lang, leadPhone: phone };
  const pool = (test ? roster.testLegs : roster[lang]) || [];
  const legs = pool.filter((r) => r.on_shift !== false && e164(r.phone));
  if (!legs.length) return { action: "voicemail-drop", reason: "no-rep-on-shift", legs: [], lang, leadPhone: phone, test };
  return { action: "bridge", legs: legs.map((r) => ({ name: r.name, phone: e164(r.phone), close_user_id: r.close_user_id })), lang, leadPhone: phone, test };
}

export function whisper(lang, leadName) {
  return lang === "es"
    ? `Nuevo cliente de Biscayne Water, ${leadName}. Presione uno para conectar.`
    : `New Biscayne Water lead, ${leadName}. Press one to connect.`;
}

export function vmScript(lang, firstName) {
  return lang === "es"
    ? `Hola ${firstName}, habla Biscayne Water. Vi que acaba de pedir informacion sobre el filtro de agua para su casa. Quiero programar una visita para hacerle una cotizacion. Le acabo de mandar un texto. Llameme cuando pueda.`
    : `Hey ${firstName}, this is Biscayne Water. I saw you just asked about water filtration for your home. I wanted to set up a time to get you an exact quote. I just sent you a text. Call me back when you can.`;
}

// Signed state token so Twilio callbacks cannot be forged or tampered with.
export async function sign(secret, obj) {
  const body = btoa(JSON.stringify(obj)).replace(/[+/=]/g, (c) => ({ "+": "-", "/": "_", "=": "" })[c]);
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const mac = new Uint8Array(await crypto.subtle.sign("HMAC", k, new TextEncoder().encode(body)));
  return body + "." + btoa(String.fromCharCode(...mac)).replace(/[+/=]/g, (c) => ({ "+": "-", "/": "_", "=": "" })[c]);
}
export async function verify(secret, token) {
  const [body] = String(token || "").split(".");
  if (!body) return null;
  try {
    const obj = JSON.parse(atob(body.replace(/-/g, "+").replace(/_/g, "/")));
    return (await sign(secret, obj)) === token ? obj : null;
  } catch { return null; }
}
