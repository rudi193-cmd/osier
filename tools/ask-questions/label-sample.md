# Labeling sample: 60 of rat's questions
For each question, read the passages and write one label on the `Label:` line:
- `A 2 4` = the passages numbered 2 and 4 answer it or bear on it (what you would want served)
- `N` = nothing shown answers it (and you doubt the box holds it)
- `?` = cannot tell / the question is too vague to answer
Passages are the union of what three finders served, shuffled, finder not shown; 200 characters each.

## 1. [research] ConDefects contains 1,254 Java faulty programs and 1,625 Python faulty programs
(group: from condefects's README)
1. `read/pdf/1705.04149.pdf.txt:494` Closure-10 Program un- derstanding Understand the logic of faulty program and the functionalities of relevant objects and meth- ods. Lang-10 Math-6,9 Chart-3 Closure-9 Time-3,9 T able 3 Strategies app
2. `read/pdf/2306.09896.pdf.txt:29` et al., 2023), in which the model introspects and corrects mistakes in its own code. Figure 1 shows a typical workflow. First, a program is sampled from a code generation model; this program is then r
3. `read/pdf/1705.04149.pdf.txt:641` Program understanding is a complex process and here we try to describe it in terms of the general logic reasoning process. Given a faulty program, we try to infer likely constraints on program behavio
4. `read/pdf/2210.14179.pdf.txt:634` 6 open-source Java projects. Defects4J 2.0 contains 438 new bugs from 9 additional projects. Each bug in Defects4J also contains developer tests exposing the bug. 2) QuixBugs-Python and -Java [59]: A
5. `read/pdf/esem2026-34.pdf.txt:52` == page 2 34:2 Performance and Sustainability Trade-Offs in LLMs for Python Bug-Fixing Tasks 1 Introduction Large Language Models (LLMs) are increasingly used in software engineering tasks, including

Label: 

