# Mentor showcase — plain-language guide

Read this before your mentor session. Goal: explain **what you did**, **where each C2 skill lives**, and **why it matters**.

---

## Part A — The story in 30 seconds

You took the **Vault Doc Manager sanity test sheet** (the Excel-style document QA uses after every release) and built a small **lab** around it that shows how AI can help testing **without** changing production code yet.

Think of it like this:

- The **test sheet** is the rulebook.
- You turned the rulebook into a **machine-readable contract** (YAML).
- **Automated checks** read that contract and run 39 mini checks (with fake APIs for demo).
- You gave **AI tools** a standard way to **look up** tests (MCP).
- You let people **ask questions** against the real sheet without scrolling 150 rows (RAG).
- A small **agent** ties lookup + Q&A together for questions like “Can we release?”

**Honest line:** “This is a POC on our real sanity scope; APIs are mocked so anyone can run it from GitHub.”

---

## Part B — What YOU need to do before / during mentor demo

### Before (15 minutes, once)

1. Open terminal, go to the project folder:
   ```bash
   cd c2-evaluation-poc
   ```
2. Run the full demo once so you’re not surprised:
   ```bash
   chmod +x demo.sh && ./demo.sh
   ```
   You must see: **39 passed** in step 2.
3. Open in browser: https://github.com/archibarsaiyan/c2-vault-doc-manager-poc
4. Skim `docs/SLIDES.md` (5-slide storyline).

### During mentor (about 10 minutes)

Share screen. Follow this order — it matches `demo.sh`:

| Step | What you say | What you run / show |
| --- | --- | --- |
| 1 | “Our sanity CSV is still the source; this script refreshes the machine spec.” | `python scripts/generate_spec_from_csv.py` OR show step 1 of `./demo.sh` |
| 2 | “Spec-driven testing: one YAML row = one automated test.” | `pytest tests/ -v` (or demo step 2) → **39 passed** |
| 3 | “RAG: ask the doc in English.” | `python rag/query.py "recommended execution order"` |
| 4 | “MCP: tools an AI assistant can call.” | `python -m mcp_server.cli list_sanity_tests --priority P0` |
| 5 | “Agent: combines search + tools.” | `python agent/qa_assistant.py "release approval?"` |

**Backup:** If live demo fails, show GitHub + `docs/C2_ASSESSMENT_EVIDENCE.md`.

### You do NOT need

- Live QA VPN or API keys
- Email to QA head (not in your submission path)
- To claim this is fully production-automated

---

## Part C — What you did (file by file, simple)

| What | File / folder | Plain meaning |
| --- | --- | --- |
| Original QA asset | `data/Vault_Doc_Manager_Sanity_Test_Sheet.csv` | Same sanity cases QA already knows (SAN-01 … SAN-39). |
| Converter | `scripts/generate_spec_from_csv.py` | Copies CSV into structured YAML so computers can read it. |
| Contract | `specs/sanity.spec.yaml` | “Single source of truth” for automation + MCP. |
| Tests | `tests/test_from_spec.py` | Reads YAML; runs 39 tests automatically. |
| Fake backend | `tests/harness.py` | Pretends APIs pass/fail so demo works offline. |
| MCP brain | `mcp_server/catalog.py` | Logic for list/get test + release rules. |
| MCP demo CLI | `mcp_server/cli.py` | Same tools, typed in terminal (substitute for Cursor MCP). |
| RAG build | `rag/ingest.py` | Chops CSV+YAML into searchable pieces. |
| RAG search | `rag/query.py` | Finds relevant chunks for a question. |
| Agent | `agent/qa_assistant.py` | Runs RAG + catalog lookup + short answer. |
| One button | `demo.sh` | Runs all five steps for evaluators/mentor. |

---

## Part D — Where each C2 skill is (requirement: any 2; you show 4)

### 1. Spec-driven testing

**Idea:** Write **what** to test in a spec file; tests are **generated** from it, not copy-pasted 39 times.

**Where:** `data/*.csv` → `scripts/generate_spec_from_csv.py` → `specs/sanity.spec.yaml` → `tests/test_from_spec.py`

**Show mentor:** Open `sanity.spec.yaml`, find `SAN-06`, note `expect_failure: true`. Run pytest — negative case passes because we expect failure.

**Why useful:** QA updates CSV → rerun generator → CI runs new tests. Less drift between doc and automation.

---

### 2. MCP (Model Context Protocol)

**Idea:** A **standard USB port** for AI tools. Instead of pasting spreadsheet rows into chat, the assistant calls `list_sanity_tests` or `get_sanity_test`.

