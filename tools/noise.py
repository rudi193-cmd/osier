"""How much the half rule serves for questions a box can't answer.

    python tools/noise.py BOX

Asks ABSENT (questions Willow's own repo can't answer) and PRESENT (ones it
can, each with a mark its right passage holds) through runtime.py ask, and
counts: how many ABSENT questions were served anything, and for PRESENT how
often the right passage was first. Writes the bites to BOX's record, as any
question does. Made for the software company trial box (docs/OPEN.md, "The
half rule").
"""

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
if len(sys.argv) != 2:
    sys.exit("usage: python tools/noise.py BOX")
B = sys.argv[1]
ABSENT = [
    "when did we change the retry limit",
    "who is our payroll provider",
    "what is the office wifi password",
    "when does the office lease renew",
    "which customer churned in march",
    "what was third quarter revenue",
    "who signed the nda with acme",
    "when is the next board meeting",
    "which database holds the customer orders",
    "who is on call this weekend",
    "what is the refund policy for enterprise customers",
    "how many vacation days do engineers get",
    "what is the staging server address",
    "which version of postgres do we run",
    "when did the kubernetes cluster go down",
    "who approved the marketing budget",
    "what is the sla for support tickets",
    "which laptop does a new hire get",
    "when does the soc2 audit start",
    "what did the customer say about the invoice",
]
PRESENT = [
    ("what version of typescript is locked", "lockfiles-js"),
    ("which step failed in the mutants job", "build-logs-ci"),
    ("when did we add the key pair seal", "d8e3bca"),
    ("which undici-types version is locked", "lockfiles-js"),
    ("what does the privacy add-on hide", "privacy"),
    ("why does the kernel serve only half the content words", "kernel"),
    ("what does the tip pin catch that a chain alone does not", "tip"),
    ("how does parallel read split the work across cores", "parallel"),
    ("what is the dice tower for", "dice"),
    ("which add-on reads jira exports", "jira"),
]


def ask(q):
    got = subprocess.run([sys.executable, str(HERE / "runtime.py"), "ask", "--box", B, q],
                         capture_output=True, text=True)  # fmt: skip
    d = json.loads(got.stdout)
    return d["state"], d.get("served") or []


print("ABSENT: should all be empty")
noisy = 0
for q in ABSENT:
    st, sv = ask(q)
    noisy += bool(sv and st != "empty")
    lacks = sv[0].get("lacks", "") if sv else ""
    print(f"  {st:9} {len(sv)} served  {q[:45]:45} lacks {lacks}")
print(
    f"  -> {noisy} of {len(ABSENT)} served passages for something the files don't hold"
)
print("PRESENT: right passage first / anywhere served")
first = anyw = total = 0
for q, mark in PRESENT:
    st, sv = ask(q)
    hit = [mark.lower() in (s["where"] + s["text"]).lower() for s in sv]
    first += bool(hit and hit[0])
    anyw += any(hit)
    total += len(sv)
    print(f"  {st:9} {len(sv)} served  first={'Y' if hit and hit[0] else 'n'}  {q}")
print(f"  -> right first {first}/{len(PRESENT)}, anywhere {anyw}/{len(PRESENT)}, "
      f"{total} passages served")  # fmt: skip
