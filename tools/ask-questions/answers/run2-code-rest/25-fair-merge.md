# 25 fair-merge

Each folder ranked on its own and the lists merged in turns, so a big corpus can't crowd out a small one; one that found nothing says so.

- **for:** from note patch-overfitting
- **in:** Ask the code box: questions taken from the material, in its own words
- **asked:** `fair-merge -- --box {box} found test generation changes the patches but hardly their correctness`
- **said:** 10 lines (exit 0)

```
1. history/moatless-tools/44852c4d90aa545b5f04beb941d024a2df92e9e6.txt:3125    [history]    - response_msg = "No test files found. Consider adding tests to verify the changes.\n" - …
2. history/moatless-tools/e21561d45283522b9d58f3ca66d05b0b0fc25623.txt:24210    [history]    + response_msg = "" + if not file_context.test_files: + response_msg = "No test files fou…
3. history/swe-bench/0005360687b6e9fd4f096a0e9e846f0b4124bc29.part4.txt:21754    [history]    +def test_logs_without_a_recorded_exit_code_are_unaffected(tmp_path): + # Runs predating …
bugs: found nothing
comments: found nothing
graph: found nothing
live: found nothing
papers: found nothing
rat: found nothing
rows: found nothing
```
