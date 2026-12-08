# Osier

Willow for work. An osier is the willow grown to be cut and woven: this is
[Willow](https://github.com/willow-memory/Willow) as an organisation uses
it. Each person keeps their own willow (their files, their record, their
key) on their own machine, and what passes between people is sealed
answers, never files. An organisation adds what it needs on top: a
registrar who says whose key is whose, a signed policy of which add-ons
everyone runs and which a person may add, and a runtime that answers fast
from what the install holds, on this machine, with no model required.

Built in the open, early: `0.1.0`, not yet released. What isn't done is in
[docs/OPEN.md](docs/OPEN.md). Every file is in [FILES.md](FILES.md).

## The lines

1. **One willow per person.** There is no shared box. Whatever a person's
   willow holds is what that person could already read, so who may see
   what is held by where the files are, not by a filter on top of them.
2. **Between people, only sealed answers travel,** by Willow's `share`:
   signed, checkable by whoever holds them, never the folder.
3. **Who a key belongs to is said by someone the organisation already
   trusts, and checked, never assumed.** That is the registry.

## The registry

`share` proves which key signed each layer of a package. It can't say whose
the key is ("a key is first met somewhere"). In an organisation someone
already vouches for who people are; [registry.py](registry.py) is their list,
signed so a reader can check it without trusting the file:

- a registrar (an IT desk, the operator) opens it with a `share` identity of
  their own, never a seal key, and binds names to keys;
- a name never moves to another key without `--replace`, and a key is only
  ever one person's (willow-gate's rule: a quiet swap is how an attacker
  installs their own key);
- a name is tidied and must be seen: empty, invisible-character and
  mixed-script names are refused, and so is one that only *reads the same*
  as a name already held, revoked or not ("ana", "Ana ", a Cyrillic "А"),
  so a look-alike can't take a key's place; registries written before still
  check, with a `note:` for each such row;
- `revoke` ends a key, with the reason, for someone who left;
- `add --outside WHAT` names a party outside the organisation (a supplier,
  an auditor, the bank) under the same rules, so a package from them reads
  as `Birchwood, outside (supplier)` and not as no one;
- a reader holds the whole file to the registrar's key, met once, and
  keeps how much of it they have seen, so a copy cut short to hide a
  revoke doesn't hold; and asks `who` of a package: for each layer, the
  registered name, by its signed rotations too, or *not registered*,
  *revoked* or *replaced*.

The registry follows willow-gate's `MessageVerifier` (a name bound to an
Ed25519 key, rotation only when said), signed and chained so the file
itself can be checked.

## The base, and what a person adds

Everyone starts from the same base, and adds what their work needs: mail,
Google's exports, Slack, Jira. [addons.py](addons.py) keeps that list, and
none of it is written by hand:

- **The catalog** is every add-on in the pinned Willow, read from its card:
  its line, role, writes, network, what it needs installed, its files by
  SHA-256, and for a reader the command its card gives.
- **The policy** is the organisation's, made before handing installs out,
  by the same registrar who keeps the registry: a base every install has,
  and the add-ons a person may add, each pinned by its files' hashes and
  signed. Nothing that goes online is taken, for now.
- **Adding** is the person's: `add NAME` proposes an allowed add-on at the
  kernel's door, and only their own seal adds it. The list then says what
  the install is made of, and `readers` gives a runtime the readers to bring
  files in with, in place of a table written in its code.

Decided 2026-12-01: the organisation sets an allowed list and a required
base; a person adds from the allowed list with their own seal; only
add-ons that stay off the network, for now.

## The work base

Decided 2026-12-02. [base.json](base.json) is what every policy starts from,
each add-on with its reason, all on this machine, nothing running, nothing
to install beyond Python:

- **the base**, what everyone at work uses: readers for office documents,
  mail and calendars; `privacy`, `pii-audit` and `secrets-audit`; the pages `digest`,
  `coming-up`, `todo`, `people`, `minutes` and `stale-answers`; `decisions`,
  `retire` and `why-not`; `share`, `tip-pin` and `backup`; `starter-words`; and the
  three the runtime runs to be fast, `index-cache`, `batch-ask` and
  `parallel-read`;
