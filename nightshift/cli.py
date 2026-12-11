"""Command line: ``nightshift <command> --help``."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from . import config as config_mod
from . import ledger
from .budget import InflightBudget
from .citations import check_citations, check_findings, extract_json
from .client import ApiKey, HttpTransport, NightshiftError, SubQClient
from .corpus import estimate_tokens, load
from .engine import Engine
from .masking import Masker


def _engine(cfg, dry: bool = False) -> Engine:
    if dry:
        key = None
        client = SubQClient(_NoTransport(), cfg.model)
    else:
        key = ApiKey.from_env()
        client = SubQClient(HttpTransport(key, cfg.api_base), cfg.model, redact=key.redact)
    budget_dir = Path(os.environ.get("NIGHTSHIFT_BUDGET_DIR") or cfg.state_dir / "budget")
    budget = InflightBudget(budget_dir, cfg.max_inflight_tokens, max_requests=cfg.max_concurrent_requests)
    return Engine(cfg, client, budget, forbidden=key.secret_values() if key else [])


class _NoTransport:
    def stream(self, payload):
        raise NightshiftError("dry run: no model call is made")


def cmd_init(a) -> int:
    from .init import run
    return run(Path(a.folder), yes=a.yes, force=a.force)


def cmd_estimate(a) -> int:
    cfg = config_mod.load(a.config)
    eng = _engine(cfg, dry=True)
    c = eng.corpus
    total = estimate_tokens(c.render(), cfg.bytes_per_token)
    print(f"sources: {len(c.documents)} documents, {sum(len(d.lines) for d in c.documents):,} lines, ~{total:,} tokens")
    for t in cfg.topics:
        sub = eng.task_corpus(_topic_task(t))
        print(f"topic {t.id}: {len(sub.documents)} documents, ~{estimate_tokens(sub.render(), cfg.bytes_per_token):,} tokens")
    memory, full = eng.planner_memory()
    print(f"planner memory now: ~{estimate_tokens(memory.render(), cfg.bytes_per_token):,} tokens "
          f"({'full sources' if full else 'source inventory'} + {len(memory.documents) - (len(c.documents) if full else 1)} notes)")
    if c.skipped:
        print(f"skipped: {len(c.skipped)} files")
    return 0


def _topic_task(t):
    from .engine import Task
    return Task(t.id, t.title, t.question, t.sources)


def cmd_run(a) -> int:
    from .publish import build
    cfg = config_mod.load(a.config)
    if a.rounds:
        cfg.rounds = a.rounds
    eng = _engine(cfg)
    why = eng.run(publish=lambda: build(cfg))
    print(f"stopped: {why}")
    from .digest import write
    text, path = write(cfg)
    build(cfg)
    print(f"digest: {path}")
    return 0


def cmd_digest(a) -> int:
    import datetime as dt
    from .digest import write
    from .publish import build
    cfg = config_mod.load(a.config)
    since = dt.datetime.fromisoformat(a.since) if a.since else None
    text, path = write(cfg, since=since, use_last=not a.all)
    build(cfg)
    print(text)
    print(f"written to {path}")
    return 0


def cmd_publish(a) -> int:
    from .publish import build
    cfg = config_mod.load(a.config)
    w = build(cfg)
    print(f"knowledge base: {len(w.written)} pages written, {len(w.unchanged)} unchanged ({cfg.vault_dir})")
    return 0


def cmd_verify(a) -> int:
    corpus = load(Path(a.corpus), a.include or None)
    text = Path(a.answer).read_text(encoding="utf-8")
    cites = check_citations(text, corpus.line_counts())
    out = {"citations": {"total": cites["total"], "valid": cites["valid"], "broken": cites["broken"][:50]}}
    data = extract_json(text)
    if isinstance(data, dict):
        for key in ("findings", "contradictions", "gaps", "verdicts"):
            if isinstance(data.get(key), list):
                r = check_findings(data[key], corpus.lines())
                out[key] = {k: r[k] for k in ("total", "verified", "quotes_total", "quotes_verified")}
    print(json.dumps(out, indent=1))
    return 0


def cmd_ledger(a) -> int:
    entries = ledger.read(Path(a.ledger))
    s = ledger.summary(entries)
    if a.json:
        Path(a.json).write_text(json.dumps(s, indent=1) + "\n", encoding="utf-8")
    print(ledger.markdown_table(s["days"]))
    print(json.dumps(s["totals"], indent=1))
    return 0


def cmd_mask(a) -> int:
    """Scan files with the masker; prints counts per kind and file, never the values. Exit 1 on any hit."""
    hits = 0
    for name in a.files:
        m = Masker()
        try:
            m.text(Path(name).read_text(encoding="utf-8", errors="replace"))
        except (IsADirectoryError, FileNotFoundError):
            continue
        if m.counts:
            hits += m.total
            print(f"{name}: {json.dumps(m.counts, sort_keys=True)}")
    print(f"masker hits: {hits}")
    return 1 if hits else 0


def cmd_bench(a) -> int:
    from .bench import run as bench
    out = Path(a.out)
    if a.action == "prepare":
        meta = bench.prepare(Path(a.spec), Path(a.corpus), out, a.bytes_per_token)
        print(f"planted {len(meta['items'])} items; corpus ~{meta['corpus_tokens_estimate']:,} tokens; spec sha256 {meta['spec_sha256']}")
        for k, v in meta["items"].items():
            print(f"  {k} {v['bucket']:>5} {v['distance_tokens']:>9,} tokens  {v['a']['doc']}:{v['a']['line']}  {v['b']['doc']}:{v['b']['line']}")
        return 0
    if a.action == "score":
        r = bench.evaluate(out)
        print(json.dumps(r, indent=1))
        return 0
    cfg = config_mod.load(a.config)
    cfg.state_dir = out
    cfg.max_calls = a.max_calls
    meta = json.loads((out / "placement.json").read_text(encoding="utf-8"))
    corpus = load(out / "corpus", ["*.txt"])
    subjects = [v["subject"] for v in meta["items"].values()]
    contexts = bench.build_contexts(corpus, a.arms.split(","), a.window, a.c_calls, cfg.bytes_per_token, subjects)
    from .bench.arms import render
    for arm, ctxs in contexts.items():
        sizes = [estimate_tokens(render(c), cfg.bytes_per_token) for c in ctxs]
        print(f"arm {arm}: {len(ctxs)} calls, context tokens ~{min(sizes):,} to ~{max(sizes):,}")
    if a.dry_run:
        return 0
    eng = _engine(cfg)
    r = bench.run(eng, out, contexts, a.effort, a.parallel or cfg.parallel, corpus.line_counts())
    print(json.dumps(r, indent=1))
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="nightshift", description="Atropos Nightshift: a self-feeding research loop on SubQ Savant that grows a knowledge base about your company or project.")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("init", help="set up brief.md and nightshift.toml from five questions (no call)")
    s.add_argument("folder", nargs="?", default=".")
    s.add_argument("--yes", action="store_true", help="do not ask; write a template to edit")
    s.add_argument("--force", action="store_true", help="overwrite existing files")
    s.set_defaults(fn=cmd_init)

    s = sub.add_parser("estimate", help="token sizes of the sources, the topics and the planner memory (no call)")
    s.add_argument("-c", "--config", default="nightshift.toml")
    s.set_defaults(fn=cmd_estimate)

    s = sub.add_parser("run", help="run the loop (plan, research, check, remember) until a limit, then write the digest")
    s.add_argument("-c", "--config", default="nightshift.toml")
    s.add_argument("--rounds", type=int)
    s.set_defaults(fn=cmd_run)

    s = sub.add_parser("digest", help="the morning digest: what is new, contradicted, flagged, and the next questions (no call)")
    s.add_argument("-c", "--config", default="nightshift.toml")
    s.add_argument("--since", help="ISO time with offset; default: since the last digest")
    s.add_argument("--all", action="store_true", help="everything since the start of the run")
    s.set_defaults(fn=cmd_digest)

    s = sub.add_parser("publish", help="rebuild the knowledge base (Markdown) from the run state (no call)")
    s.add_argument("-c", "--config", default="nightshift.toml")
    s.set_defaults(fn=cmd_publish)

    s = sub.add_parser("verify", help="check the citations and quotes of any answer against a corpus (no call)")
    s.add_argument("answer")
    s.add_argument("--corpus", required=True)
    s.add_argument("--include", nargs="*")
    s.set_defaults(fn=cmd_verify)

    s = sub.add_parser("ledger", help="daily summary of a ledger.jsonl")
    s.add_argument("ledger")
    s.add_argument("--json", help="write the summary as JSON here")
    s.set_defaults(fn=cmd_ledger)

    s = sub.add_parser("mask", help="scan files for secrets and personal data (counts only)")
    s.add_argument("files", nargs="+")
    s.set_defaults(fn=cmd_mask)

    s = sub.add_parser("bench", help="the long-context benchmark: prepare | run | score")
    s.add_argument("action", choices=["prepare", "run", "score"])
    s.add_argument("--out", required=True, help="benchmark folder")
    s.add_argument("--spec", help="planted list (prepare)")
    s.add_argument("--corpus", help="clean corpus folder (prepare)")
    s.add_argument("--bytes-per-token", type=float, default=5.16)
    s.add_argument("-c", "--config", default="nightshift.toml")
    s.add_argument("--arms", default="A,B,C")
    s.add_argument("--window", type=int, default=128_000)
    s.add_argument("--c-calls", type=int, default=10)
    s.add_argument("--effort", default="high")
    s.add_argument("--max-calls", type=int, default=40)
    s.add_argument("--parallel", type=int, help="calls at once (default: limits.parallel)")
    s.add_argument("--dry-run", action="store_true")
    s.set_defaults(fn=cmd_bench)

    a = p.parse_args(argv)
    try:
        return a.fn(a)
    except NightshiftError as e:
        print(f"nightshift: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
