"""Seiten von Wahl Optik, aufgebaut wie die heutige wahl-optik.de (Menü, Unterseiten, Abschnitte), Inhalte neu formuliert.
Jede Seite ist eine Folge von Sektionen aus sektionen.py. Quellen je Abschnitt: docs/abgleich-alt-neu.md.
Neue Seite: seite(pfad, titel, beschreibung, inhalt, brotkrumen)."""
from kern import D, TEL, MAIL, ADR, OSM, GMAPS, OPTIK, esc, ph, lade, zeiten_tabelle
import sektionen as S

P = {}
R = "{PRE}"          # relativer Pfad zur Wurzel, setzt der Rahmen ein
M = lade("marken.json", {})


def seite(path, title, desc, content, crumbs=None, extra=None):
    P[path] = (title, desc, content, crumbs, extra)


def kopf(h1, lead, eyebrow, crumbs, bild=""):
    return S.seitenkopf(h1, lead, eyebrow, crumbs, R, bild)


OP = ("optik/", "Optik")

# Startseite: Abschnitte und Reihenfolge wie wahl-optik.de --------------------------
# 1 Bühne mit Claim, 2 zweites Bühnenbild "Qualität vom Augenoptiker-Meister" mit Stichpunkten,
# 3 Einleitung "Wahl Optik in Ochsenhausen", 4 vier Kacheln Kontaktlinsen, Gläser, Optik, Service,
# 5 Fußbereich mit Kontakt, Öffnungszeiten und Einfach Gut Sehen.
seite("", "Optiker in Ochsenhausen: Brillen und Sehtest",
      "Wahl Optik am Marktplatz 37 in Ochsenhausen: Markenbrillen, Gläser, Kontaktlinsen, 3-D-Augenglasbestimmung, Führerschein-Sehtest und eigene Werkstatt. Telefon 07352 4000.",
      S.hero_start() + S.meister_band() + S.intro_start() + S.teaser_start() + S.besuch_block(R))

# Über uns ------------------------------------------------------------------------
C = [("ueber-uns/", "Über uns")]
ZEIT = [
    ("1941", "Herr und Frau Wahl senior kaufen das Haus Auf der Wies 18 in Babenhausen. Dort entstehen Produktionsräume für Bürsten, Pinsel, Korb- und Seilerwaren, die im eigenen Verkaufsraum angeboten werden. Später wird das Haus für den Verkauf von Spielwaren erweitert."),
    ("1945", "Die Familie Wahl eröffnet eine Abteilung für Spielwaren, teils selbst gefertigt, etwa Schaukelpferde aus Holz."),
    ("1983", "Nach über 40 Jahren übernimmt Alfred Wahl, staatlich geprüfter Augenoptiker und Augenoptikermeister, die Räume seiner Eltern und eröffnet das Optikfachgeschäft Wahl Optik. " + ph("Gründungsjahr klären: Über uns auf wahl-optik.de nennt 1983, ein Banner auf wahl-optik.de nennt Seit 1984")),
    ("1989", "Eröffnung des Geschäfts in Ochsenhausen."),
    ("2015", "Tochter Florentina Wahl unterstützt ihren Vater als Augenoptikermeisterin und leitet die Niederlassung in Babenhausen. " + ph("Aktuelle Rolle von Florentina Wahl und wie sie genannt werden möchte")),
    ("2022", "Das Geschäft in Babenhausen wird verkauft, der Firmenname Wahl Optik bleibt dort erhalten. Ochsenhausen ist seitdem das Hauptgeschäft der Familie Wahl."),
]
seite("ueber-uns/", "Über uns: Familienbetrieb Wahl Optik",
      "Wahl Optik ist ein inhabergeführter Familienbetrieb mit Geschichte. Seit 1989 am Marktplatz in Ochsenhausen, Inhaber ist Augenoptikermeister Alfred Wahl.",
      kopf("Ein Familienbetrieb mit Geschichte.", "Mehrere Generationen der Familie Wahl sind ihrer Berufung nachgegangen. Heute ist das Geschäft am Marktplatz in Ochsenhausen das Hauptgeschäft der Familie.", "Über uns", C,
           S.foto("Geschäft am Marktplatz in Ochsenhausen", "bild-breit", "wahl-optik-in-ochsenhausen.jpg"))
      + S.abschnitt("geschichte-h", "Von Babenhausen nach Ochsenhausen.", S.zeitleiste(ZEIT), "Geschichte", lead="Was 1941 mit Bürsten, Körben und Spielwaren begann, ist heute ein Fachgeschäft für Augenoptik.")
      + S.abschnitt("team-h", "Die Menschen hinter Wahl Optik.", S.kacheln([
          ("Alfred Wahl", f"Inhaber, {esc(D['inhaber_beruf'])}. Gründer von Wahl Optik."),
          ("Florentina Wahl", "Augenoptikermeisterin, seit 2015 im Familienbetrieb."),
          ("Unser Team", "Bei uns arbeiten ausschließlich Augenoptikerinnen, Augenoptiker und Meister. " + ph("Weitere Teammitglieder mit Name, Beruf und Schwerpunkt, nur mit schriftlicher Einwilligung")),
      ], 3), "Team", grau=True)
      + S.meister_band()
      + S.abschnitt("haltung-h", "Augenoptiker mit Leib und Seele.", "<p>Wir lieben unseren Beruf. Das merken Sie bei der Beratung und bei jeder Brille, die in Handarbeit und mit moderner Technik bei uns im Haus gefertigt wird.</p><p>Wir nehmen uns Zeit für Sie. Jede Brille erhalten Sie bei uns mit Zufriedenheitsgarantie, alles aus einer Hand.</p>", "Haltung",
                    seite=S.foto("Team im Geschäft, nur mit Einwilligung aller Gezeigten"))
      + S.anruf("Lernen Sie uns kennen.", "Am besten persönlich bei uns am Marktplatz. Oder rufen Sie uns an.")
      , C)