- **allowed by default**, for a person to add by their seal: readers for
  Slack, Jira, notes, PDFs and spreadsheets (the last two need a package),
  local models and what checks them (`in-process`, `local-model`,
  `same-way`, `weights-card`, `weights-pin`, `model-card`, `approved-only`,
  `sent-log`), `kept-clash`, and the speed add-ons nothing runs yet
  (`pile-serve`, `pile-store`, `pile-build`, `pieces`, `fair-merge`,
  `ripgrep`).

An admin offers more with `--allow`, moves one into the base with
`--require`, or names another file with `--base`. Played on a made-up
person's Word document, email and calendar invite: three questions each
answered across them, `digest` and `coming-up` found the review and the
deadline, and a phone number in the email was withheld from the answer.

On a box of 20,111 passages a question went from 1.75 s (a kernel bite) to
about 0.2 s from the kept index, the same passages. The catalog reads every
card's header but hashes only what a policy names; a policy of 40 add-ons
is made in 0.12 s.

## The runtime

[runtime.py](runtime.py) runs that path for a person's install:

- `start` makes the install the first time, from the organisation's
  policy: it lays the box with the kernel's own `init` (which writes the
  person's seal key; nothing here reads it), reads the person's folder
  where it is (`--pile`, never copied) or makes one beside the box for
  what `bring` mirrors, copies starter-words' list to edit, makes the
  person's `share` identity and prints its key for the registrar, records
  the install, checks the base, builds the index, and prints the next
  steps. About 0.3 s. A box already there is refused: laid again beside,
  never over.
- `receive` takes in an answer a colleague sent, by the Grove's homecoming
  rule (`docs/design/phone-homecoming.md` in willows-grove): the carrier
  is the person's, a thumb drive or a file sent to oneself, nothing is
  fetched, and nothing is trusted until it is checked here. `share` checks
  every layer and the chain and puts a `received` row on the record; the
  registry says whose each key is, or that it is no one's, or revoked.
  What that check found is kept beside the install
  (`registry-names.json`, public keys and names), for the Provider.

- `bring` runs a reader the install holds (the base, or one the person
  sealed, its files still the pinned ones) by the command its card gives,
  into `PILE/brought-in/READER-LABEL/`, several folders at once through
  parallel-read, then brings the box's index current. Nothing is picked
  from a table in the code: an add-on the person adds is a reader the
  runtime can run.
- `ask` first checks the install: the policy must check and every add-on
  in its base must still be its pinned files, or nothing is answered. When
  the base holds `privacy`, personal data and keys are withheld from what
  prints. Then it is the kernel's own bite answered from that index, in one
  program: the same passages, exit code and record row, so an answer can
  still be proposed and sealed. About 0.1 s on a small box, 0.2 s on
  20,111 passages. No model is in it.
- `run` runs any other add-on the install holds (todo, digest,
  secrets-audit, licenses, decisions…) by its card's command, checked as
  `ask` is (`start` names `secrets-audit` and `pii-audit` as the first
  to run, before anything leaves), with `--box` the install's and what it prints through privacy.
- Each passage `ask` prints says what it `lacks`: the question's words it
  doesn't hold. The kernel serves a passage holding half the words, which
  on a broad folder is often the ordinary half; `lacks` says so, and
  changes nothing served.
- `suggest` has a model suggest an answer, which waits for the person's
  seal: local first, in turn Willow's `in-process` (only weights the
  policy pins), a model server on this machine (`local-model`), and the
  cloud only when the person names it for the question and the registrar
  let it in with a reason (`openai-compatible`, `--let`). Each is given
  only what the bite served, in the house's voice when it has one.
