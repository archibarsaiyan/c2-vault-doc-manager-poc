#!/usr/bin/env bash
# End-to-end C2 demo (spec → tests → RAG → MCP CLI → agent)
set -euo pipefail
cd "$(dirname "$0")"

PYTHON="${PYTHON:-python3}"
if [[ ! -d .venv ]]; then
  "$PYTHON" -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate
pip install -q -r requirements.txt

echo "=== 1/5 Regenerate spec from CSV ==="
python scripts/generate_spec_from_csv.py

echo "=== 2/5 Spec-driven pytest ==="
pytest tests/ -q --tb=no

echo "=== 3/5 RAG ingest + sample query ==="
python rag/ingest.py
python rag/query.py "recommended execution order for sanity"

echo "=== 4/5 MCP tools (CLI) ==="
python -m mcp_server.cli list_sanity_tests --block A --priority P0 | head -30

echo "=== 5/5 Agent orchestration ==="
python agent/qa_assistant.py "Which tests must pass for release approval?"

echo ""
echo "Demo complete. For Cursor MCP: see docs/CURSOR_MCP_SETUP.md"