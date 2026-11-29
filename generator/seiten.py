"""Seiten von Wahl Optik. Jede Seite ist eine Folge von Sektionen aus sektionen.py.
Neue Seite: seite(pfad, titel, beschreibung, inhalt, brotkrumen)."""
from kern import D, TEL, MAIL, ADR, OSM, GMAPS, esc, ph, zeiten_tabelle, zeiten_kurz
import sektionen as S

P = {}


def seite(path, title, desc, content, crumbs=None, extra=None):
    P[path] = (title, desc, content, crumbs, extra)


def kopf(h1, lead, eyebrow, crumbs):
    return S.seitenkopf(h1, lead, eyebrow, crumbs, "../")


# Startseite ------------------------------------------------------------------
seite("", "Optiker in Ochsenhausen: Brillen und Sehtest",
      "Wahl Optik am Marktplatz 37 in Ochsenhausen: Markenbrillen, persönliche Beratung, 3-D-Augenglasbestimmung, Führerschein-Sehtest und eigene Werkstatt. Telefon 07352 4000.",
      S.hero_start() + S.kurzinfo_band("./") + S.marken_wand("./") + S.angebote_raster("./")
      + S.leistungen_raster("./") + S.abgrenzung() + S.team_teaser("./") + S.service_versprechen("./") + S.lokal_block("./") + S.cta_band("./"))

# Brillen und Marken ----------------------------------------------------------
C = [("brillen/", "Brillen und Marken")]
seite("brillen/", "Brillen und Markenfassungen in Ochsenhausen",
      "Markenbrillen bei Wahl Optik in Ochsenhausen: Emporio Armani, Ray-Ban, Jaguar, Jooly, Converse und Sea2See. Persönliche Beratung zu Form, Farbe und Gläsern.",
      kopf("Brillen und Marken", "Eine Brille verändert, wie Sie sehen und wie Sie gesehen werden. Ob sie auffallen oder fast verschwinden soll, ob modisch oder klassisch: Wir finden mit Ihnen die Fassung, die wirklich passt.", "Brillenmode", C)
      + S.marken_wand("../", voll=True)
      + S.text_abschnitt("beratung-h", "So beraten wir Sie", S.liste_linien([
          ("Zuerst zuhören", "Wofür brauchen Sie die Brille, im Beruf, am Bildschirm, beim Sport, beim Autofahren? Was gefällt Ihnen, was hat Sie bisher gestört?"),
          ("Dann aufsetzen", "Wir zeigen Ihnen Formen und Farben, die zu Gesicht und Stil passen, und sagen ehrlich, was gut aussieht."),
          ("Gläser passend wählen", "Fassung und Glas gehören zusammen. Wir erklären, welches Glas für Ihre Sehstärke und Ihren Alltag sinnvoll ist."),
          ("Anpassen in der Werkstatt", "Fertigung und Feinanpassung erledigen wir im eigenen Haus, damit die Brille gut sitzt."),
      ]), "Beratung", seite=S.foto("Fassungswand im Geschäft am Marktplatz"))
      + S.text_abschnitt("sonnen-h", "Sonnenbrillen und Sportbrillen", "<p>" + ph("Gibt es Sonnenbrillen in Sehstärke und Sportbrillen im Sortiment? Wenn ja, welche Marken und welche Beratung?") + "</p>", "Sortiment", hell=True)
      + S.cta_band("../", "Ihre Lieblingsbrille wartet", "Am besten probieren Sie bei uns auf. Mit Termin haben wir ganz in Ruhe Zeit für Sie."), C)