# Leistungen ----------------------------------------------------------------------
C = [("leistungen/", "Leistungen")]
seite("leistungen/", "Leistungen: Sehtest, Werkstatt, Service",
      "Leistungen von Wahl Optik in Ochsenhausen: kostenloser Sehtest, 3-D-Augenglasbestimmung, Führerschein-Sehtest, eigene Werkstatt, Brillen-Check, Ultraschallreinigung, Service-Zertifikat.",
      kopf("Mehr als nur Worte.", "Wir sind Augenoptiker mit Leib und Seele. Profitieren Sie von unseren Leistungen, von der Messung bis zur Pflege Ihrer Brille, alles aus einer Hand.", "Leistungen", C)
      + f'''<section class="kapitel" aria-labelledby="messen-h"><div class="wrap">
  {S.kopf_zentral("messen-h", "Messen und prüfen", "Wie gut sehen Sie wirklich?", "Eine Verschlechterung kommt oft schleichend. Darum messen wir genau.")}
  {S.karten_links([
      ("optik/sehtests/", "Kostenloser Sehtest", "Ohne Termin und ohne Wartezeit. Sie erfahren sofort, wie gut Sie sehen. Bitte bringen Sie Ihre Brille mit.", "auge"),
      ("optik/sehtests/#messung", "3-D-Augenglasbestimmung", "Mit einem modernen 3-D-Messsystem ermitteln wir Ihre genauen Dioptrienwerte.", "glas"),
      ("optik/sehtests/#fuehrerschein", "Führerschein-Sehtest", "Amtlich zugelassene Sehteststelle. Bitte Personalausweis oder Reisepass mitbringen.", "brille"),
  ], R, "drei")}
</div></section>'''
      + S.anruf("Sehtest ohne Termin, Beratung gern mit Termin.", "Rufen Sie an, wenn Sie für eine ausführliche Beratung einen festen Termin möchten.")
      + f'''<section class="kapitel grau" aria-labelledby="werkstatt-h"><div class="wrap">
  <div class="zwei"><div class="kapitel-kopf"><p class="eyebrow">Werkstatt</p><h2 id="werkstatt-h">Handwerkliche Präzision im eigenen Haus.</h2>
  <p class="kopf-sub links">Die hauseigene Augenoptiker-Werkstatt macht uns flexibel und unabhängig.</p></div>
  <div>{S.kacheln([
      ("Fertigung vor Ort", "Moderne Ausstattung unserer Werkstatt und hochwertige Fertigung direkt im Geschäft."),
      ("Handwerkliche Genauigkeit", "Unser Personal arbeitet auf dem neuesten Stand der Technik."),
      ("Brillen-Check, kostenlos", "Ultraschallreinigung, Inspektion Ihrer Brille, Kontrolle des Sitzes, anatomische Anpassung und bei Bedarf neue Pads."),
      ("Ultraschallreinigung, kostenlos", "Auch mit Mikrofasertuch bleibt Schmutz in Ecken, Kanten und Rillen. Die Ultraschallreinigung entfernt ihn schonend und gründlich."),
  ])}</div></div>
  {S.foto("Werkstatt mit Arbeitsplatz und Schleifautomat", "bild-breit")}
</div></section>'''
      + f'''<section class="kapitel" aria-labelledby="sicher-h"><div class="wrap">
  {S.kopf_zentral("sicher-h", "Sicherheit", "Gut versorgt, auch nach dem Kauf.")}
  <ul class="bento zusagen">
    <li class="bento-kachel b0 hervor"><h3>Zufriedenheitsgarantie</h3><p>Jede Brille erhalten Sie bei uns mit Zufriedenheitsgarantie, aus einer Hand.</p><p class="klein">{ph("Bedingungen der Zufriedenheitsgarantie (was gilt, wie lange)")}</p></li>
    <li class="bento-kachel b1"><h3>Service-Zertifikat</h3><p>50 Prozent Preisvorteil bei Verlust oder Beschädigung Ihrer bei uns gekauften Brille ab 100 Euro, innerhalb von 24 Monaten.</p><p class="klein">Gilt für die gleiche Sehstärke. Sonnenbrillen und Aktionsware sind ausgenommen. Alle Unterlagen erhalten Sie mit Ihrer Servicemappe.</p></li>
    <li class="bento-kachel b2"><h3>Persönliche Beratung</h3><p>Wir nehmen uns Zeit für Sie.</p></li>
    <li class="bento-kachel b3"><h3>Qualifizierte Mitarbeiter</h3><p>Bei uns arbeiten ausschließlich Augenoptikerinnen, Augenoptiker und Meister.</p></li>
  </ul>
</div></section>'''
      + f'''<section class="kapitel grau" aria-labelledby="mehr-h"><div class="wrap">
  {S.kopf_zentral("mehr-h", "Für alle", "Kontaktlinsen und Kinderbrillen.")}
  {S.karten_links([
      ("optik/kontaktlinsen/#probetragen", "Kontaktlinsen-Probetragen", "Sie wollten schon immer einmal Kontaktlinsen ausprobieren? Bei uns tragen Sie Ihre Wunschlinsen zur Probe.", "linse"),
      ("optik/kinderbrillen/", "Zeit für Ihr Kind", "Kinder sind bei uns besondere Kunden. Wir suchen gemeinsam ein Modell aus, das passt und gefällt.", "kind"),
  ], R, "zwei-b")}
</div></section>'''
      + S.faq("faq-h", [
          ("Kostet der Sehtest etwas?", "Nein. Unser Sehtest ist kostenlos, ohne Termin und ohne Wartezeit. Bitte bringen Sie Ihre aktuelle Brille mit."),
          ("Was brauche ich für den Führerschein-Sehtest?", "Ihren Personalausweis oder Reisepass. Wir sind eine amtlich zugelassene Sehteststelle."),
          ("Was gehört zum kostenlosen Brillen-Check?", "Ultraschallreinigung, Inspektion der Brille, Kontrolle des Sitzes, anatomische Anpassung und bei Bedarf neue Pads."),
          ("Was deckt das Service-Zertifikat ab?", "Bei Verlust oder Beschädigung Ihrer bei uns gekauften Brille ab 100 Euro erhalten Sie innerhalb von 24 Monaten 50 Prozent Preisvorteil auf eine Brille mit gleicher Sehstärke. Sonnenbrillen und Aktionsware sind ausgenommen."),
          ("Kann ich Kontaktlinsen erst ausprobieren?", "Ja. Ihre Wunsch-Kontaktlinsen können Sie bei uns zur Probe tragen."),
      ])
      + S.anruf("Fragen zu unseren Leistungen?", "Wir beraten Sie gern am Telefon."), C)

# Optik im Überblick --------------------------------------------------------------------
C = [OP]
seite("optik/", "Optik: Brillen, Gläser, Kontaktlinsen",
      "Optik bei Wahl Optik in Ochsenhausen: Fassungen, Gläser, Kontaktlinsen, Low Vision, Sehtests und Kinderbrillen im Überblick.",
      kopf("Optik.", "Alles rund ums gute Sehen: von der Fassung über das passende Glas bis zur Kontaktlinse.", "Im Überblick", C)
      + f'''<section class="kapitel" aria-labelledby="bereiche-h"><div class="wrap">{S.kopf_zentral("bereiche-h", "Sechs Bereiche", "Wählen Sie Ihr Thema.")}{S.karten_links([
          (p, n, t, ic) for (p, n, t), ic in zip(OPTIK, ["brille", "glas", "linse", "lupe", "auge", "kind"])], R, "sechs")}</div></section>'''
      + S.anruf("Nicht sicher, wo Sie anfangen sollen?", "Rufen Sie an. Wir sagen Ihnen, was für Ihre Augen sinnvoll ist."), C)

