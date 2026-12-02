"""runtime.py: an install's fast path, from what it is made of. Python 3.9+.

    python runtime.py start --box BOX --policy FILE --registrar KEY --key FILE
                            [--pile FOLDER] [--from NAME=FOLDER|NAME=@LIST ...] [--words FILE]
                            [--registry FILE]
    python runtime.py receive --box BOX --package FILE [--registry FILE]
    python runtime.py bring --box BOX [--policy FILE --registrar KEY] --reader NAME
                            --as LABEL --from FOLDER [--from FOLDER ...]
                            [--option ARG ...]
    python runtime.py ask   --box BOX QUESTION...
    python runtime.py run   --box BOX NAME [ARGS...]
    python runtime.py suggest --box BOX --policy FILE --registrar KEY --weights FILE
                              QUESTION...

**`start`** makes a person's install, the first time, from the organisation's
policy: it checks the policy is signed by the registrar for the Willow this
runs, lays the box with the kernel's own `init` (which writes the person's
seal key at `--key`; nothing here reads it), records the install beside the
box, checks every add-on in the base holds, builds the index, and says what
to do next. The pile, where `bring` writes its mirrors, is `--pile` or a new
folder beside the box (`BOX-files`). A folder the person already keeps is
read where it is, never copied, by naming it as the pile (`--pile ~/notes`).
`--from` (several places, each read where it is kept) is refused for now:
on such a box, Willow's `share` can't send and `digest`, `coming-up`,
`pii-audit` and `stale-answers` stop, each asking `kernel.folder` for one
folder (Willow at the pinned commit); it comes back when they can. Without `--words`, when the base holds
`starter-words`, its first-day list is copied beside the box (`BOX-words.txt`,
readable only by the person) to start from. A box that is there already is
refused: a box is laid again beside, never over.

`start` also makes the person's `share` identity beside the box
(`BOX-id`; never the seal key), when the base holds `share`, and prints its
key for the registrar to register by the person's name.

**`receive`** takes in an answer a colleague sealed and sent, the Grove's
homecoming rule: the carrier is the person's (a thumb drive, a file sent
to oneself; nothing is fetched), and nothing is trusted until it is checked
here. `share receive` checks every layer and the chain, and writes a
`received` row whatever it found; then the registry (`--registry`, kept
with the install after) says whose each layer's key is, by its signed
rotations too, or that it is no one's the registrar named, or revoked. A
received answer is never the person's approval. 0 when it held and every
signer is registered; 42 when either is not; 2 refused.

**`bring`** takes the install's policy and registrar from what `start`
recorded, unless they are given (a box that isn't an install yet needs
both; a registrar other than the install's is refused). It turns the person's own files (a mail export, a Slack export, a
folder of office documents) into a text mirror the box reads. Only a reader
the install holds is run: one in the policy's base, or one the person added
by their seal, whose files are still the pinned ones (`addons.py readers`),
by the command its card gives. Nothing is chosen from a table in this code.

`--option` hands the reader one more argument of its own, as its card
gives it (`--option --messages` for git-history: commit messages without
their diffs). A flag the reader's card doesn't name is refused, and so are
`--from`, `--to` and `--box`, which bring decides. The options are part of
the bringing: the same folders with other options are another bringing.
With options, folders are read one at a time, since parallel-read takes
none.

Each folder is mirrored whole into `PILE/brought-in/NAME-LABEL/FOLDERNAME/`
(a folder named with a leading dot, `.github`, without it: the box reads no
folder whose name starts with one, and the mirror would sit there unread),
by the reader itself. More than one folder goes through `parallel-read`, one
worker a core, when the install holds it (it is in the base): the same bytes
as one after another, in a fraction of the time. Then the box's index is
brought current by `index-cache --box`, beside the box, so the next question
doesn't wait on reading the folder.

A mirror is never written over unless it is the same bringing again (the
same reader and label, from the same folders), as kept in
`BOX.runtime/brought-in.json`; a reader's re-mirror then overwrites each file
with its original's text again. A folder inside the mirror, or holding it,
is refused. So is one inside what the box reads already (a matter's own
folder), unless none of the files the reader takes there (by its card's
`reads:`) is text the box reads raw: a Word file sits in its matter's folder
and is brought where it is, its matter kept in the mirror's path, while a
saved email there would be read twice, raw and mirrored, and is refused.

**Every `ask` checks the install first**: the policy `bring` named (kept
in `BOX.runtime/install.json`, its registrar fixed once written) must check,
and every add-on in its base must still be the files it pinned; otherwise
nothing is answered. When the install holds `privacy`, what prints goes
through privacy's own `scrub`: the same passages, with phone numbers,
emails, account, card and ID numbers and keys withheld, and counted.

**`run`** runs one add-on the install holds that isn't a reader (todo,
digest, secrets-audit, licenses, decisions…), checked the way `ask` checks:
the policy, and the add-on's files still the pinned ones. The command is the
first its card gives, from the pinned Willow; the person's ARGS follow it,
and `--box` is the install's, put after the card's verb when it has one
(`run --box BOX decisions chose ...`). A `--box` of the person's is
refused. What it prints goes through privacy's scrub when the install holds
privacy, the counts said after; its exit code is the add-on's. So does a
document it was told to make (`--to`, on a card that `writes: to`; a .md,
.txt, .csv, .tsv or .html), rewritten where it lies: a timeline is what gets
sent on. Anything else it makes (a signed package, an index, a .docx) would
break if rewritten, so it is left as made and said so.

Each passage `ask` prints carries **`lacks`**: the question's content words
it doesn't hold, by the kernel's own matching and the box's words list. The
kernel serves a passage holding half the words, and on a broad folder that
half is often the ordinary ones ("new", "get"): "which laptop does a new
hire get" served a commit line about a new game, `lacks: hire, laptop`.
Nothing served changes; the miss is said.

**`ask`** is the kernel's own bite, answered from the kept index, in this one
program: index-cache brings the index current (reading only files that
moved), batch-ask's scan narrows which passages the kernel's own `rank`
looks at, and the kernel writes its own bite row. It prints what
`kernel.py bite` prints, the same JSON, passages and exit code, so whatever
is asked can still be proposed and sealed. A sealed answer is served first,
as the kernel serves it. When the index can't be used it is the kernel's
bite, which says why. No model, no assistant and no network is involved:
the same bite Willow's claude-code and browse add-ons make from an index,
with neither of them.

**`suggest`** has a model on this machine suggest an answer, which waits for
the person's seal like any other: Willow's `in-process`, the weights loaded
inside its own process (no server, no port), given only the passages the
kernel served, its claim naming the weights by SHA-256. It runs only when
the person's install holds `in-process`, and only on a weights file the
policy pins (`addons.py policy --models`): its size first, then its
SHA-256. That hash is kept beside the box with the file's details (size,
times, inode), so a model of gigabytes is read again only when those
moved, as index-cache keeps a folder's; a file seen changing within two
seconds of its hashing is read again regardless.

The index is kept in `BOX.runtime/index`, mode 700: it holds the folder's
text, so it is as private as the folder.

Exit codes, the kernel's: `bring` 0 something was mirrored, 42 nothing was
or the policy doesn't check, 2 refused; `ask` the bite's own.

**Never:** seals; reads a seal key; goes online; writes anything but the
mirror, the index and `brought-in.json`, and, through the kernel's bite, the
box's record.
"""