# Gläser ---------------------------------------------------------------------
C = [("glaeser/", "Gläser")]
seite("glaeser/", "Brillengläser: Gleitsicht, Bildschirm, Einstärken",
      "Brillengläser bei Wahl Optik in Ochsenhausen: Einstärkengläser, Gleitsichtgläser, Gläser für die Bildschirmarbeit und Bifokalgläser, mit fachgerechter Augenglasbestimmung.",
      kopf("Gläser", "Brillenglas ist nicht gleich Brillenglas. Moderne Glasmaterialien machen auch bei hohen Sehstärken dünne, ästhetische Gläser möglich.", "Gläser", C)
      + S.text_abschnitt("glasarten-h", "Welches Glas passt zu Ihnen?", S.liste_linien([
          ("Einstärkengläser", "Für gutes Sehen in einer Entfernung, also entweder in der Ferne oder in der Nähe."),
          ("Gleitsichtgläser", "Stufenlos scharf in allen Entfernungen, ohne sichtbare Trennkante. Die Qualität der Gläser unterscheidet sich deutlich: Je besser das Glas, desto größer die scharfen Bereiche. Eine genaue Augenglasbestimmung ist hier besonders wichtig."),
          ("Gläser für die Bildschirmarbeit", "Speziell für mittlere und nahe Entfernungen entwickelt, etwa für die Arbeit am Computer. Wir klären mit Ihnen, welchen Sehbereich Sie am Arbeitsplatz brauchen."),
          ("Bifokalgläser", "Zwei Bereiche in einem Glas: oben für die Ferne, unten für die Nähe."),
      ]), "Glasarten", seite="<p>Wir arbeiten mit führenden Glasherstellern zusammen, auf der heutigen Website genannt sind Shamir und Visall. " + ph("Glashersteller bestätigen oder ergänzen") + "</p>")
      + S.cta_band("../", "Gläser messen wir genau", "Grundlage jeder Brille ist eine fachgerechte Augenglasbestimmung. Vereinbaren Sie einen Termin."), C)

# Kontaktlinsen ---------------------------------------------------------------
C = [("kontaktlinsen/", "Kontaktlinsen")]
seite("kontaktlinsen/", "Kontaktlinsen anpassen in Ochsenhausen",
      "Kontaktlinsen bei Wahl Optik in Ochsenhausen: Anpassung, Probetragen und Versorgung mit weichen, formstabilen, Mehrstärken- und Tageslinsen.",
      kopf("Kontaktlinsen", "Immer da, wenn Ihre Brille mal Pause hat. Wir begleiten Sie von der ersten Anpassung bis zur regelmäßigen Versorgung.", "Kontaktlinsen", C)
      + S.text_abschnitt("ablauf-h", "So läuft die Anpassung", S.liste_linien([
          ("Gespräch", "Wir klären Tragedauer, Verträglichkeit und Ihre bisherigen Erfahrungen."),
          ("Messen", "Ausgehend von Ihrer Sehkraftanalyse prüfen wir mit präzisen Messgeräten, welche Linsenart für Ihre Augen geeignet ist."),
          ("Probetragen", "Ihre Wunsch-Kontaktlinsen können Sie bei uns zur Probe tragen."),
          ("Einweisung", "Beim ersten Aufsetzen zeigen wir Ihnen in Ruhe, wie Einsetzen, Herausnehmen und Pflege gehen."),
      ]), "Ablauf", seite="<p>" + ph("Preis oder Ablauf der Kontaktlinsen-Anpassung und ob ein Termin nötig ist") + "</p>")
      + S.text_abschnitt("arten-h", "Linsenarten im Überblick", S.liste_linien([
          ("Weiche Kontaktlinsen", "Passen sich der Hornhaut stark an und sind sofort angenehm. Auch hier ist die richtige Passform wichtig."),
          ("Formstabile Kontaktlinsen", "Behalten ihre Form, brauchen eine kurze Eingewöhnung und halten länger. Bei manchen Augenformen sind sie die sinnvollste Lösung."),
          ("Mehrstärkenlinsen", "Für Ferne und Nähe in einer Linse, als formstabile oder weiche Linse."),
          ("Austauschlinsen und Tageslinsen", "Werden nach einer festen Zeit ersetzt, von einem Tag bis zu mehreren Monaten. Tageslinsen sind praktisch, wenn Sie Linsen nur gelegentlich tragen."),
      ]), "Auswahl", hell=True)
      + S.text_abschnitt("nachbestellen-h", "Kontaktlinsen nachbestellen", "<p>Ihre Linsen gehen zur Neige? Rufen Sie uns an unter " + TEL + " oder nutzen Sie die <a href=\"../termin/\">Anfrage</a> und wählen Sie dort Kontaktlinsen nachbestellen.</p><p>" + ph("Wie läuft das Nachbestellen heute: Abholung im Geschäft, Versand, Lieferzeit, Pflegemittel?") + "</p>", "Nachbestellen")
      + S.cta_band("../", "Kontaktlinsen ausprobieren", "Fragen Sie einen Termin zur Anpassung an oder rufen Sie uns an."), C)

