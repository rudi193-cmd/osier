"""A place to try retrieval ideas on the persona demos' passages, side by side.

    python tools/lab.py --idx DIR [--methods a,b,c] [--k 200]

DIR holds a `batch-ask` index for each demo (`scan.py index --from
DEMO/life --to DIR/DEMO`). Each method gets the demo's passages and a
question and returns its top passages; the key is tools/finders_key.json, as
in finders.py. A method that always serves something (a cosine) is shown
beside ones that can say nothing. This is for playing: what holds up moves to
a card or into Willow, see docs/RETRIEVAL.md.

Needs numpy and scipy (and `symspellpy` for the typo methods). Reads only.
"""

import argparse
import json
import math
import re
import sqlite3
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import svds

HERE = Path(__file__).resolve().parent
KEY = HERE / "finders_key.json"
STOP = set(
    "the a an of to in on is are was were do does did i me my we our you your it "
    "its and or for with at by from as that this what when who how where which "
    "about get any much many have has had be not am so if".split()
)


def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def stem(w):
    for e in ("ing", "ed", "es", "s"):
        if w.endswith(e) and len(w) - len(e) >= 3:
            return w[: -len(e)]
    return w


def terms(text, grams=False):
    out = [stem(w) for w in words(text) if w not in STOP]
    if grams:
        for w in list(out):
            if len(w) >= 5:
                out += ["#" + w[i : i + 3] for i in range(len(w) - 2)]
    return out


def load(idx, demo):
    rows = []
    for line in open(Path(idx) / demo / "chunks.jsonl", encoding="utf-8"):
        c = json.loads(line)
        rows.append((c["path"], c["line"], c["text"], c["id"]))
    return rows


class Corpus:
    def __init__(self, rows):
        self.rows = rows
        self.cache = {}


# ── methods: each is (corpus, question) -> [row index], best first ──────────


def fts5(corpus, question, top=10, tokenizer="porter unicode61"):
    db = corpus.cache.get(("fts", tokenizer))
    if db is None:
        db = sqlite3.connect(
            ":memory:", check_same_thread=False
        )  # finders.py asks under a lock
        db.execute(f"create virtual table t using fts5(x, tokenize='{tokenizer}')")
        db.executemany(
            "insert into t(rowid, x) values (?, ?)",
            [(i + 1, r[2]) for i, r in enumerate(corpus.rows)],
        )
        corpus.cache[("fts", tokenizer)] = db
    q = " OR ".join(w for w in words(question) if w not in STOP)
    if not q:
        return []
    try:
        cur = db.execute(
            "select rowid from t where t match ? order by bm25(t) limit ?", (q, top)
        )
    except sqlite3.OperationalError:
        return []
    return [r[0] - 1 for r in cur]


def lsa_build(corpus, k, grams):
    key = ("lsa", k, grams)
    if key in corpus.cache:
        return corpus.cache[key]
    docs = [terms(r[2], grams) for r in corpus.rows]
    df = Counter(t for d in docs for t in set(d))
    vocab = {t: i for i, t in enumerate(sorted(df))}
    n = len(docs)
    idf = np.array([math.log(n / df[t]) + 1 for t in sorted(df)])
    ri, ci, vals = [], [], []
    for i, d in enumerate(docs):
        for t, c in Counter(d).items():
            ri.append(i)
            ci.append(vocab[t])
            vals.append((1 + math.log(c)) * idf[vocab[t]])
    x = sparse.csr_matrix((vals, (ri, ci)), shape=(n, len(vocab)))
    norms = np.sqrt(x.multiply(x).sum(axis=1)).A1
    norms[norms == 0] = 1
    x = sparse.diags(1 / norms) @ x
    kk = max(2, min(k, min(x.shape) - 1))
    u, s, vt = svds(x, k=kk, v0=np.ones(min(x.shape)))
    order = np.argsort(-s)
    u, s, vt = u[:, order], s[order], vt[order]
    docvec = u * s
    dn = np.linalg.norm(docvec, axis=1)
    dn[dn == 0] = 1
    docvec = docvec / dn[:, None]
    corpus.cache[key] = (vocab, idf, vt, docvec)
    return corpus.cache[key]


