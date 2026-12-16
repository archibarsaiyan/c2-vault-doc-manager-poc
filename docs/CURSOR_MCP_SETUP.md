# Cursor MCP setup — `vault-sanity`

## Prerequisites

- **Python 3.10 or newer** (MCP Python SDK does not install on 3.9)
- Dependencies: `pip install -r requirements-mcp.txt` (inside the POC venv)

Check version:

```bash
python3 --version
```

On macOS without 3.10+, install e.g. `brew install python@3.12` and use that interpreter below.

## Configuration

1. Open **Cursor Settings → MCP** (or edit your user/project MCP config).
2. Add a server (adjust paths):

```json
{
  "mcpServers": {
    "vault-sanity": {
      "command": "/opt/homebrew/bin/python3.12",
      "args": ["/absolute/path/to/c2-evaluation-poc/mcp_server/server.py"]
    }
  }
}
```

3. Restart MCP / reload window.
4. In chat, try: *“Call vault-sanity `release_criteria`”* or *“List P0 sanity tests in block A.”*

## Without Python 3.10

Use the **CLI mirror** in demos (same tools):

```bash
python -m mcp_server.cli list_sanity_tests --block A --priority P0
python -m mcp_server.cli get_sanity_test SAN-06
python -m mcp_server.cli release_criteria
```

See `mcp-config.example.json` in the project root for a template.