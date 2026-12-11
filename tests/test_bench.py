import json

from nightshift.bench import arms, plant
from nightshift.bench.run import build_contexts, evaluate, prepare
from nightshift.corpus import load


def corpus(tmp_path):
    src = tmp_path / "corpus"
    src.mkdir()
    for i in range(6):
        lines = [f"Document {i} line {n} about topic {n % 7} with some words register scheme" for n in range(1, 120)]
        (src / f"d{i}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return src


def spec(tmp_path):
    items = [
        {"id": "P01", "bucket": "near", "subject": "widget register seat",
         "a": {"doc": "d0.txt", "anchor": "Document 0 line 30 about topic 2 with some words register scheme", "text": "The widget register sits in Oslo."},
         "b": {"doc": "d1.txt", "anchor": "Document 1 line 5 about topic 5 with some words register scheme", "text": "The widget register is seated in Rome."}},
        {"id": "P02", "bucket": "far", "subject": "gadget fee",
         "a": {"doc": "d0.txt", "anchor": "Document 0 line 9 about topic 2 with some words register scheme", "text": "The gadget fee is EUR 5."},
         "b": {"doc": "d5.txt", "anchor": "Document 5 line 100 about topic 2 with some words register scheme", "text": "The gadget fee is EUR 50."}},
    ]
    p = tmp_path / "planted.json"
    p.write_text(json.dumps({"items": items}), encoding="utf-8")
    return p


def test_plant_positions_and_fingerprint(tmp_path):
    src, sp = corpus(tmp_path), spec(tmp_path)
    meta = prepare(sp, src, tmp_path / "bench", 4.0)
    assert meta["spec_sha256"] == plant.fingerprint(sp)
    lines = load(tmp_path / "bench" / "corpus").lines()
    for item in meta["items"].values():
        for h, text in (("a", None), ("b", None)):
            doc, line = item[h]["doc"], item[h]["line"]
            assert lines[doc][line - 1].startswith("The ")
    assert lines["d0.txt"][9] == "The gadget fee is EUR 5."
    assert lines["d0.txt"][31] == "The widget register sits in Oslo."
    assert meta["items"]["P02"]["distance_tokens"] > meta["items"]["P01"]["distance_tokens"]


def test_arms_and_scoring(tmp_path):
    src, sp = corpus(tmp_path), spec(tmp_path)
    out = tmp_path / "bench"
    meta = prepare(sp, src, out, 4.0)
    c = load(out / "corpus")
    ctx = build_contexts(c, ["A", "B", "C", "O"], window=3000, c_calls=2, bpt=4.0, subjects=["widget register", "gadget fee"])
    assert len(ctx["A"]) == 1 and len(ctx["B"]) > 3 and len(ctx["C"]) == 2
    # B windows keep original line numbers and cover every line exactly once
    covered = sum(len(f.lines) for w in ctx["B"] for f in w)
    assert covered == sum(len(v) for v in c.lines().values())
    assert all(arms.render(w).count("===") >= 2 for w in ctx["B"])
    items = meta["items"]
    (out / "answers").mkdir()
    good = {"contradictions": [
        {"subject": "widget", "evidence": [{"location": f"{items['P01']['a']['doc']}:{items['P01']['a']['line']}", "quote": "The widget register sits in Oslo."},
                                           {"location": f"{items['P01']['b']['doc']}:{items['P01']['b']['line']}", "quote": "The widget register is seated in Rome."}]},
        {"subject": "gadget", "evidence": [{"location": f"d0.txt:{items['P02']['a']['line']}", "quote": "The gadget fee is EUR 5."},
                                           {"location": f"d5.txt:{items['P02']['b']['line']}", "quote": "The gadget fee is EUR 50."}]}]}
    half = {"contradictions": [{"subject": "gadget", "evidence": [{"location": f"d0.txt:{items['P02']['a']['line']}", "quote": "The gadget fee is EUR 5."},
                                                                  {"location": "d3.txt:4", "quote": "something else entirely"}]},
                               {"subject": "noise", "evidence": [{"location": "d4.txt:1", "quote": "nothing"}]}]}
    (out / "answers" / "A-01.md").write_text("```json\n" + json.dumps(good) + "\n```", encoding="utf-8")
    (out / "answers" / "B-01.md").write_text("```json\n" + json.dumps(half) + "\n```", encoding="utf-8")
    (out / "answers" / "C-01.md").write_text("no json", encoding="utf-8")
    r = evaluate(out)
    assert r["arms"]["A"]["found"] == 2 and r["arms"]["A"]["quotes_verified"] == 4
    assert r["arms"]["B"]["found"] == 0 and r["arms"]["B"]["half_only_ids"] == ["P02"]
    assert r["arms"]["B"]["unmatched_reports"] == 1
    assert r["arms"]["C"]["reported"] == 0
    assert r["gate"]["passed"] is True


def test_score_refuses_without_the_prepared_corpus(tmp_path):
    import pytest
    from nightshift.client import NightshiftError
    out = tmp_path / "run"
    prepare(spec(tmp_path), corpus(tmp_path), out, 4.0)
    (out / "answers").mkdir(exist_ok=True)
    (out / "results.json").write_text('{"kept": true}', encoding="utf-8")
    for f in (out / "corpus").glob("*.txt"):
        f.unlink()
    with pytest.raises(NightshiftError, match="bench prepare"):
        evaluate(out)
    assert json.loads((out / "results.json").read_text(encoding="utf-8")) == {"kept": True}