from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import time
import io
import json
import re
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


def read_raw(folder: Path, endings: list[str]) -> list[Path]:
    """The files under `folder` a reader with these endings takes that the
    box reads raw already: UTF-8 with no NUL in its start, as the kernel
    tells text (its size limit aside, so this refuses more, never less).
    Every such file when the card names no endings."""
    out = []
    for p in sorted(folder.rglob("*")):
        if not p.is_file() or (endings and p.suffix.lower() not in endings):
            continue
        try:
            raw = p.read_bytes()
            if b"\0" not in raw[:8192]:
                raw.decode("utf-8")
                out.append(p)
        except (OSError, UnicodeDecodeError):
            continue
    return out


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
def seen_as(folder: Path) -> str:
    """The name a folder's mirror is kept under: its own, but that a box
    reads no folder whose name starts with a dot (.github), so its mirror
    would sit there unread; it drops the dot."""
    return folder.name.lstrip(".") or "dot"


def do_bring(o: dict) -> int:
    import addons  # the policy and the catalog, only when bringing

    box = Path(o["--box"]).resolve()
    name, label = o["--reader"], o["--as"]
    froms = [Path(f).resolve() for f in o["--from"]]
    if not label.replace("-", "").replace("_", "").isalnum():
        return refuse("--as is a short name: letters, digits, - and _")
    if len({seen_as(f) for f in froms}) != len(froms):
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
    _, why = install(box, Path(o["--policy"]), o["--registrar"])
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
            twice = read_raw(f, held[name].reads)
            if twice or not held[name].reads:
                said = f" ({twice[0].name} is read as text already)" if twice else ""
                return refuse(f"{f} is in what the box reads already{said}")
        if inside(f, mirror) or inside(mirror, f):
            return refuse(f"{f} and the mirror hold one another")
    opts = o.get("--option") or []
    card = (script.parent / "README.md").read_text(encoding="utf-8")
    for a in opts:
        if a in ("--from", "--to", "--box"):
            return refuse(f"--option {a}: bring says where a reader reads and writes")
        if a.startswith("-") and not re.search(
            rf"(?<![\w-]){re.escape(a)}(?![\w-])", card
        ):
            return refuse(f"--option {a}: {name}'s card names no such option")
    this = {"reader": name, "as": label, "from": sorted(map(str, froms))}
    if opts:
        this["options"] = opts
    rows = brought(box)
    if mirror.exists() and this not in rows:
        return refuse(f"{mirror} is there already, from another bringing")

    made = not mirror.exists()
    mirror.mkdir(parents=True, exist_ok=True)
    hidden = any(seen_as(f) != f.name for f in froms)
    if len(froms) > 1 and "parallel-read" in held and not opts and not hidden:
        got = run(PARALLEL, "--reader", name, *[a for f in froms for a in ("--from", f)],
                  "--to", mirror)  # fmt: skip
        codes, how = [got.returncode], "through parallel-read"
        said = [got.stderr.strip()] if got.returncode == REFUSED else []
    else:
        codes, said = [], []
        for f in froms:
            got = run(script, "mirror", "--from", f, "--to", mirror / seen_as(f), *opts)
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


