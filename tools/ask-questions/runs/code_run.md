# The stack on rat's code questions (2026-12-11)

`code_run.jsonl`: `tools/ask_run.py` (from 3c89e9b) over the code box, run in
the rat session's container, for code.md, code-rest.md and code-merge.md: 194
questions.

- Indexed with Willow's batch-ask `scan.py index`: 1,490,248 passages
  (chunks.jsonl 738 MB, not copied), from the code box's pile (comments,
  graph, history, rows: 379 MB) and its sources (bugs, live, papers: about
  700 MB), 27,300 files. Left out: rat's own code (graph/rat and the box's
  rat list). Nothing was cut for memory: it ran in about 3 GB.
- Passages ready in 28 s; the fused vectors and FTS5 are built on the first
  question. About 0.1 to 0.25 s a question for fts5, 0.3 to 0.5 s for
  fusegate20 and judge-7.
- Served nothing: fts5 0 of 194, fusegate20 86, judge-7 25.
- Snippets checked: no paths of rat's, no keys; the only address is
  aider@aider.chat, from aider's own source.
