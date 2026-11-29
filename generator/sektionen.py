"""Bausteine im Gestaltungssystem v4 (hell, ruhig, große Typografie, Bento, Bildflächen, Anrufaufrufe im Kontext).
Jede Funktion liefert einen fertigen HTML-Block; seiten.py legt Reihenfolge und Inhalt fest.
{PRE} wird im Rahmen durch den relativen Pfad zur Wurzel ersetzt."""
from kern import D, TEL, MAIL, ADR, OSM, GMAPS, TEL_ICON, esc, ph, lade, werbe_check, zeiten_tabelle, PH

ALT_HINWEIS = "Foto von wahl-optik.de, Rechte klären"


def foto(text, cls="", alt_datei=None):
    """Ruhige Bildfläche für ein künftiges echtes Foto. Kein Stock, keine KI.
    alt_datei: Bild, das heute auf wahl-optik.de steht; nur als Hinweis, nicht eingebunden."""
    if alt_datei:
        PH.append(f"{ALT_HINWEIS}: {alt_datei} ({text}). Oder eigenes Foto liefern.")
        label, zusatz = ALT_HINWEIS, f'<span class="bild-datei">Heute auf wahl-optik.de: {esc(alt_datei)}</span>'
    else:
        PH.append("Foto (mit Rechten und Einwilligung): " + text)
        label, zusatz = "Foto folgt", ""
    return (f'<figure class="bild {cls}"><div class="bild-flaeche" role="img" aria-label="Platzhalter für ein Foto: {esc(text)}">'
            f'<span class="bild-label">{label}</span><span class="bild-text">{esc(text)}</span>{zusatz}</div></figure>')


ICONS = {
    "linse": '<circle cx="24" cy="24" r="17"/><path d="M11 20c4-6 22-6 26 0"/>',
    "glas": '<path d="M8 18c0-6 6-9 16-9s16 3 16 9c0 12-7 21-16 21S8 30 8 18z"/><path d="M15 16c2-2 5-3 9-3"/>',
    "brille": '<path d="M4 22c0-4 3-6 9-6s9 2 9 7c0 6-4 9-9 9s-9-4-9-10zM26 23c0-5 3-7 9-7s9 2 9 6c0 6-4 10-9 10s-9-3-9-9zM22 21c1-2 3-2 4 0"/>',
    "werkzeug": '<path d="M30 6a10 10 0 0 0-9 14L7 34a4 4 0 0 0 6 6l14-14a10 10 0 0 0 13-12l-6 6-6-2-2-6z"/>',
    "auge": '<path d="M4 24s8-13 20-13 20 13 20 13-8 13-20 13S4 24 4 24z"/><circle cx="24" cy="24" r="6"/>',
    "kind": '<circle cx="24" cy="14" r="6"/><path d="M12 42c0-10 5-16 12-16s12 6 12 16"/>',
    "lupe": '<circle cx="20" cy="20" r="12"/><path d="M29 29l12 12"/>',
}


def icon(name):
    return f'<svg class="icon" viewBox="0 0 48 48" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'


def brillen_grafik(cls=""):
    return f'''<svg class="brillen-grafik {cls}" viewBox="0 0 400 160" aria-hidden="true" focusable="false">
<path d="M18 62 C18 38 40 30 92 30 C146 30 168 38 168 66 C168 104 146 126 100 126 C52 126 18 104 18 62 Z" fill="none" stroke="currentColor" stroke-width="4"/>
<path d="M232 66 C232 38 254 30 308 30 C360 30 382 38 382 62 C382 104 348 126 300 126 C254 126 232 104 232 66 Z" fill="none" stroke="currentColor" stroke-width="4"/>
<path d="M168 58 C184 44 216 44 232 58" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>
<path d="M18 52 L2 44 M382 52 L398 44" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>
</svg>'''


def seitenkopf(h1, lead="", eyebrow="", crumbs=None, pre="../", bild=""):
    bc = ""
    if crumbs:
        trail = f'<li><a href="{pre}">Startseite</a></li>' + "".join(f'<li><a href="{pre}{p}">{n}</a></li>' for p, n in crumbs[:-1])
        trail += f'<li><span aria-current="page">{crumbs[-1][1]}</span></li>'
        bc = f'<nav class="brotkrumen" aria-label="Brotkrumen"><ol>{trail}</ol></nav>'
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    ld = f'<p class="lead">{lead}</p>' if lead else ""
    b = f'<div class="wrap-breit seitenkopf-bild">{bild}</div>' if bild else ""
    return f'<header class="seitenkopf"><div class="wrap">{bc}{eb}<h1>{h1}</h1>{ld}</div>{b}</header>'