# Sehtest ----------------------------------------------------------------------
C = [("sehtest/", "Sehtest und Augenglasbestimmung")]
seite("sehtest/", "Sehtest und Führerschein-Sehtest in Ochsenhausen",
      "Sehtest, 3-D-Augenglasbestimmung und amtlich anerkannter Führerschein-Sehtest bei Wahl Optik am Marktplatz in Ochsenhausen. Termin unter 07352 4000.",
      kopf("Sehtest und Augenglasbestimmung", "Wie gut sehen Sie wirklich? Eine Verschlechterung kommt oft schleichend. Darum empfiehlt sich ein Sehtest einmal im Jahr, beim Augenoptiker oder in der augenärztlichen Praxis.", "Sehtest", C)
      + S.text_abschnitt("sehtest-h", "Sehtest bei uns", "<p>Unseren Sehtest machen Sie kostenlos. Bitte bringen Sie Ihre aktuelle Brille mit. Wenn Sie spontan vorbeikommen, testen wir gern auch ohne Termin; für eine ausführliche Beratung reservieren wir Ihnen lieber einen festen Termin.</p><p>" + ph("Gilt der kostenlose Sehtest ohne Termin weiterhin? Wie lange dauert er ungefähr?") + "</p>", "Sehtest", seite=S.foto("Messplatz für die Augenglasbestimmung"))
      + S.text_abschnitt("messung-h", "3-D-Augenglasbestimmung", "<p>Mit einem modernen 3-D-Messsystem ermitteln wir bei der fachgerechten Augenglasbestimmung Ihre genauen Dioptrienwerte. Sie sind die Grundlage für Gläser, mit denen Sie entspannt sehen.</p><p>" + ph("Name oder Art des 3-D-Messsystems und was die Messung für Kundinnen und Kunden besonders macht") + "</p>", "Messung", hell=True)
      + f'<section class="abschnitt" aria-labelledby="fuehrerschein"><div class="wrap raster-2"><div class="abschnitt-kopf"><p class="eyebrow">Führerschein</p><h2 id="fuehrerschein">Sehtest für den Führerschein</h2></div><div class="fliesstext"><p>Wir sind eine amtlich zugelassene Sehteststelle für den Führerschein. Bitte bringen Sie Ihren Personalausweis oder Reisepass mit.</p><p>{ph("Preis des Führerschein-Sehtests und ob ein Termin nötig ist")}</p></div></div></section>'
      + S.cta_band("../", "Termin für Sehtest und Beratung", "Rufen Sie an oder senden Sie uns eine Terminanfrage. Wir melden uns mit einem Vorschlag."), C)

# Kinderbrillen -------------------------------------------------------------------
C = [("kinderbrillen/", "Kinderbrillen")]
seite("kinderbrillen/", "Kinderbrillen in Ochsenhausen",
      "Kinderbrillen bei Wahl Optik in Ochsenhausen: sorgfältig angepasst, leicht, praktisch und sicher, gemeinsam mit Ihrem Kind ausgesucht.",
      kopf("Kinderbrillen", "Kinder sind bei uns besondere Kundinnen und Kunden. Eine Kinderbrille muss leicht, praktisch und sicher sein und Ihrem Kind gefallen. Nur dann wird sie gern getragen.", "Für Kinder", C)
      + S.text_abschnitt("kind-h", "Zeit für Ihr Kind", S.liste_linien([
          ("Gemeinsam aussuchen", "Wir suchen mit Ihrem Kind aus einer Kinderkollektion ein Modell aus, das gut sitzt und gefällt."),
          ("Sorgfältig anpassen", "Kinderbrillen passen wir besonders genau an, damit sie beim Spielen und in der Schule sicher sitzen."),
          ("Früh nachsehen lassen", "Sehen entwickelt sich in den ersten Lebensjahren. Wenn Ihnen etwas auffällt, sprechen Sie uns an oder lassen Sie die Augen in der augenärztlichen Praxis untersuchen."),
      ]), "Kinderbrillen", seite=S.foto("Kinderkollektion im Regal, ohne erkennbare Kinder"))
      + S.text_abschnitt("kasse-h", "Kosten und Krankenkasse", "<p>" + ph("Hinweise zur Kostenübernahme von Kinderbrillen durch die Krankenkasse und welche Kinderkollektionen geführt werden") + "</p><p>" + ph("Wird Myopie-Management angeboten, zum Beispiel spezielle Brillengläser oder Kontaktlinsen für Kinder? Nur nennen, wenn ja.") + "</p>", "Kosten", hell=True)
      + S.cta_band("../", "Termin für die Kinderbrille", "Planen Sie etwas Zeit ein. Mit Termin können wir uns ganz auf Ihr Kind konzentrieren."), C)