**Where:** `mcp_server/catalog.py` (real logic), `mcp_server/cli.py` (demo), `mcp_server/server.py` (optional in Cursor, Python 3.10+)

**Show mentor:**  
`python -m mcp_server.cli get_sanity_test SAN-01`

**Why useful:** Same tools in Cursor, CI, or future chatbots — one catalog, many clients.

---

### 3. RAG (Retrieval-Augmented Generation)

**Idea:** Before answering, **search your own documents** so the model (or demo) doesn’t invent fake test IDs.

**Where:** `rag/ingest.py`, `rag/query.py`, chunks built from CSV + YAML

**Show mentor:**  
`python rag/query.py "What must pass for Block A?"`

**Why useful:** New QA engineers ask “in what order do I run tests?” — answer comes from **your** sheet.

---

### 4. AI agent

**Idea:** An agent **plans steps**: (1) search docs, (2) call tools, (3) summarize.

**Where:** `agent/qa_assistant.py`

**Show mentor:** Question about **release approval** → output shows RAG hits, P0 list, synthesis.

**Why useful:** Release manager / QA lead questions become repeatable workflows, not ad-hoc Slack threads.

**Honest caveat:** Your demo agent uses a **fixed script** (no random LLM) so demos never break. Production would swap in Cursor Agent / LLM with same tools.

---

## Part E — Questions mentors often ask (and your answers)

### “Is this real or dummy?”

**Answer:** Real **project and real test cases** from Vault Doc Manager sanity sheet. **Dummy part** is the API layer (`harness.py`) — no calls to QA AWS. The **spec and MCP shape** are what we’d use for real automation.

### “Why not automate the full 39 in QA right away?”

**Answer:** Time and credentials. C2 asked for **project-based proof of skills**. This proves the **pattern** in days, not months. Next step is replace mocks with `httpx` + secrets vault.

### “You only needed two skills — why four?”

**Answer:** They work as **one story**: spec feeds tests and MCP; RAG feeds the agent. Showing integration is stronger than four disconnected hello-worlds.

### “What’s MCP — why should I care?”

**Answer:** It’s how we expose **list tests / get test / release criteria** once, and Cursor (or any MCP client) can use them safely without giving the AI full database access.

### “RAG vs putting the whole CSV in ChatGPT?”

**Answer:** RAG pulls **only relevant rows** (execution order, pass criteria). Less noise, fewer hallucinated SAN-XX IDs, easier to refresh when CSV changes.

### “What did YOU personally do vs AI?”

**Answer:** You anchored on **your** sanity CSV, defined the **architecture**, own the **repo**, can **run and explain** each layer. AI helped implement; you own integration and demo narrative.

### “How does this help the business?”

**Answer:**

- Faster sanity readiness checks after deploy  
- Single spec → manual doc + automation + AI tools stay aligned  
- Shorter onboarding for QA on Vault Doc Manager  
- Foundation for agent-assisted triage (“what blocks release?”)

### “What’s P0 / Block A?”

**Answer:** From the sheet: **SAN-01 to SAN-08** must pass for core flow; **SAN-37–38** security/upload API; your YAML marks priorities; MCP can filter `priority P0`.

### “Security — you put QA on public GitHub?”

**Answer:** URLs and bucket names are **redacted placeholders** in public CSV. No API keys. Internal runbook keeps real env details.

### “What would phase 2 be?”

1. Real API harness + CI on every spec change  
2. MCP server in shared dev environment  
3. LLM agent with evals on P0 cases  
4. Optional: browser tests for OTP flows (out of POC scope)

---

## Part F — One paragraph you can memorize

> “I built a C2 POC on Vault Doc Manager’s existing 39-case sanity sheet. I sync the CSV to a YAML spec and drive pytest from that spec — that’s spec-driven testing. I exposed the same catalog through MCP-style tools so an AI assistant can list or fetch tests without spreadsheets. I indexed the sheet with RAG so questions about execution order and pass criteria are grounded in our document. A small agent chains retrieval and tools to answer release-readiness questions. APIs are mocked for a safe public demo, but the contracts are what we’d use to wire real QA automation next.”

---

## Part G — If mentor asks you to show code (30 seconds each)

- **Spec-driven:** `tests/test_from_spec.py` — parametrize loop over YAML cases.  
- **MCP:** `mcp_server/catalog.py` — functions `list_sanity_tests`, `get_sanity_test`.  
- **RAG:** `rag/query.py` — `search(query)` returns top chunks.  
- **Agent:** `agent/qa_assistant.py` — `answer()` calls search + list P0 + synthesize.