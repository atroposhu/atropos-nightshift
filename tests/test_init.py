import datetime as dt

from nightshift.config import load
from nightshift.init import run


def test_interactive_init_writes_a_loadable_config(tmp_path):
    answers = iter([
        'Example Bakery Ltd, a 12-person "artisan" bakery in Lyon',
        "Which food labelling rules apply to us?", "What changes for our VAT?", "",
        "Do we need a data protection officer?", "",
        "docs", "6", "30",
    ])
    now = dt.datetime(2026, 12, 12, 22, 0, tzinfo=dt.timezone(dt.timedelta(hours=1)))
    assert run(tmp_path, ask=lambda prompt: next(answers), now=now) == 0
    brief = (tmp_path / "brief.md").read_text()
    assert "Example Bakery Ltd" in brief and "- Do we need a data protection officer?" in brief
    cfg = load(tmp_path / "nightshift.toml")
    assert cfg.brief.startswith("# Example Bakery Ltd")
    assert [t.title for t in cfg.topics] == ["Which food labelling rules apply to us?", "What changes for our VAT?"]
    assert cfg.max_calls == 30 and cfg.stop_at == now + dt.timedelta(hours=6)
    assert cfg.sources_root == (tmp_path / "docs").resolve()
    assert cfg.name.startswith('Example Bakery Ltd, a 12-person "artisan"')


def test_yes_writes_a_template_and_never_overwrites(tmp_path, capsys):
    assert run(tmp_path, yes=True) == 0
    assert load(tmp_path / "nightshift.toml").topics
    assert run(tmp_path, yes=True) == 1
    assert "not overwriting" in capsys.readouterr().out


def test_init_creates_the_sources_folder(tmp_path):
    assert run(tmp_path, yes=True) == 0
    assert (tmp_path / "sources").is_dir()
