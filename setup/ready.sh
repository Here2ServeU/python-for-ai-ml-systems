#!/usr/bin/env bash
# Same check as: python course.py ready
cd "$(dirname "${BASH_SOURCE[0]}")/.." && exec "$(command -v python || command -v python3)" course.py ready