# Low Vision --------------------------------------------------------------------
C = [("low-vision/", "Low Vision")]
seite("low-vision/", "Low Vision: Beratung bei Sehbehinderung",
      "Low-Vision-Beratung bei Wahl Optik in Ochsenhausen: vergrößernde Sehhilfen, optimierte Brillengläser, Beleuchtung und ergonomische Hilfen bei Sehbehinderung.",
      kopf("Low Vision", "Low Vision heißt eingeschränktes Sehen. Wir beraten Menschen mit Sehbehinderung und ihre Angehörigen, damit Lesen und Alltag wieder leichter fallen.", "Sehbehinderung", C)
      + S.text_abschnitt("lv-h", "Was die Beratung umfasst", S.liste_linien([
          ("Sehfunktionen beurteilen", "Wir prüfen Sehschärfe, Lesefähigkeit und wie viel Vergrößerung Sie brauchen."),
          ("Brillenglas optimieren", "Die Stärke Ihrer Gläser stimmen wir genau auf Ihre Situation ab."),
          ("Vergrößernde Sehhilfen", "Wir passen optische und elektronische Sehhilfen an, zum Beispiel Lupen oder Bildschirmlesegeräte."),
          ("Licht und Hilfsmittel", "Wir informieren über passende Beleuchtung und ergonomische Hilfen für zu Hause."),
      ]), "Beratung", seite="<p>Die Beratung ergänzt die augenärztliche Behandlung, sie ersetzt sie nicht.</p><p>" + ph("Dauer der Low-Vision-Beratung, ob ein Termin nötig ist und ob Hausbesuche möglich sind") + "</p>")
      + S.cta_band("../", "Termin für eine Low-Vision-Beratung", "Für diese Beratung nehmen wir uns besonders viel Zeit. Bitte vereinbaren Sie einen Termin."), C)

# Service ----------------------------------------------------------------------
C = [("service/", "Werkstatt und Service")]
seite("service/", "Werkstatt und Service bei Wahl Optik",
      "Eigene Augenoptiker-Werkstatt in Ochsenhausen: Fertigung vor Ort, Brillen-Check, Ultraschallreinigung, Zufriedenheitsgarantie und Service-Zertifikat.",
      kopf("Werkstatt und Service", "Die eigene Augenoptiker-Werkstatt macht uns flexibel und unabhängig. Ihre Brille wird bei uns im Haus gefertigt, angepasst und gepflegt.", "Service", C)
      + S.text_abschnitt("werkstatt-h", "Unsere Werkstatt", S.liste_linien([
          ("Fertigung vor Ort", "Moderne Ausstattung und sorgfältige Handarbeit direkt im Geschäft."),
          ("Anpassung", "Wir passen Ihre Brille anatomisch an, damit sie bequem sitzt und nicht rutscht."),
          ("Ultraschallreinigung", "Auch mit Mikrofasertuch bleibt Schmutz in Ecken und Rillen. Unsere Ultraschallreinigung ist kostenlos, schonend und gründlich."),
          ("Reparaturen", ph("Welche Reparaturen erledigt die Werkstatt, und gilt das auch für Brillen, die nicht bei Wahl Optik gekauft wurden?")),
      ]), "Werkstatt", seite=S.foto("Werkstatt mit Schleifautomat und Arbeitsplatz"))
      + S.service_versprechen("../", kurz=False) + S.cta_band("../"), C)

