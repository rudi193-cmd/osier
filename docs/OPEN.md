# Open

What the registry doesn't do yet, and what an organisation needs that isn't
here. Each is a question for the owner before it is built.

## The registry

- **It sits beside `share`, not in it.** `share receive` still says only how
  often a key's packages held on your own chain. Whether the registry's
  answer belongs in `receive` (a Willow add-on that uses `share`) or stays
  a product of its own is a decision, not a build.
- **A registry cut short, to a reader who never saw it whole.** Each row
  is signed and chained, so an edited or dropped row fails `check`; rows
  cut off the end don't, exactly as with a box's record (Willow's
  LIMITS.md, and `tip-pin`). Since 2026-12-05 a reader keeps what they
  have seen (`--seen`, and `receive` keeps it beside the install), so a
  registry shorter than that, or gone another way, doesn't hold. A reader
  who never held the longer one still can't tell: for that the registrar
  publishes the tip somewhere else, which isn't built.
- **How a reader gets the registry and the registrar's key** is not said.
  The registrar's key is the one trust: met once, out of band.
- **The registrar's own key can't be rotated.** A new registrar today means
  a new registry.
- **When a revoke counts.** A layer's time is its sender's own clock. A
  package signed after a revoke can claim an earlier time; `share witness`
  pins a sender's record by what others kept, and could say more.
- **willow-gate's `agent_keys.json`.** The registry holds the same binding
  `MessageVerifier` does. Writing one from the other, so agents on the bus
  and people in willow are named by one list, is untried.
- **Who may be registrar.** Willow's constitution reserves minting an
  identity to the Operator Key (CONST-I.3). Here the registrar is whoever
  holds the identity that opened the file.
- **More than one organisation.** Two registries, each with its own
  registrar, meeting is federation, which the constitution reserves
  (Article XIII).

## The add-on list

- **`runtime.py bring` runs from it** (2026-12-01), in place of a table;
  Model-Context-Provider now reads its readers from their cards the same
  way (2026-12-05), and shows `lacks` as `ask` does here. A box `start` made always has a pile
  to mirror into; one laid elsewhere with only `--from` is refused. A
  reader's own extra options (sms's `me` and `tz`) aren't passed yet.
- **`start` reads several folders** (2026-12-05), each where it is kept
  (`--from NAME=FOLDER`). It refused them from 2026-12-02, when `share
  send` and the base's `digest`, `coming-up`, `pii-audit` and
  `stale-answers` stopped on `kernel.folder`. Willow fixed that the same
  day (#383, 02494ce3, already in the pin): of the 209 add-ons Willow runs
  on a box, 208 read a box of two places, and `instruction-files` refuses
  it in plain words, asking for one folder, since an agent starts in one.
  Willow's issue #383 is still open.
- **The registry's verdict isn't on the record.** `share` writes its
  `received` row; whose the key was, by the registry, is printed only.
- **The registry's own homecoming.** The registrar's updates reach each
  install however they are carried, and are checked here (signed and
  chained); a copy cut short below what this install has seen is caught,
  one cut short before it saw the rest is not.
- **`start` makes no tip-pin.** It says to, but where a record's end is
  written, out of this machine's willow's reach, is the site's to choose.
- **Handing an install out.** `start` runs on the person's machine with the
  policy and the registrar's key in hand; how those reach them (and a
  pinned Willow, across a gap) is the site's, not built here.
- **The base is enforced by `ask`** (2026-12-02): it answers only while
  every add-on in the base holds, and puts what prints through `privacy`.
  The pages (`digest`, `todo` and the rest) are still run by their own
  command lines, which don't check the install.
- **`people` and `pii-audit` on work files.** `people` knows a name by
  what the files do with it ("Dana tells", "met Dana"), so a name only in
  an email's From line or a meeting's title isn't found; `pii-audit` lists
  checked numbers only, never a phone number (`privacy` withholds those).
- **Taking an addition back.** A person can add; there is no way yet to set
  an addition aside (it would go as `retire` does: a proposal, sealed).
- **A changed policy.** An addition the policy no longer allows is said as
  that, and left out of `readers`; a new policy for a new Willow commit
  means every addition's pin moves, which nothing here does yet.
