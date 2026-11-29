#!/usr/bin/env bash
# Baut den Entwurf nach ../site (lokal und in der GitHub Action identisch).
set -euo pipefail
cd "$(dirname "$0")"
BASE="${BASE:-/wahl-optik-entwurf/}" python3 build.py
echo "Fertig: ../site"
