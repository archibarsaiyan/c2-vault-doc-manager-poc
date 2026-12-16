# C2 submission — recommended packaging

For **SE/SSE project-based evaluation**, use **all three layers** below. Reviewers usually want evidence they can open *and* a page they can approve.

## Preferred order

| Priority | Format | Why |
| --- | --- | --- |
| **1** | **Git repository** | Reproducible, diffable, shows engineering practice; evaluators can clone and run `./demo.sh`. |
| **2** | **Confluence (or internal wiki) page** | Official audit trail; paste summary + link to repo + demo commands. |
| **3** | **ZIP attachment** | Fallback when git access is restricted; generate with `scripts/package_submission.sh`. |

---

## 1. Git repository checklist

```bash
cd c2-evaluation-poc
git init -b main
git add -A
git status   # confirm no .env / secrets
git commit -m "C2 evaluation POC: Vault Doc Manager AI-assisted sanity"
```

**Published repo:** https://github.com/archibarsaiyan/c2-vault-doc-manager-poc

**Evaluator quick start:**

```bash
git clone https://github.com/archibarsaiyan/c2-vault-doc-manager-poc.git
cd c2-vault-doc-manager-poc
chmod +x demo.sh && ./demo.sh
```

**Candidate checklist:** `SUBMIT_CHECKLIST.md` at repo root.

---

## 2. Confluence page (copy/paste template)

**Title:** `C2 Evaluation — Vault Doc Manager AI-Assisted Sanity POC`

**Summary**

- **Employee / role:** [Your name] — SE/SSE  
- **C2 stage:** Project-based evaluation (post C2 courses)  
- **Project:** Vault Doc Manager (existing QA sanity scope)  
- **Skills demonstrated:** Spec-driven testing, MCP, RAG, AI agent (requirement: any 2)  
- **Repo:** [paste git URL]  
- **ZIP backup:** [optional attachment]

**Problem**

No dedicated production slot to embed AI in Vault Doc Manager; needed a credible POC on real test assets.

**Approach**

1. CSV sanity sheet → generated YAML spec (`scripts/generate_spec_from_csv.py`).  
2. Pytest executes one test per spec case (mock harness; replaceable with QA HTTP).  
3. MCP tools expose catalog (`list_sanity_tests`, `get_sanity_test`, `release_criteria`).  
4. RAG indexes CSV + spec for grounded Q&A.  
5. Agent script orchestrates RAG + catalog for release-readiness questions.

**How to verify (5 min)**

```bash
./demo.sh
```

**Limitations (explicit)**

- Mock APIs only; no live QA credentials in repo.  
- Agent uses deterministic tool loop for reliable demos (LLM planner = future step).

**Artifacts**

- Architecture: `docs/ARCHITECTURE.md`  
- Slides outline: `docs/SLIDES.md`  
- MCP in Cursor: `docs/CURSOR_MCP_SETUP.md`

---

## 3. ZIP package

```bash
chmod +x scripts/package_submission.sh
./scripts/package_submission.sh
# Output: dist/c2-vault-doc-manager-poc.zip
```

Attach to the Confluence page or email thread with the same summary as above.

---

## Email snippet to QA head

> Hi [Name],  
> I’ve completed the C2 **project-based** POC for Vault Doc Manager — spec-driven sanity tests, MCP tool surface, RAG over our sanity sheet, and a small agent demo.  
> **Repo:** [link] · **Run:** `./demo.sh` · **Wiki:** [Confluence link]  
> APIs are mocked for time; the spec and MCP contracts match how we’d wire QA automation next.  
> Happy to walk through a 10-minute demo if useful.