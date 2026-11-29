"""Bausteine im Gestaltungssystem v2 (ruhig, hell, große Typografie, abgerundete Kacheln).
Jede Funktion liefert einen fertigen HTML-Block; seiten.py legt Reihenfolge und Inhalt fest.
{PRE} wird im Rahmen durch den relativen Pfad zur Wurzel ersetzt."""
from kern import D, TEL, MAIL, ADR, OSM, GMAPS, esc, ph, lade, werbe_check, zeiten_tabelle, zeiten_kurz, PH


def foto(text, cls=""):
    """Ruhige Bildfläche mit Beschriftung für ein künftiges echtes Foto. Kein Stock, keine KI."""
    PH.append("Foto (mit Rechten und Einwilligung): " + text)
    return (f'<figure class="bild {cls}"><div class="bild-flaeche" role="img" aria-label="Platzhalter für ein Foto: {esc(text)}">'
            f'<span class="bild-label">Foto folgt</span><span class="bild-text">{esc(text)}</span></div></figure>')


def brillen_grafik(cls=""):
    """Eigene Liniengrafik einer Brille."""
    return f'''<svg class="brillen-grafik {cls}" viewBox="0 0 400 160" aria-hidden="true" focusable="false">
<path d="M18 62 C18 38 40 30 92 30 C146 30 168 38 168 66 C168 104 146 126 100 126 C52 126 18 104 18 62 Z" fill="none" stroke="currentColor" stroke-width="4"/>
<path d="M232 66 C232 38 254 30 308 30 C360 30 382 38 382 62 C382 104 348 126 300 126 C254 126 232 104 232 66 Z" fill="none" stroke="currentColor" stroke-width="4"/>
<path d="M168 58 C184 44 216 44 232 58" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>
<path d="M18 52 L2 44 M382 52 L398 44" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>
</svg>'''


def seitenkopf(h1, lead="", eyebrow="", crumbs=None, pre="../"):
    bc = ""
    if crumbs:
        trail = f'<li><a href="{pre}">Startseite</a></li>' + "".join(f'<li><a href="{pre}{p}">{n}</a></li>' for p, n in crumbs[:-1])
        trail += f'<li><span aria-current="page">{crumbs[-1][1]}</span></li>'
        bc = f'<nav class="brotkrumen" aria-label="Brotkrumen"><ol>{trail}</ol></nav>'
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    ld = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<header class="seitenkopf"><div class="wrap">{bc}{eb}<h1>{h1}</h1>{ld}</div></header>'


def aktionen(pre, klein=False, hell=False, zentriert=False):
    z = " zentriert" if zentriert else ""
    linie = "pill-linie-hell" if hell else "pill-linie"
    return (f'<div class="aktionen{z}"><a class="pill pill-rot" href="{pre}termin/">Termin vereinbaren</a>'
            f'<a class="pill {linie}" href="tel:{D["telefon_link"]}">Anrufen: {D["telefon_anzeige"]}</a></div>'
            f'<p class="aktionen-links{z}"><a class="link-pfeil" href="{pre}kontakt/#anfahrt">Anfahrt</a>'
            f'<a class="link-pfeil" href="{pre}sehtest/">Sehtest und Beratung</a></p>')


def hero_start():
    return f'''<section class="hero" aria-labelledby="titel">
<div class="wrap hero-text">
  <p class="eyebrow">Schärfer geht's nicht!</p>
  <h1 id="titel">Ihr Optiker in Ochsenhausen.</h1>
  <p class="hero-sub">Brillen mit Stil. Beratung mit Zeit.</p>
  {aktionen("./", zentriert=True)}
</div>
<div class="wrap-breit">
  <figure class="bild bild-hero"><div class="bild-flaeche" role="img" aria-label="Platzhalter für das Startbild: eigenes Foto vom Laden am Marktplatz 37">
    {brillen_grafik()}<span class="bild-label">Foto folgt</span><span class="bild-text">Startbild: Ihr Laden am Marktplatz 37, innen oder in der Werkstatt</span></div></figure>
  <p class="hero-ph">{ph("Startbild als eigenes Foto liefern; Claim Schärfer geht's nicht! von der heutigen Startseite bestätigen.")}</p>
</div>
</section>'''


def kurzinfo_band(pre):
    return ""


