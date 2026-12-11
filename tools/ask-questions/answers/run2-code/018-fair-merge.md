# 018 fair-merge

Each folder ranked on its own and the lists merged in turns, so a big corpus can't crowd out a small one; one that found nothing says so.

- **for:** from note blagent-localization
- **in:** Ask the code box: questions taken from the material, in its own words
- **asked:** `fair-merge -- --box {box} finding where the bug is matters as much as the model that repairs it`
- **said:** 10 lines (exit 0)

````
1. history/self-repair/c7c002a4a9446162f5a7a455310c3d0252a7eac1.txt:2740    [history]    + if "```python" in exp: + exp = exp[: exp.find("```python")] + exp = exp.strip() + retur…
2. live/debugbench/dataset_construction/cleaned_raw_bugs/python3_colon missing.json:429    [live]    "content": "# Intuition\\nIf you need to aggregate and count some sequens you cen use eit…
3. papers/self-repair/src/apps/models/OAIModel.py:23    [papers]    CALL_BASED_INSTRUCTION = 'The code above is wrong and contains a bug. Given input "100133…
4. rows/issues/swe-rebench-21236.json.part5.txt:5566    [rows]    [94] [BUG] - Unable to do model selection on a decreasing metric **Describe the bug** I e…
5. history/self-repair/c7c002a4a9446162f5a7a455310c3d0252a7eac1.txt:2722    [history]    + type=str, + help="The model to use for explanation completions", + choices=["gpt4", "ch…
6. history/swe-smith/e8b8499c54a7d1d398b62ac6b69a0f75fe2ec89d.txt:9546    [history]    + --config_file configs/bug_gen/lm_modify.yml +``` + +To prompt an LM to rewrite a functi…
bugs: found nothing
comments: found nothing
graph: found nothing
rat: found nothing
````
