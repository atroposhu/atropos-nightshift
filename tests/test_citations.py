from nightshift.citations import check_citations, check_findings, extract_json, verify_evidence

LINES = {"law/gdpr.txt": ["Article 33", "The controller shall notify the breach within 72 hours.", "x", "y"],
         "nis2.txt": ["Entities shall report without undue delay."]}
COUNTS = {k: len(v) for k, v in LINES.items()}


def test_citations_exist_or_not():
    r = check_citations("See law/gdpr.txt:2, gdpr.txt:1-2, nis2.txt:9 and missing.txt:1.", COUNTS)
    assert r["total"] == 4 and r["valid"] == 2
    problems = {b["cite"]: b["problem"] for b in r["broken"]}
    assert "no such line" in problems["nis2.txt:9"]
    assert problems["missing.txt:1"] == "no such document"


def test_quote_must_be_near_the_location():
    ok = {"location": "law/gdpr.txt:2", "quote": "notify the breach within 72 hours"}
    assert verify_evidence(ok, LINES) is None
    assert "not found" in verify_evidence({"location": "law/gdpr.txt:2", "quote": "within 96 hours of notice"}, LINES)
    assert verify_evidence({"location": "gdpr", "quote": "notify the breach"}, LINES) == "location is not path:line"
    assert verify_evidence({"location": "nis2.txt:1", "quote": "Entities shall ... undue delay"}, LINES) is None


def test_findings_are_verified_only_when_all_evidence_holds():
    r = check_findings([
        {"id": "F1", "evidence": [{"location": "gdpr.txt:2", "quote": "notify the breach within"}]},
        {"id": "F2", "evidence": [{"location": "gdpr.txt:2", "quote": "notify the breach within"},
                                  {"location": "nis2.txt:1", "quote": "a quote that is not there"}]},
        {"id": "F3", "evidence": []},
    ], LINES)
    assert [f["verified"] for f in r["findings"]] == [True, False, False]
    assert r["quotes_total"] == 3 and r["quotes_verified"] == 2


def test_extract_json_takes_the_last_block():
    text = "```json\n{\"a\": 1}\n```\nmore\n```json\n{\"b\": 2}\n```"
    assert extract_json(text) == {"b": 2}
    assert extract_json("no json here") is None
