"""``nightshift init``: write brief.md and nightshift.toml from five questions. No model call."""

from __future__ import annotations

import datetime as dt
import re
from pathlib import Path
from typing import Callable

TEMPLATE_BRIEF = """# {who}

**Who we are.** {who}

**What we want to know.**
{goals}

**Open questions.**
{questions}

**How to answer.** Plain language, concrete, every statement with the source line it comes from. Say clearly
when the sources do not settle something.
"""

TEMPLATE_TOML = """# Written by `nightshift init`. Edit freely; see examples/eu-sme-rulebook/nightshift.toml for every option.

[project]
name = "{name}"
brief = "brief.md"

[model]
name = "subq-savant-1.4"
effort = "high"
# Bytes per token: 5.2 for English prose with line numbers, about 3 for code. Measure on your sources.
bytes_per_token = {bpt}

[limits]
max_inflight_tokens = 4_500_000
max_concurrent_requests = 9
max_input_tokens = 3_700_000
max_calls = {max_calls}
stop_at = "{stop_at}"
parallel = 3
rounds = {rounds}
tasks_per_round = 4

[sources]
root = "{sources}"

[output]
state = "state"
vault = "knowledge"
{topics}"""


def _slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40] or "topic"


def _toml_str(s: str) -> str:
    """Escape for a TOML basic string (also safe inside triple quotes)."""
    return " ".join(s.replace(chr(92), chr(92) * 2).replace('"', chr(92) + '"').split())


def _ask_list(ask: Callable[[str], str], prompt: str) -> list[str]:
    print(prompt + " One per line; an empty line ends the list.")
    items = []
    while True:
        line = ask("  - ").strip()
        if not line:
            return items
        items.append(line)


def build(answers: dict, now: dt.datetime) -> tuple[str, str]:
    who = answers["who"].strip() or "Our company"
    goals = answers["goals"] or ["What applies to us, and what should we do about it?"]
    questions = answers["questions"] or ["(none yet)"]
    hours = float(answers["hours"])
    stop_at = (now + dt.timedelta(hours=hours)).replace(microsecond=0).isoformat()
    topics = []
    for g in goals:
        topics.append(f'\n[[topic]]\nid = "{_slug(g)}"\ntitle = "{_toml_str(g[:100])}"\n'
                      f'question = """{_toml_str(g)} Answer for the reader of the brief: what it means for them, with dates and conditions."""\n')
    brief = TEMPLATE_BRIEF.format(who=who, goals="\n".join(f"- {g}" for g in goals),
                                  questions="\n".join(f"- {q}" for q in questions))
    toml = TEMPLATE_TOML.format(name=_toml_str(who[:80]), bpt=answers["bpt"], max_calls=int(answers["max_calls"]),
                                stop_at=stop_at, rounds=max(2, min(8, int(hours // 2) + 1)),
                                sources=_toml_str(answers["sources"]), topics="".join(topics))
    return brief, toml


def run(folder: Path, yes: bool = False, force: bool = False, ask: Callable[[str], str] = input,
        now: dt.datetime | None = None) -> int:
    folder = Path(folder)
    now = now or dt.datetime.now(dt.timezone.utc).astimezone()
    targets = [folder / "brief.md", folder / "nightshift.toml"]
    existing = [t for t in targets if t.exists()]
    if existing and not force:
        print(f"not overwriting {', '.join(str(t) for t in existing)} (use --force)")
        return 1
    if yes:
        answers = {"who": "Our company (describe it in one sentence)", "goals": [], "questions": [],
                   "sources": "sources", "hours": 8, "max_calls": 40, "bpt": 4.5}
    else:
        print("Nightshift setup: five questions, no model call. Press Enter to accept a [default].\n")
        answers = {"who": ask("1. Who are you? Your company or project in one sentence: ")}
        answers["goals"] = _ask_list(ask, "2. What do you want to know? Each goal becomes a first research topic.")
        answers["questions"] = _ask_list(ask, "3. Which questions are open?")
        answers["sources"] = ask("4. Where are your sources (a folder, relative to the config) [sources]: ").strip() or "sources"
        hours = ask("5. How long may it run, in hours [8]: ").strip() or "8"
        calls = ask("   And at most how many model calls [40]: ").strip() or "40"
        answers.update(hours=float(hours), max_calls=int(calls), bpt=4.5)
    brief, toml = build(answers, now)
    folder.mkdir(parents=True, exist_ok=True)
    targets[0].write_text(brief, encoding="utf-8")
    targets[1].write_text(toml, encoding="utf-8")
    cfg = targets[1]
    print(f"\nwrote {targets[0]} and {cfg}")
    sources = folder / answers["sources"]
    if not sources.exists():
        sources.mkdir(parents=True)
        print(f"created the sources folder {sources}: put your documents there")
    print("\nNext:")
    print(f"  nightshift estimate -c {cfg}      # token sizes, no call")
    print(f"  export SUBQ_API_KEY=...")
    print(f"  nightshift run -c {cfg}           # the loop; this spends API quota")
    print(f"  nightshift digest -c {cfg}        # in the morning")
    return 0
