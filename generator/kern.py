"""Kern des Generators: Daten laden, Platzhalter, Rahmen jeder Seite (Kopf, Fuß, Meta, JSON-LD).
Übernommen und verschlankt aus dem Praxis-Piller-Generator (build_v4.py), Kundenbranding Wahl Optik."""
import json, os, re, html as H_
from pathlib import Path

ROOT = Path(__file__).parent
INHALTE = ROOT.parent / "inhalte"
BASE = os.environ.get("BASE", "/wahl-optik-entwurf/")
ABS = "https://niwasolutions.github.io" + BASE
STAND = "29.11.2026"
PH = []          # alle Platzhalter in Reihenfolge
WARN = []        # Bauwarnungen


def lade(name, standard=None):
    p = INHALTE / name
    if not p.exists():
        return standard
    return json.loads(p.read_text(encoding="utf-8"))


D = lade("stammdaten.json", {})
Z = lade("oeffnungszeiten.json", {})


def esc(s):
    return H_.escape(str(s or ""), quote=True)


def ph(text, block=False):
    """Sichtbarer Platzhalter. Alles, was Wahl Optik bestätigen oder liefern muss."""
    PH.append(re.sub(r"<[^>]+>", "", text))
    tag = "div" if block else "span"
    return f'<{tag} class="ph"><span class="ph-k">Bitte festlegen:</span> [[PLATZHALTER: {text}]]</{tag}>'


def ph_inline(text):
    return re.sub(r"\[\[(.+?)\]\]", lambda m: ph(m.group(1)), text)


# Werbe- und Gesundheitsaussagen, die im Optikhandel heikel sind (HWG, UWG). Nur Warnung beim Bauen.
HEIKEL = [r"\bheilt\b", r"garantiert\b", r"\bbeste[nr]?\b", r"\bbilligste", r"\bgünstigste", r"\bheilung", r"\bnummer 1\b", r"\bkeine nebenwirkung"]


def werbe_check(ort, text):
    for m in HEIKEL:
        if re.search(m, str(text or ""), re.I):
            WARN.append(f"Prüfen ({ort}): mögliche heikle Werbeaussage '{m}'")


TEL = f'<a class="tel" href="tel:{D["telefon_link"]}">{D["telefon_anzeige"]}</a>'
MAIL = f'<a href="mailto:{D["email"]}">{D["email"]}</a>'
ADR = f'{D["strasse"]}<br>{D["plz"]} {D["ort"]}'
ADR_Q = "Marktplatz%2037%2C%2088416%20Ochsenhausen"
OSM = f"https://www.openstreetmap.org/search?query={ADR_Q}"
GMAPS = f"https://www.google.com/maps/search/?api=1&query=Wahl%20Optik%2C%20{ADR_Q}"


def zeiten_tabelle():
    rows = "".join(f'<tr><th scope="row">{esc(z["tage"])}</th><td>{esc(z["zeiten"])}</td></tr>' for z in Z.get("zeilen", []))
    zus = f'<p class="klein">{esc(Z["zusatz"])}</p>' if Z.get("zusatz") else ""
    return f'<table class="zeiten"><caption class="sr-only">Öffnungszeiten</caption><tbody>{rows}</tbody></table>{zus}'


def zeiten_kurz():
    return "<br>".join(f'{esc(z["tage"])}: {esc(z["zeiten"])}' for z in Z.get("zeilen", []))


# ---------------------------------------------------------------- Navigation (wie wahl-optik.de: Über uns, Leistungen, Optik mit Unterseiten, Kontakt)
OPTIK = [("optik/fassungen/", "Fassungen", "Markenbrillen und Kollektionen"), ("optik/glaeser/", "Gläser", "Glasarten und Glasmarken"),
         ("optik/kontaktlinsen/", "Kontaktlinsen", "Anpassung, Linsenarten, Probetragen"), ("optik/low-vision/", "Low Vision", "Beratung bei Sehbehinderung"),
         ("optik/sehtests/", "Sehtests", "Sehtest, 3-D-Messung, Führerschein"), ("optik/kinderbrillen/", "Kinderbrillen", "Sehen will gelernt sein")]
