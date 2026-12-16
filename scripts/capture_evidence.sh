#!/usr/bin/env bash
# Run demo and save transcript for Confluence / L&D attachment.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${ROOT}/docs/evidence/demo-transcript.txt"
mkdir -p "${ROOT}/docs/evidence"
{
  echo "C2 Evaluation — demo transcript"
  echo "Generated: $(date -u +"%Y-%m-%dT%H:%M:%SZ")"
  echo "Repository: https://github.com/archibarsaiyan/c2-vault-doc-manager-poc"
  echo "Host: $(hostname)"
  echo "========================================"
  cd "$ROOT"
  ./demo.sh
} 2>&1 | tee "$OUT"
echo "Saved: $OUT"