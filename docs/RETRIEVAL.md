# Finding more: notes on search, tried and to try

Started 2026-12-11, playing, not deciding. What was measured, what an agent
found that might help, and what happened when each was tried. Nothing here
changes what the kernel serves; it is about what could sit beside it
(`pile-rank`, `pile-rungs`, `latent`) as "where to look". Everything is
measured with [tools/finders.py](../tools/finders.py) and
[tools/lab.py](../tools/lab.py) on Willow's persona demos (hollis,
bernadette, corwin, teodora, odile), 37 questions with planted evidence and
12 questions nothing answers, asked of each of the five (60 asks).

## Where it stands

| | planted file first | in top 5 | served nothing | controls served |
|---|---|---|---|---|
| kernel (`pile-rungs`, words rung) | 23 | 27 | 6 | 2 of 60 |
| `pile-rank` (BM25F) | 19 | 30 | 0 | 26 |
| `latent` alone (dense TF-IDF + SVD) | 13 | 20 | 1 | 35 |
| kernel, else `pile-rank` | 25 | 31 | 0 | 26 |
| kernel, else passages in both `pile-rank`'s and `latent`'s top 5 | 26 | 30 | 3 | 13 |

What failed, so it isn't tried again as it was: a score cutoff on
`pile-rank`; its top-to-second score ratio; the share of the question's words
a passage holds; WordNet's `synonyms` (5 of 37 questions got a suggestion,
none useful); `stems` on typos (reads "referal" as "reference"). The `typos`
card does repair "dermatoligist referal", and "jeweler".

The hard misses are vocabulary ("who still owes me money" for a passage
about a $640 balance) and a few misspellings. Latent's real limit is size: a
dense passages-by-terms matrix, refused above about 8,000 passages, 86 s to
build at 8,000. A real box of 20,000 passages is refused.

## What an agent found (a Sonnet agent's survey, 2026-12-11)

Its model-card licences are from memory (huggingface.co wasn't reachable), and
its speeds are guesses. Only what it read on GitHub is verified.

| # | Idea | Code licence | Needs | For |
|---|---|---|---|---|
| 1 | Reciprocal rank fusion of two rankers | none (about 15 lines) | nothing | quality, false answers |
| 2 | scipy.sparse + `svds` in place of the dense matrix | BSD-3 | numpy, scipy | scale past 8,000 |
| 3 | scikit-learn `TruncatedSVD` and char n-gram TF-IDF | BSD-3 | scikit-learn | scale, typos |
| 4 | Model2Vec static embeddings | MIT (verified) | numpy, tokenizers; model about 30 MB | vocabulary gap |
| 5 | fastembed (ONNX, no torch) with `bge-small-en-v1.5` or `all-MiniLM-L6-v2` | Apache-2.0 (verified); models MIT / Apache-2.0 (not verified) | onnxruntime; model 90 to 130 MB | vocabulary gap |
| 6 | SQLite FTS5 `bm25()` | public domain, stdlib | nothing (checked: in stock Python) | scale of BM25 |
| 7 | `bm25s` | MIT (verified) | numpy | BM25 speed |
| 8 | `symspellpy`, `rapidfuzz` | MIT (verified) | rapidfuzz needs Python 3.11+ now | typos |
| 9 | A cross-encoder reranker (MS MARCO MiniLM) | Apache-2.0 (recalled) | fastembed; about 80 MB | false answers |

Skipped on its advice: approximate nearest neighbour (50,000 vectors fit in
numpy), `rank_bm25` (slow, unmaintained). A cross-encoder's training-data
terms may be non-commercial: read the card before anything depends on it.
Anything that downloads a model does it once, by the person, and runs with
no network after.

## Tried

All on the same 37 questions and 60 controls; `python tools/lab.py --idx DIR
[--vectors MODEL] [--methods 'a;b']`. Hit@1, hit@5, then controls served.

| Method | @1 | @5 | controls | Notes |
|---|---|---|---|---|
| SQLite FTS5 `bm25()`, porter, OR of the question's words | 17 | 29 | 22 of 60 | stdlib only; about the same as `pile-rank` (19, 30) |
| FTS5 trigram | 17 | 26 | 25 | no better |
| my sparse LSA (scipy `svds`, stemmed, stopwords out, k=200) | 11 | 28 | 22 | beats the dense `latent` (13, 20) and has no passage cap; 4 s for 2,100 passages |
| same, k=50 / 100 / 400 | 10 / 11 / 11 | 22 / 23 / 25 | 22 | 200 is about right here |
| LSA with character 3-grams | 14 | 24 | 45 | helps typos a little, serves far more filler |
| BM25 query widened by its best passages' terms (PRF) | 18 | 28 | 22 | no gain |
| RRF of FTS5 and LSA | 18 | 30 | 22 | the lexical/LSA ceiling on this key |
| score-level fusion (0.5 / 0.3 weight on LSA) | 19 | 29 / 28 | 22 | the same |
| symspell typo repair (edit distance 2, corpus vocabulary) | 15 | 27 | 33 | worse: it "repairs" real words no file holds (names). `typos` (one edit, six letters or more) is the safer one |
| **static word vectors** (spaCy `en_core_web_md`, CC0 vectors, idf-weighted mean) | 18 | 23 | 55 | best top-1 of any ranker besides the kernel; recovers 4 of the 6 questions the kernel leaves empty, among them "dermatoligist referal letter" and "how much do I still owe dev", at rank 1 |
| RRF of FTS5 and static vectors | 17 | 31 | 55 | 5 of the 6 hard ones, and serves everything |
| in both FTS5's and static vectors' top 10 | 15 | 21 | 8 | quiet, loses recall |

Then the kernel first, and a gate only where the kernel serves nothing:

| Gate | @1 | @5 | nothing | controls |
|---|---|---|---|---|
| (kernel alone) | 23 | 27 | 6 | 2 of 60 |
| `pile-rank` | 25 | 31 | 0 | 26 |
| `pile-rank` and `latent` agree, top 5 | 26 | 30 | 3 | 13 |
| **FTS5 and static vectors agree, top 20** | 25 | 31 | 2 | 13 |
| FTS5 and static vectors agree, top 10 / 30 / 50 | 25 | 30 / 30 / 31 | 2 / 1 / 1 | 9 / 16 / 16 |
| RRF of FTS5 and static vectors | 25 | 32 | 0 | 55 |

What the static vectors are: spaCy's `en_core_web_md` 3.8.0 (MIT) ships 20,000
rows of 300-dimension vectors that its meta.json names "Explosion Vectors
(OSCAR 2109 + Wikipedia + OpenSubtitles + WMT News Crawl)", licence CC0. It is
fetched from GitHub releases (huggingface.co isn't reachable from this
session, so no Model2Vec, fastembed or sentence-transformers). Here spaCy only
reads the vectors; the vocabulary is pruned, so "audiologist" is nearly
unrelated to "doctor" (0.03) while "owe" is near "pay" (0.90) and "balance"
(0.61).

Read with care: 37 questions, and the gates were chosen after seeing the
numbers. The key counts only the files PLANTED.md names that are plain text
(the referral letter in Bernadette's folder is a PDF). "Who still owes me
money" is missed by every method.

Next: the same on other demos (blackout, ofrenda, stewart-crossover); a
Model2Vec or fastembed model, if huggingface.co is allowed; making `latent`
sparse so it has no cap; adding the winning gate to finders.py.