def kopf_zentral(h_id, eyebrow, titel, sub="", dunkel=False):
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    sb = f'<p class="kopf-sub">{sub}</p>' if sub else ""
    return f'<div class="kopf-zentral">{eb}<h2 id="{h_id}">{titel}</h2>{sb}</div>'


def marken_wand(pre, voll=False):
    m = lade("marken.json", {}).get("marken", [])
    weitere = lade("marken.json", {}).get("weitere", [])
    items = ""
    for i, x in enumerate(m):
        werbe_check("Marke " + x["name"], x.get("stil"))
        items += f'<li class="marke-kachel m{i % 6}"><span class="m-name">{esc(x["name"])}</span><span class="m-stil">{esc(x.get("stil"))}</span></li>'
    if voll:
        kopf = kopf_zentral("marken-h", "Kollektionen", "Ausgewählte Marken.", "Sechs Marken stellen wir hier vor. Viele weitere probieren Sie am besten bei uns auf.")
        w = ('<div class="weitere"><h3>Außerdem im Sortiment</h3><ul class="chips">' + "".join(f"<li>{esc(n)}</li>" for n in weitere) + "</ul></div>")
        mehr = ""
    else:
        kopf = kopf_zentral("marken-h", "Brillenmode", "Fassungen, die man gern trägt.", "Von zeitlos bis auffällig. Wir zeigen Ihnen, was zu Gesicht, Alltag und Stil passt.")
        w = f'<p class="weitere-kurz">Außerdem {esc(", ".join(weitere[:7]))} und viele mehr.</p>'
        mehr = f'<p class="zentriert-p"><a class="link-pfeil" href="{pre}brillen/">Alle Marken ansehen</a></p>'
    hinweis = ph("Aktuelle Markenauswahl bestätigen. Markenlogos nur mit Freigabe der Hersteller; bis dahin als Schriftzug.")
    return f'''<section class="kapitel grau" aria-labelledby="marken-h">
<div class="wrap">
  {kopf}
  {foto("Fassungswand im Geschäft, Brillen im Detail", "bild-breit")}
  <ul class="marken">{items}</ul>
  {w}{mehr}
  <p class="klein zentriert-p">{hinweis}</p>
</div>
</section>'''


LEISTUNGEN = [
    ("sehtest/", "3-D-Augenglasbestimmung", "Ihre genauen Werte, gemessen mit einem modernen 3-D-Messsystem. Die Grundlage für Gläser, mit denen Sie entspannt sehen."),
    ("sehtest/#fuehrerschein", "Führerschein-Sehtest", "Amtlich zugelassene Sehteststelle. Ausweis mitbringen, fertig."),
    ("kontaktlinsen/", "Kontaktlinsen", "Anpassen, Probetragen, Nachbestellen."),
    ("kinderbrillen/", "Kinderbrillen", "Leicht, sicher und vom Kind mit ausgesucht."),
    ("low-vision/", "Low Vision", "Beratung und Sehhilfen bei Sehbehinderung."),
    ("service/", "Eigene Werkstatt", "Fertigen, anpassen, reparieren. Direkt bei uns im Haus."),
    ("kinderbrillen/#kasse-h", "Myopie-Management", "MYOPIE"),
]


def leistungen_raster(pre, titel="Alles für gutes Sehen. Unter einem Dach."):
    lis = ""
    for i, (p, t, b) in enumerate(LEISTUNGEN):
        cls = f"b{i}"
        if b == "MYOPIE":
            lis += (f'<li class="bento-kachel {cls}"><h3>{t}</h3><p>{ph("Wird Myopie-Management angeboten, etwa spezielle Gläser oder Kontaktlinsen gegen fortschreitende Kurzsichtigkeit bei Kindern? Auf wahl-optik.de nicht belegt; nur nennen, wenn ja.")}</p></li>')
            continue
        bild = foto("Messplatz der 3-D-Augenglasbestimmung", "bild-kachel") if i == 0 else ""
        lis += (f'<li class="bento-kachel {cls}"><h3><a href="{pre}{p}">{t}</a></h3><p>{b}</p>'
                f'<p class="kachel-mehr" aria-hidden="true">Mehr erfahren</p>{bild}</li>')
    return f'''<section class="kapitel" aria-labelledby="leistungen-h">
<div class="wrap">
  {kopf_zentral("leistungen-h", "Leistungen", titel)}
  <ul class="bento">{lis}</ul>
</div>
</section>'''


