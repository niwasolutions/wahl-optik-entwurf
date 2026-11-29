"""Wiederverwendbare Sektionen. Jede Funktion liefert einen fertigen HTML-Block.
So lassen sich Reihenfolge und Gestaltung je Seite leicht tauschen (siehe seiten.py).
{PRE} wird im Rahmen durch den relativen Pfad zur Wurzel ersetzt."""
from kern import D, TEL, MAIL, ADR, OSM, GMAPS, esc, ph, lade, werbe_check, zeiten_tabelle, zeiten_kurz


def foto(text, cls=""):
    """Gestaltete Fläche statt Foto. Keine Stock- oder KI-Bilder."""
    from kern import PH
    PH.append("Foto (mit Rechten und Einwilligung): " + text)
    return (f'<figure class="foto {cls}"><div class="foto-flaeche" role="img" aria-label="Platzhalter für ein Foto: {esc(text)}">'
            f'<span class="foto-marke" aria-hidden="true">Foto folgt</span></div>'
            f'<figcaption>Foto folgt: {esc(text)}</figcaption></figure>')


def brillen_grafik(cls=""):
    """Eigene schlichte Liniengrafik einer Brille (kein Foto, keine KI)."""
    return f'''<svg class="brillen-grafik {cls}" viewBox="0 0 400 160" aria-hidden="true" focusable="false">
<path d="M18 62 C18 38 40 30 92 30 C146 30 168 38 168 66 C168 104 146 126 100 126 C52 126 18 104 18 62 Z" fill="none" stroke="currentColor" stroke-width="7"/>
<path d="M232 66 C232 38 254 30 308 30 C360 30 382 38 382 62 C382 104 348 126 300 126 C254 126 232 104 232 66 Z" fill="none" stroke="currentColor" stroke-width="7"/>
<path d="M168 58 C184 44 216 44 232 58" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round"/>
<path d="M18 52 L2 44 M382 52 L398 44" stroke="currentColor" stroke-width="7" stroke-linecap="round"/>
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


def aktionen(pre, klein=False, hell=False):
    linie = "btn-linie-hell" if hell else "btn-linie"
    return (f'<div class="aktionen"><a class="btn btn-rot" href="{pre}termin/">Termin für Sehtest und Beratung</a>'
            f'<a class="btn {linie}" href="tel:{D["telefon_link"]}">Anrufen: {D["telefon_anzeige"]}</a>'
            f'<a class="btn {linie}" href="{pre}kontakt/#anfahrt">Anfahrt</a></div>')


def hero_start():
    return f'''<section class="hero" aria-labelledby="titel">
<div class="wrap hero-raster">
  <div class="hero-text">
    <p class="eyebrow">Schärfer geht's nicht!</p>
    <h1 id="titel"><span class="h1-ort">Wahl Optik, Ihr Optiker in Ochsenhausen</span> Brillen mit Stil.<br><span class="rot">Beratung mit Zeit.</span></h1>
    <p class="lead">Ausgesuchte Fassungen, präzise Gläser aus der eigenen Werkstatt und eine Beratung, die sich nach Ihnen richtet. Für Ochsenhausen, Biberach, Laupheim und Umgebung.</p>
    {aktionen("./")}
  </div>
  <div class="hero-bild">
    {brillen_grafik()}
    <dl class="hero-fakten">
      <div><dt>Seit</dt><dd>{esc(D["seit_ochsenhausen"])} in Ochsenhausen</dd></div>
      <div><dt>Werkstatt</dt><dd>im eigenen Haus</dd></div>
      <div><dt>Sehtest</dt><dd>auch für den Führerschein</dd></div>
    </dl>
    <p class="hero-ph">{ph("Startbild: eigenes Foto vom Laden am Marktplatz 37, innen oder Werkstatt. Bis dahin diese Fläche ohne Ersatzfoto. Claim Schärfer geht's nicht! von der heutigen Startseite bestätigen.")}</p>
  </div>
</div>
</section>'''


def kurzinfo_band(pre):
    return f'''<section class="kurzband" aria-label="Öffnungszeiten und Kontakt">
<div class="wrap kurzband-raster">
  <div><p class="kb-t">Öffnungszeiten</p><p>{zeiten_kurz()}</p></div>
  <div><p class="kb-t">Anrufen</p><p class="kb-gross">{TEL}</p></div>
  <div><p class="kb-t">Sie finden uns</p><p>{D["strasse"]}, {D["plz"]} {D["ort"]}<br><a href="{pre}kontakt/#anfahrt">Anfahrt und Parken</a></p></div>
