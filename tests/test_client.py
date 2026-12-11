import pytest

from nightshift.client import ApiKey, NightshiftError, SubQClient, TransientError, with_retries
from tests.fakes import FakeTransport


def test_key_never_shows(monkeypatch):
    monkeypatch.setenv("SUBQ_API_KEY", "abc123secret")
    k = ApiKey.from_env()
    assert "abc123secret" not in repr(k) and "abc123secret" not in str(k)
    assert k.header() == "Bearer abc123secret"
    assert k.redact("error abc123secret") == "error [KEY]"
    with pytest.raises(TypeError):
        import pickle
        pickle.dumps(k)


def test_missing_key(monkeypatch):
    monkeypatch.delenv("SUBQ_API_KEY", raising=False)
    with pytest.raises(NightshiftError):
        ApiKey.from_env()


def test_complete_collects_stream_and_usage():
    t = FakeTransport(lambda user: "hello world")
    c = SubQClient(t).complete("sys", "x" * 400, "high", 1000)
    assert c.text == "hello world" and c.input_tokens == 100 and c.output_tokens == 200
    assert t.payloads[0]["max_tokens"] == 1000 and t.payloads[0]["reasoning_effort"] == "high"
    assert c.first_token_s is not None


def test_retry_on_transient_then_success():
    t = FakeTransport(lambda user: "ok", failures=[TransientError("HTTP 429"), TransientError("HTTP 503")])
    c = SubQClient(t)
    slept = []
    r = with_retries(lambda: c.complete("s", "u"), pauses=(1, 2, 3), sleep=slept.append)
    assert r.text == "ok" and slept == [1, 2]


def test_retry_gives_up():
    t = FakeTransport(lambda user: "ok", failures=[TransientError("x")] * 5)
    c = SubQClient(t)
    with pytest.raises(TransientError):
        with_retries(lambda: c.complete("s", "u"), pauses=(0, 0), sleep=lambda s: None)


def test_empty_answer_is_transient():
    c = SubQClient(FakeTransport(lambda user: "  "))
    with pytest.raises(TransientError):
        c.complete("s", "u")
