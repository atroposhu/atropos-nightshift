"""Secret and personal-data masking, applied to every line before it leaves the machine.

The masker replaces a matched value with ``[MASK:<kind>]`` and keeps the rest of the line, so
line numbers and citations stay stable. It counts matches per kind but never stores values.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Callable

Validator = Callable[[re.Match], bool]

_CODE_WORDS = {
    "string", "number", "boolean", "null", "undefined", "true", "false", "none",
    "required", "optional", "text", "varchar", "process", "env", "str", "int",
}
_EXAMPLE_DOMAIN = re.compile(r"(?:^|\.)(?:example\.(?:com|org|net)|example|test|invalid|localhost)$", re.I)
_MEMBER_EXPR = re.compile(r"^[A-Za-z_$][\w$]*(?:\.[A-Za-z_$][\w$]*)+$")


def _iban_valid(m: re.Match) -> bool:
    s = m.group(0).replace(" ", "")
    if not 15 <= len(s) <= 34:
        return False
    digits = "".join(str(int(c, 36)) for c in s[4:] + s[:4])
    return int(digits) % 97 == 1


def _luhn_valid(m: re.Match) -> bool:
    digits = [int(c) for c in re.sub(r"\D", "", m.group(0))]
    if not 13 <= len(digits) <= 19:
        return False
    total = 0
    for i, d in enumerate(reversed(digits)):
        if i % 2:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def _secret_value(m: re.Match) -> bool:
    """A code reference (a type, a call, a member expression, an env read) is not a secret value."""
    value = m.group(4)
    if value.lower() in _CODE_WORDS or value.startswith(("$", "process.", "os.", "env.", "import.meta")):
        return False
    if not m.group(3):
        after = m.string[m.end(4):m.end(4) + 1]
        if after == "(" or _MEMBER_EXPR.match(value):
            return False
        rest = m.string[m.end(4):].lstrip()[:1]
        if re.fullmatch(r"[A-Za-z_$][\w$]*", value) and rest and rest in ",})];":
            return False
    return True


# (kind, pattern, group to mask or None for the whole match, validator)
PATTERNS: list[tuple[str, re.Pattern, int | None, Validator | None]] = [
    ("private_key", re.compile(r"-----BEGIN [A-Z0-9 ]*-----"), None, None),
    ("github_token", re.compile(r"github_pat_[A-Za-z0-9_]{20,}"), None, None),
    ("github_token", re.compile(r"(?<![A-Za-z0-9])gh[pousr]_[A-Za-z0-9]{20,}"), None, None),
    ("api_key", re.compile(r"(?<![A-Za-z0-9])sk-(?=[A-Za-z0-9_\-]*\d)[A-Za-z0-9_\-]{20,}"), None, None),
    ("stripe_key", re.compile(r"(?<![A-Za-z0-9])[sr]k_(?:live|test)_[A-Za-z0-9]{10,}"), None, None),
    ("aws_key", re.compile(r"(?<![A-Z0-9])(?:AKIA|ASIA)[0-9A-Z]{16}(?![0-9A-Z])"), None, None),
    ("slack_token", re.compile(r"(?<![A-Za-z0-9])xox[abposr]-[A-Za-z0-9\-]{10,}"), None, None),
    ("google_key", re.compile(r"AIza[0-9A-Za-z_\-]{35}"), None, None),
    ("npm_token", re.compile(r"(?<![A-Za-z0-9])npm_[A-Za-z0-9]{36}"), None, None),
    ("jwt", re.compile(r"eyJ[A-Za-z0-9_\-]{10,}(?:\.[A-Za-z0-9_\-]+){0,2}"), None, None),
    ("bearer", re.compile(r"(?i)(?<=bearer )[A-Za-z0-9._\-~+/]{16,}=*"), None, None),
    (
        "connection_string",
        re.compile(r"(?i)(?:postgres(?:ql)?|mysql|mariadb|mongodb(?:\+srv)?|redis|rediss|amqps?)://([^\s'\"`<>/@]+)@"),
        1,
        None,
    ),
    (
        "password",
        re.compile(
            r"(?i)\b(password|passwd|pwd|secret|api[_\-]?key|access[_\-]?token|auth[_\-]?token|client[_\-]?secret)"
            r"(\s*[=:]\s*)([\"']?)([^\s\"'`&;,(){}<>]{4,})"
        ),
        4,
        _secret_value,
    ),
    (
        "email",
        re.compile(r"(?<![A-Za-z0-9._%+\-])[A-Za-z0-9._%+\-]+@([A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,})"),
        None,
        lambda m: not _EXAMPLE_DOMAIN.search(m.group(1)),
    ),
    (
        "iban",
        re.compile(r"(?<![A-Z0-9])[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){2,7}(?: ?[A-Z0-9]{1,4})?(?![A-Z0-9])"),
        None,
        _iban_valid,
    ),
    ("card_number", re.compile(r"(?<![\d\-])\d{4}(?:[ \-]?\d{4}){2,3}(?:[ \-]?\d{1,3})?(?![\d\-])"), None, _luhn_valid),
    ("phone", re.compile(r"(?<![\w+])\+\d{1,3}[ \-/]?\(?\d{1,4}\)?(?:[ \-/]?\d{2,4}){2,4}(?![\w\-])"), None, None),
]

_BEGIN = re.compile(r"-----BEGIN [A-Z0-9 ]*-----")
_END = re.compile(r"-----END [A-Z0-9 ]*-----")


@dataclass
class Masker:
    """Masks line by line. `forbidden` are exact values (for example the API key) that must never leave."""

    forbidden: list[str] = field(default_factory=list)
    counts: dict[str, int] = field(default_factory=dict)
    _in_key_block: bool = False

    def _hit(self, kind: str) -> str:
        self.counts[kind] = self.counts.get(kind, 0) + 1
        return f"[MASK:{kind}]"

    def new_document(self) -> None:
        self._in_key_block = False

    def line(self, s: str) -> str:
        for value in self.forbidden:
            if value and value in s:
                s = s.replace(value, self._hit("forbidden_value"))
        if self._in_key_block:
            if _END.search(s):
                self._in_key_block = False
                return s
            return self._hit("private_key") if s.strip() else s
        if _BEGIN.search(s) and not _END.search(s):
            self._in_key_block = True
        for kind, pattern, group, validator in PATTERNS:
            s = self._replace(s, kind, pattern, group, validator)
        return s

    def _replace(self, s, kind, pattern, group, validator):
        pieces: list[str] = []
        last = 0
        for m in pattern.finditer(s):
            if validator is not None and not validator(m):
                continue
            start, end = m.span() if group is None else m.span(group)
            if start < last or "[MASK:" in s[start:end]:
                continue
            pieces.append(s[last:start])
            pieces.append(self._hit(kind))
            last = end
        if not pieces:
            return s
        pieces.append(s[last:])
        return "".join(pieces)

    def text(self, t: str) -> str:
        self.new_document()
        return "\n".join(self.line(x) for x in t.split("\n"))

    @property
    def total(self) -> int:
        return sum(self.counts.values())
