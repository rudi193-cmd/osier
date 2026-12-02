"""Ask the forge each business example's own questions (examples/questions.json)
and say which reach the add-on they should: as a step, as an option of a
fork on a word the question said, only as a "close" guess, or not at all.

    python forge_check.py [--willow DIR] [--json]

DIR is a Willow checkout with the forge (adapters/deps/forge) and forge-play
installed; the pinned copy by default. Writes nothing but a scratch box,
removed after. A card reached as a step, a fork's option or one of the forge's
defaults counts; "vetoed" (the words name it, the forge's search disagrees)
and "close" (the search's guess alone) don't. Exit 0 every question's card
reached; 42 some not; 2 refused.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUESTIONS = HERE / "examples" / "questions.json"
CARD = re.compile(r"adapters/(?:stdlib|deps)/([^/]+)/")
HOW = ("step", "fork", "default", "vetoed", "close", "missed")
REACHED = ("step", "fork", "default")


def reached(doc: dict) -> dict[str, str]:
    """{card: how} from one forge report: step, fork, default (in every
    stack), vetoed (named by the words, but the forge's search puts it
    nowhere near them, so it is only a close option), close."""
    got: dict[str, str] = {}
    rank = {h: i for i, h in enumerate(HOW)}
    for g in doc.get("groups", []):
        name = g["name"]
        if name == "ideas":
            continue
        for row in g["rows"]:
            if m := CARD.match(row["where"]):
                card = m.group(1)
                if name.startswith("defaults"):
                    how = "default"
                elif name == "steps":
                    how = "step"
                elif "close" not in name:
                    how = "fork"
                else:
                    how = "vetoed" if "named, but not close" in row["what"] else "close"
                if card not in got or rank[how] < rank[got[card]]:
                    got[card] = how
    return got


def ask(willow: Path, box: Path, question: str) -> dict:
    r = subprocess.run(
        [sys.executable, str(willow / "adapters/deps/forge/suggest.py"), "suggest",
         "--box", str(box), question, "--json"],
        capture_output=True, text=True, stdin=subprocess.DEVNULL,
    )  # fmt: skip
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        raise SystemExit(
            f"refused: the forge said nothing readable: {r.stderr.strip()[-300:]}"
        )


def main(argv: list[str]) -> int:
    as_json = "--json" in argv
    if "--willow" in argv:
        willow = Path(argv[argv.index("--willow") + 1]).resolve()
    else:
        import willow_pin

        willow = willow_pin.default_root()
    if not (willow / "adapters/deps/forge/suggest.py").is_file():
        print(f"refused: no forge in {willow}", file=sys.stderr)
        return 2
    qs = json.loads(QUESTIONS.read_text(encoding="utf-8"))["questions"]
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        (t / "files").mkdir()
        (t / "files" / "a.md").write_text("# notes\n")
        subprocess.run([sys.executable, str(willow / "kernel.py"), "init", "--box", str(t / "box"),
                        "--pile", str(t / "files"), "--key", str(t / "key")],
                       capture_output=True, check=True)  # fmt: skip
        for biz, items in qs.items():
            for it in items:
                got = reached(ask(willow, t / "box", it["q"]))
                hows = [got.get(w, "missed") for w in it["want"]]
                worst = max(hows, key=HOW.index)
                rows.append({"business": biz, "q": it["q"], "want": it["want"], "how": worst,
                             "reached": sorted(c for c, h in got.items() if h in REACHED)})  # fmt: skip
    counts = {h: sum(r["how"] == h for r in rows) for h in HOW}
    if as_json:
        print(json.dumps({"counts": counts, "rows": rows}, indent=1))
    else:
        for r in rows:
            if r["how"] not in REACHED:
                print(
                    f"{r['how']:6}  {r['business']:17} {'+'.join(r['want']):15} {r['q']}"
                )
        print(f"{len(rows)} questions: {counts['step']} a step, {counts['fork']} a fork's option, "
              f"{counts['default']} a default, {counts['vetoed']} named but vetoed by the search, "
              f"{counts['close']} only close, {counts['missed']} missed")  # fmt: skip
    return 0 if all(r["how"] in REACHED for r in rows) else 42


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
