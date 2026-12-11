"""Place the 30 planted contradictions in the corpus at fixed token distances and write planted.json.

    python examples/eu-sme-rulebook/bench/make_spec.py

Deterministic: the same corpus and statements give the same placement. Ten items per distance bucket:
about 0.1M, 1M and 2.4M tokens between the two halves (2.4M is close to the full corpus length).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))

from nightshift.bench.run import _token_positions  # noqa: E402
from nightshift.corpus import load  # noqa: E402

BYTES_PER_TOKEN = 5.16
BUCKETS = [("0.1M", 100_000), ("1M", 1_000_000), ("2.4M", 2_400_000)]


def main() -> int:
    corpus = load(HERE.parent / "corpus", ["*.txt"])
    pos = _token_positions(corpus, BYTES_PER_TOKEN)
    total = max(pos.values())
    candidates = []
    for d in corpus.documents:
        seen: dict[str, int] = {}
        for s in d.lines:
            seen[s] = seen.get(s, 0) + 1
        for n, s in enumerate(d.lines, 1):
            if len(s) >= 120 and seen[s] == 1 and n > 40:
                candidates.append((pos[(d.path, n)], d.path, s))
    candidates.sort()
    used: set[tuple[str, str]] = set()

    def nearest(target: int, avoid_doc: str | None = None):
        best = min((c for c in candidates if (c[1], c[2]) not in used and c[1] != avoid_doc),
                   key=lambda c: abs(c[0] - target))
        used.add((best[1], best[2]))
        return best

    statements = json.loads((HERE / "statements.json").read_text(encoding="utf-8"))
    items = []
    k = 0
    for label, distance in BUCKETS:
        span = total - distance
        for i in range(10):
            st = statements[k]
            start = int(span * (i + 0.5) / 10)
            a = nearest(start)
            b = nearest(a[0] + distance, avoid_doc=a[1])
            items.append({"id": f"P{k + 1:02d}", "bucket": label, "subject": st["subject"],
                          "a": {"doc": a[1], "anchor": a[2], "text": st["a"]},
                          "b": {"doc": b[1], "anchor": b[2], "text": st["b"]}})
            k += 1
    out = {"about": "30 planted contradictions for the Nightshift long-context benchmark. Written by Claude; "
                    "fictional subjects that do not exist in EU law, so no arm can answer from memory.",
           "items": items}
    (HERE / "planted.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {len(items)} items; corpus ~{total:,} tokens")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