## 2. [code] The Seed-Coder paper notes the 7B-Instruct's self-reported Aider score (68.4%) differs from the official Aider leaderboard (57.9%), and used the leaderboard's
(group: from note qwen25-coder)
1. `ory/aider/ad19c7b5aaa63662f31784861277c725ae3046ea.part8.txt:3214` + - Aider will automatically attempt to fix any test failures. + + +### Aider v0.35.0 + +- Aider now uses GPT-4o by default. + - GPT-4o tops the [aider LLM code editing leaderboard](https://aider.
2. `papers/aider/HISTORY.md:1168` - Aider now uses GPT-4o by default. - GPT-4o tops the [aider LLM code editing leaderboard](https://aider.chat/docs/leaderboards/) at 72.9%, versus 68.4% for Opus. - GPT-4o takes second on [aider's
3. `ory/aider/37ab5e4b5602724796de017e2597b977f18d141d.part8.txt:3276` + - Aider will automatically attempt to fix any test failures. + + +### Aider v0.35.0 + +- Aider now uses GPT-4o by default. + - GPT-4o tops the [aider LLM code editing leaderboard](https://aider.
4. `ory/aider/59250e070e6472967b9c83069baa33eb32d69faf.part8.txt:3234` + - Aider will automatically attempt to fix any test failures. + + +### Aider v0.35.0 + +- Aider now uses GPT-4o by default. + - GPT-4o tops the [aider LLM code editing leaderboard](https://aider.
5. `ory/aider/fa3d7b14c0d23d475edb2713736ab8c62416c3bb.part8.txt:4392` + - Aider will automatically attempt to fix any test failures. + + +### Aider v0.35.0 + +- Aider now uses GPT-4o by default. + - GPT-4o tops the [aider LLM code editing leaderboard](https://aider.
6. `papers/aider/aider/website/_posts/2024-08-14-code-in-json.md:248` #### Notes on the aider leaderboard

Label: 

## 3. [research] Train an LM to become a better SWE (SWE-agent-LM-32B)
(group: from swe-smith's README)
1. `read/pdf/2504.21798.pdf.txt:332` Lingma-SWE-GPT-72B (Ma et al., 2024) SWE-SynInfer - - 28.8 Qwen3-235B-A22B (Qwen et al., 2025) OpenHands - - 34.4 R2E-Gym-32B (Jain et al., 2025) OpenHands 3.3k - 34.4 SWE-fixer-72B (Xie et al., 2025a
2. `read/pdf/2504.21798.pdf.txt:658` SWE-smith, we train SWE-agent-LM-32B, achieving a state-of-the-art 40.2% on SWE-bench Verified. Our experiments show how SWE-smith can be used to identify fundamental trends about developing SWE-agent
3. `read/pdf/2504.21798.pdf.txt:506` and specialist stage fine-tuning (42.4% vs. 33.3%) settings. 4.2 Analysis of Agent Behavior This section analyzes the behavior, failure modes, and efficiency of SWE-agent when run with SWE-agent-LM-32
4. `read/pdf/2504.21798.pdf.txt:2636` repositories. Trajectories are on average 58 turns long, meaning an LM typically takes 29 actions for a given demonstration trajectory. We visualize this distribution in Figure 21. F.4 Training Analys
5. `read/pdf/2511.05459.pdf.txt:1600` Qwen3-235B-A22B-Instruct-2507 https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507 Kimi-K2-Instruct-0905 https://huggingface.co/moonshotai/Kimi-K2-Instruct-0905 Deepseek-V3-0324 https://huggingfa
6. `read/pdf/2602.22124.pdf.txt:363` though stronger options exist today. SWE-Protégé-7B achieves up to 42.4% accuracy, exceeding the best prior open-weight scaling baseline SWE-agent-LM-32B (40.2%) by +2.2%, while substantially improvin

Label: 

## 4. [code] About a third of failing runs on software-analysis tasks hold compile-fix loops (three or more compile errors running)
(group: from note agent-loops)
1. `/moatless-tools/dec2c39e6c3712d112467c2f6e3c67e723ee71a9.txt:5581` + message="Unable to run Maven tests: " + "; ".join(error_details), + properties={"test_results": [], "fail_reason": "no_test_files"}, + ) + + start_tim
2. `/moatless-tools/eb1363b2523273008f51fdd305d900bf4ef90c35.txt:6280` + status=TestStatus.ERROR, + name="Maven compilation failed", + file_path=None, + failure_ou
3. `papers/moatless-tools/moatless/actions/run_maven_tests.py:201` # Create a response with the compilation errors response_msg = "Maven compilation failed. Tests cannot be run until compilation errors are fixed.\n\n" r
4. `h/evalution_result/gpt-35-turbo/debug/cpp_colon missing.json:1874` "test_result_dict": { "status_code": 20, "lang": "cpp", "run_success": false, "compile_error": "Line 2: Char 2: error: unknown type name 'fixed'
5. `papers/moatless-tools/moatless/actions/run_maven_tests.py:178` start_time = time.time() # First run 'mvn compile' to verify the project compiles logger.info("Running 'mvn compile' to verify the project compiles") try: c
6. `/moatless-tools/eb1363b2523273008f51fdd305d900bf4ef90c35.txt:6260` + message="Unable to run Maven tests: " + "; ".join(error_details), + properties={"test_results": [], "fail_reason": "no_test_files"}, + ) + + start_tim
7. `/moatless-tools/dec2c39e6c3712d112467c2f6e3c67e723ee71a9.txt:5601` + status=TestStatus.ERROR, + name="Maven compilation failed", + file_path=None, + failure_ou
8. `/moatless-tools/44852c4d90aa545b5f04beb941d024a2df92e9e6.txt:6260` + message="Unable to run Maven tests: " + "; ".join(error_details), + properties={"test_results": [], "fail_reason": "no_test_files"}, + ) + + start_tim
9. `ss-tools/44852c4d90aa545b5f04beb941d024a2df92e9e6.part16.txt:12456` + # Set flag to make the mock environment return a compilation failure + mock_environment.execute.simulate_compilation_failure = True + + result = await run_maven_tests_action.exe
10. `/moatless-tools/44852c4d90aa545b5f04beb941d024a2df92e9e6.txt:6280` + status=TestStatus.ERROR, + name="Maven compilation failed", + file_path=None, + failure_ou
11. `oatless-tools/moatless/feedback/maven_compilation_checker.py:64` # Run 'mvn compile' to check if the project compiles logger.info("Running 'mvn compile' to check if the project compiles") try: compile_output = await self._workspa

Label: 

## 5. [research] During a rollout, the agent may access only the problemstatement field of the Hugging Face dataset and the docker image of the task instance
(group: from swe-bench-live's README)
1. `read/pdf/2602.00887.pdf.txt:1132` //huggingface.co/docs/transformers/ transformers_agents, 2023. Documentation for the experimental Transformers Agents API from Hugging Face. 11
2. `read/pdf/2504.21798.pdf.txt:2137` successfully from the same Docker image. In other words, if I generate 100 bugs for a repository at some commit, instead of 100 Docker images, only a single Docker image is required to run inference o
3. `read/pdf/2407.16741.pdf.txt:291` == page 5 Published as a conference paper at ICLR 2025 runtime provides a rich set of observations about the current state of the browser, including HTML, DOM, accessibility tree (Mozilla), screenshot
4. `read/pdf/2504.21798.pdf.txt:908` about how we created the trajectories dataset, then provide additional ablations and results showcasing the effectiveness of SWE-smith as a dataset. SWE-smith Overview 3. Given an execution environmen
5. `read/pdf/2504.21798.pdf.txt:270` Scaling execution environments. Unlike SWE-bench which creates a Docker image per task instance, SWE-smith leverages a simpler design where tasks from the same repository share the same environment, r
6. `read/pdf/2507.11059.pdf.txt:442` Submission WorkflowTo participate in the eval- uation and have your agent’s results displayed on the leaderboard, one should follow these steps: 1. Dataset Acquisition:Download the SWE- MERA dataset f
7. `read/pdf/2504.21798.pdf.txt:929` Environment (Docker Image) Task Instances Synthesize Tasks Generate with LM Procedural Modification PR Mirroring Combine Bug Patches 1. Given a GitHub repository, turn it into an execution environment
8. `read/pdf/2306.14898.pdf.txt:834` __init__(self, data_path: str, image_name: str, **kwargs) • Validates that the dataset specified bydata_path is formatted correctly and can be used in an interactive setting. • Uses the Docker image s

Label: 

## 6. [research] A small benchmark
(group: from rat's open list)
1. `read/pdf/2403.04811.pdf.txt:1628` benchmark (Part 2)
2. `read/pdf/2602.00887.pdf.txt:597` == page 7 EFFGEN: Enabling Small Language Models as Capable Autonomous Agents Table 2.Main evaluation results across 13 benchmarks. Best results per model size inbold. EFFGENconsistently outperforms b
3. `read/pdf/2407.01502.pdf.txt:327` must be separate from, or at least variants of, model evaluation benchmarks. 5 Agent benchmarks allow shortcuts Benchmarks are useful if they give us an estimate of real-world accuracy. If a benchmark
4. `read/pdf/esem2026-34.pdf.txt:250` == page 6 34:6 Performance and Sustainability Trade-Offs in LLMs for Python Bug-Fixing Tasks Table 1Overview of selected models. Identifier Model Name Parameters Size Qwen1.5 Qwen2.5-Coder-1.5B 1.5B S
5. `read/pdf/2505.08903.pdf.txt:1401` benchmarks focus on a small set of widely used programming languages (e.g., Python, Java, and J. ACM, Vol. 37, No. 4, Article 111. Publication date: August 2025.
6. `read/pdf/2602.00887.pdf.txt:7332` The small model changed from the more specific correct answer (windowsill) to a related but less precise option based on retrieved content that did not contradict the original answer. V.9.4. QUANTITAT
7. `read/web/aider-benchmarks.html.txt:295` The benchmark

Label: 

## 7. [research] The evaluation script to evaluate the prediction patches of your agent on our public huggingface datasets: SWE-bench-Live/SWE-bench-Live (Python), SWE-bench-Live/MultiLang and SWE-bench-Live/Windows
(group: from swe-bench-live's README)
1. `read/pdf/2410.06992.pdf.txt:297` == page 8 Figure 7: SWE-Bench+ dataset compared to SWE-Bench 3 Building SWE-Bench+ To address the issues of the current SWE-Bench datasets and ensure a more accurate evaluation of the models’ effectiv
2. `read/pdf/2504.21798.pdf.txt:2532` curated from the main SWE-bench repository with the goal of making evaluation either more efficent or more reliable. Since evaluation on the entirety of SWE-bench is fairly costly and does not have as
3. `read/pdf/2511.05459.pdf.txt:120` 0.0 0.2 0.4 0.6 0.8 1.0 SWE-bench Pro SWE-bench Multilingual Multi-SWE- bench-mini SWE-bench-Live SWE-bench- Verified SWE-rebench SWE-Compass Python JavaScript TypeScript Go Java C C++ Rust Ruby PHP C
4. `read/pdf/2511.05459.pdf.txt:233` SWE-bench (Jimenez et al., 2024) and its variants — including Multimodal SWE-bench (Yang et al., 2025c), SWE-bench Multilingual (Yang et al., 2025a), SWE-bench-Live (Zhang et al., 2025a), SWE-Lancer (
5. `read/pdf/2405.15793.pdf.txt:259` avoids showing outdated file information. §A provides further implementation details. 4 Experimental Setup Datasets. We primarily evaluate on the SWE-bench dataset, which includes 2,294 task instances
6. `read/pdf/2505.08903.pdf.txt:2261` significant attention recently. SWE-bench comprises 2,294 issues collected from 12 open-source Python libraries, where LLMs are required to generate patches based on issue descriptions and the buggy r
7. `read/pdf/2511.05459.pdf.txt:1503` (a) Modified Lines Distribution 1 2-5 6-10 11-20 21-50 51-100 101-200 >200 Number of Files 0 100 200 300 400 500 600 700Number of Samples (b) Modified Files Distribution Figure 8: Distribution of modi
8. `read/pdf/2511.05459.pdf.txt:266` == page 4 Table 1: Comprehensive comparison of SWE-Compass with existing benchmarks across different dimen- sions. Benchmark # Samples Languages Task Types # Repos # Mod. Files (Avg.) HumanEval 164 Py
9. `read/pdf/2410.06992.pdf.txt:119` to 2024-08-22. As we show in Figure 1a, SWE-bench+ has no issues with solution leakage whereas all the other three datasets suffer from this. SWE-bench+ also has the lowest proportion of issues with w
10. `read/pdf/2602.22124.pdf.txt:630` SWE-bench. SWE-smith dataset.https://huggingface.co/datasets/SWE-bench/SWE-smith, 2026a. SWE-bench. SWE-smith Trajectories.https://huggingface.co/datasets/SWE-bench/SWE-smith-trajectories, 2026b. Fali

Label: 

## 8. [code] The user's own tests also found small models do better free-form, markdown working well
(group: from note let-me-speak-freely)
1. `rows/issues/swe-rebench-20936.json.part2.txt:1570` [66] ``` (as suggested in #238) This would allow users to freely create their own virtual readers / metadata parsers (whatever we call them #239) to deal with their own gnarly file formats, without re
2. `papers/aider/aider/website/docs/llms.md:30` - [OpenRouter offers free access to many models](https://openrouter.ai/models/?q=free), with limitations on daily usage. - Google's [Gemini 2.5 Pro Exp](/docs/llms/gemini.html) works very well with ai
3. `luation-harness/89b4c1d348ed6c277c4cf8f5e4f20b7171d92156.txt:127` Low temperatures generally work better for small $k$ in pass@k.
4. `papers/bigcode-evaluation-harness/docs/README.md:207` Low temperatures generally work better for small $k$ in pass@k.
5. `ory/aider/37ab5e4b5602724796de017e2597b977f18d141d.part4.txt:4916` +- Google's [Gemini 2.5 Pro Exp](/docs/llms/gemini.html) works very well with aider. + +## Local models +{: .no_toc } + +Aider can work also with local models, for example using [Ollama](/docs/llms/ol

Label: 

## 9. [research] [Update on June 20, 2024] AutoCodeRover(v20240620) now resolves 30.67% of issues (pass@1) in SWE-bench lite!
(group: from auto-code-rover's README)
1. `read/pdf/2404.05427.pdf.txt:835` Figure 8: The number of resolved tasks and token cost distri- butions of AutoCodeRover and Swe-agent. publicly available. When considering the combined three repeti- tions, AutoCodeRover takes 520 sec
2. `read/pdf/2404.05427.pdf.txt:39` as a test-suite is available. Experiments on the recently proposed SWE-bench-lite (300 real-life Github issues) show increased efficacy in solving Github issues (19% on SWE-bench-lite), which is highe
3. `read/pdf/2404.05427.pdf.txt:790` are taken from their technical report [ 40]. In this Devin partic- ular subset, AutoCodeRover successfully resolved 12.63% task instances on average in pass@1, and 18.77% of the task instances in pass
4. `read/pdf/2404.05427.pdf.txt:758` Swe-agent resolved 18% task instances. Moreover, we also investi- gated AutoCodeRover @3 in SWE-bench lite, in which the per- centage of resolved task instances increased to 26%. The results of AutoCo
5. `read/pdf/2404.05427.pdf.txt:770` == page 8 ISSTA ’24, September 16–20, 2024, Vienna, Austria Yuntong Zhang, Haifeng Ruan, Zhiyu Fan, and Abhik Roychoudhury Table 2: Overall Result of AutoCodeRover and baselines on full SWE-bench, SWE
6. `read/pdf/2408.02232.pdf.txt:722` == page 7 TABLE I: Comparison of efficacy/efficiency/cost on SWE-bench and SWE-bench Lite. Tool LLM Resolved% Avg. Time (s) Avg. Cost ($) Efficacy on SWE-bench (size=2294) AutoCodeRover GPT-4 12.42% (
7. `read/pdf/2404.05427.pdf.txt:1040` board [16] (refer Figure 11) which maintains the latest research effort of various recent agents. The most recent resolve rate on full SWE-bench leaderboard has reached 19.27% by Factory Code Droid as
8. `read/pdf/2411.00622.pdf.txt:664` AppMap Navie [19] GPT-4o 26.20% 21.67% Unknown AutoCodeRover [40] GPT-4o 28.80% 22.70% Unknown SWESynInfer Lingma SWE-GPT 72B 30.20% 22.00% $ - SWESynInfer GPT-4o 31.80% 20.67% $0.78 Agentless [40

Label: 

## 10. [research] Its files have no final newline and rat writes one, so no fix reads 'as they were'
(group: from rat's open list)
1. `papers/agentless.md:12` Why it matters for rat: rat's `fix` is the same shape (code finds the function a failing test lands in, the model is asked to fix only that function, the tests decide). It is evidence that a fixed pip
2. `papers/agentless-tables.md:77` ## Why it matters for rat - Agentless is the case for rat's `fix`: a fixed pipeline (find, patch, test, pick) beats an agent loop with the same model. rat's own data agrees: fix 14 of 15, the seat 4 o
3. `datasets/swe-bench-lite-100.json.txt:11503` [44] \ No newline at end of file
4. `datasets/swe-bench-verified-300.json.part2.txt:3303` [88] ### Sphinx extensions Custom extension using source-read event ### Extra tools _No response_ ### Additional context _No response_ source-read event does not modify include'd files source ### Desc
5. `read/pdf/2507.09089.pdf.txt:1971` == page 48 If you think that there’s a better label for things than one provided, feel free to add it + tag me in a comment on top of it. I can then add it to the list here :) The Labels Most Common 1
6. `papers/let-me-speak-freely-tables.md:112` ## Why it matters for rat - rat's seat holds a 3B or 7B to a JSON schema through the server's response_format. These tables say small models lose the most under exactly that, and the memory note on sm
7. `datasets/humanevalpack-python-100.json.txt:4863` [41] assert file_name_check('Is3youfault.txt') == 'Yes' assert file_name_check('no_one#knows.dll') == 'Yes' assert file_name_check('1I563_Yes3.exe') == 'No' assert file_name_check('I56

Label: 

## 11. [code] The page says the polyglot board replaced it; last updated April 12, 2025
(group: from note aider-leaderboard)
1. `papers/aider/aider/website/docs/leaderboards/refactor.md:72` mod_dates = [get_last_modified_date(file) for file in files] latest_mod_date = max(mod_dates) cog.out(f"{latest_mod_date.strftime('%B %d, %Y.')}") ]]]--> April 12, 2025. <!--[[[end]]]--> </p>
2. `ory/aider/fa3d7b14c0d23d475edb2713736ab8c62416c3bb.part2.txt:21529` --- /dev/null +++ b/aider/website/_posts/2024-12-21-polyglot.md @@ -0,0 +1,216 @@ +--- +title: o1 tops aider's new polyglot leaderboard +excerpt: o1 scores the top result on aider's new multi-language
3. `papers/swe-smith/docs/blog.html:35` Home • April 30, 2025
4. `ory/aider/59250e070e6472967b9c83069baa33eb32d69faf.part2.txt:20640` --- /dev/null +++ b/aider/website/_posts/2024-12-21-polyglot.md @@ -0,0 +1,216 @@ +--- +title: o1 tops aider's new polyglot leaderboard +excerpt: o1 scores the top result on aider's new multi-language
5. `papers/aider/aider/website/_posts/2024-12-21-polyglot.md:38` ## The polyglot benchmark
6. `ory/aider/37ab5e4b5602724796de017e2597b977f18d141d.part2.txt:20729` --- /dev/null +++ b/aider/website/_posts/2024-12-21-polyglot.md @@ -0,0 +1,216 @@ +--- +title: o1 tops aider's new polyglot leaderboard +excerpt: o1 scores the top result on aider's new multi-language
7. `papers/aider/aider/website/_posts/2024-12-21-polyglot.md:44` The new polyglot benchmark:
8. `ory/aider/59250e070e6472967b9c83069baa33eb32d69faf.part4.txt:4795` +<p class="post-date"> +Last updated +<!--[[[cog +import subprocess +import datetime + +result = subprocess.run(['git', 'log', '-1', '--format=%ct', 'aider/website/docs/legal/privacy.md'], capture_ou
9. `papers/aider/aider/website/docs/leaderboards/edit.md:127` mod_dates = [get_last_modified_date(file) for file in files] latest_mod_date = max(mod_dates) cog.out(f"{latest_mod_date.strftime('%B %d, %Y.')}") ]]]--> April 12, 2025. <!--[[[end]]]--> </p>
10. `history/aider/c4b06c0870d52355724fcc8bafc2dedd9e88a2a5.txt:16` - name: gpt-5-2025-08-07 edit_format: diff diff --git a/aider/website/_data/polyglot_leaderboard.yml b/aider/website/_data/polyglot_leaderboard.yml index b3122f0..c3815c3 100644 --- a/aider/websit
11. `papers/outlines/docs/features/models/mistral.md:283` *Last updated: October 2, 2025*
12. `ory/aider/37ab5e4b5602724796de017e2597b977f18d141d.part4.txt:4864` +<p class="post-date"> +Last updated +<!--[[[cog +import subprocess +import datetime + +result = subprocess.run(['git', 'log', '-1', '--format=%ct', 'aider/website/docs/legal/privacy.md'], capture_ou

Label: 

## 12. [research] To install the package, run:
(group: from llama-cpp-python's README)
1. `read/pdf/2504.21798.pdf.txt:1122` require an additional specifier that installs development packages as well (e.g. pip install -e .[dev] ). 3. To check whether the repository was installed successfully, run tests and see if they pass.
2. `read/pdf/2504.21798.pdf.txt:1117` 1. A good place to start is to look for a CONTRIBUTING.[md|rst] file, which will often contain instructions on how to install the repository and any dependencies it may have. Occasionally, the README.
3. `read/pdf/2504.21798.pdf.txt:1091` == page 19 SWE-smith: Scaling Data for Software Engineering Agents repository. No additional steps (e.g. pypi package downloads, conda environment setup) are performed. We run SWE-agent with claude-3-
4. `datasets/swe-bench-verified-400.json.txt:382` [1] WORKDIR /pyvista RUN git checkout patch-1 RUN pip install . RUN pip install -r requirements_docs.txt RUN (cd docs; make html) ``` **Expected behavior** A clear and concise description of what you
5. `read/pdf/2107.03374.pdf.txt:3337` as everyone else means one’s code will be more compatible (if one uses a package everyone knows they will inherently understand one’s use of it), more trustworthy (if one uses a package everyone alrea
6. `read/pdf/2504.21798.pdf.txt:1128` or environment.yml file. Also, be mindful of Ubuntu system dependencies that may need to be installed via apt-get (e.g. sudo apt-get install <package>). Once you are finished with installing the repos

Label: 

## 13. [code] Its edits carry code in JSON strings (old and new)
(group: from note code-in-json)
1. `story/swe-agent/83799e1bd418c6774c60b9367aab4e62e7d08e66.txt:1747` + cat <<'EOF' > newfile.py + import numpy as np + hello = "world" + print(hello) + EOF + ``` + + ### Edit files with sed: + ```bash + # Replace all occurre
2. `papers/swe-agent/config/bash_only.yaml:139` ### Edit files with sed: ```bash # Replace all occurrences sed -i 's/old_string/new_string/g' filename.py
3. `papers/aider/aider/website/docs/unified-diffs.md:134` Informally, this is probably because stuffing *source code* into JSON is complicated and error prone. Wrapping the python code `print("On Windows use \"C:\\\"")` as valid json is pretty painful and er
4. `apers/aider/aider/website/_posts/2023-12-21-unified-diffs.md:134` Informally, this is probably because stuffing *source code* into JSON is complicated and error prone. Wrapping the python code `print("On Windows use \"C:\\\"")` as valid json is pretty painful and er
5. `story/agentless/b926be70cb90e658a59f7b5bd9533f23224597f3.txt:98` - print(json.dumps(file_changes, indent=2)) - exit(0) - - edited_file = file_changes[0]["file"] - old_content = original_file_content - # Get new file - new_content = fake_gi
6. `story/agentless/b926be70cb90e658a59f7b5bd9533f23224597f3.txt:115` + original_file_content, new_file_content, edited_files + ): + old_content = o_file_content + new_content = n_file_content + + # Normalize file contents + def nor
7. `story/agentless/df092c28cf87936296c24af31cb90e33e6dd0fbc.txt:2997` + new_content = fake_git_apply("playground", edited_file, old_content, patch) + if new_content is None: + # Error during applying diff + # print("ERROR in applying patch") +

Label: 

## 14. [code] finding where the bug is matters as much as the model that repairs it
(group: from note blagent-localization)
1. `graph/self-repair/src/apps/models/OAIModel.py.txt:42` construct_repair_prompt (method) file: src/apps/models/OAIModel.py:171 name: OAIModel.construct_repair_prompt signature: construct_repair_prompt(self, spec, incorrect_code, error_message, explanation)
2. `papers/swe-agent/config/exotic/windowed_replace.yaml:83` 4. When you think you've fixed the bug, re-run the bug reproduction script to make sure that the bug has indeed been fixed.
3. `story/swe-smith/b084b88535e2b9085fbf667d1bd85d7b2ce7b56c.txt:9` * bug fixes
4. `graph/self-repair/src/humaneval/models/OAIModel.py.txt:36` get_repair_context (method) file: src/humaneval/models/OAIModel.py:66 name: OAIModel.get_repair_context signature: get_repair_context(self) called by: OAIModel.construct_repair_prompt at src/humaneval
5. `story/agentless/cd75efd93a6f046483aaa961da78f2267918443f.txt:6` diff --git a/agentless/repair/repair.py b/agentless/repair/repair.py index 88f1085..d255ab7 100644 --- a/agentless/repair/repair.py +++ b/agentless/repair/repair.py @@ -13,6 +13,7 @@ from agentless.ut
6. `graph/self-repair/src/humaneval/models/OAIModel.py.txt:42` construct_repair_prompt (method) file: src/humaneval/models/OAIModel.py:82 name: OAIModel.construct_repair_prompt signature: construct_repair_prompt(self, spec, incorrect_code, error_message, explanat
7. `graph/self-repair/src/apps/models/OAIModel.py.txt:36` get_repair_context (method) file: src/apps/models/OAIModel.py:135 name: OAIModel.get_repair_context signature: get_repair_context(self) called by: OAIModel.construct_repair_prompt at src/apps/models/O

Label: 

## 15. [research] - Python 3.8+ - C compiler - Linux: gcc or clang - Windows: Visual Studio or MinGW - MacOS: Xcode
(group: from llama-cpp-python's README)
1. `datasets/swe-bench-lite-100.json.part2.txt:3034` [97] python: 3.6.8 (default, Jun 4 2019, 11:38:34) [GCC 4.2.1 Compatible Apple LLVM 10.0.1 (clang-1001.0.46.4)] executable: /Users/tsweetser/.pyenv/versions/test/bin/python machine: Darwin-18
2. `datasets/swe-bench-verified-300.json.txt:2268` [8] INSTALLED VERSIONS ------------------ commit: None python: 3.8.2 | packaged by conda-forge | (default, Apr 24 2020, 08:20:52) [GCC 7.3.0] python-bits: 64 OS: Linux OS-release: 5.4.0-33-generic
3. `datasets/swe-bench-lite-200.json.txt:1865` [6] python: 3.10.6 (main, Aug 30 2022, 05:11:14) [Clang 13.0.0 (clang-1300.0.29.30)] executable: /Users/macbookpro/.local/share/virtualenvs/3e_VBrf2/bin/python machine: macOS-11.3-x86_64-i386-6
4. `datasets/swe-bench-verified-300.json.txt:21380` [75] System: python: 3.10.6 (main, Aug 30 2022, 05:11:14) [Clang 13.0.0 (clang-1300.0.29.30)] executable: /Users/macbookpro/.local/share/virtualenvs/3e_VBrf2/bin/python machine: macOS-11.3-x86_
5. `datasets/swe-bench-verified-300.json.txt:2619` [9] ------------------ commit: None python: 3.6.8 |Anaconda, Inc.| (default, Dec 30 2018, 01:22:34) [GCC 7.3.0] python-bits: 64 OS: Linux OS-release: 4.18.0-16-generic machine: x86_64 processor: x86_
6. `datasets/swe-bench-verified-400.json.txt:15436` [82] ## Tested on - 1.8 - 1.6.2 ## Reproduce: ``` root@d31ef1c26093:/# python3 Python 3.6.9 (default, Jan 26 2021, 15:33:00) [GCC 8.4.0] on linux
7. `datasets/swe-bench-lite-200.json.txt:16487` [85] ## Tested on - 1.8 - 1.6.2 ## Reproduce: ``` root@d31ef1c26093:/# python3 Python 3.6.9 (default, Jan 26 2021, 15:33:00) [GCC 8.4.0] on linux
8. `read/pdf/2604.11270.pdf.txt:230` == page 3 TABLE II BUILD SYSTEMS AND DEPENDENCIES INANALYSISBENCH. Repository Build toolchain Key dependencies Analysis tools: AFL++ Make; gcc/clang LLVM/clang (opt.) KLEE CMake LLVM; STP/Z3; klee-ucl

Label: 

## 16. [code] rat's runs use the 3B and 7B coder (GGUF, llama.cpp server, CPU) because of this box's memory; the 32B is for the user's own machine
(group: from note qwen25-coder)
1. `papers/llama-cpp-python/CHANGELOG.md:174` - feat: Update llama.cpp to ggerganov/llama.cpp@79e0b68c178656bb0632cb8602d2940b755077f8
2. `papers/llama-cpp-python/README.md:694` ```bash pip install 'llama-cpp-python[server]' python3 -m llama_cpp.server --model models/7B/llama-model.gguf ```
3. `papers/llama-cpp-python/README.md:701` ```bash CMAKE_ARGS="-DGGML_CUDA=on" FORCE_CMAKE=1 pip install 'llama-cpp-python[server]' python3 -m llama_cpp.server --model models/7B/llama-model.gguf --n_gpu_layers 35 ```
4. `lama-cpp-python/65b50ca36af4a00096267ef7b400f82933c33b9d.txt:4236` +`llama-cpp-python` offers a web server which aims to act as a drop-in replacement for the OpenAI API. +This allows you to use llama.cpp compatible models with any OpenAI compatible client (language l
5. `lama-cpp-python/f0bf326a9afcac3f2a61ff0dcdf01164999df1aa.txt:20` ## [0.3.31] diff --git a/vendor/llama.cpp b/vendor/llama.cpp index 92e854a..b3fed31 160000 --- a/vendor/llama.cpp +++ b/vendor/llama.cpp @@ -1 +1 @@ -Subproject commit 92e854ab836254bb7f2eb49babd5613
6. `lama-cpp-python/65b50ca36af4a00096267ef7b400f82933c33b9d.txt:5045` + - **ggufv2** + - file name ends with **Q4_0.gguf** - indicating it is 4bit quantized, with quantisation method 0 + +https://huggingface.co/TheBloke/CodeLlama-7B-GGUF + + +**(6) run the llama-cpp-pyt
7. `papers/llama-cpp-python/README.md:713` ```bash python3 -m llama_cpp.server --model models/7B/llama-model.gguf --chat_format chatml ```

Label: 

## 17. [research] Using the test results, Agentless re-ranks all remaining patches to selects one to submit
(group: from agentless's README)
1. `read/pdf/2407.01489.pdf.txt:1073` that later samples may be ignored since it is difficult for them to offset the majoritively voted patch. Interestingly, we can also see from the figure that if we consider all patch samples (instead o
2. `read/pdf/2407.01489.pdf.txt:613` that do not output Issue reproduced. Finally, we normalize each test (remove comments, extra spaces, and normalize test names) and then select the test with the highest number of occurrence as the fin
3. `read/pdf/2407.01489.pdf.txt:629` and can potentially be incorrect/imprecise, it could be possible that no patch can pass the reproduction test; in that case, AGENTLESS will fall back on only using the regression test results for sele
4. `read/pdf/2407.01489.pdf.txt:401` the LLM to sample multiple reproduction tests that aim to replicate the original issue 7 , and then select the optimal one based on actual execution results on the original codebase 8 . AGENTLESS uses
5. `read/pdf/2207.08281.pdf.txt:1136` with and without re-ranking (dotted line represents the average patch ranking for each strategy). We observe that on average the correct patch is ranked 612th without using the re-ranking strategy. Wh
6. `read/pdf/2407.01489.pdf.txt:111` == page 3 repair, AGENTLESS takes the localized edit locations and generates multiple candidate patches in a simple diff format. At the same time, AGENTLESS generates reproduction tests that can repro

Label: 

## 18. [research] Seen on real fixes (2026-12-09, the 3B, 15 QuixBugs): it took something out of 11, and the 3B's shortestpaths came down to QuixBugs' own one-line fix, its negative-cycle check undone
(group: from rat's open list)
1. `read/pdf/2210.14179.pdf.txt:706` == page 7 TABLE V: Single line APR Dataset GPT-Neo125M GPT-Neo1.3B GPT-Neo2.7B GPT-J GPT-NeoX CodeT5 INCODER1.3B INCODER6.7B Codexsingle-line Codexsuffix Defects4J 1.2 5 / 10 12 / 20 13 / 21 16 / 26 2
2. `read/pdf/2210.14179.pdf.txt:650` where the results were reproducible by us. TABLE III: Complete function APR Dataset GPT-Neo125M GPT-Neo1.3B GPT-Neo2.7B GPT-J GPT-NeoX Codex Defects4J 1.2 6 / 8 7 / 16 10 / 24 14 / 31 18 / 36 63 / 102
3. `read/pdf/2210.14179.pdf.txt:634` 6 open-source Java projects. Defects4J 2.0 contains 438 new bugs from 9 additional projects. Each bug in Defects4J also contains developer tests exposing the bug. 2) QuixBugs-Python and -Java [59]: A
4. `read/pdf/2210.14179.pdf.txt:922` == page 9 TABLE VIII: Additional baseline comparison Tools / Models Defects4J 2.0(78 bugs) QuixBugs-Java(40 bugs) QuixBugs-Python(40 bugs) AlphaRepair 35 28 27 RewardRepair 25 20 - DeepDebug - - 21 Re
5. `read/pdf/2210.14179.pdf.txt:759` of correct and plausible fixes across all repair datasets. This shows that for repair, successfully utilizing the code after the buggy lines is important for fixing bugs . TABLE VI: Patch generation s
6. `read/pdf/2304.00385.pdf.txt:855` repair scenario separately in later RQs. Defects4j 2.0 consists of 438 new bugs across 9 additional projects. We select only the 82 single-line bugs within Defects4j 2.0 which is the main setting used
7. `papers/patch-overfitting.md:14` Why it matters for rat: rat's `loose` says when the tests don't decide a fixed line (other changes pass too), and the trim and `unread` look for pieces the tests don't need. These are overfitting chec
8. `read/pdf/2401.04621.pdf.txt:355` Incorrect data structure constant None Missing function call None Missing line None Table 4: The correspondence of bug type of QuixBugs (Lin et al., 2017) in DebugBench. The bug types in QuixBugs are

Label: 

## 19. [research] [April 08, 2024] First release of AutoCodeRover(v20240408) resolves 19% of issues in SWE-bench lite (pass@1), improving over the current state-of-the-art efficacy of AI software engineers
(group: from auto-code-rover's README)
1. `read/pdf/2404.05427.pdf.txt:727` erated patches by AutoCodeRover is evaluated on the official SWE-bench docker environment. 6 Evaluation 6.1 RQ1: Overall Effectiveness We first measure the overall effectiveness of AutoCodeRover and b
2. `read/pdf/2407.01489.pdf.txt:1503` [3] 2024. Alex SIMA. https://github.com/swe-bench/experiments/tree/main/ evaluation/lite/20240706_sima_gpt4o. [4] 2024. Amazon Q Developer The most capable generative AI–powered assistant for software
3. `read/pdf/2408.02232.pdf.txt:744` Lite, compared to the previously top-performing group of tools which resolved approximately 26% to 27% of the is- sues, SpecRover improved the efficacy to 31%. This efficacy improvement is also eviden
4. `read/pdf/2408.02232.pdf.txt:1294` We share full public access of the source code and ex- perimental artifacts of SpecRover at https://zenodo.org/doi/10. 5281/zenodo.13161650. We are continuously improving the efficacy and usability of
5. `read/pdf/2404.05427.pdf.txt:39` as a test-suite is available. Experiments on the recently proposed SWE-bench-lite (300 real-life Github issues) show increased efficacy in solving Github issues (19% on SWE-bench-lite), which is highe
6. `read/pdf/2408.02232.pdf.txt:722` == page 7 TABLE I: Comparison of efficacy/efficiency/cost on SWE-bench and SWE-bench Lite. Tool LLM Resolved% Avg. Time (s) Avg. Cost ($) Efficacy on SWE-bench (size=2294) AutoCodeRover GPT-4 12.42% (
7. `read/pdf/2408.02232.pdf.txt:1323` K. R. Narasimhan, “SWE-bench: Can language models resolve real- world github issues?” in The Twelfth International Conference on Learning Representations , 2024. [Online]. Available: https: //openrevi
8. `read/pdf/2404.05427.pdf.txt:141` we posit AutoCodeRover as an approach that gleans specification from software structure, which is used to guide the patching. The code search in AutoCodeRover is a vehicle for inferring specifi- catio

Label: 

## 20. [code] Seen on real fixes (2026-12-09, the 3B, 15 QuixBugs): it took something out of 11, and the 3B's shortestpaths came down to QuixBugs' own one-line fix, its negative-cycle check undone
(group: from rat's open list)
1. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:1` QuixBugs
2. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:15` get_prompt (method) file: bigcode_eval/tasks/quixbugs.py:62 name: QuixBugs.get_prompt signature: get_prompt(self, doc) called by: QuixBugs.postprocess_generation at bigcode_eval/tasks/quixbugs.py:96
3. `bugs/quixbugs/README.md:5` For more details, see the ["QuixBugs: A Multi-Lingual Program Repair Benchmark Set Based on the Quixey Challenge"](quixbugs.pdf). Researchers at KTH have run 5 repair systems on the Java version of Qu
4. `luation-harness/35dab0e4c119ca7fbba70c9c7eb2a183ad0db852.txt:18` TASK_REGISTRY = { **apps.create_all_tasks(), @@@ -12,11 -13,14 +13,15 @@@ "conala": conala.Conala, "concode": concode.Concode, **ds1000.create_all_tasks(), - "humaneval":
5. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:32` postprocess_generation (method) file: bigcode_eval/tasks/quixbugs.py:96 name: QuixBugs.postprocess_generation signature: postprocess_generation(self, generation, idx) calls: QuixBugs.get_dataset at bi
6. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:9` get_dataset (method) file: bigcode_eval/tasks/quixbugs.py:58 name: QuixBugs.get_dataset signature: get_dataset(self) called by: QuixBugs.postprocess_generation at bigcode_eval/tasks/quixbugs.py:96

Label: 

## 21. [research] Neither the tests nor the server are held to a memory limit
(group: from rat's open list)
1. `datasets/swe-bench-verified-100.json.txt:8508` [38] for conn in connections.all(): # If using in-memory sqlite databases, pass the connections to # the server thread. if conn.vendor == 'sqlite' and c
2. `read/pdf/2602.00887.pdf.txt:4580` File Content Limits.To prevent memory exhaustion from processing large files, the file operations tool enforces strict size limits on all operations. Read operations are capped at 10MB per file by def
3. `read/pdf/2203.11171.pdf.txt:1601` Based on this premise, can we conclude the hypothesis "Neither Vrenna nor myself have ever fought him." is true? OPTIONS: - yes - no - it is not possible to tell A: "Vrenna and I both" contradicts "ne
4. `datasets/swe-bench-verified-100.json.txt:8469` [38] "the sqlite backend's close() method is a no-op when using an " "in-memory database": { 'servers.test_liveserverthread.LiveServerThreadTest.
5. `datasets/swe-bench-verified-100.json.txt:9967` [44] (expressions.tests.CombinedExpressionTests)", "test_optimizations (expressions.tests.ExistsTests)", "test_equal (expressions.tests.SimpleExpressionTests)", "test_hash (expressions.tests.SimpleExp
6. `datasets/swe-bench-verified-100.json.txt:8540` [38] @@ -1593,7 +1601,7 @@ def _create_server_thread(cls, connections_override): def _tearDownClassInternal(cls): # Terminate the live server's thread. cls.server_thread.termina

Label: 

## 22. [code] One command, one model, one folder, something working in five minutes
(group: from rat's open list)
1. `rows/issues/swe-bench-live-verified-300.json.part18.txt:5926` [70] requests (PRs). If there are none, feel free to start working on it. If there is an open PR, please collaborate on the work by reviewing it rather than duplicating it in a competing PR. If someth
2. `bugs/quixbugs/python_programs/topological_ordering_test.py:49` five.outgoing_nodes = [two, zero] four.outgoing_nodes = [zero, one] two.incoming_nodes = [five] two.outgoing_nodes = [three] zero.incoming_nodes = [five, four] one.incoming_nod
3. `papers/aider/benchmark/benchmark.py:603` if variants["model"]: a_model = set(variants["model"]).pop() command = f"aider --model {a_model}" print(f" command: {command}")
4. `rows/issues/swe-bench-live-verified-200.json.part32.txt:3629` [93] collaborate on the work by reviewing it rather than duplicating it in a competing PR. If something is unclear, please reach out on any of our [communication channels](https://matplotlib.org/stabl
5. `comments/swe-agent/sweagent/tools/parsing.py.txt:98` Expects the model response to be a single command.
6. `bugs/quixbugs/python_testcases/test_topological_ordering.py:57` five.outgoing_nodes = [two, zero] four.outgoing_nodes = [zero, one] two.incoming_nodes = [five] two.outgoing_nodes = [three] zero.incoming_nodes = [five, four] one.incoming_nod
7. `uixbugs/correct_python_programs/topological_ordering_test.py:49` five.outgoing_nodes = [two, zero] four.outgoing_nodes = [zero, one] two.incoming_nodes = [five] two.outgoing_nodes = [three] zero.incoming_nodes = [five, four] one.incoming_nod

Label: 

## 23. [code] Table 19 (Aider) was checked against the PDF (read/pdf/2409.12186.pdf.txt); it matches the Aider leaderboard's pass@2 figures for 0.5B, 3B and 7B (see aider-leaderboard)
(group: from note qwen25-coder-tables)
1. `papers/aider/aider/website/docs/llms.md:44` Check [Aider's LLM leaderboards](https://aider.chat/docs/leaderboards/) to see which models work best with aider.
2. `ory/aider/ad19c7b5aaa63662f31784861277c725ae3046ea.part2.txt:15572` + ci.update(); + } + } + } + } + }); + + updateChart(); + }); +</script> diff --git a/aider/website/_includes/leaderboard_table.js b/aider/website/_
3. `history/aider/c41ef3b85b071290448cc4c2c4ea6b59d46d6efb.txt:5` Co-authored-by: aider (gpt-5.3-codex) <aider@aider.chat>
4. `history/aider/413149e9c848f0e22ef21ff02996e6b0b99432f0.txt:5` Co-authored-by: aider (gpt-5.2-codex) <aider@aider.chat>
5. `ory/aider/fa3d7b14c0d23d475edb2713736ab8c62416c3bb.part2.txt:16464` + ci.update(); + } + } + } + } + }); + + updateChart(); + }); +</script> diff --git a/aider/website/_includes/leaderboard_table.js b/aider/website/_
6. `ory/aider/37ab5e4b5602724796de017e2597b977f18d141d.part2.txt:15661` + ci.update(); + } + } + } + } + }); + + updateChart(); + }); +</script> diff --git a/aider/website/_includes/leaderboard_table.js b/aider/website/_
7. `ory/aider/59250e070e6472967b9c83069baa33eb32d69faf.part2.txt:15572` + ci.update(); + } + } + } + } + }); + + updateChart(); + }); +</script> diff --git a/aider/website/_includes/leaderboard_table.js b/aider/website/_

