# Instructies voor Claude: website mazruns.be

Lees dit volledig voor je iets aan deze site verandert. De afspraken hieronder komen van Maziar, Jolien en Hans en gelden voor elke wijziging.

## Waarover gaat het

Website van Maziar Toghraie. Hij vluchtte ooit uit Iran en loopt vanaf 1 maart 2027 (voorlopige datum) van Leuven naar Iran, ongeveer vier maanden, elke dag een marathon.

- Beheer: Jolien beslist over de site en zet zelf alles live (met haar Claude). Hans De Reydt leest mee en helpt bij technische vragen, maar hoeft niets goed te keuren. Maziar beheert zelf niets.
- Mailadres van het team: team@mazruns.be
- Instagram: @maz.runs

## Hoe de site in elkaar zit

| Bestand | Wat erin staat |
|---|---|
| `content/*.json` | De inhoud die Jolien via `/admin` beheert: De loop, Kalender, Blog, Partners, Shop. Elke tekst heeft `nl`, `en` en `fa` |
| `admin/` | Het beheerscherm (Sveltia CMS): `config.yml` beschrijft de velden, `sveltia-cms.js` is de CMS zelf |
| `assets/content.js` | Gegenereerd door `build.py` uit `content/*.json`. Nooit rechtstreeks bewerken |
| `assets/site.js` | De vaste teksten in drie talen (woordenboek `T`: `nl`, `en`, `fa`), de rest van de inhoud (Verhaal, Steun, homepagina) en alle pagina-logica |
| `build.py` | De opbouw van elke pagina. Genereert de `.html`-bestanden |
| `assets/site.css` | Vormgeving, merkkleuren, lettertypes |
| `assets/img/` | Foto's (max 2400 px lange zijde) en het favicon |
| `*.html` | Gegenereerd door `build.py`. Nooit rechtstreeks bewerken |

### Inhoud aanpassen

**Via `/admin`** (Jolien): De loop, Kalender, Blog, Partners en Shop. Opslaan = meteen online. De velden staan in `admin/config.yml`; wat daar niet in staat, kan Jolien niet aanpassen.

**In `content/*.json`** (Claude, zelfde inhoud als `/admin`):
- **Kalender** `kalender.json`: `evenementen` met `datum` (JJJJ-MM-DD), `soort`, `titel`, `tekst`. `enkel_maand: true` als enkel de maand vastligt; zo'n item komt in de lijst maar niet in het kalenderraster. `etappes` (`van`, `tot`, `land`, `kleur`) kleuren hun dagen in de kalender; één vaste kleur per land, afgeleid van de merkkleuren.
- **De tocht** `deloop.json` (pagina `detocht.html`; het oude adres /deloop stuurt door via `_redirects`): titel, intro, de drie cijfers (ook op de homepagina), "waarom hij loopt", de voorbereiding, de FAQ.
- **Route** `route.json` en `assets/route.svg`: gemaakt met `tools/routekaart.py` uit de GPX-route van Komoot (meer dan 5.000 km, elf landen; de exacte afstand staat bewust niet op de site). De lijn stopt bij Erzurum (ongeveer 500 km voor het einde) en gaat verder als een gestippelde pijl "Naar de grens met Iran": geen eindpunt, geen grenspost, Van niet bij naam. Nieuwe route? Draai het script opnieuw; uitleg staat bovenaan het script. Niet met de hand bewerken.
- **Veiligheid: geen etappes, dagplanning of exacte locaties op de site** (ook niet verborgen in de code). Met de vertrekdatum erbij zou iedereen kunnen zien waar Maziar op welke dag is. De routelijn blijft vereenvoudigd.
- **Blog** `blog.json` (pagina `blog.html`; het oude adres /vlog stuurt door via `_redirects`): blog en vlog samen onder één menu-item, op vraag van Jolien (24 november 2026). Elk bericht heeft een `datum`, een `titel` en een `inhoud`: een reeks blokken van het type `tekst` (`nl`, `en`, `fa`) of `foto` (`foto`, `fotograaf`, `onderschrift`), zodat een foto tussen twee alinea's kan staan. Daarnaast eventueel een `youtube_id` (link of id) en een hoofdfoto (`foto`, `fotograaf`) bovenaan en op het kaartje. Foto's die via `/admin` voor de blog worden opgeladen, verkleint het beheerscherm zelf tot max. 2000 px en zet het om naar WebP (kwaliteit 85; instelling `media_libraries` bij die fotovakjes in `admin/config.yml`). De andere foto's van de site blijven met de hand verkleind. Tekst, video of allebei; een bericht zonder datum, of zonder tekst en zonder echte video, wordt niet getoond. Nieuwste eerst, met een filter Alles / Verhalen / Video's zodra er van beide soorten berichten zijn. Elk bericht heeft een eigen adres `blog.html?bericht=<datum>-<titel>`; een titel wijzigen verandert dus het adres. Lege Engelse tekst = de site toont de Nederlandse. De blog start al voor het vertrek. **Partners** `partners.json`: partners en het aantal lege plekken. **Steun** `steun.json`: het opgehaalde bedrag in de meter en de rekening voor giften (IBAN en naam van de rekeninghouder). **Shop** `shop.json`: producten met prijs (leeg = binnenkort).
- Na een wijziging: `python3 build.py` (maakt `assets/content.js` en de html opnieuw). Cloudflare doet dat zelf bij elke push.