def lsa(corpus, question, top=10, k=200, grams=False):
    vocab, idf, vt, docvec = lsa_build(corpus, k, grams)
    q = Counter(t for t in terms(question, grams) if t in vocab)
    if not q:
        return []
    v = np.zeros(len(vocab))
    for t, c in q.items():
        v[vocab[t]] = (1 + math.log(c)) * idf[vocab[t]]
    v = vt @ (v / np.linalg.norm(v))
    nv = np.linalg.norm(v)
    if nv == 0:
        return []
    sims = docvec @ (v / nv)
    return list(np.argsort(-sims)[:top])


def prf(corpus, question, top=10, docs=3, add=4):
    """BM25, then the question widened with the commonest rare terms of its best passages."""
    first = fts5(corpus, question, top=docs)
    if not first:
        return []
    df = corpus.cache.get("df")
    if df is None:
        df = Counter(t for r in corpus.rows for t in set(terms(r[2])))
        corpus.cache["df"] = df
    have = set(terms(question))
    score = Counter()
    for i in first:
        for t in set(terms(corpus.rows[i][2])):
            if t not in have and len(t) > 2:
                score[t] += math.log(len(corpus.rows) / df[t])
    extra = [t for t, _ in score.most_common(add)]
    return fts5(corpus, question + " " + " ".join(extra), top=top)


def zfuse(corpus, question, wl=0.5, k=200):
    """Score-level fusion: BM25 rank positions and cosines, each scaled to 0..1."""
    a = fts5(corpus, question, top=50)
    vocab, idf, vt, docvec = lsa_build(corpus, k, False)
    b = lsa(corpus, question, top=50, k=k)
    sc = {}
    for lst, w in ((a, 1 - wl), (b, wl)):
        for rank, i in enumerate(lst):
            sc[i] = sc.get(i, 0) + w * (1 - rank / 50)
    return sorted(sc, key=lambda i: -sc[i])


VECTORS = {"path": None, "vocab": None}


def wordvec(w):
    """A word's vector from a spaCy model's vocab (CC0 vectors), or None."""
    if VECTORS["vocab"] is None:
        import spacy

        nlp = spacy.load(
            VECTORS["path"],
            exclude=[
                "tok2vec",
                "tagger",
                "parser",
                "senter",
                "ner",
                "attribute_ruler",
                "lemmatizer",
            ],
        )
        VECTORS["vocab"] = nlp.vocab
    v = VECTORS["vocab"]
    return v[w].vector if v.has_vector(w) and v[w].vector.any() else None


def static_build(corpus):
    if "static" in corpus.cache:
        return corpus.cache["static"]
    docs = [[w for w in words(r[2]) if w not in STOP] for r in corpus.rows]
    df = Counter(w for d in docs for w in set(d))
    n = len(docs)
    mat = np.zeros((n, 300), dtype=np.float32)
    for i, d in enumerate(docs):
        for w, c in Counter(d).items():
            v = wordvec(w)
            if v is not None:
                mat[i] += v * (math.log(n / df[w]) + 1) * (1 + math.log(c))
    norm = np.linalg.norm(mat, axis=1)
    norm[norm == 0] = 1
    corpus.cache["static"] = (mat / norm[:, None], df, n)
    return corpus.cache["static"]


def static(corpus, question, top=10):
    mat, df, n = static_build(corpus)
    q = np.zeros(300, dtype=np.float32)
    for w in words(question):
        if w in STOP:
            continue
        v = wordvec(w)
        if v is not None:
            q += v * (math.log(n / df[w]) + 1 if w in df else 1.0)
    nq = np.linalg.norm(q)
    if nq == 0:
        return []
    return list(np.argsort(-(mat @ (q / nq)))[:top])


MODELS = {}


def embedder(name):
    """(encode passages, encode a question) for a model: 'm2v:ID' or 'fe:ID'."""
    if name in MODELS:
        return MODELS[name]
    kind, _, mid = name.partition(":")
    if kind == "m2v":
        from model2vec import StaticModel

        m = StaticModel.from_pretrained(mid)
        pair = (lambda t: m.encode(t), lambda t: m.encode([t])[0])
    else:
        from fastembed import TextEmbedding

        m = TextEmbedding(mid)
        pair = (
            lambda t: np.array(list(m.passage_embed(t))),
            lambda t: np.array(list(m.query_embed([t])))[0],
        )
    MODELS[name] = pair
    return pair


