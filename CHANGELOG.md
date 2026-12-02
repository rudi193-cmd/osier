# Changelog

## Unreleased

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
- **Registry bindings for a time**: `add --until`, `renew`, and `who` and
  `list` saying *expired*, at the reader's time (`--now`), never the time a
  package claims.
- **A trial on made-up files: the law firm** (docs/TRIAL-law-firm.md), its
  questions frozen first (`trials/law-firm/`, scored by `tools/trial.py`).
- **A trial on made-up files: the closed site** (docs/TRIAL-closed-site.md),
  every step run with no network at all; OPEN's "Three trials, one
  question".
- **A trial on made-up files: the medical practice**
  (docs/TRIAL-medical-practice.md), its questions and a second list for
  homestead-health beside frozen first; `tools/trial.py --beside` asks it.
- **`bring` from a folder named with a dot** (`.github`) mirrors it without
  the dot: the box reads no such folder, and its mirror sat unread.
- **The law firm trial with all of homestead-affairs beside**, and what
  each repo's design has for Osier's open items.
- **`bring` from a matter's own folder**: a folder inside what the box
  reads is brought where it is when none of the files its reader takes
  (its card's `reads:`) is text the box reads raw; a Word file in its
  matter's folder comes in with the matter in its path, a saved email there
  is still refused.
- **The three trials run again on Willow's fixes**: pinned to Willow
  `41904543ff00` (branch `ccr-6c0068f2-8upbin`, over the branch holding
  forge's fix, not yet Willow's main). The closed site answers 11 of 11;
  renewals, pii-audit, privacy, quotes, coming-up, logs and secrets-audit
  find what each trial expected of them.
- **The law firm trial with homestead-law beside**: what crosses, in
  answers, in the tools, and in the design (a matter registry and rungs).
- **A document `run` makes goes through privacy**, rewritten where it lies
  (a timeline is what gets sent on); a package, an index or a .docx is left
  as made, and said. `start` lists the add-ons that make files as ones to
  `run`.
- **OPEN: four next moves from an outside read**: multi-party seals and
  matters, Model-Context-Provider as a governed door, registry claims that
  end and say what for, and trials of the law, medical and closed-site
  examples.