**In `assets/site.js`** (enkel Claude):
- **Teksten**: zoek de sleutel in `T`. Pas `nl` en `en` altijd samen aan. `fa` (Farsi) mag ontbreken; dan toont de site Engels. Teksten die ook in `content/*.json` staan, worden door die bestanden overschreven.
- **Tijdslijn** (pagina Verhaal): `TIMELINE`. **Steun**: `FUND` (opgehaald bedrag, doel, verdeling, bedragen). **Tegels op de homepagina**: `LIFE`. **Fotomuur op De loop**: `GALLERY`.
- Wil Jolien iets kunnen aanpassen dat nu nog in `site.js` zit? Verhuis het naar een `content/*.json`, voeg de velden toe in `admin/config.yml` en lees het uit `window.CONTENT` in `site.js`.

### Pagina-opbouw aanpassen

Wijzig `build.py` en draai daarna `python3 build.py`. Dat schrijft alle `.html`-bestanden opnieuw. `python3 build.py --artifact` maakt een voorbeeldversie voor een Claude-artifact; gebruik die niet voor de echte site.

### Nieuwe foto

Verklein tot maximaal 2400 px aan de lange zijde, JPG-kwaliteit rond 78, en zet hem in `assets/img/`. Vermeld de fotograaf bij de foto (`credit`) en voeg een nieuwe fotograaf toe aan de lijst in de footer (functie `renderChrome` in `site.js`). Controleer het fotokader op desktop én mobiel en stuur bij met `object-position`. **Nooit lichaamsdelen afsnijden** (hoofd, armen, handen, voeten): kies een ander kader, zoom uit, of neem een andere foto.

## Vaste afspraken over de inhoud