def tel_pill(text=None, cls="pill-rot"):
    """Mobil roter Anrufknopf. Am Desktop (breit, Maus) gut lesbare Nummer als Textlink, siehe style.css tel-cta."""
    if text:
        return f'<a class="pill {cls} tel-anker" href="tel:{D["telefon_link"]}">{TEL_ICON}<span>{text}</span></a>'
    return (f'<a class="pill {cls} tel-cta tel-anker" href="tel:{D["telefon_link"]}">{TEL_ICON}<span>'
            f'<span class="tel-mobil">Jetzt anrufen: </span><span class="tel-desk">Termine telefonisch: </span>'
            f'<span class="tel-nr">{D["telefon_anzeige"]}</span></span></a>')


def aktionen(pre, zentriert=False, anfahrt=True, hell=False):
    z = " zentriert" if zentriert else ""
    linie = "pill-linie-hell" if hell else "pill-linie"
    a = f'<a class="pill {linie}" href="{pre}kontakt/#anfahrt">Anfahrt</a>' if anfahrt else ""
    return f'<div class="aktionen{z}">{tel_pill()}{a}</div><p class="aktionen-hinweis{z}">Termine vereinbaren wir gern telefonisch.</p>'


_ANRUF = [0]


def anruf(titel, text="", dunkel=False):
    """Anrufaufruf im Kontext eines Themas. Wandert mit der Seite, statt fest am Rand zu kleben."""
    d = " dunkel" if dunkel else ""
    tx = f'<p class="anruf-text">{text}</p>' if text else ""
    _ANRUF[0] += 1
    aid = f"anruf-{_ANRUF[0]}"
    return f'''<aside class="anruf-band{d}" aria-labelledby="{aid}"><div class="wrap"><div class="anruf-karte">
  <div class="anruf-inhalt"><p class="anruf-titel" id="{aid}">{titel}</p>{tx}</div>
  <div class="anruf-aktion">{tel_pill()}<p class="klein">Mo bis Fr 9 bis 13 und 14 bis 18:30 Uhr, Sa 9 bis 13 Uhr</p></div>
</div></div></aside>'''


def kopf_zentral(h_id, eyebrow, titel, sub=""):
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    sb = f'<p class="kopf-sub">{sub}</p>' if sub else ""
    return f'<div class="kopf-zentral">{eb}<h2 id="{h_id}">{titel}</h2>{sb}</div>'


def abschnitt(h_id, titel, inhalt, eyebrow="", grau=False, dunkel=False, seite=None, lead=""):
    """Kapitel mit Kopf links und Inhalt; optional Seitenspalte (Bild, Hinweis)."""
    cls = " grau" if grau else (" dunkel" if dunkel else "")
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    ld = f'<p class="kopf-sub links">{lead}</p>' if lead else ""
    if seite:
        body = f'<div class="kapitel-inhalt mit-seite"><div class="fliesstext">{inhalt}</div><aside class="kapitel-seite">{seite}</aside></div>'
    else:
        body = f'<div class="kapitel-inhalt"><div class="fliesstext">{inhalt}</div></div>'
    return f'''<section class="kapitel{cls}" aria-labelledby="{h_id}"><div class="wrap">
  <div class="kapitel-kopf">{eb}<h2 id="{h_id}">{titel}</h2>{ld}</div>
  {body}
</div></section>'''


def kacheln(eintraege, spalten=2, ids=False):
    out = f'<ul class="kacheln k{spalten}">'
    for e in eintraege:
        t, b = e[0], e[1]
        i = f' id="{e[2]}"' if len(e) > 2 and e[2] else ""
        out += f'<li class="kachel"{i}><h3>{t}</h3>{b if b.lstrip().startswith("<") else "<p>" + b + "</p>"}</li>'
    return out + "</ul>"


liste_linien = kacheln


def haken(punkte):
    return '<ul class="haken">' + "".join(f"<li>{p}</li>" for p in punkte) + "</ul>"


