"""Build the browsable knowledge base (plain Markdown, Obsidian-compatible) from the run state."""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

from . import ledger
from .config import Config
from .vault import VaultWriter, front_matter

NOTICE = ("> [!NOTE]\n> **Machine-written.**\n> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below "
          "was checked by a machine against the sources; the reading of the law was not. {disclaimer}\n")


def title_from_question(question: str, limit: int = 90) -> str:
    """A short title from a research question: its first sentence without asides, shortened if long."""
    q = " ".join(str(question).split())
    m = re.search(r"[?.!]", q)
    sentence, end = (q[:m.start()], q[m.start()]) if m else (q, "")
    sentence = re.sub(r" - [^-]*? - ", " ", sentence)          # drop a dash aside
    sentence = sentence.split(" - ")[0]                        # and an unclosed one
    lead = re.match(r"(?:As|When|If|For|Given|Since)\b[^,]{0,120}, (.+)", sentence)
    if lead:
        sentence = lead.group(1)[0].upper() + lead.group(1)[1:]
    if len(sentence) > limit and ", and " in sentence:
        sentence = sentence[:sentence.index(", and ")]
    if len(sentence) > limit and "," in sentence and sentence.index(",") >= 25:
        sentence = sentence[:sentence.index(",")]
    if len(sentence) > limit:
        return sentence[:limit].rsplit(" ", 1)[0].rstrip(",;:") + "..."
    return sentence + ("?" if end == "?" else "")


def display_title(task: dict) -> str:
    """The task's title, unless it is missing or just repeats the id; then one made from the question."""
    title = str(task.get("title") or "").strip()
    if title and title != task.get("id") and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", title):
        return title
    return title_from_question(task.get("question", "")) or str(task.get("id", ""))


def _json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _strip_json_block(text: str) -> str:
    return re.sub(r"\n```json\s*\n.*?```\s*$", "\n", text.rstrip(), flags=re.S).rstrip()


def _demote(text: str) -> str:
    """Headings inside a page start at level 3, under the page's own sections."""
    return re.sub(r"(?m)^(#{1,4}) ", lambda m: "#" * min(6, len(m.group(1)) + 2) + " ", text)


def _cell(s) -> str:
    return str(s or "").replace("|", "\\|").replace("\n", " ").strip()


def page_link(text: str, target: str, from_dir: str = "") -> str:
    """A standard Markdown link between knowledge-base pages (works on GitHub, in Obsidian and in any reader)."""
    rel = os.path.relpath(target, from_dir or ".")
    return f"[{text}]({rel.replace(' ', '%20')})"


def _link(location: str, corpus_rel: str, from_dir: str = "research") -> str:
    m = re.fullmatch(r"(.+?):(\d+)(?:-(\d+))?", location or "")
    if m and m.group(1).startswith(("reports/", "reviews/")):
        page = m.group(1).split("/", 1)[1].rsplit(".", 1)[0]
        return f"{page_link(page, f'research/{page}.md', from_dir)} (`{_cell(location)}`)"
    if not m:
        return f"`{_cell(location)}`"
    anchor = f"#L{m.group(2)}" + (f"-L{m.group(3)}" if m.group(3) else "")
    return f"[`{_cell(location)}`]({corpus_rel}/{m.group(1)}{anchor})"


def _findings_table(checked: dict | None, corpus_rel: str, verdicts: dict[str, str] | None = None,
                    from_dir: str = "research") -> list[str]:
    if not checked:
        return ["The answer had no machine-readable findings block, so its findings could not be checked.", ""]
    head = "| # | Finding | Evidence | Quote check |" + (" Review |" if verdicts is not None else "")
    rows = [head, "| :- | :- | :- | :- |" + (" :- |" if verdicts is not None else "")]
    for n, f in enumerate(checked["findings"], 1):
        f = {**f, "id": f.get("id") or n}
        ev = "<br>".join(_link(e.get("location", ""), corpus_rel, from_dir) for e in f["evidence"]) or "none"
        ok = "verified" if f["verified"] else "; ".join(sorted({e["problem"] for e in f["evidence"] if e["problem"]})) or "no evidence"
        row = f"| {_cell(f.get('id'))} | {_cell(f.get('claim'))} | {ev} | {ok} |"
        if verdicts is not None:
            row += f" {verdicts.get(str(f.get('id')), 'not reviewed')} |"
        rows.append(row)
    return rows + ["", f"Quotes verified: {checked['quotes_verified']} of {checked['quotes_total']}.", ""]


