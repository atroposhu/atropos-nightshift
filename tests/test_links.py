"""Every relative link in the docs and the demo knowledge base points at a file that exists (GitHub would 404)."""

import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ["README.md", "AGENTS.md", "docs/architecture.md", "docs/benchmark.md", "docs/ledger.md",
         "examples/eu-sme-rulebook/README.md"]


def test_relative_links_resolve():
    pages = [ROOT / p for p in PAGES] + sorted((ROOT / "examples/eu-sme-rulebook/knowledge").rglob("*.md"))
    broken = []
    for page in pages:
        for m in re.finditer(r'(?:\]\(|src="|srcset="|href=")([^)"#\s]+)', page.read_text(encoding="utf-8")):
            target = m.group(1)
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if not os.path.exists(os.path.normpath(page.parent / target.replace("%20", " "))):
                broken.append(f"{page.relative_to(ROOT)} -> {target}")
    assert broken == []
