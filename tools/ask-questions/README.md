# Questions rat's boxes were asked, with the kernel's answers

Copied from another session's container (2026-12-11) to try the fused ranker
and judge on. No papers, boxes or keys: only the questions and what Willow's
`fair-merge` (the kernel's rank, folder by folder in turns) served for each.

- `research.md` (126), `code.md` (103), `code-rest.md` (80, the part of
  code.md asked again), `code-merge.md` (14 steps, 11 of them questions).
- One question a line, each a line starting `- fair-merge -- --box {box} "…"`
  (code-merge.md also has other cards' lines). `## ` lines are groups,
  `# Want:` lines say what the group is after.
- `answers/RUN/NNN-fair-merge.md`, one per question in order: the question
  (`asked:`), then up to six passages `N. path:line [folder] text`, then each
  folder that found nothing. The paths are of the research box (arXiv code
  agent papers) and the code box (agent tools' source, history, benchmarks).
  run-research answers research.md; run-code and run2-code answer code.md;
  run2-code-rest answers code-rest.md; run2-code-merge code-merge.md.
