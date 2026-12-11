"""Planted contradictions: insert each half as a new line after an anchor line, in a copy of the corpus.

A spec item: {"id", "bucket", "subject", "a": {"doc", "anchor", "text"}, "b": {...}}. The anchor is the
exact text of an existing line; the half is inserted right after its first occurrence in that document.
"""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path


def fingerprint(spec_path: Path) -> str:
    """SHA-256 of the spec file bytes; committed before any run so the list cannot change afterwards."""
    return hashlib.sha256(Path(spec_path).read_bytes()).hexdigest()


def load_spec(spec_path: Path) -> list[dict]:
    items = json.loads(Path(spec_path).read_text(encoding="utf-8"))["items"]
    ids = [i["id"] for i in items]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate item id in spec")
    for i in items:
        if i["a"]["doc"] == i["b"]["doc"]:
            raise ValueError(f"{i['id']}: both halves are in the same document")
    return items


def plant(corpus_dir: Path, items: list[dict], out_dir: Path) -> dict[str, dict]:
    """Copy `corpus_dir` to `out_dir` with the halves inserted. Returns item id -> half -> (doc, line)."""
    corpus_dir, out_dir = Path(corpus_dir), Path(out_dir)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    shutil.copytree(corpus_dir, out_dir)
    by_doc: dict[str, list[tuple[int, str, str, str]]] = {}
    for item in items:
        for half in ("a", "b"):
            h = item[half]
            lines = _lines(out_dir / h["doc"])
            idx = next((n for n, s in enumerate(lines) if s == h["anchor"]), None)
            if idx is None:
                raise ValueError(f"{item['id']}{half}: anchor not found in {h['doc']}")
            by_doc.setdefault(h["doc"], []).append((idx, item["id"], half, h["text"]))
    placed: dict[str, dict] = {i["id"]: {} for i in items}
    for doc, inserts in by_doc.items():
        lines = _lines(out_dir / doc)
        inserts.sort()
        for offset, (idx, item_id, half, text) in enumerate(inserts):
            placed[item_id][half] = {"doc": doc, "line": idx + 2 + offset}
        for idx, _, _, text in sorted(inserts, reverse=True):
            lines.insert(idx + 1, text)
        (out_dir / doc).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return placed


def _lines(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    return (text[:-1] if text.endswith("\n") else text).split("\n")
