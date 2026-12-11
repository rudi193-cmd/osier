# 036 fair-merge

Each folder ranked on its own and the lists merged in turns, so a big corpus can't crowd out a small one; one that found nothing says so.

- **for:** from the 7B couldn't fix
- **in:** Ask the research box: questions taken from the material, in its own words
- **asked:** `fair-merge -- --box {box} return [1] + (len(digit_list)) * [0] + [1]`
- **said:** 11 lines (exit 0)

```
1. datasets/humanevalpack-python-100.json.txt:979    [datasets]    [8] def digits_sum(n): neg = 1 if n < 0: n, neg = -1 * n, -1 n = [int(i) for i in str(n)]…
2. papers/qwen25-coder-tables.md:55    [papers]    The second try, after the test failures are shown, adds 5 points at 3B (33.8 to 39.1) and…
3. rat/OPEN.md:82    [rat]    without. It ran 6 times on 4 exercises and mended 2, both with no model asked: knapsack (…
4. rat-runs/q38-7b/q38/first/next_palindrome/sitting-no-mend.txt:17    [rat-runs]    +if low_mid != high_mid: + digit_list[low_mid] += 1 +digit_list = digit_list[:high_mid+1]…
5. read/pdf/2108.07732.pdf.txt:1849    [read]    == page 33 26 return False Listing 2: example interaction with model. 1 user: I need to w…
6. datasets/humanevalpack-python-100.json.txt:988    [datasets]    [8] def digits_sum(n): neg = 1 if n < 0: n, neg = -1 * n, -1 n = [int(i) for i in str(n)]…
datasets: 1 more that held it, not shown
ours: found nothing
rat: 1 more that held it, not shown
read: 2 more that held it, not shown
results: found nothing
```
