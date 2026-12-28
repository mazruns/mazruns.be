import os, json
OUT = os.path.dirname(os.path.abspath(__file__))

# Inhoud die via /admin (Sveltia CMS) bewerkt wordt: content/*.json.
# Die wordt hier gebundeld tot assets/content.js, zodat site.js ze kan lezen.
# Shop tijdelijk verborgen: niet in het menu, niet in de sitemap, niet in zoekmachines.
# De pagina, de producten en /admin blijven bestaan. Zet op True wanneer de shop opent.
SHOP_OPEN = False

ROUTE_SVG = open(os.path.join(OUT,"assets","route.svg"), encoding="utf-8").read()

CONTENT = {}
for name in ["deloop","kalender","blog","partners","shop","route","steun"]:
    with open(os.path.join(OUT,"content",name+".json"), encoding="utf-8") as f:
        CONTENT[name] = json.load(f)
with open(os.path.join(OUT,"assets","content.js"),"w",encoding="utf-8") as f:
    f.write("/* Gegenereerd door build.py uit content/*.json. Niet bewerken: pas de JSON aan of gebruik /admin. */\n")
    f.write("window.CONTENT = " + json.dumps(CONTENT, ensure_ascii=False) + ";\n")
    f.write("window.SHOP_OPEN = " + ("true" if SHOP_OPEN else "false") + ";\n")
YT = CONTENT["blog"].get("kanaal") or "https://www.youtube.com/@maz.runs"

FONTS = 'https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&family=Vazirmatn:wght@400;700&display=swap'
I = "assets/img/"

def photo(img, cls="", alt="", credit="", extra=""):
    c = f'<span class="credit">© {credit}</span>' if credit else ''
    return f'<div class="photo {cls}" {extra}><img src="{I}{img}" alt="{alt}" loading="lazy">{c}</div>'

def hero(img, pos, label_key, label, h1_html, sub_key=None, sub=None, lede_key=None, lede=None, ctas="", short=False, credit="", mobile_img=None, mobile_pos="50% 50%"):
    s = f'<p class="sub" data-t="{sub_key}">{sub}</p>' if sub_key else ''
    l = f'<p class="lede" data-t="{lede_key}">{lede}</p>' if lede_key else ''
    cr = f'<span class="credit">© {credit}</span>' if credit else ''
    # mobile_img: op gsm staat de foto boven de tekst (klasse "stack") in plaats van erachter.
    if mobile_img:
        pic = f'''<picture><source media="(max-width:899px)" srcset="{I}{mobile_img}"><img src="{I}{img}" alt="" style="object-position:{pos};--mpos:{mobile_pos}" fetchpriority="high"></picture>'''
    else:
        pic = f'<img src="{I}{img}" alt="" style="object-position:{pos}" fetchpriority="high">'
    return f'''<section class="hero on-photo{' short' if short else ''}{' stack' if mobile_img else ''}">
  {pic}
  <div class="wrap"><div class="over">
    <p class="label" data-t="{label_key}">{label}</p>
    <h1>{h1_html}</h1>
    {s}{l}
    <div class="cta-row">{ctas}</div>
  </div></div>{cr}
</section>'''

SUPPORT_BTN = '<a class="btn fill" href="steun.html" data-t="home.support">Steun een kilometer</a>'

def frag(img, key, rev=False, credit="", cta=""):
    a = f'<div class="actions">{cta}</div>' if cta else ''
    return f'''<div class="frag{' rev' if rev else ''}">
  {photo(img,"",credit=credit)}
  <div class="txt"><p class="big" data-t="{key}.big"></p><p data-t="{key}.p1"></p><p class="muted" data-t="{key}.p2"></p>{a}</div>
</div>'''

NEWS = '''<section class="band dark"><div class="wrap news">
  <p class="label" data-t="news.title">Loop mee in je mailbox</p>
  <h2 data-t="news.p">Af en toe een mail van onderweg. Meer niet.</h2>
  <form id="newsForm"><input id="newsMail" type="email" required data-t-ph="news.ph" placeholder="je@mail.be" aria-label="E-mail"><button class="btn" type="submit" data-t="news.btn">Inschrijven</button></form>
  <p class="toast" id="newsToast" hidden></p>
</div></section>'''

