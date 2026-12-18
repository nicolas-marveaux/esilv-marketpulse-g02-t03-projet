#!/usr/bin/env bash
# Les mêmes contrôles que la CI. À lancer avant chaque commit.
set -euo pipefail
cd "$(dirname "$0")/.."
ruff check .
ruff format --check .
pytest -q