# ── start ────────────────────────────────────────────────────────────────────
def do_start(o: dict) -> int:
    import addons

    box, key = Path(o["--box"]).resolve(), Path(o["--key"]).resolve()
    if box.exists():
        return refuse(f"{box} is there already; a box is laid again beside, never over")
    if key.exists():
        return refuse(f"{key} is there already; a new box has a new key")
    ident = box.with_name(box.name + "-id")
    if ident.exists():
        return refuse(f"{ident} is there already; a new install has a new identity")
    if o.get("--registry") and not Path(o["--registry"]).is_file():
        return refuse(f"{o['--registry']} is not a file")
    if o["--from"]:
        return refuse("--from is refused for now: share, digest, coming-up, pii-audit "
                      "and stale-answers in the base can't read a box laid from "
                      "several places yet; name your folder with --pile, read where "
                      "it is")  # fmt: skip
    if not box.parent.is_dir():
        return refuse(f"{box.parent} is not a folder")
    pol, why = addons.read_policy(Path(o["--policy"]), o["--registrar"])
    if why:
        print(f"the policy doesn't check: {why}")
        return ESCALATE
    cards = addons.catalog()
    off = sorted(n for n, files in pol["required"].items()
                 if not addons.holds(cards, n, files))  # fmt: skip
    if off:
        return refuse(f"the base doesn't hold: {', '.join(off)} changed since the "
                      "policy pinned it")  # fmt: skip
    pile = (
        Path(o["--pile"]).resolve()
        if o.get("--pile")
        else box.with_name(box.name + "-files")
    )
    made_pile = not pile.exists()
    if not made_pile and not pile.is_dir():
        return refuse(f"{pile} is not a folder")
    words = Path(o["--words"]).resolve() if o.get("--words") else None
    made_words = None
    if words is None and "starter-words" in pol["required"]:
        words = box.with_name(box.name + "-words.txt")
        if words.exists():
            return refuse(f"{words} is there already; name it with --words to use it")
        starter = cards["starter-words"].folder / "starter.py"
        got = run(starter, "copy", "--to", words)
        if got.returncode != ALIVE:
            return refuse(f"starter-words refused: {got.stderr.strip()}")
        made_words = words
    pile.mkdir(exist_ok=True)
    argv = ["init", "--box", box, "--pile", pile, "--key", key]
    for f in o["--from"]:
        argv += ["--from", f]
    if words is not None:
        argv += ["--words", words]
    got = run(KERNEL, *argv)
    if got.returncode != ALIVE:  # nothing of this run is left behind
        if made_words is not None:
            made_words.unlink(missing_ok=True)
        if made_pile and not any(pile.iterdir()):
            pile.rmdir()
        if box.is_dir() and not (box / "record.jsonl").exists():
            shutil.rmtree(box, ignore_errors=True)
        return refuse(f"the kernel refused the box: {got.stderr.strip()}")
    install(box, Path(o["--policy"]), o["--registrar"])
    held, why = checked(box)
    if why:
        return refuse(why)
    mine = ""
    if "share" in held:  # the identity others send to; never the seal key
        got = run(held["share"].folder / "share.py", "id", "--to", ident)
        mine = got.stdout.split()[0] if got.returncode == ALIVE and got.stdout else ""
        if mine:
            remember(box, id=str(ident))
    if o.get("--registry"):
        remember(box, registry=str(Path(o["--registry"]).resolve()))
    said = keep_index(box)
    readers = addons.readers(held)
    print(f"{pol['org']}'s install at {box}")
    print(f"  the base: {len(pol['required'])} add-ons, all holding; "
          f"{len(pol['allowed'])} you may add")  # fmt: skip
    print(f"  your seal key is {key}: keep it; nothing here reads it")
    print(f"  your files' mirrors go in {pile}")
    if o["--from"]:
        print(
            f"  read where they are: {', '.join(f.split('=', 1)[0] for f in o['--from'])}"
        )
    if words is not None:
        print(
            f"  your words list is {words}{' (a first-day copy; edit it)' if made_words else ''}"
        )
    print(f"  index: {said}")
    if mine:
        print(f"  your share identity is {ident}: keep it. Give your registrar this "
              f"key to register, by your name:\n    {mine}")  # fmt: skip
    print("\nNext:")
    me = Path(sys.argv[0]).name if sys.argv and sys.argv[0] else "runtime.py"
    for n in readers:
        print(f"  python {me} bring --box {box} --reader {n} --as NAME --from FOLDER")
        print(f"      {n}: {held[n].line}")
    print(f"  python {me} ask --box {box} your question")
    runs = sorted(n for n, c in held.items() if c.role in ("page", "tools", "makes"))
    if runs:
        print(f"  python {me} run --box {box} NAME   # one of: {', '.join(runs)}")
    print(
        f"  python {me} receive --box {box} --package FILE   # an answer a colleague sent"
    )
    print(
        f"  python addons.py list --box {box} --policy {o['--policy']} --registrar ..."
    )
    if "tip-pin" in held:
        print("  tip-pin: write where your record ends somewhere this machine's "
              "willow can't reach (its card says how)")  # fmt: skip
    return ALIVE