# Angebote ---------------------------------------------------------------------
C = [("angebote/", "Angebote")]
seite("angebote/", "Angebote und Aktionen bei Wahl Optik",
      "Aktuelle Angebote und Aktionen von Wahl Optik in Ochsenhausen rund um Brillen, Gläser, Sonnenbrillen und Kontaktlinsen.",
      kopf("Angebote", "Hier finden Sie unsere aktuellen Aktionen. Fragen Sie auch im Geschäft nach, es lohnt sich.", "Angebote", C)
      + S.angebote_raster("../", startseite=False)
      + S.text_abschnitt("ang-info-h", "Gut zu wissen", "<p>" + ph("Allgemeine Angebotsbedingungen von Wahl Optik, zum Beispiel ob Aktionen kombinierbar sind und ob Preise mit oder ohne Gläser gelten") + "</p>", "Bedingungen")
      + S.cta_band("../", "Angebot ansehen und aufsetzen", "Am besten probieren Sie die Aktionsmodelle direkt bei uns."), C)

# Über uns ---------------------------------------------------------------------
C = [("ueber-uns/", "Über uns")]
seite("ueber-uns/", "Über uns: Familienbetrieb Wahl Optik",
      "Wahl Optik ist ein inhabergeführter Familienbetrieb am Marktplatz in Ochsenhausen. Inhaber ist Augenoptikermeister Alfred Wahl.",
      kopf("Über uns", "Wahl Optik ist ein Familienbetrieb. Seit 1989 sind wir in Ochsenhausen, heute ist das Geschäft am Marktplatz das Hauptgeschäft der Familie Wahl.", "Familienbetrieb", C)
      + S.text_abschnitt("team-h", "Die Menschen hinter Wahl Optik", S.liste_linien([
          ("Alfred Wahl", f"Inhaber, {esc(D['inhaber_beruf'])}."),
          ("Florentina Wahl", "Augenoptikermeisterin. " + ph("Aktuelle Rolle von Florentina Wahl im Betrieb und wie sie genannt werden möchte")),
          ("Team", ph("Weitere Mitarbeiterinnen und Mitarbeiter mit Name, Beruf und Schwerpunkt, nur mit schriftlicher Einwilligung")),
      ]), "Team", seite=S.foto("Teamfoto vor dem Geschäft, nur mit Einwilligung aller Gezeigten"))
      + S.text_abschnitt("geschichte-h", "Unsere Geschichte", "<p>" + ph("Kurze, verbindliche Fassung der Familiengeschichte: Anfänge der Familie Wahl in Babenhausen, Gründung von Wahl Optik, Eröffnung in Ochsenhausen 1989, Verkauf des Geschäfts in Babenhausen 2022. Bitte festlegen, was erzählt werden soll.") + "</p>", "Geschichte", hell=True)
      + S.abgrenzung() + S.cta_band("../", "Lernen Sie uns kennen", "Am besten persönlich, bei uns am Marktplatz."), C)

# Kontakt ----------------------------------------------------------------------
C = [("kontakt/", "Kontakt und Anfahrt")]
seite("kontakt/", "Kontakt und Anfahrt: Wahl Optik Ochsenhausen",
      "Kontakt zu Wahl Optik: Marktplatz 37, 88416 Ochsenhausen, Telefon 07352 4000, E-Mail info@wahl-optik.de. Öffnungszeiten und Anfahrt.",
      kopf("Kontakt und Anfahrt", "Am schnellsten erreichen Sie uns telefonisch. Oder kommen Sie einfach vorbei.", "Kontakt", C)
      + f'''<section class="abschnitt" aria-labelledby="erreichen-h"><div class="wrap">
  <h2 id="erreichen-h">So erreichen Sie uns</h2>
  <div class="kontakt-raster">
    <div><h3>Telefon</h3><p class="gross">{TEL}</p><p class="klein">Fax {D["fax_anzeige"]}</p></div>
    <div><h3>E-Mail</h3><p>{MAIL}</p></div>
    <div><h3>Terminanfrage</h3><p><a href="../termin/">Zum Formular</a></p><p class="klein">Unverbindlich, wir melden uns zurück.</p></div>
    <div><h3>Öffnungszeiten</h3>{zeiten_tabelle()}</div>
  </div>
</div></section>
<section class="abschnitt abschnitt-hell" aria-labelledby="anfahrt"><div class="wrap raster-2">
  <div class="abschnitt-kopf"><p class="eyebrow">Anfahrt</p><h2 id="anfahrt">Am Marktplatz in Ochsenhausen</h2><address>{ADR}</address>
  <p><a href="{OSM}" rel="noopener">Route mit OpenStreetMap</a> <span class="klein">(externe Website)</span><br><a href="{GMAPS}" rel="noopener">Route mit Google Maps</a> <span class="klein">(externe Website)</span></p></div>
  <div>{S.liste_linien([
      ("Aus Biberach und Laupheim", "Wahl Optik liegt mitten in Ochsenhausen am Marktplatz. " + ph("Kurze Anfahrtsbeschreibung aus Biberach und Laupheim, zum Beispiel über welche Straße")),
      ("Parken", ph("Parkmöglichkeiten in der Nähe des Marktplatzes")),
      ("Bus", ph("Nächste Bushaltestelle und Linien")),
      ("Zugang", ph("Stufen am Eingang, Türbreite, Hilfe beim Eintreten")),
      ("Online", ph("Facebook-Seite und Instagram-Konto: vorhanden und gepflegt? Dann nur als Textlink")),
  ])}</div>
</div></section>''' + S.cta_band("../"), C)

