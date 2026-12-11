"""Draw the benchmark result as an SVG bar chart: planted pairs found per distance bucket, per arm.

    python examples/eu-sme-rulebook/bench/chart.py   ->  docs/img/recall.svg
"""

from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[2] / "docs" / "img" / "recall.svg"
ARMS = [("A", "A: whole corpus, one request", "#FF4B00"),
        ("B", "B: 128k windows", "#A8A8A8"),
        ("C", "C: retrieval, 128k", "#5E5E5E"),
        ("O", "O: retrieval told the subjects (reference)", "#3A3A3A")]
BUCKETS = [("0.1M", "~0.1M tokens apart"), ("1M", "~1M tokens apart"), ("2.4M", "~2.4M tokens apart")]


def main() -> int:
    r = json.loads((HERE / "run" / "results.json").read_text(encoding="utf-8"))
    arms = [a for a in ARMS if a[0] in r["arms"]]
    W, H, left, top, bottom = 1200, 640, 90, 120, 120
    plot_w, plot_h = W - left - 60, H - top - bottom
    group_w = plot_w / len(BUCKETS)
    bar_w = min(70, (group_w - 80) / len(arms))
    font = 'font-family="Inter, Helvetica Neue, Arial, sans-serif"'
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t">',
           '<title id="t">Planted contradictions found, by distance between the two halves</title>',
           f'<rect width="{W}" height="{H}" fill="#000000"/>',
           f'<text x="{left}" y="56" {font} font-size="28" font-weight="500" fill="#FFFFFF">Planted contradictions found, out of 10 per distance</text>',
           f'<text x="{left}" y="86" {font} font-size="16" fill="#A8A8A8">Same model (SubQ Savant 1.4), same prompt; only the context differs. Corpus: 77 EU acts, 2.7M tokens.</text>']
    for k in range(0, 11, 2):
        y = top + plot_h - plot_h * k / 10
        out.append(f'<line x1="{left}" y1="{y:.1f}" x2="{W - 60}" y2="{y:.1f}" stroke="#222222"/>')
        out.append(f'<text x="{left - 14}" y="{y + 5:.1f}" {font} font-size="14" fill="#A8A8A8" text-anchor="end">{k}</text>')
    for g, (bucket, label) in enumerate(BUCKETS):
        x0 = left + g * group_w + (group_w - bar_w * len(arms)) / 2
        for i, (arm, _, color) in enumerate(arms):
            found = r["arms"][arm]["by_bucket"].get(bucket, {}).get("found", 0)
            h = plot_h * found / 10
            x = x0 + i * bar_w
            out.append(f'<rect x="{x + 4:.1f}" y="{top + plot_h - h:.1f}" width="{bar_w - 8:.1f}" height="{max(h, 2):.1f}" fill="{color}"/>')
            out.append(f'<text x="{x + bar_w / 2:.1f}" y="{top + plot_h - h - 10:.1f}" {font} font-size="16" font-weight="500" fill="#FFFFFF" text-anchor="middle">{found}</text>')
        out.append(f'<text x="{left + g * group_w + group_w / 2:.1f}" y="{top + plot_h + 32}" {font} font-size="16" fill="#EDEDED" text-anchor="middle">{label}</text>')
    lx = left
    for arm, name, color in arms:
        out.append(f'<rect x="{lx}" y="{H - 44}" width="14" height="14" fill="{color}"/>')
        out.append(f'<text x="{lx + 22}" y="{H - 32}" {font} font-size="14" fill="#A8A8A8">{name}</text>')
        lx += 22 + len(name) * 7.4 + 34
    out.append("</svg>")
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
