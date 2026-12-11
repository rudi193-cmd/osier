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
tools/finders.py                  scores Willow's search cards (pile-rank, pile-rungs…) on the persona demos' planted answers, and on questions nothing answers
tools/finders_key.json            its answer key: each persona question's planted evidence files, and the controls
tools/beir_demo.py                makes folders, questions and answers from public BEIR data (SciFact, NFCorpus, FiQA) for finders.py; the data stays out of the repo
tools/lab.py                      a place to try retrieval ideas on the demos' passages side by side: FTS5, sparse LSA, static vectors, fusion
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
