from nightshift import ledger
from nightshift.vault import VaultWriter

EM = chr(0x2014)


def test_daily_summary(tmp_path):
    p = tmp_path / "ledger.jsonl"
    ledger.append(p, {"time": "2026-12-12T01:00:00+01:00", "input_tokens": 2_500_000, "output_tokens": 9000, "total_s": 600,
                      "citations": {"total": 10, "valid": 9}})
    ledger.append(p, {"time": "2026-12-12T02:00:00+01:00", "input_tokens": 100_000, "output_tokens": 1000, "total_s": 60})
    ledger.append(p, {"time": "2026-12-13T02:00:00+01:00", "error": "HTTP 429"})
    s = ledger.summary(ledger.read(p))
    assert s["totals"]["calls"] == 3 and s["totals"]["failed"] == 1 and s["totals"]["calls_over_1m"] == 1
    assert s["totals"]["citations_valid"] == 9
    assert [d["day"] for d in s["days"]] == ["2026-12-12", "2026-12-13"]
    assert "| 2026-12-12 | 2 |" in ledger.markdown_table(s["days"])


def test_vault_writes_only_changes_and_removes_em_dash(tmp_path):
    w = VaultWriter(tmp_path)
    assert w.write("A/page.md", "one " + EM + " two") is True
    assert (tmp_path / "A" / "page.md").read_text() == "one - two\n"
    assert w.write("A/page.md", "one " + EM + " two") is False
    (tmp_path / "A" / "keep.md").write_text("mine")
    w.write("A/page.md", "changed")
    assert (tmp_path / "A" / "keep.md").read_text() == "mine"