- De bestemming is **Iran**. Niet "Shiraz" en niet "het dorp". Op de pagina De tocht staat: "Van België naar de grens met Iran".
- **Nooit "naar huis"** of "thuis" voor Iran. Iran is niet zijn thuis; gebruik "terug" of "naar waar zijn verhaal begon".
- **Nooit "te voet"** om de expeditie Eigen Koers te beschrijven: dat klinkt als wandelen. Schrijf "al lopend" of "hij loopt". In het Engels ook niet "on foot" of "walk", maar "running" of "he runs" (afspraak met Jolien, 24 november 2026).
- Hij kreeg in 2013 een **verblijfsvergunning**, niet de Belgische nationaliteit.
- Hij slaapt onderweg in een **camper**. Jolien reist mee. Hij nodigt lopers uit om een stuk mee te lopen.
- Voeding: "fueled by nature", zo weinig mogelijk bewerkt. **Niet "plantaardig"** (Life Bar was wel plantaardig).
- Niet vermelden: verhalen onderweg verzamelen, rustdagen, koken voor vreemden, een bed onderweg vragen.
- **Niets over de reden van zijn vlucht of over familie in Iran** zonder uitdrukkelijk akkoord van Maziar. Ook het zwangerschapsverlies van Maziar en Jolien staat bewust niet op de site.
- **Geen zelfpromotie** van de beheerders (geen Hi!). Uitzonderingen: de podcastaflevering Hotel Anywhere #25 (8 december 2026) staat in de kalender (vraag van Maziar), en Hotel Anywhere staat als partner bij Partners (vraag van Jolien, 18 november 2026).
- **Veiligheid onderweg** (afspraak met Jolien, 19 november 2026), voor de site, de blog, de vlog en Instagram:
  - In Europa mag er getoond worden waar ze zijn, maar nooit waar de camper 's nachts staat.
  - In Turkije, en zeker in het oosten: niets live. Posts, blogberichten en vlogs verschijnen met minstens een dag vertraging, zonder live locatie, en ontmoetingen worden niet vooraf met plaats en uur aangekondigd.
  - Reden: Iraanse inlichtingendiensten bedreigen en ontvoeren in Turkije mensen die uit Iran gevlucht zijn, ook in de provincie Van, waar de route eindigt.
- **De site spreekt over Maziar in de derde persoon** ("hij", "Maziar"), nooit in de ik-vorm. Enkel citaten met het bijschrift "Maziar" blijven in de ik-vorm (afspraak met Jolien, 24 november 2026).
- Bijschrift onder citaten: enkel "Maziar".
- De vzw die gesteund wordt is **Casa Legal** (Brussel): advocaten en maatschappelijk werkers die samen mensen in een kwetsbare positie bijstaan. Op de homepagina sinds 18 november 2026, op vraag van Jolien.
- De naam van de expeditie is **Eigen Koers**. Altijd zo geschreven, ook in het Engels (eigennaam). Staat in de kop van elke pagina, de hero van Home en De loop, de footer, de paginatitel en beschrijving, en bij het vertrek in de kalender.

## Communicatie

Communicatiestrategie (afspraak met Jolien, 24 november 2026). Elk kanaal heeft een eigen rol:

- **Instagram** (@maz.runs): elke dag korte updates in stories, twee keer per week een post. In Turkije enkel beelden van de dag ervoor, zonder locatiesticker of geotag (zie Veiligheid onderweg).
- **Vlog** (YouTube, op de site onder Blog): beelden die de omgeving tonen en hoe het voelt, wie er meeloopt. Vraag toestemming aan wie in beeld komt; in Turkije niemand herkenbaar zonder dat het voor die persoon veilig is.
- **Blog** (op de site): verhalen van onderweg en van de voorbereiding, zoals een ontmoeting, een moeilijke dag of wat de tocht met Maziar doet. Alles wat niet in de vlog past, bijvoorbeeld het verhaal van de sportarts die zijn longen opnieuw test. Medische gegevens en namen van anderen enkel met hun akkoord.
- **Nieuwsbrief**: een voorsmaakje van het nieuwste blogbericht of de nieuwste vlog (een paar zinnen en een foto), met een link naar de site. Dienst: Flodesk (inschrijven via `functions/api/nieuwsbrief.js`).
- **Ritme** van blog en vlog: nog niet vast, Jolien en Maziar ondervinden gaandeweg wat haalbaar is.
- **Reeks over de mensen achter het label vluchteling**: op de blog, met telkens een Instagram-post die ernaar verwijst en een voorsmaakje in de nieuwsbrief. Een vlog enkel voor wie graag in beeld komt. De details worden nog uitgewerkt met Casa Legal: toestemming (schriftelijk, in te trekken), geen deelnemers met een lopende procedure zonder akkoord van Casa Legal, anonimiteit waar nodig (ook met het oog op familie in het land van herkomst), wie schrijft en wie naleest voor publicatie, talen en ritme. Publiceer niets uit deze reeks voor die afspraken vastliggen. Dit staat los van "verhalen onderweg verzamelen", dat niet vermeld wordt.

