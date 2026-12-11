"""Draw the benchmark result as an SVG bar chart: planted pairs found per distance bucket, per arm.

    python examples/eu-sme-rulebook/bench/chart.py   ->  docs/img/recall.svg

Sized to stay readable when GitHub scales it down to a phone screen: an 800-wide canvas, 24-30 px text.
The reference arm (retrieval told the subjects) is drawn hollow, so it does not read as a fourth method.
"""

from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[2] / "docs" / "img" / "recall.svg"
ARMS = [("A", "A: all 2.7M tokens, one request", "#FF4B00", False),
        ("B", "B: 128k windows", "#A8A8A8", False),
        ("C", "C: retrieval", "#5E5E5E", False),
        ("O", "Reference: retrieval told the subjects", "#A8A8A8", True)]
BUCKETS = [("0.1M", "0.1M apart"), ("1M", "1M apart"), ("2.4M", "2.4M apart")]
FONT = 'font-family="Inter, Helvetica Neue, Arial, sans-serif"'


def main() -> int:
    r = json.loads((HERE / "run" / "results.json").read_text(encoding="utf-8"))
    arms = [a for a in ARMS if a[0] in r["arms"]]
    W, H, left, right, top, bottom = 800, 660, 64, 24, 150, 170
    plot_w, plot_h = W - left - right, H - top - bottom
    group_w = plot_w / len(BUCKETS)
    bar_w = (group_w - 28) / len(arms)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t">',
           '<title id="t">Planted contradictions found, out of 10 per distance: whole corpus in one request 10, 10, 7; '
           '128k windows 2, 0, 0; retrieval 0, 0, 0; reference retrieval told the subjects 7, 10, 7</title>',
           f'<rect width="{W}" height="{H}" fill="#000000"/>',
           f'<text x="{left - 40}" y="52" {FONT} font-size="30" font-weight="500" fill="#FFFFFF">Planted contradictions found</text>',
           f'<text x="{left - 40}" y="88" {FONT} font-size="22" fill="#A8A8A8">out of 10, by distance between the two halves</text>']
    for k in (0, 5, 10):
        y = top + plot_h - plot_h * k / 10
        out.append(f'<line x1="{left}" y1="{y:.1f}" x2="{W - right}" y2="{y:.1f}" stroke="#333333"/>')
        out.append(f'<text x="{left - 12}" y="{y + 8:.1f}" {FONT} font-size="22" fill="#A8A8A8" text-anchor="end">{k}</text>')
    for g, (bucket, label) in enumerate(BUCKETS):
        x0 = left + g * group_w + 14
        for i, (arm, _, color, hollow) in enumerate(arms):
            found = r["arms"][arm]["by_bucket"].get(bucket, {}).get("found", 0)
            h = plot_h * found / 10
            x = x0 + i * bar_w + 3
            w = bar_w - 6
            y = top + plot_h - h
            if hollow:
                out.append(f'<rect x="{x + 1.5:.1f}" y="{y + 1.5:.1f}" width="{w - 3:.1f}" height="{max(h - 3, 0):.1f}" '
                           f'fill="none" stroke="{color}" stroke-width="3" stroke-dasharray="8 6"/>')
            else:
                out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{max(h, 3):.1f}" fill="{color}"/>')
            out.append(f'<text x="{x + w / 2:.1f}" y="{y - 10:.1f}" {FONT} font-size="24" font-weight="600" '
                       f'fill="{"#A8A8A8" if hollow else "#FFFFFF"}" text-anchor="middle">{found}</text>')
        out.append(f'<text x="{left + g * group_w + group_w / 2:.1f}" y="{top + plot_h + 38}" {FONT} font-size="24" '
                   f'fill="#EDEDED" text-anchor="middle">{label}</text>')
    rows = [arms[:2], arms[2:]]
    for r_i, row in enumerate(rows):
        lx, ly = left - 40, H - 78 + r_i * 40
        for arm, name, color, hollow in row:
            sw = (f'<rect x="{lx + 1.5}" y="{ly - 18.5}" width="19" height="19" fill="none" stroke="{color}" stroke-width="3" stroke-dasharray="5 4"/>'
                  if hollow else f'<rect x="{lx}" y="{ly - 20}" width="22" height="22" fill="{color}"/>')
            out.append(sw)
            out.append(f'<text x="{lx + 32}" y="{ly}" {FONT} font-size="22" fill="#D0D0D0">{name}</text>')
            lx += 32 + len(name) * 11.2 + 36
    out.append("</svg>")
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
