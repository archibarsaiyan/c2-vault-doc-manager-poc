#!/usr/bin/env bash
# Create a clean ZIP for email/upload (no venv, no caches).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
NAME="c2-vault-doc-manager-poc"
OUT="${ROOT}/dist/${NAME}.zip"
mkdir -p "${ROOT}/dist"
rm -f "$OUT"

(
  cd "$ROOT/.."
  zip -r "$OUT" "c2-evaluation-poc" \
    -x "c2-evaluation-poc/.venv/*" \
    -x "c2-evaluation-poc/.pytest_cache/*" \
    -x "c2-evaluation-poc/**/__pycache__/*" \
    -x "c2-evaluation-poc/dist/*" \
    -x "c2-evaluation-poc/.DS_Store"
)

echo "Created: $OUT"