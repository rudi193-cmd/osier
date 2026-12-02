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
check.py                          the check a change is held to: the pin, ruff, the tests
willow_pin.py                     the Willow this runs on, held to its pin; repin and follow move it (Model-Context-Provider's, unchanged)
willow.pin.json                   the pin: Willow's commit and every file of what runs, by SHA-256
registry.py                       the registrar's signed list of whose key is whose: open, bind (for a time, too), renew, revoke, who
addons.py                         the catalog read from Willow's cards, the signed policy, and a person adding an add-on by their seal
runtime.py                        a person's install: start, bring, ask, run, suggest, receive
base.json                         the work base: what everyone runs and what a person may add, each with its reason
scene.py                          the whole story with made-up people: a registry, packages sent, a key rotated and revoked
forge_check.py                    asks Willow's forge each example's questions and says which reach their add-on
tools/noise.py                    how much a box serves for questions it can't answer (the half rule)
tools/trial.py                    asks a trial's frozen questions of a box and scores them by the trial's own rule
trials/law-firm/questions.json    the law firm trial's questions, hit rule and tools, frozen before any was asked
trials/law-firm/files/henley/contract/draft-1.md made up: a file of Harrow & Vale's, for the law firm trial
trials/law-firm/files/henley/contract/draft-2-sent.md made up: a file of Harrow & Vale's, for the law firm trial
trials/law-firm/files/henley/engagement-letter.docx made up: a file of Harrow & Vale's, for the law firm trial
trials/law-firm/files/henley/mail/2026-01-20-enquiries.eml made up: a file of Harrow & Vale's, for the law firm trial
trials/law-firm/files/henley/mail/2026-01-27-reply-on-track.eml made up: a file of Harrow & Vale's, for the law firm trial
trials/law-firm/files/henley/mail/2026-02-03-indemnity.eml made up: a file of Harrow & Vale's, for the law firm trial
trials/law-firm/files/henley/mail/2026-02-05-client-on-dates.eml made up: a file of Harrow & Vale's, for the law firm trial
trials/law-firm/files/henley/mail/2026-02-17-easement-again.eml made up: a file of Harrow & Vale's, for the law firm trial
trials/law-firm/files/henley/notes/2026-01-12-file-note.md made up: a file of Harrow & Vale's, for the law firm trial
trials/law-firm/files/marsh/attendance-note.md made up: a file of Harrow & Vale's, for the law firm trial
trials/law-firm/files/okafor/brief-draft.md made up: a file of Harrow & Vale's, for the law firm trial
trials/law-firm/files/okafor/deadlines.ics made up: a file of Harrow & Vale's, for the law firm trial
trials/law-firm/files/okafor/deposition-of-Gareth-Pell.txt made up: a file of Harrow & Vale's, for the law firm trial
trials/medical-practice/questions.json  the medical practice trial's questions, hit rule and tools, frozen before any was asked
trials/medical-practice/files/complaints/2026-03-04-complaint-letter.md made up: a file of Fernhill Family Practice's, for the medical practice trial
trials/medical-practice/files/complaints/2026-03-06-acknowledgement.eml made up: a file of Fernhill Family Practice's, for the medical practice trial
trials/medical-practice/files/complaints/2026-03-20-meeting-notes.md made up: a file of Fernhill Family Practice's, for the medical practice trial
trials/medical-practice/files/complaints/2026-04-02-response-letter.md made up: a file of Fernhill Family Practice's, for the medical practice trial
trials/medical-practice/files/logs/fridge-temperatures.csv made up: a file of Fernhill Family Practice's, for the medical practice trial
trials/medical-practice/files/logs/stock.csv made up: a file of Fernhill Family Practice's, for the medical practice trial
trials/medical-practice/files/patients/elena-voss/2026-02-10-consultation.md made up: a file of Fernhill Family Practice's, for the medical practice trial
trials/medical-practice/files/patients/milo-voss/2026-03-09-immunisation.md made up: a file of Fernhill Family Practice's, for the medical practice trial
trials/medical-practice/files/policies/chaperone-policy.md made up: a file of Fernhill Family Practice's, for the medical practice trial
trials/medical-practice/files/policies/infection-control.md made up: a file of Fernhill Family Practice's, for the medical practice trial
trials/medical-practice/files/rota/march-rota.csv made up: a file of Fernhill Family Practice's, for the medical practice trial
trials/medical-practice/files/staff/registrations.csv made up: a file of Fernhill Family Practice's, for the medical practice trial
trials/closed-site/questions.json       the closed site trial's questions, hit rule, no-network rule and tools, frozen before any was asked
trials/closed-site/files/drive/config/service.env made up: Kestrel Systems' drive, for the closed site trial
trials/closed-site/files/drive/docs/change-log.md made up: Kestrel Systems' drive, for the closed site trial
trials/closed-site/files/drive/docs/receiver-design.md made up: Kestrel Systems' drive, for the closed site trial
trials/closed-site/files/drive/docs/security-plan.md made up: Kestrel Systems' drive, for the closed site trial
trials/closed-site/files/drive/incoming/telemetry_helpers-0.3-py3-none-any.whl made up: Kestrel Systems' drive, for the closed site trial
trials/closed-site/files/drive/project/requirements.txt made up: Kestrel Systems' drive, for the closed site trial
trials/closed-site/files/drive/project/web/node_modules/esbuild/package.json made up: Kestrel Systems' drive, for the closed site trial
trials/closed-site/files/drive/project/web/node_modules/lodash/package.json made up: Kestrel Systems' drive, for the closed site trial
trials/closed-site/files/drive/project/web/package-lock.json made up: Kestrel Systems' drive, for the closed site trial
trials/closed-site/files/drive/src/telemetry/ingest.py made up: Kestrel Systems' drive, for the closed site trial
trials/closed-site/files/media/logs/build-server.log made up: Kestrel Systems' carried-in media, for the closed site trial
trials/closed-site/files/media/osv/TRIAL-2026-0001.json made up: Kestrel Systems' carried-in media, for the closed site trial
trials/closed-site/files/media/osv/TRIAL-2026-0002.json made up: Kestrel Systems' carried-in media, for the closed site trial
trials/closed-site/files/media/sbom/kestrel.spdx.json made up: Kestrel Systems' carried-in media, for the closed site trial
trials/closed-site/files/media/scans/console.sarif made up: Kestrel Systems' carried-in media, for the closed site trial
trials/closed-site/files/media/top-packages.txt made up: Kestrel Systems' carried-in media, for the closed site trial
docs/OPEN.md                      what isn't done, and what waits on Willow
docs/TRIAL-software-company.md    the software company example run end to end on Willow's own repo
docs/TRIAL-law-firm.md            the law firm example run on a made-up firm's files, its questions frozen first
docs/TRIAL-medical-practice.md    the medical practice example run on a made-up practice's files, homestead-health beside
docs/TRIAL-closed-site.md         the closed site example run on a made-up site's files, with no network at all
examples/README.md                the examples by kind of business, and what to know before using one
examples/questions.json           each example's questions, and the add-on each should reach
tests/test_addons.py              the catalog, the policy, local first, and adding by seal
tests/test_registry.py            the registry's rules
tests/test_runtime.py             start, bring, ask, run, suggest, receive
tests/test_forge_check.py         forge_check reads a forge report, and every question names its example's add-ons
tests/test_files.py               holds FILES.md to the folder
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
