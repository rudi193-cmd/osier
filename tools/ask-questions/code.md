# Ask the code box: questions taken from the material, in its own words


## from note agent-loops
# Want: what the code box holds that bears on this line of note agent-loops, quoted as written.
- fair-merge -- --box {box} "SWE-agent reports repeated actions (the same edit or scroll again and again) cascading into longer failures"
- fair-merge -- --box {box} "SWE-Compass names an infinite-loop failure: the same fix again, oscillating, reading files without progress"
- fair-merge -- --box {box} "About a third of failing runs on software-analysis tasks hold compile-fix loops (three or more compile errors running)"
- fair-merge -- --box {box} "Trajectory length alone is a confound once task difficulty is controlled"
- fair-merge -- --box {box} "rat's seat ends most failing sittings on the same action a fourth time"
- fair-merge -- --box {box} "Stopping the loop alone won't fix the task (SWE-smith); handing the task to something that localizes and repairs (the hand-off to fix) is the other half"

## from note agentless-tables
# Want: what the code box holds that bears on this line of note agentless-tables, quoted as written.
- fair-merge -- --box {box} "Agentless uses GPT-4o (gpt-4o-2024-05-13) only; the paper reports no small or open-weight model runs"

## from note agentless
# Want: what the code box holds that bears on this line of note agentless, quoted as written.
- fair-merge -- --box {box} "rat's fix is the same shape (code finds the function a failing test lands in, the model is asked to fix only that function, the tests decide)"
- fair-merge -- --box {box} "It is evidence that a fixed pipeline can beat an open agent loop, which is what rat's seat is"

## from note aider-leaderboard
# Want: what the code box holds that bears on this line of note aider-leaderboard, quoted as written.
- fair-merge -- --box {box} "The page says the polyglot board replaced it; last updated April 12, 2025"
- fair-merge -- --box {box} "- the polyglot benchmark, 225 exercises in C++, Go, Java, JavaScript, Python and Rust"
- fair-merge -- --box {box} "Rows marked [S] came from a summary of the page, not word for word; check before quoting"
- fair-merge -- --box {box} "Columns: percent of exercises passed; percent of replies in a well-formed edit format; the edit format"
- fair-merge -- --box {box} "'whole' = the model sends back the whole file"
- fair-merge -- --box {box} "'diff-fenced' = the same, with the file name inside the fence"
- fair-merge -- --box {box} "'architect' = one model plans, a second writes the edits"

## from note blagent-localization
# Want: what the code box holds that bears on this line of note blagent-localization, quoted as written.
- fair-merge -- --box {box} "RGFL reports a 12.8% end-to-end repair gain on SWE-bench Verified from better localization"
- fair-merge -- --box {box} "finding where the bug is matters as much as the model that repairs it"
- fair-merge -- --box {box} "rat's trails, suspects and call-graph are its localization; improving them may pay more than a bigger model"

## from note bugsinpy
# Want: what the code box holds that bears on this line of note bugsinpy, quoted as written.
- fair-merge -- --box {box} "BugsInPy holds 493 bugs from 17 Python projects, each with its failing test"
- fair-merge -- --box {box} "find the best LLM differs by language, so one model for every language is hard"
- fair-merge -- --box {box} "Another study (314 bug-patch pairs) finds layered context injection improves repair"
- fair-merge -- --box {box} "As a benchmark for rat: the honest test outside planted one-function bugs, but each project needs its own environment, so a subset"

## from note code-in-json
# Want: what the code box holds that bears on this line of note code-in-json, quoted as written.
- fair-merge -- --box {box} "In aider's 2023 benchmark, function-call (JSON) edits did worse than returning the whole file in a markdown fenced block, for every model tried"
- fair-merge -- --box {box} "rat's seat asks for every action, edits included, as one JSON object held by a grammar"
- fair-merge -- --box {box} "Its edits carry code in JSON strings (old and new)"
- fair-merge -- --box {box} "The 7B and 3B dropped indentation and failed to copy old text exactly, which is this failure"

## from note edit-formats
# Want: what the code box holds that bears on this line of note edit-formats, quoted as written.
- fair-merge -- --box {box} "Whole file in a fence was the most reliable early format"
- fair-merge -- --box {box} "A unified diff format raised GPT-4 Turbo from 20% to 61% on aider's laziness benchmark"
- fair-merge -- --box {box} "With o1-preview, whole scored 79.7% and diff (search/replace blocks) 75.2%; diff is cheaper because only the changed parts are written"
- fair-merge -- --box {box} "Diff-XYZ (2025) found the best format depends on the use case and the model size"
- fair-merge -- --box {box} "which edit format is best is a property of the model, so it belongs on the model's card"
- fair-merge -- --box {box} "Edits by whole function (what rat's fix already asks for) were not benchmarked separately by aider"

