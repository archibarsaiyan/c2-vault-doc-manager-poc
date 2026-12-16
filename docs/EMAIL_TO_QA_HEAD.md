# Email to QA head — copy, personalize, send

**To:** [QA Head name]  
**Cc:** [L&D / AI adoption program mailbox if applicable]  
**Subject:** C2 Evaluation submission — Vault Doc Manager AI-assisted sanity POC (SE/SSE)

---

Hi [Name],

I'm submitting my **C2 project-based evaluation** for the AI adoption program (C1 and C2 courses completed).

**Use case:** Vault Doc Manager — our existing manual sanity suite (39 cases) — extended with:

- **Spec-driven testing** (YAML spec generated from the sanity CSV; pytest executes all cases)
- **MCP** (tool catalog for test lookup and release criteria)
- **RAG** (Q&A grounded in the sanity sheet)
- **AI agent** (orchestrates retrieval + tools for release-readiness questions)

The guideline asked for any **two** of these skills; the POC implements all four as one integrated QA story. APIs are mocked for the evaluation so reviewers can run everything offline; the spec and MCP contracts are what we would use for real QA automation next.

**Evidence**

| Item | Link / action |
| --- | --- |
| Public GitHub repo | https://github.com/archibarsaiyan/c2-vault-doc-manager-poc |
| One-command verification | `git clone` the repo, then `./demo.sh` (39 tests should pass) |
| Confluence record | [Paste link after you create the page from `docs/CONFLUENCE_PAGE.md`] |
| Detailed evidence matrix | In repo: `docs/C2_ASSESSMENT_EVIDENCE.md` |

**Limitations I'll call out in review:** no live QA credentials in git; environment URLs/buckets are redacted in the public CSV; browser/OTP flows remain manual until we wire the harness to QA.

I'm happy to walk through a **10-minute demo** at your convenience. Slide outline is in the repo under `docs/SLIDES.md`.

Thanks,  
Archi Barsaiyan  
SE/SSE