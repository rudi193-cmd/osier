"""runtime.py: an install's fast path, from what it is made of. Python 3.9+.

    python runtime.py bring --box BOX --policy FILE --registrar KEY --reader NAME
                            --as LABEL --from FOLDER [--from FOLDER ...]
    python runtime.py ask   --box BOX QUESTION...

**`bring`** turns the person's own files (a mail export, a Slack export, a
folder of office documents) into a text mirror the box reads. Only a reader
the install holds is run: one in the policy's base, or one the person added
by their seal, whose files are still the pinned ones (`addons.py readers`),
by the command its card gives. Nothing is chosen from a table in this code.

Each folder is mirrored whole into `PILE/brought-in/NAME-LABEL/FOLDERNAME/`,
by the reader itself. More than one folder goes through `parallel-read`, one
worker a core, when the install holds it (it is in the base): the same bytes
as one after another, in a fraction of the time. Then the box's index is
brought current by `index-cache --box`, beside the box, so the next question
doesn't wait on reading the folder.

A mirror is never written over unless it is the same bringing again (the
same reader and label, from the same folders), as kept in
`BOX.runtime/brought-in.json`; a reader's re-mirror then overwrites each file
with its original's text again. A folder inside what the box reads already,
or inside the mirror, or holding it, is refused.

**`ask`** is the kernel's own bite, answered from the kept index: claude-code's
`bite --index --keep`, which brings the index current in the same program and
prints what `kernel.py bite` prints, the same JSON, exit code and record row,
so whatever is asked can still be proposed and sealed. When that can't open
the box it is the kernel's bite, which says why. On a box of 20,111 passages
that is about 0.2 s, against 1.75 s for the kernel reading the folder.

The index is kept in `BOX.runtime/index`, mode 700: it holds the folder's
text, so it is as private as the folder.

Exit codes, the kernel's: `bring` 0 something was mirrored, 42 nothing was
or the policy doesn't check, 2 refused; `ask` the bite's own.

**Never:** seals; reads a seal key; goes online; writes anything but the
mirror, the index and `brought-in.json`, and, through the kernel's bite, the
box's record.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import willow_pin  # noqa: E402

WILLOW = willow_pin.default_root()
ALIVE, ESCALATE, REFUSED = 0, 42, 2
KERNEL = WILLOW / "kernel.py"
HOOK = WILLOW / "adapters" / "stdlib" / "claude-code" / "hook.py"
INDEX_CACHE = WILLOW / "adapters" / "stdlib" / "index-cache" / "index_cache.py"
PARALLEL = WILLOW / "adapters" / "stdlib" / "parallel-read" / "parallel_read.py"
BROUGHT = "brought-in"


def refuse(why: str) -> int:
    print(f"refused: {why}", file=sys.stderr)
    return REFUSED


def run(script: Path, *argv) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(script), *map(str, argv)],
                          capture_output=True, text=True, stdin=subprocess.DEVNULL,
                          cwd=WILLOW, check=False)  # fmt: skip


def beside(box: Path) -> Path:
    """Where the runtime keeps what is the box's but not in it."""
    d = box.parent / (box.name + ".runtime")
    d.mkdir(exist_ok=True)
    return d


def index_of(box: Path) -> Path:
    return beside(box) / "index"


def keep_index(box: Path) -> str:
    """Bring the box's index current; say what index-cache said."""
    at = index_of(box)
    got = run(INDEX_CACHE, "--box", box, "--to", at)
    if at.is_dir():
        os.chmod(at, 0o700)
    return (got.stdout or got.stderr).strip()


def inside(a: Path, b: Path) -> bool:
    """a is b, or inside it."""
    return a == b or b in a.parents


