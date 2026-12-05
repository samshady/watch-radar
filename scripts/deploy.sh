#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/build.py
python3 tests/test_no_em_dashes.py
wrangler deploy
