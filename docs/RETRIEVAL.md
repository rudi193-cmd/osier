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

## Latent made sparse (2026-12-11)

`latent` is Willow's, so the change is a patch for Willow, not code here:
[willow-latent-sparse.patch](willow-latent-sparse.patch) applies to Willow at
the pin (`git apply`). It swaps the dense passages-by-terms matrix for a scipy
sparse one and the full SVD for scipy's sparse `svds` (the 200 largest
singular values, from a fixed start). A matrix of 64 MiB dense or less keeps
numpy's full SVD, since it is exact there and `svds` can't cut a matrix as
small as two passages. The bound moves from the dense matrix (512 MiB, about
8,000 passages) to what the sparse SVD needs (2 GiB, about 100,000 passages).

| passages | before | after | peak memory after |
|---:|---|---|---:|
| 5,071 | 27 s | 1.6 s | 0.16 GiB |
| 18,555 | refused | 3.1 s | 0.31 GiB |
| 55,903 | refused | 7.9 s | 0.80 GiB |

A kept space answers 3 questions in 0.6 s at 56,000 passages. Quality is the
same, not better: the old and new lists agree on all 97 demo questions and on
the 5,071-passage index, and Willow's 29 `latent` tests pass both ways (with
the sparse path forced on the tiny test corpora too), plus a new one that ranks
the same passages the same order by either SVD. Three of Willow's tests pinned
the old dense bound and are rewritten for the new one; that, `ADDONS.md`
(regenerated) and the card's `needs`, `floor` and table are the rest of the
diff. Willow's `readme`, `similar` and `latent` tests pass: 135.

### Then: reading the words better (patch 2)

[willow-latent-words.patch](willow-latent-words.patch), on top of the first. The
sparse `latent` still scored 13 first and 20 in the top five, because it read
every word, "the" and "by" included, once each however often, and not the
folder a passage sits in. Tried inside it, on the 37 questions:

| reading | first | top 5 | of the 6 the kernel leaves empty |
|---|---:|---:|---:|
| every word (before) | 13 | 20 | 3 |
| + drop the kernel's common words (`FUNCTION`) | 12 | 24 | 4 |
| + a sublinear count, 1 + log n | | 26 | |
| + the path's words (the folder's name) | **20** | **27** | 4 |
| + the kernel's `stem` | 12 to 16 | 24 to 27 | 2 to 3 |
| 50 / 100 / 300 dimensions instead of 200 | | 21 / 25 / 25 | |

The path was the biggest change to first places (12 to 20): "Dad" is in the
folder name, not in the care log, and the kernel counts it the same way.
Stemming didn't help and hurt the hard questions, so it isn't in. The rest
were picked after seeing these numbers, and the differences are a few
questions each; the reasons are old ones (stopwords, sublinear tf), not new.

Where that leaves things: `latent` alone is now about the kernel's own level
(20 first, 27 in the top five, 24 of 60 unanswerable questions served, against
35 before). It makes a worse partner for a gate, though: kernel first, else
`pile-rank` and `latent` agreeing in their top 10, gives 27 first, 31 in the top
five and serves 24 of 60 controls, where the old `latent` gave 13: reading words
the way BM25 does made them agree on filler too. The BM25 and `potion-base-32M`
gate above (26, 31, 12) is still the better one. At 55,903 passages the
build is now 10 s (7.9 s before), 0.6 s to answer from a kept space.

## Public data (BEIR: SciFact, NFCorpus, FiQA; 2026-12-11)

120 questions (40 per set) and 60 unanswerable ones taken from the other sets;
`tools/beir_demo.py` makes the folders (about 1,500 to 3,000 files each).
First place / top five / served nothing / unanswerable served of 60:

