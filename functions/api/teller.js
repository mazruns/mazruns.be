// Bezoekersteller: stuurt de meting van assets/teller.js (het telscript van Cloudflare Web Analytics,
// op de eigen site gezet) door naar Cloudflare. Zo blokkeren adblockers de telling minder vaak,
// want alles loopt via mazruns.be. Geen cookies, geen persoonsgegevens: enkel wat het telscript zelf stuurt.
const DOEL = "https://cloudflareinsights.com/cdn-cgi/rum";

export async function onRequestPost({ request }) {
  const body = await request.arrayBuffer();
  if (body.byteLength > 64 * 1024) return new Response(null, { status: 413 });
  const headers = { "Content-Type": request.headers.get("Content-Type") || "application/json" };
  for (const h of ["User-Agent", "Origin", "Referer", "Accept-Language"]) {
    const v = request.headers.get(h); if (v) headers[h] = v;
  }
  const qs = new URL(request.url).search;
  try {
    const r = await fetch(DOEL + qs, { method: "POST", headers, body });
    return new Response(null, { status: r.ok ? 204 : 502, headers: { "X-Teller": String(r.status) } });
  } catch (_) {
    return new Response(null, { status: 502 });
  }
}

export const onRequestGet = () => new Response(null, { status: 405 });
