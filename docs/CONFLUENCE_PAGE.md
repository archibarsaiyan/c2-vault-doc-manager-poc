# Paste into Confluence

**Page title:** C2 Evaluation — Vault Doc Manager AI-Assisted Sanity POC

**Labels (suggested):** `c2-evaluation`, `ai-adoption`, `vault-doc-manager`, `qa`

---

## Overview

| Field | Value |
| --- | --- |
| Employee | Archi Barsaiyan |
| Role | SE/SSE |
| Adoption stage | C2 — **project-based evaluation** (C1 + C2 courses completed) |
| Submission date | 16 Dec 2026 |
| GitHub (public) | https://github.com/archibarsaiyan/c2-vault-doc-manager-poc |

## C2 guideline alignment

**Requirement (SE/SSE):** Implement project-based use cases using **Spec driven testing**, **MCP**, **RAG**, **AI Agents** — *pick any 2*.

**This submission:**

| Skill | Delivered |
| --- | --- |
| Spec-driven testing | Yes |
| MCP | Yes |
| RAG | Yes |
| AI Agents | Yes |

**Primary narrative for review:** Spec-driven testing + MCP, integrated with RAG and a small agent on the **Vault Doc Manager** sanity test suite.

---

## Problem statement

Vault Doc Manager already has a 39-case manual sanity sheet used for post-deployment smoke testing. There is no current production project to embed AI end-to-end. For C2 evaluation we needed a **credible, runnable POC** on real QA assets without live API dependency or secrets in source control.

---

## Solution summary

1. **Spec-driven testing** — `scripts/generate_spec_from_csv.py` syncs `specs/sanity.spec.yaml` from the sanity CSV; `pytest` runs one test per case (39 total), including negative cases via `expect_failure`.
2. **MCP** — Tools `list_sanity_tests`, `get_sanity_test`, `release_criteria` in `mcp_server/` (CLI demo + optional Cursor MCP server on Python 3.10+).
3. **RAG** — `rag/ingest.py` indexes CSV + spec; `rag/query.py` answers questions grounded in the sanity documentation.
4. **AI agent** — `agent/qa_assistant.py` demonstrates retrieve → tool lookup → answer (deterministic for reliable evaluation demos).

**Architecture diagram:** see repo `docs/ARCHITECTURE.md`.

---

## How to verify (≈5 minutes)

```
git clone https://github.com/archibarsaiyan/c2-vault-doc-manager-poc.git
cd c2-vault-doc-manager-poc
chmod +x demo.sh && ./demo.sh
```

**Pass criteria for reviewers:**

- Spec regeneration completes (39 cases).
- Pytest: **39 passed**.
- RAG returns relevant chunks for execution order / pass criteria.
- MCP CLI lists P0 tests.
- Agent prints release-readiness synthesis.

Attach optional transcript: run `scripts/capture_evidence.sh` and upload `docs/evidence/demo-transcript.txt`.

---

## Limitations (intentional)

- API interactions are **mocked** (`tests/harness.py`); same spec/MCP contracts can later target QA HTTP APIs.
- RAG uses lightweight local search (upgrade path: embeddings + vector store).
- Agent uses a fixed tool loop (upgrade path: Cursor Agent SDK / LLM planner).
- Public repo CSV uses **redacted** QA URL and bucket placeholders; internal runbook holds real environment values.

---

## Artifacts

| Artifact | Location |
| --- | --- |
| Evidence matrix | `docs/C2_ASSESSMENT_EVIDENCE.md` |
| Slide outline (5 slides) | `docs/SLIDES.md` |
| MCP setup in Cursor | `docs/CURSOR_MCP_SETUP.md` |
| ZIP backup | Attach `c2-vault-doc-manager-poc.zip` from release or local `dist/` |

---

## Appendix — skills detail for auditors

**Spec-driven testing:** Edit CSV → run generator → pytest discovers new cases without hand-writing test boilerplate.

**MCP:** Standard tool surface so IDE agents query sanity catalog without copy-paste from spreadsheets.

**RAG:** Reduces wrong test IDs when asking procedural questions about sanity execution.

**Agent:** Composes retrieval and tools for release-manager-style questions (e.g. P0 / block A criteria).