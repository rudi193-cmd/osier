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


def test_a_chain_asks_the_next_step_only_when_the_one_before_served_nothing():
    seen = []

    def step(name, files):
        def one(life, top, question):
            seen.append(name)
            return files

        return one

    got = finders.chain(
        [step("a", []), step("b", ["f"]), step("c", ["g"])], "L", 5, "q"
    )
    assert got == ["f"] and seen == ["a", "b"]


def test_a_lab_step_is_a_method_of_lab_and_a_wrong_name_is_refused(tmp_path):
    pytest.importorskip("scipy")
    with pytest.raises(SystemExit):
        finders.Lab(tmp_path, "no-such-method")


def test_a_step_reads_a_card_and_keeps_only_the_rung_asked(tmp_path, monkeypatch):
    card = tmp_path / "adapters" / "stdlib" / "x"
    card.mkdir(parents=True)
    (card / "README.md").write_text("    python adapters/stdlib/x/x.py --from F Q\n")
    seen = []

    def fake(script, life, top, question, rung=None):
        seen.append((script.name, rung, top))
        return ["f"], "populated"

    monkeypatch.setattr(finders, "ask", fake)
    got = finders.step(tmp_path, "x/words")("L", 5, "q")
    assert got == ["f"] and seen == [("x.py", "words", 5)]


def test_ask_run_reads_question_lines_and_groups(tmp_path):
    import sys

    sys.path.insert(0, str(ROOT / "tools"))
    import ask_run

    f = tmp_path / "q.md"
    f.write_text(
        '## g\n# Want: x\n- fair-merge -- --box {box} "one?"\nnot a line\n'
        '- fair-merge -- --box {box} "two"\n',
        encoding="utf-8",
    )
    assert list(ask_run.questions([f])) == [("q.md", "g", "one?"), ("q.md", "g", "two")]
