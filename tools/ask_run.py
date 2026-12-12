#!/usr/bin/env python3
"""Run the retrieval stack on a file of questions, one folder's index.

    python tools/ask_run.py --idx INDEX_FOLDER --questions FILE.md [...] --out OUT.jsonl

INDEX_FOLDER holds chunks.jsonl (what Willow's batch-ask `scan.py index`
writes). Questions are the `- fair-merge -- --box {box} "QUESTION"` lines of
tools/ask-questions/*.md. For each question the line written to OUT is the
passages (path, line, 200 characters) that three finders serve: BM25 (fts5),
`fusegate20` and `judge-7`, plus the fused top five each with the cross-encoder's score
(`judged`, whatever the cut-off), and the milliseconds each took. Nothing is judged here:
hit or miss is for a person to read. Needs what tools/lab.py needs.
"""

import argparse
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lab  # noqa: E402

LINE = re.compile(r'^- fair-merge -- --box \{box\} "(.*)"\s*$')


def questions(files):
    for f in files:
        group = ""
        for line in Path(f).read_text(encoding="utf-8").splitlines():
            if line.startswith("## "):
                group = line[3:].strip()
            m = LINE.match(line)
            if m:
                yield Path(f).name, group, m.group(1)


def shown(c, ids):
    return [
        {"path": c.rows[i][0], "line": c.rows[i][1], "text": c.rows[i][2][:200]}
        for i in ids
    ]


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--idx", required=True, help="folder holding chunks.jsonl")
    ap.add_argument("--questions", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=0, help="only the first N questions")
    a = ap.parse_args(argv)
    rows = []
    for line in open(Path(a.idx) / "chunks.jsonl", encoding="utf-8"):
        c = json.loads(line)
        rows.append((c["path"], c["line"], c["text"], c["id"]))
    corpus = lab.Corpus(rows)
    t0 = time.time()
    lab.METHODS["judge-7"](corpus, "warm up question")  # encodes the passages
    print(f"{len(rows)} passages ready in {time.time() - t0:.1f} s", flush=True)
    with open(a.out, "w", encoding="utf-8") as out:
        for n, (src, group, q) in enumerate(questions(a.questions), 1):
            if a.limit and n > a.limit:
                break
            rec = {"file": src, "group": group, "question": q}
            for name in ("fts5", "fusegate20", "judge-7"):
                t = time.time()
                rec[name] = shown(corpus, lab.METHODS[name](corpus, q)[:5])
                rec[name + "_ms"] = round((time.time() - t) * 1000)
            rec["judged"] = [
                dict(score=round(s, 2), **shown(corpus, [i])[0])
                for s, i in lab.judge_scores(corpus, q)
            ]
            out.write(json.dumps(rec) + "\n")
            out.flush()
            if n % 20 == 0:
                print(n, "questions", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