# ── receive ──────────────────────────────────────────────────────────────────
def do_receive(o: dict) -> int:
    box, pkg = Path(o["--box"]).resolve(), Path(o["--package"]).resolve()
    if not pkg.is_file():
        return refuse(f"{pkg} is not a file")
    held, why = checked(box)
    if why:
        return refuse(why)
    if "share" not in held:
        return refuse("share isn't in this install")
    inst, _ = install(box)
    if not inst.get("id"):
        return refuse("this install has no share identity; start makes one")
    if o.get("--registry"):
        if not Path(o["--registry"]).is_file():
            return refuse(f"{o['--registry']} is not a file")
        remember(box, registry=str(Path(o["--registry"]).resolve()))
        inst, _ = install(box)
    if not inst.get("registry"):
        return refuse("no registry to say whose a key is: name it with --registry")
    # the check at home: every layer and the chain, by share; a row whatever it found
    got = run(held["share"].folder / "share.py", "receive", "--box", box,
              "--id", inst["id"], "--package", pkg)  # fmt: skip
    sys.stdout.write(got.stdout)
    sys.stderr.write(got.stderr)
    if got.returncode == REFUSED:
        return REFUSED
    # and whose each key is, by the registry the registrar signs
    who = run(HERE / "registry.py", "who", "--reg", inst["registry"],
              "--registrar", inst["registrar"], "--package", pkg)  # fmt: skip
    print("who signed it, by the registry:")
    for line in (who.stdout + who.stderr).strip().splitlines():
        print(f"  {line}")
    if who.returncode == REFUSED:
        return REFUSED
    return ALIVE if got.returncode == ALIVE and who.returncode == ALIVE else ESCALATE


