"""Rewrite the usage numbers in README.md and docs/ledger.md from data/ledger-summary.json.

    python scripts/render_numbers.py

Only the text between `<!-- numbers:NAME -->` and `<!-- /numbers:NAME -->` markers changes, so every figure
about our team's usage comes from one export and is never typed by hand.
"""

from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from nightshift.ledger import markdown_table  # noqa: E402


def _m(n: float) -> str:
    return f"{n / 1e9:.2f} billion" if n >= 1e9 else f"{n / 1e6:,.0f}M"


def _day(iso: str) -> str:
    d = dt.datetime.fromisoformat(iso)
    return f"{d.day} {d:%B %Y}"


def _stamp(iso: str) -> str:
    d = dt.datetime.fromisoformat(iso)
    return f"{d.day} {d:%B %Y}, {d:%H:%M} CET"


def blocks(d: dict) -> dict[str, str]:
    w, a = d["window_totals"], d["totals"]
    since, to = _day(d["window"]["from"]), _stamp(d["window"]["to"])
    pct = 100 * a["citations_valid"] / a["citations_total"] if a["citations_total"] else 0
    team = f"""| | |
| :- | -: |
| SubQ Savant calls | at least {a['calls']:,} |
| Input tokens read | about {_m(a['input_tokens'])} |
| Output tokens written | about {_m(a['output_tokens'])} |
| Calls over 1M input tokens | at least {a['calls_over_1m']:,} |
| Largest single request | {a['max_input_tokens']:,} tokens |
| `path:line` citations checked by machine | {a['citations_total']:,}, of which {a['citations_valid']:,} ({pct:.1f}%) pointed to a real document and line |

From 2 December 2026 to {to}, including our contest runs (the benchmark and demo in this repository, and our
second entry). A few calls are missing from the ledgers (runs we moved between processes), so the counts are
lower bounds.

The {100 - pct:.1f}% of citations that pointed nowhere is exactly why Nightshift checks every citation by machine
and flags what fails, instead of trusting the model."""
    price = f"""**Why it is affordable.** Re-reading the whole knowledge base every night only makes sense at Savant's price.
Our team's {_m(w['input_tokens'])} input tokens from {since} to {to} would have cost **about
USD {w['list_price_usd']:,.0f} at SubQ's published list prices** (USD 0.10 per million input tokens, 0.01 cached, 0.50
output; the free week meant we paid nothing). SubQ describes Savant as working "at 20x lower cost than Sonnet"
(subq.ai, 11 December 2026)."""
    ledger = f"""Export time: {d['exported_at']}. The totals are both accounts together and include the contest runs
(this benchmark and demo, and our second entry); a few calls are missing from the ledgers, so the counts are lower bounds.

| | Calls | Input tokens | Output tokens | Calls over 1M | Calls over 3M | Median input | Model hours | Citations valid / total | List price |
| :- | -: | -: | -: | -: | -: | -: | -: | -: | -: |
| Since 2 December | {a['calls']:,} | {a['input_tokens']:,} | {a['output_tokens']:,} | {a['calls_over_1m']:,} | {a['calls_over_3m']:,} | {a['median_input_tokens']:,} | {a['model_hours']} | {a['citations_valid']:,} / {a['citations_total']:,} | USD {a['list_price_usd']:,.2f} |
| Since {since} | {w['calls']:,} | {w['input_tokens']:,} | {w['output_tokens']:,} | {w['calls_over_1m']:,} | {w['calls_over_3m']:,} | {w['median_input_tokens']:,} | {w['model_hours']} | {w['citations_valid']:,} / {w['citations_total']:,} | USD {w['list_price_usd']:,.2f} |

"Model hours" is the summed wall-clock time of the calls; calls ran in parallel. A citation is "valid" when
the cited document and line exist; whether the cited line supports the claim is checked separately (quotes)
and by the sceptical review. List price: SubQ's published Savant rates, USD 0.10 per million input tokens,
0.01 per million cached input tokens, 0.50 per million output tokens. The input-token count already contains the
cached tokens, so the price is (input minus cached) at 0.10, plus cached at 0.01, plus output at 0.50.

## Day by day

{markdown_table(d['days'])}"""
    return {"team": team, "price": price, "ledger": ledger}


def render(path: Path, values: dict[str, str]) -> int:
    text = path.read_text(encoding="utf-8")
    count = 0
    for name, body in values.items():
        pattern = re.compile(rf"(<!-- numbers:{name} -->\n).*?(\n<!-- /numbers:{name} -->)", re.S)
        text, n = pattern.subn(lambda m: m.group(1) + body + m.group(2), text)
        count += n
    path.write_text(text, encoding="utf-8")
    return count


def main() -> int:
    d = json.loads((ROOT / "data" / "ledger-summary.json").read_text(encoding="utf-8"))
    b = blocks(d)
    n = render(ROOT / "README.md", {"team": b["team"], "price": b["price"]})
    n += render(ROOT / "docs" / "ledger.md", {"ledger": b["ledger"]})
    print(f"rendered {n} blocks from data/ledger-summary.json ({d['exported_at']})")
    return 0 if n == 3 else 1


if __name__ == "__main__":
    raise SystemExit(main())