FACTS = '<div class="facts">' + "".join(
    f'<div class="fact"><b>{c["getal"]}</b><span data-t="stat.{i}">{c["label"]["nl"]}</span></div>'
    for i,c in enumerate(CONTENT["deloop"]["cijfers"][:3])) + '</div>'

# Blog-blok op de homepagina (laatste berichten): verborgen tot de blog start. Zet op True om het te tonen.
BLOG_ON_HOME = False
BLOG_HOME = '''<section class="band alt"><div class="wrap stack lg">
  <div class="head"><div class="stack"><p class="label" data-t="home.blog">Op de blog</p><h2 data-t="home.blog.h">Laatste berichten</h2></div><a class="link" href="blog.html" data-t="home.allposts">Alle berichten</a></div>
  <div class="tiles three" id="homePosts"></div>
</div></section>'''

PAGES = {}

PAGES["index"] = ("home", "Eigen Koers · Mazruns", hero(
  "hero-dunes.jpg","68% 55%","hero.eyebrow","Eigen Koers · Leuven → Iran · vertrek 1 maart 2027",
  '<span data-t="story.title.a">Ooit moest hij vluchten.</span><br><em data-t="story.title.b">Nu loopt hij terug.</em>',
  "hero.sub","Elke dag een marathon, van België naar Iran",
  "hero.lede","Ooit liep Maziar Toghraie weg uit Iran, omdat blijven geen optie meer was. Op 1 maart 2027 vertrekt hij opnieuw. Deze keer loopt hij van België naar Iran. Vier maanden onderweg, elke dag een marathon.",
  '<a class="btn fill" href="steun.html" data-t="home.support">Steun een kilometer</a><a class="btn" href="verhaal.html" data-t="home.read">Lees zijn verhaal</a>',
  credit="Marathon des Sables", mobile_img="dune-ridge.jpg", mobile_pos="48% 50%") + f'''
<section class="band"><div class="wrap">
  <div class="feature">
    {photo("greens.jpg","",credit="Elke Smit Photography")}
    <div class="txt">
      <p class="label" data-t="home.about">Over Maziar</p>
      <h2 data-t="home.about.h">Achter de loper zit een bijzonder verhaal.</h2>
      <p class="lede" data-t="home.about.p">Kok, ondernemer en ultraloper uit Leuven. Geboren in het zuiden van Iran. Tien jaar wachten op papieren, negen jaar Life Bar. Op 1 maart 2027 vertrekt hij al lopend richting Iran.</p>
      <div class="actions"><a class="btn fill" href="verhaal.html" data-t="home.read">Lees zijn verhaal</a><a class="link" href="detocht.html" data-t="home.run">Over de tocht</a></div>
    </div>
  </div>
</div></section>

<section class="wrap" style="padding-bottom:clamp(3rem,7vw,5.5rem)">{FACTS}</section>

<section class="band"><div class="wrap stack lg">
  <div class="head"><div class="stack"><h2 data-t="run.route">De route</h2></div><a class="link" href="detocht.html" data-t="home.run">Over de tocht</a></div>
  <figure class="routefig">{ROUTE_SVG}<figcaption class="note" id="routeCountries"></figcaption></figure>
</div></section>

<section class="band alt"><div class="wrap stack lg">
  <div class="head"><div class="stack"><p class="label" data-t="home.when">Wanneer</p><h2 data-t="home.when.h">Tussen nu en vertrek</h2></div><a class="link" href="kalender.html" data-t="home.all">Volledige kalender</a></div>
  <div class="cards four" id="nextEvent"></div>
</div></section>

<section class="band"><div class="wrap stack lg">
  <div class="head"><div class="stack"><p class="label" data-t="home.life">Het leven van Maziar</p><h2 data-t="home.life.h">Koken, lopen, leven. Op zijn eigen ritme.</h2></div></div>
  <div class="tiles three" id="life"></div>
</div></section>

<section class="band dark wine"><a class="wrap quote quote-link" href="detocht.html">
  <blockquote data-t="home.quote">Niet omdat ik iets wil bewijzen. Maar omdat ik iets wil begrijpen.</blockquote>
  <cite data-t="home.quote.cite">Maziar, over de tocht naar Iran</cite>
  <span class="more" data-t="home.quote.more">Waarom hij loopt</span>
</a></section>

<section class="band"><div class="wrap">
  <div class="feature rev">
    {photo("field-sun.jpg","")}
    <div class="txt">
      <p class="label" data-t="home.cause">Het goede doel</p>
      <h2 data-t="home.cause.h">Eén mens kan het verschil maken.</h2>
      <p class="lede" data-t="home.cause.p">Toen Maziar te horen kreeg dat hij het land moest verlaten, gaf een advocaat hem tijd, en vooral hoop.</p>
      <p data-t="home.cause.p2"></p>
      <div class="actions"><a class="btn fill" href="steun.html" data-t="home.support">Steun een kilometer</a></div>
    </div>
  </div>
</div></section>

{BLOG_HOME if BLOG_ON_HOME else ""}
<section class="band"><div class="wrap stack lg">
  <div class="head"><div class="stack"><p class="label" data-t="home.partners">Zij lopen mee</p><h2>Partners</h2></div><a class="link" href="partners.html" data-t="home.partner">Loop mee als partner</a></div>
  <a class="mainsponsor" id="mainSponsor" target="_blank" rel="noopener" hidden></a>
  <div class="logos" id="logos"></div>
</div></section>
{NEWS}
''')