NAV = [("ueber-uns/", "Über uns"), ("leistungen/", "Leistungen"), ("optik/", "Optik"), ("kontakt/", "Kontakt")]
FUSS_A = [("optik/", "Optik im Überblick")] + [(p, n) for p, n, _ in OPTIK]
FUSS_B = [("ueber-uns/", "Über uns"), ("leistungen/", "Leistungen"), ("kontakt/", "Kontakt und Anfahrt"),
          ("impressum/", "Impressum"), ("datenschutz/", "Datenschutz"), ("barrierefreiheit/", "Barrierefreiheit"), ("sitemap/", "Sitemap")]

TEL_ICON = '<svg class="tel-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="currentColor"/></svg>'


def oeffnung_schema():
    out = []
    for z in Z.get("zeilen", []):
        tage, spannen = z["schema"]
        for a, b in spannen:
            out.append({"@type": "OpeningHoursSpecification", "dayOfWeek": tage, "opens": a, "closes": b})
    return out


def schema_graph(crumbs=None, extra=None):
    """Nur belegte Angaben (Impressum, Website). Keine Bewertungen, keine Geodaten, kein Preisniveau."""
    g = [{
        "@type": ["Optician", "LocalBusiness"], "@id": ABS + "#betrieb", "name": D["name"],
        "url": ABS, "telephone": D["telefon_schema"], "faxNumber": D["fax_schema"], "email": D["email"],
        "logo": ABS + "assets/logo-siegel.png", "image": ABS + "assets/logo-siegel.png",
        "address": {"@type": "PostalAddress", "streetAddress": D["strasse"], "postalCode": D["plz"],
                    "addressLocality": D["ort"], "addressRegion": D["region"], "addressCountry": "DE"},
        "openingHoursSpecification": oeffnung_schema(),
        "vatID": D["ust_id"].replace(" ", ""),
    }, {"@type": "WebSite", "@id": ABS + "#website", "url": ABS, "name": "Wahl Optik (Entwurf)", "inLanguage": "de-DE"}]
    if crumbs:
        g.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": ABS + p}
            for i, (p, n) in enumerate([("", "Startseite")] + crumbs)]})
    if extra:
        g.append(extra)
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, indent=1)


def hinweis_banner():
    h = lade("hinweis.json", {}) or {}
    if not h.get("aktiv") or not str(h.get("text", "")).strip():
        return ""
    bis = f' data-bis="{esc(h["bis"])}"' if h.get("bis") else ""
    return f'<div class="hinweis-banner" role="note"{bis}><div class="wrap"><p>{esc(h["text"])}</p></div></div>'


ENTWURF_OBEN = ("Beispielentwurf von NiWa Solutions zur Ansicht, nicht die offizielle Website von Wahl Optik "
                "(wahl-optik.de). Gelb markierte Stellen sind Platzhalter.")


