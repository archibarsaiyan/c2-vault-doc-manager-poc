#!/usr/bin/env python3
"""Generate specs/sanity.spec.yaml from the manual sanity CSV (single source sync)."""

from __future__ import annotations

import csv
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "Vault_Doc_Manager_Sanity_Test_Sheet.csv"
OUT_PATH = ROOT / "specs" / "sanity.spec.yaml"

NEGATIVE_HINTS = (
    " fails ",
    " fail ",
    "rejected",
    "rejects",
    "cannot ",
    "can't ",
    "blocked",
    "denied",
    "unauthorized",
    "invalid ",
    "not accessible",
    "expired ",
    "incorrect ",
    "unsupported",
    "oversized",
    "unsafe",
    "duplicate tenant",
    "duplicate submission",
    "cross-tenant",
    "malware",
    "without authentication",
    "missing contact",
)


def block_for(case_num: int) -> str:
    if case_num <= 8:
        return "A"
    if case_num <= 27:
        return "B"
    if case_num <= 36:
        return "C"
    return "D"


def priority_for(case_id: str, block: str) -> str:
    num = int(case_id.split("-")[1])
    if block == "A":
        return "P0"
    if case_id in ("SAN-37", "SAN-38"):
        return "P0"
    if block == "D":
        return "P1"
    return "P1"


def is_negative(scenario: str, expected: str) -> bool:
    blob = f" {scenario.lower()} {expected.lower()} "
    return any(h in blob for h in NEGATIVE_HINTS)


def load_cases() -> list[dict]:
    rows: list[dict] = []
    with CSV_PATH.open(encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            if not row or not row[0].startswith("SAN-"):
                continue
            tc_id = row[0].strip()
            module = row[1].strip() if len(row) > 1 else ""
            scenario = row[2].strip() if len(row) > 2 else ""
            expected = row[4].strip() if len(row) > 4 else ""
            num = int(tc_id.split("-")[1])
            block = block_for(num)
            entry = {
                "id": tc_id,
                "module": module,
                "priority": priority_for(tc_id, block),
                "scenario": scenario,
                "expected": expected,
            }
            if is_negative(scenario, expected):
                entry["expect_failure"] = True
            rows.append((block, entry))
    return rows


def main() -> None:
    if not CSV_PATH.exists():
        raise SystemExit(f"Missing CSV: {CSV_PATH}")

    cases_by_block: dict[str, list] = {"A": [], "B": [], "C": [], "D": []}
    for block, entry in load_cases():
        cases_by_block[block].append(entry)

    spec = {
        "project": "Vault Doc Manager",
        "test_type": "Sanity / Smoke",
        "generated_from": str(CSV_PATH.relative_to(ROOT)),
        "release_criteria": {
            "block_A": "All cases SAN-01 through SAN-08 must pass",
            "block_B": "No critical failure SAN-09 through SAN-27",
            "block_C": "No critical failure SAN-28 through SAN-36",
            "block_D": "SAN-37 and SAN-38 must pass",
            "release_decision": "All P0 cases pass; no open critical defects",
        },
        "execution_order": [
            "SAN-01 → SAN-08 (core happy path)",
            "SAN-09 → SAN-27 (validation and negatives)",
            "SAN-28 → SAN-36 (storage and APIs)",
            "SAN-37 → SAN-39 (upload API and security)",
        ],
        "blocks": cases_by_block,
    }

    header = (
        "# Auto-generated from CSV. Edit CSV then run: python scripts/generate_spec_from_csv.py\n"
    )
    OUT_PATH.write_text(header + yaml.dump(spec, sort_keys=False, allow_unicode=True), encoding="utf-8")
    total = sum(len(v) for v in cases_by_block.values())
    print(f"Wrote {total} cases to {OUT_PATH}")


if __name__ == "__main__":
    main()