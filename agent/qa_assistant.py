#!/usr/bin/env python3
"""
Minimal AI-agent-style orchestrator (demo): RAG retrieval + spec/MCP-equivalent lookup.

Production: same steps inside Cursor Agent or Agent SDK with an LLM planner.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import yaml
from rag.query import search


def _load_cases() -> list[dict]:
    spec_path = ROOT / "specs" / "sanity.spec.yaml"
    with spec_path.open(encoding="utf-8") as f:
        spec = yaml.safe_load(f)
    cases: list[dict] = []
    for block, entries in (spec.get("blocks") or {}).items():
        for e in entries:
            cases.append({**e, "block": block})
    return cases


def answer(question: str) -> str:
    steps: list[str] = []
    steps.append(f"Question: {question}")

    steps.append("\n[Agent step 1 — RAG retrieve]")
    hits = search(question, top_k=2)
    for h in hits:
        steps.append(f"  - {h['id']} ({h['source']}): {h['text'][:160]}...")

    steps.append("\n[Agent step 2 — Tool: list P0 tests (MCP equivalent)]")
    p0 = [c for c in _load_cases() if c.get("priority") == "P0"]
    steps.append(json.dumps([{"id": c["id"], "module": c.get("module"), "block": c.get("block")} for c in p0], indent=2))

    steps.append("\n[Agent step 3 — Synthesize]")
    if "release" in question.lower() or "approval" in question.lower():
        with (ROOT / "specs" / "sanity.spec.yaml").open(encoding="utf-8") as f:
            criteria = yaml.safe_load(f).get("release_criteria", {})
        steps.append(
            "Release readiness is driven by the sanity spec: "
            f"{criteria}. Block A P0 cases must be green before sign-off."
        )
    else:
        steps.append(
            "Top context comes from RAG hits above; use MCP `get_sanity_test` for full steps "
            "when automating in Cursor."
        )
    return "\n".join(steps)


def main() -> None:
    q = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "Which tests must pass for release approval?"
    print(answer(q))


if __name__ == "__main__":
    main()