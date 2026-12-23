#!/usr/bin/env bash
set -euo pipefail
for m in module-00 module-01 module-02 module-03; do
  python3 "$m/practice/check.py"
done
echo "READY: You are ready for DevOps for AI/ML Systems."
