"""Score benchmark answers against the planted list: recall by distance bucket, plus what else was reported."""

from __future__ import annotations

import re

from ..citations import verify_evidence

_LOC = re.compile(r"(.+?):(\d+)(?:\s*[-–]\s*L?(\d+))?")


def _span(location: str) -> tuple[str, int, int] | None:
    m = _LOC.fullmatch(str(location or "").strip().strip("`"))
    if not m:
        return None
    return m.group(1).split("/")[-1], int(m.group(2)), int(m.group(3) or m.group(2))


def matches(finding: dict, half: dict, slack: int = 2) -> bool:
    for e in finding.get("evidence") or []:
        s = _span(e.get("location")) if isinstance(e, dict) else None
        if s and s[0] == half["doc"] and s[1] - slack <= half["line"] <= s[2] + slack:
            return True
    return False


def score(findings: list[dict], placed: dict[str, dict], buckets: dict[str, str],
          lines: dict[str, list[str]]) -> dict:
    """`placed`: id -> {"a": {doc, line}, "b": {...}}; `buckets`: id -> bucket label."""
    found: dict[str, int] = {}
    half_only: set[str] = set()
    unmatched = 0
    for k, f in enumerate(findings):
        hit = False
        for item_id, halves in placed.items():
            a, b = matches(f, halves["a"]), matches(f, halves["b"])
            if a and b:
                found.setdefault(item_id, k)
                hit = True
            elif a or b:
                half_only.add(item_id)
                hit = True
        if not hit:
            unmatched += 1
    quotes = [verify_evidence(e, lines) for f in findings for e in (f.get("evidence") or []) if isinstance(e, dict)]
    by_bucket: dict[str, dict] = {}
    for item_id, bucket in buckets.items():
        b = by_bucket.setdefault(bucket, {"planted": 0, "found": 0})
        b["planted"] += 1
        b["found"] += item_id in found
    return {
        "planted": len(placed),
        "found": len(found),
        "recall": round(len(found) / max(1, len(placed)), 3),
        "by_bucket": by_bucket,
        "found_ids": sorted(found),
        "half_only_ids": sorted(half_only - set(found)),
        "reported": len(findings),
        "unmatched_reports": unmatched,
        "quotes_total": len(quotes),
        "quotes_verified": sum(1 for q in quotes if q is None),
    }
