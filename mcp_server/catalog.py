"""Shared sanity catalog logic (used by MCP server and CLI demo)."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SPEC_PATH = ROOT / "specs" / "sanity.spec.yaml"


def load_spec() -> dict:
    with SPEC_PATH.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def flatten_cases(spec: dict) -> list[dict]:
    out: list[dict] = []
    for block, entries in (spec.get("blocks") or {}).items():
        for e in entries:
            out.append({**e, "block": block})
    return out


def list_sanity_tests(block: str | None = None, priority: str | None = None) -> str:
    cases = flatten_cases(load_spec())
    if block:
        cases = [c for c in cases if c.get("block") == block.upper()]
    if priority:
        cases = [c for c in cases if c.get("priority") == priority.upper()]
    return json.dumps(cases, indent=2)


def get_sanity_test(test_id: str) -> str:
    tid = test_id.strip().upper()
    for case in flatten_cases(load_spec()):
        if case.get("id") == tid:
            return json.dumps(case, indent=2)
    return json.dumps({"error": f"Unknown test id: {tid}"})


def release_criteria() -> str:
    return json.dumps(load_spec().get("release_criteria") or {}, indent=2)


TOOL_DEFINITIONS = [
    {
        "name": "list_sanity_tests",
        "description": "List sanity tests; optional block (A/B) or priority (P0/P1).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "block": {"type": "string"},
                "priority": {"type": "string"},
            },
        },
    },
    {
        "name": "get_sanity_test",
        "description": "Get one test case by ID (e.g. SAN-01).",
        "inputSchema": {
            "type": "object",
            "properties": {"test_id": {"type": "string"}},
            "required": ["test_id"],
        },
    },
    {
        "name": "release_criteria",
        "description": "Release / pass criteria from the spec.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def call_tool(name: str, arguments: dict) -> str:
    if name == "list_sanity_tests":
        return list_sanity_tests(arguments.get("block"), arguments.get("priority"))
    if name == "get_sanity_test":
        return get_sanity_test(arguments.get("test_id", ""))
    if name == "release_criteria":
        return release_criteria()
    return json.dumps({"error": f"Unknown tool: {name}"})