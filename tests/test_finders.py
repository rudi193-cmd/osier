"""tools/finders.py: a card's command is read from the card, and the scoring counts as it says."""

import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("finders", ROOT / "tools" / "finders.py")
finders = importlib.util.module_from_spec(spec)
spec.loader.exec_module(finders)


def test_command_comes_from_the_card(tmp_path):
    card = tmp_path / "adapters" / "stdlib" / "x-rank"
    card.mkdir(parents=True)
    (card / "README.md").write_text(
        "# x\n\n    python adapters/stdlib/x-rank/x_rank.py --from F Q\n"
    )
    assert (
        finders.command(tmp_path, "x-rank")
        == tmp_path / "adapters/stdlib/x-rank/x_rank.py"
    )
    with pytest.raises(SystemExit):
        finders.command(tmp_path, "no-such-card")


def test_parse_takes_files_state_and_rung():
    line = json.dumps(
        {
            "state": "populated",
            "rung": "words",
            "served": [{"where": "a/b.txt:3"}, {"where": "c.eml:9"}],
        }
    )
    assert finders.parse(line) == (["a/b.txt", "c.eml"], "populated", "words")
    assert finders.parse("not json") == ([], "unreadable", None)


def test_score_counts_hits_nothing_and_controls():
    rows = [
        (["a", "b"], {"a"}),  # first
        (["x", "b"], {"b"}),  # second: in the top N only
        ([], {"a"}),  # said nothing
        (["x"], None),  # a control that was served
        ([], None),  # a control that wasn't
    ]
    s = finders.score(rows, 5)
    assert (s["n"], s["hit1"], s["hitN"], s["nothing"]) == (3, 1, 2, 1)
    assert (s["controls"], s["controls_served"]) == (2, 1)


def test_key_has_questions_with_files_and_controls():
    key = json.loads(finders.KEY.read_text(encoding="utf-8"))
    assert key["controls"]
    rows = [r for rows in key["demos"].values() for r in rows]
    assert rows and all({"need", "question", "files"} <= set(r) for r in rows)


def test_a_chain_asks_the_next_step_only_when_the_one_before_served_nothing(
    monkeypatch,
):
    seen = []

    def fake(script, life, top, question, rung=None):
        seen.append(script)
        return (["f"] if script == "b" else []), "x"

    monkeypatch.setattr(finders, "ask", fake)
    assert finders.chain([("a", None), ("b", None), ("c", None)], "L", 5, "q") == ["f"]
    assert seen == ["a", "b"]
