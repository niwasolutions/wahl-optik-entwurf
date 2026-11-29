# Entscheidungen im Entwurf Wahl Optik

Stand 29.11.2026, NiWa Solutions.

## Branding
* Farben, Schrift und Logo von Wahl Optik, keine NiWa-Farben.
* **Rot und Kontrast (WCAG 2.2 AA):** Das Logo-Rot #FF0000 erreicht auf Weiß nur 4,0:1 (nötig 4,5:1 für normalen Text). Es steht daher nur im Logosiegel, als Linie oder Fläche ohne Text (Grenze 3:1 für Grafik erfüllt) und als große Überschrift auf Schwarz #0E0C0F (4,87:1). Für Text, Links, Buttons und die rote Angebotsfläche auf Hell dient das tiefere Rot #C40000, das schon im heutigen Theme steht (--red-deep): 6,27:1 auf Weiß und für weiße Schrift darauf.
* Schwarz #0E0C0F (Navigation und Hero wie heute), Fußzeile #141C22, Text #26282B, Nebentext #5A636B (6,1:1, dunkler als das heutige #6C767E).
* Lato 400, 400 kursiv, 700 und 900 selbst gehostet (SIL Open Font License 1.1, Datei fonts/OFL-Lato.txt). Keine externen Schriften.
* Logosiegel: heutige PNG-Datei unverändert, hängend aus der schwarzen Kopfzeile wie auf wahl-optik.de. Mobil verkleinert, nie vergrößert (Datei ist nur 87 mal 132 Pixel).

## Inhalt und Verkauf
* Startseite als Verkaufsseite: Hero mit drei Handlungsaufrufen (Termin für Sehtest und Beratung, Anrufen, Anfahrt), Kurzband mit Zeiten und Telefon, Markenwand, Angebotsfläche, Leistungen, "Warum Wahl Optik", Serviceversprechen, Besuch am Marktplatz, Abschlussband.
* Mobile Aktionsleiste unten (Anrufen, Termin, Anfahrt) bis 768 Pixel Breite.
* Abgrenzung zu Filialisten nur positiv über Inhaberführung, Fachleute, Werkstatt im Haus und Zeit für Beratung. Keine Wettbewerber genannt.
* Marken als Schriftzug statt Logo (Rechte der Hersteller).
* Keine Fotos: gestaltete Flächen "Foto folgt" mit Beschreibung, was dort hingehört.
* Texte neu geschrieben, Tippfehler und Werbeformeln der heutigen Seite nicht übernommen. Keine Heil- oder Erfolgsversprechen.

## Technik
* Statischer Python-Generator aus dem Projekt Praxis Piller (Rahmen, Platzhalter-Logik, Demo-Formular, axe-Test, Action) übernommen und modular aufgeteilt: kern.py (Rahmen, Daten), sektionen.py (Bausteine), seiten.py (Seitenfolge), build.py (Bau und Prüfungen).
* Entwurf: noindex, nofollow, robots.txt Disallow, CSP mit form-action 'none', keine Cookies, kein Web Storage, keine externen Anfragen. Karten nur als Link zu OpenStreetMap und Google Maps.
* JSON-LD Optician und LocalBusiness nur mit belegten Angaben (Name, Adresse, Telefon, Fax, E-Mail, Öffnungszeiten, USt-IdNr.). Keine Bewertungen, keine Geodaten, kein Preisniveau.

## Runde 2 nach der Marktanalyse Optiker DACH (29.11.2026)
* H1 mit Ort ("Wahl Optik, Ihr Optiker in Ochsenhausen"), belegter Claim "Schärfer geht's nicht!" als Kopfzeile.
* Inhalte hell: Seitenköpfe und "Warum Wahl Optik" auf Hell, Schwarz nur für Kopfzeile, Startbild, Abschlussband und Fuß.
* Team-Abschnitt auf der Startseite, Markenliste um die 27 Marken der Logowand ergänzt (als Schriftzug), Glasmarken Shamir und Visall.
* Neue Platzhalter: Startbild-Foto, Google-Bewertung als Text, Myopie-Management, Kontaktlinsen nachbestellen, Social Media, Einzugsgebiet.

