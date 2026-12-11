"""Build the browsable knowledge base (an Obsidian vault) from the run state."""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

from . import ledger
from .config import Config
from .vault import VaultWriter, front_matter

NOTICE = ("> [!note] Machine-written\n> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below "
          "was checked by a machine against the sources; the reading of the law was not. {disclaimer}\n")


def _json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _strip_json_block(text: str) -> str:
    return re.sub(r"\n```json\s*\n.*?```\s*$", "\n", text.rstrip(), flags=re.S).rstrip()


def _demote(text: str) -> str:
    """Headings inside a page start at level 3, under the page's own sections."""
    return re.sub(r"(?m)^(#{1,4}) ", lambda m: "#" * min(6, len(m.group(1)) + 2) + " ", text)


def _cell(s) -> str:
    return str(s or "").replace("|", "\\|").replace("\n", " ").strip()


def _link(location: str, corpus_rel: str) -> str:
    m = re.fullmatch(r"(.+?):(\d+)(?:-(\d+))?", location or "")
    if not m or m.group(1).startswith(("reports/", "reviews/")):
        return f"`{_cell(location)}`"
    anchor = f"#L{m.group(2)}" + (f"-L{m.group(3)}" if m.group(3) else "")
    return f"[`{_cell(location)}`]({corpus_rel}/{m.group(1)}{anchor})"


def _findings_table(checked: dict | None, corpus_rel: str, verdicts: dict[str, str] | None = None) -> list[str]:
    if not checked:
        return ["The answer had no machine-readable findings block, so its findings could not be checked.", ""]
    head = "| # | Finding | Evidence | Quote check |" + (" Review |" if verdicts is not None else "")
    rows = [head, "| :- | :- | :- | :- |" + (" :- |" if verdicts is not None else "")]
    for f in checked["findings"]:
        ev = "<br>".join(_link(e.get("location", ""), corpus_rel) for e in f["evidence"]) or "none"
        ok = "verified" if f["verified"] else "; ".join(sorted({e["problem"] for e in f["evidence"] if e["problem"]})) or "no evidence"
        row = f"| {_cell(f.get('id'))} | {_cell(f.get('claim'))} | {ev} | {ok} |"
        if verdicts is not None:
            row += f" {verdicts.get(str(f.get('id')), 'not reviewed')} |"
        rows.append(row)
    return rows + ["", f"Quotes verified: {checked['quotes_verified']} of {checked['quotes_total']}.", ""]


def build(cfg: Config, title_prefix: str = "") -> VaultWriter:
    state, vault = cfg.state_dir, cfg.vault_dir
    writer = VaultWriter(vault)
    corpus_rel_from_page = os.path.relpath(cfg.sources_root, vault / "Research")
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
                f"# {t['title']}", "", notice, f"**Question.** {t['question']}", ""]
        if t.get("why"):
            page += [f"**Why the planner asked.** {t['why']}", ""]
        page += ["## Report", "", _demote(_strip_json_block(report.read_text(encoding="utf-8"))), "",
                 "## Findings and machine checks", ""]
        page += _findings_table(meta.get("checked"), corpus_rel_from_page, verdicts if review.exists() else None)
        c = meta.get("citations") or {}
        page += [f"Citations in the text: {c.get('valid', 0)} of {c.get('total', 0)} point to an existing document and line.", ""]
        if review.exists():
            page += ["## Sceptical review", "", "A second, independent Savant call re-read the cited sources.", "",
                     _demote(_strip_json_block(review.read_text(encoding="utf-8"))), ""]
        writer.write(f"Research/{t['id']}.md", "\n".join(page))
        checked = meta.get("checked") or {}
        counts = review_meta.get("verdict_counts") or {}
        index_rows.append(f"| [[Research/{t['id']}\\|{_cell(t['title'])}]] | {_cell(t['origin'])} | "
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
            page += [f"## {label}", ""] + _findings_table((meta.get("checked") or {}).get(key), corpus_rel_from_page)
        page += ["## Tasks it queued", ""]
        page += [f"- [[Research/{t['id']}\\|{t['title']}]]: {t['why']}" for t in meta.get("accepted", [])] or ["- none"]
        writer.write(f"Planner/Round {n}.md", "\n".join(page))
        plan_rows.append(f"- [[Planner/Round {n}]]: {len(meta.get('accepted', []))} new tasks, "
                         f"{meta.get('usage', {}).get('input_tokens', 0):,} input tokens")
    t = ledger.totals(ledger.read(cfg.ledger_path))
    index = [front_matter({"type": "index", "project": cfg.name}), f"# {title_prefix}{cfg.name}", "", notice,
             "This knowledge base was written overnight by an Atropos Nightshift run: research tasks, a sceptical "
             "review of each, and a planner that reads the whole memory in one request and queues the next tasks.", "",
             f"Run size: {t['calls']} model calls, {t['input_tokens']:,} input tokens, {t['output_tokens']:,} output "
             f"tokens, largest request {t['max_input_tokens']:,} tokens.", "",
             "## Research", "", "| Page | Origin | Findings with verified quotes | Review: holds / wrong / unclear |",
             "| :- | :- | -: | -: |", *index_rows, "", "## Planner rounds", "", *(plan_rows or ["- none yet"]), ""]
    writer.write("00 Index.md", "\n".join(index))
    return writer
