# C2 submission checklist — do these in order

Your repo is ready. Complete these steps to close the assessment.

## Step 1 — Confirm artifact (2 min)

- [ ] Open https://github.com/archibarsaiyan/c2-vault-doc-manager-poc
- [ ] Locally: `cd c2-evaluation-poc && ./demo.sh` → expect **39 passed**

## Step 2 — Capture evidence (optional, 2 min)

```bash
./scripts/capture_evidence.sh
```

- [ ] Attach `docs/evidence/demo-transcript.txt` to Confluence or email

## Step 3 — Confluence / internal wiki (10 min)

- [ ] Create page titled: **C2 Evaluation — Vault Doc Manager AI-Assisted Sanity POC**
- [ ] Copy full content from `docs/CONFLUENCE_PAGE.md`
- [ ] Paste GitHub URL (already filled in)
- [ ] Optional: attach ZIP from `dist/c2-vault-doc-manager-poc.zip` (`./scripts/package_submission.sh` to regenerate)
- [ ] Copy Confluence URL for Step 4

## Step 4 — Email QA head (5 min)

- [ ] Open `docs/EMAIL_TO_QA_HEAD.md`
- [ ] Replace `[Name]` and add Confluence link from Step 3
- [ ] Send

## Step 5 — Program portal (if your org has one)

- [ ] Submit GitHub URL + Confluence URL in the official C2 evaluation form
- [ ] Select skills demonstrated: **Spec-driven testing**, **MCP** (add RAG, AI Agents if the form allows multiples)

## Reference docs (for reviewers)

| Doc | Purpose |
| --- | --- |
| `docs/C2_ASSESSMENT_EVIDENCE.md` | Rubric ↔ proof mapping |
| `docs/SLIDES.md` | Live or async presentation |
| `docs/ARCHITECTURE.md` | Technical diagram |