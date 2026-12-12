# Changelog

## Unreleased

- **Audit and retention against Box** (2026-12-12): written up in
  docs/OPEN.md (audit across an organisation, retention, holds, discovery);
  an audit digest, holds, retention by age and discovery as a request
  proposed; nothing built.

- **Citations against Box** (2026-12-12): written up in docs/OPEN.md (spans,
  links, synthesis, staleness at `ask` time, receivers); span-level
  citations and an `ask`-time check proposed; nothing built.

- **Metadata templates and extraction against Box** (2026-12-12): written up
  in docs/OPEN.md (templates, kept fields, queries on fields, extraction by
  meaning, on arrival); a `fields` add-on without a model proposed; nothing
  built.

- **Permissions and sharing against Box** (2026-12-12): written up in
  docs/OPEN.md (groups, take-back, encryption in transit, labels, outbound
  policy, audit); nothing built.

- **A `code` cut-off** (2026-12-12): the rat session's 30 code questions show
  `loose` (-7) serving 19 of 21 unanswerable; at 0 it serves 5 of 8 answerable
  and 2 of 21. `tools/find.py --judge code` is 0. Exact-line questions still
  fall below it; recorded in docs/RETRIEVAL.md. The Willow card (#461) has not
  got the preset.

- **In Willow, as branches** (2026-12-12): `claude/latent-sparse-words` (the two
  `latent` patches, applied to Willow's main, 31 tests pass, lint and floors
  satisfied) and `claude/fuse-judge` (a new deps card: BM25 and
  `potion-retrieval-32M` fused, a MiniLM reader, the cut-off a setting). Pull
  requests #460 and #461 are open, and the pin here is unchanged.

- **The judge's cut-off is a setting** (2026-12-12): `tools/find.py` takes
  `--judge loose|strict|strictest|N`, or a `judge` key in INDEX/find.json, and
  says the best score it saw when it serves nothing. Default `loose` (-7):
  `strict` (1) keeps only 11 of 37 persona answers and 53 of 120 public ones.
  Not wired into runtime.py's `ask`: that serves the kernel's bite and a
  change to what it serves is Willow's (docs/OPEN.md).

- **The judge's cut-off, set on labels** (2026-12-12): on 60 labelled questions of
  rat's (the rat session's labels), -7 serves 35 of 37 unanswerable ones;
  a cut-off of 1 serves 7 of 37 and keeps 12 of 15 answerable ones. BEIR's
  off-topic questions need only -7. `judge1` added beside `judge-7`.

- **A labeling sample** (2026-12-11): tools/ask-questions/label-sample.md, 60 of
  rat's questions (30 research, 30 code, drawn at random) with the passages
  three finders served, shuffled; labels will set `judge-7`'s cut-off.
  `tools/ask_run.py` now also writes the judge's score for the fused top five.

- **The stack run on rat's questions** (2026-12-11): 126 research and 194 code
  questions (code over 1.49 million passages, 0.38 s a question with the judge).
  `judge-7` refuses the questions about rat itself, rightly, but serves too
  readily on fragments (4 of 126 refused); its cut-off needs re-setting on
  labelled questions of this kind.

- **`tools/ask_run.py`** (2026-12-11): runs BM25, `fusegate20` and `judge-7` on
  the question lines of tools/ask-questions over one batch-ask index, so the
  stack can be run where the boxes are.

- **Judge probed on rat's questions** (2026-12-11): over 240 questions with
  recorded kernel answers it would refuse the ones about rat itself and serve
  the on-topic ones; the boxes are not here, so no stack run (RETRIEVAL.md).

- **Pointers from rat's boxes** (2026-12-11): docs/RETRIEVAL.md names the
  papers (BLAgent, RRF plus a cross-encoder on LoCoMo, Lost in the Middle,
  RepoCoder) and the 229 recorded questions another session's boxes hold,
  as a third key to try.
- **rat's questions** (2026-12-11): tools/ask-questions holds the 323
  questions another session's boxes were asked, with the kernel's answers,
  as a third key for the fused ranker and the judge.

