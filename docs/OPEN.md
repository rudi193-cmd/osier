# Open

What the registry doesn't do yet, and what an organisation needs that isn't
here. Each is a question for the owner before it is built.

## The registry

- **It sits beside `share`, not in it.** `share receive` still says only how
  often a key's packages held on your own chain. Whether the registry's
  answer belongs in `receive` (a Willow add-on that uses `share`) or stays
  a product of its own is a decision, not a build.
- **A registry cut short hides a revoke.** Each row is signed and chained,
  so an edited or dropped row fails `check`; rows cut off the end don't,
  exactly as with a box's record (Willow's LIMITS.md, and `tip-pin`). A
  reader should keep the highest row count they have seen, or the registrar
  should publish the tip somewhere else.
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

- **`runtime.py bring` runs from it** (2026-12-01), in place of a table like
  Model-Context-Provider's `BRING_IN`. A box `start` made always has a pile
  to mirror into; one laid elsewhere with only `--from` is refused. A
  reader's own extra options (sms's `me` and `tz`) aren't passed yet.
- **`start` refuses `--from`** (2026-12-02). On a box laid from several
  places, Willow's `share send` and the base's `digest`, `coming-up`,
  `pii-audit` and `stale-answers` stop on `kernel.folder` (52 add-ons call
  it; the Forge too). One folder is read where it is with `--pile`; more
  than one waits on Willow.
- **The registry's verdict isn't on the record.** `share` writes its
  `received` row; whose the key was, by the registry, is printed only.
- **The registry's own homecoming.** The registrar's updates reach each
  install however they are carried, and are checked here (signed and
  chained); a copy cut short at its end still hides a revoke.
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

## The law firm trial

Found 2026-12-02 (docs/TRIAL-law-firm.md); none built here.

- **A matter is only its folder's name.** Every answer that rested on
  "henley" or "okafor" did so through the passage's path. One box held all
  three matters, and nothing keeps an Okafor question from a Henley
  passage. This is the trial's evidence for the first item above.
- **`bring` can't read a matter's own folder**, since that folder is inside
  what the box reads; a Word file moved out to be brought lost its matter
  from its path, and with it the conflicting fee. Labelling the bringing by
  the matter (`--as henley`) brings it back. Whether `bring` should mirror
  from inside the pile, for readers whose originals the kernel can't read
  (a .docx), is a decision.
- **Saved emails and calendar files are read raw** when they sit in the
  pile, headers and `BEGIN:VEVENT` lines in the passages, for the same
  reason `mail` and `calendar` can't be brought there.
- **A draft and the evidence it quotes are one box.** quote-check and
  misquote found the brief's quotes in the brief.
- **A reference library in a matter's box crosses everything** (the
  homestead-law run in the trial): coming-up's 85 lines held the firm's 2
  deadlines, contradictions' 20 held its 1. Answers held, each crossing
  passage saying what it lacked; the date and comparison tools have no way
  to tell evidence from reference. One box per matter and one for
  reference, or a marking the tools read.
- **homestead-law has a matter model already**: a registry of matter types,
  instances with a jurisdiction each, and a rung on every field (L1 to L5)
  with one gate that serves by it. It is the shape the first item of "From
  an outside read" asks about, built for a household; whether Osier takes
  it is a decision.
- **The rest of homestead-affairs answers more of this page than any
  review did** (the trial's last table): a reference lane that takes no
  subject; a ceiling on what an agent may be served; egress only with a
  declared purpose; a decision proposed by one hand and ratified by
  another; a log head kept off the machine; counts withheld when they'd
  name someone. Each is set against its item there.
- **"will" is a small word to the kernel**, so "when was the will signed"
  asks only "signed". The kernel's list, and Willow's to weigh.
- Willow's add-ons, each with its case in the trial: quotes across a line
  break; contradictions missing the completion date and the fee; duplicates
  between two drafts; coming-up missing a date written in prose.

## The medical practice trial

Found 2026-12-02 (docs/TRIAL-medical-practice.md); none built here.

- **A box holds only what its holder may read, and nothing else enforces
  it.** "who can act as a chaperone" was served Elena Voss's consultation
  first, her name and diagnosis showing; privacy can't see either. Whether
  Osier's policy should say which folders a role's box may be laid over
  (a receptionist's never over the patients'), or that stays the practice's
  own care, is a decision.
- **Willow's add-ons**, each with its case in the trial: privacy labels an
  NHS number a phone number; pii-audit passes over a number that ends a
  sentence; renewals can't read an expiry kept as a column; a CSV's header
  row outranks the row asked about; "complain" and "complaint" don't meet.
- **A CSV in the pile is one passage**, the same refusal as the law firm's
  Word file keeping `csv-rows` out of the folder it lives in.
- homestead-health's subjects-before-records (an opaque id, the mapping
  behind the gate) is the shape a practice's notes, filed under the
  patient's name, don't have.

