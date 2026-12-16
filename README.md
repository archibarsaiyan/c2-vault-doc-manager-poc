# C2 Evaluation POC — Vault Doc Manager

Presentation-ready **Tier C** package: spec-driven tests, MCP, RAG, and agent orchestration on your **real** sanity CSV — no QA API required.

## Quick start (evaluators)

```bash
chmod +x demo.sh && ./demo.sh
```

## Repository layout

| Path | Purpose |
| --- | --- |
| `data/` | Source sanity CSV (authoritative for QA) |
| `scripts/generate_spec_from_csv.py` | Sync `specs/sanity.spec.yaml` from CSV |
| `specs/sanity.spec.yaml` | Machine-readable test contract |
| `tests/` | Pytest runner + mock harness |
| `mcp_server/` | MCP catalog + CLI (+ optional server) |
| `rag/` | Ingest + local search over docs |
| `agent/` | Demo agent (RAG + catalog tools) |
| `docs/SUBMISSION.md` | **How to submit** (git + Confluence + zip) |
| `docs/SLIDES.md` | 5-slide outline |
| `docs/ARCHITECTURE.md` | Mermaid architecture |
| `docs/CURSOR_MCP_SETUP.md` | Wire MCP in Cursor |

## Skills vs C2 requirement

Requirement: **any 2** of spec-driven testing, MCP, RAG, AI agents. This repo demonstrates **all four** with a single domain story.

## Manual steps (if not using `demo.sh`)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python scripts/generate_spec_from_csv.py
pytest tests/ -v
python rag/ingest.py
python rag/query.py "What are the pass criteria for Block A?"
python -m mcp_server.cli list_sanity_tests --priority P0
python agent/qa_assistant.py "Which tests must pass for release approval?"
```

## MCP server (optional)

Python **3.10+**: `pip install -r requirements-mcp.txt` — see `docs/CURSOR_MCP_SETUP.md`.

## Submitting your evaluation

**Start here:** **`SUBMIT_CHECKLIST.md`** (Confluence + email + portal steps).

Also: `docs/CONFLUENCE_PAGE.md` · `docs/EMAIL_TO_QA_HEAD.md` · `docs/C2_ASSESSMENT_EVIDENCE.md`

## Limitations

- Mock API harness only (`tests/harness.py`).
- RAG uses lightweight local search (no cloud embeddings).
- Agent is deterministic for reliable live demos.

## Public repository note

`data/Vault_Doc_Manager_Sanity_Test_Sheet.csv` uses **placeholder** QA base URL and bucket names. Use your internal runbook for real environment values.