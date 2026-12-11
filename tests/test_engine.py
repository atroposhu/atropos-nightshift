import datetime as dt
import json
import re

from nightshift import ledger
from nightshift.budget import InflightBudget
from nightshift.client import SubQClient
from nightshift.config import Config, Topic, load
from nightshift.engine import Engine
from nightshift.publish import build
from tests.fakes import FakeTransport, json_block

DOCS = {
    "alpha.txt": ["Alpha Act", "Article 1", "Invoices shall be kept for ten years by every trader.", "Article 2", "Other text."],
    "beta.txt": ["Beta Act", "Article 9", "Invoices shall be kept for five years by small traders.", "End."],
    "gamma.txt": ["Gamma Act", "Article 3", "Consumers may withdraw within fourteen days of delivery."],
}


def responder(user: str) -> str:
    if "You are the planner" in user:
        assert "=== reports/" in user and "=== alpha.txt ===" in user
        return json_block({
            "contradictions": [{"claim": "retention differs", "evidence": [
                {"location": "alpha.txt:3", "quote": "Invoices shall be kept for ten years"},
                {"location": "beta.txt:3", "quote": "Invoices shall be kept for five years"}]}],
            "gaps": [{"claim": "withdrawal not covered", "evidence": [
                {"location": "gamma.txt:3", "quote": "Consumers may withdraw within fourteen days"}]}],
            "next_tasks": [
                {"id": "Withdrawal Rules", "title": "Withdrawal", "question": "What does the corpus say about the consumer right of withdrawal?",
                 "sources": ["gamma.txt"], "why": "gap"},
                {"id": "bad", "title": "x", "question": "too short", "sources": ["gamma.txt"]},
                {"id": "no-sources", "title": "x", "question": "A long enough question about nothing in particular here.", "sources": ["missing.txt"]},
            ]})
    if "sceptical reviewer" in user:
        return json_block({"verdicts": [{"id": "F1", "verdict": "holds", "reason": "ok", "evidence": [
            {"location": "alpha.txt:3", "quote": "kept for ten years by every trader"}]}], "missed": []})
    path = re.findall(r"=== (\S+) ===", user)[0]
    return "Report citing alpha.txt:3 and nowhere.txt:1.\n\n" + json_block({"findings": [
        {"id": "F1", "claim": "retention", "severity": "high",
         "evidence": [{"location": f"{path}:1", "quote": "this quote is not in the corpus"}]},
        {"id": "F2", "claim": "retention", "severity": "high",
         "evidence": [{"location": "alpha.txt:3", "quote": "Invoices shall be kept for ten years"}]}]})