- **A judge on top of the fused ranker** (2026-12-11): `judge-7` in
  tools/lab.py, a default finder: a MiniLM cross-encoder reads the fused top
  five with the question and anything under -7 is not served. 110 of 157 in
  the top five and 11 of 120 unanswerable served (the gate: 116 and 59), for
  about 135 ms a question. `lab.py` prints build time and ms per question.

- **A stack with a "nothing found"** (2026-12-11): `fusegate20` in
  tools/lab.py, a default finder: BM25 and `potion-retrieval-32M` fused, kept
  to passages both hold in their top 20. 116 of 157 questions in the top five
  (old gate 104) and 59 of 120 unanswerable served (ungated 120, old gate 54).

- **Fused ranker as a finder** (2026-12-11): `lab:rrf(fts5,potion-ret)` is a
  default in `tools/finders.py`: 67 first, 90 in the top five on the public
  data (best seen), 30 in the top five on the persona demos; it never refuses.

- **Public data to play with** (2026-12-11): `tools/beir_demo.py` makes folders,
  answer keys and unanswerable questions from three BEIR sets on Hugging Face
  (SciFact, NFCorpus, FiQA), and `tools/finders.py` takes `--key` and a key's
  `controls_by_demo`, so the same finders are scored on questions nobody here
  wrote. The data is made into a scratch folder, never into the repo.
  Result: `pile-rank` alone beats kernel-first (80 against 74 of 120 in the
  top five) and the gate loses its edge; BM25 fused with `potion-retrieval-32M`
  is best (90). `tools/lab.py` takes `--key` too.
- **The best gate so far is a finder** (2026-12-11): `tools/finders.py` takes
  `lab:NAME` steps, tools/lab.py's methods asked of the passages Willow's
  `batch-ask` indexes, so `pile-rungs/words>lab:agree10(fts5,potion32)` (the
  kernel first, then SQLite BM25 and Model2Vec `potion-base-32M` agreeing in
  their top ten where it serves nothing) is scored beside the cards: 26 first,
  31 in the top five, 12 of 60 unanswerable questions served, against the
  kernel's 23, 27 and 2.
- **`latent` made sparse, and reading words better, as two patches for
  Willow** (2026-12-11): `docs/willow-latent-sparse.patch` gives the same
  answers (97 of 97 demo questions identical), 5,071 passages in 1.6 s instead
  of 27 s, and 55,903 in 8 s where the dense one refuses anything past about
  8,000; it needs scipy as well as numpy. `docs/willow-latent-words.patch`, on
  top, drops the kernel's common words, counts a word 1 + log n and adds a
  passage's path words: first places 13 to 20 and the top five 20 to 27 on the
  persona demos. Not applied here: `latent` is Willow's.
- **Retrieval lab** (2026-12-11): `tools/lab.py` and `docs/RETRIEVAL.md`.
  On the persona demos, with the kernel first, a gate where the kernel serves
  nothing (BM25 from SQLite FTS5 and static word vectors agreeing in their top
  20) finds a planted file in the top five 31 times, the same as `pile-rank`
  as a fallback, and serves 13 of 60 unanswerable questions instead of 26.
  A sparse LSA (scipy) beats the dense `latent` (28 against 20). Nothing the
  kernel serves changes; nothing is built into the runtime yet.