PAGES["verhaal"] = ("verhaal", "Verhaal · Mazruns", hero(
  "portrait-stand.jpg","50% 16%","story.crumb","Verhaal",
  '<span data-t="story.title">Hij loopt niet weg. Hij loopt terug.</span>',
  None,None,"story.lede","Het verhaal van Maziar Toghraie.",SUPPORT_BTN,short=True,credit="Elke Smit Photography") + f'''
<section class="band"><div class="wrap stack" style="gap:clamp(3rem,7vw,5rem)">
  {frag("desert-empty.jpg","f1",credit="Marathon des Sables")}
  {frag("road-run.jpg","f2",rev=True)}
  {frag("beach.jpg","f3",cta=SUPPORT_BTN)}
</div></section>
<section class="band dark wine"><div class="wrap quote">
  <blockquote data-t="story.quote">Ik ben niet boos op wat me overkomen is. Integendeel. De pijn heeft me gevormd.</blockquote>
  <cite data-t="story.cite">Maziar</cite>
</div></section>
<section class="band"><div class="wrap stack" style="gap:clamp(3rem,7vw,5rem)">
  {frag("lifebar.jpg","f4",rev=True)}
  {frag("winter-run.jpg","f5")}
  {frag("portrait-laugh.jpg","f6",rev=True,credit="Elke Smit Photography",cta=SUPPORT_BTN)}
</div></section>
<section class="band alt"><div class="wrap stack lg">
  <div class="stack"><p class="label" data-t="story.timeline">Tijdslijn</p><h2 data-t="story.title.a">Ooit moest hij vluchten.</h2></div>
  <ol class="timeline" id="timeline"></ol>
  <div class="actions">{SUPPORT_BTN}<a class="btn" href="detocht.html" data-t="story.read.run">Over de tocht</a></div>
</div></section>
<section class="band"><div class="wrap">
  <div class="frag cl-frag">
    <a class="cl-card" href="https://casalegal.be" target="_blank" rel="noopener"><img src="assets/img/casa-legal-logo.png" alt="Casa Legal" width="321" height="236" loading="lazy"></a>
    <div class="txt"><p class="label" data-t="story.cl.label">Eigen Koers</p><p class="big" data-t="story.cl.big"></p><p data-t="story.cl.p1"></p><p class="muted" data-t="story.cl.p2"></p><div class="actions">{SUPPORT_BTN}</div></div>
  </div>
</div></section>
''')