## The closed site trial

Found 2026-12-02 (docs/TRIAL-closed-site.md); none built here.

- **Nothing needed a network**, from signing the policy to the last tool,
  in a namespace with none. Local first holds on a closed site as built.
- **A password in an environment file** (`DB_PASSWORD=…`) was served in an
  answer; privacy and secrets-audit know a password only by its label.
  Willow's, and the first of the add-on fixes.
- **A CUI paragraph was served without its banner**, which is its own
  passage.
- An application's own log isn't a kind `logs` reads; a copy cut short
  counts toward 3-2-1, saying how far behind.

## Three trials, one question

The law firm served a Henley passage to whoever asked, the practice a
patient's diagnosis for a staff question, the site a CUI paragraph without
its marking. Each is the same gap: **nothing says who may read a passage,
so the box is the only wall**, and privacy can see numbers, not names,
diagnoses, matters or markings. Two ways, both open:

- **One box per need to know**: a matter, a role, a clearance. Works today;
  the policy could say which folders a role's box may be laid over.
- **A marking on what a box holds, and readers that refuse by it**:
  homestead-affairs' rungs and gate (the law firm trial's last table), which
  is Willow's to build, in the kernel's passages and the add-ons that serve
  them.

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

## From an outside read (2026-12-02)

A review of the repo, from another model, named four next moves. In our
words, with what each would touch:

- **More than one seal on an answer, and work kept to a matter.** A law
  firm's answer often needs a second person's yes, and a passage from one
  client's matter must not reach another's. Today a seal is one person's,
  and one willow per person is the only wall. Willow has `secure-sum`
  (threshold sharing among registered keys), but nothing that holds an
  answer until two named people have sealed it, and no matter on a
  passage or a box. Both are questions first: is a second seal a `share`
  layer, a policy rule (this kind of answer needs N of these names), or an
  add-on; and is a matter a box of its own (the wall we already have) or a
  marking inside one (which "Markings and need to know" above says a
  passage can't carry).
- **Model-Context-Provider as a door the policy governs.** Its MCP server
  hands passages to a client's model (`hands:` on the `mcp` and `mcp-lite`
  cards), so a policy refuses it unless the admin lets it through by name,
  with `--let`. A first-class door would mean the policy says which client
  and which model it hands to, and `sent-log` records it; the same gap as
  "What is let through isn't checked at run time" above.
- **Claims in the registry that end, and say what for.** *Ending is built*
  (2026-12-02): `add --until` and `renew`, and `who` says *expired* by the
  reader's clock. What a key is good *for* (one matter, one kind of
  answer) is not: it waits on what a matter is (the first item), and a
  label `who` prints is no wall unless something refuses by it. Still no
  shared box: a claim says whose a key is and what it may vouch for, never
  where anyone's folder is.
- **The trial pattern on the harder examples.** The software company trial
  (docs/TRIAL-software-company.md) found the half rule's noise and the
  lacks field. Law firm, medical practice and closed site are where the
  caveats already sit (privacy missing names and diagnoses; no markings;
  FIPS). Each needs a pile that looks like its work and is made up, since
  real case files and patient notes can't be used. *The law firm is done*
  (2026-12-02, docs/TRIAL-law-firm.md): 11 of 11 answerable questions right
  first, 5 of 10 unanswerable served something, and a made timeline that
  skipped privacy, fixed. What it showed about matters is under "The law
  firm trial" below. *The medical practice is done too*
  (docs/TRIAL-medical-practice.md): 9 of 12 right first, and a staff
  question served a patient's diagnosis; see "The medical practice trial"
  below. *And the closed site* (docs/TRIAL-closed-site.md): every step
  with no network at all, 10 of 11 right first, 1 of 10 unanswerable
  served; a password and a CUI paragraph served bare. All three trials
  end at one question, under "Three trials, one question" below.

None is built here. The review's own word was that Osier points the right
way but isn't yet what Willow makes possible for an organisation; these are
the places it named.