- **Readers that can't be listed by their card.** Eleven of the 98 reader
  cards give no `mirror` command (git-history, agent-transcript,
  codebase-memory and others run another way, and three go online); they
  can be in a policy, but `readers` won't run them by a guess.
- **Add-ons that need a package** (`pdf`, `ocr`, `sheets`) are listed with
  what they need; installing it is not this list's job.
- **Online add-ons** (a live Gmail or Drive, not an export) are refused by
  default; the admin's `--let` takes one, with its reason.

## Speed

- **`runtime.py` runs the fast path**: readers through parallel-read, the
  index kept by index-cache, each question the kernel's bite from it.
  `pile-serve`, `pile-store`, `pile-build`, `pieces`, `fair-merge` and
  `ripgrep` are allowed by default, not in the base, until something runs
  them: a hook asking on every prompt is where pile-serve would count.
- **An index holds the folder's text.** It is as private as the files; it
  belongs where the box is, mode 700, and never in a shared folder.
- **`pile-serve` answers one connection at a time**, on a socket only its
  owner can open: one person, one machine, by design.
- **`ripgrep` needs the `rg` program**; the base lists it, installing it is
  not this list's job.
- **A policy made before this commit** pinned an add-on's own files only;
  it now pins what the add-on loads too, so such a policy's pins no longer
  hold and it is made again.

## A regulated or closed site

Questions for whoever runs one, none answered here:

- **FIPS 140.** Seals are HMAC-SHA256 (Python's `hashlib`, so the
  system's OpenSSL, which can run in FIPS mode) or Ed25519; `share`'s
  Ed25519, which the registry and the policy sign with, is Willow's own
  pure-Python code, not a validated module.
- **Records kept unalterable** (SEC 17a-4's WORM, for one). A record is a
  hash chain, so an edit is seen, but a chain cut short at its end isn't
  (Willow's LIMITS.md, `tip-pin`); copying it to write-once storage is the
  site's.
- **Bringing Willow in.** `willow_pin.py` makes its copy from a local git;
  across a gap that is a git bundle carried in, and `check` holds every
  file to its SHA-256. `follow` fetches, and has no place there.
- **Markings and need to know.** One willow per person keeps a folder to
  whoever could read it; a passage carries no marking of its own, and
  `share` would carry an answer to anyone its sender chooses.
- **The index holds the folder's text** (`BOX.runtime/index`, mode 700):
  it is classified as the folder is, and wiped with it.

## A model of the site's own

- **Examining it before it is trusted.** Willow's `model-exam` marks a model
  against the answers the person sealed, the right test for a model
  trained for the work; its card says it reaches "the endpoint you
  configure", so a policy refuses it. A mode held to this machine (as
  `local-model` holds its URL), or through `in-process`, is Willow's to add.
- **A model behind a local server** (`local-model`, Ollama or llama.cpp) is
  allowed, but what weights the server loaded can't be seen from here;
  `weights-pin` before the server starts is the operator's step. Only
  `suggest`, through `in-process`, is held to the policy's pin.
- **What is let through isn't checked at run time.** `--let` records the
  admin's reason (an assistant pointed at the site's own model server, say);
  nothing here can see where that assistant actually sends.
- **Training.** The sealed answers on people's records are what a site's
  model would be trained and examined on; taking them out for that is a
  question of whose they are, not built here.
- `in-process` needs llama-cpp-python, so it is allowed, never in the base.

## The rest of an organisation

Found reading Willow's cards on 2026-12-01; none built here.

- An answer set aside with `retire` is still served by the kernel; that is
  the kernel's to change.
- No suggestion names its `model-card` yet, so `sent-log` can't say which
  model a passage went to by an attested card.
- No reader for SharePoint, OneDrive or Google Drive exports; `confluence`
  and `teams` are planned. `slack` and `notion` stop at 20,000 members and
  5 MB a member.
- `privacy` and `pii-audit` miss names, addresses and diagnoses.
- `kart` needs bubblewrap, which Ubuntu 24.04 holds behind AppArmor.

## Permissions and sharing, against Box (2026-12-12)

Written reading the README, this page and the pinned Willow's `share` card,
beside Box's model (folder roles with inheritance, shared links with
passwords and expiry, classification labels with policies, search and AI
trimmed to what the asker may see). Box's side is from what is known of the
product, not a fresh look. None of this is built.

