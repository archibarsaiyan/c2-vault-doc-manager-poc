# C2 evaluation — talking points (SE/SSE)

> **Submit:** `SUBMIT_CHECKLIST.md` · **Evidence:** `docs/C2_ASSESSMENT_EVIDENCE.md` · **Demo:** `./demo.sh`

## Problem framing

- Completed C1 + C2 **courses**; C2 **evaluation** needs a **project-based** example.
- No dedicated production “AI project” bandwidth → **POC on existing Vault Doc Manager QA assets**.

## Skills (requirement: any 2 — delivered 4)

1. **Spec-driven testing** — `sanity.spec.yaml` drives pytest; one spec update → new tests.
2. **MCP** — `vault-sanity` server exposes catalog tools to Cursor / other MCP clients.
3. **RAG** — ingest sanity CSV + spec; grounded answers without hallucinating TC IDs.
4. **AI agent** — `qa_assistant.py` shows retrieve → tool → synthesize (replace planner with LLM later).

## Honest limitations (builds trust)

- Mock harness, not QA API (documented in README).
- RAG is TF-IDF demo, not production embedding pipeline.
- Agent is deterministic for reliable live demos.

## If evaluator asks “what’s next?”

- Wire harness to QA with secrets manager.
- Add CI job: `pytest tests/` on every spec change.
- Deploy MCP server beside internal docs portal.
- Swap agent script for Cursor Agent SDK + evals on SAN P0 set.