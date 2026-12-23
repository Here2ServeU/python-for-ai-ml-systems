#!/usr/bin/env bash
# Same check as: python3 setup/doctor.py
cd "$(dirname "${BASH_SOURCE[0]}")/.." && exec "$(command -v python3 || command -v python)" setup/doctor.py