# ── ask ──────────────────────────────────────────────────────────────────────
def load(path: Path, name: str):
    """A module of the pinned Willow, by its file."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def indexed(box: Path, text: str, at: Path) -> dict | None:
    """The kernel's bite from the kept index, or None when the index can't
    answer for this box (then the kernel reads the folder and says why).
    The passages are the kernel's own: scan only narrows which ones its
    `rank` looks at; the row is the kernel's `append`, as its bite writes."""
    kernel = sys.modules["kernel"]
    cache = load(INDEX_CACHE, "willow_index_cache")
    scan = load(WILLOW / "adapters" / "stdlib" / "batch-ask" / "scan.py", "willow_scan")
    with (
        contextlib.redirect_stdout(io.StringIO()),
        contextlib.redirect_stderr(io.StringIO()),
    ):
        if cache.main(["--box", str(box), "--to", str(at)]) != ALIVE:
            return None
    os.chmod(at, 0o700)
    cfg = kernel.config(box)
    alias, listed = {}, {}
    if "words" in cfg:  # asked with their words, as the kernel's bite asks
        alias, sha, why = kernel.read_words(Path(cfg["words"]), box)
        if why is not None:
            return None
        listed = {"words_sha256": sha}
    rows, breaks = kernel.read(box / "record.jsonl")
    k = kernel.bite_key(text)
    if breaks or k is None:
        return None
    ts = kernel.now()
    for subj, row in kernel.sealed(box, rows).items():  # a sealed answer first
        prop, asked, why = kernel.standing(box, rows, subj, row)
        if why is None and asked == k:
            kernel.append(box, ts, "bite", bite_key=k, answered_by=subj, served=[])
            return {"state": "sealed", "answer": prop["data"], "by": subj}
    served = scan.Index(at).rank(text, alias, None)
    refs = [{"id": c["id"], "where": f"{c['path']}:{c['line']}",
             "echo": kernel.echo(text, c["text"])} for c in served]  # fmt: skip
    kernel.append(box, ts, "bite", bite_key=k, served=refs, **listed)
    answers = [r for r in refs if not r["echo"]]
    state = "populated" if answers else "echo" if refs else "empty"
    return {"state": state, "bite_key": k,
            "served": [{**r, "text": c["text"]} for r, c in zip(refs, served)]}  # fmt: skip