def make(tmp_path, **kw):
    src = tmp_path / "corpus"
    src.mkdir()
    for name, lines in DOCS.items():
        (src / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    cfg = Config(base=tmp_path, name="Test", sources_root=src, include=["*.txt"], state_dir=tmp_path / "state",
                 vault_dir=tmp_path / "vault", rounds=2, parallel=2, bytes_per_token=4.0,
                 topics=[Topic("retention", "Retention", "How long must invoices be kept?", ["alpha.txt", "beta.txt"]),
                         Topic("all", "Everything", "Summarise the corpus.", [])], **kw)
    t = FakeTransport(responder)
    eng = Engine(cfg, SubQClient(t), InflightBudget(tmp_path / "b", 10_000_000), log=lambda s: None, retry_pauses=())
    return cfg, eng, t


def test_full_loop(tmp_path):
    cfg, eng, t = make(tmp_path)
    why = eng.run(publish=lambda: build(cfg))
    assert why == "2 rounds done"
    tasks = {x.id: x for x in eng.tasks()}
    assert set(tasks) == {"retention", "all", "withdrawal-rules"}
    assert all(x.status == "done" for x in tasks.values())
    # the last round still plans; its tasks wait for the next run (the fake planner repeats an id, so none here)
    assert (cfg.state_dir / "planner" / "round-2.json").exists()
    assert tasks["withdrawal-rules"].sources == ["gamma.txt"]
    roles = [e["role"] for e in ledger.read(cfg.ledger_path)]
    assert sorted(roles) == ["planner", "planner", "research", "research", "research", "skeptic", "skeptic", "skeptic"]
    plan = json.loads((cfg.state_dir / "planner" / "round-1.json").read_text())
    assert plan["full_sources_in_memory"] is True
    assert plan["checked"]["contradictions"]["verified"] == 1
    assert {r["reason"] for r in plan["rejected"]} == {"question too short or too long", "no valid source document"}
    report = json.loads((cfg.state_dir / "reports" / "retention.json").read_text())
    assert report["checked"]["verified"] == 1
    assert report["citations"]["total"] == 3 and report["citations"]["valid"] == 2
    # the research call for "retention" only saw its two sources
    retention_payload = next(p for p in t.payloads if "How long must invoices" in p["messages"][1]["content"])
    assert "=== gamma.txt ===" not in retention_payload["messages"][1]["content"]
    page = (cfg.vault_dir / "research" / "retention.md").read_text()
    assert chr(0x2014) not in page and "Quotes verified: 1 of 2." in page and "holds" in page
    assert (cfg.vault_dir / "planner" / "round-1.md").exists()
    assert (cfg.vault_dir / "index.md").exists()
    again = build(cfg)
    assert again.written == []


def test_stop_at_blocks_new_calls(tmp_path):
    past = dt.datetime(2020, 1, 1, tzinfo=dt.timezone.utc)
    cfg, eng, t = make(tmp_path, stop_at=past)
    assert "stop_at" in eng.run()
    assert t.payloads == []


def test_max_calls(tmp_path):
    cfg, eng, t = make(tmp_path, max_calls=3)
    assert "max_calls" in eng.run()
    assert len(t.payloads) == 3


def test_masking_applies_before_sending(tmp_path):
    cfg, eng, t = make(tmp_path)
    (cfg.sources_root / "alpha.txt").write_text("Contact jane.doe@company.eu\nInvoices shall be kept.\n", encoding="utf-8")
    eng.run()
    assert all("jane.doe@company.eu" not in p["messages"][1]["content"] for p in t.payloads)


def test_config_file(tmp_path):
    (tmp_path / "nightshift.toml").write_text("""
[project]
name = "X"
[model]
effort = "max"
[limits]
stop_at = "2026-12-14T06:00:00+01:00"
max_calls = 7
[sources]
root = "docs"
[[topic]]
id = "t1"
question = "Why?"
""", encoding="utf-8")
    cfg = load(tmp_path / "nightshift.toml")
    assert cfg.effort == "max" and cfg.max_calls == 7 and cfg.sources_root == (tmp_path / "docs").resolve()
    assert cfg.stop_at.utcoffset() == dt.timedelta(hours=1)
    assert cfg.topics[0].title == "t1"


def test_brief_goes_into_every_call_after_the_corpus(tmp_path):
    cfg, eng, t = make(tmp_path)
    cfg.brief = "# Example Bakery Ltd\nA 12-person bakery that sells online."
    eng.run()
    for p in t.payloads:
        user = p["messages"][1]["content"]
        assert "<brief>\n# Example Bakery Ltd" in user
        assert user.index("</corpus>") < user.index("<brief>")


def test_digest_reports_new_contradictions_flags_and_next(tmp_path):
    from nightshift.digest import write
    cfg, eng, t = make(tmp_path, max_calls=5)
    eng.run(publish=lambda: build(cfg))
    text, path = write(cfg)
    assert path.exists() and path.parent.name == "digest"
    assert "Since the start of the run: " in text
    assert "## What is new" in text and "[Retention](../research/retention.md)" in text
    assert "retention differs" in text                       # the planner's contradiction
    assert "quote not verified" in text                      # F1 in every report has a bad quote
    assert "## Next questions" in text and "Withdrawal" in text   # queued, not yet researched
    again, _ = write(cfg)
    assert "- nothing new" in again                          # since the last digest
    index = (cfg.vault_dir / "index.md").read_text()
    build(cfg)
    assert "digest/" in (cfg.vault_dir / "index.md").read_text()
    assert "[[" not in index


def test_budget_is_not_held_during_back_off(tmp_path):
    from nightshift.client import TransientError
    cfg, eng, t = make(tmp_path)
    t.failures = [TransientError("HTTP 429")]
    seen = []
    eng.retry_pauses = (0,)
    eng.sleep = lambda s: seen.append(eng.budget.in_flight())
    eng.call("research", "x", "<corpus>\n=== a.txt ===\n1| hi\n</corpus>", "low")
    assert seen == [0]


def test_every_attempt_counts_against_max_calls_and_goes_in_the_ledger(tmp_path):
    from nightshift.client import TransientError
    from nightshift.engine import StopRun
    import pytest
    cfg, eng, t = make(tmp_path, max_calls=1)
    t.failures = [TransientError("empty answer")] * 4
    eng.retry_pauses = (0, 0, 0, 0)
    eng.sleep = lambda s: None
    with pytest.raises(StopRun):
        eng.call("research", "x", "<corpus>\n=== a.txt ===\n1| hi\n</corpus>", "low")
    assert len(t.payloads) == 1 and eng.calls_made == 1
    lines = ledger.read(cfg.ledger_path)
    assert len(lines) == 1 and "empty answer" in lines[0]["error"]


def test_retries_spend_the_cap_and_failed_attempts_are_logged(tmp_path):
    from nightshift.client import TransientError
    cfg, eng, t = make(tmp_path, max_calls=3)
    t.failures = [TransientError("HTTP 429"), TransientError("HTTP 503")]
    eng.retry_pauses = (0, 0, 0)
    eng.sleep = lambda s: None
    done, entry = eng.call("research", "x", "<corpus>\n=== a.txt ===\n1| hi\n</corpus>", "low")
    assert len(t.payloads) == 3 and eng.calls_made == 3
    errors = [e["error"] for e in ledger.read(cfg.ledger_path)]
    assert errors == ["HTTP 429", "HTTP 503"]          # the successful attempt is written by the caller
    assert entry["attempt"] == 3 and entry["error"] is None


def test_stop_at_is_checked_again_after_waiting_for_the_budget(tmp_path):
    import contextlib
    import pytest
    from nightshift.engine import StopRun
    start = dt.datetime(2026, 12, 14, 5, 59, tzinfo=dt.timezone.utc)
    cfg, eng, t = make(tmp_path, stop_at=start + dt.timedelta(minutes=1))
    clock = {"now": start}
    eng.now = lambda: clock["now"]

    @contextlib.contextmanager
    def busy_budget(tokens):
        clock["now"] = start + dt.timedelta(minutes=30)   # the shared budget stayed full past stop_at
        yield

    eng.budget.reserve = busy_budget
    with pytest.raises(StopRun):
        eng.call("research", "x", "<corpus>\n=== a.txt ===\n1| hi\n</corpus>", "low")
    assert t.payloads == [] and eng.calls_made == 0
