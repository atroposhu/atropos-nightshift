import datetime as dt
import io
import json

import pytest

from nightshift import ledger
from nightshift.budget import InflightBudget
from nightshift.client import ApiKey, HttpTransport, NightshiftError, SubQClient, TransientError
from nightshift.engine import StopRun
from tests.test_engine import make

USER = "<corpus>\n=== a.txt ===\n1| hi\n</corpus>"


class FakeResponse:
    """An HTTP response whose body breaks off with `error` after the given lines."""

    def __init__(self, lines, error=None):
        self.lines, self.error = lines, error

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def __iter__(self):
        for line in self.lines:
            yield line
        if self.error:
            raise self.error


def chunk(text):
    return ("data: " + json.dumps({"choices": [{"delta": {"content": text}}]}) + "\n").encode()


USAGE = ("data: " + json.dumps({"choices": [], "usage": {"prompt_tokens": 10, "completion_tokens": 5}}) + "\n").encode()


def transport(monkeypatch, responses):
    seq = iter(responses)
    monkeypatch.setattr("urllib.request.urlopen", lambda req, timeout: next(seq))
    return HttpTransport(ApiKey("k-test-value"), "https://example.invalid/v1")


def test_a_reset_while_reading_is_transient(monkeypatch):
    t = transport(monkeypatch, [FakeResponse([chunk("par")], ConnectionResetError("reset by peer"))])
    with pytest.raises(TransientError, match="stream broke off"):
        SubQClient(t).complete("s", "u")


def test_garbage_in_the_stream_is_an_error_not_a_traceback(monkeypatch):
    t = transport(monkeypatch, [FakeResponse([b"data: {not json\n"])])
    with pytest.raises(NightshiftError, match="unreadable stream data"):
        SubQClient(t).complete("s", "u")


def test_a_broken_stream_is_retried_and_logged(monkeypatch, tmp_path):
    cfg, eng, _ = make(tmp_path)
    eng.client = SubQClient(transport(monkeypatch, [
        FakeResponse([chunk("par")], TimeoutError("read timed out")),
        FakeResponse([chunk("whole answer"), USAGE, b"data: [DONE]\n"]),
    ]))
    eng.retry_pauses, eng.sleep = (0,), lambda s: None
    done, entry = eng.call("research", "x", USER, "low")
    assert done.text == "whole answer" and eng.calls_made == 2 and entry["attempt"] == 2
    assert [e["error"] for e in ledger.read(cfg.ledger_path)] == ["stream broke off: read timed out"]


def test_no_sleep_when_the_cap_is_spent(tmp_path):
    cfg, eng, t = make(tmp_path, max_calls=1)
    t.failures = [TransientError("HTTP 503")]
    slept = []
    eng.retry_pauses, eng.sleep = (600,), slept.append
    with pytest.raises(StopRun, match="max_calls"):
        eng.call("research", "x", USER, "low")
    assert slept == [] and len(t.payloads) == 1


def test_no_sleep_past_the_deadline(tmp_path):
    now = dt.datetime(2026, 12, 14, 5, 58, tzinfo=dt.timezone(dt.timedelta(hours=1)))
    cfg, eng, t = make(tmp_path, stop_at=now + dt.timedelta(minutes=2))
    eng.now = lambda: now
    t.failures = [TransientError("HTTP 503")]
    slept = []
    eng.retry_pauses, eng.sleep = (600,), slept.append
    with pytest.raises(StopRun, match="back-off"):
        eng.call("research", "x", USER, "low")
    assert slept == [] and len(t.payloads) == 1


def test_a_budget_timeout_is_not_a_call(tmp_path):
    cfg, eng, t = make(tmp_path)
    eng.budget = InflightBudget(tmp_path / "b2", limit=10, poll=0.01, max_wait=0.05)
    with eng.budget.reserve(9):
        with pytest.raises(NightshiftError, match="did not fit"):
            eng.call("research", "x", USER, "low")
    assert t.payloads == [] and eng.calls_made == 0
    lines = ledger.read(cfg.ledger_path)
    assert len(lines) == 1 and lines[0]["sent"] is False
    assert ledger.totals(lines)["calls"] == 0 and ledger.daily(lines) == []
