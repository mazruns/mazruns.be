// Giften Eigen Koers: mazruns.be zet hier elke opgevraagde QR-code als nieuwe rij,
// en leest de totalen voor de meter op de steunpagina.
// De kolom "Ontvangen" vink je zelf aan zodra je de betaling op de rekening ziet.

const SLEUTEL = "eigenkoers-2027";   // moet overeenkomen met de site

function doPost(e) {
  const d = JSON.parse(e.postData.contents || "{}");
  if (d.sleutel !== SLEUTEL) return ContentService.createTextOutput("nee");

  const blad = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  if (blad.getLastRow() === 0) {
    blad.appendRow(["Datum", "Naam", "E-mail", "Bedrag", "Kilometer", "Mededeling", "Nieuwsbrief", "Rekening", "Ontvangen"]);
    blad.getRange(1, 1, 1, 9).setFontWeight("bold");
    blad.setFrozenRows(1);
  }
  const tekst = v => String(v || "").replace(/^[=+\-@]/, "'$&").slice(0, 200);  // geen formules uit het formulier
  blad.appendRow([
    new Date(),
    tekst(d.naam),
    tekst(d.email),
    Number(d.bedrag) || 0,
    Number(d.kilometer) || 0,
    tekst(d.mededeling),
    d.nieuwsbrief ? "ja" : "nee",
    tekst(d.rekening || "KBC"),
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