## from note humanevalfix-tables
# Want: what the code box holds that bears on this line of note humanevalfix-tables, quoted as written.
- fair-merge -- --box {box} "Read by a web-fetch agent"
- fair-merge -- --box {box} "The middle of the paper (Section 5.3, Appendices G to J) was not read word for word"

## from note humanevalfix
# Want: what the code box holds that bears on this line of note humanevalfix, quoted as written.
- fair-merge -- --box {box} "HumanEvalFix gives 164 buggy functions in six languages (Python among them), each with its solution and unit tests, scored by running the tests (pass@k)"
- fair-merge -- --box {box} "Model cards list OctoCoder (16B) at 30.2 pass@1 on the Python part and SantaCoderPack (1.1B) at 3.3 on average, both marked unverified"

## from note let-me-speak-freely-tables
# Want: what the code box holds that bears on this line of note let-me-speak-freely-tables, quoted as written.
- fair-merge -- --box {box} "A Study on the Impact of Format Restrictions on Performance of Large Language Models', arXiv 2408.02442v3, Read by a web-fetch agent; table numbers below"

## from note let-me-speak-freely
# Want: what the code box holds that bears on this line of note let-me-speak-freely, quoted as written.
- fair-merge -- --box {box} "Under format restrictions, models reasoned significantly worse, and stricter constraints cost more: JSON mode did worst, then format-restricting instructions, with natural language and NL-then-format about equal and best"
- fair-merge -- --box {box} "On classification, JSON mode was competitive"
- fair-merge -- --box {box} "Letting the model reason freely first and formatting after (decoupling reasoning from formatting) avoids the penalty, the format tax paper says"
- fair-merge -- --box {box} "the seat's reply is JSON held by a grammar with no room to think first: the strictest case"
- fair-merge -- --box {box} "A free-form reply (thinking, then one action line, code in fences) is the evidence-backed change"
- fair-merge -- --box {box} "The user's own tests also found small models do better free-form, markdown working well"

## from note patch-overfitting
# Want: what the code box holds that bears on this line of note patch-overfitting, quoted as written.
- fair-merge -- --box {box} "A patch that passes the tests is plausible; one that is also what the developer meant is correct; the rest overfit"
- fair-merge -- --box {box} "found patches overfit the tests they were made against and break under-tested behaviour, and higher-coverage tests give better patches"
- fair-merge -- --box {box} "Opad flags overfitted patches with generated tests and oracles; Yu et al"
- fair-merge -- --box {box} "found test generation changes the patches but hardly their correctness"
- fair-merge -- --box {box} "The 2025 study finds LLM repair still overfits: patches pass the tests seen and fail hidden ones"
- fair-merge -- --box {box} "rat's loose says when the tests don't decide a fixed line (other changes pass too), and the trim and unread look for pieces the tests don't need"
- fair-merge -- --box {box} "On QuixBugs, depthfirstsearch passed with a wrong fix"

## from note qwen25-coder-tables
# Want: what the code box holds that bears on this line of note qwen25-coder-tables, quoted as written.
- fair-merge -- --box {box} "Table 19 (Aider) was checked against the PDF (read/pdf/2409.12186.pdf.txt); it matches the Aider leaderboard's pass@2 figures for 0.5B, 3B and 7B (see aider-leaderboard)"
- fair-merge -- --box {box} "No table for code repair or bug fixing benchmarks, McEval, MdEval or CodeEditorBench (charts only)"

## from note qwen25-coder
# Want: what the code box holds that bears on this line of note qwen25-coder, quoted as written.
- fair-merge -- --box {box} "Six sizes: 0.5B, 1.5B, 3B, 7B, 14B, 32B, trained on over 5.5 trillion tokens"
- fair-merge -- --box {box} "The Seed-Coder paper notes the 7B-Instruct's self-reported Aider score (68.4%) differs from the official Aider leaderboard (57.9%), and used the leaderboard's"
- fair-merge -- --box {box} "Per-size tables are in qwen25-coder-tables"
- fair-merge -- --box {box} "rat's runs use the 3B and 7B coder (GGUF, llama.cpp server, CPU) because of this box's memory; the 32B is for the user's own machine"

## from note self-debugging
# Want: what the code box holds that bears on this line of note self-debugging, quoted as written.
- fair-merge -- --box {box} "The 2025 follow-up finds feedback from the model's own unreliable tests can bias the repair"
- fair-merge -- --box {box} "rat hands the model what failed after each edit (hook-checks), from the repository's own tests, not the model's: the reliable kind of feedback"