def config(box: Path) -> dict | None:
    try:
        cfg = json.loads((box / "kernel.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return cfg if isinstance(cfg, dict) else None


def read_places(cfg: dict) -> list[Path]:
    """The folders the box reads: its pile, and each source that is a folder."""
    out = [Path(cfg["pile"]).resolve()] if "pile" in cfg else []
    out += [Path(v).resolve() for v in cfg.get("sources", {}).values()
            if not v.startswith("@")]  # fmt: skip
    return out


def brought(box: Path) -> list[dict]:
    f = beside(box) / "brought-in.json"
    try:
        rows = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    return rows if isinstance(rows, list) else []


# ── bring ────────────────────────────────────────────────────────────────────
def do_bring(o: dict) -> int:
    import addons  # the policy and the catalog, only when bringing

    box = Path(o["--box"]).resolve()
    name, label = o["--reader"], o["--as"]
    froms = [Path(f).resolve() for f in o["--from"]]
    if not label.replace("-", "").replace("_", "").isalnum():
        return refuse("--as is a short name: letters, digits, - and _")
    if len({f.name for f in froms}) != len(froms):
        return refuse("two --from folders have the same name")
    if not all(f.is_dir() for f in froms):
        return refuse("each --from is a folder")
    cfg = config(box)
    if cfg is None:
        return refuse(f"{box} is not a box")
    if "pile" not in cfg:
        return refuse(f"{box} has no pile folder to mirror into; lay it with --pile")
    pol, why = addons.read_policy(Path(o["--policy"]), o["--registrar"])
    if why:
        print(f"the policy doesn't check: {why}")
        return ESCALATE
    held, why = addons.holding(box, pol)
    if why:
        return refuse(why)
    script = addons.readers(held).get(name)
    if script is None:
        return refuse(
            f"{name} isn't a reader this install holds; addons.py list says what it may add"
        )

    mirror = Path(cfg["pile"]).resolve() / BROUGHT / f"{name}-{label}"
    for f in froms:
        if any(inside(f, p) for p in read_places(cfg)):
            return refuse(f"{f} is in what the box reads already")
        if inside(f, mirror) or inside(mirror, f):
            return refuse(f"{f} and the mirror hold one another")
    this = {"reader": name, "as": label, "from": sorted(map(str, froms))}
    rows = brought(box)
    if mirror.exists() and this not in rows:
        return refuse(f"{mirror} is there already, from another bringing")

    made = not mirror.exists()
    mirror.mkdir(parents=True, exist_ok=True)
    if len(froms) > 1 and "parallel-read" in held:
        got = run(PARALLEL, "--reader", name, *[a for f in froms for a in ("--from", f)],
                  "--to", mirror)  # fmt: skip
        codes, how = [got.returncode], "through parallel-read"
        said = [got.stderr.strip()] if got.returncode == REFUSED else []
    else:
        codes, said = [], []
        for f in froms:
            got = run(script, "mirror", "--from", f, "--to", mirror / f.name)
            codes.append(got.returncode)
            if got.returncode == REFUSED:
                said.append(got.stderr.strip())
        how = "one at a time" if len(froms) > 1 else ""
    if REFUSED in codes:
        if made:  # only this run's own output is in it: none is left to block the next
            shutil.rmtree(mirror)
        return refuse(f"{name} refused: {'; '.join(said)}")
    if this not in rows:
        (beside(box) / "brought-in.json").write_text(
            json.dumps(rows + [this], indent=1) + "\n"
        )
    if ALIVE not in codes:
        print(f"{name} found nothing to read in {', '.join(f.name for f in froms)}")
        return ESCALATE
    print(f"brought in {len(froms)} folder{'s' * (len(froms) > 1)} with {name}"
          f"{' ' + how if how else ''}, to {mirror}")  # fmt: skip
    print(f"index: {keep_index(box)}")
    return ALIVE


# ── ask ──────────────────────────────────────────────────────────────────────
def do_ask(box: Path, question: str) -> int:
    got = run(HOOK, "bite", "--box", box, "--index", index_of(box), "--keep", question)
    if got.returncode == REFUSED:
        got = run(KERNEL, "bite", "--box", box, question)
    sys.stdout.write(got.stdout)
    sys.stderr.write(got.stderr)
    return got.returncode


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in ("bring", "ask"):
        return refuse("usage: runtime.py bring|ask ... (see the docstring)")
    off = willow_pin.problems(WILLOW)
    if off:
        return refuse(
            f"Willow isn't the pinned one ({off[0]}); python willow_pin.py check"
        )
    verb, rest = argv[0], argv[1:]
    if verb == "ask":
        if len(rest) < 3 or rest[0] != "--box":
            return refuse("usage: runtime.py ask --box BOX QUESTION...")
        return do_ask(Path(rest[1]).resolve(), " ".join(rest[2:]))
    need = {"--box", "--policy", "--registrar", "--reader", "--as", "--from"}
    o: dict = {"--from": []}
    i = 0
    while i < len(rest):
        flag = rest[i]
        if flag not in need:
            return refuse(f"bring takes no {flag}")
        if i + 1 >= len(rest):
            return refuse(f"{flag} needs a value")
        if flag == "--from":
            o["--from"].append(rest[i + 1])
        else:
            o[flag] = rest[i + 1]
        i += 2
    missing = sorted(need - {k for k, v in o.items() if v})
    if missing:
        return refuse(f"bring needs {missing[0]}")
    return do_bring(o)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
