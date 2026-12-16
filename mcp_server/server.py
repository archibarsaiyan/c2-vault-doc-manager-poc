#!/usr/bin/env python3
"""MCP server (requires Python 3.10+ and `pip install mcp`)."""

from __future__ import annotations

import sys

try:
    from mcp.server.fastmcp import FastMCP
except ImportError:
    print(
        "MCP SDK needs Python 3.10+. Use: python mcp_server/cli.py list_sanity_tests --block A",
        file=sys.stderr,
    )
    raise SystemExit(1) from None

from mcp_server.catalog import (
    get_sanity_test,
    list_sanity_tests,
    release_criteria,
)

mcp = FastMCP("vault-sanity")


@mcp.tool()
def list_sanity_tests_tool(block: str | None = None, priority: str | None = None) -> str:
    return list_sanity_tests(block, priority)


@mcp.tool()
def get_sanity_test_tool(test_id: str) -> str:
    return get_sanity_test(test_id)


@mcp.tool()
def release_criteria_tool() -> str:
    return release_criteria()


if __name__ == "__main__":
    mcp.run()