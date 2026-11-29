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


# ---------------------------------------------------------------- Navigation (keine Synonyme)
NAV = [("brillen/", "Brillen und Marken"), ("glaeser/", "Gläser"), ("kontaktlinsen/", "Kontaktlinsen"),
       ("sehtest/", "Sehtest"), ("service/", "Service"), ("angebote/", "Angebote"), ("ueber-uns/", "Über uns"),
       ("kontakt/", "Kontakt")]
FUSS_A = [("brillen/", "Brillen und Marken"), ("glaeser/", "Gläser"), ("kontaktlinsen/", "Kontaktlinsen"),
          ("sehtest/", "Sehtest und Augenglasbestimmung"), ("kinderbrillen/", "Kinderbrillen"), ("low-vision/", "Low Vision"),
          ("service/", "Werkstatt und Service")]
FUSS_B = [("termin/", "Termin anfragen"), ("kontakt/", "Kontakt und Anfahrt"), ("angebote/", "Angebote"),
          ("ueber-uns/", "Über uns"), ("impressum/", "Impressum"), ("datenschutz/", "Datenschutz"),
          ("barrierefreiheit/", "Barrierefreiheit"), ("sitemap/", "Sitemap")]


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
                "(wahl-optik.de). Gelb markierte Stellen sind Platzhalter. Das Formular sendet nichts.")


def rahmen(path, title, desc, content, crumbs=None, extra_schema=None):
    depth = path.count("/")
    pre = "../" * depth if depth else "./"
    content = content.replace("{PRE}", pre)

    def L(p):
        return pre + p
    nav = "".join(f'<li><a href="{L(p)}"{" aria-current=\"page\"" if path.startswith(p) else ""}>{n}</a></li>' for p, n in NAV)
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
<meta name="theme-color" content="#0e0c0f">
<title>{esc(title)} | Wahl Optik (Entwurf)</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)} | Wahl Optik (Entwurf)">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:locale" content="de_DE">
<link rel="preload" href="{pre}assets/fonts/lato-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}assets/fonts/lato-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}assets/fonts/lato-latin-900-normal.woff2" as="font" type="font/woff2" crossorigin>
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
<aside class="entwurf-hinweis" aria-label="Hinweis zum Entwurf"><div class="wrap"><p>{ENTWURF_OBEN}</p></div></aside>
<header class="kopf">
  <div class="wrap kopf-zeile">
    <a class="marke" href="{L("")}"><img src="{pre}assets/logo-siegel.png" width="87" height="132" alt="Wahl Optik, zur Startseite"></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="hauptmenue" hidden><span class="burger" aria-hidden="true"></span>Menü</button>
    <nav class="hauptnav collapsed" id="hauptmenue" aria-label="Hauptmenü"><ul>{nav}<li class="nur-menue"><a href="{L("termin/")}">Termin anfragen</a></li><li class="nur-menue"><a href="tel:{D["telefon_link"]}">Anrufen: {D["telefon_anzeige"]}</a></li></ul></nav>
    <div class="kopf-aktionen">
      <a class="kopf-tel" href="tel:{D["telefon_link"]}"><span class="sr-only">Anrufen: </span>{D["telefon_anzeige"]}</a>
      <a class="btn btn-rot btn-klein" href="{L("termin/")}">Termin anfragen</a>
    </div>
  </div>
</header>
{hinweis_banner()}
<main id="inhalt" tabindex="-1">
{content}
</main>
<footer class="fuss">
  <div class="wrap fuss-raster">
    <section class="fuss-betrieb" aria-labelledby="fuss-h">
      <h2 id="fuss-h" class="fuss-name">Wahl Optik</h2>
      <p>Ihr Augenoptiker am Marktplatz in Ochsenhausen.</p>
      <address>{ADR}</address>
      <p>Telefon {TEL}<br>E-Mail {MAIL}</p>
      <p class="fuss-zeiten">{zeiten_kurz()}</p>
    </section>
    <nav aria-labelledby="fuss-a"><h2 id="fuss-a">Brillen und Leistungen</h2><ul>{fa}</ul></nav>
    <nav aria-labelledby="fuss-b"><h2 id="fuss-b">Service und Rechtliches</h2><ul>{fb}</ul></nav>
  </div>
  <div class="wrap"><p class="fuss-entwurf">Beispielentwurf von NiWa Solutions, Stand {STAND}. Nicht die offizielle Website von Wahl Optik. Keine Cookies, kein Tracking, keine externen Schriften. Das Formular sendet im Entwurf nichts.</p></div>
</footer>
<nav class="aktionsleiste" aria-label="Schnellkontakt">
  <a href="tel:{D["telefon_link"]}">Anrufen</a><a href="{L("termin/")}">Termin</a><a href="{L("kontakt/")}#anfahrt">Anfahrt</a>
</nav>
</body>
</html>
"""