What osier does instead of permissions: there is no shared box, so who may
see what is where a person's files are, and nothing is trimmed at query
time. Between people only a sealed answer travels (text, reason, citations by
fingerprint and place, never passages or files); the registry says whose a
key is and can revoke it; `share send` refuses an answer, reason or note
that `privacy` would withhold.

Where Box is ahead:

- **Groups and roles.** A package is `--for KEY`, one person. Sending to a
  team is one package each; there is no group, and nothing like a manager
  seeing a team's. A group could be a set of keys in the registry.
- **Take-back and expiry.** A package can't be taken back and doesn't
  expire. `revoke` stops a key being trusted from then on; it unsends
  nothing.
- **Confidentiality in transit.** The `share` card describes signing and
  layers, not encryption (a search of its README and `share.py` for
  "encrypt" found none), so a package for one person can be read and checked
  by anyone holding it. Fine for a drive handed over; not for mail. This is
  Willow's `share` to change, not osier's.
- **Labels.** Nothing marks an answer internal, confidential or HR.
  `privacy` catches shapes (keys, emails, numbers), not sensitivity, and
  misses a street address or a bare name.
- **Outbound policy.** The signed policy says which add-ons run, not what may
  leave or to whom. Box's classification policies do that.
- **Audit across people.** A record shows what its owner sent; there is no
  view across an organisation (same gap as "the registry's verdict isn't on
  the record", above).

Where osier is ahead: a person's willow can only leak what they could
already read, nothing sits in a service that could hold the wrong
permissions, and every hop is signed with a row on both chains.

The cheapest next step that fits the design is an outbound policy in the
registrar-signed policy: which registered names or groups an install may send
to, the label an answer must carry, and `send` (or a wrapper here) refusing
otherwise. It needs no new transport and no change to the kernel. Encryption
to the recipient's key comes after, in Willow. Each is a question for the
owner before it is built.

## Metadata templates and extraction, against Box (2026-12-12)

Written reading the cards for `amounts`, `invoices`, `log-kit`, `csv-rows` and
`route` in the pinned Willow, and what an index row holds, beside Box's model
(templates of typed fields attached to a file, filled by hand, by rule or by
Box AI, applied by folder; search and rules on field values). Box's side is
from what is known of the product, not a fresh look. None of this is built.

What osier has: an index row holds the passage, its file and line, and a
parsed date, so the date is the only field the kernel knows. Beyond it are
extractors per kind, each in code: `amounts` (every sum with its currency,
date and line), `invoices` (ledger rows matched to payments by number alone),
`csv-rows` (a passage per row, the header kept), `log-kit` (a short spec of
words, kinds, a value and a period), and `route`, which sends "who owes me
money" to the step whose job it is. They take only what the text says: no
currency converted, `100,00` and `1.995` never guessed, a sum with no date
marked undated, every value with its line.

Where Box is ahead:

- **A template a person defines.** `log-kit`'s spec is the nearest, but it is
  Python and made for dated counts and sums. Nothing lets a non-programmer
  say "contract: party, renewal date, value".
- **Fields kept with the document.** Nowhere holds them: the index is rebuilt
  from the files, and nothing here writes into a person's files.
- **Queries on fields.** Nothing filters or sorts across files by a value,
  apart from the date.
- **Extraction by meaning.** The cards match text and patterns. Nothing reads
  "renews each January" and fills `renewal_month`. Local models are in the
  allowed list; nothing uses one to fill fields.
- **On arrival.** Extraction doesn't run when `bring` adds a file.

Where osier is ahead: every value points to a line a person can open, it is
deterministic and runs offline, and it leaves a field empty rather than
guess, which an AI extractor that returns a plausible value for a field the
document never states does not.

The cheapest next step is a `fields` add-on in the spirit of `log-kit`, with
no model:

- **The spec** is a plain file of named fields, each with a type (date,
  amount, text, list) and a rule (the label before a colon, a pattern, the
  words nearby).
- **The output** is one row per document, each value with its `path:line`; a
  missing field stays empty.
- **It lives** in a table in the box beside the index, so the files are never
  touched, and is rebuilt at `bring`.
- **A small filter** over that table (`renewal < 2027-03 and value > 50000`)
  gives the queries.

A second step: a local model proposes a value, kept only if it appears
verbatim in the passage it cites. That is the bridge to citations. Whether
pattern rules are enough on real contracts is not known; a contract-like
demo folder would show it. Each is a question for the owner before it is
built.

## Citations, against Box (2026-12-12)

Written reading the cards for `stale-answers`, `retire`, `why-not` and `share`
in the pinned Willow, and a real `tools/find.py` answer, beside Box's model
(Box AI writes an answer in its own words with references to the source
documents, sometimes to a page). Box's side is from what is known of the
product, not a fresh look. None of this is built.

What osier has: the served passage is the answer, so it can't say more than
the file does and no model is involved. It prints with its place
(`Mail/Inbox/2026-10-02 Your appointment has been cancelled.eml:19`) and its
score. A passage's id is the SHA-256 of its text and an approved answer cites
passages by it, so a citation is exact. `stale-answers` finds approved
answers whose cited passage has changed or gone, `retire` proposes setting
each aside for the person's seal, `why-not` says why an empty answer was
empty, and a `share` package carries each answer's cites by fingerprint and
place, never their text.

Where Box is ahead:

- **A span, not a line.** A citation is a file and a start line. It doesn't
  mark the phrase that holds the answer, nor a PDF's page or a deck's slide.
- **A link that opens at the spot.** Osier prints `path:line`.
- **An answer in the person's own words** across several documents. An
  extractive answer is faithful but returns whole passages, and nothing here
  synthesises one and keeps its citations honest.
- **Staleness is found only when asked.** `stale-answers` runs on request;
  nothing checks at `ask` time that a served approved answer's source is
  still there.
- **A receiver can't open the source.** A package cites by fingerprint, so a
  colleague confirms a passage only if they already hold the file. That is
  the privacy choice (only sealed answers travel), not an oversight.

Where osier is ahead: a cited answer can't disagree with its citation, drift
is detectable exactly, and a question the files can't answer gets a reason
and not a confident guess.

Cheapest next steps, both without a model:

- **Span-level citations.** The index has line numbers already; add the
  character span of the matched words, and the page or slide where a reader
  knows it, so `find.py` can print "line 19, characters 24-36". This is the
  readers' and the index's, not the kernel's.
- **A check at `ask` time** that an approved answer's cited hashes are still
  in the index, said on the line when not.

A bigger one: a local model drafts a sentence and each clause is kept only if
it traces to a quote that appears verbatim in a cited passage. It is the same
verbatim check proposed for `fields` (see above), so the two could share one
piece of code. Whether a model's draft is worth the extra step over the
passage itself is not known. Each is a question for the owner before it is
built.

## Audit and retention, against Box (2026-12-12)

Written reading the cards for `tip-pin`, `record-history`, `sent-log`,
`stale-answers` and `retire`, Willow's `LIMITS.md`, and the notes above on a
regulated site, beside Box's model (an organisation-wide event stream with
reports and alerts, retention policies that keep then delete, legal holds,
discovery across people). Box's side is from what is known of the product,
not a fresh look. None of this is built.

