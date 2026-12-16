#!/usr/bin/env python3
"""CLI mirror of MCP tools (works on Python 3.9+ for live demos without MCP SDK)."""

from __future__ import annotations

import argparse
import json

from mcp_server.catalog import call_tool, release_criteria, list_sanity_tests, get_sanity_test


def main() -> None:
    parser = argparse.ArgumentParser(description="Vault sanity MCP tools (CLI)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list_sanity_tests")
    p_list.add_argument("--block")
    p_list.add_argument("--priority")

    p_get = sub.add_parser("get_sanity_test")
    p_get.add_argument("test_id")

    sub.add_parser("release_criteria")

    args = parser.parse_args()
    if args.cmd == "list_sanity_tests":
        print(list_sanity_tests(args.block, args.priority))
    elif args.cmd == "get_sanity_test":
        print(get_sanity_test(args.test_id))
    else:
        print(release_criteria())


if __name__ == "__main__":
    main()