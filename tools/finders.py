"""Which of Willow's search cards finds the planted answer, and which say nothing when they should.

    python tools/finders.py --willow CHECKOUT --demos DIR [--finder NAME ...]
        [--key KEY] [--top 5] [--by-demo] [--detail]

DIR holds Willow's persona demos (hollis, bernadette, corwin, teodora, odile),
each with its generated `life/` folder (`python make_life.py` in the demo).
finders_key.json (or `--key`: tools/beir_demo.py makes one from public data) says, for each persona question, the plain-text files the
demo's PLANTED.md names as its evidence, and holds questions nothing in a
persona's files answers (Willow's demo/blackout controls).

A finder is a card name. Its command comes from its card's usage line, never
from a list here; it is asked `--from LIFE --top N QUESTION...` and must print
one JSON line with `served`, each passage with a `where` of `path:line`.
`NAME/RUNG` keeps only what `NAME` served by that rung, so `pile-rungs/words`
is the kernel's own word match as pile-rungs reports it. `A>B` asks B only
when A served nothing: `pile-rungs/words>pile-rank` is the kernel first, and
the folder's BM25 only where the kernel has nothing.

`lab:NAME` is one of tools/lab.py's methods, asked of the demo's passages as
Willow's batch-ask card indexes them (run by its command, into a scratch
folder): `pile-rungs/words>lab:agree10(fts5,potion32)` is the kernel first,
and where it serves nothing, only the passages that SQLite's BM25 and the
Model2Vec `potion-base-32M` vectors both put in their top ten (docs/RETRIEVAL.md,
the best gate so far). That needs numpy, scipy and model2vec, and the model
fetched once by the person; the cards alone need none of them.

Per finder it prints, over the questions with evidence: how often a planted
file is the first passage (hit@1) or in the first N (hit@N), and how often it
served nothing; and over the controls, how many it served anything for. A
finder that fills the top five for every question is no use as an answer,
only as a place to look. Nothing here is written to any box.
"""

import argparse
import atexit
import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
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


class Lab:
    """A tools/lab.py method asked of a demo's passages. The passages are the
    ones batch-ask's card indexes (its own command, into a scratch folder), so
    they are the kernel's own, not a reading of the folder made here."""

    def __init__(self, willow, method):
        sys.path.insert(0, str(HERE))
        import lab

        if method not in lab.METHODS:
            raise SystemExit(f"lab:{method}: not a method of tools/lab.py")
        self.lab, self.method, self.scan = lab, method, command(willow, "batch-ask")
        self.scratch = Path(tempfile.mkdtemp(prefix="finders-"))
        atexit.register(shutil.rmtree, self.scratch, ignore_errors=True)
        self.corpora, self.lock = {}, threading.Lock()

    def __call__(self, life, top, question):
        with self.lock:
            c = self.corpora.get(life)
            if c is None:
                to = self.scratch / life.parent.name
                subprocess.run(
                    [sys.executable, str(self.scan), "index", "--from", str(life)]
                    + ["--to", str(to)],
                    capture_output=True, check=True,
                )  # fmt: skip
                c = self.corpora[life] = self.lab.Corpus(
                    self.lab.load(self.scratch, life.parent.name)
                )
            got = self.lab.METHODS[self.method](c, question)[:top]
            return [c.rows[i][0] for i in got]


def step(willow, part):
    """One step of a finder: a function (life, top, question) -> files served."""
    if part.startswith("lab:"):
        return Lab(willow, part[4:])
    name, _, rung = part.partition("/")
    script = command(willow, name)
    return lambda life, top, question: ask(script, life, top, question, rung or None)[0]


def chain(steps, life, top, question):
    """The first step that serves anything: `A>B` asks B only when A served nothing."""
    for one in steps:
        files = one(life, top, question)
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
    steps = [step(willow, part) for part in finder.split(">")]
    jobs = []
    for demo, rows in key["demos"].items():
        life = Path(demos) / demo / "life"
        if not life.is_dir():
            continue
        for r in rows:
            if r["files"]:
                jobs.append((demo, life, r["question"], set(r["files"])))
        for q in key.get("controls_by_demo", {}).get(demo, key["controls"]):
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
        "--finder",
        action="append",
        help="a card name, NAME/RUNG, lab:NAME, or steps joined by >; repeatable",
    )
    ap.add_argument(
        "--vectors", help="a spaCy model folder, for lab methods that read its vectors"
    )
    ap.add_argument(
        "--key", default=str(KEY), help="another answer key (beir_demo.py's)"
    )
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--by-demo", action="store_true")
    ap.add_argument(
        "--detail", action="store_true", help="one line a question, by finder"
    )
    a = ap.parse_args(argv)
    finders = a.finder
    if not finders:
        finders = ["pile-rungs/words", "pile-rank", "pile-rungs/words>pile-rank"]
        try:
            import model2vec  # noqa: F401
            import scipy  # noqa: F401

            finders.append("pile-rungs/words>lab:agree10(fts5,potion32)")
            finders.append("lab:rrf(fts5,potion-ret)")
            finders.append("lab:fusegate20")
            finders.append("lab:judge-7")
            finders.append("lab:judge1")
            finders.append("pile-rungs/words>lab:judge-7")
            finders.append("pile-rungs/words>lab:fusegate20")
        except ImportError:
            print("(numpy, scipy and model2vec not all here: no lab gate)\n")
    if a.vectors:
        sys.path.insert(0, str(HERE))
        import lab

        lab.VECTORS["path"] = a.vectors
    key = json.loads(Path(a.key).read_text(encoding="utf-8"))
    print(
        f"{'finder':44} {'demo':11} {'n':>3} {'hit@1':>6} {'hit@' + str(a.top):>6} "
        f"{'nothing':>8}   controls served"
    )
    details = {}
    for f in finders:
        res = run(a.willow, a.demos, f, a.top, key, a.by_demo)
        details[f] = res.pop("detail")
        for demo, s in res.items():
            print(
                f"{f:44} {demo:11} {s['n']:>3} {s['hit1']:>6} {s['hitN']:>6} "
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
