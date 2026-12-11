"""``nightshift bench``: prepare the planted corpus, run the arms, score them."""

from __future__ import annotations

import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .. import ledger, prompts
from ..citations import check_citations, extract_json
from ..client import NightshiftError
from ..corpus import Corpus, load
from ..engine import Engine, StopRun
from . import arms, plant, score


def prepare(spec_path: Path, corpus_dir: Path, out: Path, bytes_per_token: float) -> dict:
    items = plant.load_spec(spec_path)
    placed = plant.plant(corpus_dir, items, out / "corpus")
    corpus = load(out / "corpus", ["*.txt"])
    positions = _token_positions(corpus, bytes_per_token)
    rows = {}
    for item in items:
        p = placed[item["id"]]
        pa, pb = positions[(p["a"]["doc"], p["a"]["line"])], positions[(p["b"]["doc"], p["b"]["line"])]
        rows[item["id"]] = {**p, "bucket": item["bucket"], "subject": item["subject"], "distance_tokens": abs(pb - pa)}
    meta = {"spec_sha256": plant.fingerprint(spec_path), "bytes_per_token": bytes_per_token,
            "corpus_tokens_estimate": round(len(corpus.render().encode("utf-8")) / bytes_per_token),
            "documents": len(corpus.documents), "items": rows}
    (out / "placement.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    return meta


def _token_positions(corpus: Corpus, bpt: float) -> dict[tuple[str, int], int]:
    pos: dict[tuple[str, int], int] = {}
    offset = 0
    for d in corpus.documents:
        offset += len(f"=== {d.path} ===\n".encode("utf-8"))
        for n, line in enumerate(d.lines, 1):
            pos[(d.path, n)] = round(offset / bpt)
            offset += len(f"{n}| {line}\n".encode("utf-8"))
        offset += 1
    return pos


def build_contexts(corpus: Corpus, arms_wanted: list[str], window: int, c_calls: int, bpt: float,
                   subjects: list[str]) -> dict[str, list[list[arms.Fragment]]]:
    out = {}
    if "A" in arms_wanted:
        out["A"] = arms.arm_a(corpus)
    if "B" in arms_wanted:
        out["B"] = arms.arm_b(corpus, window, bpt)
    if "C" in arms_wanted:
        out["C"] = arms.arm_c(corpus, window, c_calls, bpt)
    if "O" in arms_wanted:
        out["O"] = arms.oracle_queries(corpus, subjects, window, bpt)
    return out


def run(engine: Engine, out: Path, contexts: dict[str, list[list[arms.Fragment]]], effort: str,
        parallel: int, line_counts: dict[str, int], log=print) -> dict:
    answers = out / "answers"
    answers.mkdir(parents=True, exist_ok=True)
    jobs = [(arm, n, ctx) for arm, ctxs in contexts.items() for n, ctx in enumerate(ctxs, 1)]
    question = arms.TASK.format(evidence_rules=prompts.EVIDENCE_RULES)

    def one(job):
        arm, n, ctx = job
        target = answers / f"{arm}-{n:02d}.md"
        if target.exists():
            return f"{arm}-{n:02d} already done"
        user = f"<corpus>\n{arms.render(ctx)}\n</corpus>\n\n{question}"
        try:
            done, entry = engine.call(f"bench-{arm}", f"{arm}-{n:02d}", user, effort)
        except NightshiftError as e:
            return f"{arm}-{n:02d} failed: {e}"
        entry["context_documents"] = len({f.path for f in ctx})
        c = check_citations(done.text, line_counts)
        entry["citations"] = {"total": c["total"], "valid": c["valid"], "broken": len(c["broken"])}
        ledger.append(engine.cfg.ledger_path, entry)
        target.write_text(done.text, encoding="utf-8")
        return f"{arm}-{n:02d} ok ({done.input_tokens:,} in, {done.total_s:.0f} s)"

    results = []
    order = sorted(jobs, key=lambda j: (j[0] != "A", j[0], j[1]))
    try:
        with ThreadPoolExecutor(max_workers=parallel) as pool:
            for r in pool.map(one, order):
                log(r)
                results.append(r)
    except StopRun as e:
        log(f"stopped: {e}")
    return {"jobs": len(jobs), "results": results}


def evaluate(out: Path) -> dict:
    # The quotes are checked against the prepared corpus. Without it every quote would count as unverified, and
    # the committed results would be overwritten with zeros, so stop with the fix instead.
    if not (out / "placement.json").is_file() or not any((out / "corpus").glob("*.txt")):
        raise NightshiftError(f"no prepared corpus in {out / 'corpus'}: run `nightshift bench prepare` first "
                              "(it rebuilds the corpus deterministically from the spec, no model call)")
    meta = json.loads((out / "placement.json").read_text(encoding="utf-8"))
    corpus = load(out / "corpus", ["*.txt"])
    lines = corpus.lines()
    placed = {k: {"a": v["a"], "b": v["b"]} for k, v in meta["items"].items()}
    buckets = {k: v["bucket"] for k, v in meta["items"].items()}
    per_arm: dict[str, list[dict]] = {}
    answered: dict[str, int] = {}
    for f in sorted((out / "answers").glob("*.md")):
        arm = f.stem.split("-")[0]
        data = extract_json(f.read_text(encoding="utf-8"))
        items = data.get("contradictions") if isinstance(data, dict) else None
        per_arm.setdefault(arm, []).extend(x for x in (items or []) if isinstance(x, dict))
        answered[arm] = answered.get(arm, 0) + 1
    result = {"spec_sha256": meta["spec_sha256"], "arms": {}}
    for arm, findings in sorted(per_arm.items()):
        result["arms"][arm] = {"calls_answered": answered[arm], **score.score(findings, placed, buckets, lines)}
    a = result["arms"].get("A", {}).get("found", 0)
    others = [result["arms"][x]["found"] for x in ("B", "C") if x in result["arms"]]
    result["gate"] = {"rule": "A must find at least twice as many as B and as C",
                      "passed": bool(others) and all(a >= 2 * o and a > 0 for o in others)}
    (out / "results.json").write_text(json.dumps(result, indent=1), encoding="utf-8")
    return result