def faq(h_id, fragen, grau=False, titel="Häufige Fragen"):
    items = "".join(f'<details class="faq-item"><summary>{q}</summary><div class="faq-antwort"><p>{a}</p></div></details>' for q, a in fragen)
    return f'''<section class="kapitel{' grau' if grau else ''}" aria-labelledby="{h_id}"><div class="wrap schmal-mitte">
  <div class="kapitel-kopf"><p class="eyebrow">Gut zu wissen</p><h2 id="{h_id}">{titel}</h2></div>
  <div class="faq">{items}</div>
</div></section>'''


def anker_uebersicht(h_id, eyebrow, titel, sub, karten):
    """Übersicht als Karten, die zu Detailabschnitten derselben Seite springen."""
    lis = "".join(f'<li class="anker-karte"><a href="#{a}"><span class="anker-nr">{i + 1:02d}</span><span class="anker-name">{n}</span><span class="anker-text">{t}</span><span class="anker-mehr" aria-hidden="true">Zur Beschreibung</span></a></li>'
                  for i, (a, n, t) in enumerate(karten))
    return f'''<section class="kapitel" aria-labelledby="{h_id}"><div class="wrap">
  {kopf_zentral(h_id, eyebrow, titel, sub)}
  <ul class="anker-raster n{len(karten)}">{lis}</ul>
</div></section>'''


def detail(a_id, nr, titel, absaetze, merk=None, grau=False, seite=None, grafik=""):
    """Detailabschnitt zu einer Glas- oder Linsenart: Text links, rechts Schema und Kurzfassung."""
    tx = "".join(f"<p>{p}</p>" for p in absaetze)
    m = f'<div class="merk"><p class="merk-titel">Kurz gesagt</p>{haken(merk)}</div>' if merk else ""
    rechts = (seite or "") + grafik + m
    return f'''<section class="kapitel detail{' grau' if grau else ''}" id="{a_id}" aria-labelledby="{a_id}-h"><div class="wrap">
  <div class="kapitel-kopf"><p class="eyebrow detail-nr">{nr}</p><h2 id="{a_id}-h">{titel}</h2></div>
  <div class="kapitel-inhalt mit-seite"><div class="fliesstext">{tx}<p><a class="link-zurueck" href="#uebersicht-h">Zur Übersicht</a></p></div><aside class="kapitel-seite">{rechts}</aside></div>
</div></section>'''


def glas_schema(art):
    """Eigene, schematische Darstellung der Sehbereiche eines Brillenglases (keine Herstellergrafik)."""
    rand = '<path d="M20 70 C20 30 50 14 120 14 C190 14 220 30 220 70 C220 128 180 166 120 166 C60 166 20 128 20 70 Z" fill="none" stroke="#1d1d1f" stroke-width="2"/>'
    clip = '<clipPath id="g-{a}"><path d="M20 70 C20 30 50 14 120 14 C190 14 220 30 220 70 C220 128 180 166 120 166 C60 166 20 128 20 70 Z"/></clipPath>'.replace("{a}", art)
    t = lambda x, y, s: f'<text x="{x}" y="{y}" text-anchor="middle" font-size="13" font-family="Lato, Arial, sans-serif" fill="#1d1d1f">{s}</text>'
    if art == "einstaerken":
        z, lab, txt = '<rect x="0" y="0" width="240" height="180" fill="#ffe1e1"/>', t(120, 95, "eine Entfernung"), "Ein Sehbereich über das ganze Glas"
    elif art == "gleitsicht":
        z = ('<defs><linearGradient id="gl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe1e1"/><stop offset="1" stop-color="#ffb3b3"/></linearGradient></defs>'
             '<path d="M30 0 H210 V70 C170 80 150 100 140 180 H100 C90 100 70 80 30 70 Z" fill="url(#gl)"/>')
        lab, txt = t(120, 45, "Ferne") + t(120, 108, "Zwischen") + t(120, 150, "Nähe"), "Stufenloser Übergang von der Ferne zur Nähe, ohne Trennkante"
    elif art == "bildschirm":
        z = '<rect x="0" y="0" width="240" height="85" fill="#f5f5f7"/><rect x="0" y="85" width="240" height="95" fill="#ffd0d0"/>'
        lab, txt = t(120, 55, "Zwischen (Bildschirm)") + t(120, 135, "Nähe"), "Großer Bereich für mittlere und nahe Entfernung"
    else:
        z = '<rect x="0" y="0" width="240" height="180" fill="#ffe1e1"/><path d="M80 115 H160 C160 140 145 150 120 150 C95 150 80 140 80 115 Z" fill="#ffb3b3" stroke="#1d1d1f" stroke-width="1.5"/>'
        lab, txt = t(120, 70, "Ferne") + t(120, 138, "Nähe"), "Oben Fernteil, unten ein abgesetztes Nahteil"
    return (f'<figure class="schema"><svg viewBox="0 0 240 180" role="img" aria-label="Schema: {txt}"><defs>{clip}</defs>'
            f'<g clip-path="url(#g-{art})">{z}</g>{rand}{lab}</svg><figcaption>{txt}. Schematische Darstellung.</figcaption></figure>')