PAGES["detocht"] = ("deloop", "De tocht · Mazruns", hero(
  "rocks.jpg","62% 45%","run.eyebrow","Eigen Koers · De tocht",
  '<span data-t="run.title">Elke dag een marathon, naar waar zijn verhaal begon</span>',
  "run.sub","Van België naar de grens met Iran",
  "run.lede","Niet om iets te bewijzen, maar om zijn afkomst eer aan te doen. Zijn toekomst ligt in België. Maar Iran heeft hem gemaakt tot wie hij is.",
  '<a class="btn fill" href="steun.html" data-t="run.read.support">Steun de tocht</a>',credit="Marathon des Sables") + f'''
<section class="wrap" style="padding-block:clamp(3rem,7vw,5.5rem)">{FACTS}</section>
<section class="band"><div class="wrap">
  <div class="feature">
    {photo("dune-ridge.jpg","",credit="Marathon des Sables")}
    <div class="txt">
      <p class="label" data-t="run.crumb">De tocht</p>
      <h2 data-t="run.why">Waarom hij loopt</h2>
      <p class="lede" data-t="run.why.p"></p>
    </div>
  </div>
</div></section>
<section class="band"><div class="wrap stack lg">
  <div class="stack"><p class="label" data-t="run.route">De route</p><h2 data-t="run.route.h">Meer dan 5.000 kilometer, elf landen</h2></div>
  <figure class="routefig">{ROUTE_SVG}<figcaption class="note" id="routeCountries"></figcaption></figure>
  <p class="note" data-t="route.note">Voorlopige route. De etappes liggen nog niet vast.</p>
</div></section>
<section class="band alt"><div class="wrap stack lg">
  <div class="stack"><p class="label" data-t="run.prep.title">De voorbereiding</p><h2 data-t="run.gallery">Onderweg naar het vertrek</h2></div>
  <ol class="timeline prep" id="prepList"></ol>
</div></section>
<section class="band"><div class="wrap stack lg">
  <div class="mosaic" id="gallery"></div>
</div></section>
<section class="band alt"><div class="wrap two" style="display:grid;gap:3rem">
  <div class="stack"><p class="label" data-t="run.faq">Praktisch</p><h2 data-t="run.faq.h">Vragen over de tocht</h2></div>
  <div id="faq"></div>
</div></section>
{NEWS}
''')

PAGES["kalender"] = ("kalender", "Kalender · Mazruns", hero(
  "field-sun.jpg","50% 60%","cal.crumb","Kalender",
  '<span data-t="cal.title">Wanneer</span>',None,None,
  "cal.lede","Wat vastligt en wat nog volgt. Zodra de route bekend is, krijgt elk land hier een eigen kleur.","",short=True) + '''
<section class="band"><div class="wrap two" style="display:grid;gap:3rem">
  <div>
    <div class="cal-head">
      <button id="calPrev" data-t-aria="cal.prev" aria-label="Vorige maand">‹</button>
      <h3 id="calMonth"></h3>
      <button id="calNext" data-t-aria="cal.next" aria-label="Volgende maand">›</button>
    </div>
    <div class="cal" id="cal" role="grid"></div>
    <p class="legend" style="margin-top:1.2rem"><span><i style="background:var(--accent)"></i><span data-t="cal.legend.event">evenement</span></span><span><i style="box-shadow:inset 0 0 0 2px var(--ink)"></i><span data-t="cal.legend.today">vandaag</span></span></p>
    <p class="legend" id="calCountries" style="margin-top:.6rem"></p>
  </div>
  <div class="stack lg">
    <div class="stack"><p class="label" data-t="cal.upcoming">Binnenkort</p></div>
    <div class="cards" style="grid-template-columns:1fr" id="eventList"></div>
  </div>
</div></section>
''' + NEWS)

PAGES["blog"] = ("blog", "Blog · Eigen Koers · Mazruns", hero(
  "dune-wide.jpg","50% 50%","blog.crumb","Blog",
  '<span data-t="blog.title">Volg de tocht</span>',None,None,
  "blog.lede","Verhalen en video's van Eigen Koers, van de voorbereiding tot de tocht zelf.",
  f'<a class="btn fill" href="{YT}" target="_blank" rel="noopener" data-t="blog.sub">Abonneer op YouTube</a>',short=True,credit="Marathon des Sables") + f'''
<section class="band" id="blogIndex"><div class="wrap stack lg">
  <div class="blog-filter" id="blogFilter" role="group" hidden>
    <button type="button" data-f="all" aria-pressed="true" data-t="blog.f.all">Alles</button>
    <button type="button" data-f="text" aria-pressed="false" data-t="blog.f.text">Verhalen</button>
    <button type="button" data-f="video" aria-pressed="false" data-t="blog.f.video">Video's</button>
  </div>
  <div class="tiles three" id="blogList"></div>
  <p class="lede muted" id="blogEmpty" data-t="blog.empty" hidden>Het eerste bericht komt binnenkort.</p>
</div></section>
<section class="band" id="blogPost" hidden><div class="wrap"><article class="post" id="blogArticle"></article></div></section>
''' + NEWS)