def install(box: Path, policy: Path | None = None, registrar: str | None = None):
    """The install this box is: {policy, registrar}, kept beside the box.
    Given both, it is written, the first time; the registrar never changes
    after (a new one is a new install), the policy may, signed by it."""
    f = beside(box) / "install.json"
    try:
        was = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        was = None
    if policy is None:
        return was, None
    if was and was.get("registrar") != registrar:
        return (
            None,
            "this box's install has another registrar; a new one is a new install",
        )
    now = {**(was or {}), "policy": str(policy.resolve()), "registrar": registrar}
    if now != was:
        f.write_text(json.dumps(now, indent=1) + "\n")
    return now, None


def remember(box: Path, **fields) -> None:
    """Add to what the install keeps (its share identity, its registry)."""
    f = beside(box) / "install.json"
    was = json.loads(f.read_text(encoding="utf-8"))
    f.write_text(json.dumps({**was, **fields}, indent=1) + "\n")


def checked(box: Path):
    """(what the install holds, why not): the policy checks and every add-on
    in its base still holds. Asked every time; about 0.07 s."""
    import addons

    inst, _ = install(box)
    if not inst:
        return None, "this box isn't an install yet: bring names its policy"
    pol, why = addons.read_policy(Path(inst["policy"]), inst["registrar"])
    if why:
        return None, f"the policy doesn't check: {why}"
    held, why = addons.holding(box, pol)
    if why:
        return None, why
    off = sorted(set(pol["required"]) - set(held))
    if off:
        return None, (f"the base doesn't hold: {', '.join(off)} changed since the "
                      "policy pinned it")  # fmt: skip
    return held, None


def withheld(doc: dict, held: dict) -> dict:
    """What prints, through privacy's own scrub when the install holds it:
    the same passages, personal data and keys withheld, and counted."""
    if "privacy" not in held:
        return doc
    privacy = load(held["privacy"].folder / "privacy.py", "willow_privacy")
    found: dict = {}
    for s in doc.get("served", []):
        listed = privacy.password_list(s["where"].rsplit(":", 1)[0])
        s["text"] = privacy.scrub(s["text"], found, listed)
    if "answer" in doc:
        doc["answer"] = privacy.scrub(doc["answer"], found)
    doc["withheld"] = dict(sorted(found.items()))
    return doc


def do_run(box: Path, name: str, args: list[str]) -> int:
    """One add-on the install holds, by the command its card gives, on this
    box; what it prints through privacy when the install holds it."""
    import addons

    held, why = checked(box)
    if why:
        return refuse(why)
    card = held.get(name)
    if card is None:
        return refuse(f"{name} isn't an add-on this install holds; "
                      "addons.py list says what it may add")  # fmt: skip
    if card.role == "reads" and card.mirror:
        return refuse(f"{name} reads files in: runtime.py bring --reader {name}")
    how = addons.command(card)
    if how is None:
        return refuse(f"{name}'s card shows no command to run")
    script, verb_first, takes_box = how
    if any(a == "--box" or a.startswith("--box=") for a in args):
        return refuse("run says which box: the install's own")
    if takes_box:
        at = 1 if verb_first and args and not args[0].startswith("-") else 0
        args = [*args[:at], "--box", str(box), *args[at:]]
    got = subprocess.run([sys.executable, str(script), *args], capture_output=True,
                         text=True, stdin=subprocess.DEVNULL, check=False)  # fmt: skip
    out, err = got.stdout, got.stderr
    if "privacy" in held:
        privacy = load(held["privacy"].folder / "privacy.py", "willow_privacy")
        found: dict = {}
        out, err = privacy.scrub(out, found), privacy.scrub(err, found)
        if found:
            err += "withheld by privacy: " + ", ".join(
                f"{n} {k}" for k, n in sorted(found.items())) + "\n"  # fmt: skip
        for made in made_files(card, args):
            err += scrubbed(privacy, made)
    sys.stdout.write(out)
    sys.stderr.write(err)
    return got.returncode