| finder | first | top 5 | nothing | controls |
|---|---|---|---|---|
| kernel (`pile-rungs/words`) | 37 | 48 | 44 | 17 |
| `pile-rank` | 56 | 80 | 2 | 55 |
| kernel, else `pile-rank` | 48 | 74 | 2 | 55 |
| gate (kernel, else FTS5 and potion32 agree) | 49 | 73 | 9 | 42 |

Same passages, one method each (`tools/lab.py --key`): FTS5 59 / 86, sparse LSA
41 / 63, potion32 53 / 78, potion-retrieval-32M 61 / 84, RRF(fts5, potion32)
60 / 87, RRF(fts5, potion-retrieval-32M) 67 / 90 (no method refuses: 54 to 60
of 60 served), agree10(fts5, potion32) 57 / 81 with 38 of 60 served.

Reading: these are long natural questions, so the kernel's half rule serves
nothing for 44 of 120 and kernel-first loses to a ranker alone. The gate
still halves nothing here (42 against 55 served), where on the persona
demos it halved them. Fusing BM25 with a retrieval-tuned static model is the
best ranker on both kinds of data; no method here says "I don't know" well.
NFCorpus has about 53 relevant files a question, so its top-5 is easy.
The persona-demo choices (gate, latent settings) were made on those
questions, so this is the first test they have not seen.

### The fused ranker as a finder

`lab:rrf(fts5,potion-ret)` (BM25 and `potion-retrieval-32M`, rank fusion), now a
default finder. Persona demos: 21 first, 30 top 5, served 60 of 60
unanswerable. With the kernel first: 26 / 31 and 60 of 60. Public data: 67 / 90
alone; kernel first drops it to 55 / 78. So: best ranker on both, but it never
refuses; the kernel-first gate is still the only thing here that refuses at all.

### The stack that fills the purpose (2026-12-11)

Purpose: a ranker that finds the file on a person's own folder, and says
nothing when it has no answer. `fusegate20` (tools/lab.py): rank by fusing BM25
(FTS5) with `potion-retrieval-32M`, but serve only passages that both hold in
their own top 20. Sweep: window 5 / 10 / 20 / 50; question-term coverage of the
best passage (30 / 50 / 70%) was tried alone and with the gate and only
removed right answers along with the wrong ones.

First / top 5 / nothing / unanswerable served of 60:

| | public (120 q) | persona (37 q) |
|---|---|---|
| `fusegate20` | 67 / 90 / 4 / 44 | 21 / 26 / 2 / 15 |
| kernel, else `fusegate20` | 55 / 78 / 4 / 48 | 26 / 31 / 1 / 15 |
| kernel, else agree10 (old gate) | 49 / 73 / 9 / 42 | 26 / 31 / 2 / 12 |
| fused, no gate | 67 / 90 / 0 / 60 | 21 / 30 / 0 / 60 |

Across all 157 questions `fusegate20` alone has the most top-5 hits (116, against
109 and 104) and serves 59 of 120 unanswerable ones (old gate 54, ungated 120).
The kernel first only pays on the small persona folders. Still open: it serves
about half the unanswerable questions; those are other questions' topics in the
same words, which a bag-of-words gate cannot tell apart. The window was chosen
on these same questions.

### A judge on top: a cross-encoder (2026-12-11)

`judge-7` (tools/lab.py): the fused top five, each read together with the
question by `Xenova/ms-marco-MiniLM-L-6-v2` (Apache-2.0, 80 MB, onnx via
fastembed); serve only passages scoring at least -7, best first. The score is
the first thing here that separates "same words, other topic" from an answer.
Sweep of the cut-off (top 5 of 157 / unanswerable served of 120): none 120 / 120,
-9 114 / 20, -7 110 / 11, -5 100 / 9, -3 90 / 5, 0 63 / 0. Between -9 and -5 it
holds on both data sets, so the cut-off is not a knife edge (still chosen on
these questions).

First / top 5 / nothing / unanswerable served of 60:

| | public (120 q) | persona (37 q) |
|---|---|---|
| fused, no gate | 67 / 90 / 0 / 60 | 21 / 30 / 0 / 60 |
| `fusegate20` | 67 / 90 / 4 / 44 | 21 / 26 / 2 / 15 |
| `judge-7` | 70 / 84 / 11 / 8 | 17 / 26 / 6 / 3 |
| kernel, else `judge-7` | 58 / 74 / 9 / 20 | 26 / 30 / 1 / 5 |

Timing (this container, CPU, one thread pool; lab.py now prints it): BM25 and
potion fusion under 1 ms a question and about 1 s to encode all passages of a
folder (3,000 to 6,000 passages); the judge adds about 130 to 140 ms a
question (five passages through MiniLM-L-6; the model loads once in about 2 s).
The judge also lifts first place on the public data (70 against 67). Two other
cross-encoders were not tried: `jina-reranker-v1-tiny-en` needs a Hugging Face
host this session's network does not allow.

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
| **Model2Vec `potion-base-32M`** (MIT, verified on its model page) | 15 | **32** | 60 of 60 | best single ranker in the top five; 0.6 s for all five folders, no GPU, no torch |
| Model2Vec `potion-base-8M` / `potion-retrieval-32M` (MIT, verified) | 16 / 15 | 30 / 30 | 60 | the 8M one is nearly as good at a quarter the size |
| RRF of FTS5 and potion-base-32M | **21** | 30 | 60 | best top-1 of any non-kernel finder |
| in both FTS5's and potion-32M's top 20 | 19 | 25 | 15 | |

Then the kernel first, and a gate only where the kernel serves nothing:

| Gate | @1 | @5 | nothing | controls |
|---|---|---|---|---|
| (kernel alone) | 23 | 27 | 6 | 2 of 60 |
| `pile-rank` | 25 | 31 | 0 | 26 |
| `pile-rank` and `latent` agree, top 5 | 26 | 30 | 3 | 13 |
| **FTS5 and static vectors agree, top 20** | 25 | 31 | 2 | 13 |
| FTS5 and static vectors agree, top 10 / 30 / 50 | 25 | 30 / 30 / 31 | 2 / 1 / 1 | 9 / 16 / 16 |
| RRF of FTS5 and static vectors | 25 | 32 | 0 | 55 |
| **FTS5 and `potion-base-32M` agree, top 10** | **26** | 31 | 2 | 12 |
| FTS5 and `potion-base-32M` agree, top 20 / 30 | 26 | 31 | 0 | 16 |

What the static vectors are: spaCy's `en_core_web_md` 3.8.0 (MIT) ships 20,000
rows of 300-dimension vectors that its meta.json names "Explosion Vectors
(OSCAR 2109 + Wikipedia + OpenSubtitles + WMT News Crawl)", licence CC0. It is
fetched from GitHub releases (huggingface.co isn't reachable from this
session, so no Model2Vec, fastembed or sentence-transformers). Here spaCy only
reads the vectors; the vocabulary is pruned, so "audiologist" is nearly
unrelated to "doctor" (0.03) while "owe" is near "pay" (0.90) and "balance"
(0.61).

Stable, but narrow. Across the five folders the gate's window (10, 20, 30, 50)
and the vector source (CC0 spaCy vectors or potion-base-32M) move the top-five
count only between 30 and 31. But the whole gain is in two folders, where the
kernel serves nothing: Hollis (3 to 4 of 7) and Teodora (4 to 7 of 8). Bernadette,
Corwin and Odile are unchanged, since the kernel already answers them. Teodora's
folder is the leakiest on unanswerable questions (4 to 6 of 12 served).

Other demos could not be added: money-hour, ofrenda's second box, stewart-crossover
and blackout build their folders from fetched real documents (a network call), and
none has a file-level answer key; ofrenda has 7 questions, some with no `holds`.