def marken_schrift(liste, cls="", link_pre=None):
    """Marken als Schriftzug (keine Herstellerlogos ohne Freigabe), aufgebaut wie die Logowand auf wahl-optik.de."""
    out = f'<ul class="marken-wand {cls}">'
    for i, m in enumerate(liste):
        n = esc(m["name"])
        if link_pre and m.get("slug"):
            out += f'<li class="mw mw{i % 6}"><a href="{link_pre}{m["slug"]}/">{n}</a></li>'
        else:
            out += f'<li class="mw mw{i % 6}"><span>{n}</span></li>'
    return out + "</ul>"


def karten_links(karten, pre, cls=""):
    """Große Link-Kacheln (Bento) zu Unterseiten."""
    lis = ""
    for i, k in enumerate(karten):
        p, t, b = k[0], k[1], k[2]
        ic = icon(k[3]) if len(k) > 3 and k[3] else ""
        extra = k[4] if len(k) > 4 else ""
        lis += (f'<li class="bento-kachel b{i}">{ic}<h3><a href="{pre}{p}">{t}</a></h3><p>{b}</p>{extra}'
                f'<p class="kachel-mehr" aria-hidden="true">Mehr erfahren</p></li>')
    return f'<ul class="bento {cls}">{lis}</ul>'


def zeitleiste(eintraege):
    return '<ol class="zeitleiste">' + "".join(f'<li><p class="jahr">{j}</p><div class="zl-text">{t}</div></li>' for j, t in eintraege) + "</ol>"


# ------------------------------------------------------------------ Startseite (wie wahl-optik.de, nur frischer)
def hero_start():
    return f'''<section class="hero" aria-labelledby="titel">
<div class="wrap hero-text">
  <h1 id="titel"><span class="hero-ort">Ihr Optiker</span> in Ochsenhausen.</h1>
  <p class="hero-claim">Schärfer geht's nicht!</p>
  {aktionen("./", zentriert=True)}
</div>
<div class="wrap-breit">
  {foto("Startbild in voller Breite. Besser: eigenes Foto vom Geschäft am Marktplatz 37", "bild-hero", "wahl-kg-herbst-2024.jpg (Herbstmotiv)")}
  <p class="hero-ph">{ph("Claim Schärfer geht's nicht! bestätigen; Startbild festlegen (saisonal wechselnd wie heute oder dauerhaft ein Foto vom Geschäft)")}</p>
</div>
</section>'''


MEISTER = ["Individuelle Typberatung", "Hochwertige Gläser", "Viele Markenfassungen", "Professioneller Sehtest", "Moderne Messtechnik"]


def meister_band():
    chips = "".join(f'<li>{c}</li>' for c in MEISTER)
    return f'''<section class="kapitel dunkel meister" aria-labelledby="meister-h"><div class="wrap">
  <div class="kopf-zentral"><p class="eyebrow">Wahl Optik</p><h2 id="meister-h">Qualität vom Augenoptikermeister.</h2>
  <p class="kopf-sub">Inhabergeführt. Hier berät, misst und fertigt ausschließlich Fachpersonal: Augenoptikerinnen, Augenoptiker und Meister.</p></div>
  <ul class="meister-chips">{chips}</ul>
</div></section>'''


