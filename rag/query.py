"""Simple keyword RAG (TF-IDF) — no external API keys."""

from __future__ import annotations

import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

STORE = Path(__file__).resolve().parent / "store" / "chunks.json"


def _tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def _idf(docs: list[list[str]]) -> dict[str, float]:
    n = len(docs)
    df: Counter[str] = Counter()
    for tokens in docs:
        for t in set(tokens):
            df[t] += 1
    return {t: math.log((1 + n) / (1 + c)) + 1 for t, c in df.items()}


def _tfidf_vector(tokens: list[str], idf: dict[str, float]) -> dict[str, float]:
    tf = Counter(tokens)
    total = sum(tf.values()) or 1
    return {t: (c / total) * idf.get(t, 0.0) for t, c in tf.items()}


def _cosine(a: dict[str, float], b: dict[str, float]) -> float:
    keys = set(a) & set(b)
    num = sum(a[k] * b[k] for k in keys)
    da = math.sqrt(sum(v * v for v in a.values()))
    db = math.sqrt(sum(v * v for v in b.values()))
    if da == 0 or db == 0:
        return 0.0
    return num / (da * db)


def search(query: str, top_k: int = 3) -> list[dict]:
    chunks = json.loads(STORE.read_text(encoding="utf-8"))
    docs = [_tokenize(c["text"]) for c in chunks]
    idf = _idf(docs)
    qv = _tfidf_vector(_tokenize(query), idf)
    scored = []
    for chunk, tokens in zip(chunks, docs):
        sv = _tfidf_vector(tokens, idf)
        scored.append(( _cosine(qv, sv), chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [{"score": round(s, 4), **c} for s, c in scored[:top_k]]


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python rag/query.py \"your question\"")
        raise SystemExit(1)
    q = " ".join(sys.argv[1:])
    if not STORE.exists():
        print("Run: python rag/ingest.py first")
        raise SystemExit(1)
    for hit in search(q):
        print(f"[{hit['id']}] ({hit['score']}) {hit['text'][:200]}...")


if __name__ == "__main__":
    main()