"""Write the knowledge base as an Obsidian vault of Markdown pages.

Rules: a page is written only when its content changed, so a sync client sees real changes only;
no folder is ever deleted; pages that are no longer produced are left in place.
"""

from __future__ import annotations

import re
from pathlib import Path

EM_DASH = chr(0x2014)


def slug(text: str, limit: int = 70) -> str:
    s = re.sub(r"[^A-Za-z0-9]+", "-", text.lower()).strip("-")
    return s[:limit].rstrip("-") or "page"


def clean(text: str) -> str:
    """House style: no em dash in written text."""
    return re.sub(rf" ?{EM_DASH} ?", " - ", text)


def front_matter(meta: dict) -> str:
    lines = ["---"]
    for k, v in meta.items():
        if isinstance(v, list):
            lines.append(f"{k}:")
            lines.extend(f"  - {item}" for item in v)
        else:
            lines.append(f"{k}: {v}")
    lines.append("---")
    return "\n".join(lines) + "\n"


class VaultWriter:
    def __init__(self, root: Path):
        self.root = Path(root)
        self.written: list[Path] = []
        self.unchanged: list[Path] = []

    def write(self, rel: str, content: str) -> bool:
        """Write `content` to `rel` if it differs from what is there. Returns True when written."""
        target = self.root / rel
        content = clean(content)
        if not content.endswith("\n"):
            content += "\n"
        if target.exists() and target.read_text(encoding="utf-8") == content:
            self.unchanged.append(target)
            return False
        target.parent.mkdir(parents=True, exist_ok=True)
        tmp = target.with_suffix(target.suffix + ".tmp")
        tmp.write_text(content, encoding="utf-8")
        tmp.replace(target)
        self.written.append(target)
        return True