def build(cfg: Config, title_prefix: str = "") -> VaultWriter:
    state, vault = cfg.state_dir, cfg.vault_dir
    writer = VaultWriter(vault)
    corpus_rel_from_page = os.path.relpath(cfg.sources_root, vault / "research")
    notice = NOTICE.format(disclaimer=cfg.disclaimer)
    tasks = json.loads((state / "tasks.json").read_text(encoding="utf-8")) if (state / "tasks.json").exists() else []
    index_rows = []
    for t in tasks:
        report = state / "reports" / f"{t['id']}.md"
        if not report.exists():
            continue
        meta = _json(state / "reports" / f"{t['id']}.json")
        review_meta = _json(state / "reviews" / f"{t['id']}.json")
        review = state / "reviews" / f"{t['id']}.md"
        verdicts = {}
        review_checked = review_meta.get("checked") or {}
        for v in review_checked.get("findings", []):
            verdicts[str(v.get("id"))] = str(v.get("verdict", "?"))
        page = [front_matter({"type": "research", "origin": t["origin"], "model": cfg.model,
                              "sources": meta.get("sources", [])[:20]}),
                f"# {display_title(t)}", "", notice, f"**Question.** {t['question']}", ""]
        if t.get("why"):
            page += [f"**Why the planner asked.** {t['why']}", ""]
        m = re.fullmatch(r"planner round (\d+)", t.get("origin", ""))
        if m:
            page += [f"Queued by {page_link(f'planner round {m.group(1)}', f'planner/round-{m.group(1)}.md', 'research')}.", ""]
        page += ["## Report", "", _demote(_strip_json_block(report.read_text(encoding="utf-8"))), "",
                 "## Findings and machine checks", ""]
        page += _findings_table(meta.get("checked"), corpus_rel_from_page, verdicts if review.exists() else None)
        flags = [f for f in (meta.get("checked") or {}).get("findings", []) if not f.get("verified")]
        flags += [v for v in review_checked.get("findings", []) if v.get("verdict") in ("wrong", "unclear")]
        if flags:
            page += ["### Flagged", ""]
            page += [f"- {_cell(f.get('id'))}: " + (f"review says {f['verdict']}: {_cell(f.get('reason'))}" if f.get("verdict")
                     else "the quote could not be verified, treat this finding as unconfirmed") for f in flags]
            page.append("")
        c = meta.get("citations") or {}
        page += [f"Citations in the text: {c.get('valid', 0)} of {c.get('total', 0)} point to an existing document and line.", ""]
        if review.exists():
            page += ["## Sceptical review", "", "A second, independent Savant call re-read the cited sources.", "",
                     _demote(_strip_json_block(review.read_text(encoding="utf-8"))), ""]
        writer.write(f"research/{t['id']}.md", "\n".join(page))
        checked = meta.get("checked") or {}
        counts = review_meta.get("verdict_counts") or {}
        index_rows.append(f"| {page_link(_cell(display_title(t)), f'research/{t['id']}.md')} | {_cell(t['origin'])} | "
                          f"{checked.get('verified', 0)} / {checked.get('total', 0)} | "
                          f"{counts.get('holds', 0)} / {counts.get('wrong', 0)} / {counts.get('unclear', 0)} |")
    plan_rows = []
    for pj in sorted((state / "planner").glob("round-*.json"), key=lambda p: int(p.stem.split("-")[1])):
        meta = _json(pj)
        text = (state / "planner" / f"{pj.stem}.md").read_text(encoding="utf-8")
        n = meta.get("round")
        page = [front_matter({"type": "planner", "round": n, "model": cfg.model}),
                f"# Planner, round {n}", "", notice,
                f"The planner read **{meta.get('usage', {}).get('input_tokens', 0):,} tokens in one request**: "
                + ("the complete source corpus and " if meta.get("full_sources_in_memory") else "a source inventory and ")
                + f"every report and review written so far ({meta.get('memory_documents', 0)} documents).", "",
                "## Planner note", "", _demote(_strip_json_block(text)), ""]
        for key, label in (("contradictions", "Contradictions it found"), ("gaps", "Gaps it found")):
            page += [f"## {label}", ""] + _findings_table((meta.get("checked") or {}).get(key), corpus_rel_from_page,
                                                          from_dir="planner")
        page += ["## Tasks it queued", ""]
        queued_lines = []
        for t in meta.get("accepted", []):
            if (state / "reports" / f"{t['id']}.md").exists():
                queued_lines.append(f"- {page_link(_cell(display_title(t)), f'research/{t['id']}.md', 'planner')}: {_cell(t['why'])}")
            else:
                queued_lines.append(f"- {_cell(display_title(t))} (queued for the next run): {_cell(t['why'])}")
        page += queued_lines or ["- none"]
        writer.write(f"planner/round-{n}.md", "\n".join(page))
        plan_rows.append(f"- {page_link(f'Round {n}', f'planner/round-{n}.md')}: {len(meta.get('accepted', []))} new tasks, "
                         f"{meta.get('usage', {}).get('input_tokens', 0):,} input tokens")
    t = ledger.totals(ledger.read(cfg.ledger_path))
    index = [front_matter({"type": "index", "project": cfg.name}), f"# {title_prefix}{cfg.name}", "", notice,
             "This knowledge base was grown by Atropos Nightshift, a self-feeding research loop on SubQ Savant: "
             "research tasks, a sceptical review of each, machine checks of every quote, and a planner that reads "
             "the whole knowledge base and the sources in one request and decides what to research next.", "",
             *([f"**Written for.** {_cell(cfg.brief.splitlines()[0].lstrip('# '))} (the full brief: {page_link('brief.md', 'brief.md')})", ""] if cfg.brief else []),
             f"Run size: {t['calls']} model calls, {t['input_tokens']:,} input tokens, {t['output_tokens']:,} output "
             f"tokens, largest request {t['max_input_tokens']:,} tokens.", "",
             "## Research", "", "| Page | Origin | Findings with verified quotes | Review: holds / wrong / unclear |",
             "| :- | :- | -: | -: |", *index_rows, "", "## Planner rounds", "", *(plan_rows or ["- none yet"]), "",
             "## Morning digests", "",
             *([f"- {page_link(p.stem, f'digest/{p.name}')}" for p in sorted((vault / "digest").glob("*.md"), reverse=True)]
               or ["- none yet"]), ""]
    if cfg.brief:
        writer.write("brief.md", front_matter({"type": "brief"}) + cfg.brief + "\n")
    writer.write("index.md", "\n".join(index))
    return writer
