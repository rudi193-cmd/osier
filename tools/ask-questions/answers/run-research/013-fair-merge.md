# 013 fair-merge

Each folder ranked on its own and the lists merged in turns, so a big corpus can't crowd out a small one; one that found nothing says so.

- **for:** from rat's open list
- **in:** Ask the research box: questions taken from the material, in its own words
- **asked:** `fair-merge -- --box {box} Passing isn't right on weak tests`
- **said:** 11 lines (exit 0)

```
1. datasets/swe-bench-verified-000.json.txt:4564    [datasets]    [12] Agreed this is a bug. As far as I know, python floats by default now have reprs that…
2. papers/patch-overfitting.md:1    [papers]    # Plausible is not correct: patches that pass weak tests (patch overfitting)
3. rat/OPEN.md:132    [rat]    (`nextnode` set and never read), and two right ones whose other passing change is the sam…
4. rat-runs/q38-7b/q38/detect_cycle/sitting.txt:229    [rat-runs]    edit `hare = hare.successor.successor` to `hare = tortoise.successor.successor`: fails ru…
5. read/pdf/2507.02825.pdf.txt:1344    [read]    T.7 0 As mentioned in Section 3.2, the ground truth is annotated by two human annotators.…
6. datasets/swe-bench-lite-000.json.txt:2282    [datasets]    [9] previously and rejected. Here's a failing test and and an idea to make this particula…
datasets: 1 more that held it, not shown
ours: found nothing
rat-runs: 2 more that held it, not shown
read: 2 more that held it, not shown
results: found nothing
```
