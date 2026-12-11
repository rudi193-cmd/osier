"""Which of Willow's search cards finds the planted answer, and which say nothing when they should.

    python tools/finders.py --willow CHECKOUT --demos DIR [--finder NAME ...]
        [--top 5] [--by-demo] [--detail]

DIR holds Willow's persona demos (hollis, bernadette, corwin, teodora, odile),
each with its generated `life/` folder (`python make_life.py` in the demo).
finders_key.json says, for each persona question, the plain-text files the
demo's PLANTED.md names as its evidence, and holds questions nothing in a
persona's files answers (Willow's demo/blackout controls).

A finder is a card name. Its command comes from its card's usage line, never
from a list here; it is asked `--from LIFE --top N QUESTION...` and must print
one JSON line with `served`, each passage with a `where` of `path:line`.
`NAME/RUNG` keeps only what `NAME` served by that rung, so `pile-rungs/words`
is the kernel's own word match as pile-rungs reports it. `A>B` asks B only
when A served nothing: `pile-rungs/words>pile-rank` is the kernel first, and
the folder's BM25 only where the kernel has nothing.

Per finder it prints, over the questions with evidence: how often a planted
file is the first passage (hit@1) or in the first N (hit@N), and how often it
served nothing; and over the controls, how many it served anything for. A
finder that fills the top five for every question is no use as an answer,
only as a place to look. Nothing here is written to any box.
"""

import argparse
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = HERE / "finders_key.json"


def command(willow, name):
    """The script a card's usage line runs, found in the card itself."""
    for root in ("adapters/stdlib", "adapters/deps"):
        card = Path(willow) / root / name / "README.md"
        if card.is_file():
            m = re.search(
                r"python (adapters/\S+\.py)", card.read_text(encoding="utf-8")
            )
            if m:
                return Path(willow) / m.group(1)
            raise SystemExit(
                f"{name}: its card has no `python adapters/….py` usage line"
            )
    raise SystemExit(f"{name}: no card in {willow}")


def parse(line):
    """(served files in order, state) from a finder's one JSON line."""
    try:
        d = json.loads(line)
    except ValueError:
        return [], "unreadable", None
    files = []
    for s in d.get("served") or []:
        f = str(s.get("where", "")).rsplit(":", 1)[0]
        if f:
            files.append(f)
    return files, d.get("state"), d.get("rung")


def ask(script, life, top, question, rung=None):
    try:
        p = subprocess.run(
            [sys.executable, str(script), "--from", str(life), "--top", str(top)]
            + question.split(),
            capture_output=True,
            text=True,
            timeout=300,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return [], "timeout"
    files, state, got = parse(
        p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ""
    )
    if rung and got != rung:
        return [], "empty"
    return files, state


def chain(steps, life, top, question):
    """The first step that serves anything: `A>B` asks B only when A served nothing."""
    for script, rung in steps:
        files = ask(script, life, top, question, rung)[0]
        if files:
            return files
    return []


def score(rows, top):
    """rows: (files served, planted files or None) -> counts."""
    n = h1 = hn = none = 0
    cn = cserved = 0
    for served, planted in rows:
        if planted is None:
            cn += 1
            cserved += bool(served)
            continue
        n += 1
        none += not served
        h1 += bool(served) and served[0] in planted
        hn += any(f in planted for f in served[:top])
    return {
        "n": n,
        "hit1": h1,
        "hitN": hn,
        "nothing": none,
        "controls": cn,
        "controls_served": cserved,
    }


def run(willow, demos, finder, top, key, by_demo):
    steps = []
    for part in finder.split(">"):
        name, _, rung = part.partition("/")
        steps.append((command(willow, name), rung or None))
    jobs = []
    for demo, rows in key["demos"].items():
        life = Path(demos) / demo / "life"
        if not life.is_dir():
            continue
        for r in rows:
            if r["files"]:
                jobs.append((demo, life, r["question"], set(r["files"])))
        for q in key["controls"]:
            jobs.append((demo, life, q, None))
    with ThreadPoolExecutor(max_workers=4) as pool:
        done = list(pool.map(lambda j: chain(steps, j[1], top, j[2]), jobs))
    out = {"ALL": score([(d, j[3]) for d, j in zip(done, jobs)], top)}
    out["detail"] = [(j[0], j[2], j[3] is None, d, j[3]) for d, j in zip(done, jobs)]
    if by_demo:
        for demo in key["demos"]:
            part = [(d, j[3]) for d, j in zip(done, jobs) if j[0] == demo]
            if part:
                out[demo] = score(part, top)
    return out


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--willow", required=True, help="a Willow checkout")
    ap.add_argument(
        "--demos", required=True, help="a folder of the persona demos, life/ made"
    )
    ap.add_argument(
        "--finder", action="append", help="a card name, or NAME/RUNG; repeatable"
    )
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--by-demo", action="store_true")
    ap.add_argument(
        "--detail", action="store_true", help="one line a question, by finder"
    )
    a = ap.parse_args(argv)
    finders = a.finder or ["pile-rungs/words", "pile-rank", "pile-rungs"]
    key = json.loads(KEY.read_text(encoding="utf-8"))
    print(
        f"{'finder':20} {'demo':11} {'n':>3} {'hit@1':>6} {'hit@' + str(a.top):>6} "
        f"{'nothing':>8}   controls served"
    )
    details = {}
    for f in finders:
        res = run(a.willow, a.demos, f, a.top, key, a.by_demo)
        details[f] = res.pop("detail")
        for demo, s in res.items():
            print(
                f"{f:20} {demo:11} {s['n']:>3} {s['hit1']:>6} {s['hitN']:>6} "
                f"{s['nothing']:>8}   {s['controls_served']} of {s['controls']}"
            )
    if a.detail:
        print()
        for i, (demo, q, control, _, planted) in enumerate(details[finders[0]]):
            cells = []
            for f in finders:
                served = details[f][i][3]
                if control:
                    cells.append("served" if served else "-")
                else:
                    r = next(
                        (k + 1 for k, w in enumerate(served[: a.top]) if w in planted),
                        0,
                    )
                    cells.append(str(r) if r else ("none" if not served else "miss"))
            kind = "control" if control else "answer "
            print(f"{demo:11} {kind} {' '.join(f'{c:>7}' for c in cells)}  {q}")
        print(
            "columns:",
            ", ".join(finders),
            "(a number is the rank of the first planted file)",
        )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