</div>
</section>'''


def marken_wand(pre, voll=False):
    m = lade("marken.json", {}).get("marken", [])
    items = ""
    for i, x in enumerate(m):
        werbe_check("Marke " + x["name"], x.get("stil"))
        items += f'<li class="marke-kachel m{i % 6}"><span class="m-name">{esc(x["name"])}</span><span class="m-stil">{esc(x.get("stil"))}</span></li>'
    kopf = '<h2 id="marken-h">Ausgewählte Marken</h2>' if voll else f'''<div class="abschnitt-kopf">
    <p class="eyebrow">Brillenmode</p>
    <h2 id="marken-h">Marken, die man bei uns aufsetzen kann</h2>
    <p>Von zeitlos bis auffällig: Wir zeigen Ihnen, was zu Gesicht, Alltag und Stil passt. Die ganze Auswahl sehen Sie am besten bei uns im Geschäft.</p>
    <p class="mehr"><a href="{pre}brillen/">Brillen und Marken entdecken</a></p>
  </div>'''
    weitere = lade("marken.json", {}).get("weitere", [])
    w_html = ""
    if weitere:
        w_html = ('<h3 class="weitere-h">Außerdem im Sortiment</h3><ul class="weitere-marken">'
                  + "".join(f"<li>{esc(n)}</li>" for n in weitere) + "</ul>") if voll else f'<p class="weitere-kurz">Außerdem: {esc(", ".join(weitere[:8]))} und weitere.</p>'
    hinweis = ph("Aktuelle Markenauswahl bestätigen oder ergänzen. Markenlogos nur mit Freigabe der Hersteller; bis dahin als Schriftzug.")
    attr = 'aria-labelledby="marken-h"'
    return f'''<section class="abschnitt" {attr}>
<div class="wrap {"" if voll else "raster-2"}">
  {kopf}
  <div><ul class="marken{" marken-voll" if voll else ""}">{items}</ul>{w_html}<p class="klein">{hinweis}</p></div>
</div>
</section>'''


LEISTUNGEN = [
    ("sehtest/", "3-D-Augenglasbestimmung", "Mit einem 3-D-Messsystem ermitteln wir Ihre genauen Werte als Grundlage für Ihre Gläser."),
    ("sehtest/#fuehrerschein", "Führerschein-Sehtest", "Amtlich zugelassene Sehteststelle. Bitte Personalausweis oder Reisepass mitbringen."),
    ("service/", "Eigene Werkstatt", "Gefertigt, angepasst und repariert wird direkt bei uns im Haus."),
    ("kontaktlinsen/", "Kontaktlinsen", "Von der ersten Anpassung bis zur regelmäßigen Versorgung, auch zum Probetragen."),
    ("kinderbrillen/", "Kinderbrillen", "Leicht, praktisch und sicher. Ausgesucht gemeinsam mit Ihrem Kind."),
    ("low-vision/", "Low Vision", "Beratung bei Sehbehinderung, mit vergrößernden Sehhilfen und Tipps zur Beleuchtung."),
    ("kinderbrillen/#kasse-h", "Myopie-Management", "MYOPIE"),
]


def leistungen_raster(pre, titel="Was wir für Ihre Augen tun"):
    lis = ""
    for i, (p, t, b) in enumerate(LEISTUNGEN):
        if b == "MYOPIE":
            # Auf wahl-optik.de nicht belegt: nur als Platzhalter, kein Link-Versprechen
            lis += f'<li><div class="l-kachel"><span class="l-nr" aria-hidden="true">{i + 1:02d}</span><span class="l-t l-t-ohne">{t}</span><span class="l-b">{ph("Wird Myopie-Management angeboten, etwa spezielle Gläser oder Kontaktlinsen gegen fortschreitende Kurzsichtigkeit bei Kindern? Nur nennen, wenn ja.")}</span></div></li>'
            continue
        lis += f'<li><a href="{pre}{p}"><span class="l-nr" aria-hidden="true">{i + 1:02d}</span><span class="l-t">{t}</span><span class="l-b">{b}</span></a></li>'

    return f'''<section class="abschnitt abschnitt-hell" aria-labelledby="leistungen-h">
<div class="wrap">
  <p class="eyebrow">Leistungen</p>
  <h2 id="leistungen-h">{titel}</h2>
  <ol class="leistungen">{lis}</ol>