def intro_start():
    return f'''<section class="kapitel" aria-labelledby="intro-h"><div class="wrap intro">
  <div class="intro-kopf"><p class="eyebrow">Willkommen</p><h2 id="intro-h">Wahl Optik in Ochsenhausen.</h2></div>
  <div class="intro-text">
    <p class="gross-text">Mit hoher Beratungskompetenz und einer großen Auswahl an Brillenfassungen und Kontaktlinsen finden wir für jede Sehanforderung die passende Lösung. Rundum versorgt, aus einer Hand.</p>
    <p>Wir bringen Ihre aktuelle Sehstärke in eine aktuelle Fassung und bieten Ihnen mit Kontaktlinsen auch eine unsichtbare Alternative zur Brille.</p>
    <p>Von Anfang an können Sie sich auf unsere Kompetenz, Präzision und Handwerk verlassen. Die eigene Augenoptiker-Werkstatt im Haus macht uns flexibel und unabhängig.</p>
    <p>In unseren ausgesuchten Brillenkollektionen finden wir gemeinsam Ihre zukünftige Lieblingsbrille.</p>
    <p>Telefonisch erreichen Sie uns unter {TEL}. Überzeugen Sie sich selbst und schauen Sie bei uns vorbei.</p>
  </div>
</div></section>'''


TEASER = [
    ("optik/kontaktlinsen/", "Kontaktlinsen", "Immer für Sie da, wenn Ihre Brille mal Pause macht. Mit Anpassung und Probetragen.", "linse"),
    ("optik/glaeser/", "Gläser", "Brillenglas ist nicht gleich Brillenglas. Einstärken, Gleitsicht, Bildschirm, Bifokal.", "glas"),
    ("optik/fassungen/", "Optik", "Hochwertige Präzisionsinstrumente: Markenfassungen von Emporio Armani bis Sea2See.", "brille"),
    ("leistungen/", "Service", "Alles aus einer Hand. Von der 3-D-Augenglasbestimmung bis zur Ultraschallreinigung.", "werkzeug"),
]


def teaser_start():
    klein = [("optik/sehtests/", "Sehtests", "auge"), ("optik/kinderbrillen/", "Kinderbrillen", "kind"), ("optik/low-vision/", "Low Vision", "lupe")]
    k = "".join(f'<li><a href="{p}">{icon(i)}<span>{n}</span></a></li>' for p, n, i in klein)
    return f'''<section class="kapitel grau" aria-labelledby="teaser-h"><div class="wrap">
  {kopf_zentral("teaser-h", "Unsere Schwerpunkte", "Alles für Ihr gutes Sehen.", "Vier Bereiche, ein Anspruch: dass Sie scharf sehen und sich mit Ihrer Brille oder Ihren Linsen wohlfühlen.")}
  {karten_links(TEASER, "", "teaser4")}
  <nav class="mini-links" aria-label="Weitere Bereiche"><ul>{k}</ul></nav>
</div></section>'''


def besuch_block(pre, h_id="besuch-h", titel="Besuchen Sie uns am Marktplatz."):
    return f'''<section class="kapitel" aria-labelledby="{h_id}">
<div class="wrap">
  {kopf_zentral(h_id, "Besuch", titel, "Mitten in Ochsenhausen. Kommen Sie vorbei, ein Sehtest ist auch ohne Termin möglich.")}
  <ul class="besuch">
    <li class="besuch-kachel"><h3>Öffnungszeiten</h3>{zeiten_tabelle()}</li>
    <li class="besuch-kachel" id="anfahrt-kurz"><h3>Anfahrt</h3><address>{ADR}</address><p><a class="link-pfeil" href="{OSM}" rel="noopener">Route mit OpenStreetMap<span class="sr-only"> (externe Website)</span></a><br><a class="link-pfeil" href="{GMAPS}" rel="noopener">Route mit Google Maps<span class="sr-only"> (externe Website)</span></a></p><p><a class="pill pill-linie pill-klein" href="{pre}kontakt/#anfahrt">Anfahrt und Parken</a></p></li>
    <li class="besuch-kachel"><h3>Kontakt</h3><p class="gross">{TEL}</p><p>{MAIL}</p><p class="klein">Termine vereinbaren wir gern telefonisch.</p></li>
  </ul>
  <p class="klein zentriert-p">{ph("Parken in der Nähe und Barrierefreiheit des Eingangs (Stufen, Türbreite)")}</p>
</div>
</section>'''


def cta_band(pre, titel="Ihre neue Brille beginnt mit einem Gespräch.", text="Kommen Sie vorbei oder rufen Sie an. Ihren Termin vereinbaren wir gern telefonisch."):
    return f'''<section class="kapitel grau abschluss" aria-labelledby="cta-h">
<div class="wrap">
  {kopf_zentral("cta-h", "", titel, text)}
  {aktionen(pre, zentriert=True)}
</div>
</section>'''
