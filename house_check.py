"""house_check.py: the check a house is held to, run from osier. Python 3.9+.

    python house_check.py DIR [--python PY ...]

A house is an organisation's own, kept where it lives (a scooter club's
archive in its app, a family's tree in its app): a folder holding a base
file with its `house`, the card and questions it names, `osier.pin.json`
and its tests. No runtime code is in it: it runs on this osier, by its pin.
Five things are asked, and pass or fail said for each:

    osier     this osier is the commit DIR/osier.pin.json pins, its tracked
              files as that commit holds them
    Willow    the Willow WILLOW names is the one osier pins (willow_pin check)
    policy    the pin's base file makes a local policy at that Willow, signed
              by a throwaway registrar: every add-on there, pinned, its house
              read
    lint      ruff check and ruff format --check over DIR
    tests     DIR/tests, with OSIER naming this osier, once under each Python
              named (--python; with none, the Python running this)

osier.pin.json is {"osier": URL, "commit": SHA, "base": FILE}. It is moved by
hand, on purpose, after this check passes on the new commit.

Exit codes: 0 every check passed; 1 one failed; 2 a bad command line.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import willow_pin  # noqa: E402

SHARE = Path("adapters") / "stdlib" / "share" / "share.py"


def say(name: str, ok: bool, why: str = "") -> bool:
    print(f"{name:7} {'pass' if ok else 'FAIL'}")
    if not ok and why:
        print(why.rstrip()[-4000:])
    return ok


def step(name: str, argv: list, cwd: Path, env: dict | None = None) -> bool:
    got = subprocess.run([str(a) for a in argv], cwd=cwd, capture_output=True,
                         text=True, env=env, check=False)  # fmt: skip
    return say(name, got.returncode == 0, got.stdout + got.stderr)


def pin_of(house: Path) -> tuple[dict, str]:
    try:
        pin = json.loads((house / "osier.pin.json").read_text(encoding="utf-8"))
        commit, base = pin["commit"], pin["base"]
    except (OSError, ValueError, KeyError, TypeError) as e:
        return {}, f"no osier pin at {house / 'osier.pin.json'}: {type(e).__name__}"
    if not (house / base).is_file():
        return {}, f"the pin's base file {base} isn't in {house}"
    return {"commit": commit, "base": house / base}, ""


def osier_problem(commit: str) -> str:
    """Why this osier isn't COMMIT, or ''."""
    for args in (
        ["cat-file", "-e", f"{commit}^{{commit}}"],
        ["diff", "--quiet", commit, "--"],
    ):
        got = subprocess.run(["git", "-C", str(HERE), *args], capture_output=True,
                             text=True, check=False)  # fmt: skip
        if got.returncode != 0:
            return f"{HERE} isn't osier at the house's pin, {commit[:12]}"
    return ""


def policy_holds(base: Path) -> bool:
    willow = willow_pin.default_root()
    with tempfile.TemporaryDirectory() as tmp:
        got = subprocess.run([sys.executable, str(willow / SHARE), "id", "--to",
                              str(Path(tmp) / "id")], capture_output=True, text=True,
                             check=False)  # fmt: skip
        if got.returncode != 0:
            return say("policy", False, got.stderr)
        return step("policy", [sys.executable, HERE / "addons.py", "policy", "--to",
                               Path(tmp) / "p.json", "--id", Path(tmp) / "id",
                               "--org", "check", "--base", base], HERE)  # fmt: skip


def main(argv: list[str]) -> int:
    usage = __doc__.strip().splitlines()[2].strip()
    if not argv or argv[0].startswith("-"):
        print(usage, file=sys.stderr)
        return 2
    house, pythons, i = Path(argv[0]).resolve(), [], 1
    while i < len(argv):
        if argv[i] != "--python" or i + 1 >= len(argv):
            print(usage, file=sys.stderr)
            return 2
        pythons.append(argv[i + 1])
        i += 2
    pin, why = pin_of(house)
    if why:
        say("osier", False, why)
        return 1
    why = osier_problem(pin["commit"])
    ok = say("osier", not why, why)
    ok &= step("Willow", [sys.executable, "willow_pin.py", "check"], HERE)
    ok &= policy_holds(pin["base"])
    ruff = HERE / "ruff.toml"
    ok &= say("lint", all(
        subprocess.run([sys.executable, "-m", "ruff", *c, "--config", str(ruff), "."],
                       cwd=house, capture_output=True, check=False).returncode == 0
        for c in (["check"], ["format", "--check"])
    ), "ruff check . && ruff format --check . (with osier's ruff.toml)")  # fmt: skip
    env = {**os.environ, "OSIER": str(HERE)}
    for py in pythons or [sys.executable]:
        ok &= step("tests", [py, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                             house / "tests"], house, env)  # fmt: skip
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
