"""The ledger: one JSON line per model call, and a daily summary of it.

A ledger line holds only numbers and labels (time, role, tokens, latency, citation counts, error).
It never holds prompts, answers or paths outside the project.
"""

from __future__ import annotations

import json
import statistics
import threading
from collections import defaultdict
from pathlib import Path

_lock = threading.Lock()


def append(path: Path, entry: dict) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(entry, ensure_ascii=False, sort_keys=True)
    with _lock, open(path, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def read(path: Path) -> list[dict]:
    path = Path(path)
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return out


def _num(e: dict, key: str) -> float:
    v = e.get(key)
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else 0


def totals(entries: list[dict]) -> dict:
    entries = [e for e in entries if e.get("sent") is not False]  # never sent: not a call
    ok = [e for e in entries if not e.get("error") and _num(e, "output_tokens") > 0]
    inputs = sorted(int(_num(e, "input_tokens")) for e in ok)
    cites = [e.get("citations") or {} for e in entries]
    return {
        "calls": len(entries),
        "succeeded": len(ok),
        "failed": sum(1 for e in entries if e.get("error")),
        "input_tokens": sum(inputs),
        "cached_tokens": int(sum(_num(e, "cached_tokens") for e in ok)),
        "output_tokens": int(sum(_num(e, "output_tokens") for e in ok)),
        "model_hours": round(sum(_num(e, "total_s") for e in ok) / 3600, 1),
        "max_input_tokens": inputs[-1] if inputs else 0,
        "median_input_tokens": int(statistics.median(inputs)) if inputs else 0,
        "calls_over_1m": sum(1 for x in inputs if x >= 1_000_000),
        "calls_over_3m": sum(1 for x in inputs if x >= 3_000_000),
        "citations_total": int(sum(_num(c, "total") for c in cites)),
        "citations_valid": int(sum(_num(c, "valid") for c in cites)),
    }


def daily(entries: list[dict]) -> list[dict]:
    days: dict[str, list[dict]] = defaultdict(list)
    for e in entries:
        if e.get("sent") is False:
            continue
        days[str(e.get("time", ""))[:10]].append(e)
    return [{"day": d, **totals(days[d])} for d in sorted(days)]


def summary(entries: list[dict]) -> dict:
    return {"totals": totals(entries), "days": daily(entries)}


def markdown_table(days: list[dict]) -> str:
    rows = ["| Day | Requests answered | Input tokens | Output tokens | Max input | Calls over 1M | Model hours | Citations (valid / total) |",
            "| :- | -: | -: | -: | -: | -: | -: | -: |"]
    for d in days:
        rows.append(
            f"| {d['day']} | {d['succeeded']:,} | {d['input_tokens']:,} | {d['output_tokens']:,} | {d['max_input_tokens']:,} "
            f"| {d['calls_over_1m']:,} | {d['model_hours']} | {d['citations_valid']:,} / {d['citations_total']:,} |"
        )
    return "\n".join(rows)