def dense(corpus, question, model, top=10):
    key = ("dense", model)
    enc, encq = embedder(model)
    if key not in corpus.cache:
        mat = np.asarray(enc([r[2] for r in corpus.rows]), dtype=np.float32)
        nrm = np.linalg.norm(mat, axis=1)
        nrm[nrm == 0] = 1
        corpus.cache[key] = mat / nrm[:, None]
    q = np.asarray(encq(question), dtype=np.float32)
    nq = np.linalg.norm(q)
    if nq == 0:
        return []
    return list(np.argsort(-(corpus.cache[key] @ (q / nq)))[:top])


def rerank(corpus, question, model, cands, top=10):
    """Order a short candidate list by a slower model; only the candidates are embedded."""
    enc, encq = embedder(model)
    cache = corpus.cache.setdefault(("rer", model), {})
    need = [i for i in cands if i not in cache]
    if need:
        mat = np.asarray(enc([corpus.rows[i][2] for i in need]), dtype=np.float32)
        mat /= np.maximum(np.linalg.norm(mat, axis=1), 1e-9)[:, None]
        cache.update(zip(need, mat))
    q = np.asarray(encq(question), dtype=np.float32)
    q /= max(np.linalg.norm(q), 1e-9)
    return sorted(cands, key=lambda i: -float(cache[i] @ q))[:top]


POTION32 = "m2v:minishlab/potion-base-32M"


def cands20(c, q):
    return rrf(fts5(c, q, top=30), dense(c, q, POTION32, top=30))[:20]


def rrf(*lists, k=60):
    sc = {}
    for lst in lists:
        for rank, i in enumerate(lst):
            sc[i] = sc.get(i, 0) + 1 / (k + rank)
    return sorted(sc, key=lambda i: -sc[i])


def agree(a, b, n=5):
    sb = set(b[:n])
    return [i for i in a[:n] if i in sb]


def fix_typos(corpus, question):
    """Words no passage holds, read as the nearest word one does (symspell, max 2)."""
    from symspellpy import SymSpell, Verbosity

    sym = corpus.cache.get("sym")
    if sym is None:
        sym = SymSpell(max_dictionary_edit_distance=2, prefix_length=7)
        freq = Counter(w for r in corpus.rows for w in words(r[2]))
        for w, c in freq.items():
            sym.create_dictionary_entry(w, c)
        corpus.cache["sym"] = (sym, freq)
    sym, freq = corpus.cache["sym"]
    out = []
    for w in question.split():
        lw = w.lower()
        if len(lw) >= 5 and lw.isalpha() and lw not in freq:
            hit = sym.lookup(lw, Verbosity.CLOSEST, max_edit_distance=2)
            if hit and hit[0].term != lw:
                out.append(hit[0].term)
                continue
        out.append(w)
    return " ".join(out)


