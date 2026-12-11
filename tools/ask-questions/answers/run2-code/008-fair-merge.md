# 008 fair-merge

Each folder ranked on its own and the lists merged in turns, so a big corpus can't crowd out a small one; one that found nothing says so.

- **for:** from note agentless
- **in:** Ask the code box: questions taken from the material, in its own words
- **asked:** `fair-merge -- --box {box} rat's fix is the same shape (code finds the function a failing test lands in, the model is asked to fix only that function, the tests decide)`
- **said:** 12 lines (exit 0)

> Want: what the code box holds that bears on this line of note agentless, quoted as written.

```
1. graph/rat/tests/test_fix.py.txt:26    [graph]    called by: test_when_code_s_fix_fails_the_model_is_asked at tests/test_fix.py:510 called …
2. history/aider/37ab5e4b5602724796de017e2597b977f18d141d.part3.txt:20646    [history]    +2. If the test suite fails after the first try, aider gives GPT the test error output an…
3. rat/runtime.py:86    [rat]    finds the function each failure lands in; a model is asked only to fix that function, N t…
4. graph/rat/tests/test_seat.py.txt:31    [graph]    called by: test_the_same_reply_twice_turns_the_next_from_that_tool at tests/test_seat.py:…
5. rat/fix.py:950    [rat]    def tested(self, t: Target, code: str) -> tuple[bool, str, int]: """CODE in the function'…
6. graph/rat/tests/test_fix.py.txt:125    [graph]    test_when_code_s_fix_fails_the_model_is_asked (function) file: tests/test_fix.py:510 sign…
bugs: found nothing
comments: found nothing
live: found nothing
papers: found nothing
rat: 1 more that held it, not shown
rows: found nothing
```