def made_files(card, args: list[str]) -> list[Path]:
    """The files an add-on whose card `writes: to` was told to write."""
    if "to" not in [w.strip() for w in card.writes.split(",")]:
        return []
    return [Path(args[i + 1]) for i, a in enumerate(args[:-1]) if a == "--to"]


DOCUMENTS = {".md", ".txt", ".csv", ".tsv", ".html", ".htm"}


def scrubbed(privacy, made: Path) -> str:
    """A document an add-on made, put through privacy where it lies, as what
    prints is: a timeline or a digest is what gets sent on. Anything else it
    wrote (share's signed package, an index, scrub's .docx) is left as made,
    and said: scrubbing it would break it."""
    if not made.is_file():
        return ""
    if made.suffix.lower() not in DOCUMENTS:
        return f"privacy: {made} isn't a document; left as made, unread\n"
    try:
        text = made.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return f"privacy: {made} isn't UTF-8 text; left as made, unread\n"
    found: dict = {}
    clean = privacy.scrub(text, found)
    if not found:
        return ""
    made.write_text(clean, encoding="utf-8")
    return f"withheld by privacy in {made}: " + ", ".join(
        f"{n} {k}" for k, n in sorted(found.items())) + "\n"  # fmt: skip


def lacking(box: Path, question: str, doc: dict) -> dict:
    """Beside each passage served, the question's content words it doesn't
    hold, by the kernel's own matching (`held_by`, with the words list the
    bite was asked with). What is served, and its order, are the kernel's;
    this only says what each passage is missing, so one that holds half the
    words, and not the one that matters, shows as that."""
    import kernel

    want = sorted(set(kernel.words(question)) - kernel.FUNCTION)
    cfg = config(box) or {}
    alias: dict = {}
    if "words" in cfg:
        got, _, why = kernel.read_words(Path(cfg["words"]), box)
        alias = got if not why and got else {}
    for s in doc.get("served", []):
        c = {"text": s["text"], "path": s["where"].rsplit(":", 1)[0]}
        s["lacks"] = [w for w in want if not kernel.held_by(w, kernel.toks(c), alias)]
    return doc


def do_ask(box: Path, question: str) -> int:
    sys.path.insert(0, str(WILLOW))
    import kernel

    held, why = checked(box)
    if why:
        return refuse(why)
    doc = None
    if (box / "kernel.json").is_file():
        try:
            doc = indexed(box, question, index_of(box))
        except (OSError, ValueError):
            doc = None  # an index half there: the kernel reads the folder
    if doc is None:
        got = io.StringIO()
        with contextlib.redirect_stdout(got):
            code = kernel.main(["bite", "--box", str(box), question])
        try:
            doc = json.loads(got.getvalue())
        except ValueError:  # a refusal: the kernel's words, untouched
            print(got.getvalue(), end="")
            return code
    print(json.dumps(withheld(lacking(box, question, doc), held), ensure_ascii=False))
    served = doc["state"] in ("sealed", "populated")
    return ALIVE if served else ESCALATE


# ── suggest ──────────────────────────────────────────────────────────────────
def details(st: os.stat_result) -> list[int]:
    return [st.st_size, st.st_mtime_ns, st.st_ctime_ns, st.st_ino]