PAGES["partners"] = ("partners", "Partners · Mazruns", hero(
  "finish-prague.jpg","50% 12%","partners.crumb","Partners",
  '<span data-t="partners.title">Wie loopt mee</span>',None,None,
  "partners.lede","Schoenen, kledij, voeding, verzekering, kilometers. Elke partner krijgt hier een plek, en een plek in de vlog van onderweg.",
  '<a class="btn fill" href="contact.html" data-t="partners.cta">Word partner</a>',short=True) + '''
<section class="band"><div class="wrap stack lg">
  <a class="mainsponsor" id="mainSponsor" target="_blank" rel="noopener" hidden></a>
  <div class="logos" id="logos"></div>
</div></section>
<section class="band alt"><div class="wrap stack lg">
  <div class="stack"><p class="label" data-t="partners.why">Waarom bedrijven meelopen</p><p class="lede" data-t="partners.why.p"></p></div>
  <h2 data-t="partners.how">Hoe je kunt meelopen</h2>
  <div class="steps">
    <div class="card"><span class="pill accent">01</span><h3 data-t="ptier.1">Hoofdpartner</h3><p class="s" data-t="ptier.1.p"></p></div>
    <div class="card"><span class="pill accent">02</span><h3 data-t="ptier.2">Etappepartner</h3><p class="s" data-t="ptier.2.p"></p></div>
    <div class="card"><span class="pill accent">03</span><h3 data-t="ptier.3">In natura</h3><p class="s" data-t="ptier.3.p"></p></div>
  </div>
  <div><a class="btn fill" href="contact.html" data-t="partners.contact">Neem contact op</a></div>
</div></section>
''')

