"""Turn an HTML or XHTML document into plain text, one block per line."""

from __future__ import annotations

import re
from html.parser import HTMLParser

EM_DASH = chr(0x2014)

BLOCK_TAGS = {
    "p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6",
    "table", "section", "article", "td", "th", "dt", "dd", "blockquote",
}
SKIP_TAGS = {"script", "style", "noscript", "head", "nav", "footer", "svg"}


class _Extractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.skip_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS:
            self.skip_depth += 1
        elif tag in BLOCK_TAGS:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP_TAGS:
            self.skip_depth = max(0, self.skip_depth - 1)
        elif tag in BLOCK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip_depth:
            self.parts.append(data)


def normalise(line: str) -> str:
    """Collapse whitespace and write the em dash as a spaced hyphen (house style; the meaning is unchanged)."""
    line = " ".join(line.split())
    return re.sub(rf"\s*{EM_DASH}\s*", " - ", line).strip()


def html_to_text(html: str) -> str:
    """Return the visible text of `html`, normalised, one block per line, without empty lines."""
    parser = _Extractor()
    parser.feed(html)
    parser.close()
    lines = (normalise(line) for line in "".join(parser.parts).splitlines())
    return "\n".join(line for line in lines if line) + "\n"