# Fassungen (wie wahl-optik.de/optik/fassungen/) ---------------------------------------
C = [OP, ("optik/fassungen/", "Fassungen")]
vor = M.get("fassungen_vorgestellt", [])
karten = "".join(f'''<li class="marke-karte mk{i}"><a href="{R}optik/fassungen/{m["slug"]}/"><span class="m-name">{esc(m["name"])}</span><span class="m-stil">{esc(m["kurz"])}</span><span class="kachel-mehr" aria-hidden="true">Mehr zur Marke</span></a></li>''' for i, m in enumerate(vor))
seite("optik/fassungen/", "Fassungen und Markenbrillen in Ochsenhausen",
      "Brillenfassungen bei Wahl Optik in Ochsenhausen: Emporio Armani, Ray-Ban, Sea2See, Jooly, Jaguar, Converse und viele weitere Marken. Persönliche Beratung.",
      kopf("Fassungen.", "Träumen Sie nicht nur von einer Brille, die wirklich zu Ihnen passt. In unseren ausgesuchten Kollektionen finden wir gemeinsam Ihre zukünftige Lieblingsbrille.", "Optik", C,
           S.foto("Fassungswand im Geschäft", "bild-breit"))
      + S.abschnitt("auswahl-h", "Große Auswahl. Keine Qual der Wahl.",
                    "<p>Unsere Auswahl ist groß, aber sie muss keine Qual der Wahl werden. Mit fachgerechter Beratung finden wir die Brille, die Ihnen am besten steht und Ihren Anforderungen gerecht wird. Dafür nehmen wir uns Zeit. Es geht schließlich um Ihre schönen Augenblicke.</p>"
                    "<p>Eine Brille kann Ihre Ausstrahlung verändern oder ganz unauffällig in Ihrem Gesicht verschwinden. Sie kann im modischen Trend liegen oder in der klassischen Linie. Wonach Ihnen auch ist: Bei uns finden Sie die passende Brille.</p>", "Beratung")
      + f'''<section class="kapitel grau" aria-labelledby="vorgestellt-h"><div class="wrap">
  {S.kopf_zentral("vorgestellt-h", "Kollektionen", "Marken im Porträt.", "Sechs Marken stellen wir Ihnen ausführlicher vor.")}
  <ul class="marken-karten">{karten}</ul>
  <p class="klein zentriert-p">{ph("Auswahl der vorgestellten Marken bestätigen. Jaguar und Converse haben auf wahl-optik.de eigene Seiten, sind dort aber nirgends verlinkt: noch im Sortiment?")}</p>
</div></section>'''
      + f'''<section class="kapitel" aria-labelledby="wand-h"><div class="wrap">
  {S.kopf_zentral("wand-h", "Außerdem im Sortiment", "Viele weitere Marken.", "Wie unsere Logowand im Geschäft: Diese Marken finden Sie bei uns. Probieren Sie am besten vor Ort.")}
  {S.marken_schrift(M.get("fassungen_logowand", []))}
  <p class="klein zentriert-p">{ph("Markenliste aktuell? Logos nur mit Freigabe der Hersteller, bis dahin als Schriftzug. Quelle jeder Marke: docs/marken-quellen.md")}</p>
</div></section>'''
      + S.anruf("Ihre Lieblingsbrille wartet.", "Am besten probieren Sie bei uns auf. Rufen Sie an, dann nehmen wir uns ganz in Ruhe Zeit für Sie."), C)

for i, m in enumerate(vor):
    Cm = C + [(f"optik/fassungen/{m['slug']}/", m["name"])]
    andere = [x for x in vor if x["slug"] != m["slug"]]
    seite(f"optik/fassungen/{m['slug']}/", f"{m['name']}: Brillen bei Wahl Optik",
          f"{m['name']} Brillenfassungen bei Wahl Optik in Ochsenhausen. {m['kurz']}",
          kopf(esc(m["name"]) + ".", esc(m["kurz"]), "Marke", Cm)
          + f'''<section class="kapitel" aria-labelledby="marke-h"><div class="wrap"><div class="kapitel-inhalt mit-seite">
  <div class="fliesstext"><h2 id="marke-h" class="h-mittel">Über die Kollektion</h2>{"".join(f"<p>{esc(a)}</p>" for a in m["absaetze"])}<p class="gross-text">Neugierig? Mehr dazu bei uns im Geschäft.</p></div>
  <aside class="kapitel-seite"><div class="schriftzug mk{i}" aria-hidden="true"><span class="m-name">{esc(m["name"])}</span></div>
  <p class="klein">Schriftzug statt Logo, bis die Freigabe des Herstellers vorliegt.</p></aside>
</div></div></section>'''
          + f'''<section class="kapitel grau" aria-labelledby="bilder-h"><div class="wrap">
  <div class="kapitel-kopf"><p class="eyebrow">Bilder</p><h2 id="bilder-h">Kollektion ansehen.</h2></div>
  <div class="galerie">{S.foto(f"Kollektionsbilder {m['name']}", "", ", ".join(m["bilder"]))}{S.foto(f"Eigenes Foto: {m['name']} im Regal bei Wahl Optik")}</div>
</div></section>'''
          + S.anruf(f"{esc(m['name'])} aufprobieren?", "Rufen Sie an und fragen Sie nach den aktuellen Modellen.")
          + f'''<section class="kapitel" aria-labelledby="weitere-m-h"><div class="wrap">
  {S.kopf_zentral("weitere-m-h", "", "Weitere Marken.")}
  {S.marken_schrift(andere, "klein-wand", f"{R}optik/fassungen/")}
  <p class="zentriert-p"><a class="link-pfeil" href="{R}optik/fassungen/">Alle Fassungen und Marken</a></p>
</div></section>''', Cm)

