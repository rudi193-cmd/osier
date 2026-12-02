# Trial: the law firm example, on made-up files

Run 2026-12-02. The firm, Harrow & Vale, and everyone in its files are made
up (`trials/law-firm/files/`: three matters, thirteen files). The questions,
the files each answer should come from, the hit rule and what each tool
should find were frozen in one commit (`9a97bef`) before any was asked,
after a dry run with every question replaced by nonsense served nothing.
The registrar is a stand-in made for the trial, and nothing was sealed.

    python tools/trial.py BOX trials/law-firm/questions.json

## What was done

1. `addons.py policy --base examples/law-firm.json`: 32 add-ons in the
   base, 27 a person may add.
2. `runtime.py start --pile DRIVE`: the box laid over a copy of the firm's
   drive, read where it is. The kernel reads the text files there itself,
   saved emails (`.eml`) and the calendar file (`.ics`) included, raw.
3. `runtime.py bring --reader office`: the engagement letter (a `.docx`).
   39 passages in all; the 21 questions took 3.4 s together.

## What it answered

**Questions the files answer: 11 of 11 had the right passage first.** The
quote in the deposition, who signed off the rota, the completion date in
the contract sent, the deposit the client agreed, the witness statement and
inheritance tax deadlines, the indemnity cap, the fee, who uses the farm
track, when the right of way was granted. Asked for Paul Marsh's phone
number, it served his attendance note with the number and his email
withheld by privacy, as the base promises.

**Questions the files don't answer: 5 of 10 were served something**, each
with its `lacks` saying the word that mattered (judge; stamp, duty; deed,
sign; salary), but one:

- "when was the will signed" was served the rota passage with **nothing
  lacking**. "will" is in the kernel's list of small words (it is a verb
  far more often than a testament), so the question was only "signed".
  For a probate practice the will is the subject.

## What the tools found

| Tool | Expected | Found |
|---|---|---|
| quote-check | the quote, in the deposition | the deposition, and the brief quoting it first |
| quotes, on the brief | one as written, one almost, one not there | 1 quote, and it was the text *between* two quotes: the brief's quotes run across line breaks |
| misquote | "would never change" is almost the deposition | "as written": the brief itself is in the box, so a quote is found in the draft that makes it |
| contradictions | completion date, deposit, fee | the deposit (£54,000 against £45,000); not the completion date (31 March against 15 April), not the fee (£3,200 against "3,400 pounds") |
| first-mention, easement | 12 January, our own note; the other side's first is 20 January | 12 January, and nothing about whose side: as expected |
| timeline, Henley | the Henley lines in date order | 75 lines, 15 undated, in order; every email address in it as written (see below) |
| scrub, the letter | without its author | creator, last modifier and created taken out |
| duplicates | draft 1 and draft 2 | nothing: clause 4 is the same 13 words in both, inside passages that differ |
| coming-up | 8 May, 22 June, 31 July | 8 May and 22 June from the calendar; not "due by 31 July 2026" in the attendance note |
| pii-audit | the phone numbers and emails | nothing, rightly by its card: it checks numbers with a check digit, not phones or emails |

## What it found, fixed here

- **A document `run` made skipped privacy.** `timeline --to` wrote the
  Henley timeline with every email address in it; only what `run` prints
  went through privacy. Now a document a card says it writes (`writes: to`;
  .md, .txt, .csv, .tsv, .html) goes through privacy where it lies, and the
  counts are said (here 15 emails and a phone). What isn't a document is
  left as made, and said: share's package is signed and an index is data,
  and rewriting either would break it.
- **`start` didn't list the add-ons that make files** (timeline, scrub,
  among them) as ones to `run`, though `run` runs them.

## What it found, open

- **A Word file can't be brought where it sits.** The engagement letter was
  in `henley/`, inside what the box reads, and `bring` refuses a folder
  there. It was moved out to be brought, and its mirror's
  path lost the matter: "what fee did we agree with henley" then served
  the file note's £3,200 alone, not the letter's 3,400. Bringing it
  `--as henley` puts the matter back in the path, and both fees come back
  side by side. Fixed since (see the rerun below): `bring` reads a matter's
  own folder when nothing the reader takes there is text the box reads
  already.
