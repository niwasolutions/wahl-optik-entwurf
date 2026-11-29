# Wahl Optik: Website-Entwurf (Beispiel)

Beispielentwurf von NiWa Solutions für Wahl Optik, Marktplatz 37, 88416 Ochsenhausen. **Nicht die offizielle Website** (das ist wahl-optik.de). Alle gelb markierten Stellen sind Platzhalter, das Formular sendet nichts, die Seiten sind auf noindex gesetzt.

Vorschau: https://niwasolutions.github.io/wahl-optik-entwurf/

## Aufbau
* `generator/` Python-Generator ohne Abhängigkeiten: `kern.py` (Rahmen, Stammdaten, JSON-LD), `sektionen.py` (Bausteine wie Hero, Markenwand, Angebote, Leistungen), `seiten.py` (welche Seite welche Bausteine zeigt), `build.py` (Bau, Prüfung auf Gedankenstriche, Platzhalterliste), `assets/` (CSS, JS, Lato, Logo).
* `inhalte/` pflegbare Daten (Stammdaten, Öffnungszeiten, Angebote, Marken, Hinweis). `.pages.yml` für Pages CMS.
* `a11y-test/` axe-core bei 375 und 1280 Pixel, externe Anfragen, Cookies, seitliches Scrollen, Formular und Tastatur. `shot.js` für Screenshots.
* `docs/` Platzhalterliste und Entscheidungen.

## Bauen und prüfen
```bash
generator/build-all.sh                 # baut nach site/
python3 generator/serve.py 8770 &      # Vorschau unter http://127.0.0.1:8770/wahl-optik-entwurf/
cd a11y-test && npm install && node run.js
```
Die GitHub Action baut, prüft und veröffentlicht nur bei 0 Fehlern.

Technische Basis: Generator aus dem Projekt Praxis Piller von NiWa Solutions. Schrift Lato unter SIL Open Font License 1.1.