# Gläser --------------------------------------------------------------------------
C = [OP, ("optik/glaeser/", "Gläser")]
GLAS = [
    ("einstaerken", "Einstärkengläser", "Für eine Entfernung: Ferne oder Nähe.",
     ["Einstärkengläser sind genau richtig, wenn Sie nur in einer Entfernung besser sehen möchten, also entweder in der Ferne oder in der Nähe.", "Dann sind Sie damit bestens versorgt."],
     ["Scharf in einer Entfernung", "Für die Ferne oder für die Nähe"]),
    ("gleitsicht", "Gleitsichtgläser", "Stufenlos scharf, ohne sichtbare Trennkante.",
     ["Gleitsichtgläser ermöglichen stufenlos scharfes Sehen in den unterschiedlichsten Entfernungen. Der Clou: Sie haben keine Trennkante und kein eingeschliffenes Fenster wie Bifokalgläser und sehen aus wie Einstärkengläser. So verbinden Sie komfortables Sehen mit einem jugendlichen Aussehen.",
      "Bei Gleitsichtgläsern gibt es große Qualitätsunterschiede. Je besser das Glas, desto größer die Schärfenbereiche und desto angenehmer das Sehen.",
      "Damit Sie die Vorteile wirklich nutzen, sind eine individuelle, fachgerechte Augenglasbestimmung und Beratung besonders wichtig."],
     ["Scharf in allen Entfernungen", "Keine sichtbare Trennkante", "Qualität entscheidet über die Größe der Schärfenbereiche"]),
    ("bildschirm", "Gläser für die Bildschirmarbeit", "Gutes Sehen am Arbeitsplatz.",
     ["Am Bildschirm stellt die Arbeit besondere Anforderungen an Ihre Augen, und die brauchen besondere Lösungen.",
      "Es gibt Gläser, die speziell für das Sehen in mittlerer bis naher Entfernung entwickelt sind. Sie eignen sich besonders für die Arbeit am Computer.",
      "Welchen Sehbereich brauchen Sie am Arbeitsplatz? Wir beraten Sie gern."],
     ["Für mittlere bis nahe Entfernung", "Besonders geeignet für die Arbeit am Computer"]),
    ("bifokal", "Bifokalgläser", "Zwei Bereiche in einem Glas.",
     ["Bifokalgläser bestehen aus zwei Teilen: oben das Fernteil, unten das Nahteil. Durch den oberen Bereich blicken Sie in die Ferne, durch den unteren in die Nähe.",
      "Hintergrund: Mit zunehmendem Alter lässt die Anpassungsfähigkeit der Augenlinse nach. Sie stellt sich nicht mehr so gut auf verschiedene Entfernungen ein, und scharfes Sehen in der Nähe wird schwieriger."],
     ["Oben Ferne, unten Nähe", "Sichtbare Trennung der beiden Bereiche"]),
]
glasmarken = "".join(f'<li class="glasmarke"><span class="gm-name">{esc(g["name"])}</span><span class="gm-text">Glasmarke, die wir auf unserer heutigen Website führen.</span></li>' for g in M.get("glaeser", []))
seite("optik/glaeser/", "Brillengläser: Gleitsicht, Bildschirm, Einstärken",
      "Brillengläser bei Wahl Optik in Ochsenhausen: Einstärkengläser, Gleitsichtgläser, Gläser für die Bildschirmarbeit und Bifokalgläser. Glasmarken Shamir und Visall.",
      kopf("Brillenglas ist nicht gleich Brillenglas.", "Moderne Fertigung und hochbrechende Glasmaterialien machen heute fast alles möglich. Auch bei hohen Sehstärken entstehen dünne, ästhetische Gläser.", "Gläser", C,
           S.foto("Brillengläser im Detail", "bild-breit", "glasses-625769_1920_750x300.jpg"))
      + S.anker_uebersicht("uebersicht-h", "Glasarten", "Welches Glas passt zu Ihnen?", "Vier Glasarten im Überblick. Ein Klick führt zur ausführlichen Beschreibung.", [(a, n, k) for a, n, k, _, _ in GLAS])
      + "".join(S.detail(a, f"Glasart {i + 1:02d}", n, t, m, grau=(i % 2 == 0), grafik=S.glas_schema(a)) for i, (a, n, k, t, m) in enumerate(GLAS))
      + S.anruf("Welches Glas passt zu Ihnen?", "Grundlage jeder Brille ist eine fachgerechte Augenglasbestimmung. Rufen Sie an, wir beraten Sie gern.")
      + f'''<section class="kapitel" aria-labelledby="glasmarken-h"><div class="wrap">
  {S.kopf_zentral("glasmarken-h", "Glasmarken", "Mit führenden Herstellern.", "Wir arbeiten mit führenden Glasherstellern zusammen und sind stets auf dem neuesten Stand der Technik. Für Ihr Augenwohl und Ihre Lebensqualität.")}
  <ul class="glasmarken">{glasmarken}</ul>
  <p class="klein zentriert-p">{ph("Glasmarken bestätigen oder ergänzen, je Marke ein Satz zur Beschreibung und ob auf den Hersteller verlinkt werden soll (heute nur Logos ohne Link)")}</p>
</div></section>'''
      + S.abschnitt("blau-h", "Was ist blaues Licht?", "<p>" + ph("Informationen zu Blaulicht und Blaulichtfilter-Gläsern. Auf wahl-optik.de verweist ein Knopf auf ein Merkblatt (blue-zero.pdf), die Datei ist nicht mehr erreichbar. Bitte neues Merkblatt oder Text liefern.") + "</p>", "Blaulicht", grau=True,
                    seite=S.foto("Bildmotiv zum Thema Licht", "", "licht.jpg"))
      + S.abschnitt("abgestimmt-h", "Perfekt auf Sie abgestimmt.", "<p>Brillengläser, perfekt auf Sie und Ihre Bedürfnisse abgestimmt: das Geheimnis für Ihr gutes Sehen.</p><p><a class=\"link-pfeil\" href=\"" + R + "optik/sehtests/#messung\">Zur 3-D-Augenglasbestimmung</a></p>", "Messung"), C)