- `interview` is Willow's `memoir` with the house's voice asking: one
  narrator, their own folder, a question at a time from the house's list,
  and one follow-up drafted to what they said, which goes in their list
  only by their own `keep`. No model drafts it until the narrator has said
  which may (`interview models --may none|local|any`, kept in their
  folder): with no say, none does, and `memoir`'s own list goes on. Their
  grants hold too: what they keep from the cloud or from every model is
  the stricter word, and the archive passages a follow-up is shown leave
  out every file kept from that model.
  Where the base has Willow's `interview-prep`, a list the person sealed
  from what they dropped in (`interview ask --questions
  BOX/written/interview-prep/<narrator>/questions.txt`) adds its new
  questions at the end of the narrator's list, once each; a list not
  sealed, or changed since, is refused, and nothing already there is
  written over.
- A narrator's answers come into the box only by their grant: `bring
  --as narrators` reads their folder beside the box, and only what a
  standing grant in Willow's `consent-register` lets out goes where the
  box reads, so nothing that asks it (`ask`, any model, the Provider)
  can serve the rest. A grant can wait on the narrator's death (`grant
  --after death`, and a `died` record the keeper seals): people die
  wherever an archive keeps their words. A story names others besides
  its teller, and each person it names holds it back until they have had
  their say: their own grant (`grant --as subject`), their sealed death,
  or the keeper's sealed word that it isn't about them (`not-about`).
  Where the narrator gave their grant somewhere else first (an Intake
  Desk's own consent chain), the desk's `.standing.json` beside its export
  says which files still stand, and a withdrawal there reaches the box at
  the next `refresh`, with no seal waited on.
  The keeper may list who the stories may be about, with every other name
  each goes by (`known`), so "Bud" or "my brother" holds a story too.
  A grant may keep its words from machines (`--not-to cloud`, or
  `assistants` for every model): the runtime keeps which files beside the
  box (`held-from.json`, made again at every bring and refresh), `suggest`
  asks no model that would be given them and says why, and the Model
  Context Provider reads the same list.
  `refresh` lets them in again by the grants as they stand, so a
  withdrawal reaches the box.
- `backup` is Willow's backup of the box with what the runtime keeps
  beside it, each copy checked; `provider` points
  [Model-Context-Provider](https://github.com/rudi193-cmd/Model-Context-Provider)
  at the box, by its pin (provider.pin.json), and starts nothing. It
  runs a copy of the pinned commit made from the Provider's git, as
  Willow is run, so the checkout beside it can be on any branch. It
  checks the registry first, as `refresh` and `start` do, and keeps what
  it found beside the box: the Provider, which can't check a registry
  itself, then says who sent each package by it.
  [bench.py](bench.py) times `ask` and says whether a change made it
  faster.

## The house

An organisation's own, beside its add-ons: a base file may say a `house`,
and the registrar's policy signs it with the rest, so every install runs
it and nothing here names an organisation:

- `mirror`: the archive every install takes in at `start --archive DIR`,
  by steps that are add-ons of the base, each run by its card's command
  (`{archive}`, `{work}` and `{to}` filled in), and takes in again at
  `refresh`, for an archive written in every day: swapped in only whole,
  and only when something was found;
- `voice`: a Willow persona card that `suggest` and `interview` speak in;
- `interviewer`: what that voice is told an interview is for;
- `questions`: the list `interview` starts each narrator with.

Eight houses in the
[SAFE App Store](https://github.com/rudi193-cmd/safe-app-store), each a
base file of this shape and each a different thing people do:

| House | What people do there | What its shape adds |
|---|---|---|
| NASA's archive | remember a scene | an organisation's archive, an oral history |
| The Squirrel | keep a family | an export of a tree, an elder's memories |
| Oakenscroll's Office | judge | the person's own ledger, refreshed daily; a weekly review; nothing leaves |
| kitchen-pudding | make | recipes read as kept; a cook's hands put into words |
| The Intake Desk | listen | only what consent let out; withdrawal reaches the box; no interview |
| The Nightstand | rest | nothing brought in: the box is the nightstand, worked by `run` |
| Field Notes | notice | a notebook as plain text; a small question a day |
| Private Ledger | mind money | statements in Willow's bank and budget shapes; a monthly look |

A house is kept where it lives, beside its archive, with no runtime code of
its own: its base file and what that names, `osier.pin.json` (this osier's
commit, and which file is the base) and its tests. `python house_check.py
DIR` is the check it is held to: osier at the pin, Willow at osier's, the
base made into a local policy, ruff, and its tests with `OSIER` set.

## Where it has to run

Decided 2026-12-01: think of a firm under SEC rules, or a closed site with
no way out; and 2026-12-02: those places can use a local model, or their
own small model trained for the task, and whether an assistant or anything
off the machine is used is the admin's call, local first by default. So:

- **A model on this machine, never one elsewhere.** Willow's own rule
  holds: a model only suggests, its suggestion waits on the person's seal,
  and its claim names the weights by SHA-256. The organisation pins the
  models it trusts in the signed policy, by their weights (`--models`, a
  weights card each), which is where a site's own small model, trained for
  its work, goes; `runtime.py suggest` runs no other. Searching stays the
  kernel's: a passage is served only when it holds the question's words.
- **Local first, the admin decides.** By default a card's `network` is
  `none` or `loopback`, and nothing that hands passages to an assistant (a
  hook or MCP server, `hands:` on its card) is taken: the hook can't see
  which model its assistant sends to. The admin may let one through by
  name with the reason (`--let`); the reason is signed into the policy,
  shown in every install's list, and written into the proposal the person
  seals. The base is always local.
- **Nothing to install.** The base needs Python and nothing else; an add-on
  that needs a program or package (`ripgrep`, `pdf`, `ocr`) can be allowed,
  for IT to install, never required.
- **Every file that runs is held to a hash.** `willow.pin.json` pins the
  Willow commit and each file the runtime runs; the policy pins each
  add-on and what it loads; a change to any is refused, not run.
- **Every question and every yes is on the person's record**, a hash chain
  `kernel.py verify` checks.

## Examples by kind of business

[examples/](examples/) holds thirteen starting stacks on the work base, each
add-on with its reason from its card: a broker-dealer, a law firm, a medical
practice, a closed site, construction, accounting, a training provider, a
software company, a research lab, a game studio, a game store, prize draws
and a forecasting desk. Each has the questions that business would ask, and
[forge_check.py](forge_check.py) asks Willow's forge whether they reach the
add-ons they should. [docs/TRIAL-software-company.md](docs/TRIAL-software-company.md)
is one run end to end on real files.

## Try it

You need Python 3.9+ and a Willow git checkout beside this folder (or
`WILLOW` naming one) that has the commit [willow.pin.json](willow.pin.json)
names. What runs is a copy of that commit, held file by file
(`python willow_pin.py check`).

    python scene.py --to /tmp/osier-scene   # the whole story, made-up people
    python addons.py catalog --role reads   # every reader the pinned Willow has
    python addons.py policy --to policy.json --id it.id --org "Calder & Pike"
    python runtime.py start --box ~/willow --policy policy.json --registrar KEY \
        --key ~/willow.key --pile ~/notes --registry registry.jsonl
    python runtime.py bring --box ~/willow --reader mail --as inbox --from ~/mail-export
    python runtime.py ask --box ~/willow when is the training deadline
    python runtime.py run --box ~/willow digest
    python runtime.py receive --box ~/willow --package ~/from-dana.pkg
    python check.py                         # the pin, the lint and the tests

The scene opens Calder & Pike's registry, sends a package between two
people, has an outsider send one, refuses a quiet rebinding, follows a
rotated key, revokes someone who left, and catches an edited copy of the
registry. Everyone in it is made up.

## Where it came from

- It began on 2026-12-01 as a playground called org-willows, beside
  Willow and Model-Context-Provider.
- [willow_pin.py](willow_pin.py) is Model-Context-Provider's, copied at
  `43786ff` unchanged, so the pin works the same way in all three
  repositories; [check.py](check.py) is its too, copied unchanged on
  2026-12-05, so a change is checked the same way in both.
- The registry's rules are willow-gate's `message_integrity.py` at `6f91cec`.
- The scene is shaped on Willow's `demo/johnson`.

What is left is in [docs/OPEN.md](docs/OPEN.md).