# Terminanfrage ---------------------------------------------------------------
C = [("termin/", "Termin anfragen")]
ANLIEGEN = ["Sehtest und Brillenberatung", "Kontaktlinsen anpassen", "Kontaktlinsen nachbestellen", "Führerschein-Sehtest", "Kinderbrille", "Low-Vision-Beratung", "Werkstatt oder Service"]
ZEIT = ["Vormittags", "Nachmittags", "Samstagvormittag", "Egal"]
radios = "".join(f'<label class="choice" for="an{i}"><input type="radio" id="an{i}" name="anliegen" value="{esc(a)}" aria-describedby="anliegen-err"><span>{a}</span></label>' for i, a in enumerate(ANLIEGEN))
zeitr = "".join(f'<label class="choice" for="zt{i}"><input type="radio" id="zt{i}" name="zeit" value="{esc(a)}"><span>{a}</span></label>' for i, a in enumerate(ZEIT))
FORM = f'''<div id="fehler" class="fehler-box" role="alert" tabindex="-1" hidden></div>
<form id="terminform" class="formular" novalidate>
  <p class="klein">Pflichtfelder sind mit <span aria-hidden="true">*</span><span class="sr-only">Sternchen</span> markiert.</p>
  <div class="feld"><label for="name">Name <span aria-hidden="true">*</span></label><input id="name" name="name" type="text" autocomplete="name" required aria-describedby="name-err"><p class="feld-fehler" id="name-err" hidden></p></div>
  <fieldset class="feld"><legend>Wie erreichen wir Sie? <span aria-hidden="true">*</span></legend>
    <p class="klein" id="kontakt-hilfe">Telefon oder E-Mail, eins genügt.</p>
    <label for="tel">Telefon</label><input id="tel" name="tel" type="tel" autocomplete="tel" aria-describedby="kontakt-hilfe kontakt-err">
    <label for="email">E-Mail</label><input id="email" name="email" type="email" autocomplete="email" aria-describedby="kontakt-hilfe email-err">
    <p class="feld-fehler" id="kontakt-err" hidden></p><p class="feld-fehler" id="email-err" hidden></p>
  </fieldset>
  <fieldset class="feld"><legend>Worum geht es? <span aria-hidden="true">*</span></legend>{radios}<p class="feld-fehler" id="anliegen-err" hidden></p></fieldset>
  <fieldset class="feld"><legend>Wann passt es Ihnen meistens?</legend>{zeitr}</fieldset>
  <div class="hp" aria-hidden="true"><label for="website">Bitte leer lassen</label><input id="website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
  <div class="feld"><label class="choice" for="ds"><input type="checkbox" id="ds" name="datenschutz" aria-describedby="ds-err"><span>Ich habe die <a href="../datenschutz/">Datenschutzhinweise</a> gelesen und bin einverstanden, dass Wahl Optik mich zur Terminabsprache kontaktiert. <span aria-hidden="true">*</span></span></label><p class="feld-fehler" id="ds-err" hidden></p></div>
  <button class="btn btn-rot" type="submit">Anfrage prüfen (Entwurf, sendet nichts)</button>
  <p id="status" class="status" role="status" tabindex="-1"></p>
</form>'''
seite("termin/", "Termin anfragen bei Wahl Optik",
      "Unverbindliche Terminanfrage bei Wahl Optik in Ochsenhausen für Sehtest, Brillenberatung, Kontaktlinsen oder Führerschein-Sehtest. Oder anrufen: 07352 4000.",
      kopf("Termin anfragen", f"Am schnellsten geht es telefonisch unter {TEL}. Wenn Sie lieber schreiben, senden Sie uns hier eine kurze Anfrage. Wir melden uns mit einem Terminvorschlag.", "Termin", C)
      + f'''<section class="abschnitt" aria-labelledby="form-h"><div class="wrap raster-2">
  <div class="abschnitt-kopf">
    <h2 id="form-h">Ihre Anfrage</h2>
    <div class="entwurf-box" role="note"><p><strong>Hinweis zum Entwurf:</strong> Dieses Formular sendet nichts. Ihre Eingaben werden weder gespeichert noch übertragen.</p><p>{ph("Soll es eine Online-Terminanfrage geben? Wenn ja: per E-Mail an welche Adresse, über einen Formulardienst mit Auftragsverarbeitung oder über ein Terminsystem?")}</p></div>
    <p>Die Anfrage ist unverbindlich und noch kein fester Termin. {ph("Antwortzeit, zum Beispiel innerhalb eines Werktags")}</p>
    <p>Bitte tragen Sie keine Angaben zu Augenerkrankungen ein. Darüber sprechen wir persönlich.</p>
  </div>
  <div>{FORM}</div>
</div></section>''', C)