PAGES["steun"] = ("steun", "Steun · Eigen Koers · Mazruns", hero(
  "sand-kick.jpg","60% 22%","fund.crumb","Steun",
  '<span data-t="fund.title">Koop een kilometer</span>',None,None,
  "fund.lede","Elke kilometer van Eigen Koers is € 12 waard. Daarvan gaat € 10 naar Casa Legal en € 2 naar de tocht.","",short=True,credit="Marathon des Sables") + f'''
<section class="band"><div class="wrap give">
  <div class="give-meter">
    <p class="label" data-t="fund.meter">Samen naar € 60.000</p>
    <h2 data-t="fund.meter.h">Elke kilometer telt.</h2>
    <div class="meter big" aria-hidden="true"><i id="meterBar"></i><s id="meterPend"></s><b id="meterAdd"></b><span class="tag" id="meterTag"></span></div>
    <div class="amounts big"><span><strong id="raised">€ 0</strong> <span data-t="fund.raised">ingezameld</span></span><span id="goal" data-t="fund.goal">doel € 60.000</span></div>
    <p class="note" id="kmDone"></p>
    <p class="note pend-note" id="pendNote" hidden></p>
  </div>
  <div class="give-card">
    <p class="label" data-t="fund.your">Jouw bijdrage</p>
    <div class="give-out"><span class="amt" id="giveAmt">€ 120</span><span class="kms" id="giveKm">10 kilometer</span></div>
    <input type="range" class="give-range" id="giveRange" min="0" max="100" step="0.1" value="4.5" aria-label="Kies je bedrag">
    <div class="range-ends"><span id="rangeMin">€ 12</span><span id="rangeMax">€ 6.000</span></div>
    <p class="give-split" id="giveSplit"></p>
    <a class="btn fill accent" id="giveBtn" href="#giveForm">Steun</a>
    <p class="note" id="payNote" data-t="fund.note">De betaalpagina volgt binnenkort.</p>
    <form class="form give-form" id="giveForm" hidden>
      <label><span data-t="form.name">Naam</span><input id="g-name" name="name" autocomplete="name" maxlength="60"></label>
      <label><span data-t="form.email">E-mail</span><input id="g-email" name="email" type="email" autocomplete="email"></label>
      <label class="check"><input type="checkbox" id="g-news"><span data-t="fund.form.news">Ik wil de nieuwsbrief van Eigen Koers ontvangen.</span></label>
      <p class="note" data-t="fund.form.privacy">We bewaren je naam en e-mailadres om bij te houden wie Eigen Koers steunt.</p>
      <div><button class="btn fill accent" type="submit" data-t="fund.form.btn">Toon de QR-code</button></div>
    </form>
    <div class="give-pay" id="givePay" hidden>
      <p class="label only-desk" data-t="fund.pay">Scan met je bankapp</p>
      <p class="label only-gsm pay-gsm" data-t="fund.pay.gsm">Overschrijven in je bankapp</p>
      <p class="note only-gsm qr-note" data-t="fund.pay.qr">Op een ander toestel? Scan deze code met je bankapp.</p>
      <div class="give-qr" id="giveQr" role="img" aria-label="QR-code"></div>
      <dl class="give-data">
        <div><dt data-t="fund.pay.amt">Bedrag</dt><dd id="payAmt"></dd></div>
        <div><dt data-t="fund.pay.to">Begunstigde</dt><dd id="payTo"></dd></div>
        <div><dt data-t="fund.pay.iban">Rekeningnummer</dt><dd><span id="payIban"></span> <button type="button" class="copy" data-copy="payIban" data-t="fund.pay.copy">Kopieer</button></dd></div>
        <div><dt data-t="fund.pay.msg">Mededeling</dt><dd><span id="payMsg"></span> <button type="button" class="copy" data-copy="payMsg" data-t="fund.pay.copy">Kopieer</button></dd></div>
      </dl>
      <p class="note" data-t="fund.pay.where">Je gift komt op de rekening van Eigen Koers. Daarvan storten we € 10 per kilometer door naar Casa Legal.</p>
      <p class="note" data-t="fund.pay.thanks">Dank je wel. Zodra je gift binnen is, zie je ze in de meter.</p>
    </div>
  </div>
</div></section>
<section class="band alt"><div class="wrap stack lg">
  <div class="head"><div class="stack"><p class="label" data-t="fund.split">Waar je bijdrage naartoe gaat</p><h2 data-t="fund.split.h">€ 12 per kilometer</h2></div></div>
  <div class="km-split">
    <div class="coins" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i class="r"></i><i class="r"></i></div>
    <div class="split cl"><div><b>€ 10</b><span data-t="fund.split.b">naar Casa Legal</span><small data-t="fund.split.b.t">€ 50.000 in totaal</small></div><div><b>€ 2</b><span data-t="fund.split.a">naar de tocht</span><small data-t="fund.split.a.t">€ 10.000 in totaal, voor een deel van de kosten onderweg</small></div></div>
  </div>
  <p class="note" data-t="fund.split.note">5.000 kilometer × € 12 = € 60.000</p>
</div></section>
<section class="band"><div class="wrap cl-wrap">
  <div class="stack">
    <p class="label" data-t="fund.cl">Het goede doel</p>
    <h2 data-t="fund.cl.h">Casa Legal: alle hulp onder één dak</h2>
    <p class="lede" data-t="fund.cl.p1">Casa Legal is een innoverende vzw met een holistische aanpak. Het is een one-stop shop voor juridische hulp op verschillende domeinen en psychosociale ondersteuning.</p>
    <p data-t="fund.cl.p2">Voor mensen in een kwetsbare situatie verlaagt dat de drempel enorm. Ze moeten niet van loket naar loket, en hun verhaal niet telkens opnieuw doen. Op één plek krijgen ze juridische hulp, en de steun die ze nodig hebben om hun leven op te bouwen.</p>
    <p data-t="fund.cl.p3">De holistische aanpak is zo vernieuwend dat ze wetenschappelijk onderzocht wordt. In het project Scala Legal (2025 tot 2028) bestuderen onderzoekers van de ULB en UCLouvain welke impact de werking van Casa Legal heeft, en hoe ze ook elders kan werken.</p>
    <a class="link" href="https://casalegal.be" target="_blank" rel="noopener" data-t="fund.cl.more">Lees hier meer over Casa Legal</a>
  </div>
  <div class="roof">
    <a class="cl-logo" href="https://casalegal.be" target="_blank" rel="noopener"><img src="assets/img/casa-legal-logo.png" alt="Casa Legal" width="321" height="236" loading="lazy"></a>
    <p class="label" data-t="fund.cl.roof">Onder één dak</p>
    <ul>
      <li><b data-t="fund.cl.r1">Advocaten</b><span data-t="fund.cl.r1.t">met verschillende expertises</span></li>
      <li><b data-t="fund.cl.r2">Maatschappelijk werkers</b><span data-t="fund.cl.r2.t">voor alles wat rond een dossier speelt</span></li>
      <li><b data-t="fund.cl.r3">Psychologen</b><span data-t="fund.cl.r3.t">voor wat iemand met zich meedraagt</span></li>
    </ul>
  </div>
</div></section>
<section class="band alt"><div class="wrap">
  <div class="prose">
    <p class="label" data-t="fund.why">Waarom Casa Legal</p>
    <h2 data-t="fund.why.h">Hulp die hij bij toeval vond</h2>
    <p data-t="fund.why.p1">Toen Maziar hoorde dat hij het land moest verlaten, ging hij in het justitiepaleis op zoek naar iemand die hem kon helpen. Puur toevallig kende de persoon die hij aansprak een advocaat vreemdelingenrecht. Diens kantoor was in Dendermonde, niet makkelijk te bereiken voor Maziar. De advocaat hielp hem om beroep aan te tekenen.</p>
    <p data-t="fund.why.p2">Maziar had geluk. Voor sommige mensen duurt het jaren voor ze de juiste hulp vinden, anderen vinden ze nooit. Juridische hulp vond hij dus bij toeval. Psychosociale ondersteuning tijdens die lange procedure had hij niet.</p>
    <p data-t="fund.why.p3">Casa Legal biedt precies wat Maziar toen gemist heeft: toegankelijke juridische en psychosociale hulp onder één dak. Advocaten, maatschappelijk werkers en psychologen werken er samen.</p>
    <p data-t="fund.why.p4">Wie hulp nodig heeft, zou niet op toeval moeten rekenen om ze te vinden. Juridische hulp is een basisrecht dat in België is opgenomen in de Grondwet.</p>
    <a class="link" href="https://casalegal.be" target="_blank" rel="noopener" data-t="fund.cl.more">Lees hier meer over Casa Legal</a>
  </div>
</div></section>
<section class="band dark wine"><div class="wrap quote">
  <blockquote class="long" data-t="fund.quote">Ik geloof dat één persoon het verschil kan maken. Een advocaat veranderde mijn leven. Jouw bijdrage, hoe klein of groot ook, maakt een wezenlijk verschil voor mensen in een kwetsbare situatie.</blockquote>
  <cite data-t="story.cite">Maziar</cite>
</div></section>
<script src="assets/qrcode.js"></script>
<section class="band alt"><div class="wrap stack lg">
  <p class="label" data-t="fund.faq">Vragen</p>
  <div>
    <details><summary data-t="ffaq.q1"></summary><p data-t="ffaq.a1"></p></details>
    <details><summary data-t="ffaq.q2"></summary><p data-t="ffaq.a2"></p></details>
    <details><summary data-t="ffaq.q3"></summary><p data-t="ffaq.a3"></p></details>
  </div>
</div></section>
''')

