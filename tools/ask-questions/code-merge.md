# Merge the code box: what the code says that the papers don't

## what is said twice
# Want: the same code in two places: a bug kept in two benchmarks, a function copied between tools.
- duplicates -- --box {box}

## what disagrees
# Want: two places that give different numbers for the same thing: a default, a limit, a count.
- contradictions -- --box {box}

## sort it
# Want: each file under what it is for: localization, repair, dedup, edit formats, grammar, tests, the agent loop, bug kinds and the newest issues.
- sort -- --box {box} --categories /home/user/code-stacks/categories.txt

## ask across it
# Want: rat's open list, as written (docs/OPEN.md): what the other tools do where rat is stuck. The words are rat's, not a guess at the answer.
- fair-merge -- --box {box} "Neither the tests nor the server are held to a memory limit"
- fair-merge -- --box {box} "Passing isn't right on weak tests"
- fair-merge -- --box {box} "the first run of a test that loops waits 120 seconds"
- fair-merge -- --box {box} "The trim undoes whole pieces"
- fair-merge -- --box {box} "asked for once more as the least change to the code as it was"
- fair-merge -- --box {box} "Real bugs in real projects would be the honest next measure"
# Want: What the data round found in rat's own sitting, in the draft's words.
- fair-merge -- --box {box} "21 different edits to one line each tested and each fail 8 times"
# Want: The lines the 7B handed back or failed on (QuixBugs' buggy lines, as written): where else the same bug stands, and how it was fixed there.
- fair-merge -- --box {box} "steps.append((start, helper))"
- fair-merge -- --box {box} "return kth(above, k)"
- fair-merge -- --box {box} "longest = length + 1"
- fair-merge -- --box {box} "return [1] + (len(digit_list)) * [0] + [1]"
