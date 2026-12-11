import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("render_numbers", Path(__file__).parents[1] / "scripts" / "render_numbers.py")
rn = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rn)


def totals(calls, inp):
    return {"calls": calls, "succeeded": calls - 3, "failed": 1, "input_tokens": inp, "output_tokens": 5_000_000, "cached_tokens": 0, "calls_over_1m": 3,
            "calls_over_3m": 1, "median_input_tokens": 200_000, "model_hours": 9.5, "max_input_tokens": 3_000_000,
            "citations_total": 1000, "citations_valid": 900, "list_price_usd": 12.34}


def test_blocks_come_from_the_json_and_markers_are_replaced(tmp_path):
    d = {"exported_at": "2026-12-14T05:00:00+01:00", "window": {"from": "2026-12-07T00:00:00+01:00", "to": "2026-12-14T05:00:00+01:00"},
         "window_totals": totals(100, 990_000_000), "totals": totals(120, 1_200_000_000), "days": []}
    b = rn.blocks(d)
    assert "| SubQ Savant requests answered | 97+ |" in b["team"] and "about 990M" in b["team"] and "90.0%" in b["team"]
    assert "| Since 2 December 2026 | 117 | 1 | 1,200,000,000 |" in b["ledger"]
    assert "| Since 7 December 2026 | 97 |" in b["ledger"]
    assert "990M input tokens from 7 December 2026 to 14 December 2026, 05:00 CET" in b["price"] and "about\nUSD 12" in b["price"]
    page = tmp_path / "p.md"
    page.write_text("x\n<!-- numbers:team -->\nold\n<!-- /numbers:team -->\ny\n")
    assert rn.render(page, {"team": "new", "price": "unused"}) == 1
    assert page.read_text() == "x\n<!-- numbers:team -->\nnew\n<!-- /numbers:team -->\ny\n"