# Impressum (Angaben aus dem heutigen Impressum, belegt) -------------------------
C = [("impressum/", "Impressum")]
seite("impressum/", "Impressum", "Impressum von Wahl Optik, Inhaber Alfred Wahl e.K., Marktplatz 37, 88416 Ochsenhausen.",
      kopf("Impressum", "", "Rechtliches", C) + f'''<section class="abschnitt" aria-labelledby="imp-h"><div class="wrap fliesstext schmal">
<p class="entwurf-box">Angaben übernommen aus dem heutigen Impressum auf wahl-optik.de (Stand 29.11.2026). Vor dem Livegang rechtlich prüfen lassen. Keine Rechtsberatung.</p>
<h2 id="imp-h">Angaben nach § 5 DDG</h2>
<p>Wahl Optik<br>Inhaber: Alfred Wahl e.K.<br>{ADR}</p>
<h3>Kontakt</h3><p>Telefon {TEL}<br>Telefax {D["fax_anzeige"]}<br>E-Mail {MAIL}</p>
<h3>Handelsregister</h3><p>Registergericht {D["registergericht"]}, {D["hra"]}</p>
<h3>Umsatzsteuer-Identifikationsnummer</h3><p>nach § 27a Umsatzsteuergesetz: {D["ust_id"]}</p>
<h3>Berufsbezeichnung und berufsrechtliche Regelungen</h3><p>Berufsbezeichnung: staatlich geprüfter Augenoptikermeister, verliehen in der Bundesrepublik Deutschland. Zuständige Kammer und Aufsichtsbehörde: Handwerkskammer für Schwaben, Siebentischstraße 52 bis 58, 86161 Augsburg. Es gilt die Handwerksordnung, einsehbar unter gesetze-im-internet.de.</p>
<h3>Verband</h3><p>Zentralverband der Augenoptiker und Optometristen, Alexanderstraße 25A, 40210 Düsseldorf</p>
<h3>Berufshaftpflichtversicherung</h3><p>AXA Konzern Aktiengesellschaft, Colonia-Allee 10 bis 20, 51067 Köln</p>
<h3>Verbraucherstreitbeilegung</h3><p>Wir nehmen an einem Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teil. Zuständig ist die Universalschlichtungsstelle des Zentrums für Schlichtung e.V., Straßburger Straße 8, 77694 Kehl am Rhein.</p>
<h3>Hinweis zur Schreibweise</h3><p>{ph("Verbindliche Schreibweise des Firmennamens: Wahl Optik (Impressum, Logo) oder Optik Wahl (heutige Seitentitel)")}</p>
</div></section>''', C)

