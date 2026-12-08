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

## A proposal that cites nothing

From the toy-store trial ([TRIAL-toy-store.md](TRIAL-toy-store.md), finding
26), decided on 2026-12-08 as Willow's kernel's to change: a proposal citing
nothing should say so on purpose, and not be filed under the last bite.

- **What happens now.** The kernel's door takes exactly `{path, data, cites,
  claim}` and checks only that each cite was served by the last bite. An
  empty `cites` passes, and the proposal is filed under that bite's
  question (`bite_row`, then `bite_key` on the seal), a question it never
  used. Only the person's seal stops it.
- **Why it isn't built here.** It is the kernel's door, and so the
  maintainer's: the row's shape, `door()`, `propose` and `seal`
  (`proposed_under`) in `kernel.py`, the five ports (C#, Go, Java, Rust,
  TypeScript), the vectors, and the clause the door answers to
  (CONST-0-3), which an agent doesn't edit by hand. Nothing here changes
  `kernel.py` (AGENTS.md).
- **What has to be decided first:**
  1. How a proposal says it cites nothing on purpose: a field in the row (a
     fifth key, which every port's door must know), or a flag to `propose`.
  2. What a seal on one stands on, since `seal` refuses a proposal with no
     question to file it under: no question at all, a question the proposal
     names itself, or the person's own words at the seal.
  3. Whether an empty `cites` without that mark is then refused at the
     door, which would change what passes today for everyone.
- **Its test**, once decided: an uncited proposal without the mark is
  refused or said to be uncited; with it, it is filed under no bite, and
  `answers` (and `stale-answers`) never offer it as an answer to that bite's
  question.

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
