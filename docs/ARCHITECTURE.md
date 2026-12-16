# Architecture — C2 Vault Doc Manager POC

## Context

Manual sanity testing for Vault Doc Manager is documented in a CSV sheet (39 cases, blocks A–D). This POC adds an **AI-ready QA layer** without calling production or QA APIs.

## Diagram

```mermaid
flowchart LR
  subgraph input [Inputs]
    CSV[data/Vault_Doc_Manager_Sanity_Test_Sheet.csv]
  end
  subgraph spec [Spec-driven testing]
    GEN[scripts/generate_spec_from_csv.py]
    YAML[specs/sanity.spec.yaml]
    PY[tests/test_from_spec.py]
    HAR[tests/harness.py mocks]
  end
  subgraph mcp [MCP]
    CAT[mcp_server/catalog.py]
    CLI[mcp_server/cli.py]
    SRV[mcp_server/server.py optional]
  end
  subgraph rag [RAG]
    ING[rag/ingest.py]
    Q[rag/query.py]
    STORE[(rag/store/chunks.json)]
  end
  subgraph agent [Agent]
    QA[agent/qa_assistant.py]
  end
  CSV --> GEN --> YAML
  YAML --> PY --> HAR
  YAML --> CAT
  CSV --> ING
  YAML --> ING
  ING --> STORE --> Q
  Q --> QA
  CAT --> QA
  CAT --> CLI
  CAT --> SRV
```

## Design decisions

| Decision | Rationale |
| --- | --- |
| CSV → YAML generator | Manual sheet stays authoritative for QA; automation syncs from it. |
| Single `catalog.py` | MCP CLI and MCP server share logic — no drift. |
| Mock harness | C2 demo runs offline; interface stable for future `httpx` client. |
| TF-IDF RAG | No API keys; easy to explain; upgrade path to embeddings. |
| Deterministic agent | Live eval demos don’t depend on model latency or keys. |

## Extension path

1. Replace `VaultDocHarness` with API client + secrets from vault.  
2. Register MCP server in CI for agent-based triage.  
3. Add Agent SDK evals on P0 subset (SAN-01–08, SAN-37–38).