# Datenschutz (Vorlage) --------------------------------------------------------
C = [("datenschutz/", "Datenschutz")]
seite("datenschutz/", "Datenschutzerklärung (Vorlage)", "Datenschutzhinweise von Wahl Optik, Ochsenhausen. Entwurf als Vorlage.",
      kopf("Datenschutz", "", "Rechtliches", C) + f'''<section class="abschnitt" aria-labelledby="ds-h"><div class="wrap fliesstext schmal">
<p class="entwurf-box">Vorlage für den Entwurf, keine Rechtsberatung. Die endgültige Erklärung prüft ein Rechtstext-Dienst, der Berufsverband oder eine Anwältin bzw. ein Anwalt.</p>
<h2 id="ds-h">Verantwortlich</h2><p>Wahl Optik, Inhaber Alfred Wahl e.K., {D["strasse"]}, {D["plz"]} {D["ort"]}, Telefon {TEL}, E-Mail {MAIL}</p>
<h2>Was diese Website tut</h2><p>Diese Website setzt keine Cookies, nutzt kein Tracking, lädt keine Schriften, Karten oder Videos von anderen Anbietern und speichert nichts in Ihrem Browser. Links zu OpenStreetMap und Google Maps öffnen erst nach Ihrem Klick die Website des jeweiligen Anbieters.</p>
<h2>Hosting</h2><p>{ph("Name und Anschrift des Hosters im Echtbetrieb sowie Angaben zu Server-Protokollen")}</p>
<h2>Terminanfrage</h2><p>{ph("Wohin die Terminanfrage im Echtbetrieb geht, Rechtsgrundlage, Speicherdauer, Auftragsverarbeitung")}</p>
<h2>Ihre Rechte</h2><p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch sowie das Recht, sich bei einer Datenschutz-Aufsichtsbehörde zu beschweren. {ph("Zuständige Aufsichtsbehörde (Baden-Württemberg) und weitere Pflichtangaben")}</p>
</div></section>''', C)

# Barrierefreiheit ---------------------------------------------------------------
C = [("barrierefreiheit/", "Barrierefreiheit")]
seite("barrierefreiheit/", "Erklärung zur Barrierefreiheit", "So ist die Website von Wahl Optik barrierearm gestaltet und so erreichen Sie uns bei Problemen.",
      kopf("Barrierefreiheit", "Wir möchten, dass alle diese Website gut nutzen können.", "Barrierefreiheit", C) + f'''<section class="abschnitt" aria-labelledby="bf-h"><div class="wrap fliesstext schmal">
<h2 id="bf-h">Was wir umgesetzt haben</h2>
<p>Die Website richtet sich nach den Web Content Accessibility Guidelines 2.2, Stufe AA. Sie lässt sich mit der Tastatur bedienen, hat gut lesbare Schrift ab 18 Pixel, ausreichende Kontraste und funktioniert bis 320 Pixel Breite ohne seitliches Scrollen. Die Markenfarbe Rot nutzen wir für Text nur in einem dunkleren Ton, damit der Kontrast ausreicht.</p>
<p>Geprüft wurde automatisch mit axe-core bei 375 und 1280 Pixel Breite. Eine Prüfung mit Screenreadern steht noch aus.</p>
<h2>Probleme melden</h2><p>Wenn Ihnen etwas auffällt, rufen Sie uns an unter {TEL} oder schreiben Sie an {MAIL}.</p>
</div></section>''', C)

# Sitemap ----------------------------------------------------------------------
C = [("sitemap/", "Sitemap")]
from kern import NAV, FUSS_A, FUSS_B
_alle = list(dict.fromkeys(NAV + FUSS_A + FUSS_B))
seite("sitemap/", "Sitemap", "Alle Seiten der Website von Wahl Optik in Ochsenhausen im Überblick.",
      kopf("Sitemap", "", "Übersicht", C) + '<section class="abschnitt" aria-label="Alle Seiten"><div class="wrap"><ul class="sitemap"><li><a href="../">Startseite</a></li>'
      + "".join(f'<li><a href="../{p}">{n}</a></li>' for p, n in _alle) + "</ul></div></section>", C)
