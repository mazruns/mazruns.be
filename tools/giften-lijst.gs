// Giften Eigen Koers: mazruns.be zet hier elke opgevraagde QR-code als nieuwe rij,
// en leest de totalen voor de meter op de steunpagina.
// De kolom "Ontvangen" vink je zelf aan zodra je de betaling op de rekening ziet.

const SLEUTEL = "eigenkoers-2027";   // moet overeenkomen met de site

// Grenzen: de site vraagt enkel bedragen van 1 tot 500 kilometer aan € 12 per kilometer.
// Alles daarbuiten komt niet van de site en wordt geweigerd. Daarnaast max. RIJEN_PER_UUR nieuwe rijen per uur,
// zodat iemand die de (openbare) sleutel misbruikt de lijst niet kan volspammen.
const PER_KM = 12, MAX_KM = 500, RIJEN_PER_UUR = 40;

function doPost(e) {
  let d;
  try { d = JSON.parse((e && e.postData && e.postData.contents) || "{}"); } catch (_) { return ContentService.createTextOutput("nee"); }
  if (d.sleutel !== SLEUTEL) return ContentService.createTextOutput("nee");

  const km = Number(d.kilometer), bedrag = Number(d.bedrag);
  if (!Number.isInteger(km) || km < 1 || km > MAX_KM || bedrag !== km * PER_KM) return ContentService.createTextOutput("nee");
  const email = String(d.email || "").trim();
  if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return ContentService.createTextOutput("nee");

  const lock = LockService.getScriptLock();
  if (!lock.tryLock(10000)) return ContentService.createTextOutput("druk");
  try {
    const cache = CacheService.getScriptCache(), uur = "rijen-" + Utilities.formatDate(new Date(), "Europe/Brussels", "yyyyMMddHH");
    const n = Number(cache.get(uur) || 0);
    if (n >= RIJEN_PER_UUR) return ContentService.createTextOutput("te veel");
    cache.put(uur, String(n + 1), 3600);
    return schrijfRij(d, km, bedrag, email);
  } finally { lock.releaseLock(); }
}

function schrijfRij(d, km, bedrag, email) {

  const blad = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  if (blad.getLastRow() === 0) {
    blad.appendRow(["Datum", "Naam", "E-mail", "Bedrag", "Kilometer", "Mededeling", "Nieuwsbrief", "Rekening", "Ontvangen"]);
    blad.getRange(1, 1, 1, 9).setFontWeight("bold");
    blad.setFrozenRows(1);
  }
  const tekst = (v, max) => String(v || "").replace(/[\u0000-\u001f]/g, " ").trim().replace(/^[=+\-@\t\r]/, "'$&").slice(0, max || 100);  // geen formules uit het formulier
  blad.appendRow([
    new Date(),
    tekst(d.naam, 80),
    tekst(email, 120),
    bedrag,
    km,
    tekst(d.mededeling, 140),
    d.nieuwsbrief === true ? "ja" : "nee",
    tekst(d.rekening || "KBC", 20),
    false
  ]);
  const rij = blad.getLastRow();
  blad.getRange(rij, 1).setNumberFormat("dd/mm/yyyy hh:mm");
  blad.getRange(rij, 4).setNumberFormat("€ #,##0");
  blad.getRange(rij, 9).insertCheckboxes();
  return ContentService.createTextOutput("ok");
}

// Totalen voor de meter: enkel twee bedragen, nooit namen of e-mailadressen.
function doGet() {
  const blad = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  let ontvangen = 0, gemeld = 0;
  if (blad.getLastRow() > 1) {
    blad.getRange(2, 4, blad.getLastRow() - 1, 6).getValues().forEach(r => {
      const bedrag = Number(r[0]) || 0;
      if (r[5] === true) ontvangen += bedrag; else gemeld += bedrag;
    });
  }
  return ContentService.createTextOutput(JSON.stringify({ ontvangen, gemeld }))
    .setMimeType(ContentService.MimeType.JSON);
}