# Kontaktlinsen ---------------------------------------------------------------------
C = [OP, ("optik/kontaktlinsen/", "Kontaktlinsen")]
LINSEN = [
    ("weich", "Weiche Kontaktlinsen", "Passen sich der Hornhaut stark an.",
     ["Die klassische weiche Kontaktlinse verformt sich sofort auf dem Finger und passt sich in hohem Maß der Hornhaut an.",
      "Trotzdem kommt es auf die Passform an: Die vorgegebene Krümmung darf nicht überschritten werden. Wird der Rand zu stark gedehnt, drückt er auf die Randbereiche von Hornhaut und Lederhaut und schnürt dort Blutgefäße ab. Tückisch ist, dass man das oft erst bei Reizungen und Rötungen bemerkt."],
     ["Sofort angenehm", "Passform trotzdem entscheidend"]),
    ("formstabil", "Formstabile Kontaktlinsen", "Behalten ihre Form, halten länger.",
     ["Die formstabile, oft harte genannte Linse behält ihre Form auch ohne das Auge. Mit ihr brauchen Sie eine kurze Eingewöhnung.",
      "Je gasdurchlässiger die Linse, desto weicher und komfortabler ist sie, vor allem durch den Silikonanteil. In geringem Umfang passt sie sich so Ihrer Hornhaut an. Deshalb fühlt sich eine neue Linse manchmal ungewohnt an, auch mit gleichen Werten. Wie bei neuen Schuhen spüren Sie sie nach einer Weile nicht mehr.",
      "Formstabile Kontaktlinsen haben eine höhere Nutzungsdauer. Bei einigen Augenformen sind sie die einzige sinnvolle Korrektur mit Kontaktlinsen."],
     ["Kurze Eingewöhnung", "Höhere Nutzungsdauer", "Bei manchen Augenformen die einzige Lösung"]),
    ("mehrstaerken", "Mehrstärkenkontaktlinsen", "Ferne und Nähe in einer Linse.",
     ["Mehrstärkenkontaktlinsen gibt es formstabil und weich. Bei den weichen stehen neben klassischen Linsen auch Austauschlinsen zur Wahl.",
      "Sie funktionieren wie eine Brille: Beim Blick geradeaus sehen Sie durch den oberen Teil für die Ferne, beim Lesen automatisch durch den unteren Teil für die Nähe."],
     ["Formstabil oder weich", "Oben Ferne, unten Nähe"]),
    ("austausch", "Austausch-Kontaktlinsen", "Regelmäßig neu, weniger Ablagerungen.",
     ["Austauschsysteme sind weiche Linsen, die nach einer vom Hersteller angegebenen Zeit ersetzt werden. Am häufigsten ist ein Zyklus von vier Wochen; es gibt aber auch Austauschzeiten von 14 Tagen bis zu drei oder sechs Monaten.",
      "Gepflegt werden sie wie jede weiche Linse: reinigen, desinfizieren, mit Kochsalzlösung abspülen. Der Vorteil: In der kurzen Tragezeit bilden sich weniger Ablagerungen."],
     ["Meist alle vier Wochen neu", "Weniger Ablagerungen"]),
    ("tageslinsen", "Tageslinsen", "Einen Tag tragen, dann entsorgen.",
     ["Tageslinsen sind Austauschlinsen, die nur einen Tag getragen und dann entsorgt werden.",
      "Sie sind praktisch, wenn Sie Linsen nur gelegentlich tragen, und empfehlenswert, wenn Sie bestimmte Inhaltsstoffe von Pflegemitteln nicht vertragen. Und bequem: Sie brauchen keine Pflegemittel."],
     ["Ideal für gelegentliches Tragen", "Keine Pflegemittel nötig"]),
]
seite("optik/kontaktlinsen/", "Kontaktlinsen anpassen in Ochsenhausen",
      "Kontaktlinsen bei Wahl Optik in Ochsenhausen: Erstanpassung, Probetragen und Versorgung mit weichen, formstabilen, Mehrstärken-, Austausch- und Tageslinsen.",
      kopf("Kontaktlinsen.", "Immer für Sie da, wenn Ihre Brille mal Pause macht. Wir begleiten Sie von der Erstanpassung bis zur regelmäßigen Versorgung.", "Optik", C,
           S.foto("Kontaktlinsen und Pflegemittel", "bild-breit", "pflegemittel.jpg"))
      + S.abschnitt("was-h", "Klein, fast unsichtbar, ganz schön clever.",
                    "<p>Die Kontaktlinse ist eine kleine Kunststoffschale, die auf der Tränenflüssigkeit schwimmt und Ihre Fehlsichtigkeit korrigiert. Wie ein Brillenglas lässt sie auf der Netzhaut ein scharfes Bild entstehen und ist dabei fast unsichtbar.</p>"
                    + S.haken(["Das Blickfeld wird nicht durch eine Fassung eingeengt.", "Klare Rundumsicht, immer und überall.", "Fast allen Aktivitäten und Bewegungen gewachsen.", "Unsichtbar, Ihre natürliche Erscheinung bleibt.", "Beschlägt und verstaubt nicht."]),
                    "Vorteile")
      + f'''<section class="kapitel grau" aria-labelledby="ablauf-h"><div class="wrap">
  {S.kopf_zentral("ablauf-h", "Anpassung", "Jedes Auge ist einmalig.", "Darum passt nicht jede Standardlinse. Erst nach genauer Untersuchung wählen wir das geeignete System und fertigen die Linse bei Bedarf nach Maß.")}
  <ol class="schritte">
    <li><span class="schritt-nr">1</span><h3>Gespräch</h3><p>Wir klären Tragedauer, Verträglichkeit und Ihre bisherigen Erfahrungen.</p></li>
    <li><span class="schritt-nr">2</span><h3>Messen</h3><p>Ausgehend von Ihrer Sehkraftanalyse untersuchen wir Ihre Augen mit präzisen Messinstrumenten bis ins Detail.</p></li>
    <li><span class="schritt-nr">3</span><h3>Auswählen</h3><p>Wir prüfen, welche Linsenart für Ihre Augen geeignet ist.</p></li>
    <li id="probetragen"><span class="schritt-nr">4</span><h3>Probetragen</h3><p>Ihre Wunsch-Kontaktlinsen können Sie bei uns zur Probe tragen.</p></li>
    <li><span class="schritt-nr">5</span><h3>Einweisung</h3><p>Beim ersten Aufsetzen schulen wir Sie ausführlich.</p></li>
  </ol>
  <p class="klein zentriert-p">{ph("Dauer und Kosten der Kontaktlinsen-Anpassung")}</p>
</div></section>'''
      + S.anruf("Kontaktlinsen ausprobieren?", "Rufen Sie an, dann vereinbaren wir einen Termin zur Anpassung.")
      + S.anker_uebersicht("uebersicht-h", "Linsenarten", "Welche Linse passt zu Ihnen?", "Fünf Linsenarten im Überblick, mit ausführlicher Beschreibung.", [(a, n, k) for a, n, k, _, _ in LINSEN])
      + "".join(S.detail(a, f"Linsenart {i + 1:02d}", n, t, m, grau=(i % 2 == 0)) for i, (a, n, k, t, m) in enumerate(LINSEN))
      + f'''<section class="kapitel" aria-labelledby="linsenmarken-h"><div class="wrap">
  {S.kopf_zentral("linsenmarken-h", "Marken", "Kontaktlinsen dieser Hersteller.")}
  {S.marken_schrift(M.get("kontaktlinsen", []), "klein-wand")}
  <p class="klein zentriert-p">{ph("Kontaktlinsen-Hersteller bestätigen")}</p>
</div></section>'''
      + S.abschnitt("nachbestellen-h", "Kontaktlinsen nachbestellen.", f"<p>Ihre Linsen gehen zur Neige? Rufen Sie uns an unter {TEL} oder schreiben Sie an {MAIL}.</p><p>{ph('Wie läuft das Nachbestellen: Abholung im Geschäft, Versand, Lieferzeit, Pflegemittel?')}</p>", "Versorgung", grau=True)
      + S.faq("faq-h", [
          ("Kann ich Kontaktlinsen erst ausprobieren?", "Ja. Ihre Wunsch-Kontaktlinsen können Sie bei uns zur Probe tragen."),
          ("Passt jede Kontaktlinse?", "Nein. Jedes Auge ist einmalig. Wir untersuchen Ihre Augen genau und wählen erst danach das geeignete System."),
          ("Wie oft wechsle ich Austauschlinsen?", "Am häufigsten alle vier Wochen. Es gibt auch Austauschzeiten von 14 Tagen bis zu drei oder sechs Monaten."),
          ("Brauche ich für Tageslinsen Pflegemittel?", "Nein. Tageslinsen tragen Sie einen Tag und entsorgen sie dann."),
      ]), C)