What osier has: a record per person that is a hash chain, so `verify` finds
an edit or a row removed from the middle and `tip-pin` finds one cut short or
re-hashed (if the pin is kept out of the writer's reach); `share` packages
that hold part of the sender's chain in the receivers' hands; a record that
keeps fingerprints and places, never words, so `record-history` can read it
out without leaking content; `sent-log`, which says which passages went to
which model and where; and `stale-answers` with `retire`, which find an
approved answer whose source moved and propose setting it aside for the
person's seal.

Where Box is ahead:

- **Audit across an organisation.** Each record is on its person's machine and
  nothing collects them. An admin can't see that one install asked 400
  questions overnight, or that a record shrank.
- **Retention by rule.** A record only grows. An approved answer stands until
  a person retires it. Nothing expires an answer, an index or a received
  package.
- **Legal hold.** Nothing can freeze a file: a person's files are theirs and
  nothing here writes into them. A hold here could only detect a change.
- **Discovery across people.** One willow per person has no shared index to
  search, so "search everyone's files" has no answer.
- **Anomaly detection and alerts.** None.
- **Where a pin is kept.** `start` makes no `tip-pin` (above); the site
  chooses.

Where osier is ahead: tampering is detectable by anyone holding a pin or a
package, the trail holds no content, "what went to a model" has an exact
answer, and erasing is simple, since the record holds fingerprints and not
words and the index goes with the folder.

Cheapest next steps, in order:

- **An audit digest.** Each install sends its registrar a small signed
  summary through `share`: the record's length and tip hash, and counts of
  asks, approvals and what was sent out. That fills the pin's place and lets
  the registrar see activity and a record that shrank, with no words.
- **A hold as a policy item.** The signed policy lists fingerprints or paths
  that must stay, and a page reports which are changed or gone by the same
  hash check as `stale-answers`. It detects and can't prevent; it should say
  so.
- **Retention as proposals by age.** The policy sets an age, and answers or
  index parts past it are proposed for retirement, each sealed by the person,
  so nothing here seals for them.
- **Discovery as a request.** The registrar sends a signed question; each
  install answers from its own files and the person seals what goes back.
  It is the sealed-answer path run the other way and keeps one willow per
  person, but it changes who may ask whom, so it is the owner's decision
  before anything else here is.

## The forge and the examples' questions

Found 2026-12-02 by `forge_check.py` over `examples/questions.json`. Waiting
on the forge work in progress elsewhere, not built here. At Willow `main`,
18 of the 56 questions reach their add-on. With the 45 words lines on
Willow's `ccr-6c0068f2-8upbin` branch, 41 do. That branch is pushed, with no
pull request yet.

- **A card whose name has a hyphen** can't be named on the right of a words
  line: the kernel splits a hyphen into two words, and a line it refuses
  drops the whole list. The forge reached play-odds, lines-veils,
  carry-sheet, quote-check and ci-why from no word, only as close guesses.
  The forge read a list the kernel refused without saying so; that silence
  is the forge's to look at too.
- **Phrases a word can't carry:** "in date order" (timeline), "bill of
  materials" (sbom), "screen reader" (a11y-check), "how sure we are"
  (forecasts). These belong in the forge's phrase table (`NAMES` in
  `adapters/deps/forge/suggest.py`).
