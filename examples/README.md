# Examples by kind of business

Each file here is a starting stack for one kind of business. It `extends` the
work base ([../base.json](../base.json)), so every example keeps office, mail,
calendar, privacy and the rest, and adds what that business keeps and checks.
Each add-on comes with its reason, taken from what the add-on's own card says it does.

    python addons.py policy --to policy.json --id IT --org NAME --base examples/law-firm.json

Every example is local. Nothing in any of them reaches past the machine or hands
passages to an assistant. An admin who wants one still lets it in with `--let`
and a reason, as with the work base.
**Base** is what everyone at that business runs. **A person may add** is
offered, and a person adds it by their own seal. An add-on that needs a program or
package installed (pdf, ocr, photos, sheets, manifests) is never in a base:
installing it is the admin's job.

| Example | For | Base adds | A person may add |
|---|---|---|---|
| [accounting](accounting.json) | A bookkeeping or accounting practice | bank, amounts, invoices, budget, subscriptions, contradictions, pair-drift, csv-rows, hours, renewals | sheets, orders, mileage, weakest-link |
| [broker-dealer](broker-dealer.json) | A broker-dealer or investment adviser under SEC and FINRA rules | clauses, amounts, contradictions, who-said, fixity, removed, backup, restore-drill, three-two-one, export-answers, record-history, csv-rows | chats, sms, linkedin, pair-drift, noised-count, market-calls, forecasts |
| [closed-site](closed-site.json) | A defence contractor or any air-gapped site | fixity, removed, backup, restore-drill, three-two-one, diverge, merkle, prov, record-history, logs, lockfiles, sbom, advisories, licenses, secrets-audit, sarif, risky-code, typosquat, package-contents, install-scripts | outdated, unpinned, manifests, wasm, format-rot |
| [construction](construction.json) | A builder or trades contractor | clauses, amounts, invoices, hours, mileage, renewals, warranties, timeline, who-said, csv-rows | chats, sms, places, photos, sheets, ocr |
| [forecasting](forecasting.json) | A forecasting, risk or planning team (FP&A, an insurer's actuaries, a strategy or intelligence desk) | forecasts, oakenscroll, weakest-link, readings, forecast-ask, contradictions, pair-drift, csv-rows, export-answers | market-calls, play-odds, sheets, same-way |
| [game-store](game-store.json) | A game store, club or convention running organised play | rules, lines-veils, game-master, dice-tower, play-dice5e, play-odds, carry-sheet, game-canon, story-ideas | discord, table, exhaustion, play-dice |
| [game-studio](game-studio.json) | A game studio or tabletop publisher | rules, play-odds, game-canon, screenplay, subtitles, reading-level, a11y-check, git-history, build-logs, jira, quotes | play-dice5e, oracle-text, table, discord, musicxml |
| [law-firm](law-firm.json) | A law firm or legal department | clauses, timeline, quotes, quote-check, misquote, claim-check, who-said, contradictions, first-mention, duplicates, scrub, removed | rtf, web-pages, warc, chats, sms, ocr, photos |
| [medical-practice](medical-practice.json) | A small medical, dental or therapy practice | renewals, timeline, csv-rows, removed, fixity, backup, restore-drill, scrub | symptoms, pdf, ocr, translate |
| [prize-draws](prize-draws.json) | A business running promotions, raffles or prize draws | rules, play-odds, dice-tower, removed, fixity, export-answers, record-history, csv-rows | forecasts, backup, restore-drill |
| [research-lab](research-lab.json) | A research group | zotero, bibtex, ris, latex, equations, jupyter, thesis, quotes, claim-check, fixity, ro-crate | notation, pdf, world-ids, fuzzy-dates, csv-rows, forecasts, oakenscroll |
| [software-company](software-company.json) | A software company | jira, git-history, code-comments, markdown, build-logs, logs, lockfiles, sbom, sarif, licenses, advisories, secrets-audit, risky-code | gh-json, rst, asciidoc, jupyter, agent-transcript, agents-md-check, typosquat, outdated |
| [training-provider](training-provider.json) | A school, a training provider, or a firm's own compliance training | syllabus, attendance, gradebook, lesson-time, reading-level, a11y-check, flashcards, play-quiz, print, renewals | subtitles, braille, translate, words-es, words-fr, daily-word |

## What to know before using one

- **medical-practice**: privacy withholds phone, email, ID and card numbers
  from answers. Its card says it misses names and diagnoses. A box should
  hold only what the person asking may already read.
- **broker-dealer**: chats, sms and linkedin bring off-channel messages in
  for review. They read exports the firm already collected, and fetch nothing.
- **closed-site**: advisories, typosquat and outdated match against
  databases carried in. Nothing is fetched.
- **Game add-ons at work.** Most of them keep something honest on the
  record. rules gives a sealed section back word for word. play-odds gives
  exact chances. dice-tower is a roll nobody could foresee or redo.
  game-master seals a ruling, and lines-veils keeps a table's limits.
  game-studio, game-store and prize-draws are built on them. market-calls,
  forecasts and daily-word also appear in broker-dealer, research-lab and
  training-provider.
- **Prediction add-ons.** forecasts takes a probability before the
  outcome and gives a Brier score after. market-calls is forecasts for a
  traded market, with the losers kept. forecast-ask grades what a question
  will come to. oakenscroll reads an Oakenscroll's Office ledger. weakest-link
  marks every figure measured, fitted or assumed. forecasting is built on
  them. broker-dealer, accounting and research-lab offer some. forecasts keeps
  only a claim's hash, so the claim's words are the person's to keep.
- **prize-draws**: a die holds at most 1000 sides, so a draw from more
  entries takes more than one die, and that scheme has to be written into the
  official rules first. Whoever holds the die file can look inside before it
  is out. It proves the draw wasn't seen or steered by anyone reading the
  record, not by the person running it. This is not a gaming regulator's RNG
  certification.
- **software-company**: jira moves from the allowed list into the base. A
  name in an example's base leaves the allowed list.

These are starting points, not rulings. Copy one, take out what doesn't fit, and
keep a reason on every line: a line with no reason is refused.

## Do the questions reach these add-ons?

[questions.json](questions.json) holds four or five questions per example,
the way someone at that business would ask them, and the add-on each
question should reach. `forge_check.py` puts each question to the Willow
forge, the add-on that matches a sentence to the add-ons it means. It
reports how each question reached its add-on:

- **step:** the words named it, and the forge's search agrees.
- **fork:** it is an option of a fork on a word the question used.
- **default:** it is in every stack.
- **vetoed:** the words named it, but the forge's search puts it nowhere
  near them, so it is offered only as a "close" option.
- **close:** the search's guess alone.
- **missed:** the forge didn't offer it at all.

    python forge_check.py --willow WILLOW_CHECKOUT

At Willow's main on 2026-12-02, 18 of 56 questions reached their add-on.
With the 45 lines added to `ui/search-words.txt` on the
`ccr-6c0068f2-8upbin` branch, 41 do. The ones left:

- **a card whose name has a hyphen:** the kernel reads a words line as single
  words, and a hyphen splits a word, so a line can point at `quotes` or
  `fixity` but not at play-odds, lines-veils, carry-sheet, quote-check or
  ci-why. "odds" in a question still finds play-odds only as a close guess.
- **phrases a single word can't say:** "in date order" (timeline), "bill
  of materials" (sbom), "screen reader" (a11y-check), "how sure we are"
  (forecasts). They need the forge's phrase table, not a words line.
- **a word already taken:** "missed" means a search that found nothing
  (why-not, synonyms, typos), so "who missed two sessions" doesn't reach
  attendance. "draw a winner" and "when did we change the retry limit"
  name nothing.
