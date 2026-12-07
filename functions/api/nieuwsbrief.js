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

// Het segment-id is 24 tekens (cijfers en a-f). Wie de hele link uit de adresbalk plakte, krijgt het id eruit gehaald.
const segmentId = env => { const v = setting(env, "FLODESK_SEGMENT_ID"); const m = v.match(/[a-f0-9]{24}/i); return m ? m[0] : v; };
const auth = key => ({ "Authorization": "Basic " + btoa(key + ":"), "Content-Type": "application/json", "User-Agent": "mazruns.be" });

// Controle: open /api/nieuwsbrief?controle in de browser. Toont enkel of sleutel en segment kloppen, nooit de sleutel zelf.
export async function onRequestGet({ request, env }) {
  if (!new URL(request.url).searchParams.has("controle")) return json(405, { ok: false });
  const API_KEY = setting(env, "FLODESK_API_KEY"), SEGMENT_ID = segmentId(env);
  const out = { sleutel_ingevuld: !!API_KEY, segment_ingevuld: !!SEGMENT_ID, segment_id_vorm_ok: /^[a-f0-9]{24}$/i.test(SEGMENT_ID) };
  if (!API_KEY) return json(200, out);
  const r = await fetch("https://api.flodesk.com/v1/segments?per_page=100", { headers: auth(API_KEY) });
  out.sleutel_aanvaard_door_flodesk = r.ok; out.flodesk_status = r.status;
  if (r.ok) {
    const list = ((await r.json()).data || []);
    const hit = list.find(x => x.id === SEGMENT_ID);
    out.segment_gevonden = !!hit; if (hit) out.segment_naam = hit.name;
    if (!hit) out.segmenten_met_koers = list.filter(x => /koers|maz/i.test(x.name || "")).map(x => ({ naam: x.name, id: x.id }));
  }
  return json(200, out);
}

export async function onRequestPost({ request, env }) {
  const API_KEY = setting(env, "FLODESK_API_KEY"), SEGMENT_ID = segmentId(env);
  if (!API_KEY || !SEGMENT_ID) return json(503, { ok: false, reason: "niet gekoppeld" });

  let email = "", name = "";
  try { const b = await request.json(); email = String(b.email || "").trim().toLowerCase(); name = String(b.name || "").trim().slice(0, 60); } catch (_) {}
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || email.length > 254) return json(400, { ok: false, reason: "ongeldig adres" });

  const r = await fetch("https://api.flodesk.com/v1/subscribers", {
    method: "POST",
    headers: auth(API_KEY),
    body: JSON.stringify({
      email,
      first_name: name ? name.split(/\s+/)[0] : undefined,
      last_name: name.includes(" ") ? name.split(/\s+/).slice(1).join(" ") : undefined,
      segment_ids: [SEGMENT_ID],
      double_optin: false,  // geen bevestigingsmail (die kwam van Holistic House); toestemming = zelf aangevinkt vakje of zelf ingevuld formulier
    }),
  });
  // Bij een fout gaat de reden van Flodesk mee in het antwoord (zichtbaar in de netwerktab van de browser), om te kunnen zoeken.
  if (!r.ok) return json(502, { ok: false, reason: "flodesk " + r.status, detail: (await r.text()).slice(0, 300) });
  // Flodesk geeft de status terug: "active" = stond al bevestigd op de lijst (bv. via Holistic House),
  // dan komt er geen bevestigingsmail en is de inschrijving meteen in orde.
  let status = ""; try { status = String((await r.json()).status || ""); } catch (_) {}
  return json(200, { ok: true, status });
}