# Low Vision --------------------------------------------------------------------
C = [OP, ("optik/low-vision/", "Low Vision")]
seite("optik/low-vision/", "Low Vision: Beratung bei Sehbehinderung",
      "Low-Vision-Beratung vor Ort bei Wahl Optik in Ochsenhausen: Sehfunktionen beurteilen, Brillenglas optimieren, vergrößernde Sehhilfen anpassen, Beleuchtung.",
      kopf("Low Vision.", "Beratung vor Ort bei eingeschränktem Sehen. Für Menschen mit Sehbehinderung und ihre Angehörigen.", "Optik", C,
           f'<div class="galerie">{S.foto("Beratung mit vergrößernden Sehhilfen", "", "low-vison.jpg")}{S.foto("Bildmotiv zum Thema Sehen", "", "vision.jpg")}</div>')
      + S.abschnitt("begriff-h", "Was Low Vision bedeutet.", "<p>Low Vision kommt aus dem Englischen und heißt eingeschränktes Sehen. Im Deutschen sagt man Sehbehinderung. Der Begriff umfasst alles, was damit zu tun hat.</p><p>Gemeint ist eine interdisziplinäre und ganzheitliche Betreuung und Versorgung von Menschen mit Sehbehinderung.</p>", "Begriff")
      + f'''<section class="kapitel grau" aria-labelledby="umfang-h"><div class="wrap">
  {S.kopf_zentral("umfang-h", "Beratung", "Was die Betreuung umfasst.")}
  {S.kacheln([
      ("Sehfunktionen beurteilen", "Wir beurteilen Ihre Sehfunktionen, die Refraktion (Fehlsichtigkeit), Ihre Lesefähigkeit und den Vergrößerungsbedarf."),
      ("Brillenglas optimieren", "Wir optimieren die Stärke Ihres Brillenglases."),
      ("Vergrößernde Sehhilfen anpassen", "<p>Wir passen vergrößernde Sehhilfen an:</p>" + S.haken(["optisch vergrößernde Sehhilfen", "elektronisch vergrößernde Sehhilfen"])),
      ("Licht und Ergonomie", "Wir informieren über passende Beleuchtung und ergonomische Hilfen."),
  ])}
  <p class="klein zentriert-p">{ph("Dauer der Low-Vision-Beratung, ob ein Termin nötig ist, ob Hausbesuche möglich sind und welche Hilfsmittel vorrätig sind")}</p>
</div></section>'''
      + S.anruf("Für diese Beratung nehmen wir uns besonders viel Zeit.", "Bitte vereinbaren Sie telefonisch einen Termin."), C)

# Sehtests --------------------------------------------------------------------------
C = [OP, ("optik/sehtests/", "Sehtests")]
seite("optik/sehtests/", "Sehtest und Führerschein-Sehtest",
      "Kostenloser Sehtest ohne Termin, 3-D-Augenglasbestimmung und amtlich zugelassener Führerschein-Sehtest bei Wahl Optik am Marktplatz in Ochsenhausen.",
      kopf("Sehtests.", "Wie gut sehen Sie wirklich? Eine Verschlechterung kommt oft schleichend und wird spät bemerkt. Darum empfiehlt sich einmal im Jahr ein Sehtest beim Augenoptiker oder in der augenärztlichen Praxis.", "Optik", C)
      + f'''<section class="kapitel" aria-labelledby="test-h"><div class="wrap">
  {S.kopf_zentral("test-h", "Drei Wege", "Sehtest, Messung, Führerschein.")}
  <ul class="anker-raster n3">
    <li class="anker-karte"><a href="#kostenlos"><span class="anker-nr">01</span><span class="anker-name">Kostenloser Sehtest</span><span class="anker-text">Ohne Termin, ohne Wartezeit.</span><span class="anker-mehr" aria-hidden="true">Mehr</span></a></li>
    <li class="anker-karte"><a href="#messung"><span class="anker-nr">02</span><span class="anker-name">3-D-Augenglasbestimmung</span><span class="anker-text">Ihre genauen Dioptrienwerte.</span><span class="anker-mehr" aria-hidden="true">Mehr</span></a></li>
    <li class="anker-karte"><a href="#fuehrerschein"><span class="anker-nr">03</span><span class="anker-name">Führerschein-Sehtest</span><span class="anker-text">Amtlich zugelassene Sehteststelle.</span><span class="anker-mehr" aria-hidden="true">Mehr</span></a></li>
  </ul>
</div></section>'''
      + f'''<section class="kapitel grau detail" id="kostenlos" aria-labelledby="kostenlos-h"><div class="wrap"><div class="kapitel-kopf"><p class="eyebrow">01</p><h2 id="kostenlos-h">Kostenloser Sehtest.</h2></div>
  <div class="kapitel-inhalt mit-seite"><div class="fliesstext"><p>Nutzen Sie unseren kostenlosen Sehtest ohne Termin und ohne Wartezeit. Sie erfahren sofort, wie gut Sie sehen.</p><p>Bitte bringen Sie Ihre aktuelle Brille mit.</p><p>{ph("Gilt der kostenlose Sehtest ohne Termin weiterhin? Wie lange dauert er ungefähr?")}</p></div>
  <aside class="kapitel-seite">{S.foto("Sehtest im Geschäft", "", "sehtest-er.jpg")}</aside></div></div></section>'''
      + f'''<section class="kapitel detail" id="messung" aria-labelledby="messung-h"><div class="wrap"><div class="kapitel-kopf"><p class="eyebrow">02</p><h2 id="messung-h">3-D-Augenglasbestimmung.</h2></div>
  <div class="kapitel-inhalt mit-seite"><div class="fliesstext"><p>Mit unserem modernen 3-D-Messsystem ermitteln wir bei der fachgerechten Augenglasbestimmung Ihre genauen Dioptrienwerte.</p><p>Sie sind die Grundlage für Gläser, mit denen Sie entspannt sehen, besonders bei Gleitsichtgläsern.</p><p><a class="link-pfeil" href="{R}optik/glaeser/#gleitsicht">Mehr zu Gleitsichtgläsern</a></p><p>{ph("Name oder Art des 3-D-Messsystems")}</p></div>
  <aside class="kapitel-seite">{S.foto("Messplatz der 3-D-Augenglasbestimmung")}</aside></div></div></section>'''
      + S.anruf("Fragen zum Sehtest?", "Rufen Sie an. Für eine ausführliche Beratung reservieren wir Ihnen gern einen festen Termin.")
      + f'''<section class="kapitel grau detail" id="fuehrerschein" aria-labelledby="fuehrerschein-h"><div class="wrap"><div class="kapitel-kopf"><p class="eyebrow">03</p><h2 id="fuehrerschein-h">Führerschein-Sehtest.</h2></div>
  <div class="kapitel-inhalt"><div class="fliesstext"><p>Wir sind eine amtlich zugelassene Führerschein-Sehteststelle.</p><p>Bitte bringen Sie Ihren Personalausweis oder Reisepass mit.</p><p>{ph("Preis des Führerschein-Sehtests und ob ein Termin nötig ist")}</p></div></div></div></section>'''
      + f'''<section class="kapitel" aria-labelledby="online-h"><div class="wrap">
  <div class="zwei"><div class="kapitel-kopf"><p class="eyebrow">Online</p><h2 id="online-h">Erste Tendenz von zu Hause.</h2></div>
  <div class="fliesstext"><p>Online-Sehtests prüfen in kurzen Tests Sehschärfe, Farbsehen und Kontrastsehen, für Erwachsene und spielerisch für Kinder. Sie ersetzen nicht die professionelle Augenprüfung beim Augenoptiker, können aber eine Tendenz geben.</p>
  <p>{ph("Online-Sehtests weiter verlinken? Die heutigen Links auf wahl-optik.de führen ins Leere: der Erwachsenentest leitet auf innungsoptiker.de um, der Kindertest antwortet mit Fehler 500")}</p></div></div>
</div></section>''', C)