def angebote_raster(pre, startseite=True):
    d = lade("angebote.json", {}) or {}
    karten = ""
    for a in [x for x in d.get("angebote", []) if x.get("aktiv", True)]:
        werbe_check("Angebot", " ".join(str(a.get(k, "")) for k in ("titel", "text", "bedingungen")))
        if any(a.get(k) for k in ("titel", "text", "gueltig_bis", "bedingungen")):
            t, tx = esc(a.get("titel")), f'<p>{esc(a.get("text"))}</p>'
            meta = (f'Gültig bis {esc(a["gueltig_bis"])}' if a.get("gueltig_bis") else ph("Laufzeit")) + " · " + (esc(a["bedingungen"]) if a.get("bedingungen") else ph("Bedingungen"))
        else:
            t = esc(a.get("beispiel", "Aktion"))
            tx = "<p>" + ph("Echte Aktion statt Beispiel: Anlass (zum Beispiel Schulstart, Sommer, neue Kollektion), Titel, Preis oder Vorteil, Laufzeit und Bedingungen") + "</p>"
            meta = "Laufzeit und Bedingungen folgen"
        karten += f'<li class="angebot"><p class="angebot-label">Aktion</p><h3>{t}</h3>{tx}<p class="angebot-meta">{meta}</p></li>'
    ein = esc(d["einleitung"]) if d.get("einleitung") else "Wechselnde Aktionen rund um Brille, Sonnenbrille und Kontaktlinse. Fragen Sie auch im Geschäft nach."
    mehr = f'<p class="zentriert-p"><a class="link-pfeil" href="{pre}angebote/">Alle Angebote</a></p>' if startseite else ""
    titel = "Aktuelle Angebote." if startseite else "Aktionen im Moment."
    return f'''<section class="kapitel grau" aria-labelledby="angebote-h">
<div class="wrap">
  {kopf_zentral("angebote-h", "Angebote", titel, ein)}
  <ul class="angebote">{karten}</ul>
  {mehr}
</div>
</section>'''


def abgrenzung():
    punkte = [
        ("Inhabergeführt", f"Inhaber ist {esc(D['inhaber_beruf'])} Alfred Wahl. Ein Familienbetrieb, kein Filialnetz."),
        ("Fachleute", "Es beraten ausgebildete Augenoptikerinnen, Augenoptiker und Meister."),
        ("Werkstatt im Haus", "Ihre Brille wird bei uns gefertigt, angepasst und gepflegt."),
        ("Zeit für Sie", "Erst zuhören, dann zeigen. Ohne Zeitdruck."),
    ]
    lis = "".join(f'<li><h3>{t}</h3><p>{b}</p></li>' for t, b in punkte)
    return f'''<section class="kapitel dunkel" aria-labelledby="warum-h">
<div class="wrap">
  {kopf_zentral("warum-h", "Seit 1989 in Ochsenhausen", "Persönlich beraten.<br>Im eigenen Haus gefertigt.", "Bei uns beraten Sie die Menschen, die Ihre Brille auch fertigen und anpassen.")}
  <ul class="warum">{lis}</ul>
  <div class="team-bilder">{foto("Alfred Wahl im Geschäft, nur mit Einwilligung", "bild-dunkel")}{foto("Florentina Wahl, Augenoptikermeisterin, nur mit Einwilligung", "bild-dunkel")}</div>
  <p class="zentriert-p klein-hell">{ph("Rolle von Florentina Wahl und weitere Teammitglieder mit Name und Rolle, nur mit Einwilligung")}</p>
  <p class="zentriert-p"><a class="link-pfeil" href="{{PRE}}ueber-uns/">Über uns</a></p>
</div>
</section>'''