PAGES["shop"] = ("shop", "Shop · Mazruns", hero(
  "veg-board.jpg","50% 50%","shop.crumb","Shop",
  '<span data-t="shop.title">Neem iets mee</span>',None,None,
  "shop.lede","Elke aankoop steunt de tocht. Het assortiment en de prijzen zijn voorlopig.","",short=True,credit="Elke Smit Photography") + '''
<section class="band"><div class="wrap stack lg">
  <div class="tiles four" id="products"></div>
  <p class="note" data-t="shop.ship"></p>
</div></section>
''' + NEWS)

PAGES["contact"] = ("contact", "Contact · Mazruns", hero(
  "beach.jpg","50% 50%","contact.crumb","Contact",
  '<span data-t="contact.title">Loop mee</span>',None,None,
  "contact.lede","Pers, partners, en lopers die een stuk van de route willen meelopen.","",short=True) + '''
<section class="band"><div class="wrap two" style="display:grid;gap:3rem">
  <form class="form" id="contactForm">
    <label><span data-t="form.name">Naam</span><input id="f-name" name="name" required></label>
    <label><span data-t="form.email">E-mail</span><input id="f-email" name="email" type="email" required></label>
    <label><span data-t="form.why">Waarvoor</span><select id="f-why" name="why">
      <option data-t="form.o1">Pers</option><option data-t="form.o2">Partner</option><option data-t="form.o3">Een stuk meelopen</option><option data-t="form.o4">Iets anders</option></select></label>
    <label><span data-t="form.msg">Bericht</span><textarea id="f-msg" name="msg" required></textarea></label>
    <div><button class="btn fill" type="submit" data-t="form.send">Verstuur</button></div>
    <p class="toast" id="formToast" hidden></p>
  </form>
  <div class="stack lg">
    <div class="card"><span class="pill">PDF</span><h3 data-t="contact.press">Perskit</h3><p class="s" data-t="contact.press.p"></p><span class="link muted" data-t="shop.soon.long"></span></div>
    <div class="card"><span class="pill">Instagram</span><p><a href="https://www.instagram.com/maz.runs/">@maz.runs</a> · <a href="https://www.instagram.com/lifebar_be/">@lifebar_be</a></p></div>
  </div>
</div></section>
''')

