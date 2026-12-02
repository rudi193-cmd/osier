# Trial: the software company example, on real files

Run 2026-12-02. The company's files are Willow's own repo: 442 commits, the
code under `adapters/`, `docs/`, two npm lockfiles, and the logs of CI run
46780473727, which failed on main that night. The registrar here is a
stand-in made for the trial, and nothing was sealed.

## What was done

1. `addons.py policy --base examples/software-company.json`: 33 add-ons in
   the base, 28 a person may add.
2. `runtime.py start`: the box, its key (not read), the share identity, and
   the starter words.
3. `runtime.py bring`, five times:

| Reader | From | Took | New passages |
|---|---|---|---|
| git-history `--option --messages` | the repo | 10 s | 442 files |
| build-logs | the run's downloaded logs | 1 s | 1 failing step |
| lockfiles | `ports/ts`, `demo/redteam/target` | 1 s | 2 |
| markdown | `docs/` | 1 s | 26 files |
| code-comments | `adapters/` | 5 s | 860 files |

17,443 passages in all. Each question took 0.18 to 0.35 s.

## What it answered

| Question | Answer | Right? |
|---|---|---|
| what version of typescript is locked | `typescript 5.9.3`, from the lockfile | yes |
| which step failed in the mutants job | `ci.py run mutants --shard 4/4`, exit 2, from the CI log | yes |
| when did we add the key pair seal | commit d8e3bca, "pair gives a box an Ed25519 pair" | yes |
| what does the privacy add-on hide | secrets-audit's comment naming privacy's shapes | close: privacy's own card says it better, and isn't in this box |
| who approves a merge | create_pr's "never … approve or merge" | partly |
| which job failed in ci on main | commit messages that mention CI rows | no: the log never says "job" |
| when did batch ask come in | passages about asking | no: the commits say "batch-ask" |
| when did we change the retry limit | design notes holding "change" and "limit" | no: there is no retry limit; see below |

## What it found, fixed here

- **A reader whose card splits its command over two lines** (git-history,
  with a backslash) wasn't counted as a reader. `addons.py` now reads the
  line across the break. 93 of the 98 reading cards are readers now.
- **`bring` couldn't pass a reader its own options.** git-history with its
  diffs (27,841 passages) answered nearly every question from generated
  files such as ADDONS.md, whose diffs are in every commit. Its card says to
  use `--messages`. `bring --option ARG` now passes an argument the reader's
  card names, refuses any other, and keeps the options with the bringing.

- **21 of the 33 add-ons in the base aren't readers**, and the runtime had
  no verb for them. `runtime.py run --box BOX NAME [ARGS...]` now runs one
  the install holds, checked as `ask` is, by its card's command, with
  `--box` the install's and what it prints through privacy. On the trial
  box: todo (13 lines), secrets-audit (6 places, values never shown),
  risky-code (8 leads), licenses (2 weak copyleft), digest, why-not. The
  rest are what `ask` and `bring` load themselves (batch-ask, index-cache,
  parallel-read, privacy, starter-words) or have their own verb (share for
  receive).

## What it found, open

- **risky-code and secrets-audit see what the box holds:** here that was
  the code's comments, not the code, so they flagged examples in docstrings.
  Auditing source needs the source in the box as text.
- **A question about something that isn't there still gets passages** (14 of 20 measured; see OPEN.md, "The half rule"; `ask` now says each passage's `lacks`). "the
  retry limit" holds two content words of four ("change", "limit"), half, so
  the kernel serves design notes. That is the kernel's rule (half the words)
  and is left as it is; `why-not` is the add-on that says which word found
  nothing.
- **Hyphenated names:** "batch ask" doesn't find "batch-ask". A line in the
  install's words file (`BOX-words.txt`) is the fix for one company.
- **jira** wasn't tried: no export to hand.
- **The first box**, brought in with diffs, was kept as it was; the
  trial's answers above are from a second box laid beside it.
