"""Build a tiny local RAG index from the sanity CSV + YAML spec."""

from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
STORE = Path(__file__).resolve().parent / "store"
CSV_PATH = ROOT / "data" / "Vault_Doc_Manager_Sanity_Test_Sheet.csv"
SPEC_PATH = ROOT / "specs" / "sanity.spec.yaml"


def _chunk_csv(text: str) -> list[dict]:
    chunks: list[dict] = []
    lines = text.splitlines()
    header_idx = None
    for i, line in enumerate(lines):
        if line.startswith("TC ID,"):
            header_idx = i
            break
    if header_idx is None:
        return [{"id": "csv-meta", "text": text[:4000], "source": "sanity.csv"}]

    preamble = "\n".join(lines[:header_idx])
    chunks.append({"id": "csv-preamble", "text": preamble, "source": "sanity.csv"})

    for line in lines[header_idx + 1 :]:
        if not line.strip() or line.startswith("TC ID,"):
            continue
        m = re.match(r"^(SAN-\d+)", line)
        tid = m.group(1) if m else f"row-{len(chunks)}"
        chunks.append({"id": tid, "text": line, "source": "sanity.csv"})
    return chunks


def _chunk_spec(spec: dict) -> list[dict]:
    chunks = [
        {
            "id": "spec-release",
            "text": json.dumps(spec.get("release_criteria", {})),
            "source": "sanity.spec.yaml",
        }
    ]
    for block, entries in (spec.get("blocks") or {}).items():
        for e in entries:
            chunks.append(
                {
                    "id": e["id"],
                    "text": f"{e['id']} block={block} module={e.get('module')} "
                    f"priority={e.get('priority')} scenario={e.get('scenario')} "
                    f"expected={e.get('expected')}",
                    "source": "sanity.spec.yaml",
                }
            )
    return chunks


def main() -> None:
    STORE.mkdir(parents=True, exist_ok=True)
    chunks: list[dict] = []
    if CSV_PATH.exists():
        chunks.extend(_chunk_csv(CSV_PATH.read_text(encoding="utf-8", errors="replace")))
    with SPEC_PATH.open(encoding="utf-8") as f:
        chunks.extend(_chunk_spec(yaml.safe_load(f)))

    (STORE / "chunks.json").write_text(json.dumps(chunks, indent=2), encoding="utf-8")
    print(f"Wrote {len(chunks)} chunks to {STORE / 'chunks.json'}")


if __name__ == "__main__":
    main()