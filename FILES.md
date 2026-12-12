# Every file

Every file in the repo, and what it is. `tests/test_files.py` fails if this
list and the folder ever disagree: a file added, moved or removed is added,
moved or removed here too, with a few words saying what it is. Caches and
anything hidden (but `.github` and `.gitignore`) are left out.
[README.md](README.md) is the front page.

```
README.md                         the front page: the three lines, the registry, the base, the runtime, and how to try it
FILES.md                          this file
CHANGELOG.md                      what changed, newest first
CONTRIBUTING.md                   the rules a change is held to
AGENTS.md                         for AI agents: the rules that are easy to miss
CLAUDE.md                         one line: read AGENTS.md
SECURITY.md                       what counts as a hole, and how to report one
LICENSE                           Apache-2.0
pyproject.toml                    the package: no dependencies; pytest and ruff for development
ruff.toml                         lint rules: Willow's, for Python 3.9
.gitignore                        caches, built packages, and never a key, an identity or a box
.github/workflows/tests.yml       CI: Willow at its pin beside this, then check.py on Python 3.9 and 3.14
.github/dependabot.yml            weekly updates for the workflow's actions
.github/pull_request_template.md  what a pull request says: the change, the lines, the evidence
check.py                          the check a change is held to: the pin, ruff, the tests in parts, a pass remembered (Model-Context-Provider's, copied unchanged)
willow_pin.py                     the Willow this runs on, held to its pin; repin and follow move it (Model-Context-Provider's, the same file)
willow.pin.json                   the pin: Willow's commit and every file of what runs, by SHA-256
registry.py                       the registrar's signed list of whose key is whose: open, bind, rotate, revoke, who
addons.py                         the catalog read from Willow's cards, the signed policy, and a person adding an add-on by their seal
runtime.py                        a person's install: start, bring, ask, run, suggest, interview, receive, backup, provider
house_check.py                    the check a house folder is held to: osier at its pin, Willow, its policy, ruff, its tests
bench.py                          times the runtime's ask as pyperformance times, and compares two timings
provider.pin.json                 the Model-Context-Provider `provider` points at a box: its commit
base.json                         the work base: what everyone runs and what a person may add, each with its reason
scene.py                          the whole story with made-up people: a registry, packages sent, a key rotated and revoked
forge_check.py                    asks Willow's forge each example's questions and says which reach their add-on
tools/noise.py                    how much a box serves for questions it can't answer (the half rule)
tools/find.py                     asks the fused ranker plus judge a question over one batch-ask index, with the judge's cut-off as a setting (loose, strict, strictest or a number)
tools/finders.py                  scores Willow's search cards (pile-rank, pile-rungs…) on the persona demos' planted answers, and on questions nothing answers
tools/finders_key.json            its answer key: each persona question's planted evidence files, and the controls
tools/ask_run.py                  runs BM25, fusegate20 and judge-7 on a file of questions over one index, writing the passages served for a person to read
tools/ask-questions/labels-rat.json   the rat session's labels for the 60 (A with passage numbers, N, ?), the ones used
tools/ask-questions/labels-user.json   the user's own labels for the same 60; they differ on 8 in kind
tools/ask-questions/label-sample-code.md   the 30 code questions of the sample in the question-line format, to run ask_run.py on
tools/ask-questions/label-sample.json   which 60 of rat's questions are in label-sample.md
tools/ask-questions/label-sample.md   60 of rat's questions with the passages served, for a person to label
tools/ask-questions/runs/code_sample_run.jsonl   the 30 code questions of the labeling sample with the judge's scores for the fused top five
tools/ask-questions/runs/code_run.jsonl   what BM25, fusegate20 and judge-7 served for rat's 194 code questions, to read
tools/ask-questions/runs/research_run.jsonl   the same for its 126 research questions
tools/beir_demo.py                makes folders, questions and answers from public BEIR data (SciFact, NFCorpus, FiQA) for finders.py; the data stays out of the repo
tools/lab.py                      a place to try retrieval ideas on the demos' passages side by side: FTS5, sparse LSA, static vectors, fusion
tools/ask-questions/README.md     questions rat's boxes were asked, and what the kernel served (see its README)
tools/ask-questions/answers/run-code/001-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/002-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/003-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/004-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/005-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/006-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/007-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/008-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/009-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/010-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/011-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/012-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/013-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/014-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/015-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/016-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/017-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/018-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/019-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/020-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/021-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/022-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/023-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/024-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/025-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/026-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/027-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/028-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/029-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/030-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/031-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/032-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/033-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/034-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/035-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/036-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/037-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/038-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/039-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/040-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/041-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/042-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/043-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/044-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/045-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/046-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/047-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/048-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/049-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/050-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/051-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/052-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/053-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/054-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/055-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/056-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/057-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/058-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/059-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/060-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/061-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/062-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/063-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/064-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/065-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/066-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/067-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/068-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/069-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/070-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/071-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/072-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/073-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/074-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/075-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/076-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/077-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/078-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/079-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/080-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/081-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/082-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/083-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/084-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/085-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/086-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/087-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/088-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/089-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/090-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/091-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/092-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/093-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/094-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/095-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/096-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/097-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/098-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/099-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/100-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/101-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/102-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-code/103-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/001-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/002-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/003-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/004-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/005-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/006-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/007-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/008-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/009-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/010-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/011-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/012-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/013-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/014-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/015-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/016-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/017-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/018-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/019-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/020-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/021-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/022-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/023-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/024-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/025-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/026-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/027-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/028-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/029-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/030-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/031-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/032-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/033-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/034-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/035-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/036-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/037-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/038-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/039-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/040-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/041-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/042-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/043-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/044-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/045-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/046-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/047-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/048-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/049-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/050-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/051-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/052-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/053-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/054-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/055-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/056-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/057-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/058-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/059-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/060-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/061-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/062-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/063-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/064-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/065-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/066-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/067-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/068-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/069-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/070-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/071-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/072-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/073-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/074-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/075-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/076-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/077-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/078-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/079-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/080-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/081-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/082-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/083-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/084-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/085-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/086-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/087-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/088-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/089-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/090-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/091-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/092-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/093-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/094-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/095-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/096-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/097-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/098-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/099-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/100-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/101-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/102-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/103-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/104-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/105-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/106-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/107-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/108-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/109-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/110-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/111-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/112-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/113-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/114-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/115-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/116-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/117-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/118-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/119-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/120-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/121-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/122-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/123-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/124-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/125-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run-research/126-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-merge/04-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-merge/05-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-merge/06-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-merge/07-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-merge/08-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-merge/09-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-merge/10-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-merge/11-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-merge/12-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-merge/13-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-merge/14-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/01-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/02-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/03-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/04-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/05-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/06-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/07-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/08-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/09-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/10-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/11-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/12-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/13-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/14-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/15-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/16-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/17-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/18-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/19-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/20-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/21-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/22-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/23-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/24-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/25-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/26-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/27-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/28-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/29-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/30-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/31-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/32-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/33-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/34-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/35-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/36-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/37-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/38-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/39-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/40-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/41-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/42-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/43-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/44-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/45-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/46-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/47-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/48-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/49-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/50-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/51-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/52-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/53-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/54-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/55-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/56-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/57-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/58-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/59-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/60-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/61-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/62-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/63-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/64-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/65-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/66-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/67-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/68-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/69-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/70-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/71-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/72-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/73-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/74-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/75-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/76-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/77-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/78-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/79-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code-rest/80-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/001-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/002-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/003-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/004-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/005-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/006-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/007-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/008-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/009-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/010-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/011-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/012-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/013-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/014-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/015-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/016-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/017-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/018-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/019-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/020-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/021-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/022-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/answers/run2-code/023-fair-merge.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/code-merge.md from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/code-rest.md  from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/code.md       from rat's boxes: see tools/ask-questions/README.md
tools/ask-questions/research.md   from rat's boxes: see tools/ask-questions/README.md
docs/OPEN.md                      what isn't done, and what waits on Willow
docs/RETRIEVAL.md                 notes on finding more: what was measured, what an agent found, what was tried
docs/willow-latent-sparse.patch   a patch for Willow's latent: sparse TF-IDF and SVD, 56,000 passages in 8 s (applies at the pin)
docs/willow-latent-words.patch    a second patch, on the first: latent reads common words, counts and folder names better (first places 13 to 20)
docs/TRIAL-software-company.md    the software company example run end to end on Willow's own repo
examples/README.md                the examples by kind of business, and what to know before using one
examples/questions.json           each example's questions, and the add-on each should reach
tests/test_check.py               check.py: the parts, a pass remembered, a commit checked as committed, the hook
tests/test_willow_pin.py          the pin names every add-on a pinned one loads by path
tests/test_addons.py              the catalog, the policy, local first, and adding by seal
tests/test_registry.py            the registry's rules
tests/test_runtime.py             start, bring, ask, run, suggest, receive
tests/test_consent.py             narrators' words in only by their grants; a death and a withdrawal reach the box
tests/conftest.py                 a made-up walking club's house and archive, an install of it, a stand-in model server
tests/test_house.py               the house signed into the policy; the mirror, suggest, interview, backup, provider
tests/test_house_check.py         house_check: the pin, the base, the house's own tests with OSIER set
tests/test_bench.py               bench's t-test, its comparison, and a timed run
tests/test_forge_check.py         forge_check reads a forge report, and every question names its example's add-ons
tests/test_files.py               holds FILES.md to the folder
tests/test_finders.py             finders.py: a card's command read from the card, the scoring, the key's shape
examples/accounting.json          A bookkeeping or accounting practice
examples/broker-dealer.json       A broker-dealer or investment adviser under SEC and FINRA rules
examples/closed-site.json         A defence contractor or any air-gapped site
examples/construction.json        A builder or trades contractor
examples/forecasting.json         A forecasting, risk or planning team
examples/game-store.json          A game store, club or convention running organised play
examples/game-studio.json         A game studio or tabletop publisher
examples/law-firm.json            A law firm or legal department
examples/medical-practice.json    A small medical, dental or therapy practice
examples/prize-draws.json         A business running promotions, raffles or prize draws
examples/research-lab.json        A research group
examples/software-company.json    A software company
examples/training-provider.json   A school, a training provider, or a firm's own compliance training
```
