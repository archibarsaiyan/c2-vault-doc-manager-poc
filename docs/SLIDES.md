# Slide outline (5 slides) — C2 evaluation demo

Use as PowerPoint / Google Slides bullets. Each slide ≈ 2 minutes with live demo on slides 3–5.

---

## Slide 1 — Title & C2 alignment

**Title:** Vault Doc Manager — AI-Assisted Sanity Testing (C2 POC)

- C1 + C2 courses complete → **project-based evaluation**
- Real project: **Vault Doc Manager** manual sanity suite (39 cases)
- Skills: **Spec-driven testing**, **MCP**, **RAG**, **AI agent** (requirement: any 2)
- Scope: POC / mock APIs — contracts ready for QA integration

---

## Slide 2 — Problem & approach

**Problem**

- Full AI integration not scheduled this quarter
- Still need to show **practical adoption** on our QA artifacts

**Approach**

- One **YAML spec** generated from existing CSV
- **Pytest** driven by spec; **MCP** exposes catalog to tools
- **RAG** over sanity documentation; **agent** ties retrieval + tools together

---

## Slide 3 — Spec-driven testing (live)

**Show:** `specs/sanity.spec.yaml` + `pytest tests/ -v`

- Add/edit case in spec → test count updates automatically
- Negative cases flagged with `expect_failure`
- Mock harness today → HTTP client tomorrow

---

## Slide 4 — MCP + RAG (live)

**MCP:** `python -m mcp_server.cli list_sanity_tests --priority P0`

- Standard tool surface for Cursor / other MCP clients
- Optional: `docs/CURSOR_MCP_SETUP.md`

**RAG:** `python rag/query.py "execution order for sanity"`

- Grounded in **our** sheet — reduces wrong TC IDs in chat

---

## Slide 5 — Agent, limits, next steps

**Agent:** `python agent/qa_assistant.py "release approval criteria?"`

- Pattern: retrieve → tools → answer
- Demo uses deterministic orchestration; LLM planner in phase 2

**Next steps**

- Wire harness to QA API
- CI on spec changes
- P0 eval suite for agents

**Run everything:** `./demo.sh` · **Repo:** [your URL]