METHODS = {
    "fts5": lambda c, q: fts5(c, q),
    "fts5-trigram": lambda c, q: fts5(c, q, tokenizer="trigram"),
    "lsa": lambda c, q: lsa(c, q),
    "lsa-k100": lambda c, q: lsa(c, q, k=100),
    "lsa-k50": lambda c, q: lsa(c, q, k=50),
    "lsa-grams": lambda c, q: lsa(c, q, grams=True),
    "lsa-k400": lambda c, q: lsa(c, q, k=400),
    "prf(fts5)": lambda c, q: prf(c, q),
    "rrf(fts5,lsa-k400)": lambda c, q: rrf(fts5(c, q), lsa(c, q, k=400)),
    "rrf(prf,lsa)": lambda c, q: rrf(prf(c, q), lsa(c, q)),
    "rrf(fts5,prf,lsa)": lambda c, q: rrf(fts5(c, q), prf(c, q), lsa(c, q)),
    "zfuse(.5)": lambda c, q: zfuse(c, q),
    "zfuse(.3)": lambda c, q: zfuse(c, q, wl=0.3),
    "static": lambda c, q: static(c, q),
    "rrf(fts5,static)": lambda c, q: rrf(fts5(c, q), static(c, q)),
    "rrf(fts5,lsa,static)": lambda c, q: rrf(fts5(c, q), lsa(c, q), static(c, q)),
    "agree10(fts5,static)": lambda c, q: agree(fts5(c, q), static(c, q), 10),
    "potion8": lambda c, q: dense(c, q, "m2v:minishlab/potion-base-8M"),
    "rrf(fts5,potion8)": lambda c, q: rrf(
        fts5(c, q), dense(c, q, "m2v:minishlab/potion-base-8M")
    ),
    "agree20(fts5,potion8)": lambda c, q: agree(
        fts5(c, q, top=20), dense(c, q, "m2v:minishlab/potion-base-8M", top=20), 20
    ),
    "potion32": lambda c, q: dense(c, q, "m2v:minishlab/potion-base-32M"),
    "rrf(fts5,potion32)": lambda c, q: rrf(
        fts5(c, q), dense(c, q, "m2v:minishlab/potion-base-32M")
    ),
    "agree20(fts5,potion32)": lambda c, q: agree(
        fts5(c, q, top=20), dense(c, q, "m2v:minishlab/potion-base-32M", top=20), 20
    ),
    "potion-ret": lambda c, q: dense(c, q, "m2v:minishlab/potion-retrieval-32M"),
    "rrf(fts5,potion-ret)": lambda c, q: rrf(
        fts5(c, q), dense(c, q, "m2v:minishlab/potion-retrieval-32M")
    ),
    "agree20(fts5,potion-ret)": lambda c, q: agree(
        fts5(c, q, top=20),
        dense(c, q, "m2v:minishlab/potion-retrieval-32M", top=20),
        20,
    ),
    "bge-small": lambda c, q: dense(c, q, "fe:BAAI/bge-small-en-v1.5"),
    "rrf(fts5,bge-small)": lambda c, q: rrf(
        fts5(c, q), dense(c, q, "fe:BAAI/bge-small-en-v1.5")
    ),
    "agree20(fts5,bge-small)": lambda c, q: agree(
        fts5(c, q, top=20), dense(c, q, "fe:BAAI/bge-small-en-v1.5", top=20), 20
    ),
    "minilm": lambda c, q: dense(c, q, "fe:sentence-transformers/all-MiniLM-L6-v2"),
    "rrf(fts5,minilm)": lambda c, q: rrf(
        fts5(c, q), dense(c, q, "fe:sentence-transformers/all-MiniLM-L6-v2")
    ),
    "agree20(fts5,minilm)": lambda c, q: agree(
        fts5(c, q, top=20),
        dense(c, q, "fe:sentence-transformers/all-MiniLM-L6-v2", top=20),
        20,
    ),
    "rerank-bge(cands20)": lambda c, q: rerank(
        c, q, "fe:BAAI/bge-small-en-v1.5", cands20(c, q)
    ),
    "rerank-minilm(cands20)": lambda c, q: rerank(
        c, q, "fe:sentence-transformers/all-MiniLM-L6-v2", cands20(c, q)
    ),
    "rrf(fts5,potion32,lsa)": lambda c, q: rrf(
        fts5(c, q), dense(c, q, POTION32), lsa(c, q)
    ),
    "rrf(fts5,rerank-bge)": lambda c, q: rrf(
        fts5(c, q), rerank(c, q, "fe:BAAI/bge-small-en-v1.5", cands20(c, q))
    ),
    "agree10(fts5,potion32)": lambda c, q: agree(
        fts5(c, q, top=10), dense(c, q, POTION32, top=10), 10
    ),
    "rrf(fts5,lsa)": lambda c, q: rrf(fts5(c, q), lsa(c, q)),
    "agree5(fts5,lsa)": lambda c, q: agree(fts5(c, q), lsa(c, q)),
    "agree5(fts5,lsa-grams)": lambda c, q: agree(fts5(c, q), lsa(c, q, grams=True)),
    "typo>fts5": lambda c, q: fts5(c, fix_typos(c, q)),
    "typo>agree5(fts5,lsa)": lambda c, q: (lambda f: agree(fts5(c, f), lsa(c, f)))(
        fix_typos(c, q)
    ),
}


PR = "m2v:minishlab/potion-retrieval-32M"


