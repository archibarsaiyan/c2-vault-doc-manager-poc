# C2 project-based evaluation — evidence matrix (SE/SSE)

Use this page to prove each **required** skill. Official guideline: *implement project-based use cases using Spec driven testing, MCP, RAG, AI Agents — pick any 2.*

**Candidate:** Archi Barsaiyan · **Role:** SE/SSE · **Stage:** C2 evaluation (after C1 + C2 courses)

**Project:** Vault Doc Manager — manual sanity suite (39 cases, blocks A–D)

**Public artifact:** https://github.com/archibarsaiyan/c2-vault-doc-manager-poc

---

## Requirement coverage (4 / 4 skills)

| # | C2 skill | Implemented? | What we built | Proof (file / command) |
| --- | --- | --- | --- | --- |
| 1 | **Spec-driven testing** | Yes | CSV → YAML spec; pytest parametrized from spec; negatives via `expect_failure` | `data/Vault_Doc_Manager_Sanity_Test_Sheet.csv` → `scripts/generate_spec_from_csv.py` → `specs/sanity.spec.yaml` · `pytest tests/ -v` |
| 2 | **MCP** | Yes | Tool catalog: list/get tests, release criteria; shared `catalog.py`; optional stdio server | `python -m mcp_server.cli list_sanity_tests --priority P0` · `docs/CURSOR_MCP_SETUP.md` |
| 3 | **RAG** | Yes | Chunk ingest of sanity CSV + spec; local TF-IDF search (no API keys) | `python rag/ingest.py` · `python rag/query.py "pass criteria Block A"` |
| 4 | **AI agent** | Yes | Orchestrator: RAG retrieve → MCP-equivalent catalog → synthesized answer | `python agent/qa_assistant.py "Which tests must pass for release approval?"` |

**Declared focus for review (≥2):** Spec-driven testing + MCP *(RAG and agent included as integrated use case.)*

---

## End-to-end verification (evaluator)

```bash
git clone https://github.com/archibarsaiyan/c2-vault-doc-manager-poc.git
cd c2-vault-doc-manager-poc
chmod +x demo.sh && ./demo.sh
```

Expected: spec regeneration message, **39 passed**, RAG query output, MCP JSON listing, agent synthesis.

Optional evidence capture (for Confluence attachment):

```bash
chmod +x scripts/capture_evidence.sh && ./scripts/capture_evidence.sh
# → docs/evidence/demo-transcript.txt
```

---

## Project-based use case narrative

| Dimension | Detail |
| --- | --- |
| **Business context** | Vault Doc Manager sanity/smoke after deployment; P0 blocks gate release |
| **User / stakeholder** | QA engineer executing SAN-01–SAN-39; release manager asking pass/fail criteria |
| **AI value** | Single spec for humans + automation; MCP for IDE agents; RAG for sheet-grounded Q&A; agent for triage questions |
| **Engineering rigor** | Generator keeps CSV authoritative; git repo; redacted public env details |

---

## Explicit scope & limitations

- **In scope:** Architecture, contracts, 39 automated spec-driven cases with **mock** API harness.
- **Out of scope (documented):** Live QA API, OTP/browser flows, performance, full regression.
- **Security:** No API keys in repo; QA URLs/buckets redacted in public CSV (internal runbook for real values).

---

## Suggested reviewer sign-off

| Checkpoint | Pass? | Reviewer notes |
| --- | --- | --- |
| Clone + `./demo.sh` succeeds | ☐ | |
| Spec-driven: YAML drives test count | ☐ | |
| MCP tools return valid SAN metadata | ☐ | |
| RAG answers reference sanity sheet content | ☐ | |
| Agent combines retrieval + catalog | ☐ | |
| Limitations acknowledged | ☐ | |

**Reviewer name / date:** _______________________