- **Words already taken:** "missed" means a search that found nothing, so
  "who missed two sessions" never reaches attendance. "promised" names todo,
  so a broker's promise to a client becomes a to-do list. "books and
  records" reaches `books` (Kindle highlights). "against" in "statements
  against the budget" reaches the pull-request card `against`.
- **Questions that name nothing:** "draw a winner" (dice-tower), "when did we
  change the retry limit" (git-history), "which files changed when nobody
  edited them" (fixity).

When the forge work lands, rerun `python forge_check.py --willow CHECKOUT`
against it and fold these in.

## From the software company trial

See [TRIAL-software-company.md](TRIAL-software-company.md).

- Source code is in a box only as its comments, so risky-code and
  secrets-audit audit comments.
- A question about something the files don't hold can still get passages
  that share half its words; see "The half rule", below.

## The half rule

Measured 2026-12-02 on the software company trial box (17,443 passages):
20 questions the repo can't answer, and 10 it can.

- **14 of the 20 it can't answer still got passages**, marked `populated`
  like a real answer. Each one checked holds exactly half the question's
  content words, by the kernel's own matching: the rule works as written.
- **The half is the ordinary words.** "get", "new", "go", "down", "days",
  "call", "next", "start", "run" and "version" count as content words, and
  stems reach wide ("third quarter" holds "two thirds … three quarters").
  The word left out is the one that mattered every time: revenue,
  kubernetes, laptop, vacation, payroll.
- **Rare words already weigh more in the order** (`rank` scores 1/df), but
  the threshold counts every word alike, so a passage holding the two
  commonest of four words passes.
- **Of the 10 it can answer, the right passage came first 9 times** and was
  served every time; most real answers came with two passages of the same
  noise after them.
- The repo is near the worst case: Willow's cards talk about invoices,
  customers, payroll and cars on purpose.

**Done here:** each passage `ask` prints carries `lacks`, the question's
words it doesn't hold, so the miss is said. Nothing served changes.

**Not done here, as it is the kernel's (and the maintainer's) to decide:**
a stricter threshold, such as a passage having to hold the question's
rarest word, or half the weight (by 1/df) instead of half the words. It
would change what the kernel serves for everyone. Its test is the numbers
above: fewer of the 20 served, and the 9 of 10 kept. AGENTS.md forbids
loosening the rule for recall. Tightening it is a decision for Willow, not
for this repo. `python tools/noise.py BOX` measures it again.