def rahmen(path, title, desc, content, crumbs=None, extra_schema=None):
    depth = path.count("/")
    pre = "../" * depth if depth else "./"
    content = content.replace("{PRE}", pre)

    def L(p):
        return pre + p
    def cur(p):
        return ' aria-current="page"' if path == p else (' aria-current="true"' if p and path.startswith(p) else "")
    sub = (f'<li class="sub-alle"><a href="{L("optik/")}"{cur("optik/") if path == "optik/" else ""}>Optik im Überblick</a></li>'
           + "".join(f'<li><a href="{L(p)}"{cur(p)}><span class="sub-name">{n}</span><span class="sub-text">{t}</span></a></li>' for p, n, t in OPTIK))
    nav = ""
    for p, n in NAV:
        if p == "optik/":
            akt = " ist-aktiv" if path.startswith("optik/") else ""
            nav += (f'<li class="hat-sub{akt}"><button class="sub-toggle" type="button" aria-expanded="false" aria-controls="optik-menue">{n}</button>'
                    f'<span class="sub-label">{n}</span><ul class="sub-panel" id="optik-menue">{sub}</ul></li>')
        else:
            nav += f'<li><a href="{L(p)}"{cur(p)}>{n}</a></li>'

    fa = "".join(f'<li><a href="{L(p)}">{n}</a></li>' for p, n in FUSS_A)
    fb = "".join(f'<li><a href="{L(p)}">{n}</a></li>' for p, n in FUSS_B)
    if len(title) > 52:
        WARN.append(f"Titel lang ({len(title)}): {title}")
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; font-src 'self'; form-action 'none'; base-uri 'self'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#ffffff">
<title>{esc(title)} | Wahl Optik (Entwurf)</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)} | Wahl Optik (Entwurf)">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:locale" content="de_DE">
<link rel="preload" href="{pre}assets/fonts/lato-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}assets/fonts/lato-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}assets/fonts/lato-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/style.css">
<link rel="icon" href="{pre}assets/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{pre}assets/apple-touch-icon.png">
<script src="{pre}assets/js-an.js"></script>
<script src="{pre}assets/site.js" defer></script>
<script type="application/ld+json">
{schema_graph(crumbs, extra_schema)}
</script>
</head>
<body>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<aside class="entwurf-hinweis" aria-label="Hinweis zum Entwurf"><p>{ENTWURF_OBEN}</p></aside>
<header class="nav" id="nav">
  <div class="nav-innen">
    <a class="marke" href="{L("")}"><img src="{pre}assets/logo-siegel.png" width="87" height="132" alt="Wahl Optik, zur Startseite"></a>
    <nav class="hauptnav collapsed" id="hauptmenue" aria-label="Hauptmenü"><ul>{nav}</ul></nav>
    <a class="pill pill-rot pill-klein nav-tel tel-anker" href="tel:{D["telefon_link"]}">{TEL_ICON}<span><span class="tel-wort">Anrufen</span><span class="nav-tel-nr"><span class="tel-wort">: </span>{D["telefon_anzeige"]}</span></span></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="hauptmenue" hidden><span class="burger" aria-hidden="true"></span><span class="sr-only">Menü</span></button>
  </div>
</header>
{hinweis_banner()}
<main id="inhalt" tabindex="-1">
{content}
</main>
<footer class="fuss">
  <div class="fuss-innen">
    <div class="fuss-raster">
      <section class="fuss-betrieb" aria-labelledby="fuss-h">
        <h2 id="fuss-h">Wahl Optik</h2>
        <p>Mit hoher Beratungskompetenz und einer großen Auswahl an Brillenfassungen und Kontaktlinsen finden wir für jede Sehanforderung die passende Lösung, alles aus einer Hand.</p>
        <address>{ADR}</address>
        <p>Telefon {TEL}<br>E-Mail {MAIL}</p>
        <p>{zeiten_kurz()}</p>
      </section>
      <nav aria-labelledby="fuss-a"><h2 id="fuss-a">Optik</h2><ul>{fa}</ul></nav>
      <nav aria-labelledby="fuss-b"><h2 id="fuss-b">Wahl Optik</h2><ul>{fb}</ul></nav>
    </div>
    <div class="fuss-siegel"><p class="fuss-siegel-text">Einfach Gut Sehen: das Erkennungsmerkmal für anspruchsvolle Kundinnen und Kunden.</p><p class="klein">{ph("Teilnahme an Einfach Gut Sehen noch aktuell? Siegel-Logo und Nutzungsbedingungen liefern (heute auf wahl-optik.de: einfach-gut-sehen.png)")}</p></div>
    <p class="fuss-entwurf">Beispielentwurf von NiWa Solutions, Stand {STAND}. Nicht die offizielle Website von Wahl Optik. Keine Cookies, kein Tracking, keine externen Schriften.</p>
  </div>
</footer>
<a class="schwebe-tel" href="tel:{D["telefon_link"]}">{TEL_ICON}<span>Anrufen<span class="schwebe-nr">: {D["telefon_anzeige"]}</span></span></a>
</body>
</html>
"""
