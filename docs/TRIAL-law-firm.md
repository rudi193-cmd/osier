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
  side by side. Until `bring` can read a matter's own folder, label a
  bringing by its matter.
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
