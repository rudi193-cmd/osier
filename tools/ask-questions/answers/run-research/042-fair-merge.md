# 042 fair-merge

Each folder ranked on its own and the lists merged in turns, so a big corpus can't crowd out a small one; one that found nothing says so.

- **for:** from quixbugs's README
- **in:** Ask the research box: questions taken from the material, in its own words
- **asked:** `fair-merge -- --box {box} Defects fall into one of 14 defect classes`
- **said:** 11 lines (exit 0)

```
1. datasets/swe-bench-verified-000.json.txt:12537    [datasets]    [47] Ordering gets set to an empty tuple in ​https://github.com/django/django/blob/2.2.1/…
2. papers/aider-leaderboard.md:111    [papers]    - The scores fall steeply with size: Qwen2.5-Coder 32B 71.4, 14B 69.2, 7B 57.9, 3B 39.1, …
3. read/pdf/2602.00887.pdf.txt:6040    [read]    == page 107 EFFGEN: Enabling Small Language Models as Capable Autonomous Agents Algorithm…
4. datasets/swe-bench-verified-000.json.txt:14325    [datasets]    [55] This change would just involve setting these classes as allowing DISTINCT, and could…
5. read/pdf/2405.15793.pdf.txt:4442    [read]    3:# used for canonical ordering of symbolic sequences 4:# via __cmp__ method: 5:# FIXME t…
6. datasets/swe-bench-verified-200.json.txt:3390    [datasets]    [14] Query.set_values relied on previously an now happens to break the heuristics in Quer…
ours: found nothing
rat: found nothing
rat-runs: found nothing
read: 1 more that held it, not shown
results: found nothing
```