def fused_in_both(c, q, n):
    """The fused order, kept to passages both rankers hold in their top n."""
    a, b = fts5(c, q, top=n), dense(c, q, PR, top=n)
    both = set(a) & set(b)
    return [i for i in rrf(a, dense(c, q, PR)) if i in both]


def covered(c, q, ids, need):
    """ids only if the best passage holds `need` of the question's terms."""
    qt = set(terms(q))
    if not ids or not qt:
        return []
    have = set(terms(c.rows[ids[0]][2]))
    return ids if len(qt & have) / len(qt) >= need else []


METHODS.update(
    {
        f"fusegate{n}": (lambda n: lambda c, q: fused_in_both(c, q, n))(n)
        for n in (5, 10, 20, 50)
    }
)
METHODS.update(
    {
        f"fusecover{int(f * 100)}": (
            lambda f: lambda c, q: covered(c, q, rrf(fts5(c, q), dense(c, q, PR)), f)
        )(f)
        for f in (0.3, 0.5, 0.7)
    }
)
METHODS.update(
    {
        f"fusegate{n}+cover{int(f * 100)}": (
            lambda n, f: lambda c, q: covered(c, q, fused_in_both(c, q, n), f)
        )(n, f)
        for n in (10, 20)
        for f in (0.3, 0.5)
    }
)


CE = {}


def judge_scores(c, q, k=5, model="Xenova/ms-marco-MiniLM-L-6-v2"):
    """The fused top k with the cross-encoder's score for each, best first."""
    if model not in CE:
        from fastembed.rerank.cross_encoder import TextCrossEncoder

        CE[model] = TextCrossEncoder(model)
    cand = rrf(fts5(c, q), dense(c, q, PR))[:k]
    if not cand:
        return []
    sc = list(CE[model].rerank(q, [c.rows[i][2][:1500] for i in cand]))
    return sorted(zip(map(float, sc), cand), key=lambda x: -x[0])


def judge(c, q, thr, k=5, model="Xenova/ms-marco-MiniLM-L-6-v2"):
    """Fused top k, each read with the question by a cross-encoder (Apache-2.0
    MiniLM); only passages scoring at least thr are served, best first."""
    return [i for s, i in judge_scores(c, q, k, model) if s >= thr]


METHODS.update(
    {
        f"judge{t}": (lambda t: lambda c, q: judge(c, q, t))(t)
        for t in (-9, -7, -5, -3, 0, 1, 3)
    }
)


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--idx", required=True)
    ap.add_argument(
        "--key", default=str(KEY), help="another answer key (beir_demo.py's)"
    )
    ap.add_argument("--vectors", help="a spaCy model folder whose vocab has vectors")
    ap.add_argument("--methods", help="semicolon list; default all")
    a = ap.parse_args(argv)
    VECTORS["path"] = a.vectors
    key = json.loads(Path(a.key).read_text(encoding="utf-8"))
    names = a.methods.split(";") if a.methods else list(METHODS)
    corpora = {d: Corpus(load(a.idx, d)) for d in key["demos"]}
    print(
        f"{'method':26} {'n':>3} {'hit@1':>6} {'hit@5':>6} {'nothing':>8} {'controls served':>16} {'build s':>8} {'ms/q':>6}"
    )
    for name in names:
        fn = METHODS[name]
        n = h1 = h5 = none = cn = cs = 0
        t0 = time.time()
        for demo, c in corpora.items():
            fn(c, "warm up question")  # one-off: encode the passages
        build = time.time() - t0
        t0 = time.time()
        for demo, rows in key["demos"].items():
            c = corpora[demo]
            for r in rows:
                if not r["files"]:
                    continue
                got = fn(c, r["question"])[:5]
                files = [c.rows[i][0] for i in got]
                n += 1
                none += not got
                h1 += bool(files) and files[0] in r["files"]
                h5 += any(f in r["files"] for f in files)
            for q in key.get("controls_by_demo", {}).get(demo, key["controls"]):
                cn += 1
                cs += bool(fn(c, q)[:5])
        print(
            f"{name:26} {n:>3} {h1:>6} {h5:>6} {none:>8} {cs:>10} of {cn} {build:>8.1f} {(time.time() - t0) * 1000 / (n + cn):>6.0f}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
