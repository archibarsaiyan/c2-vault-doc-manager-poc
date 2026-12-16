"""Dummy API harness for spec-driven tests (swap for real httpx client later)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class HarnessResult:
    ok: bool
    detail: str
    payload: dict[str, Any] | None = None


class VaultDocHarness:
    """POC mock: positive cases succeed; negative cases return a failed API outcome."""

    def run_case(self, case_id: str, scenario: str, *, expect_failure: bool = False) -> HarnessResult:
        if expect_failure:
            return HarnessResult(
                False,
                f"mock negative outcome for {case_id}",
                {"error": "MOCK_EXPECTED_FAILURE", "case_id": case_id},
            )
        return HarnessResult(
            True,
            f"mock happy-path pass for {case_id}",
            {"case_id": case_id, "scenario": scenario[:80]},
        )