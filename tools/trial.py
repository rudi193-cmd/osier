"""Ask a trial's frozen questions of a box, and score them by its own rule.

    python tools/trial.py BOX QUESTIONS.json

QUESTIONS.json is a trial's (trials/NAME/questions.json): `present`
questions, each with the `files` its right passage may come from and a
`mark` its text holds, and `absent` ones the files can't answer. Each is
asked through runtime.py ask, which writes its bite to BOX's record, as
any question does. Prints a line a question and the totals; the `tools`
lines are run and judged by hand. Exit 0 when every question was asked.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]


def ask(box: str, q: str) -> tuple[str, list[dict]]:
    got = subprocess.run([sys.executable, str(HERE / "runtime.py"), "ask", "--box", box, q],
                         capture_output=True, text=True)  # fmt: skip
    d = json.loads(got.stdout)
    return d["state"], d.get("served") or []


def right(s: dict, files: list[str], mark: str) -> bool:
    return any(f.lower() in s["where"].lower() for f in files) and (
        mark.lower() in s["text"].lower()
    )


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__.strip().splitlines()[2].strip(), file=sys.stderr)
        return 2
    box, frozen = argv[0], json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    first = served = 0
    print("PRESENT: right passage first / served at all")
    for p in frozen["present"]:
        st, sv = ask(box, p["q"])
        hits = [right(s, p["files"], p["mark"]) for s in sv]
        first += bool(hits and hits[0])
        served += any(hits)
        said = "first" if hits and hits[0] else "served" if any(hits) else "miss"
        top = sv[0]["where"] if sv else "-"
        print(f"  {said:6} {st:9} {p['q'][:52]:52} {top}")
    noisy = 0
    print("ABSENT: should serve nothing")
    for q in frozen["absent"]:
        st, sv = ask(box, q)
        noisy += bool(sv)
        lacks = sv[0].get("lacks", "") if sv else ""
        print(f"  {len(sv)} served {st:9} {q[:52]:52} lacks {lacks}")
    n, m = len(frozen["present"]), len(frozen["absent"])
    print(f"present: {first} of {n} first, {served} of {n} served")
    print(f"absent: {noisy} of {m} served something")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