- **A matter is only a folder name.** Every hit above that rested on
  "henley" or "okafor" did so through the path. That is the wall this
  trial had, and it is no wall: one box holds all three matters, and
  nothing stops an Okafor question being served a Henley passage. See
  OPEN.md, "From an outside read".
- **Raw saved emails read as text** put headers in every passage (Date,
  From, To, Message-ID), and the calendar as one passage of `BEGIN:VEVENT`
  lines. `mail` and `calendar` would make them dated lines, but they are
  readers, and their files are inside the box's folder; the same refusal.
- **The draft checks itself.** quote-check and misquote search the box, and
  the brief is in the box. A firm's drafts and its evidence want to be told
  apart: two boxes, or the tool told which file is the draft. Willow's.
- **The rest are Willow's add-ons'**, each with its case above: quotes that
  cross a line break; the completion date and the fee in contradictions;
  duplicates between two drafts of a contract; a date
  in prose for coming-up; "will" as a small word.

## With homestead-law beside

Run the same day, at the owner's ask: a second box, laid beside the first,
of the firm's files and homestead-law (`homestead-affairs/homestead-law` at
`c0a40ff`: a household's own legal matters, custody, bankruptcy, workers'
comp, a grant, a venture), brought in with `markdown` (8 files) and
`code-comments` (29 files) under a policy that adds the two readers to the
law firm base. 1,690 passages, 39 of them the firm's.

**The firm's answers held**: 11 of 11 still right first. **The noise grew**:
7 of 10 unanswerable questions served something, from 5. Every passage that
crossed said what it lacked: "the limitation period for the Okafor claim"
was served homestead-law's records-retention rules, lacking "okafor"; "the
professional indemnity insurance" was served its country table, lacking
"indemnity" and "renew". "when was the will signed" again lacked nothing,
now from homestead-law's code ("signed 2027-01-05").