# ---------------------------------------------------------------------------
# Output
#   python3 build.py            -> standalone website (full HTML documents), for hosting
#   python3 build.py --artifact -> preview version for the Claude artifact (index without skeleton)
# Set LAUNCHED = True on launch day: removes the "noindex" so search engines may list the site.
# ---------------------------------------------------------------------------
import sys, hashlib
# Elke versie van css/js krijgt een eigen adres (?v=...), zodat browsers na een wijziging
# meteen de nieuwe versie laden in plaats van een oude uit hun cache.
def versioned(path):
    with open(os.path.join(OUT, path), "rb") as f:
        return path + "?v=" + hashlib.sha1(f.read()).hexdigest()[:8]
CSS, CONTENT_JS, SITE_JS = versioned("assets/site.css"), versioned("assets/content.js"), versioned("assets/site.js")

LAUNCHED = True
SITE_URL = "https://mazruns.be"
DESCRIPTION = "Ooit moest Maziar Toghraie vluchten uit Iran. Met Eigen Koers loopt hij vanaf 1 maart 2027 terug: van Leuven naar Iran, elke dag een marathon."
ARTIFACT = "--artifact" in sys.argv

def head(title, is_index, file):
    common = f"""<title>{title}</title>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{CSS}">"""
    if ARTIFACT:
        common = '<meta name="claude:viewport-fit-sides" content="cover">\n' + common
        if is_index:
            return common
    hidden = not LAUNCHED or (file == "shop.html" and not SHOP_OPEN)
    robots = '<meta name="robots" content="noindex">\n' if hidden else ""
    url = SITE_URL + "/" + ("" if file == "index.html" else file)
    return f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{robots}<meta name="description" content="{DESCRIPTION}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{DESCRIPTION}">
<meta property="og:image" content="{SITE_URL}/assets/img/hero-dunes.jpg">
<meta property="og:url" content="{url}">
<link rel="icon" href="assets/img/favicon.ico" sizes="48x48">
<link rel="icon" href="assets/img/favicon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
{common}
</head>"""

# robots.txt en sitemap.xml, enkel zinvol na de lancering
if LAUNCHED and not ARTIFACT:
    with open(os.path.join(OUT,"robots.txt"),"w") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /admin/\nSitemap: {SITE_URL}/sitemap.xml\n")
    with open(os.path.join(OUT,"sitemap.xml"),"w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for name in PAGES:
            if name == "shop" and not SHOP_OPEN: continue
            f.write(f"  <url><loc>{SITE_URL}/{'' if name=='index' else name}</loc></url>\n")
        f.write("</urlset>\n")

for name,(pid,title,body) in PAGES.items():
    is_index = name=="index"
    file = name+".html"
    bare = ARTIFACT and is_index
    html = head(title,is_index,file) + f"""
<body data-page="{pid}">
<header class="nav" id="hdr"></header>
<main>
{body}
</main>
<footer id="ftr"></footer>
<script src="{CONTENT_JS}"></script>
<script src="{SITE_JS}"></script>
</body>""" + ("" if bare else "\n</html>\n")
    if bare:
        html = html.replace('<body data-page="home">','').replace('</body>','')
        html = html.replace(f'<script src="{CONTENT_JS}"></script>',f'<script>document.body.dataset.page="home";</script>\n<script src="{CONTENT_JS}"></script>')
    with open(os.path.join(OUT, file),"w") as f: f.write(html)
    print("wrote", file, len(html), "(artifact)" if ARTIFACT else "(site)")