def weights_sha(box: Path, f: Path) -> str:
    """The weights file's SHA-256, read again only when its details moved."""
    kept_at = beside(box) / "weights.json"
    try:
        kept = json.loads(kept_at.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        kept = {}
    st = f.stat()
    was = kept.get(str(f)) if isinstance(kept, dict) else None
    racy = was and st.st_mtime_ns >= was.get("at", 0) - 2_000_000_000
    if was and was.get("details") == details(st) and not racy:
        return was["sha256"]
    at = time.time_ns()
    h = hashlib.sha256()
    with f.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    kept = kept if isinstance(kept, dict) else {}
    kept[str(f)] = {"details": details(st), "sha256": h.hexdigest(), "at": at}
    kept_at.write_text(json.dumps(kept, indent=1) + "\n")
    return h.hexdigest()


def do_suggest(o: dict) -> int:
    import addons

    box, weights = Path(o["--box"]).resolve(), Path(o["--weights"]).resolve()
    if not weights.is_file():
        return refuse(f"{weights} is not a file")
    pol, why = addons.read_policy(Path(o["--policy"]), o["--registrar"])
    if why:
        print(f"the policy doesn't check: {why}")
        return ESCALATE
    held, why = addons.holding(box, pol)
    if why:
        return refuse(why)
    if "in-process" not in held:
        return refuse(
            "in-process isn't in this install; addons.py list says what it may add"
        )
    size = weights.stat().st_size
    pinned = {sha: m for sha, m in pol["models"].items() if m["bytes"] == size}
    sha = weights_sha(box, weights) if pinned else ""
    if sha not in pinned:
        return refuse(f"{weights.name} isn't a model the policy pins "
                      f"({len(pol['models'])} pinned, by sha256 and size)")  # fmt: skip
    script = held["in-process"].folder / "in_process.py"
    got = run(script, "ask", "--box", box, "--model", weights, o["question"])
    sys.stdout.write(got.stdout)
    sys.stderr.write(got.stderr)
    return got.returncode


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in (
        "start",
        "bring",
        "ask",
        "suggest",
        "receive",
        "run",
    ):
        return refuse(
            "usage: runtime.py start|bring|ask|run|suggest|receive ... (see the docstring)"
        )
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
    if verb == "run":
        if len(rest) < 3 or rest[0] != "--box":
            return refuse("usage: runtime.py run --box BOX NAME [ARGS...]")
        return do_run(Path(rest[1]).resolve(), rest[2], rest[3:])
    if verb == "suggest":
        need = {"--box", "--policy", "--registrar", "--weights"}
        o, i = {}, 0
        while i + 1 < len(rest) and rest[i] in need:
            o[rest[i]], i = rest[i + 1], i + 2
        missing = sorted(need - o.keys())
        if missing or i >= len(rest):
            return refuse(f"suggest needs {missing[0] if missing else 'a question'}")
        o["question"] = " ".join(rest[i:])
        return do_suggest(o)
    if verb == "receive":
        need, may = {"--box", "--package"}, {"--registry"}
    elif verb == "start":
        need = {"--box", "--policy", "--registrar", "--key"}
        may = {"--pile", "--from", "--words", "--registry"}
    else:
        need = {"--box", "--reader", "--as", "--from"}
        may = {"--policy", "--registrar", "--option"}
    o: dict = {"--from": [], "--option": []}
    i = 0
    while i < len(rest):
        flag = rest[i]
        if flag not in need | may:
            return refuse(f"{verb} takes no {flag}")
        if i + 1 >= len(rest):
            return refuse(f"{flag} needs a value")
        if flag in ("--from", "--option"):
            o[flag].append(rest[i + 1])
        else:
            o[flag] = rest[i + 1]
        i += 2
    missing = sorted(need - {k for k, v in o.items() if v})
    if missing:
        return refuse(f"{verb} needs {missing[0]}")
    if verb == "start":
        return do_start(o)
    if verb == "receive":
        return do_receive(o)
    if ("--policy" in o) != ("--registrar" in o):
        return refuse("bring takes --policy and --registrar together, or neither")
    if "--policy" not in o:
        inst, _ = install(Path(o["--box"]).resolve())
        if not inst:
            return refuse("this box isn't an install yet: start it, or give "
                          "bring --policy and --registrar")  # fmt: skip
        o["--policy"], o["--registrar"] = inst["policy"], inst["registrar"]
    return do_bring(o)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
