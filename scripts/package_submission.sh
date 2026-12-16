#!/usr/bin/env bash
# Create a clean ZIP for email/upload (no venv, no .git, no caches).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
NAME="c2-vault-doc-manager-poc"
OUT="${ROOT}/dist/${NAME}.zip"
mkdir -p "${ROOT}/dist"
rm -f "$OUT"

(
  cd "$ROOT"
  zip -r "$OUT" . \
    -x "./.venv/*" \
    -x "./.git/*" \
    -x "./.pytest_cache/*" \
    -x "./**/__pycache__/*" \
    -x "./dist/*" \
    -x "./.DS_Store"
)

echo "Created: $OUT"