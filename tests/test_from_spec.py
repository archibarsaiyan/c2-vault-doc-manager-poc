"""Spec-driven sanity tests: YAML is the contract; pytest is the runner."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from tests.harness import VaultDocHarness

ROOT = Path(__file__).resolve().parents[1]
SPEC_PATH = ROOT / "specs" / "sanity.spec.yaml"


def _load_spec() -> dict:
    with SPEC_PATH.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def _all_cases(spec: dict) -> list[dict]:
    cases: list[dict] = []
    for block_id, entries in (spec.get("blocks") or {}).items():
        for entry in entries:
            cases.append({**entry, "block": block_id})
    return cases


SPEC = _load_spec()
CASES = _all_cases(SPEC)


@pytest.mark.parametrize("case", CASES, ids=[c["id"] for c in CASES])
def test_sanity_from_spec(case: dict) -> None:
    harness = VaultDocHarness()
    result = harness.run_case(
        case["id"],
        case.get("scenario", ""),
        expect_failure=bool(case.get("expect_failure")),
    )
    if case.get("expect_failure"):
        assert not result.ok, f"{case['id']} should have failed but passed: {result.detail}"
    else:
        assert result.ok, f"{case['id']} failed: {result.detail}"