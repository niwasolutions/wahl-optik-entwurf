#!/usr/bin/env bash
# Lighthouse mobil (Standard-Formfaktor) für alle Seiten. Aufruf: ./lighthouse.sh https://.../wahl-optik-entwurf/ [ausgabeordner]
# Braucht: npx lighthouse (npm), Chrome unter CHROME_PATH.
set -uo pipefail
BASE="${1:-http://127.0.0.1:8770/wahl-optik-entwurf/}"; OUT="${2:-lighthouse}"; mkdir -p "$OUT"
export CHROME_PATH="${CHROME_PATH:-/usr/bin/google-chrome}"
for p in "" brillen/ glaeser/ kontaktlinsen/ sehtest/ kinderbrillen/ low-vision/ service/ angebote/ ueber-uns/ kontakt/ termin/ impressum/ datenschutz/ barrierefreiheit/ sitemap/; do
  n=$(echo "${p:-start}" | tr -d /)
  npx --yes lighthouse "$BASE$p" --quiet --only-categories=performance,accessibility,best-practices,seo --chrome-flags="--headless=new --no-sandbox" --output=json --output-path="$OUT/$n.json" >/dev/null 2>&1
  python3 -c "import json;d=json.load(open('$OUT/$n.json'));c=d['categories'];a=d['audits'];print('$n'.ljust(18), ' '.join(f\"{k[:4]}={round(v['score']*100)}\" for k,v in c.items()), 'LCP', a['largest-contentful-paint']['displayValue'], 'CLS', a['cumulative-layout-shift']['displayValue'])"
done
