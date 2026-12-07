// Nieuwsbriefinschrijving: zet een e-mailadres in Flodesk.
// Instellen in Cloudflare (Pages > mazruns.be > Settings > Variables and Secrets):
//   FLODESK_API_KEY     de API-sleutel uit Flodesk (Integrations > API keys), als "Secret"
//   FLODESK_SEGMENT_ID  het id van het segment voor Mazruns (staat in de adresbalk als je het segment opent)
// Zolang die ontbreken, antwoordt dit adres 503 en toont de site enkel een bevestiging.

const json = (status, data) =>
  new Response(JSON.stringify(data), { status, headers: { "Content-Type": "application/json" } });

// Zoekt een instelling op naam, los van hoofdletters, spaties, streepjes en underscores
// (in Cloudflare staan ze bijvoorbeeld als "flodeskapikey"). Waarden zonder spaties eromheen.
const setting = (env, name) => {
  const norm = k => String(k).toLowerCase().replace(/[\s_-]+/g, "");
  const key = Object.keys(env || {}).find(k => norm(k) === norm(name));
  return key && typeof env[key] === "string" ? env[key].trim() : "";
};

export async function onRequestPost({ request, env }) {
  const API_KEY = setting(env, "FLODESK_API_KEY"), SEGMENT_ID = setting(env, "FLODESK_SEGMENT_ID");
  if (!API_KEY || !SEGMENT_ID) return json(503, { ok: false, reason: "niet gekoppeld" });

  let email = "", name = "";
  try { const b = await request.json(); email = String(b.email || "").trim().toLowerCase(); name = String(b.name || "").trim().slice(0, 60); } catch (_) {}
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || email.length > 254) return json(400, { ok: false, reason: "ongeldig adres" });

  const r = await fetch("https://api.flodesk.com/v1/subscribers", {
    method: "POST",
    headers: {
      "Authorization": "Basic " + btoa(API_KEY + ":"),
      "Content-Type": "application/json",
      "User-Agent": "mazruns.be",
    },
    body: JSON.stringify({
      email,
      first_name: name ? name.split(/\s+/)[0] : undefined,
      last_name: name.includes(" ") ? name.split(/\s+/).slice(1).join(" ") : undefined,
      segment_ids: [SEGMENT_ID],
      double_optin: true,
      optin_ip: request.headers.get("CF-Connecting-IP") || undefined,
    }),
  });
  if (!r.ok) return json(502, { ok: false, reason: "flodesk " + r.status });
  return json(200, { ok: true });
}