## Runde 3, finale Empfehlungen der Marktanalyse (29.11.2026)
* Stil durch Reduktion: Startbild und Abschlussband auf hellem Grund, Rot als einzige Akzentfarbe, Schwarz nur in Kopfzeile und Fuß.
* Rot #FF0000 zusätzlich in der zweiten Zeile der H1 auf Weiß: große Schrift (mindestens 24 px fett), dafür reicht 3:1, erreicht 4,0:1. Für normalen Text bleibt #C40000.
* Myopie-Management als Leistungskachel nur mit Platzhalter, weil auf wahl-optik.de nicht belegt (Suche nach "Myopie" und "Kurzsicht" ohne Treffer).
* Angebotsplatzhalter fragen nach dem Anlass (zum Beispiel Schulstart, Sommer, neue Kollektion).

## Design v2, komplett neu aufgebaut (29.11.2026)
* Anlass: Das bisherige Design (Stand v1, Git-Tag `v1-entwurf`) gefiel nicht. CSS und Layout sind neu geschrieben, Inhalte, Platzhalter, belegte Fakten und Muster der Marktanalyse bleiben.
* Leitbild: ruhig, hell, zeitlos. Viel Weißraum, große Lato-Typografie (300 für Unterzeilen, 700 für Überschriften, enge Laufweite), kurze Sätze.
* Flächen: Weiß, Hellgrau #f5f5f7 für Abschnittswechsel, Schwarz nur für den Abschnitt "Persönlich beraten. Im eigenen Haus gefertigt."
* Rot nur als Akzent: Siegel, Kopfzeilen über Überschriften, feine Links und genau ein Button-Stil (Pill #C40000, Weiß darauf 6,3:1). Auf Schwarz #FF4A4A (6,3:1).
* Navigation schlank, sticky und transluzent (backdrop-filter), Siegel hängt leicht über die Leiste. Mobil Termin-Pill und Menü als ruhiges Vollbreitenpanel.
* Bento-Raster für Leistungen, Markenkacheln als typografische Inszenierung (Schriftzüge, keine Logos), große abgerundete Kacheln mit dezentem Schatten.
* Bildflächen als ruhige Verläufe mit Beschriftung "Foto folgt" statt Fotos. Bewusste Abweichung von der Playbook-Regel "keine Farbverläufe", ausdrücklich gewünscht.
* Startseite gekürzt: Hero, Brillenmode, Leistungen, Beratung und inhabergeführt, Angebote, Besuch. Serviceversprechen und Abschlussband nur noch auf Unterseiten.
* Dezente Einblendung beim Scrollen nur bei `prefers-reduced-motion: no-preference`. Tests und Screenshots laufen mit reduzierter Bewegung, damit alle Inhalte sichtbar geprüft werden.
* Mobile Aktionsleiste als schwebende, transluzente Pill (Anrufen, Anfahrt, Termin).

## Runde 4: Logo größer, Telefon statt Online-Termin, ohne Angebote (29.11.2026)
* Stand davor als Git-Tag `v2-entwurf` gesichert.
* Logo: Auf wahl-optik.de gibt es nur `logo.png` mit 87 mal 132 Pixel (Theme-Ordner geprüft, keine SVG-, @2x- oder größere Datei, Mediathek ohne Logo-Datei). Ein Banner auf wahl-optik.de zeigt eine größere, aber abweichende Fassung (anderer Rotton, anderer Textstand, Zusatz "Seit 1984"); sie ist deshalb nicht verwendet. Eine SVG-Nachzeichnung ist bewusst unterblieben, weil die Schrift im Siegel nicht sicher bestimmbar ist und eine Nachzeichnung nicht nachweisbar exakt wäre.
* Darum das Original-PNG, so groß wie vertretbar: Desktop 88 Pixel hoch (bis zur natürlichen Größe bei 1,5-facher Pixeldichte scharf), mobil 66 Pixel (natürliche Größe bei 2-facher Dichte). Das Siegel hängt als Fahne leicht unter die transluzente Leiste, die dafür etwas höher ist. Vektorlogo ist P1 in `docs/platzhalter.md`.
* Online-Terminvereinbarung gestrichen: Terminformular, Termin-Seite, alle Buttons "Termin vereinbaren", Termin in Navigation und mobiler Leiste. Hauptaufruf ist jetzt "Jetzt anrufen: 07352 4000" (tel:+4973524000), zweiter Aufruf "Anfahrt". Navigation Desktop mit roter Pill "Anrufen: 07352 4000", mobile Leiste "Jetzt anrufen" (rot) und "Anfahrt". Texte nennen "Termine vereinbaren wir gern telefonisch".
* Datenschutzvorlage: Abschnitt Terminanfrage entfernt, stattdessen Platzhalter zu Anruf und E-Mail.
* Reiter Angebote komplett entfernt (Seite, Navigation, Startseiten-Abschnitt, Fußzeile, Sitemap, `inhalte/angebote.json`, Pages-CMS-Eintrag, Platzhalter). Begründung: Angebote werden aktuell nicht gepflegt; veraltete Aktionen würden mehr schaden als nützen. JSON-LD war nicht betroffen.
* Neue Prüfung `a11y-test/links.js`: alle internen Links und Anker, läuft auch in der GitHub Action.

## Runde 5: alte Seite als Vorbild, mehr Inhaltstiefe (29.11.2026)

* Startseite folgt Abschnitten und Reihenfolge von wahl-optik.de: Bühne mit Claim, Meister-Abschnitt, Einleitung, vier Kacheln, Kontakt. Abgleich jeder alten Seite in docs/abgleich-alt-neu.md.
* Inhalte der alten Seite vollständig und sinngemäß übernommen, modernisiert, nichts ergänzt. FAQ nur aus belegten Aussagen.
* Navigation wie alt: Über uns, Leistungen, Optik (Untermenü mit sechs Seiten), Kontakt. Neue Übersichtsseite optik/.
* Gläser: Übersicht mit Sprungmarken, vier Detailabschnitte mit eigener schematischer Grafik der Sehbereiche (keine Herstellergrafik), Glasmarken als Schriftzug ohne Links, weil die alte Seite nicht verlinkt.
* Marken wie auf der alten Seite: vier vorgestellte Marken plus Jaguar und Converse mit eigener Seite, dazu Schriftzug-Wand mit 27 Marken. Quellen in docs/marken-quellen.md.
* Keine feste Leiste unten. Navigation scrollt mit (nicht klebend). Ein schwebender Anrufknopf unten rechts erscheint nur, wenn kein Telefonlink (Kopf, Bühne, Anrufaufrufe, Kontakt) im Bild ist. Ohne JavaScript erscheint er nie, das Telefon steht dann im Kopf. Reduzierte Bewegung wird beachtet.
* Anrufaufrufe im Kontext der Abschnitte. Anfahrt nur in der Bühne, im Besuchsblock der Startseite und auf Kontakt.
* Fotos der alten Seite nur als Bildfläche "Foto von wahl-optik.de, Rechte klären", nicht eingebunden.
* Nachtrag: Am Desktop (ab 64rem und hover:hover und pointer:fine) gibt es keinen schwebenden Anrufknopf (CSS display:none, Beobachter läuft nur mobil). Kopf zeigt die Nummer als dezenten Textlink, Bühne und Anrufaufrufe zeigen "Termine telefonisch: 07352 4000" groß als tel-Link statt rotem Knopf. Mobil unverändert.