def service_versprechen(pre, kurz=True):
    eintraege = [
        ("Zufriedenheitsgarantie", "Jede Brille bekommen Sie bei uns mit Zufriedenheitsgarantie. " + ph("Bedingungen der Zufriedenheitsgarantie, zum Beispiel Zeitraum und Umfang")),
        ("Service-Zertifikat", "50 Prozent Preisvorteil, wenn Ihre bei uns gekaufte Brille ab 100 Euro innerhalb von 24 Monaten verloren geht oder beschädigt wird. Bei gleicher Sehstärke, ausgenommen Sonnenbrillen und Aktionsware. Die Unterlagen erhalten Sie mit Ihrer Servicemappe."),
        ("Brillen-Check kostenlos", "Ultraschallreinigung, Inspektion, Kontrolle des Sitzes, anatomische Anpassung und bei Bedarf neue Pads."),
    ]
    siegel = "" if kurz else '<div class="siegel-feld">' + ph("Siegel Einfach Gut Sehen: Gilt die Teilnahme noch? Wenn ja, Logo-Datei, Nutzungsbedingungen und ein Satz, wofür das Siegel steht.", block=True) + "</div>"
    return f'''<section class="kapitel grau" aria-labelledby="versprechen-h">
<div class="wrap">
  {kopf_zentral("versprechen-h", "Unser Versprechen", "Service, der nach dem Kauf weitergeht.", ph("Sind Zufriedenheitsgarantie, Service-Zertifikat und kostenloser Brillen-Check in dieser Form noch aktuell?"))}
  {liste_linien(eintraege, spalten=3)}
  {siegel}
</div>
</section>'''


def lokal_block(pre, h_id="besuch-h", titel="Besuchen Sie uns am Marktplatz."):
    return f'''<section class="kapitel" aria-labelledby="{h_id}">
<div class="wrap">
  {kopf_zentral(h_id, "Besuch", titel, "Mitten in Ochsenhausen, gut erreichbar aus Biberach, Laupheim und Umgebung.")}
  <ul class="besuch">
    <li class="besuch-kachel"><h3>Öffnungszeiten</h3>{zeiten_tabelle()}</li>
    <li class="besuch-kachel" id="anfahrt-kurz"><h3>Anfahrt</h3><address>{ADR}</address><p><a class="link-pfeil" href="{OSM}" rel="noopener">Route mit OpenStreetMap<span class="sr-only"> (externe Website)</span></a><br><a class="link-pfeil" href="{GMAPS}" rel="noopener">Route mit Google Maps<span class="sr-only"> (externe Website)</span></a></p></li>
    <li class="besuch-kachel"><h3>Kontakt</h3><p class="gross">{TEL}</p><p>{MAIL}</p><p><a class="pill pill-rot pill-klein" href="{pre}termin/">Termin vereinbaren</a></p></li>
  </ul>
  <p class="klein zentriert-p">{ph("Einzugsgebiet bestätigen; Parken in der Nähe und Barrierefreiheit des Eingangs (Stufen, Türbreite)")}</p>
  <p class="klein zentriert-p">{ph("Google-Bewertung als Text ohne Widget: Schnitt, Anzahl, Stand-Datum und Link, nach Prüfung im Profil selbst")}</p>
</div>
</section>'''


def cta_band(pre, titel="Ihre neue Brille beginnt mit einem Gespräch.", text="Kommen Sie vorbei, rufen Sie an oder vereinbaren Sie einen Termin."):
    return f'''<section class="kapitel grau abschluss" aria-labelledby="cta-h">
<div class="wrap">
  {kopf_zentral("cta-h", "", titel, text)}
  {aktionen(pre, zentriert=True)}
</div>
</section>'''


def liste_linien(eintraege, spalten=2):
    return (f'<ul class="kacheln k{spalten}">' + "".join(
        f'<li class="kachel"><h3>{t}</h3>{b if b.startswith("<") else "<p>" + b + "</p>"}</li>' for t, b in eintraege) + "</ul>")


def text_abschnitt(h_id, titel, inhalt, eyebrow="", hell=False, seite=None):
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    rechts = f'<aside class="kapitel-seite">{seite}</aside>' if seite else ""
    cls = " mit-seite" if seite else ""
    return f'''<section class="kapitel{" grau" if hell else ""}" aria-labelledby="{h_id}">
<div class="wrap">
  <div class="kapitel-kopf">{eb}<h2 id="{h_id}">{titel}</h2></div>
  <div class="kapitel-inhalt{cls}"><div class="fliesstext">{inhalt}</div>{rechts}</div>
</div>
</section>'''


def team_teaser(pre):
    return ""