## from note small-models-agents
# Want: what the code box holds that bears on this line of note small-models-agents, quoted as written.
- fair-merge -- --box {box} "Untuned models in a plain agent loop do badly: Qwen2.5-7B-Instruct with bash and ReAct solved 0.67% of SWE-bench Lite (2.67% with the EffGen scaffold)"
- fair-merge -- --box {box} "On SWE-MERA, Qwen2.5-Coder-32B-Instruct solved 12.9% and the 7B 2.7%"
- fair-merge -- --box {box} "Fine-tuned on agent work they rise sharply: SWE-Dev 7B 23.4%, 32B 36.6% (SWE-bench Verified, OpenHands); SWE-Gym 7B 10.6%, 32B 20.6%; SWE-Protégé 7B 42.4%; SWE-Star 7B 36.4%, 14B 52.8%, 32B 57.1%"
- fair-merge -- --box {box} "Across scaffolds a 32B gains about 1.6 times what a 7B does"
- fair-merge -- --box {box} "a small model in an open loop is where rat's seat fails (it loops)"
- fair-merge -- --box {box} "The pile has to carry the loop's work for small models, and stay out of the way of big ones"

## from rat's open list
# Want: what the code box holds that bears on this line of rat's open list, quoted as written.
- fair-merge -- --box {box} "The repository is --to"
- fair-merge -- --box {box} "A small benchmark"
- fair-merge -- --box {box} "exercise.py gives Exercism's Python exercises (the set Aider's benchmark uses) to the seat, y to everything, and lets each exercise's unchanged tests decide"
- fair-merge -- --box {box} "On five, the 3B coder passed 1"
- fair-merge -- --box {box} "fix's stages come first"
- fair-merge -- --box {box} "It may still pay on an edit that nearly works; held to edits of a few lines, it would cost nothing on the rest"
- fair-merge -- --box {box} "Steps were the same or fewer on every exercise but reverselinkedlist (7 against 6)"
- fair-merge -- --box {box} "Neither the tests nor the server are held to a memory limit"
- fair-merge -- --box {box} "With that, the 7B's own server still grew past 12 GB on three long sittings and was killed; rat saw 'no answer'"
- fair-merge -- --box {box} "rat sets no limit on either"
- fair-merge -- --box {box} "Python only"
- fair-merge -- --box {box} "Trails, edits, swaps and the tests are Python's"
- fair-merge -- --box {box} "Passing isn't right on weak tests"
- fair-merge -- --box {box} "With no model, 12 of the 40 QuixBugs pass; 3 were counted not right"
- fair-merge -- --box {box} "Looked at again (2026-12-09), one is wrong: depthfirstsearch's searchfrom(goalnode) for nextnode in"
- fair-merge -- --box {box} "A loop still costs minutes"
- fair-merge -- --box {box} "The trim undoes whole pieces"
- fair-merge -- --box {box} "A model's rewrite the tests need all of (getfactors, lcslength) stays a rewrite"
- fair-merge -- --box {box} "Seen on real fixes (2026-12-09, the 3B, 15 QuixBugs): it took something out of 11, and the 3B's shortestpaths came down to QuixBugs' own one-line fix, its negative-cycle check undone"
- fair-merge -- --box {box} "Two QuixBugs results not looked into"
- fair-merge -- --box {box} "Shaped in both tiers"
- fair-merge -- --box {box} "The model loaded inside rat is asked as a server's is, for an answer and the passages it cites, by llama.cpp's grammar, and held to them by sentence-check (--checked, always)"
- fair-merge -- --box {box} "Two questions, two models"
- fair-merge -- --box {box} "That's a check that it runs, not a measure; the describe-read study is where the small models are measured"
- fair-merge -- --box {box} "They are small"
- fair-merge -- --box {box} "40 QuixBugs bugs and plants rat made itself"
- fair-merge -- --box {box} "Real bugs in real projects (SWE-bench Lite or the like) would be the honest next measure"
- fair-merge -- --box {box} "QuixBugs' builder isn't in rat"
- fair-merge -- --box {box} "It turns the Hugging Face copy (Muennighoff/quixbugs) into a plants dir plant.py runs, and lived only in a session's scratch folder"
- fair-merge -- --box {box} "Its files have no final newline and rat writes one, so no fix reads 'as they were'"
- fair-merge -- --box {box} "Nothing yet takes a stranger from install to a first answer"
- fair-merge -- --box {box} "One command, one model, one folder, something working in five minutes"

## from the 7B couldn't fix
# Want: what the code box holds that bears on this line of the 7B couldn't fix, quoted as written.
- fair-merge -- --box {box} "while x is not y: steps.append((start, helper))"
- fair-merge -- --box {box} "return kth(above, k)"
- fair-merge -- --box {box} "longest = length + 1"
- fair-merge -- --box {box} "return [1] + (len(digit_list)) * [0] + [1]"
- fair-merge -- --box {box} "nodesvisited.add(node) return any(search_from(nextnode) for nextnode in node.successors)"
- fair-merge -- --box {box} "get_factors return []"