# Kinderbrillen -------------------------------------------------------------------
C = [OP, ("optik/kinderbrillen/", "Kinderbrillen")]
seite("optik/kinderbrillen/", "Kinderbrillen in Ochsenhausen",
      "Kinderbrillen bei Wahl Optik in Ochsenhausen: sorgfältig angepasst, leicht, praktisch und sicher, gemeinsam mit Ihrem Kind ausgesucht. Kollektion Titanflex Kids.",
      kopf("Sehen will gelernt sein.", "Der Sehsinn entwickelt sich nur vollständig, wenn beide Augen ein gleich scharfes Bild liefern. Darum ist es wichtig, eine Fehlsichtigkeit so früh wie möglich zu erkennen und zu korrigieren.", "Kinderbrillen", C)
      + S.abschnitt("frueh-h", "Warum früh wichtig ist.", "<p>Das Sehen lernt Ihr Kind in den ersten Lebensjahren. Dieser Lernprozess ist zeitlich begrenzt.</p><p>Eine in frühen Jahren versäumte Korrektur kann zu einer lebenslangen Störung führen. Wenn Ihnen etwas auffällt, sprechen Sie uns an.</p>", "Entwicklung")
      + S.abschnitt("zeit-h", "Zeit für Ihr Kind.", "<p>Kinder sind bei uns besondere Kunden. Kinderbrillen müssen sorgfältig ausgesucht und angepasst werden.</p>" + S.haken(["leicht zu tragen", "praktisch", "sicher", "und gefällt Ihrem Kind wirklich"]) + "<p>Gemeinsam mit Ihrem Kind suchen wir aus einer Kinderkollektion ein Modell aus, das diese Kriterien erfüllt. Nur dann wird die Brille auch gern getragen.</p>", "Beratung", grau=True,
                    seite=S.foto("Kinderkollektion im Regal, ohne erkennbare Kinder"))
      + f'''<section class="kapitel" aria-labelledby="kollektion-h"><div class="wrap">
  {S.kopf_zentral("kollektion-h", "Kollektion", "Titanflex Kids.", "Leichte Kinderfassungen. Auf unserer heutigen Website zeigen wir acht Modelle dieser Kollektion.")}
  <div class="galerie">{S.foto("Modellfotos Titanflex Kids", "", "titanflex-kids-0.jpg bis titanflex-kids-10.jpg (acht Bilder)")}{S.foto("Eigenes Foto: Kinderbrillen im Regal")}</div>
  <p class="klein zentriert-p">{ph("Weitere Kinderkollektionen und Hinweise zur Kostenübernahme durch die Krankenkasse")}</p>
</div></section>'''
      + S.abschnitt("myopie-h", "Kurzsichtigkeit bei Kindern.", "<p>" + ph("Wird Myopie-Management angeboten, etwa spezielle Gläser oder Kontaktlinsen gegen fortschreitende Kurzsichtigkeit? Auf wahl-optik.de nicht belegt; nur nennen, wenn ja.") + "</p>", "Myopie", grau=True)
      + S.anruf("Planen Sie etwas Zeit ein.", "Rufen Sie an. Mit Termin können wir uns ganz auf Ihr Kind konzentrieren."), C)