</div>
</section>'''


def angebote_raster(pre, startseite=True):
    d = lade("angebote.json", {}) or {}
    karten = ""
    for a in [x for x in d.get("angebote", []) if x.get("aktiv", True)]:
        werbe_check("Angebot", " ".join(str(a.get(k, "")) for k in ("titel", "text", "bedingungen")))
        if any(a.get(k) for k in ("titel", "text", "gueltig_bis", "bedingungen")):
            t = esc(a.get("titel"))
            tx = f'<p>{esc(a.get("text"))}</p>'
            bis = f'Gültig bis {esc(a["gueltig_bis"])}' if a.get("gueltig_bis") else ph("Laufzeit")
            bed = esc(a["bedingungen"]) if a.get("bedingungen") else ph("Bedingungen")
        else:
            t = esc(a.get("beispiel", "Aktion"))
            tx = "<p>" + ph(f'Echte Aktion statt Beispiel: Anlass (zum Beispiel Schulstart, Sommer, neue Kollektion), Titel, Preis oder Vorteil, Laufzeit und Bedingungen ({esc(a.get("beispiel", ""))})') + "</p>"
            bis, bed = "Laufzeit folgt", "Bedingungen folgen"
        karten += f'<li class="angebot"><p class="a-label">Aktion</p><h3>{t}</h3>{tx}<p class="a-meta">{bis}<br>{bed}</p></li>'
    ein = esc(d["einleitung"]) if d.get("einleitung") else "Wechselnde Aktionen rund um Brille, Sonnenbrille und Kontaktlinse. Fragen Sie auch im Geschäft nach, was gerade läuft."
    mehr = f'<p class="mehr"><a href="{pre}angebote/">Alle Angebote</a></p>' if startseite else ""
    h = '<h2 id="angebote-h">Aktuelle Angebote</h2>' if startseite else '<h2 id="angebote-h">Aktionen im Moment</h2>'
    return f'''<section class="abschnitt abschnitt-rot" aria-labelledby="angebote-h">
<div class="wrap">
  <div class="angebote-kopf"><div><p class="eyebrow eyebrow-hell">Angebote</p>{h}<p>{ein}</p></div>{mehr}</div>
  <ul class="angebote">{karten}</ul>
</div>
</section>'''


def abgrenzung():
    punkte = [
        ("Inhabergeführt", f"Wahl Optik ist ein Familienbetrieb. Inhaber ist {esc(D['inhaber_beruf'])} Alfred Wahl."),
        ("Ausgebildete Fachleute", "Bei uns beraten ausgebildete Augenoptikerinnen, Augenoptiker und Meister."),
        ("Werkstatt im Haus", "Fertigen, anpassen, reparieren: Das erledigen wir direkt vor Ort, mit moderner Ausstattung."),
        ("Zeit für Sie", "Wir nehmen uns Zeit für Ihre Beratung und hören zu, bevor wir Ihnen etwas zeigen."),
    ]
    lis = "".join(f'<li><h3>{t}</h3><p>{b}</p></li>' for t, b in punkte)
    return f'''<section class="abschnitt abschnitt-warum" aria-labelledby="warum-h">
<div class="wrap raster-2">
  <div class="abschnitt-kopf">
    <p class="eyebrow">Warum Wahl Optik</p>
    <h2 id="warum-h">Persönlich beraten, im eigenen Haus gefertigt</h2>
    <p>Bei uns beraten Sie die Menschen, die Ihre Brille auch fertigen und anpassen. Vom ersten Gespräch bis zum Service danach.</p>
    {foto("Florentina und Alfred Wahl im Geschäft, nur mit Einwilligung")}
  </div>
  <ul class="warum">{lis}</ul>
</div>
</section>'''


def service_versprechen(pre, kurz=True):
    eintraege = [
        ("Zufriedenheitsgarantie", "Jede Brille bekommen Sie bei uns mit Zufriedenheitsgarantie. " + ph("Bedingungen der Zufriedenheitsgarantie, zum Beispiel Zeitraum und was sie umfasst")),
        ("Service-Zertifikat", "50 Prozent Preisvorteil, wenn Ihre bei uns gekaufte Brille ab 100 Euro innerhalb von 24 Monaten verloren geht oder beschädigt wird. Gilt bei gleicher Sehstärke, ausgenommen Sonnenbrillen und Aktionsware. Alle Unterlagen erhalten Sie mit Ihrer Servicemappe."),
        ("Brillen-Check kostenlos", "Ultraschallreinigung, Inspektion, Kontrolle des Sitzes, anatomische Anpassung und bei Bedarf neue Pads."),
    ]
    lis = "".join(f'<li><h3>{t}</h3><p>{b}</p></li>' for t, b in eintraege)
    mehr = f'<p class="mehr"><a href="{pre}service/">Werkstatt und Service</a></p>' if kurz else ""
    siegel = "" if kurz else '<div class="siegel-feld">' + ph("Siegel Einfach Gut Sehen: Gilt die Teilnahme noch? Wenn ja, Logo-Datei, Nutzungsbedingungen und ein Satz, wofür das Siegel steht.", block=True) + "</div>"
    return f'''<section class="abschnitt" aria-labelledby="versprechen-h">
