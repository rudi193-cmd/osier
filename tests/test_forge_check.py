"""forge_check reads a forge report the way the forge writes it."""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import forge_check  # noqa: E402

S = "adapters/stdlib/{}/README.md"


def test_a_report_is_read_step_fork_default_vetoed_close():
    doc = {"groups": [
        {"name": "steps", "rows": [{"where": S.format("hours"), "what": "hours"}]},
        {"name": "fork “spend”", "rows": [{"where": S.format("bank"), "what": "bank"},
                                          {"where": "none", "what": "none"}]},
        {"name": "fork “close”: nothing named", "rows": [
            {"where": S.format("rules"), "what": "rules: …; named, but not close: the search puts it nowhere near"},
            {"where": S.format("play-odds"), "what": "play-odds: …; close, not named"}]},
        {"name": "defaults: in every stack, not asked and not scored",
         "rows": [{"where": S.format("todo"), "what": "todo"}]},
        {"name": "ideas", "rows": [{"where": "adapters/planned.json", "what": "lore"}]},
    ]}  # fmt: skip
    assert forge_check.reached(doc) == {"hours": "step", "bank": "fork", "rules": "vetoed",
                                        "play-odds": "close", "todo": "default"}  # fmt: skip


def test_every_examples_question_names_cards_its_example_has():
    qs = json.loads((HERE / "examples" / "questions.json").read_text())["questions"]
    for biz, items in qs.items():
        ex = json.loads((HERE / "examples" / f"{biz}.json").read_text())
        work = json.loads((HERE / "base.json").read_text())
        have = (
            set(ex["base"]) | set(ex["allow"]) | set(work["base"]) | set(work["allow"])
        )
        for it in items:
            assert it["q"] and it["want"] and set(it["want"]) <= have, (biz, it)