## The grove: tiers, and what pins to what

Talked through 2026-12-08, and still being settled by the owner: nothing
below is built, and nothing here moves until it is. Willow keeps all of
its add-ons; nothing is carved out of it. Things grow from it, a grove:

```
Willow: the kernel and every add-on
 └─ osier: runs any personal thing
     ├─ specialty stacks: one per kind of folder (an archive, intake,
     │   a choir, a smallholding, work …)
     │   └─ sub-stacks: one very specific project each (NASA, the
     │       Squirrel, a county historical society …)
```

**What the houses share, counted 2026-12-08** from the base files of
NASA (nasa-archive), the Squirrel and the Intake Desk in safe-app-store,
against osier's base.json:

- **All three: 21 add-ons.** 7 are in osier's base (people, privacy,
  digest, why-not, batch-ask, index-cache, stale-answers); 14 are not:
  consent-register, place-names, interview-prep, timeline, first-mention,
  fuzzy-dates, nicknames, on-this-day, contradictions, kept-clash,
  what-changed, box-health, persona-card, seals-waiting.
- **NASA and the Squirrel only: 14 more**, the keeping and the telling:
  backup, fixity, format-rot, three-two-one, restore-drill, ro-crate,
  turns, narrator-review, memoir, print, fuzzy-people, duplicates,
  clauses, json-paths.
- **One house each:** gather and web-pages (NASA), family-tree (the
  Squirrel), claim-check (the Desk).
- **What every house drops from osier's base: 10** (office, mail,
  calendar, minutes, todo, decisions, indexed-bite, pii-audit, retire,
  secrets-audit); the Desk drops 5 more.

So the archive is a specialty stack in all but name: the 21 and the
keeping set, with NASA and the Squirrel as its sub-stacks, and a county
historical society (Seward County, Nebraska) the general case of which
each is one house. The Desk shares the archive's 21 and none of its
keeping: its own specialty stack (intake, in front of the archive), or a
sub-stack of the archive. **The owner's call.**

**What doesn't fit the shape yet:**

- **osier's base is written for work**, not for any personal thing: its
  `about` says "what everyone at work uses", and it leads with the 10
  every house drops. At the top, its base may want to be the general
  personal set, and work a specialty stack beside the archive.
- **Bases don't layer.** `--base` names one whole file, so each house's
  base is complete on its own and the middle tier exists only as copied
  lines, each house's reworded ("a member's archive", "the family's
  archive"). Two ways: (a) the specialty stack ships its base, each house
  keeps its own whole file, and a check holds that the shared add-ons
  match (no osier change; each house keeps its wording); or (b) osier
  lets one base extend another, so a house lists only what it adds (less
  copying; a change here, and the house takes the specialty's wording
  unless it says its own line). (a) is cheaper first.
- **Each tier would pin the one above**: a sub-stack its specialty stack,
  a specialty stack osier, osier Willow. Today the houses pin osier
  directly.

**The pins as they stand (2026-12-08):**

```
Willow main 7df727e9 (newest; nothing pins it yet)
 ├─ 3c69b8dd ◄─ osier main 2db0c0c ◄─ NASA, the Squirrel, the Desk
 │                └─ provider.pin.json ─► Model-Context-Provider c66848ec
 ├─ 3c69b8dd ◄─ Model-Context-Provider main
 └─ f8e298ef ◄─ ratatosk (rat/), on Willow's branch ccr-5e837b98-2gc3sk
```

- Ratatosk alone is pinned off Willow's main, to a branch with no pull
  request. It is promoted in safe-app-store (its own repo, on PyPI as
  willow-ratatosk) and grows from Willow, not from osier.
- A Willow merge ripples down: osier and the Provider repin, then the
  houses. Willow squash-merges, so a pin to a branch's commit must move
  after the merge.