## Stijl

- Merkkleuren (uit het logo): navy `#123C74` en bordeaux `#722F2B` zijn de twee merkkleuren, goud `#C98B3B` is de accentkleur. Zand `#F1EDE6` is de achtergrond. Afgeleid: tekst `#14213A`, licht goud `#E3A853` (tekst op foto's, navy en bordeaux), donker bordeaux `#5E2622` (kaarten op bordeaux), donker zand `#E7E1D6`. Goud nooit als tekstkleur op een lichte achtergrond (te weinig contrast). Het oude roest en salie zijn vervallen. Alle kleuren staan als variabelen bovenaan `site.css`; gebruik die variabelen.
- Logo: de feniks (gouden feniks op bordeaux cirkel) staat links in de kop van elke pagina, `assets/img/logo.png`, 44 px op gsm en 52 px op desktop. Naam en ondertitel ernaast zijn even lang: naam `.85rem` met `.18em` letterafstand, ondertitel `.55rem` met `.062em` (keuze van Jolien, 7 december 2026). Pas je één van die waarden aan, reken de andere dan opnieuw uit zodat beide regels even lang blijven.
- Lettertypes: Barlow Condensed (koppen), Barlow (tekst), IBM Plex Mono (labels), Vazirmatn (Farsi).
- Schrijf kort, concreet en warm. Liever zijn eigen woorden dan een slogan. Geen gedachtestreepjes (—).

## Controle voor elke publicatie

1. **Elke taal native nalezen.** Lees de Engelse versie alsof je moedertaalspreker bent: let op dutchismen en dubbele betekenissen (bijvoorbeeld "run along" betekent "ga weg"). Controleer dat geen enkele tekst ongemerkt een oude versie terugkreeg. Farsi laten nakijken door een moedertaalspreker.
2. **Fotokaders** op 1280 px en 400 px breed: staat het gezicht of het onderwerp in beeld, en niet achter de tekst?
3. **Geen horizontaal scrollen** op 400 px.
4. Kloppen datums, bedragen en namen in alle talen?

## Werkwijze

- Kleine wijzigingen (een kalenderitem, een tekstcorrectie) mogen rechtstreeks op `main`. Wat via `/admin` wordt opgeslagen, komt ook rechtstreeks op `main`.
- Grotere wijzigingen (nieuwe pagina, andere opbouw, nieuwe foto's) op een aparte tak met een pull request, zodat Cloudflare een voorbeeldlink maakt die Jolien kan bekijken.
- **Claude test en zet zelf live.** Wacht niet op goedkeuring van Hans. Zodra Jolien de voorbeeldlink goed vindt (of zegt dat het mag), doet Claude de technische controle en voegt de pull request samen:
  1. Geen conflicten met `main`. Conflicten in gegenereerde bestanden (`*.html`, `assets/content.js`, `sitemap.xml`) los je op door `main` in de tak samen te voegen en `python3 build.py` te draaien. Conflicten in `site.js`, `build.py`, `site.css` of `content/*.json` los je met de hand op, zodat de wijzigingen van beide kanten blijven.
  2. `python3 build.py` geeft geen fouten en verandert niets meer aan de gecommitte html.
  3. Elke pagina geopend op 1280 px en 400 px breed, in het Nederlands en het Engels (bijvoorbeeld met Playwright): geen fouten in de console, geen horizontaal scrollen, geen lege teksten, foto's en kaders in orde.
  4. De vaste afspraken hierboven gerespecteerd, ook de veiligheidsafspraken.
  5. Alles in orde: samenvoegen (`gh pr merge`), daarna nakijken dat de live site op mazruns.be de wijziging toont. Iets niet in orde: eerst oplossen op de tak, en Jolien in gewone taal uitleggen wat er mis was.
- Hans hoeft niets goed te keuren. Vraag hem enkel bij een technisch probleem dat Claude en Jolien samen niet opgelost krijgen.
- **Eén tak per pull request.** Kijk voor je verder werkt op een bestaande tak eerst of de pull request nog open is (`gh pr view`, of op GitHub). Is hij al samengevoegd of gesloten, begin dan een nieuwe tak vanaf de laatste `main` en open een nieuwe pull request. Commits op een tak waarvan de pull request al dicht is, komen nooit live.
- Leg in elke commit in gewone taal uit wat er veranderde.

## Nog open (plaatshouders)

- Blog: nog geen berichten; de pagina toont "Het eerste bericht komt binnenkort." Het YouTube-kanaal ligt nog niet vast.
- Partners: Mount to Coast is hoofdsponsor (op vraag van Jolien, 28 december 2026) en staat groot boven de andere partners op Home en Partners; met ernaast het logo van hun Project Transcend; veld `hoofdsponsor` in `content/partners.json`, ook via `/admin`. Verder enkel Hotel Anywhere (AfterLife is weg sinds 18 november 2026, op vraag van Jolien), de rest zijn lege plekken.
- Steun: doel € 60.000 (5.000 km × € 12). Per kilometer € 10 naar Casa Legal en € 2 naar de tocht (€ 50.000 / € 10.000). De meter haalt zijn bedragen uit de Google Sheet "Giften Eigen Koers" (`doGet` in `tools/giften-lijst.gs` geeft enkel twee totalen terug): aangevinkt als Ontvangen = volle navy, nog niet aangevinkt = navy gearceerd met de noot "€ … toegezegd". Het bedrag "ingezameld" en de gesteunde kilometers tonen de som van bevestigd en toegezegd, zodat een schenker zijn gift meteen ziet (keuze van Jolien, 7 december 2026). `opgehaald` in `content/steun.json` (via `/admin` > Steun) is enkel een extra bedrag buiten de lijst en wordt bij het ontvangen bedrag opgeteld. De rekening staat ook in `content/steun.json`. Schenkers kiezen een bedrag, laten naam en e-mail achter (niet verplicht, maar de pagina zegt dat niet). Elke opgevraagde QR-code komt als rij in de Google Sheet "Giften Eigen Koers" van Jolien (datum, naam, e-mail, bedrag, km, mededeling, nieuwsbrief, rekening, en een vinkje "Ontvangen" dat Jolien zelf zet), via een Google Apps Script-webapp: het script staat in `tools/giften-lijst.gs`, het adres in `FORMS.giftenLijst` in `site.js`. Sinds 7 december 2026 is het adres ingevuld en gaat er geen mail meer naar team@mazruns.be (is het adres leeg, dan valt de site terug op een mail via Web3Forms). Er is ook een vakje voor de nieuwsbrief, dat standaard **uit** staat: wie het zelf aanvinkt, geeft toestemming (afspraak met Jolien, 7 december 2026; vooraf aangevinkt is geen geldige toestemming). Aangevinkt + e-mail = inschrijving in het Flodesk-segment Eigen Koers via `/api/nieuwsbrief`, met naam erbij. Er is geen bevestigingsmail (`double_optin: false`), omdat die voor het hele Flodesk-account geldt en van Holistic House komt; het bewijs van toestemming is de rij in de giftenlijst ("Nieuwsbrief: ja", met datum). Zet het vakje nooit opnieuw standaard aan zonder de bevestigingsmail terug aan te zetten. Een welkomstmail in de stijl van Maziar komt later via een workflow in Flodesk (Jolien maakt die). De footer toont na inschrijven "Je bent ingeschreven…". Daarna krijgen ze een Europese betaal-QR (EPC; op gsm, tot 700 px breed, staan rekeningnummer en mededeling met grote kopieerknoppen bovenaan en de QR-code eronder) met rekening, naam van de rekeninghouder, bedrag en de mededeling "Eigen Koers gift <naam>" (zonder naam: "Eigen Koers gift"). Bibliotheek: `assets/qrcode.js` (qrcode-generator 1.4.4, MIT). Zolang de naam van de rekeninghouder leeg is, toont de pagina geen QR-code. Alle giften gaan voorlopig naar de eigen KBC-rekening Eigen Koers (afspraak met Jolien, 7 december 2026). Later: giften vanaf € 48 krijgen de vraag of de schenker een fiscaal attest wil; zo ja, de QR-code van de Koning Boudewijnstichting, en die giften komen gearceerd in de meter tot de KBS ze bevestigt. Wacht op de QR-code en het ritme van de overzichten van de KBS. De schuifbalk start op € 24 (2 km). Bij de vragen onderaan de steunpagina staat dat een fiscaal attest vanaf € 48 binnenkort mogelijk wordt. `steun.html?demo` toont een voorbeeldbedrag om het ontwerp te bekijken.
- Shop: producten en prijzen zijn voorlopig; nog geen betaling. De pagina is tijdelijk verborgen (`SHOP_OPEN = False` bovenaan `build.py`): niet in het menu, niet in de sitemap, `noindex`. Zet op `True` en draai `python3 build.py` wanneer de shop opent.
- Contactformulier: verstuurt via Web3Forms naar team@mazruns.be zodra `FORMS.contactKey` in `site.js` ingevuld is (sleutel aanvragen op web3forms.com met team@mazruns.be). Tot dan toont het enkel een bevestiging.
- Nieuwsbrief: `functions/api/nieuwsbrief.js` zet inschrijvingen in Flodesk (met bevestigingsmail) zodra `FLODESK_API_KEY` en `FLODESK_SEGMENT_ID` in Cloudflare ingesteld zijn (de functie herkent de namen ook in kleine letters of zonder underscores; Jolien gaf ze op 7 december 2026 in als kleine letters zonder underscores). Tot dan toont het formulier enkel een bevestiging.
- Perskit: nog niet beschikbaar.
- De laatste blogberichten staan niet op de homepagina tot de blog start (`BLOG_ON_HOME = False` in `build.py`).

## Bezoekersteller

Cloudflare Web Analytics, zonder cookies of persoonsgegevens. Het telscript staat op de eigen site (`assets/teller.js`, een ongewijzigde kopie van Cloudflare's `beacon.min.js`) en wordt geladen door `teller()` in `site.js`, enkel op mazruns.be. De metingen gaan naar `cloudflareinsights.com/cdn-cgi/rum` (toegelaten in de CSP in `_headers`). Zet geen `version` in de instelling `data-cf-beacon`: dan stuurt het script naar `/cdn-cgi/rum` op mazruns.be zelf, en dat adres bestaat niet meer sinds de automatische teller uit staat (404, de cijfers vielen daardoor op 10 december 2026 terug op 0). Reden (8 december 2026): bijna geen bezoek werd geteld, omdat de automatische teller op "Enable, excluding visitor data in the EU" stond (bezoekers uit de EU werden dus nooit geteld) en adblockers `static.cloudflareinsights.com` blokkeren. Nu staat Web Analytics op "Enable with JS Snippet installation" en telt de eigen teller ook bezoekers uit de EU, zonder cookies en zonder persoonsgegevens. De automatische teller van Cloudflare (Web Analytics > mazruns.be > Manage site) staat uit; staat hij toch aan, dan laadt `teller()` niets, om dubbel tellen te vermijden. De cijfers staan in Cloudflare onder Web Analytics. De verkeerscijfers onder het domein (Analytics) tellen ook robots en scanners mee en liggen dus veel hoger.

## Lancering

Gelanceerd op 4 november 2026: `LAUNCHED = True` in `build.py`. Zoekmachines mogen de site tonen; `build.py` maakt ook `robots.txt` (met `/admin/` uitgesloten) en `sitemap.xml`. Zet `LAUNCHED` op `False` om de site tijdelijk weer uit de zoekresultaten te halen.