Read with care: 37 questions, and the gates were chosen after seeing the
numbers. The key counts only the files PLANTED.md names that are plain text
(the referral letter in Bernadette's folder is a PDF). "Who still owes me
money" is missed by every method.

huggingface.co and its file hosts are allowed in a separate `osier` environment (the
Default one is untouched). fastembed's `bge-small-en-v1.5` runs at about 0.35 s a
passage on this machine (any thread count), so it is only tried as a reranker of
each question's top 20 (`rerank-bge(cands20)` in lab.py).

Result of that rerank (BGE-small over the top 20 of RRF(FTS5, potion-base-32M)):
19 first, 28 in the top five, against the candidates' own 21 and 30, and 339 s
against 0.6 s for all of Model2Vec. A reranker can't pass the recall of its
candidate list, and on this key it moved good orderings more than it fixed bad
ones. Not worth it here; it might be on a key with many more vocabulary gaps.

The gate is in the harness: `python tools/finders.py --willow CHECKOUT --demos DIR
--finder 'pile-rungs/words>lab:agree10(fts5,potion32)'` (it is a default finder
when numpy, scipy and model2vec are there). Run so, through Willow's own
`batch-ask` index and the kernel's word rung, it gives the lab's numbers: 26
first, 31 in the top five, 2 left empty, 12 of 60 unanswerable questions
served. By folder: Hollis 4 of 7 in the top five, Bernadette 7 of 9, Corwin
9 of 9, Teodora 7 of 8, Odile 4 of 4; the controls it serves are 2, 2, 2, 6
and 0 of 12.

Next: more folders with an answer key (a bigger one built the same way);
making `latent` sparse so it has no cap; adding the winning gate to finders.py.

## What another session's boxes hold for this (2026-12-11)

A session building `rat` (a local-model runtime made of Willow add-ons) asked
its own boxes, with the kernel, what bears on this page. Nothing below was
measured with lab.py yet. Where things are is that session's container, not
this repository: the paths are `/home/user/...` there.

**Papers** (in its research box, `/home/user/boxes/research`, built from 109
arXiv PDFs on code agents, read as text under `/home/user/research/read/pdf`):

- **BLAgent** (arXiv 2605.17965), agentic RAG for file-level bug
  localization on SWE-bench: BM25 entity search, then a graph walk, then
  file to function. Its own findings (its Table 13): the first retriever's
  recall bounds the whole pipeline; rewriting the bug report into
  retrieval-friendly queries adds a signal of its own; an agent's rerank
  helps at every top-k; a bigger model adds little; most failures are at
  the localization stages. Its task is "planted file first / in the top 5"
  under another name.
- **arXiv 2602.00887**: a RAG pipeline of reciprocal rank fusion then a
  cross-encoder reranker, evaluated on LoCoMo memory retrieval: the same
  shape as `fusegate20` then `judge-7`, on a memory benchmark.
- **Lost in the Middle** (arXiv 2307.03172): a model reads the start of its
  context best, so rerank to put the right passage first, or cut the list.
  An argument for serving fewer passages, as the gate and the judge do.
- **RepoCoder** (arXiv 2303.12570): iterative retrieval, with an oracle
  (perfect retrieval) as the ceiling to measure a finder against;
  **arXiv 2409.09030** compares sparse and dense retrieval for code.

**Questions with answers already recorded**, a third key to try the stack on
(no planted file, so hit is judged by reading, not counted):

- `/home/user/code-stacks/ask/research.md`: about 126 short questions of the
  research box; `code.md` and `code-rest.md`: about 103 of a code box
  (SWE-agent, aider, Agentless and others' source). The kernel's answers are
  in the `run-*` and `run2-*` files beside them.
- What they show: many kernel hits are the same words on another topic
  (Agentless's questions mostly), which is what `judge-7` is for; 9 of the
  first 23 code questions found nothing, and long questions find nothing
  (the half rule), as with 44 of BEIR's 120.

**Two things in Willow a fused finder meets:** `fair-merge` takes turns by
folder name in alphabetical order, so a fusion over folders inherits that
order; and `rat first FOLDER QUESTION` (in rat, not yet pushed anywhere)
shows the kernel's passages when no model runs, which is where a finder
like `fusegate20` would sit.

### Rat's questions: what could be tried (2026-12-11)

`tools/ask-questions/` holds the questions and the kernel's answers, not the
two boxes (arXiv papers; agent tools' source and history), and the answer
files cut each passage to about 90 characters. So the stack (fusion, gate,
judge) could not be run on the boxes: it needs the passages. What could be
done: `judge-7` on the kernel's recorded passages (the first 90 characters
of each; `run-code` is left out, its 103 runs were killed, exit -9).
For each question, is the best served passage at or above -7?

| run | questions | kernel served nothing | judge would serve | judge would refuse |
|---|---|---|---|---|
| run-research | 126 | 36 | 60 | 30 |
| run2-code-rest | 80 | 29 | 32 | 19 |
| run2-code | 23 | 7 | 7 | 9 |
| run2-code-merge | 11 | 1 | 7 | 3 |

Reading six of each side by eye: the refused ones are mostly statements about
rat itself (a loop, a seat, "a free-form reply is the evidence-backed change")
that the papers cannot answer, which is right; the served ones are mostly
on topic (the aider JSON benchmark; SWE-smith). A few served ones are weak
("They are small" scored -5.1). Many of these "questions" are sentences
lifted from notes, not questions, which is a different test from BEIR's.
To run the whole stack, the boxes' `chunks.jsonl` indexes (Willow's
`batch-ask`) are needed here, or lab.py has to be run in the session that
holds them.

### The stack on rat's questions, run (2026-12-11)

Research box: its public parts only (64,080 passages, the index on branch
`claude/rat-indexes`), run here. Code box: 1,490,248 passages, run in the rat
session's container with `tools/ask_run.py`. Outputs: `tools/ask-questions/
runs/research_run.jsonl` (126 questions) and `code_run.jsonl` (194). No planted
files, so nothing is scored; the numbers are how often each finder serves
nothing, and what a reading shows.

| | research (126) | code (194) |
|---|---|---|
| BM25 served nothing | 0 | 0 |
| `fusegate20` served nothing | 16 | 86 |
| `judge-7` served nothing | 4 | 25 |
| median ms: BM25 / gate / judge | 11 / 26 / 159 | 161 / 360 / 376 |

Reading samples (5 to 6 of each kind, by eye):

- Where `judge-7` refuses (4 and 25 questions) it is right every time I read:
  sentences about rat itself ("rat's seat ends most failing sittings on the
  same action a fourth time") that no paper or source answers.
- Where it serves and the gate refused, it is mostly wrong: "They are small"
  gets a HumanEval problem, "One command, one model, one folder" gets the word
  "Command" from a leaderboard page. These questions are fragments with no
  topic, and a cross-encoder scores a fragment against a similar fragment.
- Where its top passage differs from BM25's (about two thirds of the time), it
  is sometimes better and often not; I would not call it a win.

So on this kind of question (statements and fragments lifted from notes, many
with no answer in the box) -7 is too lenient: it refuses 4 of 126 and 25 of
194, where the same cut-off refused 52 of 60 on BEIR's unanswerable questions.
It should be re-set on labelled questions of this kind: reading and labelling
about 60 of them by hand (answered / not, and which passage) would do.
Timing at 1.5 million passages: 28 s to get ready, 0.16 s a question for BM25,
0.38 s with the judge.

### Labels, and the judge's cut-off (2026-12-12)

60 of rat's questions (30 research, 30 code, drawn at random) were labelled by
the user and, independently, by the rat session, which knows the boxes. They
agree on the kind of label (answered / not / too vague) for 52 of 60 and the
user took the rat session's set: 15 answered, 37 not, 8 too vague
(`tools/ask-questions/labels-rat.json`, `labels-user.json`). 27 of the 37 are
the rat session's own notes, which no paper or source answers, and about 12
were asked of the wrong box, so the finders can only refuse them.

The judge's score of the best passage, answered against not answered
(15 and 37 questions, code and research together):

| cut-off | answered served | not answered served |
|---|---|---|
| -7 | 15 / 15 | 35 / 37 |
| -2 | 13 / 15 | 17 / 37 |
| 0 | 12 / 15 | 10 / 37 |
| 1 | 12 / 15 | 7 / 37 |
| 3 | 11 / 15 | 2 / 37 |
| 6 | 9 / 15 | 0 / 37 |

For the answered ones the judge's own best passage was one of the labelled good
ones in 12 of 15, and one of its five in all 15. The questions not answered
are near-misses on the same topic, which score high (top 5.7); BEIR's
unanswerable questions were off-topic and score about -11, which is why -7
was enough there. On BEIR a cut-off of 1 serves 53 of 120 answerable questions
(against 109 at -7), so no single number does both: -7 for questions that may
be off-topic, 1 to 3 for a person's own notes where near-misses are the
danger. `lab:judge1` is now a default finder beside `judge-7`. Caveat: 52
labelled questions, the cut-off read off the same ones, and the labels
tilt towards "not answered" because many questions are rat's notes.

### The cut-off as a setting (2026-12-12)

`tools/find.py` asks the stack (BM25 + `potion-retrieval-32M`, the judge) and
takes the cut-off from `--judge`, else `INDEX/find.json`, else `loose`.
Why `loose` is the default: measured on the persona demos, `strict` (1) keeps
11 of 37 answerable questions against 26 at `loose`, and on the public data 44
of 120 against 84 (top five); it served no unanswerable question there, but
`loose` served only 3 of 60 and 8 of 60 too. `strict` is for a person's own
notes where near-misses are the danger (rat's questions: 12 of 15 answerable
kept, 7 of 37 unanswerable served, against 15 and 35). It is a tool beside
`runtime.py`, not in it (now also a Willow card, `fuse-judge`, on its branch
`claude/fuse-judge`, and the `latent` patches are on `claude/latent-sparse-words`; no pull request yet): `ask` serves the kernel's bite and what the kernel
serves is Willow's (the half rule); the home for this is a Willow add-on
card, so that it runs by its own card like the others. That is not made.

### The cut-off on code (2026-12-12, from the rat session)

The rat session scored the judge against its own labels on the 30 code
questions of the sample (`runs/code_sample_run.jsonl`; 8 answerable, 21 not,
1 `?`). A question counts as served when its best judged score clears the cut.

| cut | answerable served (of 8) | unanswerable served (of 21) |
|---|---|---|
| -7 | 8 | 19 |
| -3 | 6 | 7 |
| -1 | 5 | 3 |
| 0 | 5 | 2 |
| +2 | 4 | 0 |

By passage, of 26 answerable and 124 others: -7 keeps 26 and 81, 0 keeps 19
and 10, +2 keeps 16 and 1.

- The cut tuned on the persona demos does not carry over: on code `loose` (-7)
  serves nearly everything, so it separates little.
- Exact lines and dates score low even when the passage holds them: Q51
  (`depth_first_search`) -5.4, Q11 (aider's April 12, 2025 date) -3.5, Q13
  (JSON strings) -0.9. Exact-line questions (the QuixBugs lines) would need
  fts5's exact match kept beside the judge; that is not built.
- Two unanswerable questions scored high on topic alone: Q2 (Seed-Coder)
  +0.6, Q47 (QuixBugs) +0.8.
- Small numbers, one person's labels (the rat session's), cut read off the
  same questions. `tools/find.py` now has a `code` preset at 0. The
  `fuse-judge` card on Willow's branch (#461) still has only the first three
  presets; it is not changed here.