<div class="wrap raster-2">
  <div class="abschnitt-kopf"><p class="eyebrow">Unser Versprechen</p><h2 id="versprechen-h">Service, der nach dem Kauf weitergeht</h2>
  <p>{ph("Sind Zufriedenheitsgarantie, Service-Zertifikat und kostenloser Brillen-Check in dieser Form noch aktuell?")}</p>{mehr}</div>
  <div><ul class="liste-linien">{lis}</ul>{siegel}</div>
</div>
</section>'''


def lokal_block(pre, h_id="besuch-h", titel="Am Marktplatz in Ochsenhausen"):
    return f'''<section class="abschnitt" aria-labelledby="{h_id}">
<div class="wrap">
  <p class="eyebrow">Besuch</p>
  <h2 id="{h_id}">{titel}</h2>
  <p class="einleitung">Mitten in der Stadt, gut erreichbar aus Ochsenhausen, Biberach, Laupheim und den Orten im Umkreis. {ph("Einzugsgebiet bestätigen; Parken in der Nähe und Barrierefreiheit des Eingangs (Stufen, Türbreite)")}</p>
  <p class="bewertung">{ph("Google-Bewertung als Text ohne Widget: Schnitt, Anzahl, Stand-Datum und Link zum Google-Profil, nach Prüfung im Profil selbst")}</p>
  <div class="kontakt-raster">
    <div><h3>Adresse</h3><address>{ADR}</address><p><a href="{OSM}" rel="noopener">Route mit OpenStreetMap</a> <span class="klein">(externe Website)</span><br><a href="{GMAPS}" rel="noopener">Route mit Google Maps</a> <span class="klein">(externe Website)</span></p></div>
    <div><h3>Öffnungszeiten</h3>{zeiten_tabelle()}</div>
    <div><h3>Telefon und E-Mail</h3><p class="gross">{TEL}</p><p>{MAIL}</p></div>
    <div><h3>Termin</h3><p>Für eine ausführliche Beratung oder Kontaktlinsen-Anpassung vereinbaren Sie am besten einen Termin.</p><p><a class="btn btn-rot btn-klein" href="{pre}termin/">Termin anfragen</a></p></div>
  </div>
</div>
</section>'''


def cta_band(pre, titel="Ihre neue Brille beginnt mit einem Gespräch", text="Kommen Sie vorbei, rufen Sie an oder fragen Sie einen Termin an. Wir nehmen uns Zeit für Sie."):
    return f'''<section class="cta-band" aria-labelledby="cta-h">
<div class="wrap cta-raster">
  <div><h2 id="cta-h">{titel}</h2><p>{text}</p></div>
  {aktionen(pre)}
</div>
</section>'''


def liste_linien(eintraege):
    return '<ul class="liste-linien">' + "".join(f'<li><h3>{t}</h3>{b if b.startswith("<") else "<p>" + b + "</p>"}</li>' for t, b in eintraege) + "</ul>"


def text_abschnitt(h_id, titel, inhalt, eyebrow="", hell=False, seite=None):
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    rechts = seite if seite is not None else ""
    return f'''<section class="abschnitt{" abschnitt-hell" if hell else ""}" aria-labelledby="{h_id}">
<div class="wrap raster-2">
  <div class="abschnitt-kopf">{eb}<h2 id="{h_id}">{titel}</h2>{rechts}</div>
  <div class="fliesstext">{inhalt}</div>
</div>
</section>'''


def team_teaser(pre):
    return f'''<section class="abschnitt abschnitt-hell" aria-labelledby="team-kurz-h">
<div class="wrap raster-2">
  <div class="abschnitt-kopf"><p class="eyebrow">Team</p><h2 id="team-kurz-h">Die Menschen am Marktplatz</h2>
  <p>Inhaber ist {esc(D["inhaber_beruf"])} Alfred Wahl. Florentina Wahl ist Augenoptikermeisterin. {ph("Rolle von Florentina Wahl, weitere Teammitglieder mit Name und Rolle, nur mit Einwilligung")}</p>
  <p class="mehr"><a href="{pre}ueber-uns/">Über uns</a></p></div>
  <div class="team-fotos">{foto("Alfred Wahl, nur mit Einwilligung")}{foto("Florentina Wahl, nur mit Einwilligung")}</div>
</div>
</section>'''
