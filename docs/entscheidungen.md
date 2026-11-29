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
