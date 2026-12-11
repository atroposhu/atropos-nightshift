"""The morning digest: what is new, what contradicts what, what was flagged, and the next questions.

Nightshift only writes knowledge. The digest is where a person reads what changed overnight and decides what,
if anything, to act on.
"""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

from . import ledger
from .config import Config
from .publish import _cell, _link, display_title, page_link
from .vault import VaultWriter, front_matter


def _load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _after(stamp: str | None, since: dt.datetime | None) -> bool:
    if since is None:
        return True
    if not stamp:
        return False
    return dt.datetime.fromisoformat(stamp) > since


def collect(cfg: Config, since: dt.datetime | None) -> dict:
    state = cfg.state_dir
    tasks = {t["id"]: t for t in (json.loads((state / "tasks.json").read_text(encoding="utf-8"))
                                  if (state / "tasks.json").exists() else [])}
    new, flagged = [], []
    for tid, t in tasks.items():
        meta = _load(state / "reports" / f"{tid}.json")
        if not meta or not _after(meta.get("finished_at"), since):
            continue
        checked = meta.get("checked") or {"findings": []}
        verdicts = {str(v.get("id")): v for v in (_load(state / "reviews" / f"{tid}.json").get("checked") or {}).get("findings", [])}
        top = [f for f in checked["findings"] if f.get("verified")][:3]
        new.append({"id": tid, "title": display_title(t), "verified": checked.get("verified", 0),
                    "total": checked.get("total", 0), "top": [f.get("claim", "") for f in top]})
        for f in checked["findings"]:
            v = verdicts.get(str(f.get("id")))
            problems = sorted({e["problem"] for e in f.get("evidence", []) if e.get("problem")})
            if not f.get("verified"):
                flagged.append({"page": tid, "title": display_title(t), "id": f.get("id"), "claim": f.get("claim", ""),
                                "why": "quote not verified: " + ("; ".join(problems) or "no evidence")})
            if v and v.get("verdict") in ("wrong", "unclear"):
                flagged.append({"page": tid, "title": display_title(t), "id": f.get("id"), "claim": f.get("claim", ""),
                                "why": f"review: {v['verdict']}, {v.get('reason', '')}"})
    contradictions, rounds = [], []
    for pj in sorted((state / "planner").glob("round-*.json"), key=lambda p: int(p.stem.split("-")[1])):
        meta = _load(pj)
        if not _after(meta.get("finished_at"), since):
            continue
        rounds.append(meta.get("round"))
        for c in ((meta.get("checked") or {}).get("contradictions") or {}).get("findings", []):
            contradictions.append({**c, "round": meta.get("round")})
    queued = [t for t in tasks.values() if t["status"] == "queued"]
    entries = [e for e in ledger.read(cfg.ledger_path) if _after(e.get("time"), since)]
    return {"new": new, "flagged": flagged, "contradictions": contradictions, "rounds": rounds,
            "next": queued, "usage": ledger.totals(entries)}


def render(cfg: Config, d: dict, since: dt.datetime | None, now: dt.datetime) -> str:
    corpus_rel = __import__("os").path.relpath(cfg.sources_root, cfg.vault_dir / "digest")
    u = d["usage"]
    lines = [front_matter({"type": "digest", "project": cfg.name, "at": now.isoformat(timespec="minutes")}),
             f"# Morning digest, {now:%Y-%m-%d %H:%M}", "",
             (f"Since {since:%Y-%m-%d %H:%M}" if since else "Since the start of the run")
             + f": {len(d['new'])} new research pages, {len(d['rounds'])} planner rounds, {u['calls']} model calls, "
             f"{u['input_tokens']:,} input tokens.", "",
             "Nightshift writes knowledge only. You read what changed and decide what to act on.", "",
             "## What is new", ""]
    for n in d["new"]:
        lines.append(f"- {page_link(_cell(n['title']), f'research/{n['id']}.md', 'digest')}: {n['verified']} of {n['total']} findings with verified quotes.")
        lines += [f"  - {_cell(c)}" for c in n["top"]]
    if not d["new"]:
        lines.append("- nothing new")
    lines += ["", "## What contradicts what", ""]
    for c in d["contradictions"]:
        ev = ", ".join(_link(e.get("location", ""), corpus_rel, "digest") for e in c.get("evidence", []))
        mark = "" if c.get("verified") else " (flagged: a quote did not verify)"
        lines.append(f"- {_cell(c.get('claim'))} ({ev}; {page_link(f'planner round {c["round"]}', f'planner/round-{c["round"]}.md', 'digest')}){mark}")
    if not d["contradictions"]:
        lines.append("- none found")
    lines += ["", "## Flagged", "", "Claims the machine could not verify, or that the sceptical review judged wrong or unclear.", ""]
    for f in d["flagged"]:
        lines.append(f"- {page_link(_cell(f['title']), f'research/{f['page']}.md', 'digest')} {f['id']}: {_cell(f['claim'])}. *{_cell(f['why'])}*")
    if not d["flagged"]:
        lines.append("- nothing flagged")
    lines += ["", "## Next questions", ""]
    for t in d["next"]:
        lines.append(f"- **{_cell(display_title(t))}**: {_cell(t['question'])}" + (f" *Why: {_cell(t['why'])}*" if t.get("why") else ""))
    if not d["next"]:
        lines.append("- none queued; the next planner round will propose them")
    return "\n".join(lines) + "\n"


def write(cfg: Config, since: dt.datetime | None = None, now: dt.datetime | None = None,
          use_last: bool = True) -> tuple[str, Path]:
    now = now or dt.datetime.now(dt.timezone.utc).astimezone()
    marker = cfg.state_dir / "digest.json"
    if since is None and use_last:
        last = _load(marker).get("last_at")
        since = dt.datetime.fromisoformat(last) if last else None
    text = render(cfg, collect(cfg, since), since, now)
    rel = f"digest/{now:%Y-%m-%d-%H%M}.md"
    VaultWriter(cfg.vault_dir).write(rel, text)
    marker.parent.mkdir(parents=True, exist_ok=True)
    marker.write_text(json.dumps({"last_at": now.isoformat(timespec="seconds")}), encoding="utf-8")
    return text, cfg.vault_dir / rel
