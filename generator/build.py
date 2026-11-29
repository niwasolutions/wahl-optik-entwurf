#!/usr/bin/env python3
"""Generator Wahl Optik (Entwurf). Basis: Praxis-Piller-Generator von NiWa Solutions.
Aufruf: BASE=/wahl-optik-entwurf/ python3 build.py  ->  ../site/"""
import re, shutil
from pathlib import Path
import kern as K
import seiten as SEITEN

ROOT = Path(__file__).parent
OUT = ROOT.parent / "site"


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    a = OUT / "assets"
    shutil.copytree(ROOT / "assets", a)
    for path, (title, desc, content, crumbs, extra) in SEITEN.P.items():
        t = OUT / path / "index.html" if path else OUT / "index.html"
        t.parent.mkdir(parents=True, exist_ok=True)
        t.write_text(K.rahmen(path, title, desc, content, crumbs, extra), encoding="utf-8")
    import sektionen as S
    nf = K.rahmen("404/", "Seite nicht gefunden", "Diese Seite gibt es nicht.",
                  S.seitenkopf("Seite nicht gefunden", f"Diese Seite gibt es leider nicht. Zur <a href=\"../\">Startseite</a> oder rufen Sie uns an: {K.TEL}.", "", None, "../"))
    (OUT / "404.html").write_text(nf.replace('href="../', 'href="' + K.BASE).replace('src="../', 'src="' + K.BASE), encoding="utf-8")
    import json
    (ROOT.parent / "a11y-test" / "seiten.json").write_text(json.dumps(list(SEITEN.P.keys()), ensure_ascii=False), encoding="utf-8")
    (OUT / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    # Prüfungen: Gedankenstriche, Platzhalter-Liste
    fehler = []
    for f in sorted(OUT.rglob("*.html")):
        txt = re.sub(r"<script.*?</script>|<style.*?</style>", "", f.read_text(encoding="utf-8"), flags=re.S)
        sicht = re.sub(r"<[^>]+>", " ", txt)
        for m in re.finditer(r"[\u2013\u2014]| - ", sicht):
            fehler.append(f"{f.relative_to(OUT)}: Gedankenstrich bei '{sicht[max(0, m.start() - 30):m.end() + 30].strip()}'")
    seen = list(dict.fromkeys(K.PH))
    doc = ROOT.parent / "docs" / "platzhalter.md"
    alt = doc.read_text(encoding="utf-8") if doc.exists() else ""
    kopf = alt.split("<!-- automatisch -->")[0] if "<!-- automatisch -->" in alt else "# Platzhalter im Entwurf Wahl Optik\n\n"
    doc.write_text(kopf + "<!-- automatisch -->\n## Alle Platzhalter im Entwurf (automatisch erzeugt beim Bauen)\n\n"
                   + "\n".join(f"{i + 1}. {p}" for i, p in enumerate(seen)) + "\n", encoding="utf-8")
    for w in K.WARN:
        print("WARNUNG:", w)
    for e in fehler:
        print("FEHLER:", e)
    print(f"Wahl Optik Entwurf: {len(SEITEN.P)} Seiten plus 404, {len(seen)} Platzhalter, {len(fehler)} Gedankenstrich-Fehler")
    if fehler:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