- **The pin tool is in three copies**: this repo's willow_pin.py, the
  Provider's, and ratatosk's rat/willow_pin.py (which adds `bundle`). The
  houses' osier.pin.json, checked by house_check.py, is the same job one
  tier down. One change ("pin what an add-on reaches") was made three
  times on 2026-12-08, on branches with no pull request yet. Where one
  tool should live is open: not osier (Ratatosk would come to depend on
  it), not Willow (the check would live in what it checks), not Ratatosk
  (an agent's runtime); perhaps its own small repo, each user pinning the
  tool's own hash. **The owner's call.**

**Show your stack (Willow #87) as the grove's map.** #87 collects stacks:
its seeds in Willow's stack/examples (choir, smallholding, teacher,
reporter, maintainer, foster …) are specialty stacks, and a stack posted
there for one choir is a sub-stack. stack-share pins each add-on's card
by its sha256 but says nothing of what a stack grows from. A line
"grows from: osier at a commit, the archive stack at a commit" would let
each comment on #87 name its parent, so someone with a historical
society's folder finds the archive stack and the houses grown from it.
That line is a Willow add-on change, to wait until the tiers settle.
stack-share prints only what was sealed, so a house's page comes from
its keeper's machine by their seal; posting on #87 is the owner's.

## The launch

Planned 2026-12-05. The steps that go outside (the release, the posts)
are the owner's to take.

- **Its home first.** osier, and Model-Context-Provider with it, move to
  an organisation once the owner is happy with them; the README, the About
  line and the posts are written for the new address, not this one.

- **A README for people who don't know Willow.** A draft leads with what
  osier is for a team (no central server, no file leaves a machine, only
  signed answers travel), a short "works with what you use" list, a quick
  look and a security FAQ. Before it goes in:
  - It keeps "The lines": AGENTS.md calls them the design.
  - Its quick look is the real command lines: `start --box --policy
    --registrar --key --pile`, `bring --box --reader --as --from`,
    `ask --box`, `receive --box --package`.
  - Rotation is `share rotate`; `registry.py add --replace` binds a name to
    a new key. The registrar's own key can't be rotated yet (above), and
    nothing moves signatures to another scheme, so the FAQ says neither.
  - "No dependencies" holds for Willow's kernel and the runtime, not the
    base: `ripgrep` needs `rg`, and `pdf`, `ocr` and `sheets` need packages.
  - The FAQ answer on quantum and lattice attacks cites nothing; it goes,
    or comes with its source.
  - Willow's link is https://github.com/willow-memory/Willow.
- **The repository's About line and topics:** "Local-first, cryptographically
  signed knowledge sharing for teams. Zero central server, pure Python
  3.9+." Topics: local-first, cryptography, ed25519, privacy, python,
  knowledge-management, zero-trust.
- **A 45-second terminal demo** of `start` → `ask` → `share` → `receive`,
  recorded from `scene.py` or the software company trial, above the fold.
- **Tag `v0.1.0`** and publish the release: the Python 3.9+ base and the
  0.2 s answer on 20,111 passages (the numbers in the runtime section,
  measured by `bench.py`).
- **Show HN, then r/selfhosted, r/privacy, r/Python and r/LocalLLaMA.**
- **What hasn't been tried yet** (2026-12-06), from a session that set up
  installs the way an admin would and ran awkward files through the readers
  (the findings are issues #8 to #14 and Willow #425 to #427). The posts
  and the demo above lean on parts of this:
  - **Anything past a seal.** Sealing is the person's, so the session
    stopped at the proposal: an add-on a person added (`pdf`), `share
    send`, `receive` and `who` on a real package, a key rotated, and
    `--seen` kept by `receive` were never run end to end. That is the
    second line, and the demo's `share` → `receive`; `scene.py` plays it
    with made-up people, which is the place to start.
  - **The organisation's own archive and the narrators.** `start
    --archive`, `refresh`, a narrator's grants and withdrawals at `bring`,
    and `provider` with the MCP door.
  - **Other systems.** Everything ran on Linux under Python 3.13. CI runs
    3.9 and 3.14 on Linux; nothing has run on Windows (its paths, a key's
    file mode) or macOS (decomposed file names, a disk that ignores case),
    or from zsh, fish or PowerShell with a space or an accent in a path.
  - **At once, and at size.** Two `bring`s at once, an `ask` while a
    `bring` runs, a disk that fills mid-mirror, and a pile past the 50,000
    files the key check was timed on.
- **Two or three case studies from `examples/`:** how a regulated team (a
  broker-dealer, a law firm) gets checkable answers without putting its
  files in one place.
