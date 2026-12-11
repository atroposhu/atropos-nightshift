"""Load a source corpus, mask it, and render it with stable line numbers for citation.

Every document is rendered as ``=== <relative path> ===`` followed by ``<line>| <text>`` lines.
Citations in the model's answers use ``path:line`` and are checked against this rendering.
"""

from __future__ import annotations

import fnmatch
import math
from dataclasses import dataclass, field
from pathlib import Path

from .masking import Masker

TEXT_SUFFIXES = {".txt", ".md", ".mdx", ".rst", ".html", ".json", ".yml", ".yaml", ".toml", ".csv",
                 ".py", ".ts", ".tsx", ".js", ".sql", ".sh", ".css"}
SECRET_NAMES = {".env", "id_rsa", "id_ed25519", ".netrc", ".npmrc", ".pypirc", "credentials.json", "secrets.json"}
SECRET_SUFFIXES = {".pem", ".key", ".p12", ".pfx", ".jks", ".keystore", ".kdbx", ".age"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", ".obsidian", ".trash"}
MAX_FILE_BYTES = 2_000_000


@dataclass
class Document:
    path: str
    lines: list[str]

    def render(self) -> str:
        body = "\n".join(f"{i}| {s}" for i, s in enumerate(self.lines, 1))
        return f"=== {self.path} ===\n{body}\n"


@dataclass
class Corpus:
    documents: list[Document] = field(default_factory=list)
    skipped: list[tuple[str, str]] = field(default_factory=list)

    def render(self) -> str:
        return "\n".join(d.render() for d in self.documents)

    def line_counts(self) -> dict[str, int]:
        return {d.path: len(d.lines) for d in self.documents}

    def lines(self) -> dict[str, list[str]]:
        return {d.path: d.lines for d in self.documents}

    def get(self, path: str) -> Document | None:
        return next((d for d in self.documents if d.path == path), None)

    def subset(self, paths: list[str]) -> "Corpus":
        wanted = set(paths)
        return Corpus([d for d in self.documents if d.path in wanted])


def skip_reason(rel: Path, size: int) -> str | None:
    name = rel.name.lower()
    if any(part in SKIP_DIRS for part in rel.parts[:-1]):
        return "ignored directory"
    if name.startswith(".env") or name in SECRET_NAMES or rel.suffix.lower() in SECRET_SUFFIXES:
        return "looks like a secret"
    if rel.suffix.lower() not in TEXT_SUFFIXES:
        return "not a text file"
    if size > MAX_FILE_BYTES:
        return "larger than 2 MB"
    return None


def load(root: Path, include: list[str] | None = None, masker: Masker | None = None,
         prefix: str = "") -> Corpus:
    """Load every text file under `root` (sorted), masked line by line. Paths are relative to `root`."""
    root = Path(root)
    masker = masker or Masker()
    corpus = Corpus()
    files = [root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file())
    for f in files:
        rel = Path(f.name) if root.is_file() else f.relative_to(root)
        rel_s = prefix + rel.as_posix()
        if include and not any(fnmatch.fnmatch(rel.as_posix(), pat) for pat in include):
            continue
        reason = skip_reason(rel, f.stat().st_size)
        if reason:
            corpus.skipped.append((rel_s, reason))
            continue
        raw = f.read_bytes()
        if b"\x00" in raw[:8192]:
            corpus.skipped.append((rel_s, "binary"))
            continue
        masker.new_document()
        text = raw.decode("utf-8", errors="replace")
        if text.endswith("\n"):
            text = text[:-1]
        corpus.documents.append(Document(rel_s, [masker.line(s) for s in text.split("\n")]))
    return corpus


def estimate_tokens(text: str, bytes_per_token: float) -> int:
    return math.ceil(len(text.encode("utf-8")) / bytes_per_token)
