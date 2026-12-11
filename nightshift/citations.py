"""Machine checks on what the model cites.

1. ``check_citations``: every ``path:line`` (or ``path:start-end``) in an answer must name a document
   in the corpus and lines that exist.
2. ``check_findings``: for structured findings, every piece of evidence must also carry a verbatim
   quote, and the quote must appear within a few lines of the cited location.
"""

from __future__ import annotations

import json
import re

_CITE = re.compile(
    r"(?P<path>(?:[A-Za-z0-9_@.\-\[\]()+]+/)*[A-Za-z0-9_@.\-\[\]()+]*\.[A-Za-z0-9]{1,8})"
    r"(?::(?P<s1>\d+)(?:\s*[-–]\s*L?(?P<s2>\d+))?|#L(?P<s3>\d+)(?:-L?(?P<s4>\d+))?)"
)
_LOCATION = re.compile(r"(.+?)(?::|#L)(\d+)(?:\s*[-–]\s*L?(\d+))?")


def resolve(path: str, line_counts: dict[str, int]) -> tuple[str | None, str]:
    """Map a cited path to a corpus path: exact, or a unique suffix match."""
    if path in line_counts:
        return path, "exact"
    path = path.strip("`'\"()[] ")
    while path.startswith("./"):
        path = path[2:]
    if path in line_counts:
        return path, "exact"
    candidates = [p for p in line_counts if p.endswith("/" + path)]
    if len(candidates) == 1:
        return candidates[0], "suffix"
    if candidates:
        return None, "ambiguous path"
    return None, "no such document"


def check_citations(answer: str, line_counts: dict[str, int]) -> dict:
    seen: set[tuple[str, int, int]] = set()
    results = []
    for m in _CITE.finditer(answer):
        path = m.group("path")
        a = int(m.group("s1") or m.group("s3"))
        b = m.group("s2") or m.group("s4")
        b = int(b) if b else a
        if (path, a, b) in seen:
            continue
        seen.add((path, a, b))
        label = f"{path}:{a}" + (f"-{b}" if b != a else "")
        rel, how = resolve(path, line_counts)
        if rel is None:
            results.append({"cite": label, "problem": how})
        elif not (1 <= a <= b <= line_counts[rel]):
            results.append({"cite": label, "problem": f"no such line (the document has {line_counts[rel]})"})
        else:
            results.append({"cite": label, "problem": None})
    broken = [r for r in results if r["problem"]]
    return {"total": len(results), "valid": len(results) - len(broken), "broken": broken}


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def extract_json(answer: str):
    """The last parseable ```json block (or a bare JSON object or array) in the answer, else None."""
    blocks = re.findall(r"```(?:json)?\s*\n(.*?)```", answer, re.S)
    for block in reversed(blocks):
        try:
            return json.loads(block)
        except json.JSONDecodeError:
            continue
    for opener, closer in (("{", "}"), ("[", "]")):
        i, j = answer.find(opener), answer.rfind(closer)
        if 0 <= i < j:
            try:
                return json.loads(answer[i:j + 1])
            except json.JSONDecodeError:
                pass
    return None


def verify_evidence(evidence: dict, lines: dict[str, list[str]], window: int = 3) -> str | None:
    """None when the evidence holds; otherwise the reason it does not."""
    location = str(evidence.get("location") or "").strip().strip("`")
    quote = _norm(re.sub(r"(?m)^\s*\d+\|\s?", "", str(evidence.get("quote") or "")).strip("`\"'“”„"))
    m = _LOCATION.fullmatch(location)
    if not m:
        return "location is not path:line"
    counts = {p: len(v) for p, v in lines.items()}
    rel, how = resolve(m.group(1), counts)
    if rel is None:
        return how
    a = int(m.group(2))
    b = int(m.group(3) or a)
    if not (1 <= a <= b <= counts[rel]):
        return f"no such line (the document has {counts[rel]})"
    if len(quote) < 8:
        return "quote missing or too short"
    span = _norm(" ".join(lines[rel][max(0, a - 1 - window):b + window]))
    pieces = [p for p in re.split(r"\s*(?:\.\.\.|…)\s*", quote) if p]
    if not all(p in span for p in pieces):
        return f"quote not found within {window} lines of the location"
    return None


def check_findings(findings: list[dict], lines: dict[str, list[str]], window: int = 3) -> dict:
    """Annotate each finding's evidence with `verified`/`problem`; a finding is verified when all its evidence is."""
    out = []
    for f in findings:
        evidence = f.get("evidence") or []
        checked = []
        for e in evidence if isinstance(evidence, list) else []:
            if not isinstance(e, dict):
                continue
            problem = verify_evidence(e, lines, window)
            checked.append({**e, "verified": problem is None, "problem": problem})
        ok = bool(checked) and all(e["verified"] for e in checked)
        out.append({**f, "evidence": checked, "verified": ok})
    return {
        "findings": out,
        "total": len(out),
        "verified": sum(1 for f in out if f["verified"]),
        "quotes_total": sum(len(f["evidence"]) for f in out),
        "quotes_verified": sum(1 for f in out for e in f["evidence"] if e["verified"]),
    }