# Kontakt ----------------------------------------------------------------------
C = [("kontakt/", "Kontakt")]
seite("kontakt/", "Kontakt und Anfahrt: Wahl Optik Ochsenhausen",
      "Kontakt zu Wahl Optik: Marktplatz 37, 88416 Ochsenhausen, Telefon 07352 4000, E-Mail info@wahl-optik.de. Öffnungszeiten und Anfahrt.",
      kopf("Kontakt.", "Am schnellsten erreichen Sie uns telefonisch. Oder kommen Sie einfach vorbei.", "Kontakt", C)
      + f'''<section class="kapitel" aria-labelledby="erreichen-h"><div class="wrap">
  <h2 id="erreichen-h" class="sr-only">So erreichen Sie uns</h2>
  <div class="kontakt-raster">
    <div class="kontakt-haupt"><h3>Telefon</h3><p class="riesig"><a class="tel-anker" href="tel:{D["telefon_link"]}">{D["telefon_anzeige"]}</a></p><p class="klein">Termine vereinbaren wir gern telefonisch.<br>Fax {D["fax_anzeige"]}</p>{S.tel_pill(cls="pill-rot nur-mobil")}</div>
    <div><h3>E-Mail</h3><p>{MAIL}</p><p><a href="mailto:ochsenhausen@wahl-optik.de">ochsenhausen@wahl-optik.de</a></p><p class="klein">{ph("Beide Adressen stehen auf wahl-optik.de/kontakt. Welche soll künftig genannt werden?")}</p></div>
    <div><h3>Öffnungszeiten</h3>{zeiten_tabelle()}</div>
  </div>
</div></section>
<section class="kapitel grau" id="anfahrt" aria-labelledby="anfahrt-h"><div class="wrap zwei">
  <div class="kapitel-kopf"><p class="eyebrow">Anfahrt</p><h2 id="anfahrt-h">Am Marktplatz in Ochsenhausen.</h2><address>{ADR}</address>
  <div class="aktionen"><a class="pill pill-linie" href="{OSM}" rel="noopener">Route mit OpenStreetMap<span class="sr-only"> (externe Website)</span></a><a class="pill pill-linie" href="{GMAPS}" rel="noopener">Route mit Google Maps<span class="sr-only"> (externe Website)</span></a></div></div>
  <div>{S.kacheln([
      ("Parken", ph("Parkmöglichkeiten in der Nähe des Marktplatzes")),
      ("Bus", ph("Nächste Bushaltestelle und Linien")),
      ("Zugang", ph("Stufen am Eingang, Türbreite, Hilfe beim Eintreten")),
      ("Facebook", ph("Auf wahl-optik.de ist eine Facebook-Seite verlinkt. Noch gepflegt? Dann als Textlink")),
  ])}</div>
</div></section>''', C)
# Impressum (Angaben aus dem heutigen Impressum, belegt) -------------------------
C = [("impressum/", "Impressum")]
seite("impressum/", "Impressum", "Impressum von Wahl Optik, Inhaber Alfred Wahl e.K., Marktplatz 37, 88416 Ochsenhausen.",
      kopf("Impressum", "", "Rechtliches", C) + f'''<section class="kapitel" aria-labelledby="imp-h"><div class="wrap fliesstext schmal">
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
      kopf("Datenschutz", "", "Rechtliches", C) + f'''<section class="kapitel" aria-labelledby="ds-h"><div class="wrap fliesstext schmal">
<p class="entwurf-box">Vorlage für den Entwurf, keine Rechtsberatung. Die endgültige Erklärung prüft ein Rechtstext-Dienst, der Berufsverband oder eine Anwältin bzw. ein Anwalt.</p>
<h2 id="ds-h">Verantwortlich</h2><p>Wahl Optik, Inhaber Alfred Wahl e.K., {D["strasse"]}, {D["plz"]} {D["ort"]}, Telefon {TEL}, E-Mail {MAIL}</p>
<h2>Was diese Website tut</h2><p>Diese Website setzt keine Cookies, nutzt kein Tracking, lädt keine Schriften, Karten oder Videos von anderen Anbietern und speichert nichts in Ihrem Browser. Links zu OpenStreetMap und Google Maps öffnen erst nach Ihrem Klick die Website des jeweiligen Anbieters.</p>
<h2>Hosting</h2><p>{ph("Name und Anschrift des Hosters im Echtbetrieb sowie Angaben zu Server-Protokollen")}</p>
<h2>Anruf und E-Mail</h2><p>{ph("Umgang mit Daten bei Anruf und E-Mail: Zweck, Rechtsgrundlage und Speicherdauer")}</p>
<h2>Ihre Rechte</h2><p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch sowie das Recht, sich bei einer Datenschutz-Aufsichtsbehörde zu beschweren. {ph("Zuständige Aufsichtsbehörde (Baden-Württemberg) und weitere Pflichtangaben")}</p>
</div></section>''', C)

# Barrierefreiheit ---------------------------------------------------------------
C = [("barrierefreiheit/", "Barrierefreiheit")]
seite("barrierefreiheit/", "Erklärung zur Barrierefreiheit", "So ist die Website von Wahl Optik barrierearm gestaltet und so erreichen Sie uns bei Problemen.",
      kopf("Barrierefreiheit", "Wir möchten, dass alle diese Website gut nutzen können.", "Barrierefreiheit", C) + f'''<section class="kapitel" aria-labelledby="bf-h"><div class="wrap fliesstext schmal">
<h2 id="bf-h">Was wir umgesetzt haben</h2>
<p>Die Website richtet sich nach den Web Content Accessibility Guidelines 2.2, Stufe AA. Sie lässt sich mit der Tastatur bedienen, hat gut lesbare Schrift ab 18 Pixel, ausreichende Kontraste und funktioniert bis 320 Pixel Breite ohne seitliches Scrollen. Die Markenfarbe Rot nutzen wir für Text nur in einem dunkleren Ton, damit der Kontrast ausreicht.</p>
<p>Geprüft wurde automatisch mit axe-core bei 375 und 1280 Pixel Breite. Eine Prüfung mit Screenreadern steht noch aus.</p>
<h2>Probleme melden</h2><p>Wenn Ihnen etwas auffällt, rufen Sie uns an unter {TEL} oder schreiben Sie an {MAIL}.</p>
</div></section>''', C)


# Sitemap ----------------------------------------------------------------------
C = [("sitemap/", "Sitemap")]
_eintraege = [("", "Startseite"), ("ueber-uns/", "Über uns"), ("leistungen/", "Leistungen"), ("optik/", "Optik im Überblick")]
for _p, _n, _t in OPTIK:
    _eintraege.append((_p, _n))
    if _p == "optik/fassungen/":
        _eintraege += [(f"optik/fassungen/{m['slug']}/", "Fassungen: " + m["name"]) for m in vor]
_eintraege += [("kontakt/", "Kontakt und Anfahrt"), ("impressum/", "Impressum"), ("datenschutz/", "Datenschutz"), ("barrierefreiheit/", "Barrierefreiheit")]
seite("sitemap/", "Sitemap", "Alle Seiten der Website von Wahl Optik in Ochsenhausen im Überblick.",
      kopf("Sitemap", "", "Übersicht", C) + '<section class="kapitel" aria-label="Alle Seiten"><div class="wrap"><ul class="sitemap">'
      + "".join(f'<li><a href="{R}{p}">{n}</a></li>' for p, n in _eintraege) + "</ul></div></section>", C)
