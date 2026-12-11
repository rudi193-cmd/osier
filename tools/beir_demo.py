"""Public data in the shape of the persona demos: folders to search, questions with their answers, and questions with none.

    python tools/beir_demo.py --to DIR [--sets scifact,nfcorpus,fiqa]
        [--queries 40] [--distractors 1500] [--controls 20] [--seed 0]

Fetches three BEIR sets from Hugging Face (BeIR/NAME, BeIR/NAME-qrels; each
page tags them CC-BY-SA-4.0, the sources' own terms are not traced here, so the
data is made into DIR and never into this repository) and makes, for each:

    DIR/NAME/life/docs/ID.txt    one file a document: title, a blank line, text

and DIR/key.json, in the shape tools/finders.py reads: for each set a sample of
its test questions, each with the files judged relevant (the top grade only), and
`controls_by_demo`: questions taken from the other sets, which this folder can't
answer. The folder holds every relevant file of the sampled questions and
`--distractors` others picked at random, so it is a pile of a few thousand
passages, as the persona demos are, not the whole corpus. The same `--seed`
makes the same folders.

Needs huggingface_hub and pyarrow (huggingface.co is allowed only in the
`osier` cloud environment; nothing else here reaches the network).
"""

import argparse
import csv
import json
import random
import sys
from pathlib import Path

#: BEIR's own sets: the top grade of its relevance judgments counts
SETS = ("scifact", "nfcorpus", "fiqa")


def fetch(name):
    """(documents {id: (title, text)}, questions {id: text}, judgments {qid: {doc: grade}})."""
    import pyarrow.parquet as pq
    from huggingface_hub import hf_hub_download

    def get(repo, f):
        return hf_hub_download(repo, f, repo_type="dataset")

    docs = {
        r["_id"]: (r["title"], r["text"])
        for r in pq.read_table(
            get(f"BeIR/{name}", "corpus/corpus-00000-of-00001.parquet")
        ).to_pylist()
    }
    qs = {
        r["_id"]: r["text"]
        for r in pq.read_table(
            get(f"BeIR/{name}", "queries/queries-00000-of-00001.parquet")
        ).to_pylist()
    }
    rel = {}
    with open(get(f"BeIR/{name}-qrels", "test.tsv"), encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if int(row["score"]) > 0:
                rel.setdefault(row["query-id"], {})[row["corpus-id"]] = int(
                    row["score"]
                )
    return docs, qs, rel


def sample(docs, qs, rel, n, distractors, rng):
    """n questions that have judged answers, and the folder they are asked of."""
    ids = sorted(q for q in rel if q in qs and any(d in docs for d in rel[q]))
    picked = rng.sample(ids, min(n, len(ids)))
    top = {}
    for q in picked:
        best = max(g for d, g in rel[q].items() if d in docs)
        top[q] = {d for d, g in rel[q].items() if d in docs and g == best}
    keep = set().union(*top.values())
    rest = sorted(set(docs) - keep)
    keep |= set(rng.sample(rest, min(distractors, len(rest))))
    return picked, top, keep


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--to", required=True, help="where to make the folders and key")
    ap.add_argument("--sets", default=",".join(SETS))
    ap.add_argument("--queries", type=int, default=40)
    ap.add_argument("--distractors", type=int, default=1500)
    ap.add_argument("--controls", type=int, default=20)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args(argv)
    names = a.sets.split(",")
    rng = random.Random(a.seed)
    to = Path(a.to)
    key = {
        "about": "Questions of BEIR sets (Hugging Face BeIR/NAME) with the files judged relevant, "
        "and for each folder questions from the other sets, which it can't answer. "
        "Made by tools/beir_demo.py.",
        "demos": {},
        "controls": [],
        "controls_by_demo": {},
    }
    pool = {}
    for name in names:
        docs, qs, rel = fetch(name)
        picked, top, keep = sample(docs, qs, rel, a.queries, a.distractors, rng)
        life = to / name / "life" / "docs"
        life.mkdir(parents=True, exist_ok=True)
        for d in sorted(keep):
            title, text = docs[d]
            (life / f"{d}.txt").write_text(f"{title}\n\n{text}\n", encoding="utf-8")
        key["demos"][name] = [
            {
                "need": f"q{q}",
                "question": qs[q],
                "files": sorted(f"docs/{d}.txt" for d in top[q]),
            }
            for q in picked
        ]
        pool[name] = [qs[q] for q in sorted(qs)]
        print(f"{name}: {len(keep)} files, {len(picked)} questions", file=sys.stderr)
    for name in names:
        others = [q for o in names if o != name for q in pool[o]]
        key["controls_by_demo"][name] = rng.sample(others, min(a.controls, len(others)))
    (to / "key.json").write_text(
        json.dumps(key, indent=1, ensure_ascii=False), encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