- **Which search card finds the planted answer** (2026-12-11): `tools/finders.py`
  runs Willow's `pile-rank` and `pile-rungs` (and any card with a `--from FOLDER
  --top N QUESTION` usage line, its command read from the card) over the five
  persona demos' 37 questions with planted evidence, and over 12 questions nothing
  answers. First run: the kernel's word match finds a planted file in the top five
  27 times and serves 2 of 12 controls; `pile-rank` 30 times and serves 26.
  Nothing served by the kernel changes; `python tools/finders.py --help`.
  Variations tried (2026-12-11): kernel first, then `pile-rank` only where
  the kernel serves nothing (`pile-rungs/words>pile-rank`) finds a planted
  file first 25 times and in the top five 31 (kernel 23 and 27), and says
  nothing for none of the 37, but serves 26 of 60 controls. A score cutoff,
  the top-to-second score ratio and the share of the question's words a
  passage holds were each looked at and none separates the four recoveries
  from the filler: both hold one word, a rare name or a common one.
  Willow's `synonyms` with WordNet (Ubuntu's `wordnet-base`) was run on the
  same 37 questions: 5 got any suggestion ("jeweler" for "jeweller", "behind"
  for "butt", "doing" for "come"), and none of the 6 questions the kernel
  leaves empty did. Read as a words list (the word swapped, not added) it
  moved no planted file into the top five; added to the question it broke the
  kernel's half rule. Those questions fail because their words never meet in
  one passage, or are misspelt, not because a word is missing from the files.
- **On Willow main again** (2026-12-08): the pin moves to Willow `ae127dc`, where #448, #449 and #450 merged. `share` now prints `holds` where it printed `good` (the record still keeps `good`), so `test_runtime.py` looks for the new word. The Provider pin moves from `c66848e` to `88c4f22`, its main on the same Willow (Provider #30), which reads what `share` says now.
- **The pin holds what its add-ons reach** (2026-12-08): `share` and
  `openai-compatible` load privacy's code by path, and the pin didn't name
  privacy, so its files weren't held to their hashes, and a copy of the
  pinned files alone (a bundle, as ratatosk's rat now makes) would have
  failed. Privacy is pinned, at the same Willow commit, and `repin`
  refuses a pin missing an add-on a pinned one reaches, naming it to
  `--add`; `tests/test_willow_pin.py` holds the pin to it. Rat's first
  bundle found the gap (batch-ask reaching `todo`).
- **The grove, written down** (2026-12-08): docs/OPEN.md's "The grove"
  holds the tiers being settled (osier, specialty stacks, sub-stacks),
  what the houses share counted against osier's base, the pins as they
  stand, the pin tool's three copies, and Willow #87 as the grove's map.
  Nothing built.
- **On Willow main** (2026-12-07): Willow's pin moves from the branch
  commit the last round was built on to Willow main, where that work
  merged (Willow #439): the same kernel and add-ons, now on main's
  history, so the pin's commit doesn't disappear when the branch goes.
- **A withdrawal where the words were kept reaches the box** (2026-12-06):
  a folder of narrators' words may carry `.standing.json`, the files its
  own keeper still lets leave it; `bring --as narrators` and `refresh`
  read only those, before any reader runs. An Intake Desk writes it at
  every export and every refusal, so a narrator who revokes at the desk
  is gone from the box at the next refresh, though their grant in
  consent-register still stands and nobody has sealed anything: narrowing
  waits on no seal. A list that can't be read lets nothing of its folder
  in.
- **A box holds the key and folders it was made with** (2026-12-06):
  Willow's pin moves to a commit where a box's record pins the id of its
  key and the folders it reads (Willow #436), so a settings file pointed
  at another key, another public key or other folders is refused, and
  `verify` says so; a box made before is pinned at its first use, and
  folders moved on purpose are the person's `kernel.py move`.
- **No file names on the record** (2026-12-06): Willow's pin moves to a
  commit where a bite's row keeps the place it served from marked under a
  secret the box keeps, never the file's name, which can name a narrator
  (Willow #424). A box made before gets its secret at its next bite;
  add-ons name a place again while the file is there, and say so when it
  isn't.
- **An interview recorded, then read in** (2026-12-06): Willow's pin
  moves to a commit with `turns`, which reads a transcript's speaker
  turns and keeps the narrator's words apart from the questions put to
  them, and `transcripts`, which transcribes a recording on the machine
  with a model folder already there, a track a speaker when each had a
  mic. A house may put either in its base.
- **Turns that fit** (2026-12-06): Willow's pin moves to a commit where
  `turns` writes a mirror the kernel reads whole, a long line wrapped and a
  big file in parts, as every reader does once Willow #432 lands; and a
  mirror that can't be written (a full disk) is refused and said, never a
  skip (Willow #434).
- **Forgetting, and a minor's grant** (2026-12-06): Willow's pin moves to
  a commit where `narrator-review` salts each correction and asks about it
  by its file, never its words, with `forget --file` listing what to
  delete; and consent-register's `grant --given-by --of-age DATE` is a
  parent's or guardian's grant that ends the day the child comes of age.
- **A narrator's corrections** (2026-12-06): Willow's pin moves to a
  commit with `narrator-review`: a narrator's corrections to their own
  transcript, one line's words each, made only once they seal them, in a
  mirror of its own; the original transcript is never written.
- **More kinds of transcript** (2026-12-06): Willow's pin moves to a
  commit where `turns` reads a press conference's and a hearing's labels
  ending in a full stop, a court reporter's transcript (cover, line
  numbers and index passed over) and an OCR'd typescript, and
  `transcripts` takes one tape saved as lossy stereo for one track, not
  two speakers.
- **Interviews read whole** (2026-12-06): Willow's pin moves to a commit
  where `turns` reads an archive's typed transcript (title block, page
  numbers and running heads passed over, a long answer cut at its
  sentences so it is read to its end) and `transcripts` hears a quiet
  narrator on a one-track recording, a line a sentence; both tested on
  public oral histories.
- **Names that may be one person** (2026-12-06): Willow's pin moves to a
  commit with its `fuzzy-people` add-on, which a house may put in its base,
  and with `interview-prep` asking a narrator about such names.
- **An interview takes the questions its person sealed** (2026-12-06):
  with Willow's `interview-prep` in the base, `interview ask --questions`
  given the list sealed in the box adds its new questions to the end of
  the narrator's list, each once, and says how many; a list not sealed,
  or changed since its seal, is refused as before.
- **Find what sits in the files before it leaves** (2026-12-06): Willow's
  `secrets-audit` (writes nothing, no network, nothing to install) is in
  base.json's base beside `pii-audit`: `privacy` hides secrets only in what
  `ask` prints, and a sealed answer sent with `share` or passages sent by
  `suggest --cloud` leave by other paths. `start`'s next steps now give
  `run --box BOX secrets-audit` and `pii-audit` by name, with their lines,
  instead of leaving them in a list; `run` already handed them `--box` by
  their cards and scrubbed what they print, now tested.
- **What hasn't been tried, before the launch** (2026-12-06): OPEN.md's
  launch now lists what no one has run end to end yet: anything past a
  seal (an added add-on, a package sent and received, a rotation), the
  archive and the narrators, Windows, macOS and other shells, and two
  runs at once or a pile at size.
- **A name is held to what a reader sees** (2026-12-06): `registry.py add`,
  `revoke` and `open`, and `addons.py policy --org`, tidy a name (NFC, one
  space between words, trimmed) and refuse one that is empty, holds an
  invisible character or mixes scripts; `add` refuses a name that reads the
  same as one already in the registry, revoked or not ("ana", "Ana ",
  fullwidth, zero-width, a Cyrillic "А"), so a look-alike can't take a
  key's place without the exact name and `--replace`. A registry written
  before still `check`s; it says `note:` for each older row that would be
  refused now.
- **`bring` holds up** (2026-12-06): two brings at once into one box no
  longer lose a record of each other in `brought-in.json` (a bring now
  takes the box's lock, kept beside it, and each file the runtime keeps
  beside the box by reading and adding to it, `install.json`,
  `held-from.json` and `weights.json` too, is read again under that lock);
  every such file is written whole to a file of its own and renamed over,
  so a failed write leaves it as it was. A full disk, or a reader that
  crashes, ends in a plain refusal naming the cause, and the half-made
  mirror is taken away, so the same bring runs again. On Windows the lock
  is `msvcrt.locking`, not run here.
- **A box laid inside the folder it reads is refused** (2026-12-06): the
  kernel serves every file under a folder the box reads as the person's own,
  so `BOX.runtime/` (the index, a reader's output) inside it would be read
  back into itself. Every verb now refuses a box, or its runtime folder,
  inside its pile or any source (`start`, inside the `--pile` it was given),
  says why, and says to lay the box beside the folder. A box under a hidden
  folder (`~/notes/.willow/box`) is skipped by the kernel's walk and works.
- **Born 110 years back, or died, by the listing** (2026-12-05): a
  keeper's sealed listing (consent-register's `known`) may give the year
  its person was born or died; listed as died, or born 110 or more years
  back, a narrator's story naming them comes in at `bring` and `refresh`
  with no death record. Willow's pin moves to a commit with
  it.
- **A quoted nickname holds a story** (2026-12-05): Willow's people
  add-on now seats a name written with a nickname in quotes beside it, and
  the nickname, so a narrator's story naming Rowan "Bird" Hart, or Bird
  alone, waits on them at `bring --as narrators` and `refresh`. Willow's
  pin moves to a commit with it.
- **An interview asks no model the narrator didn't let** (2026-12-05):
  `interview answer` drafts a follow-up only with the models the narrator
  said may (`interview models --may none|local|any`, kept in their
  folder); with no say, no model is asked and memoir's own list goes on.
  Their grants hold too: the stricter of their say and what the box keeps
  of their words from a machine (`held-from.json`) decides, and the
  archive passages each tier is shown leave out the files kept from it.
- **Words kept from machines** (2026-12-05): a narrator's grant, or the
  grant of anyone their story names, may say `--not-to cloud` or
  `--not-to assistants` (Willow's consent-register). Every bring and
  refresh keeps which of the box's files are kept from which machines in
  `held-from.json` beside the box, written before the files come in;
  `suggest` reads the question first and asks no model tier that would be
  given them (`not asked: it would be given …`), and a list that can't be
  read keeps every narrators' file from every model. The keeper's own
  `ask` is unchanged. Willow's pin moves to a commit with it.
- **The keeper lists who the stories may be about** (2026-12-05): a
  listing sealed in Willow's consent-register (`known`, a person and every
  other name they go by, or a family tree's file of them with `--from`)
  holds a narrator's story at any mention of any of those names, at the
  next `refresh`, whether the people add-on finds the name or not. Willow's
  pin moves to a commit with it.
- **A story waits on the people it names** (2026-12-05): `bring --as
  narrators` and `refresh` give consent-register the files as they come
  in, so each person a story names (found by Willow's people add-on)
  holds it back until their own grant, their sealed death, or the
  keeper's sealed word that it isn't about them; what is held says who
  it names and what lets it in. Willow's pin moves to Willow main 8d5de2a (#422).
- **Narrators' words come in only by their grants** (2026-12-05): a
  `bring --as narrators` is read beside the box, and only the files a
  standing grant lets out (Willow's `consent-register`, `lets_out`) go
  where the box reads, so `ask`, every model tier and the Provider serve
  nothing else; the rest is named, held back, with the grant that lets it
  in. A grant `--after death` waits on a sealed `died` record. `refresh`
  lets every narrators' bringing in again by the grants as they stand, so
  a grant sealed, a death sealed or a withdrawal reaches the box; a
  register that can't be read empties the narrators' mirror rather than
  serve it unchecked. Willow's pin moves to a commit with that
  consent-register. NASA's archive and the Squirrel both hold it.
- **The Provider pin moves to `c66848e`** (2026-12-05): the Provider's
  main with #19 and #20. It comes back by itself, and stops a door that
  hangs; reads its readers from their cards; says what a served passage
  lacks; and names who sent a package by the registry names `receive`,
  `provider` and `refresh` now keep beside the box.
- **`start` reads several folders, each where it is kept** (2026-12-05):
  `--from NAME=FOLDER`, once for each, is no longer refused. Willow's #383
  fix, already in the pin, has every add-on in the base read them all; a
  question finds a passage in any of them, and `share` sends from it.
- **The launch is in docs/OPEN.md** (2026-12-05): a README for people who
  don't know Willow, with what its draft must correct first; the About
  line and topics; a demo; `v0.1.0`; the posts; case studies.
- **The Provider names who sent a package, by the registry** (2026-12-05):
  `registry.py check|list|who --names FILE` keeps what the check found
  (every key the registry named, standing, replaced or revoked, and why;
  or that it doesn't hold, naming no one), and `start`, `receive`,
  `provider` and `refresh` keep it beside the install. The Provider reads
  it there and says each package's sender by name, since it can't check a
  registry itself.
- **`check.py` is Model-Context-Provider's, copied unchanged** (2026-12-05),
  as `willow_pin.py` is: the tests in parts, one a core, cut by Willow's
  `test-shards` (now in the pin), and a pass remembered by what the tests
  read, so a change to the docs alone is checked in half a second. 63 s
  became 26 s on four cores. `--commit REV` checks a commit as committed;
  `hook` holds main on this machine. Its tests come with it.
- **`provider` works beside a Provider on any branch** (2026-12-05): it
  ran only while the Model-Context-Provider checkout sat exactly at the
  pinned commit, so beside one on main it refused. It now runs a copy of
  the pinned commit made from the Provider's git and kept in it, the way
  both repositories run Willow, and the pin moves to the Provider's main
  (`28c9e12`, its workspace). A test now shows it working on an install,
  and CI checks the Provider out beside Willow.
- **A registry cut short is caught** (2026-12-05): `registry.py check`,
  `list` and `who` take `--seen FILE`, where a reader keeps how many rows
  of the registrar's registry they have held and the hash of the last. A
  registry with fewer rows than that, which could hide a revoke, or whose
  row there isn't the one seen, doesn't hold (42). `runtime.py receive`
  keeps it beside the install, so a colleague's revoke an install once saw
  can't be cut back off.
- **`read` on Willow's indexed-bite** (2026-12-02): main's `ask` moved to
  the kept index through Willow's own `indexed-bite`; `read` (what bench.py
  times and `interview` finds near passages by) now goes the same way, and
  `ask` prints what `read` returns. Willow is pinned at the commit that holds
  both indexed-bite and the add-ons the houses lean on (memoir,
  persona-card, the model add-ons, backup, in-process).
- **The house** (2026-12-02): a base file may say an organisation's own,
  signed into the policy: the archive `start --archive` mirrors in by add-ons
  of the base, the voice `suggest` and `interview` speak in, the interviewer's
  job and the question list. A policy without one has `"house": {}`.
- **`refresh`** (2026-12-02): the archive mirrored in again where `start`
  put it, for one that keeps changing (a ledger, a recipe box). The new
  mirror is made beside the box and swapped in only when every step held
  and something was found; it says how many files came new, changed and
  went (0), or that nothing moved (42). An archive's `needs` may name a
  file as well as a folder. Only the files the box reads are counted; a
  reader's own hidden files beside them (markdown's `.places/`) are
  compared, not counted.
- **A house part no install could use is refused** (2026-12-02): a voice
  when `persona-card` is neither in the base nor allowed, an interviewer or
  questions when `memoir` isn't. A house that takes no interviews (the
  Intake Desk's, whose desk is the only way in) leaves all three out.
- **house_check.py** (2026-12-02): the check a house folder kept elsewhere
  is held to, by its `osier.pin.json`.
- **From NASA's runtime, made general** (2026-12-02): `suggest` local first,
  the cloud second (`--local`, `--cloud URL --model NAME`, `--voice`);
  `interview` (memoir, with a drafted follow-up kept only by `keep`);
  `backup`; `provider`, by provider.pin.json; Willow's scripts run with their
  compiled code kept; and bench.py.
- Willow pinned at `40edf73` (memoir's own pace), with backup, local-model,
  memoir, openai-compatible, persona-card and in-process.

The first cut, built 2026-12-01 and 2026-12-02 as a playground called
org-willows, beside Willow at `d8e3bca`.

- **A registry of whose key is whose**, signed by the registrar, with
  rotation, revocation and `who` for a received package.
- **A signed policy**: the base everyone runs and the add-ons a person may
  add by their own seal, each pinned by hash with what it loads; local first,
  with the admin's `--let` and its reason for anything else; models pinned by
  their weights.
- **The work base** (`base.json`): twenty add-ons everyone uses, twenty a
  person may add, each with its reason. A base file may `extend` another.
- **The runtime**: `start`, `bring` (with `--option` for a reader's own
  options), `ask` (from the kept index, through privacy, each passage saying
  what it `lacks`), `run`, `suggest` and `receive`.
- **Thirteen examples by kind of business**, with each one's own questions,
  and `forge_check.py` to ask Willow's forge whether they reach their
  add-ons.
- **A trial on real files**: the software company example over Willow's own
  repository (docs/TRIAL-software-company.md).
