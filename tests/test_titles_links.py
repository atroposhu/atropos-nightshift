import json

from nightshift.publish import build, display_title
from tests.test_engine import make


def test_a_title_that_is_only_the_id_is_replaced_by_the_question():
    t = {"id": "hard-deadlines-2025-2030", "title": "hard-deadlines-2025-2030",
         "question": "Which of our obligations start on which date between now and 2030, and which of those dates "
                     "is the earliest one we could miss without noticing?"}
    assert display_title(t) == "Which of our obligations start on which date between now and 2030?"
    t2 = {"id": "x", "title": "", "question": "Do we need a data protection officer for our shop and app if we only have twelve people working for us full time?"}
    assert display_title(t2).endswith("...") and len(display_title(t2)) <= 94
    t3 = {"id": "p", "title": "p", "question": "Which payment methods must our web shop accept and how - strong customer "
          "authentication, limits on surcharges - and who bears the loss?"}
    assert display_title(t3) == "Which payment methods must our web shop accept and how and who bears the loss?"
    t4 = {"id": "s", "title": "s", "question": "As a small developer that sells through an app store, what rights do we have?"}
    assert display_title(t4) == "What rights do we have?"
    assert display_title({"id": "a", "title": "Real title", "question": "q"}) == "Real title"


def test_planner_tasks_without_a_title_get_one_from_the_question(tmp_path):
    cfg, eng, t = make(tmp_path)
    accepted, _ = eng._accept_tasks([{"id": "abc-def", "question": "Which consumer rights apply to digital content we sell?",
                                     "sources": ["gamma.txt"]}], 1)
    assert accepted[0].title == "Which consumer rights apply to digital content we sell?"


def test_queued_tasks_are_listed_without_a_link_until_their_page_exists(tmp_path):
    cfg, eng, t = make(tmp_path)
    state = cfg.state_dir
    (state / "planner").mkdir(parents=True)
    queued = {"id": "later", "title": "Later", "question": "A question for tomorrow night?", "sources": ["gamma.txt"],
              "origin": "planner round 1", "status": "queued", "why": "gap"}
    (state / "tasks.json").write_text(json.dumps([queued]))
    (state / "planner" / "round-1.md").write_text("note")
    (state / "planner" / "round-1.json").write_text(json.dumps({"round": 1, "accepted": [queued], "checked": {},
                                                                "usage": {"input_tokens": 1}}))
    build(cfg)
    page = (cfg.vault_dir / "planner" / "round-1.md").read_text()
    assert "research/later.md" not in page
    assert "- Later (queued for the next run): gap" in page
