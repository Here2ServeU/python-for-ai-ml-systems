#!/usr/bin/env bash
set -euo pipefail
python3 --version
for f in README.md model/card.json data/make_pets.py data/make_data.py; do
  if [ -f "$f" ]; then
    echo "[OK] $f"
  else
    echo "[MISSING] $f"
    exit 1
  fi
done
echo "Doctor check passed."
