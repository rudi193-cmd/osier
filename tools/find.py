#!/usr/bin/env python3
"""Ask the retrieval stack a question, with the judge's cut-off as a setting.

    python tools/find.py --idx INDEX_FOLDER [--judge loose|code|strict|strictest|N] QUESTION...

INDEX_FOLDER holds chunks.jsonl (what Willow's batch-ask `scan.py index`
writes). The stack is tools/lab.py's: BM25 and `potion-retrieval-32M` fused,
the top five read with the question by a cross-encoder, and only passages
scoring at least the cut-off served. The cut-off is the person's setting:

    loose      -7   questions that may be off-topic (public data: 109 of 120
                    answerable kept; the default)
    strict      1   a person's own notes, where near-misses on the same topic
                    are the danger (rat's questions: 12 of 15 answerable
                    kept, 7 of 37 unanswerable served, against 15 and 35)
    strictest   3   fewer still (11 of 15, 2 of 37)
    code        0   a code box (rat's 30 code questions: 5 of 8 answerable
                    served, 2 of 21 unanswerable, against 8 and 19 at loose)
    a number        the score itself

It is read from --judge, else the `judge` key of INDEX_FOLDER/find.json (or
--settings FILE), else `loose`. Each answer is one JSON line saying what was
served and, when nothing was, the best score it saw and the cut-off, so a
person can see how close it was. This only searches and reads; it never
writes the index.
"""

import argparse
import json
import sys
from pathlib import Path

PRESETS = {"loose": -7.0, "code": 0.0, "strict": 1.0, "strictest": 3.0}
DEFAULT = "loose"


def cut_of(value) -> float:
    """A preset's name or a number, as the cut-off; ValueError if neither."""
    if isinstance(value, bool):
        raise ValueError(f"not a cut-off: {value!r}")
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        if value in PRESETS:
            return PRESETS[value]
        try:
            return float(value)
        except ValueError:
            pass
    raise ValueError(
        f"not a cut-off: {value!r} (one of {', '.join(PRESETS)}, or a number)"
    )


def setting(flag, settings_file: Path) -> tuple[str, float]:
    """(how it was set, the cut-off): the flag, else the file's `judge`, else the default."""
    if flag is not None:
        return str(flag), cut_of(flag)
    try:
        doc = json.loads(settings_file.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        doc = {}
    if isinstance(doc, dict) and "judge" in doc:
        return str(doc["judge"]), cut_of(doc["judge"])
    return DEFAULT, PRESETS[DEFAULT]


def answer(corpus, lab, question: str, name: str, cut: float) -> dict:
    scored = lab.judge_scores(corpus, question)
    served = [
        {
            "where": f"{corpus.rows[i][0]}:{corpus.rows[i][1]}",
            "score": round(s, 2),
            "text": corpus.rows[i][2][:300],
        }
        for s, i in scored
        if s >= cut
    ]
    doc = {"question": question, "setting": name, "cut": cut}
    if served:
        doc.update(state="served", served=served)
    else:
        doc.update(state="nothing", best=round(scored[0][0], 2) if scored else None)
    return doc


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--idx", required=True, help="folder holding chunks.jsonl")
    ap.add_argument("--judge", help="loose, code, strict, strictest or a number")
    ap.add_argument("--settings", help="a JSON file with a `judge` key")
    ap.add_argument("question", nargs="+")
    a = ap.parse_args(argv)
    idx = Path(a.idx)
    try:
        name, cut = setting(
            a.judge, Path(a.settings) if a.settings else idx / "find.json"
        )
    except ValueError as e:
        print(f"refused: {e}", file=sys.stderr)
        return 2
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import lab

    rows = []
    for line in open(idx / "chunks.jsonl", encoding="utf-8"):
        c = json.loads(line)
        rows.append((c["path"], c["line"], c["text"], c["id"]))
    corpus = lab.Corpus(rows)
    for q in a.question:
        print(json.dumps(answer(corpus, lab, q, name, cut), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