**Reference questions a firm asks**, which only homestead-law's docs could
answer: what legal professional privilege is in England, its own line,
first; how long a firm keeps case files, not the line that says (ABA Model
Rule 1.15's five years) but three table rows about who the controller is;
how long to contest a custody registration, passages about how a rule is
declared, never a number. Its docs are long table rows, each one passage.

**The tools are where it crosses hardest.** Nothing in the box says which
files are the firm's matters and which are a reference library, so the date
and comparison tools read both alike:

- coming-up: 85 dated lines in the year, the firm's 2 deadlines among them;
  the rest are example dates in homestead-law's README, changelog and code.
- contradictions: 20 disagreements; the firm's deposit is one, the rest are
  example commands in the docs disagreeing with each other.
- first-mention "custody": 2016-03-02, a made-up child's birth date in an
  example command; privacy withheld it as a birth date, rightly.
- duplicates: 3 passages in two or more files, all homestead-law's.

## What crosses in the design

homestead-law has already built what OPEN asks about matters:

- **A matter is a registered type, not a folder.** Each has a pack (its
  fields, closed), instances (one custody matter, an order in one state and
  its registration in another) and a jurisdiction per instance. The
  registry is the only list of matters; a loop over "all matters" iterates
  it, after a matter type missing from a hand-kept list never raised an
  urgent deadline (its BUG-6).
- **Every field has a rung**, L1 to L5: L1 to L3 shown, L4 derived in a
  list and shown only in its own detail, L5 never shown and never synced.
  One gate (`serve()`) is the only way to a value. That is a marking with
  a reader that refuses by it, which OPEN's "Markings and need to know"
  says a passage here can't carry.
- **Counts that would identify someone aren't shown** (its I-31): over a
  single matter, the resting screen shows nothing.
- **A date it can't read is refused where it is typed, or shown as a gap**
  (I-8), never dropped; coming-up here skipped "31 July 2026" in prose
  silently. And a deadline isn't computed without its jurisdiction (I-42).
- **What leaves is chosen**: sync is an egress through a gate, and an L5
  record never crosses, as a sealed answer is the only thing `share` sends.

Whether Osier takes this shape (a matter registry and rungs on what a box
holds), or keeps one box per matter and per reference library, is the
owner's; see OPEN.md.

## All of homestead-affairs beside

Then the rest of the organisation, into the same box: the engine
(`homestead` at `6f060cb`, `homestead.keep`), `homestead-ledger`
(`e3a86fc`), `homestead-health` (`e73dc60`), `awesome-sovereign-software`
(`107df88`) and the organisation's profile (`.github`, `2cef828`), each one's
Markdown and its package's code comments. 7,437 passages, the firm's 39.

**The firm's answers held again**, 11 of 11 first, and the unanswerable
stayed at 7 of 10 served. The tools went further under: coming-up 427
dated lines in the year, contradictions 34, duplicates 154 passages said in
two or more files (the modules repeat the engine's sentences on purpose),
first-mention "deadline" 669 mentions in 88 files.

**`.github` was brought in and never read.** A mirror keeps its folder's
name, and a box reads no folder whose name starts with a dot; `bring`
said the index was unchanged and nothing else. Fixed here: such a folder is
mirrored without its dot.

## What crosses from the rest

Each against the open item it speaks to:

| homestead-affairs has | Where | Osier's open item |
|---|---|---|
| A reference lane: a pinned, versioned public corpus behind a reader that takes no subject, so retrieval of reference can't become advice about a person | health, H-7 | a reference library in a matter's box crosses every tool |
| A ceiling per surface: what an agent may be served (`S3_AGENT`) is capped at L2, lowered from L4 after review | engine, DECISION-agent-retrieval | Model-Context-Provider as a door the policy governs |
| Egress only with a declared purpose (filing, compelled disclosure, subject access, redisclosure, sync…), each export logged with references, never content | engine, `keep/egress`, `keep/export` | registry claims that say what for |
| `verified_by ≠ author`: a decision is proposed by one hand and ratified by another, and a brief that states its own verdict has spent the rule | engine, every DECISION brief | more than one seal on an answer |
| An integrity log whose head anchor is returned to be kept off the machine, so a hand-edited entry fails | engine, DECISION-export-and-the-anchor | a registry cut short hides a revoke |
| Counts shown only when they survive a k ≥ 2 re-identification check: one child's household sees nothing | engine `app/cover`; health | (new) a digest over one person names them |
| Canonical records read-only by type, the household's overlay beside them; "mirror, not judge" | ledger | Willow's own pile and record, and the accounting example |
| A no-egress guard over the package's code (a money ledger never dials out) | ledger, I-17 | local first, which here rests on each card's `network:` line |
| Opaque subject ids, never from the person; a minor's name held a rung higher | health, roster | the medical practice example: privacy misses names |
| A five-point test for sovereign software, every entry with its exit plan | awesome-sovereign-software | what an admin's `--let` should be held to |

None of it is taken in here. Most of it lives where Osier's open items say
the answer must: in what a box holds and a reader refuses by, which is
Willow's, or in the policy, which is the organisation's.

## Run again on Willow's fixes

Repinned to Willow `41904543ff00`, a fresh box and policy, the letter brought
`--as henley`. Still 11 of 11 first and 5 of 10 unanswerable served.

- quotes reads the brief's three quotes across their line breaks, not the
  text between them. All three come back "as written", though: the brief is
  in the box, so each quote is found in the draft making it. That is the
  open item above, now the only reason.
- quotes, after a second fix (Willow `9ac21e1d4559`: a document in the box
  isn't searched for its own quotes): 1 as written, 1 almost ("never" for "not"), 1 not there, as
  frozen.
- `bring --reader office --from henley`, the letter left where it sits:
  brought, its mirror under `office-letters/henley/`, and "what fee did we
  agree with henley" serves the file note's £3,200 and the letter's 3,400
  pounds together. `--reader mail` there is still refused: the saved emails
  are read raw already, and would be read twice.
- coming-up has 31 July from the attendance note, and the contract's
  completion dates written out in words (31 March and 15 April) beside the
  calendar's two.