Label: 

## 24. [code] fix's stages come first
(group: from rat's open list)
1. `comments/outlines/src/outlines/exceptions.py.txt:354` NewConnectionError subclasses ConnectTimeoutError, so it must come first
2. `e/condefects/Code/abc258_d/Python/45041498/correctVersion.py:21` else: time = s[max_stage] + bs[max_stage] * (x-max_stage-1)
3. `rows/issues/swe-bench-live-verified-300.json.part24.txt:6246` [90] test/unit/rules/resources/codepipeline/test_pipeline_first_stage_has_source.py::test_validate[Build-path5-expected5] test/unit/rules/resources/codepipeline/test_pipeline_first_stage_has_source.py
4. `rows/issues/swe-bench-live-verified-300.json.part24.txt:6241` [90] test/unit/rules/resources/codepipeline/test_pipeline_first_stage_has_source.py::test_validate[Source-path2-expected2] test/unit/rules/resources/codepipeline/test_pipeline_first_stage_has_source.p
5. `ve/condefects/Code/abc258_d/Python/45041498/faultyVersion.py:21` else: time = s[max_stage] + bs[max_stage] * (x-max_stage-1)

Label: 

## 25. [code] the first run of a test that loops waits 120 seconds
(group: ask across it)
1. `papers/swe-agent/sweagent/agent/models.py:58` retries: int = 20 """Number of retries""" min_wait: float = 10 """Minimum wait time between retries (random exponential wait)""" max_wait: float = 120 """Maximum wait time betw
2. `comments/swe-agent/docs/usage/containers_sentinel.sh.txt:21` Wait 600 seconds (10 minutes) before running again
3. `ss-tools/dec2c39e6c3712d112467c2f6e3c67e723ee71a9.part25.txt:156` \"test_runner_hostname (admin_scripts.tests.ManageRunserver)\", \"test_runner_hostname_ipv6 (admin_scripts.tests.ManageRunserver)\", \"test_runserver_addrport (admin_scripts.tests.ManageRunserver)\",
4. `rows/issues/swe-rebench-21136.json.txt:20108` [36] server = loop.run_until_complete(f) self.server = server @@ -271,7 +271,7 @@ class Acceptor(object): self.server.close() - f = asyncio.async(self.server.wait_clo
5. `rows/issues/swe-bench-live-verified-200.json.part13.txt:1446` [29] tests/test_visitors/test_ast/test_loops/test_loops/test_infinite_while_loops.py::test_correct_while_loops_function[async_wrapper-return-\ndef tests/test_visitors/test_ast/test_loops/test_loops/te
6. `alution_result/gpt-35-turbo/debug/cpp_undefined methods.json:1730` "fixing_exp": "\nChanged condition of break in first loop. Fixed typo \"myMin\" to \"min\".\n", "test_result_bool": false, "test_result_dict": { "status_code": 11,

Label: 

## 26. [code] 'diff-fenced' = the same, with the file name inside the fence
(group: from note aider-leaderboard)
1. `ory/aider/37ab5e4b5602724796de017e2597b977f18d141d.part4.txt:6282` +from flask import Flask +>>>>>>> REPLACE +``` +```` + +## diff-fenced + +The "diff-fenced" edit format is based on the diff format, but +the file path is placed inside the fence. +It is primarily use
2. `papers/aider/aider/website/docs/more/edit-formats.md:62` The "diff-fenced" edit format is based on the diff format, but the file path is placed inside the fence. It is primarily used with the Gemini family of models, which often fail to conform to the fenci
3. `ory/aider/59250e070e6472967b9c83069baa33eb32d69faf.part4.txt:6213` +from flask import Flask +>>>>>>> REPLACE +``` +```` + +## diff-fenced + +The "diff-fenced" edit format is based on the diff format, but +the file path is placed inside the fence. +It is primarily use
4. `comments/moatless-tools/moatless/repository/git.py.txt:272` Get the diff for the specific file
5. `ory/aider/ad19c7b5aaa63662f31784861277c725ae3046ea.part4.txt:6213` +from flask import Flask +>>>>>>> REPLACE +``` +```` + +## diff-fenced + +The "diff-fenced" edit format is based on the diff format, but +the file path is placed inside the fence. +It is primarily use
6. `papers/aider/aider/website/docs/more/edit-formats.md:60` ## diff-fenced
7. `ory/aider/fa3d7b14c0d23d475edb2713736ab8c62416c3bb.part4.txt:7780` +Edits are formatted using a syntax similar to the git merge conflict resolution markings, +with the file path right before a fenced block: + +```` +mathweb/flask/app.py +``` +<<<<<<< SEARCH +from fla

Label: 

## 27. [research] This is is the accompanying repository for the paper Is Self-Repair a Silver Bullet for Code Generation?, presented at the Twelfth International Conference on Learning Representations (Vienna, May 2024)
(group: from self-repair's README)
1. `read/pdf/2407.01489.pdf.txt:1694` [68] Seokhyeon Moon, Yunho Kim, Moonzoo Kim, and Shin Yoo. 2014. Ask the mutants: Mutating faulty programs for fault localization. In 2014 IEEE Seventh International Conference on Software Testing, Ve
2. `read/pdf/2503.09089.pdf.txt:1386` and Bing Xiang. 2024. CODE REPRESENTATION LEARNING AT SCALE. In The Twelfth Interna- tional Conference on Learning Representations. Albert Örwall. 2024. Moatless tools.
3. `read/pdf/2501.12793.pdf.txt:745` Pengcheng Yin. Next: Teaching large language models to reason about code execution. In Forty-first International Conference on Machine Learning, ICML 2024, Vienna, Austria, July 21-27, 2024. OpenRevie
4. `read/pdf/2406.01297.pdf.txt:1714` == page 18 Theo X. Olausson, Jeevana Priya Inala, Cheng- long Wang, Jianfeng Gao, and Armando Solar- Lezama. 2024. Is self-repair a silver bullet for code generation? In The Twelfth International Conf
5. `read/pdf/2412.21139.pdf.txt:980` agent environment. In Forty-first International Confer- ence on Machine Learning, ICML 2024, Vienna, Austria, July 21-27, 2024. OpenReview.net, 2024. URLhttps: //openreview.net/forum?id=kXHgEYFyf3. Ji
6. `read/pdf/2312.02120.pdf.txt:1085` Solar-Lezama, A. Is self-repair a silver bullet for code generation? In The Twelfth International Conference on Learning Representations , 2024. URL https:// openreview.net/forum?id=y0GJXRungR. OpenAI
7. `read/pdf/2409.12917.pdf.txt:746` T. X. Olausson, J. P. Inala, C. Wang, J. Gao, and A. Solar-Lezama. Is self-repair a silver bullet for code generation? InThe Twelfth International Conference on Learning Representations, 2023. 15

Label: 

## 28. [research] Real bugs in real projects (SWE-bench Lite or the like) would be the honest next measure
(group: from rat's open list)
1. `read/pdf/2503.18455.pdf.txt:25` on critical actions to ensure models meet real-world requirements. We evaluate SEAlign on three standard agentic benchmarks for real- world software engineering, including HumanEvalFix, SWE-Bench- Lit
2. `read/pdf/2411.00622.pdf.txt:576` RQ4: To what extent does the inherent randomness of large language models impact the consis- tency of Lingma SWE-GPT’s performance? 4.1 Benchmark and Evaluation Metric SWE-bench Verified and SWE-bench
3. `read/pdf/2503.18455.pdf.txt:551` We conduct our main experiments upon three benchmarks,i.e. SWE- Bench-Lite [12], SWE-Bench-Verified [25], and HumanEvalFix [24]. ❶ SWE-Bench-Lite [12] is a subset of SWE-Bench. The original SWE-Bench
4. `read/pdf/2404.05427.pdf.txt:291` on resolving GitHub issues from a real-life dataset. 2.2 LLM Agents for SE and Dataset SWE-bench lite [17] is a benchmark that aims to evaluate the capa- bilities of large language models in resolving
5. `read/pdf/2404.05427.pdf.txt:39` as a test-suite is available. Experiments on the recently proposed SWE-bench-lite (300 real-life Github issues) show increased efficacy in solving Github issues (19% on SWE-bench-lite), which is highe
6. `read/pdf/2407.01489.pdf.txt:1271` SWE-bench Lite for comparison. While the general ranking of all approaches stay roughly the same, we do observe some small ranking changes. Compared to the original SWE-bench Lite, our filtered benchm
7. `papers/bugsinpy.md:1` # BugsInPy: real Python bugs from real projects
8. `read/pdf/2411.00622.pdf.txt:174` retaining high-quality instances that closely mimic real-world software development practices. Our extensive evaluation on SWE-bench Verified and SWE-bench Lite demonstrates the effec- tiveness of Lin
9. `read/pdf/2503.18455.pdf.txt:558` implementing new features. To better accommodate functional bug- fixing objectives, SWE-Bench-Lite is curated, containing 300 test instances and 23 development instances sampled from SWE-Bench. The in

Label: 

## 29. [code] find the best LLM differs by language, so one model for every language is hard
(group: from note bugsinpy)
1. `ory/aider/fa3d7b14c0d23d475edb2713736ab8c62416c3bb.part4.txt:4754` +## Why is the LLM speaking to me in an unexpected language? + +Aider goes to some effort to prompt the model to use the language that is configured +for your system. +But LLMs aren't fully reliable,
2. `papers/aider/aider/website/docs/faq.md:335` You can explicitly set the language that aider tells the model to use with `--chat-language <language>`. But the LLM may not comply.
3. `papers/aider/aider/website/docs/languages.md:8` Aider should work well with most popular coding languages. This is because top LLMs are fluent in most mainstream languages, and familiar with popular libraries, packages and frameworks.
4. `rows/issues/swe-bench-live-verified-000.json.part18.txt:7013` [62] + assert mock_run.called + cell_args = mock_run.call_args.args[0] + assert cell_args.model_id == "some-different-llm" + + +def test_default_model_error_line(ip): + ip.conf
5. `comments/aider/aider/commands.py.txt:88` Switch the Main Model to a new LLM
6. `ory/aider/37ab5e4b5602724796de017e2597b977f18d141d.part7.txt:5705` + self.verify_ssl = verify_ssl + if voice_language == "auto": + voice_language = None + + self.voice_language = voice_language + + self.help = None + + def cm
7. `papers/aider/aider/website/docs/usage/lint-test.md:34` To specify different linters based on the code language, use `--lint "language: cmd"`.

Label: 

## 30. [code] longest = length + 1
(group: from the 7B couldn't fix)
1. `bugs/quixbugs/correct_python_programs/lis.py:12` if length == longest or val < arr[ends[length + 1]]: ends[length + 1] = i longest = max(longest, length + 1)
2. `bugs/quixbugs/java_programs/LIS.java:29` if (length == longest || val < arr[ends.get(length+1)]) { ends.put(length+1, i); longest = length + 1; }
3. `bugs/quixbugs/correct_python_programs/lis.py:29` if length == longest or val < arr[ends[length + 1]]: ends[length + 1] = i longest = max(length + 1, longest)
4. `bugs/quixbugs/correct_java_programs/LIS.java:29` if (length == longest || val < arr[ends.get(length+1)]) { ends.put(length+1, i); longest = Math.max(longest,length + 1); }
5. `bugs/quixbugs/python_programs/lis.py:12` if length == longest or val < arr[ends[length + 1]]: ends[length + 1] = i longest = length + 1

Label: 

## 31. [research] Test your installation by running: bash python -m evaluation.evaluation \ --dataset SWE-bench-Live/MultiLang \ --instanceids rsyslogrsyslog-6047 \ --platform linux \ --patchdir gold \ --outputdir logs/test \ --workers 1 \ --overwrite 1
(group: from swe-bench-live's README)
1. `datasets/swe-bench-verified-300.json.txt:12932` [41] but when running with `--pdb`, the teardown seems executed: ``` $ pytest --pdb test_repro.py ============================= test session starts ============================== platform linux -- Py
2. `read/pdf/2310.06770.pdf.txt:1222` PASS TO FAIL, and PASS TO PASS, and the values are lists of tests. By “caching” these results, we remove the need to re-run the solution δ at evaluation time (although re-running is an available optio
3. `read/pdf/2405.15793.pdf.txt:2385` SWE-bench [20] and HumanEvalFix [ 32]. Both datasets have been released under permissive software licenses that allow for evaluation use, and can be used in proprietary systems. Table 12: Information
4. `datasets/swe-bench-verified-300.json.txt:9493` [31] ===================================== test session starts ====================================== platform linux -- Python 3.10.5, pytest-7.1.2, pluggy-1.0.0 rootdir: [...] collected 1 item
5. `read/pdf/2410.06992.pdf.txt:166` SWE-Bench Full evaluation repository and selected only those with logs con firming that all tests passed following the application of the generated patches. 2.1 Critical issues of SWE-Bench Among the
6. `read/pdf/2405.15793.pdf.txt:259` avoids showing outdated file information. §A provides further implementation details. 4 Experimental Setup Datasets. We primarily evaluate on the SWE-bench dataset, which includes 2,294 task instances

Label: 

## 32. [research] return [1] + (len(digit_list)) * [0] + [1]
(group: from the 7B couldn't fix)
1. `datasets/humanevalpack-python-100.json.txt:3081` [26] count_digit = dict([(i, 0) for i in lst]) for i in lst: count_digit[i]+=1 if all(lst[i-1] <= lst[i] for i in range(1, len(lst))): return True else: return
2. `read/pdf/2304.05128.pdf.txt:1281` series = [1, 3, 2, -1, -3, -2] series_index = 0 result = 0 for i in range((len(num) - 1), -1, -1): digit = (num[i] - ’0’) result += (digit * series[ series_index]) series_index = ((series_index + 1) %
3. `datasets/swe-bench-lite-200.json.txt:8584` [44] + parts.insert(0, ' ' * (len(parts[0]))) + flag[i] = 1 + + for i, parts in enumerate(o1): + lengths.append(len(parts[flag[i]]))
4. `datasets/swe-bench-verified-400.json.txt:5173` [29] - return _af_new(list(range(size or 0))) + return cls._af_new(list(range(size or 0))) elif len(args) > 1: # c - return _af_new(Cycle(*args).list(size))
5. `datasets/humanevalpack-python-100.json.txt:979` [8] def digits_sum(n): neg = 1 if n < 0: n, neg = -1 * n, -1 n = [int(i) for i in str(n)] n[0] = n[0] * neg return sum(n) return len(list(filter(lambda
6. `datasets/swe-bench-lite-100.json.txt:5110` [22] + labels_list = [ + "[0.90]", + "[0.99]", + "[1.0]", + "[-1.00]", + "[0.00]", + "[1.00]", + "[0.09]", + "[0.009]", + "[0.0009]",
7. `datasets/humanevalpack-python-100.json.txt:988` [8] def digits_sum(n): neg = 1 if n < 0: n, neg = -1 * n, -1 n = [int(i) for i in str(n)] n[0] = n[0] * neg * -1 return sum(n) return len(list(filter(l
8. `datasets/humanevalpack-python-100.json.txt:3068` [26] count_digit = dict([(i, 0) for i in lst]) for i in lst: count_digit[i]+=1 if any(count_digit[i] > 2 for i in lst): return False if all(lst[i-1] <= lst[i] for i in

Label: 

## 33. [code] The repository is --to
(group: from rat's open list)
1. `/moatless-tools/93196e883e99c8f43248096eba3678f0d11cdf62.txt:3731` diff --git a/moatless/repository/repository.py b/moatless/repository/repository.py index a149a10..a005c2a 100644 --- a/moatless/repository/repository.py +++ b/moatless/repository/repository.py @@ -6,6
2. `rows/issues/swe-bench-live-verified-400.json.part12.txt:13050` [43] tests/repositories/test_repository_pool.py::test_repository_explicit_repositories_do_not_show tests/repositories/test_repository_pool.py::test_pool_find_packages_only_considers_supplemental_when_
3. `/moatless-tools/267d6eb13345276de541a1c80df7bd53d1fd3e95.txt:5203` diff --git a/moatless/repository/repository.py b/moatless/repository/repository.py index a149a10..a005c2a 100644 --- a/moatless/repository/repository.py +++ b/moatless/repository/repository.py @@ -6,6
4. `graph/moatless-tools/moatless/actions/action.py.txt:67` _repository (method) file: moatless/actions/action.py:112 name: Action._repository signature: _repository(self) -> Repository
5. `graph/moatless-tools/moatless/workspace.py.txt:29` repository (method) file: moatless/workspace.py:54 name: Workspace.repository signature: repository(self) -> Repository
6. `papers/moatless-tools/moatless/benchmark/swebench/utils.py:234` if not repository: repository = create_repository(instance)
7. `/moatless-tools/267d6eb13345276de541a1c80df7bd53d1fd3e95.txt:4647` if repository_path: - repository = GitRepository(repo_path=repository_path) + repository = GitRepository(repo_path=repository_path, shadow_mode=True) enviro
8. `papers/moatless-tools/moatless/workspace.py:53` @property def repository(self) -> Repository: if not self._repository: raise ValueError("Repository is not set") return self._repository
9. `/moatless-tools/93196e883e99c8f43248096eba3678f0d11cdf62.txt:3182` if repository_path: - repository = GitRepository(repo_path=repository_path) + repository = GitRepository(repo_path=repository_path, shadow_mode=True) enviro
10. `papers/moatless-tools/moatless/artifacts/file_context.py:28` self._repository = repository

Label: 

## 34. [code] rat's fix is the same shape (code finds the function a failing test lands in, the model is asked to fix only that function, the tests decide)
(group: from note agentless)
1. `ory/aider/fa3d7b14c0d23d475edb2713736ab8c62416c3bb.part8.txt:9121` +```markdown +<<<<<<< SEARCH +# Release history + +### main branch + +- Infinite output for DeepSeek Coder, Mistral models in addition to Anthropic's models. +- New `--chat-mode <mode>` switch to laun
2. `ory/aider/ad19c7b5aaa63662f31784861277c725ae3046ea.part8.txt:7943` +```markdown +<<<<<<< SEARCH +# Release history + +### main branch + +- Infinite output for DeepSeek Coder, Mistral models in addition to Anthropic's models. +- New `--chat-mode <mode>` switch to laun
3. `papers/aider/benchmark/prompts.py:13` See the testing errors above. The tests are correct, don't try and change them. Fix the code in {file_list} to resolve the errors. """
4. `rs/aider/tests/fixtures/chat-history-search-replace-gold.txt:13746` - Infinite output for DeepSeek Coder, Mistral models in addition to Anthropic's models. - New `--chat-mode <mode>` switch to launch in ask/help/code modes. - New `/code <message>` command request a co
5. `ory/aider/59250e070e6472967b9c83069baa33eb32d69faf.part8.txt:7963` +```markdown +<<<<<<< SEARCH +# Release history + +### main branch + +- Infinite output for DeepSeek Coder, Mistral models in addition to Anthropic's models. +- New `--chat-mode <mode>` switch to laun
6. `rows/issues/swe-bench-live-verified-300.json.part24.txt:11761` [93] tests/cli/test_fix.py::test_fix_non_existing_problem tests/cli/test_fix.py::test_fix_individual_problem tests/cli/test_fix.py::test_show_fix_command tests/cli/test_fix.py::test_show_fix_command_g
7. `ory/aider/37ab5e4b5602724796de017e2597b977f18d141d.part8.txt:8005` +```markdown +<<<<<<< SEARCH +# Release history + +### main branch + +- Infinite output for DeepSeek Coder, Mistral models in addition to Anthropic's models. +- New `--chat-mode <mode>` switch to laun

Label: 

## 35. [research] Below are the features and tasks of this framework:
(group: from bigcode-evaluation-harness's README)
1. `read/pdf/2602.00887.pdf.txt:7108` == page 128 EFFGEN: Enabling Small Language Models as Capable Autonomous Agents V .2. Case Study 2: Multi-Agent Task Decomposition Task:“Research the top 3 machine learning frameworks in 2024, compare
2. `read/pdf/2602.00887.pdf.txt:133` We evaluate EFFGENagainst four baselines (raw models, LangChain, AutoGen, Smolagents) across13 benchmarks spanning tool-calling, reasoning, and memory tasks using Qwen2.5 models (Qwen et al., 2025) fr
3. `read/pdf/2604.02547.pdf.txt:349` are confounded by task difficulty. Our complete agent×task matrix makes both within-agent and within-task comparisons possible. 3.4.3 RQ3: Agent framework vs. LLM capability.We exploit a nat- ural exp
4. `read/pdf/2602.00887.pdf.txt:7693` Future Directions.The consistent finding that smaller models benefit more from framework optimization suggests opportunities for model-framework co-design. Learned routing policies that adapt threshol
5. `datasets/swe-bench-lite-200.json.txt:1010` [4] ColumnTransformer with pandas output can't handle transformers with no features ### Describe the bug Hi, ColumnTransformer doesn't deal well with transformers that apply to 0 features (categorical
6. `read/pdf/2502.00350.pdf.txt:1422` == page 16 OrcaLoca: An LLM Agent Framework for Software Issue Localization The meanings of each field are: {output_fields} An example is given below: {example} Below is the real task for you to solve
7. `read/pdf/2604.02547.pdf.txt:1203` 27.3%, demonstrating that task-level agreement across agents is low. However, DEI treats each agent as monolithic and does not decompose whether the disagreement stems from the LLM or the framework. W
8. `datasets/humanevalpack-python-000.json.txt:5` features[0] feature_idx: 0 name: task_id type.dtype: string type._type: Value
9. `read/pdf/2403.01632.pdf.txt:776` == page 16 Figure 9: The upper section displays erroneous output from a standard LLM generation, failing to produce the intended JSON format. The lower segment showcases the fix achieved through the u

Label: 

## 36. [research] > [!WARNING] > This is mini-swe-agent v2
(group: from mini-swe-agent's README)
1. `read/pdf/2410.20285.pdf.txt:450` == page 8 Published as a conference paper at ICLR 2025 Table 1: Resolve Rate Comparison, SWE-bench Lite Model Moatless-v0.0.2 Moatless-Adapted SWE-Search % ∆ GPT-4o 24.3 25.7 31.0 +17 GPT-4o-mini – 13
2. `read/pdf/2604.11270.pdf.txt:672` p<10−10; 43.3, p=4.7×10−11; 15.4, p=8.8×10−5), with common odds ratios 41.4, 11.2, 3.1. Self-validated success.Self-validated success paints a mis- leadingly optimistic picture. McNemar’s exact test s
3. `read/pdf/2604.11270.pdf.txt:789` Fig. 3. Average verified success rate by analysis tool and agent, aggregated over all LLM backends. especially with Gemini-3-Flash (100% vs. 94%), and largest for RAG-Agent and Mini-SWE-Agent. This pa
4. `read/pdf/2504.21798.pdf.txt:506` and specialist stage fine-tuning (42.4% vs. 33.3%) settings. 4.2 Analysis of Agent Behavior This section analyzes the behavior, failure modes, and efficiency of SWE-agent when run with SWE-agent-LM-32
5. `read/pdf/2604.11270.pdf.txt:354` web queries to collect installation and invocation guidance, e.g., in the form of analysis tool READMEs, GitHub issues, and tutorials. Then, the agent synthesizes executable artifacts: a Dockerfile, a
6. `read/pdf/2504.21798.pdf.txt:291` more effective interactions with a codebase. At each turn, SWE-agent prompts an LM to generate a ReAct (Yao et al., 2023b) style (thought, action) pair, where the action either edits a file or execute
7. `read/pdf/2604.11270.pdf.txt:437` small file or example program), but not on the target project. • Partial pipeline:The project builds successfully, but the analysis is skipped or misconfigured, producing no tool- specific results. a)
8. `read/pdf/2604.11270.pdf.txt:97` reference setup and success criteria for rigorous evaluation. We compare three baselines, RAG-Agent [28], Mini-SWE- Agent [18], and ExecutionAgent [24], across four LLMs (GPT- 5-nano, GPT-5-mini, Deep

Label: 

## 37. [code] A unified diff format raised GPT-4 Turbo from 20% to 61% on aider's laziness benchmark
(group: from note edit-formats)
1. `history/aider/37ab5e4b5602724796de017e2597b977f18d141d.txt:2354` +- [Significantly reduced "lazy" coding from GPT-4 Turbo due to new unified diff edit format](https://aider.chat/docs/unified-diffs.html) + - Score improves from 20% to 61% on new "laziness benchmark
2. `ory/aider/37ab5e4b5602724796de017e2597b977f18d141d.part2.txt:1547` +- [Significantly reduced "lazy" coding from GPT-4 Turbo due to new unified diff edit format](https://aider.chat/docs/unified-diffs.html) + - Score improves from 20% to 61% on new "laziness benchmark
3. `apers/aider/aider/website/_posts/2023-12-21-unified-diffs.md:360` Based on the refactor benchmark results, aider's new unified diff format seems to dramatically increase GPT-4 Turbo's skill at more complex coding tasks. It also seems very effective at reducing the l
4. `papers/aider/HISTORY.md:1324` - [Significantly reduced "lazy" coding from GPT-4 Turbo due to new unified diff edit format](https://aider.chat/docs/unified-diffs.html) - Score improves from 20% to 61% on new "laziness benchmark".
5. `rs/aider/tests/fixtures/chat-history-search-replace-gold.txt:12290` - [Significantly reduced "lazy" coding from GPT-4 Turbo due to new unified diff edit format](https://aider.chat/docs/unified-diffs.html) - Score improves from 20% to 61% on new "laziness benchmark".
6. `ory/aider/59250e070e6472967b9c83069baa33eb32d69faf.part8.txt:3395` +- [Significantly reduced "lazy" coding from GPT-4 Turbo due to new unified diff edit format](https://aider.chat/docs/unified-diffs.html) + - Score improves from 20% to 61% on new "laziness benchmark
7. `papers/aider/aider/website/HISTORY.md:1347` - [Significantly reduced "lazy" coding from GPT-4 Turbo due to new unified diff edit format](https://aider.chat/docs/unified-diffs.html) - Score improves from 20% to 61% on new "laziness benchmark".
8. `ory/aider/37ab5e4b5602724796de017e2597b977f18d141d.part5.txt:19771` +- [Significantly reduced "lazy" coding from GPT-4 Turbo due to new unified diff edit format](https://aider.chat/docs/unified-diffs.html) + - Score improves from 20% to 61% on new "laziness benchmark

Label: 

## 38. [research] All these programs are sourced from the online competition platform AtCoder and were produced between October 2021 and September 2023
(group: from condefects's README)
1. `read/pdf/2505.08903.pdf.txt:1534` integers, and mutation of string characters. Correct solutions are validated by running them on these mutated inputs to ensure consistency and correctness. To avoid data leakage and ensure dataset int
2. `read/pdf/2505.08903.pdf.txt:1335` CodeXGLUE [209]). These sources provide large volumes of naturally occurring code-comment or code-translation pairs in diverse programming languages.Online Programming Platforms: Datasets like CodeNet
3. `read/pdf/2401.14196.pdf.txt:32` performance gap between open-source models (Li et al., 2023; Nijkamp et al., 2022; Roziere et al., 2023; Wang et al., 2021) and closed-source models (Gemini Team, 2023; OpenAI, 2023). The giant closed
4. `read/pdf/2108.07732.pdf.txt:1317` engineering tasks, our goal is different: we seek to evaluate whether methods can learn to generate small, self-contained programs from a description of the task. Finally, a third class of research be
5. `read/pdf/2207.10397.pdf.txt:306` able. (2) MBPP (Austin et al., 2021) (sanitized version) contains crowd-sourced Python program- ming problems, and we follow HumanEval to construct the context for it. (3) APPS (Hendrycks et al., 2021
6. `read/pdf/2403.07974.pdf.txt:17` lems over time from contests across three competition platforms, namelyLeetCode, AtCoder, and CodeForces. Notably, our benchmark also focuses on a broader range of code-related ca- pabilities, such as
7. `read/pdf/2406.01297.pdf.txt:431` Fair Search Engines CRITIC (2024), FLARE (2023b) Unfair Search Engines RARR (2023), Verify-and-Edit (2023), Varshney et al. (2023) Wikipedia ReFeed (2023) External Tools Fair Code Interpreter or Compi
8. `read/pdf/2403.07974.pdf.txt:437` platforms. Figure 11 shows a relatively stable performance for all models on AtCoder problems released over different periods, with the possible exception of May and June. Performances of other models

Label: 

## 39. [research] The repository is --to
(group: from rat's open list)
1. `read/web/aider-code-in-json.html.txt:179` Repository map
2. `read/web/aider-leaderboards-edit.html.txt:179` Repository map
3. `read/web/aider-edit-formats.html.txt:179` Repository map
4. `read/web/aider-benchmarks.html.txt:179` Repository map
5. `read/web/aider-leaderboards.html.txt:179` Repository map

Label: 

## 40. [code] QuixBugs' builder isn't in rat
(group: from rat's open list)
1. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:32` postprocess_generation (method) file: bigcode_eval/tasks/quixbugs.py:96 name: QuixBugs.postprocess_generation signature: postprocess_generation(self, generation, idx) calls: QuixBugs.get_dataset at bi
2. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:9` get_dataset (method) file: bigcode_eval/tasks/quixbugs.py:58 name: QuixBugs.get_dataset signature: get_dataset(self) called by: QuixBugs.postprocess_generation at bigcode_eval/tasks/quixbugs.py:96
3. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:15` get_prompt (method) file: bigcode_eval/tasks/quixbugs.py:62 name: QuixBugs.get_prompt signature: get_prompt(self, doc) called by: QuixBugs.postprocess_generation at bigcode_eval/tasks/quixbugs.py:96
4. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:1` QuixBugs
5. `luation-harness/92c81a04bc7928ecafb9ef79e76b052e73f5ad25.txt:523` _CITATION = """ diff --git a/lm_eval/tasks/quixbugs.py b/bigcode_eval/tasks/quixbugs.py similarity index 99% rename from lm_eval/tasks/quixbugs.py rename to bigcode_eval/tasks/quixbugs.py index edf48
6. `luation-harness/72c7ace4778b33a77ee9c72cb9ecefea0924d702.txt:523` _CITATION = """ diff --git a/lm_eval/tasks/quixbugs.py b/bigcode_eval/tasks/quixbugs.py similarity index 99% rename from lm_eval/tasks/quixbugs.py rename to bigcode_eval/tasks/quixbugs.py index edf48
7. `rs/bigcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py:1` """QuixBugs"""

Label: 

## 41. [research] - It covers four major bug categories and 18 minor types
(group: from debugbench's README)
1. `read/pdf/2401.04621.pdf.txt:962` Example 2 ... Example 4 {BUG INSTANCE4 } {FIXED INSTANCE4 } Test Example {BUG INSTANCE } B Bug Type Definition The bug instances in DebugBench are categorized into four major categories and 18 minor t
2. `read/pdf/2401.04621.pdf.txt:12` proficiency, the debugging capability of LLMs remains relatively unexplored. Previous evalu- ations of LLMs’ debugging ability are signifi- cantly limited by the risk of data leakage, the scale of the
3. `read/pdf/2401.04621.pdf.txt:1061` tialized variable. 100 other error Any programming error that does not fit into the above categories. 50 double bug Two distinct bugs present in a single snippet or sec- tion of code. 750 triple bug T
4. `read/pdf/2409.12186.pdf.txt:1456` which includes 18 fields within four major categories of table question answering (TableQA) capabilities. We compare Qwen2.5-Coder with other LLMs under the textual chain-of- 27
5. `read/pdf/2401.04621.pdf.txt:974` combinations of bug types, rather than simply by the number of bugs. To ensure a sufficient number of instances for each unique combination of bugs, a substantial volume of instances is required. Type
6. `read/pdf/2401.04621.pdf.txt:263` We instruct GPT-4 to add diverse types of bugs into code snippets. Based on the bug classification criteria from Barr (2004), we categorize the bug into 4 major categories and 18 minor types. Table 2
7. `read/pdf/2401.04621.pdf.txt:114` is beyond the pre-training data cutoff date of tested models. For fine-grained evaluation of various bug types, we develop a bug taxonomy based on Barr (2004)’s classification criteria. The classifica

Label: 

## 42. [research] Anything else is passed through as given, so SWE-bench/SWE-benchLite works too:
(group: from swe-bench's README)
1. `read/pdf/2410.06992.pdf.txt:119` to 2024-08-22. As we show in Figure 1a, SWE-bench+ has no issues with solution leakage whereas all the other three datasets suffer from this. SWE-bench+ also has the lowest proportion of issues with w
2. `read/pdf/2505.08903.pdf.txt:2255` DebugBench [318] 2024 C++, Java, Python Pass Rate 4,253 SWE-Bench [137] 2024 Python Resolution rate 2,294 issues SWE-bench Multimodal [378] 2024 JavaScript Resolution rate 617 tasks SWE-Lancer [230] 2
3. `read/pdf/2504.21798.pdf.txt:2532` curated from the main SWE-bench repository with the goal of making evaluation either more efficent or more reliable. Since evaluation on the entirety of SWE-bench is fairly costly and does not have as
4. `read/pdf/2410.06992.pdf.txt:248` == page 7 Table 2: Patterns found among SWE-Bench Lite (total passed: 54, 18.0%) and SWE-Bench V erified (total passed: 112, 22.4%) datasets with successful patche s generated by SWE-Agent + GPT-4. Pa
5. `read/pdf/2504.21798.pdf.txt:2152` SWE-bench’s task collection strategy, SWE-smith’s design makes it easier to not only create task instances, but also train on them as well. C.2 Case Study: SWE-bench & SWE-smith To better understand t
6. `read/pdf/2503.18455.pdf.txt:551` We conduct our main experiments upon three benchmarks,i.e. SWE- Bench-Lite [12], SWE-Bench-Verified [25], and HumanEvalFix [24]. ❶ SWE-Bench-Lite [12] is a subset of SWE-Bench. The original SWE-Bench
7. `read/pdf/2404.05427.pdf.txt:743` random 25% subset of SWE-bench [24], we also report results ofAu- toCodeRover on this subset (we refer to this as “SWE-bench Devin subset”). Table 2 shows the overall result of AutoCodeRover in SWE-be
8. `read/pdf/2503.18455.pdf.txt:558` implementing new features. To better accommodate functional bug- fixing objectives, SWE-Bench-Lite is curated, containing 300 test instances and 23 development instances sampled from SWE-Bench. The in
9. `read/pdf/2410.06992.pdf.txt:129` Artifacts. While working on merging our SWE-bench+ to SWE-bench project repository, we release the dataset of SWE-bench+ to help other researchers replicate and extend our study 3. 3https://zenodo.org
10. `read/pdf/2504.21798.pdf.txt:16` training data at scale. Given any Python codebase, SWE-smith constructs a corresponding execution environment, then automatically synthesizes 100s to 1,000s of task instances that break existing test(
11. `read/pdf/2504.21798.pdf.txt:2087` based trajectories may expose models to a much broader set of functionalities in a codebase. The number of lines and files edited by SWE-smith task instances is highly similar to the trend lines for S

Label: 

## 43. [research] This work is inspired from EleutherAI/lm-evaluation-harness for evaluating language models in general
(group: from bigcode-evaluation-harness's README)
1. `read/pdf/2407.01502.pdf.txt:507` evaluating language models, since models can be evaluated by prompting them with the included 10
2. `read/pdf/2407.01502.pdf.txt:552` examples and more details on each in Table A6. Shortcomings with standardization have also been observed for LLM evaluation. Evaluation frameworks like HELM [28] and LM Evaluation Harness [3] address
3. `read/pdf/2310.06770.pdf.txt:590` same type of approach and encourage future work to investigate different methods (e.g., agent-based approaches, tool augmented LMs). Lastly, while this work evaluates models using execution-based code
4. `read/pdf/2210.17323.pdf.txt:745` reduce the required number of GPUs at very little computational overhead. This is similar to recent work (Dettmers et al., 2022), but we achieve a 2.5× higher compression rate. 3https://github.com/Ele
5. `read/pdf/2405.15793.pdf.txt:669` == page 9 6 Related Work 6.1 Software Engineering Benchmarks Code generation benchmarks, which evaluate models on the task of synthesizing code from natural language descriptions, have served as a lon
6. `read/pdf/2308.07124.pdf.txt:644` Tworek, and Mark Chen. Efficient training of language models to fill in the middle. arXiv preprint arXiv:2207.14255, 2022. Loubna Ben Allal, Niklas Muennighoff, Logesh Kumar Umapathi, Ben Lipkin, and

Label: 

## 44. [code] Steps were the same or fewer on every exercise but reverselinkedlist (7 against 6)
(group: from rat's open list)
1. `papers/aider/aider/website/docs/benchmarks.md:339` Benchmarking against 133 exercises already provides some robustness, since we are measuring the performance across many exercises.
2. `papers/swe-bench/docs/reference/cli.md:77` Every step takes the same run directory and reads what the last one recorded:
3. `papers/aider/benchmark/problem_stats.py:240` # Collect the hard set (exercises solved by HARD_SET_NUM or fewer models) print(f"\nHard Set Analysis (exercises solved by ≤{HARD_SET_NUM} models):") print("-" * 60) hard_set = {
4. `bugs/quixbugs/python_programs/reverse_linked_list.py:10` """ Reverse Linked List
5. `papers/aider/aider/website/_posts/2023-07-02-benchmarks.md:339` Benchmarking against 133 exercises already provides some robustness, since we are measuring the performance across many exercises.
6. `comments/aider/benchmark/problem_stats.py.txt:240` Collect the hard set (exercises solved by HARD_SET_NUM or fewer models)

Label: 

## 45. [research] Simple Python bindings for @ggerganov's llama.cpp library
(group: from llama-cpp-python's README)
1. `read/pdf/2306.00978.pdf.txt:1218` AWQ models using native PyTorch APIs, and this code is reused across various GPU architectures. Hence, TinyChat offers exceptional extensibility. Comparisons against other systems.We compare Tiny- Cha
2. `read/pdf/2306.00978.pdf.txt:258` *https://github.com/ggerganov/llama.cpp †https://github.com/turboderp/exllama to the quantization losswithoutany training or regression (Figure 2(b)). To verify the idea, we benchmark the per- formanc
3. `read/pdf/2411.15100.pdf.txt:854` strained JSON, we use the JSON-mode-eval dataset (Nous- Research, 2024), and for XML and Python, we use a syn- thetic dataset. For baselines, we choose three popular con- strained generation libraries
4. `papers/qwen25-coder.md:10` rat's runs use the 3B and 7B coder (GGUF, llama.cpp server, CPU) because of this box's memory; the 32B is for the user's own machine.
5. `read/pdf/2504.21798.pdf.txt:1930` paramiko/paramiko The leading native Python SSHv2 protocol library. pexpect/ptyprocess Run a subprocess in a pseudo terminal pyasn1/pyasn1 Generic ASN.1 library for Python pyca/pyopenssl A Python wrap
6. `read/pdf/2411.15100.pdf.txt:1290` noamgat/lm-format-enforcer, 2024. [Ac- cessed 31-10-2024]. Gat, N. et al. lm-format-enforcer. https://github. com/noamgat/lm-format-enforcer, 2025. Ac- cessed: 2025-03-27. Gerganov, G. GitHub - ggerga
7. `read/pdf/2504.21798.pdf.txt:1821` lepture/mistune A fast yet powerful Python Markdown parser with render- ers and plugins. madzak/python-json- logger Json Formatter for the standard python logger mahmoud/glom Python’s nested data oper

Label: 

## 46. [code] Another study (314 bug-patch pairs) finds layered context injection improves repair
(group: from note bugsinpy)
1. `story/agentless/cb5c622786fcda9a8e4045afddc2de6167afc9d3.txt:203` -> -> We also perform post-processing to generate the complete git-diff patch for each repair samples. -> -> You can find the individual patch in `results/repair/output_{i}_processed.jsonl` where `i
2. `story/agentless/cb5c622786fcda9a8e4045afddc2de6167afc9d3.txt:722` `results/repair_run_{i}/repair.log` - -The above two commands will combine to generate 42 samples in total for each bug. - -Finally, we perform majority voting to select the final patch to solve eac
3. `story/agentless/df092c28cf87936296c24af31cb90e33e6dd0fbc.txt:399` +> +> We also perform post-processing to generate the complete git-diff patch for each repair samples. +> +> You can find the individual patch in `results/repair/output_{i}_processed.jsonl` where `i
4. `papers/swe-smith/CONTRIBUTING.md:141` * Make [Procedural Modification](https://swesmith.com/guides/create_instances/#procedural-modification) bug generation work for non-Python repos * Add bug generation strategies * Create instances
5. `papers/agentless/README_swebench.md:280` > [!NOTE] > > We also perform post-processing to generate the complete git-diff patch for each repair sample. > > You can find the individual patch in `results/repair/output_{i}_processed.jsonl` whe

Label: 

## 47. [code] Two QuixBugs results not looked into
(group: from rat's open list)
1. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:40` process_results (method) file: bigcode_eval/tasks/quixbugs.py:111 name: QuixBugs.process_results signature: process_results(self, generations, references) calls: compute_code_eval at bigcode_eval/task
2. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:32` postprocess_generation (method) file: bigcode_eval/tasks/quixbugs.py:96 name: QuixBugs.postprocess_generation signature: postprocess_generation(self, generation, idx) calls: QuixBugs.get_dataset at bi
3. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:26` remove_last_block (method) file: bigcode_eval/tasks/quixbugs.py:89 name: QuixBugs.remove_last_block signature: remove_last_block(string, stop_words) called by: QuixBugs.postprocess_generation at bigco
4. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:1` QuixBugs
5. `bugs/quixbugs/README.md:3` The QuixBugs benchmark consists of 40 programs from the Quixey Challenge translated into both Python and Java. Each contains a one-line defect, along with passing (when possible) and failing testcases
6. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:9` get_dataset (method) file: bigcode_eval/tasks/quixbugs.py:58 name: QuixBugs.get_dataset signature: get_dataset(self) called by: QuixBugs.postprocess_generation at bigcode_eval/tasks/quixbugs.py:96
7. `igcode-evaluation-harness/bigcode_eval/tasks/quixbugs.py.txt:15` get_prompt (method) file: bigcode_eval/tasks/quixbugs.py:62 name: QuixBugs.get_prompt signature: get_prompt(self, doc) called by: QuixBugs.postprocess_generation at bigcode_eval/tasks/quixbugs.py:96

Label: 

## 48. [research] longest = length + 1
(group: from the 7B couldn't fix)
1. `read/pdf/2404.10155.pdf.txt:623` 2 def longest(strings: List[str]) -> Optional[str]: 3 """ 4 Out of list of strings, return the longest one. Return the first one in case of 5 multiple strings of the same length. 6 Return None in case
2. `read/pdf/2107.03374.pdf.txt:2176` return (len(evens), len(odds)) def longest(strings: List[ str]) -> Optional[ str]: """ Out of list of strings, return the longest one. Return the first one in case of multiple strings of the same leng
3. `datasets/humanevalpack-python-000.json.txt:1112` [12] Out of list of strings, return the longest one. Return the first one in case of multiple strings of the same length. Return None in case the input list is empty. >>> longest([]) >>> longest(['a',
4. `datasets/humanevalpack-python-000.json.txt:1060` [12] from typing import List, Optional def longest(strings: List[str]) -> Optional[str]: """ Out of list of strings, return the longest one. Return the first one in case of multiple strings of
5. `datasets/humanevalpack-python-000.json.txt:1121` [12] Write a Python function `longest(strings: List[str]) -> Optional[str]` to solve the following problem: Out of list of strings, return the longest one. Return the first one in case of multiple str
6. `datasets/humanevalpack-python-000.json.txt:1104` [12] def check(longest): assert longest([]) == None assert longest(['a', 'b', 'c']) == 'a' assert longest(['a', 'bb', 'ccc']) == 'ccc' check(longest) longest(strings: List[str]) -> Optiona

Label: 

## 49. [code] Two questions, two models
(group: from rat's open list)
1. `ss-tools/eb1363b2523273008f51fdd305d900bf4ef90c35.part20.txt:2757` (migrations.test_autodetector.MigrationSuggestNameTests.test_operation_with_no_suggested_name)\", \"test_single_operation (migrations.test_autodetector.MigrationSuggestNameTests.test_single_operation)
2. `ss-tools/dec2c39e6c3712d112467c2f6e3c67e723ee71a9.part20.txt:633` (migrations.test_autodetector.MigrationSuggestNameTests.test_operation_with_no_suggested_name)\", \"test_single_operation (migrations.test_autodetector.MigrationSuggestNameTests.test_single_operation)
3. `comments/aider/aider/models.py.txt:111` Other models
4. `ess-tools/e21561d45283522b9d58f3ca66d05b0b0fc25623.part6.txt:7534` (migrations.test_autodetector.MigrationSuggestNameTests.test_operation_with_no_suggested_name)\", \"test_single_operation (migrations.test_autodetector.MigrationSuggestNameTests.test_single_operation)
5. `papers/mini-swe-agent/docs/models/local_models.md:18` There are typically two steps to using local models:
6. `papers/outlines/docs/features/models/index.md:103` Models can be divided into two categories: local models and server-based models.

Label: 

## 50. [research] Finally, to build SWE-bench from source, follow these steps: bash git clone git@github.com:SWE-bench/SWE-bench.git cd SWE-bench pip install -e
(group: from swe-bench's README)
1. `read/pdf/2504.21798.pdf.txt:1712` Comparison to SWE-bench. This approach has several benefits and drawbacks compared to SWE-bench’s collection pipeline. First, it removes the need to create instance-specific Docker images — all PRs ar
2. `read/pdf/2412.21139.pdf.txt:254` ment with SWE-Bench (Jimenez et al., 2024). These reposi- tories are separate from those used in SWE-Bench to avoid contamination. These tasks require SWE agents to develop test-passing solutions for
3. `read/pdf/2410.06992.pdf.txt:72` an enhancement of SWE-bench Full, which we call SWE-bench+. During our empirical study, SWE-Agent+GPT-4 was at the top of the SWE-bench online leaderboard. Other top approaches (e.g., Honeycomb, Amazo
4. `datasets/swe-bench-verified-300.json.part2.txt:3732` [89] Steps to reproduce the behavior: [.travis.yml#L168](https://github.com/phpmyadmin/phpmyadmin/blob/f7cc383674b7099190771b1db510c62bfbbf89a7/.travis.yml#L168) ``` $ git clone --depth 1 https://gith
5. `read/pdf/2504.21798.pdf.txt:989` We summarize the key distinctions between a SWE-smith and SWE-bench task instance: • SWE-smith task instances do not include the version or environment setup commit fields, which SWE-bench requires as
6. `read/pdf/2410.06992.pdf.txt:304` for real-world GitHub issues without the risk of bias or prio r exposure to the solution. To maintain consistency and fairness when comparing the resolution rates of the models onSWE-Bench and SWE- Be
7. `read/pdf/2503.18455.pdf.txt:551` We conduct our main experiments upon three benchmarks,i.e. SWE- Bench-Lite [12], SWE-Bench-Verified [25], and HumanEvalFix [24]. ❶ SWE-Bench-Lite [12] is a subset of SWE-Bench. The original SWE-Bench
8. `read/pdf/2410.06992.pdf.txt:297` == page 8 Figure 7: SWE-Bench+ dataset compared to SWE-Bench 3 Building SWE-Bench+ To address the issues of the current SWE-Bench datasets and ensure a more accurate evaluation of the models’ effectiv
9. `read/pdf/2504.21798.pdf.txt:2532` curated from the main SWE-bench repository with the goal of making evaluation either more efficent or more reliable. Since evaluation on the entirety of SWE-bench is fairly costly and does not have as

Label: 

## 51. [code] Looked at again (2026-12-09), one is wrong: depthfirstsearch's searchfrom(goalnode) for nextnode in
(group: from rat's open list)
1. `ory/aider/59250e070e6472967b9c83069baa33eb32d69faf.part3.txt:755` + "09-02": "The Grep-AST module needs to know about all the new languages.", + "09-45": "Let's have aider add them all, and register each using their commonly used file extensions.", + "10-15": "So
2. `er/website/assets/audio/model-accepts-settings/metadata.json:12` "09-20": "Looks good. Let's review the YAML file and eyeball all the relevant models.", "10-20": "Now let's do some manual testing.", "10-55": "Let's see if aider can spot the problem?", "11-2
3. `e/condefects/Code/abc344_e/Java/51241918/correctVersion.java:40` Node nextNode = node.getNext(); map.remove(node.value); if(prevNode == null) { nextNode.setPrevious(null); } else if
4. `ory/aider/37ab5e4b5602724796de017e2597b977f18d141d.part3.txt:759` + "09-02": "The Grep-AST module needs to know about all the new languages.", + "09-45": "Let's have aider add them all, and register each using their commonly used file extensions.", + "10-15": "So
5. `ve/condefects/Code/abc344_e/Java/51241918/faultyVersion.java:39` Node nextNode = node.getNext(); map.remove(node); if(prevNode == null) { nextNode.setPrevious(null); } else if(nextN
6. `ve/condefects/Code/arc161_c/Python/41901042/faultyVersion.py:57` w+=1 else: if flag[nextnode]==1: ans[nextnode]=x if x=="B": b+=1 els
7. `bugs/quixbugs/correct_python_programs/depth_first_search.py:5` def search_from(node): if node in nodesvisited: return False elif node is goalnode: return True else: nodesvisited.add(node)
8. `bugs/quixbugs/python_programs/depth_first_search.py:4` def search_from(node): if node in nodesvisited: return False elif node is goalnode: return True else: return any( search

Label: 

## 52. [code] The pile has to carry the loop's work for small models, and stay out of the way of big ones
(group: from note small-models-agents)
1. `rows/issues/swe-rebench-21236.json.txt:20331` [18] happens to work out for a regular `PersistentAdapterRegistry` because of the way these objects are pickled (in Implement's case, via `__reduce__` and a call to `implementedBy`, which aggressively
2. `papers/outlines/README.md:633` Follow us on [Twitter](https://twitter.com/dottxtai) or check out our [blog](https://blog.dottxt.co/) to stay updated on our latest work in making LLMs more reliable.
3. `ve/condefects/Code/arc171_b/Python/51120581/faultyVersion.py:21` smalls.sort() bigs.sort() L = len(bigs)
4. `e/condefects/Code/arc171_b/Python/51120581/correctVersion.py:21` smalls.sort() bigs.sort() L = len(bigs)
5. `e/condefects/Code/arc171_b/Python/51120581/correctVersion.py:25` assert len(smalls)==len(bigs)==len(set(smalls))==len(set(bigs))
6. `ve/condefects/Code/arc171_b/Python/51120581/faultyVersion.py:25` assert len(smalls)==len(bigs)==len(set(smalls))==len(set(bigs))

Label: 

## 53. [code] asked for once more as the least change to the code as it was
(group: ask across it)
1. `rows/debugbench/python3_double.json.txt:3313` [33] change=True # record operation at least once. continue else: ans+=cha #
2. `papers/aider/aider/website/_posts/2023-10-22-repomap.md:222` 1. Find the code that needs to be changed. 2. Understand how that code relates to the rest of the codebase. 3. Make the correct code change to accomplish the task.
3. `rows/debugbench/python3_operation error.json.txt:1608` [18] change=True # record operation at least once. continue else: ans+=cha #
4. `rows/debugbench/python3_double.json.txt:3363` [33] change=True # record operation at least once. continue else: ans+=cha #
5. `rows/debugbench/python3_double.json.txt:8943` [91] change=True # record operation at least once. continue else: ans+=cha #
6. `rows/debugbench/python3_illegal comment.json.txt:3277` [38] change=True # record operation at least once. continue else: ans+=cha #
7. `papers/aider/aider/website/_posts/2023-10-22-repomap.md:24` 1. Find the code that needs to be changed. 2. Understand how that code relates to the rest of the codebase. 3. Make the correct code change to accomplish the task.

Label: 

## 54. [code] Agentless uses GPT-4o (gpt-4o-2024-05-13) only; the paper reports no small or open-weight model runs
(group: from note agentless-tables)
1. `story/agentless/25c30ec1c525ad713288ff1d2f82d98ce38ef765.txt:637` parser.add_argument( "--mock", action="store_true", help="Mock run to compute prompt tokens." ) parser.add_argument( - "--model", type=str, default="gpt-4o-2024-05-13",
2. `ry/aider/59250e070e6472967b9c83069baa33eb32d69faf.part10.txt:8501` +> - azure/global-standard/gpt-4o-mini +> - azure/gpt-4o +> - azure/gpt-4o-mini +> - chatgpt-4o-latest +> - ft:gpt-4o-mini-2024-07-18 +> - gpt-4o +> - gpt-4o-2024-05-13 +> - gpt-4o-2024-
3. `ory/aider/59250e070e6472967b9c83069baa33eb32d69faf.part9.txt:3480` +> - ft:gpt-4o-mini-2024-07-18 +> - gpt-4o +> - gpt-4o-2024-05-13 +> - gpt-4o-2024-08-06 +> - gpt-4o-mini +> - gpt-4o-mini-2024-07-18 +> - openai/chatgpt-4o-latest +> - openai/ft:gpt-4o-
4. `ry/aider/ad19c7b5aaa63662f31784861277c725ae3046ea.part10.txt:8473` +> - azure/global-standard/gpt-4o-mini +> - azure/gpt-4o +> - azure/gpt-4o-mini +> - chatgpt-4o-latest +> - ft:gpt-4o-mini-2024-07-18 +> - gpt-4o +> - gpt-4o-2024-05-13 +> - gpt-4o-2024-
5. `ry/aider/37ab5e4b5602724796de017e2597b977f18d141d.part10.txt:8556` +> - azure/global-standard/gpt-4o-mini +> - azure/gpt-4o +> - azure/gpt-4o-mini +> - chatgpt-4o-latest +> - ft:gpt-4o-mini-2024-07-18 +> - gpt-4o +> - gpt-4o-2024-05-13 +> - gpt-4o-2024-
6. `ry/aider/fa3d7b14c0d23d475edb2713736ab8c62416c3bb.part10.txt:9514` +> - azure/global-standard/gpt-4o-mini +> - azure/gpt-4o +> - azure/gpt-4o-mini +> - chatgpt-4o-latest +> - ft:gpt-4o-mini-2024-07-18 +> - gpt-4o +> - gpt-4o-2024-05-13 +> - gpt-4o-2024-
7. `story/agentless/25c30ec1c525ad713288ff1d2f82d98ce38ef765.txt:1308` - "--model", type=str, default="gpt-4o-2024-05-13", choices=["gpt-4o-2024-05-13"] + "--model", + type=str, + default="gpt-4o-2024-05-13", + choices=["gpt-4o-2024-05-
8. `ory/aider/37ab5e4b5602724796de017e2597b977f18d141d.part9.txt:3484` +> - ft:gpt-4o-mini-2024-07-18 +> - gpt-4o +> - gpt-4o-2024-05-13 +> - gpt-4o-2024-08-06 +> - gpt-4o-mini +> - gpt-4o-mini-2024-07-18 +> - openai/chatgpt-4o-latest +> - openai/ft:gpt-4o-
9. `papers/auto-code-rover/README.md:291` | | Model | AutoCodeRover cmd line argument | |:--------------:|---------------|--------------| | OpenAI | gpt-4o-2024-08-06 | --model gpt-4o-2024-08-06 | | | gpt-4o-2024-

Label: 

## 55. [code] steps.append((start, helper))
(group: ask across it)
1. `bugs/quixbugs/python_programs/hanoi.py:1` def hanoi(height, start=1, end=3): steps = [] if height > 0: helper = ({1, 2, 3} - {start} - {end}).pop() steps.extend(hanoi(height - 1, start, helper)) steps.append((s
2. `bugs/quixbugs/correct_java_programs/HANOI.java:18` if (height > 0) { PriorityQueue<Integer> crap_set = new PriorityQueue<Integer>(); crap_set.add(1); crap_set.add(2); crap_set.add(3);
3. `bugs/quixbugs/correct_python_programs/hanoi.py:2` def hanoi(height, start=1, end=3): steps = [] if height > 0: helper = ({1, 2, 3} - {start} - {end}).pop() steps.extend(hanoi(height - 1, start, helper)) steps.append((s
4. `s/mini-swe-agent/src/minisweagent/run/utilities/inspector.py:25` def _messages_to_steps(messages: list[dict]) -> list[list[dict]]: """Group messages into "pages" as shown by the UI.""" steps = [] current_step = [] for message in messages: #
5. `bugs/quixbugs/java_programs/HANOI.java:18` if (height > 0) { PriorityQueue<Integer> crap_set = new PriorityQueue<Integer>(); crap_set.add(1); crap_set.add(2); crap_set.add(3);
6. `s/mini-swe-agent/src/minisweagent/run/utilities/inspector.py:37` steps.append(current_step) return steps

Label: 

## 56. [research] Quixbugs is intended for investigating cross-language performance by multi-lingual program repair tools
(group: from quixbugs's README)
1. `read/pdf/2308.07124.pdf.txt:856` Derrick Lin, James Koppel, Angela Chen, and Armando Solar-Lezama. Quixbugs: A multi-lingual program repair benchmark set based on the quixey challenge. In Proceedings Companion of the 2017 ACM SIGPLAN
2. `read/pdf/2304.00385.pdf.txt:855` repair scenario separately in later RQs. Defects4j 2.0 consists of 438 new bugs across 9 additional projects. We select only the 82 single-line bugs within Defects4j 2.0 which is the main setting used
3. `read/pdf/2304.00385.pdf.txt:1390` [32] Derrick Lin, James Koppel, Angela Chen, and Armando Solar-Lezama. 2017. QuixBugs: A Multi-Lingual Program Repair Benchmark Set Based on the Quixey Challenge (SPLASH Companion 2017) . Association
4. `read/pdf/2401.04621.pdf.txt:835` Solar-Lezama. 2017. Quixbugs: A multi-lingual pro- gram repair benchmark set based on the quixey chal- lenge. In Proceedings Companion of the 2017 ACM SIGPLAN international conference on systems, pro-
5. `read/pdf/2207.08281.pdf.txt:1463` [42] Yi Li, Shaohua Wang, and Tien N. Nguyen. 2020. DLFix: Context-Based Code Transformation Learning for Automated Program Repair. In Proceedings of the ACM/IEEE 42nd International Conference on Soft
6. `read/pdf/2207.08281.pdf.txt:960` TBar (template-based) and Recoder (learning-based) with perfect fault localization under the same setting as our tool and report the results. For QuixBugs evaluation, we compare against several learni
7. `read/pdf/2210.14179.pdf.txt:634` 6 open-source Java projects. Defects4J 2.0 contains 438 new bugs from 9 additional projects. Each bug in Defects4J also contains developer tests exposing the bug. 2) QuixBugs-Python and -Java [59]: A
8. `read/pdf/2505.08903.pdf.txt:3349` [190] Chin-Yew Lin. 2004. Rouge: A package for automatic evaluation of summaries. InText summarization branches out. 74–81. [191] Derrick Lin, James Koppel, Angela Chen, and Armando Solar-Lezama. 2017

Label: 

## 57. [code] Rows marked [S] came from a summary of the page, not word for word; check before quoting
(group: from note aider-leaderboard)
1. `papers/aider/aider/coders/base_coder.py:1720` # strip away all kinds of quotes quotes = "\"'`*_" words = set(word.strip(quotes) for word in words)
2. `history/aider/ad19c7b5aaa63662f31784861277c725ae3046ea.txt:11315` + f"No filename provided before {self.fence[0]} in file listing" + ) + + elif fname is not None: + new_lines.append(line) +
3. `history/aider/37ab5e4b5602724796de017e2597b977f18d141d.txt:11315` + f"No filename provided before {self.fence[0]} in file listing" + ) + + elif fname is not None: + new_lines.append(line) +
4. `history/aider/59250e070e6472967b9c83069baa33eb32d69faf.txt:6381` + ) + ] + + def get_file_mentions(self, content, ignore_current=False): + words = set(word for word in content.split()) + + # drop sentence punctuation from
5. `history/aider/37ab5e4b5602724796de017e2597b977f18d141d.txt:6381` + ) + ] + + def get_file_mentions(self, content, ignore_current=False): + words = set(word for word in content.split()) + + # drop sentence punctuation from
6. `history/aider/ad19c7b5aaa63662f31784861277c725ae3046ea.txt:6381` + ) + ] + + def get_file_mentions(self, content, ignore_current=False): + words = set(word for word in content.split()) + + # drop sentence punctuation from
7. `history/aider/fa3d7b14c0d23d475edb2713736ab8c62416c3bb.txt:11310` + f"No filename provided before {self.fence[0]} in file listing" + ) + + elif fname is not None: + new_lines.append(line) +
8. `history/aider/59250e070e6472967b9c83069baa33eb32d69faf.txt:11315` + f"No filename provided before {self.fence[0]} in file listing" + ) + + elif fname is not None: + new_lines.append(line) +
9. `history/aider/fa3d7b14c0d23d475edb2713736ab8c62416c3bb.txt:6382` + ) + ] + + def get_file_mentions(self, content, ignore_current=False): + words = set(word for word in content.split()) + + # drop sentence punctuation from

Label: 

## 58. [research] Shaped in both tiers
(group: from rat's open list)
1. `datasets/swe-bench-lite-200.json.txt:1329` [5] + y = check_array(y, dtype=object, **check_y_kwargs) if not (hasattr(y, "shape") and y.ndim == 2 and y.shape[1] > 1): return False @@ -302,15 +313,27 @@ def type_of_ta
2. `datasets/swe-bench-verified-000.json.txt:100` [0] - cright[-right.shape[0]:, -right.shape[1]:] = 1 + cright[-right.shape[0]:, -right.shape[1]:] = right return np.hstack([cleft, cright])
3. `read/pdf/2602.00887.pdf.txt:3990` == page 65 EFFGEN: Enabling Small Language Models as Capable Autonomous Agents H.1. Three-Tier Memory Architecture Let M= (M s,M l,M v) denote the complete memory system where Ms is short-term memory,
4. `read/pdf/2308.10620.pdf.txt:2183` top-tier SE venues and extracted authoritative and comprehensive SE tasks and LLM keywords from these sources. Using these constructed search strings, we conducted automated searches on seven widely u
5. `datasets/swe-bench-lite-000.json.txt:94` [0] - cright[-right.shape[0]:, -right.shape[1]:] = 1 + cright[-right.shape[0]:, -right.shape[1]:] = right return np.hstack([cleft, cright])

Label: 

## 59. [research] For more details, see the 'QuixBugs: A Multi-Lingual Program Repair Benchmark Set Based on the Quixey Challenge'
(group: from quixbugs's README)
1. `read/pdf/2308.07124.pdf.txt:856` Derrick Lin, James Koppel, Angela Chen, and Armando Solar-Lezama. Quixbugs: A multi-lingual program repair benchmark set based on the quixey challenge. In Proceedings Companion of the 2017 ACM SIGPLAN
2. `read/pdf/2210.14179.pdf.txt:634` 6 open-source Java projects. Defects4J 2.0 contains 438 new bugs from 9 additional projects. Each bug in Defects4J also contains developer tests exposing the bug. 2) QuixBugs-Python and -Java [59]: A
3. `read/pdf/2505.08903.pdf.txt:2204` contains 835 Java bugs collected from real-world open-source software. QuixBugs [191] contains 40 Java and Python bugs based on problems from the Quixey Challenge. In addition, there are three benchma
4. `read/pdf/2210.14179.pdf.txt:1382` [59] D. Lin, J. Koppel, A. Chen, and A. Solar-Lezama, “Quixbugs: A multi- lingual program repair benchmark set based on the quixey challenge,” ser. SPLASH Companion 2017. New York, NY , USA: Associati
5. `read/pdf/2207.08281.pdf.txt:1463` [42] Yi Li, Shaohua Wang, and Tien N. Nguyen. 2020. DLFix: Context-Based Code Transformation Learning for Automated Program Repair. In Proceedings of the ACM/IEEE 42nd International Conference on Soft
6. `read/pdf/2505.08903.pdf.txt:3349` [190] Chin-Yew Lin. 2004. Rouge: A package for automatic evaluation of summaries. InText summarization branches out. 74–81. [191] Derrick Lin, James Koppel, Angela Chen, and Armando Solar-Lezama. 2017
7. `read/pdf/2304.00385.pdf.txt:1390` [32] Derrick Lin, James Koppel, Angela Chen, and Armando Solar-Lezama. 2017. QuixBugs: A Multi-Lingual Program Repair Benchmark Set Based on the Quixey Challenge (SPLASH Companion 2017) . Association
8. `read/pdf/2401.04621.pdf.txt:367` bugs in DebugBench and those from other real- world bug datasets. Specifically, we examined QuixBugs (Lin et al., 2017), which contains bugs from the Quixey Challenge based on real-world scenarios. Ou

Label: 

## 60. [code] Letting the model reason freely first and formatting after (decoupling reasoning from formatting) avoids the penalty, the format tax paper says
(group: from note let-me-speak-freely)
1. `papers/aider/aider/coders/base_coder.py:1884` if reasoning_content: formatted_reasoning = format_reasoning_content( reasoning_content, self.reasoning_tag_name ) show_resp = formatted_rea
2. `papers/aider/aider/reasoning_tags.py:67` def format_reasoning_content(reasoning_content, tag_name): """ Format reasoning content with appropriate tags.
3. `history/aider/59250e070e6472967b9c83069baa33eb32d69faf.txt:4890` + output = f"{prefix}: {main_model.name} with {self.edit_format} edit format" + + # Check for thinking token budget + thinking_tokens = main_model.get_thinking_tokens() + i
4. `history/aider/37ab5e4b5602724796de017e2597b977f18d141d.txt:4890` + output = f"{prefix}: {main_model.name} with {self.edit_format} edit format" + + # Check for thinking token budget + thinking_tokens = main_model.get_thinking_tokens() + i
5. `history/aider/ad19c7b5aaa63662f31784861277c725ae3046ea.txt:4890` + output = f"{prefix}: {main_model.name} with {self.edit_format} edit format" + + # Check for thinking token budget + thinking_tokens = main_model.get_thinking_tokens() + i

Label: 
