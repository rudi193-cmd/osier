"""runtime.py: an install's fast path, from what it is made of. Python 3.9+.

    python runtime.py start --box BOX --policy FILE --registrar KEY --key FILE
                            [--archive FOLDER]
                            [--pile FOLDER] [--from NAME=FOLDER|NAME=@LIST ...] [--words FILE]
                            [--registry FILE]
    python runtime.py receive --box BOX --package FILE [--registry FILE]
    python runtime.py bring --box BOX [--policy FILE --registrar KEY] --reader NAME
                            --as LABEL --from FOLDER [--from FOLDER ...]
                            [--option ARG ...]
    python runtime.py ask   --box BOX QUESTION...
    python runtime.py run   --box BOX NAME [ARGS...]
    python runtime.py suggest --box BOX [--policy FILE --registrar KEY] [--weights FILE]
                              [--local URL] [--cloud URL --model NAME] [--voice FILE]
                              QUESTION...
    python runtime.py interview ask    --box BOX --to FOLDER [--questions FILE] [--every DAYS]
    python runtime.py interview answer --box BOX --to FOLDER --text WORDS
                              [--policy FILE --registrar KEY] [--weights FILE]
                              [--local URL] [--cloud URL --model NAME] [--voice FILE]
    python runtime.py interview skip   --box BOX --to FOLDER
    python runtime.py interview models --box BOX --to FOLDER --may none|local|any
    python runtime.py interview keep   --box BOX --to FOLDER [--text WORDS]
    python runtime.py interview drop   --box BOX --to FOLDER
    python runtime.py refresh --box BOX
    python runtime.py backup  --box BOX --to FOLDER
    python runtime.py provider --box BOX

**The house.** What an organisation keeps of its own comes in its policy,
signed with the rest (addons.py's `house`): an archive every install
mirrors, a voice, an interviewer's job, a question list. Nothing here names
an organisation; a scooter club's archive and a family's tree
are each a base file of their own, run by this same file.

**`start`** makes a person's install, the first time, from the organisation's
policy: it checks the policy is signed by the registrar for the Willow this
runs, lays the box with the kernel's own `init` (which writes the person's
seal key at `--key`; nothing here reads it), records the install beside the
box, checks every add-on in the base holds, builds the index, and says what
to do next. The pile, where `bring` writes its mirrors, is `--pile` or a new
folder beside the box (`BOX-files`). A folder the person already keeps is
read where it is, never copied, by naming it as the pile (`--pile ~/notes`).
Several folders are read each where it is kept with `--from NAME=FOLDER`,
once for each (the kernel's VI.9): a question finds a passage in any of
them, said as `NAME/FILE`, and every add-on in the base reads them all.
Without `--words`, when the base holds
`starter-words`, its first-day list is copied beside the box (`BOX-words.txt`,
readable only by the person) to start from. A box that is there already is
refused: a box is laid again beside, never over.

**The archive.** When the policy's house has a `mirror`, `start` also
mirrors the organisation's archive (`--archive`, a folder only read, which
must hold each folder or file the mirror `needs`) into the pile, in `PILE/INTO/`,
by the mirror's steps: each an add-on of the base, run by its card's own
command. A step that exits 42, a reader that found nothing to read (a
family with no journal yet), is said and passed; any other refuses. A pile that holds that folder already, or lies in the archive, is
refused; nothing of a mirror that failed is left behind.

**`refresh`** lets every narrators' bringing in again, read from where it
came and held to the grants as they stand now: a grant or a death
sealed since, a withdrawal, an `--until` passed, each reaches the box
here. When consent-register can't answer (its record doesn't verify),
the narrators' mirror is emptied, never served unchecked. It also
mirrors the archive in again, for an archive that keeps
changing (a ledger written in every day, a recipe box): the install
checked first, as `ask` checks it, then the policy's steps run on the
archive `start` was given, into a folder beside the box, and only when
every step held, and something was found, is it swapped in for
`PILE/INTO/`, the index brought current after. A refresh that fails, or
whose steps all found nothing, leaves the mirror as it was. It says
how many of the files the box reads came in new, changed and went (a
reader's own hidden files beside them are compared, not counted); 0 when
anything moved, 42 when the mirror is as it was, 2 refused.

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
received answer is never the person's approval. What the registry's check
found is kept beside the box (`registry-names.json`), here and at `start`,
`provider` and `refresh`, for the Model Context Provider, which names who
sent a package by it and can't check a registry itself. 0 when it held and every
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

Each folder is mirrored whole into `PILE/brought-in/NAME-LABEL/FOLDERNAME/`,
by the reader itself. More than one folder goes through `parallel-read`, one
worker a core, when the install holds it (it is in the base): the same bytes
as one after another, in a fraction of the time. Then the box's index is
brought current by `index-cache --box`, beside the box, so the next question
doesn't wait on reading the folder.

**Narrators' words** come in only by their grants. A bringing `--as
narrators` needs consent-register in the install: the reader mirrors
their folders beside the box first (`BOX.runtime/narrators-stage/`), and
only the files a standing grant lets out (consent-register's `lets_out`,
by the path each will have in the box) are put where the box reads;
each narrator's folder held back is named, with why (no standing grant,
taken back, waiting on their death) and the grant that lets it in. 42
when any is held back. Nothing held back is in the box, so nothing that
asks it can serve it: not `ask`, not a model, not the Provider.

Where the words were kept with a consent record of their own (an Intake
Desk's), the folder they come from can say which of its files still stand:
a `.standing.json` beside them, `{"files": [path, ...]}`, each as the folder
names it, which the desk writes at every export and every refusal. A folder
that carries one is copied beside the box with only those files before any
reader runs, so a narrator withdrawn there is gone at the next `refresh`
though their grant here still stands: narrowing waits on no seal, and a
grant here still has to let in what stands. How many files a list left
out is said, never which. A list that can't be read lets nothing of its
folder in: `bring` refuses, and `refresh` empties the narrators' mirror.

A mirror is never written over unless it is the same bringing again (the
same reader and label, from the same folders), as kept in
`BOX.runtime/brought-in.json`; a reader's re-mirror then overwrites each file
with its original's text again. A folder inside what the box reads already,
or inside the mirror, or holding it, is refused.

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
privacy, the counts said after; its exit code is the add-on's.

Each passage `ask` prints carries **`lacks`**: the question's content words
it doesn't hold, by the kernel's own matching and the box's words list. The
kernel serves a passage holding half the words, and on a broad folder that
half is often the ordinary ones ("new", "get"): "which laptop does a new
hire get" served a commit line about a new game, `lacks: hire, laptop`.
Nothing served changes; the miss is said.

**`ask`** is the kernel's own bite, answered from the kept index, by Willow's
`indexed-bite` (writes the record, reaches no network, hands nothing to a
model): index-cache brings the index current, reading only files that
moved, batch-ask's scan narrows which passages the kernel's own `rank`
looks at, and the kernel writes its own bite row. It prints what
`kernel.py bite` prints, the same JSON, passages and exit code, so whatever
is asked can still be proposed and sealed. When the index can't be used it
is the kernel's bite, which says why. No model and no assistant is in it.

**`suggest`** has a model suggest an answer, in the policy's voice, which
waits for the person's seal like any other: local first, the cloud second. Each tier is given only the passages the kernel served, under
Willow's rule to answer only from them and cite each, and a reply that
cites nothing is proposed to no one. In turn, stopping at the first that
suggests:

1. **In this process**, with `--weights`: Willow's `in-process`, the
   weights loaded inside its own process (no server, no port), its claim
   naming them by SHA-256. Only when the install holds `in-process`, and
   only on a weights file the policy pins (`addons.py policy --models`):
   its size first, then its SHA-256. That hash is kept beside the box with
   the file's details (size, times, inode), so a model of gigabytes is read
   again only when those moved; a file seen changing within two seconds of
   its hashing is read again regardless.
2. **A model server on this machine**: Willow's `local-model`, when the
   install holds it: Ollama, LM Studio, llama.cpp's server and the rest,
   found on their own ports (or `--local URL`, on this machine only). A URL
   off this machine is refused before a word goes out.
3. **The cloud**, only when the person names it for this question
   (`--cloud URL --model NAME`, its key from `OPENAI_API_KEY`), and only
   when the install holds `openai-compatible`: an add-on that leaves the
   machine, which a policy takes only by the registrar's `--let`, its
   reason signed in, and a person adds only by their own seal. What goes
   is what the bite served, as the kernel served it: privacy's scrub
   doesn't stand between them. Willow's `sent-log` says afterwards what
   left, and to where.

**The voice** is the persona card the policy's house holds (written beside
the box, in `BOX.runtime/house/`, as the policy says it), or `--voice FILE`:
compiled by Willow's `persona-card` the first time and whenever it changes,
its SHA-256 on the person's record, and put
before the rule (never in place of it), its hash in each suggestion's
claim.

**`interview`** is Willow's `memoir` with the voice as the interviewer: one
narrator, their own folder (`--to`), a question at a time and their answers
kept there in their own words, a file each. Their list is `questions.txt`
in that folder, copied the first time from the policy's house or
`--questions FILE`, and never written over. `ask` is memoir's, with the
box: under a follow-up, their answer is quoted and the archive's lines near
it shown, a prompt for the memory. The pace is the narrator's: a question
a week, or what a line `every: DAYS` in their list sets (`every: 1` a
day, `every: 0` whenever they ask), or `--every DAYS` for one ask. `skip`
passes a question by.

`answer` keeps their words by memoir, then the interviewer drafts one
follow-up to what they said, by the same tiers as `suggest` (this process,
a server on this machine, then the cloud only when named for this answer,
which takes their words with it). It is shown the question, their answer
and at most three of the box's passages near it, each as `ask` serves it,
privacy's scrub and all, and told the house's `interviewer` job (or, with
none, to ask about their own history), always to ask, never to tell. Its
question waits in their folder (`.waiting.json`) and goes in their list
only by the person's own `keep` (or `keep --text` in their own words), as a
`then:` line under the question answered, marked with who asked it, so
memoir asks it next with their answer quoted. `drop` lets it go. A question isn't a claim about the
archive, so nothing here is proposed or sealed; the answers stay the
narrator's, in their folder, until a box reads it like any other.

The index is kept in `BOX.runtime/index`, mode 700: it holds the folder's
text, so it is as private as the folder.

Exit codes, the kernel's: `bring` 0 something was mirrored, 42 nothing was
or the policy doesn't check, 2 refused; `ask` the bite's own.

**`backup`** (Model-Context-Provider's): Willow's backup of the box, and
beside it a zip of what this runtime keeps beside the box (`install.json`,
`brought-in.json`, `weights.json`; never the index, which is made again,
nor the share identity, a secret). Each copy is checked byte for byte
before it is kept, and one that fails is deleted. A folder holding the seal
key is refused, as Willow's backup refuses it.

**`provider`** points Model-Context-Provider at the box: its doors (an AI
assistant asks the box over MCP, never seals), its seal page (the person's
own click carries out the kernel's seal) and its set-up. The provider is
used as it is, by its pin (provider.pin.json: its commit, held to its git,
as willow_pin holds Willow), from `PROVIDER` (else a sibling folder named
Model-Context-Provider). This runs its `set_up.py --box BOX`, which only
checks and prints, and prints the line that starts the seal page for the
person to run. It never starts the seal page, writes a client's settings,
or opens anything.

**Never:** seals; reads a seal key; goes online, but for `--cloud` when the
person names it and the install holds it; starts the seal page; writes
anything but the archive's mirror, the house's files, the mirrors `bring` makes, the index,
what is kept beside the box, a backup where it is told, a narrator's
folder by memoir and the interviewer's waiting question, and, through the kernel's
bite, the box's record.
"""

from __future__ import annotations

import contextlib
import errno
import hashlib
import importlib.util
import time
import json
import re
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import zipfile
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
#: a bringing `--as` this is narrators' own words: in only by their grants
NARRATORS = "narrators"
PROVIDER_PIN = HERE / "provider.pin.json"

#: `python SCRIPT ARGS`, but with the script's compiled code kept between
#: runs (Model-Context-Provider's runtime.LAUNCH, unchanged): Python compiles
#: a script it is handed from its source every time, and keeps a module's.
#: This loads the script as `__main__` from its file, by the loader that
#: reads and writes __pycache__, so the kernel isn't compiled on every run.
LAUNCH = (
    "import importlib.util as u,os,sys;"
    "p=sys.argv[1];sys.argv=sys.argv[1:];"
    "os.path.isfile(p) or (print(sys.executable+': can'+chr(39)+'t open file '+repr(p),"
    "file=sys.stderr),sys.exit(2));"
    "sys.path[0]=os.path.dirname(os.path.abspath(p));"
    "s=u.spec_from_file_location('__main__',os.path.abspath(p));m=u.module_from_spec(s);"
    "sys.modules['__main__']=m;s.loader.exec_module(m)"
)


def refuse(why: str) -> int:
    print(f"refused: {why}", file=sys.stderr)
    return REFUSED


def run(script: Path, *argv, cwd: Path | None = WILLOW) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-c", LAUNCH, str(script), *map(str, argv)],
                          capture_output=True, text=True, stdin=subprocess.DEVNULL,
                          cwd=cwd, check=False)  # fmt: skip


def script_of(name: str) -> Path | None:
    """An add-on's script, as the first command line of its card names it."""
    card = WILLOW / "adapters" / "stdlib" / name / "README.md"
    try:
        text = card.read_text(encoding="utf-8")
    except OSError:
        return None
    m = re.search(rf"python3? adapters/stdlib/{re.escape(name)}/(\S+\.py)", text)
    return card.parent / m.group(1) if m else None


def mirror_archive(mirror: dict, archive: Path, to: Path) -> str | None:
    """Mirror the archive into TO by the policy's own steps, each an add-on
    by its card's command; say what refused, or None."""
    import addons

    with tempfile.TemporaryDirectory() as tmp:
        fill = {"archive": str(archive), "work": tmp, "to": str(to)}
        for name, *args in mirror["steps"]:
            script = script_of(name)
            if script is None:
                return f"{name}'s card gives no command to run it by"
            argv = [addons.SLOTS.sub(lambda m: fill[m.group(1)], a) for a in args]
            got = run(script, *argv)
            if got.returncode == ESCALATE:  # a reader that found nothing to read
                print(f"  the mirror: {name} found nothing ({' '.join(args)})")
            elif got.returncode != ALIVE:
                return f"{name} refused: {(got.stderr or got.stdout).strip()}"
    return None


def house_file(box: Path, pol: dict, part: str) -> Path | None:
    """A file the policy's house holds (its voice, its questions), written
    beside the box as the policy says it, the policy's text winning."""
    h = pol.get("house", {}).get(part)
    if not h:
        return None
    f = beside(box) / "house" / Path(h["name"]).name
    if not f.is_file() or f.read_text(encoding="utf-8") != h["text"]:
        f.parent.mkdir(exist_ok=True)
        f.write_text(h["text"], encoding="utf-8")
    return f


def beside(box: Path) -> Path:
    """Where the runtime keeps what is the box's but not in it."""
    d = box.parent / (box.name + ".runtime")
    d.mkdir(exist_ok=True)
    return d


_LOCKS: dict[str, int] = {}  # the box locks this process holds, and how deep


@contextlib.contextmanager
def box_lock(box: Path):
    """One writer at a time to what is kept beside the box, across processes
    (flock on POSIX, msvcrt.locking on Windows; a lock file of its own, since
    the files it guards are replaced). It may be taken again by the process
    that holds it, so a verb can hold it for all it does and the helpers
    inside still take it for their own write. Waits for the other."""
    path = str(beside(box) / ".lock")
    if _LOCKS.get(path):
        _LOCKS[path] += 1
        try:
            yield
        finally:
            _LOCKS[path] -= 1
        return
    with open(path, "a+b") as fh:
        try:
            import fcntl
        except ImportError:  # Windows
            import msvcrt

            fh.seek(0)
            while True:
                try:
                    msvcrt.locking(fh.fileno(), msvcrt.LK_LOCK, 1)
                    break
                except OSError:
                    continue  # LK_LOCK gives up after ten tries: wait on
        else:
            fcntl.flock(fh, fcntl.LOCK_EX)
        _LOCKS[path] = 1
        try:
            yield
        finally:
            del _LOCKS[path]
            if os.name == "nt":
                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(fh, fcntl.LOCK_UN)


def write_atomic(f: Path, text: str) -> None:
    """F holds TEXT whole or what it held before, never part: written to a
    file of its own beside it, flushed to disk, then renamed over it. If the
    write fails (a full disk) nothing of it is left and F is as it was."""
    fd, tmp = tempfile.mkstemp(dir=f.parent, prefix=f.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, f)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(tmp)
        raise


def say_why(e: OSError) -> str:
    """What failed, in words: 'No space left on device', not a traceback."""
    return e.strerror or errno.errorcode.get(e.errno or 0, "") or str(e)


def keep_names(box: Path) -> str:
    """The registry checked again, and what it found kept beside the box
    for the Provider, which can't check it itself: who each key is, or
    that the registry doesn't hold. Says the check's first line, or ""
    when the install names no registry."""
    inst, _ = install(box)
    if not inst or not inst.get("registry"):
        return ""
    got = run(HERE / "registry.py", "check", "--reg", inst["registry"],
              "--registrar", inst["registrar"],
              "--seen", beside(box) / "registry-seen.json",
              "--names", beside(box) / "registry-names.json")  # fmt: skip
    return ((got.stdout + got.stderr).strip().splitlines() or [""])[0]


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


def in_reach(box: Path, reads: list[Path] | None = None) -> str:
    """ "" when the box and its runtime folder (BOX.runtime) are clear of every
    folder the box reads, else why not. READS is those folders; by default
    the box's own kernel.json's pile and sources (read for those paths only,
    never the key it names). The kernel serves every file under such a folder
    as the person's own passage, so the index and a reader's output kept in
    BOX.runtime would be read back into themselves. A hidden folder (a name
    beginning with a dot) is skipped by the kernel's walk, so a box under
    ~/notes/.willow/box is fine."""
    if reads is None:
        cfg = config(box)
        reads = read_places(cfg) if cfg else []
    mine = {"the box": box.resolve(),
            "its runtime folder": box.parent.resolve() / (box.name + ".runtime")}  # fmt: skip
    for folder in reads:
        for what, at in mine.items():
            if inside(at, folder) and not any(
                part.startswith(".") for part in at.relative_to(folder).parts
            ):
                return (f"{what} ({at}) is inside {folder}, a folder this box reads, "
                        "so what is kept there would be read back as the person's "
                        "own files; lay the box beside that folder, not in it "
                        "(or under a hidden folder, one whose name begins with a dot)")  # fmt: skip
    return ""


def brought(box: Path) -> list[dict]:
    f = beside(box) / "brought-in.json"
    try:
        rows = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    return rows if isinstance(rows, list) else []


# ── bring ────────────────────────────────────────────────────────────────────
def mirror_with(held: dict, name: str, script: Path, froms: list[Path],
                opts: list[str], to: Path) -> tuple[list[int], list[str], str]:  # fmt: skip
    """Each folder mirrored by the reader into TO/FOLDERNAME, through
    parallel-read when there are several and no options: (codes, what each
    refusal said, how)."""
    if len(froms) > 1 and "parallel-read" in held and not opts:
        got = run(PARALLEL, "--reader", name, *[a for f in froms for a in ("--from", f)],
                  "--to", to)  # fmt: skip
        said = [got.stderr.strip()] if got.returncode == REFUSED else []
        return [got.returncode], said, "through parallel-read"
    codes, said = [], []
    for f in froms:
        got = run(script, "mirror", "--from", f, "--to", to / f.name, *opts)
        codes.append(got.returncode)
        if got.returncode == REFUSED:
            said.append(got.stderr.strip())
    return codes, said, "one at a time" if len(froms) > 1 else ""


#: what a folder of narrators' words may carry to say which of its files
#: their own keeper still lets leave it ({"files": [path, ...]}, each as the
#: folder names it): an Intake Desk writes it beside its export, from its
#: own consent chain, at every export and every refusal
STANDING = ".standing.json"


def standing(froms: list[Path], into: Path) -> tuple[list[Path], int] | str:
    """Each folder narrators' words are brought from, as its own STANDING
    list lets it leave: a folder that carries one is copied into INTO with
    only the files it lists, so a narrator withdrawn where their words were
    kept is gone before any reader or grant here is asked; a folder without
    one is read as it is. Narrowing waits on no seal: a grant here still
    has to let each file in. Returns (the folders to read, how many files a
    list left out), or why not: a list that can't be read lets nothing of
    its folder in."""
    shutil.rmtree(into, ignore_errors=True)
    out, left = [], 0
    for f in froms:
        say = f / STANDING
        if not say.exists() and not say.is_symlink():
            out.append(f)
            continue
        try:
            names = json.loads(say.read_text(encoding="utf-8"))["files"]
            if not isinstance(names, list) or not all(
                isinstance(n, str) for n in names
            ):
                raise ValueError
        except (OSError, ValueError, KeyError, TypeError):
            shutil.rmtree(into, ignore_errors=True)
            return f"{say} can't be read, so nothing of {f.name} is let in"
        wanted = {n for n in names if n and not n.startswith("/")
                  and ".." not in Path(n).parts}  # fmt: skip
        to = into / f.name
        to.mkdir(parents=True)
        for g in sorted(f.rglob("*")):
            rel = g.relative_to(f).as_posix()
            if g.is_symlink() or not g.is_file() or rel == STANDING:
                continue
            if any(x.startswith(".") for x in g.relative_to(f).parts):
                continue  # a folder's own hidden files are never words
            if rel not in wanted:
                left += 1
                continue
            (to / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(g, to / rel)
        out.append(to)
    return out, left


def let_in(box: Path, held: dict, stage: Path, mirror: Path):
    """The narrators' mirror made again from STAGE with only the files a
    standing grant lets out, and whose every named person has had their say
    (consent-register's lets_out, by the path each will have in the box), so
    what isn't let out is never in the box for anything to serve. Returns ({file: why} held back, moved), or why not."""
    pile = Path(config(box)["pile"]).resolve()
    files = {
        (mirror / f.relative_to(stage)).relative_to(pile).as_posix(): f
        for f in sorted(stage.rglob("*"))
        if f.is_file()
        and not any(x.startswith(".") for x in f.relative_to(stage).parts)
    }  # a reader's own hidden files stay behind: they may name what is held back
    cr = load(held["consent-register"].folder / "consent_register.py",
              "willow_consent_register")  # fmt: skip
    # the people each file names are found in the files as they come in,
    # under the path each will have in the box: a name holds a file back
    # until that person has had their say
    at = mirror.relative_to(pile)
    passages = [{**c, "path": (at / c["path"]).as_posix()}
                for c in cr.kernel.chunks(stage)]  # fmt: skip
    verdict, why = cr.lets_out(box, list(files), pile=passages)
    if why:
        return why
    keep = [r for r in files if verdict[r] is None]
    reach: dict[str, str] = {}
    for to in ("cloud", "assistants"):  # the stronger last, so it stands
        kept, why = cr.lets_out(box, keep, pile=passages, to=to)
        if why:
            return why
        reach.update({r: to for r, w in kept.items() if w})
    # kept beside the box before the files come in, so nothing asks a model
    # with them before it knows which machines they are kept from
    keep_held_from(box, at.as_posix(), reach)
    was = files_of(mirror) if mirror.is_dir() else {}
    shutil.rmtree(mirror, ignore_errors=True)
    mirror.mkdir(parents=True)
    for rel, f in files.items():
        if verdict[rel] is None:
            (pile / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(f, pile / rel)
    return {r: w for r, w in verdict.items() if w}, files_of(mirror) != was


HELD_FROM = "held-from.json"


def keep_held_from(box: Path, under: str, reach: dict[str, str]) -> None:
    """Which narrators' files in the box a grant keeps from which machines
    ({file: cloud|assistants}), kept beside the box for suggest and for the
    Model Context Provider, which can't read a grant: the files UNDER a
    mirror replaced by REACH, every other mirror's as it was."""
    f = beside(box) / HELD_FROM
    with box_lock(box):  # read, change, write: no other writer between
        try:
            was = json.loads(f.read_text(encoding="utf-8"))["files"]
        except (OSError, ValueError, KeyError, TypeError):
            was = {}
        now = {r: w for r, w in was.items() if not r.startswith(under + "/")}
        now.update(reach)
        write_atomic(
            f, json.dumps({"files": dict(sorted(now.items()))}, indent=1) + "\n"
        )


def held_from(box: Path) -> dict[str, str] | None:
    """The files a grant keeps from a machine, as kept beside the box; None
    when that can't be read, so every narrators' file counts as kept."""
    f = beside(box) / HELD_FROM
    if not f.exists():
        return {}
    try:
        files = json.loads(f.read_text(encoding="utf-8"))["files"]
    except (OSError, ValueError, KeyError, TypeError):
        return None
    ok = isinstance(files, dict) and all(
        v in ("cloud", "assistants") for v in files.values()
    )
    return files if ok else None


def keeps_from(box: Path, question: str, to: str) -> str | None:
    """Why a model at TO (cloud or assistants) isn't asked QUESTION: the box
    serves it words a grant keeps from there; None when it may be. The box
    is read only when a grant keeps anything from a machine."""
    if held_from(box) == {}:
        return None
    doc = read(box, question)
    if doc.get("state") == "refused":
        return None  # the tier is refused the same way, on its own
    paths = {str(s.get("where", "")).rsplit(":", 1)[0] for s in doc.get("served", [])}
    kept = held_from(box)
    for p in sorted(paths):
        mirrored = "-" + NARRATORS + "/" in p and p.startswith("brought-in/")
        if kept is None and mirrored:
            return (
                f"it would be given {p}, and what grants keep from models can't be read"
            )
        if kept and kept.get(p) in ("assistants", to):
            what = (
                "every model and assistant"
                if kept[p] == "assistants"
                else "a model off this machine"
            )
            return f"it would be given {p}, which a grant keeps from {what}"
    return None


def left_out(n: int) -> None:
    """How many files a folder's own standing list kept from coming in: a
    count, never which, since who withdrew is theirs."""
    if n:
        print(f"left out  {n} file{'s' * (n != 1)} the folder's own standing list "
              "no longer lets leave it")  # fmt: skip


def held_back(box: Path, back: dict, mirror: Path, pile: Path) -> None:
    """Each narrator's folder held back, why, and the grant that lets it in."""
    by: dict[str, set] = {}
    for rel, why in back.items():
        top = "/".join(Path(rel).parts[: len(mirror.relative_to(pile).parts) + 1])
        by.setdefault(top, set()).add(why)
    for top, whys in sorted(by.items()):
        print(f"held back  {top}: {'; '.join(sorted(whys))}")
    if by:
        print(f"  a narrator's grant lets their folder in: consent_register.py grant "
              f"--box {box} --files FOLDER ..., sealed; then runtime.py refresh")  # fmt: skip
    if any(w.startswith("it names ") for w in back.values()):
        print("  a story naming someone waits on their say: their own grant "
              "(grant --as subject, named), their death (died), or the keeper's "
              "word it isn't about them (not-about), sealed")  # fmt: skip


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
    _, why = install(box, Path(o["--policy"]), o["--registrar"])
    if why:
        return refuse(why)
    script = addons.readers(held).get(name)
    if script is None:
        return refuse(
            f"{name} isn't a reader this install holds; addons.py list says what it may add"
        )
    narrated = label == NARRATORS
    if narrated and "consent-register" not in held:
        return refuse("narrators' words come in only by their grants, and this "
                      "install doesn't hold consent-register")  # fmt: skip

    mirror = Path(cfg["pile"]).resolve() / BROUGHT / f"{name}-{label}"
    for f in froms:
        if any(inside(f, p) for p in read_places(cfg)):
            return refuse(f"{f} is in what the box reads already")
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
    # one bring at a time into a box: each reads what the others recorded,
    # adds its own, and writes it whole, so none is lost
    with box_lock(box):
        return bring_in(box, cfg, held, script, name, label, froms, opts, this, mirror)


def bring_in(box, cfg, held, script, name, label, froms, opts, this, mirror) -> int:
    narrated = label == NARRATORS
    rows = brought(box)
    if mirror.exists() and this not in rows:
        return refuse(f"{mirror} is there already, from another bringing")
    fresh = this not in rows  # then the mirror is this run's own: nothing was there

    # narrators' words are read beside the box first, and only what their
    # grants let out goes where the box reads
    stage = beside(box) / "narrators-stage" / f"{name}-{label}"
    to = stage if narrated else mirror
    shutil.rmtree(stage, ignore_errors=True)
    read, left = froms, 0
    if narrated:
        got = standing(froms, beside(box) / "narrators-standing" / f"{name}-{label}")
        if isinstance(got, str):
            return refuse(got)
        read, left = got
    recorded = False
    try:
        to.mkdir(parents=True, exist_ok=True)
        codes, said, how = mirror_with(held, name, script, read, opts, to)
        shutil.rmtree(beside(box) / "narrators-standing", ignore_errors=True)
        bad = [c for c in codes if c not in (ALIVE, ESCALATE)]
        if bad:
            if (
                fresh or narrated
            ):  # only this run's own output is in it: none is left to block the next
                shutil.rmtree(to, ignore_errors=True)
            return refuse(f"{name} {'refused' if REFUSED in codes else 'failed'}: "
                          f"{'; '.join(said) or 'exit ' + str(bad[0])}")  # fmt: skip
        back: dict = {}
        if narrated:
            got = let_in(box, held, stage, mirror)
            shutil.rmtree(stage.parent, ignore_errors=True)
            if isinstance(got, str):
                shutil.rmtree(mirror, ignore_errors=True)
                return refuse(f"consent-register: {got}")
            back = got[0]
        if fresh:
            write_atomic(beside(box) / "brought-in.json",
                         json.dumps(rows + [this], indent=1) + "\n")  # fmt: skip
            recorded = True
        if ALIVE not in codes:
            print(f"{name} found nothing to read in {', '.join(f.name for f in froms)}")
            return ESCALATE
        print(f"brought in {len(froms)} folder{'s' * (len(froms) > 1)} with {name}"
              f"{' ' + how if how else ''}, to {mirror}")  # fmt: skip
        if narrated:
            left_out(left)
            held_back(box, back, mirror, Path(cfg["pile"]).resolve())
        print(f"index: {keep_index(box)}")
        return ESCALATE if back else ALIVE
    except OSError as e:
        if not recorded:  # nothing recorded, so nothing left: the same bring runs again
            if fresh:
                shutil.rmtree(mirror, ignore_errors=True)
            shutil.rmtree(stage.parent, ignore_errors=True)
        shutil.rmtree(beside(box) / "narrators-standing", ignore_errors=True)
        kept = ("; the bringing is recorded, bring again to finish it" if recorded
                else "; nothing was kept, run the same bring again")  # fmt: skip
        return refuse(f"couldn't finish bringing in: {say_why(e)}"
                      f" ({getattr(e, 'filename', None) or 'writing'}){kept}")  # fmt: skip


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
    mirror = pol["house"].get("mirror")
    archive = Path(o["--archive"]).resolve() if o.get("--archive") else None
    if archive is None and mirror:
        return refuse(f"{pol['org']}'s policy mirrors its archive into every install: "
                      "name it with --archive")  # fmt: skip
    if archive is not None:
        if not mirror:
            return refuse(f"{pol['org']}'s policy has no mirror: --archive has "
                          "nothing to run")  # fmt: skip
        lacks = [n for n in mirror["needs"] if not (archive / n).exists()]
        if not archive.is_dir() or lacks:
            return refuse(f"{archive} isn't {pol['org']}'s archive: "
                          f"no {(lacks or ['folder'])[0]} in it")  # fmt: skip
        if inside(pile, archive) or inside(box, archive):
            return refuse(f"{pile} is inside the archive; the archive is only read")
        if (pile / mirror["into"]).exists():
            return refuse(f"{pile / mirror['into']} is there already; a pile takes "
                          "the archive once")  # fmt: skip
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
    said = mirror_archive(mirror, archive, pile / mirror["into"]) if archive else None
    argv = ["init", "--box", box, "--pile", pile, "--key", key]
    for f in o["--from"]:
        argv += ["--from", f]
    if words is not None:
        argv += ["--words", words]
    got = None if said else run(KERNEL, *argv)
    if said or got.returncode != ALIVE:  # nothing of this run is left behind
        if archive is not None:
            shutil.rmtree(pile / mirror["into"], ignore_errors=True)
        if made_words is not None:
            made_words.unlink(missing_ok=True)
        if made_pile and not any(pile.iterdir()):
            pile.rmdir()
        if box.is_dir() and not (box / "record.jsonl").exists():
            shutil.rmtree(box, ignore_errors=True)
        return refuse(said or f"the kernel refused the box: {got.stderr.strip()}")
    install(box, Path(o["--policy"]), o["--registrar"])
    if archive is not None:
        remember(box, archive=str(archive))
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
    names = keep_names(box)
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
    if names:
        print(f"  the registry: {names}")
    if mine:
        print(f"  your share identity is {ident}: keep it. Give your registrar this "
              f"key to register, by your name:\n    {mine}")  # fmt: skip
    print("\nNext:")
    me = Path(sys.argv[0]).name if sys.argv and sys.argv[0] else "runtime.py"
    for n in readers:
        print(f"  python {me} bring --box {box} --reader {n} --as NAME --from FOLDER")
        print(f"      {n}: {held[n].line}")
    print(f"  python {me} ask --box {box} your question")
    for n in ("secrets-audit", "pii-audit"):  # before anything leaves
        if n in held:
            print(f"  python {me} run --box {box} {n}")
            print(f"      {n}: {held[n].line}")
    runs = sorted(n for n, c in held.items() if c.role in ("page", "tools"))
    if runs:
        print(f"  python {me} run --box {box} NAME   # one of: {', '.join(runs)}")
    print(
        f"  python {me} receive --box {box} --package FILE   # an answer someone sent"
    )
    print(
        f"  python addons.py list --box {box} --policy {o['--policy']} --registrar ..."
    )
    if "tip-pin" in held:
        print("  tip-pin: write where your record ends somewhere this machine's "
              "willow can't reach (its card says how)")  # fmt: skip
    return ALIVE


# ── refresh ──────────────────────────────────────────────────────────────────
def files_of(d: Path) -> dict[str, bytes]:
    return {p.relative_to(d).as_posix(): p.read_bytes()
            for p in d.rglob("*") if p.is_file()}  # fmt: skip


def do_refresh(box: Path) -> int:
    """The archive mirrored in again where start put it, swapped in whole
    only when every step held; and each narrators' bringing let in again by
    the grants as they stand now."""
    import addons

    held, why = checked(box)
    if why:
        return refuse(why)
    names = keep_names(box)
    if names:
        print(f"the registry, for the Provider: {names}")
    inst, _ = install(box)
    pol, _ = addons.read_policy(Path(inst["policy"]), inst["registrar"])
    mirror = pol["house"].get("mirror")
    narrated = [r for r in brought(box) if r.get("as") == NARRATORS]
    if (not mirror or "archive" not in inst) and not narrated:
        return refuse("this install mirrors no archive: start took none")
    codes = []
    if mirror and "archive" in inst:
        codes.append(refresh_archive(box, pol, inst, mirror))
    for row in narrated:
        codes.append(refresh_narrators(box, held, row))
    if REFUSED in codes:
        return REFUSED
    return ALIVE if ALIVE in codes else ESCALATE


def refresh_narrators(box: Path, held: dict, row: dict) -> int:
    """One narrators' bringing read again and let in by the grants as they
    stand: a withdrawal, an ended grant, or a death sealed reaches the box.
    0 when the mirror moved, 42 when it is as it was, 2 refused."""
    import addons

    name, label = row["reader"], row["as"]
    script = addons.readers(held).get(name)
    if script is None or "consent-register" not in held:
        return refuse(f"{name}-{label}: its reader or consent-register isn't held now")
    froms = [Path(f) for f in row["from"]]
    if not all(f.is_dir() for f in froms):
        return refuse(f"{name}-{label}: a folder it came from is gone; the mirror "
                      "is as it was")  # fmt: skip
    mirror = Path(config(box)["pile"]).resolve() / BROUGHT / f"{name}-{label}"
    stage = beside(box) / "narrators-stage" / f"{name}-{label}"
    shutil.rmtree(stage, ignore_errors=True)
    stage.mkdir(parents=True)
    got = standing(froms, beside(box) / "narrators-standing" / f"{name}-{label}")
    if isinstance(got, str):
        shutil.rmtree(stage.parent, ignore_errors=True)
        shutil.rmtree(mirror, ignore_errors=True)  # never served on a list unread
        keep_held_from(box, mirror.relative_to(Path(config(box)["pile"]).resolve())
                       .as_posix(), {})  # fmt: skip
        return refuse(f"{got}; nothing of the narrators is served")
    read, left = got
    codes, said, _ = mirror_with(
        held, name, script, read, row.get("options", []), stage
    )
    shutil.rmtree(beside(box) / "narrators-standing", ignore_errors=True)
    if REFUSED in codes:
        shutil.rmtree(stage.parent, ignore_errors=True)
        return refuse(f"{name} refused: {'; '.join(said)}; the mirror is as it was")
    got = let_in(box, held, stage, mirror)
    shutil.rmtree(stage.parent, ignore_errors=True)
    if isinstance(got, str):
        shutil.rmtree(mirror, ignore_errors=True)  # never served on a grant unread
        keep_held_from(box, mirror.relative_to(Path(config(box)["pile"]).resolve())
                       .as_posix(), {})  # fmt: skip
        return refuse(f"consent-register: {got}; nothing of the narrators is served")
    back, moved = got
    n = sum(1 for _ in mirror.rglob("*") if _.is_file())
    print(f"narrators ({name}-{label}) let in again: {n} files in, {len(back)} held back"
          f"{'' if moved else ', as before'}")  # fmt: skip
    left_out(left)
    held_back(box, back, mirror, Path(config(box)["pile"]).resolve())
    if moved:
        print(f"  index: {keep_index(box)}")
    return ALIVE if moved else ESCALATE


def refresh_archive(box: Path, pol: dict, inst: dict, mirror: dict) -> int:
    """The house's archive mirrored in again, swapped in whole only when
    every step held."""
    archive, cfg = Path(inst["archive"]), config(box) or {}
    lacks = [n for n in mirror["needs"] if not (archive / n).exists()]
    if not archive.is_dir() or lacks:
        return refuse(f"{archive} isn't {pol['org']}'s archive now: "
                      f"no {(lacks or ['folder'])[0]} in it")  # fmt: skip
    into = Path(cfg.get("pile", "")).resolve() / mirror["into"]
    if "pile" not in cfg or not into.is_dir():
        return refuse(f"{into} isn't there: start puts the archive's mirror in it")
    new, old = beside(box) / "mirror-new", beside(box) / "mirror-old"
    for d in (new, old):  # what a refresh cut short left behind
        shutil.rmtree(d, ignore_errors=True)
    said = mirror_archive(mirror, archive, new)
    if said:
        shutil.rmtree(new, ignore_errors=True)
        return refuse(f"{said}; the mirror is as it was")
    now = files_of(new) if new.is_dir() else {}
    if not now:  # every step found nothing: an archive emptied, or not there
        shutil.rmtree(new, ignore_errors=True)
        return refuse("the mirror's steps found nothing in the archive; the "
                      "mirror is as it was")  # fmt: skip
    was = files_of(into)
    if was == now:
        shutil.rmtree(new)
        print(f"{pol['org']}'s archive: nothing moved since the last mirror")
        return ESCALATE
    shutil.move(str(into), str(old))
    try:
        shutil.move(str(new), str(into))
    except OSError as e:
        shutil.rmtree(into, ignore_errors=True)
        shutil.move(str(old), str(into))
        return refuse(f"the new mirror couldn't go in ({e}); the mirror is as it was")
    shutil.rmtree(old)
    seen = [f for f in {*was, *now} if not any(x.startswith(".") for x in f.split("/"))]
    fresh = sum(1 for f in seen if f not in was)  # a reader's own .places and
    moved = sum(1 for f in seen if f in was and f in now and was[f] != now[f])
    gone = sum(1 for f in seen if f not in now)  # such aren't counted, only compared
    print(f"{pol['org']}'s archive mirrored again into {into}: "
          f"{fresh} new, {moved} changed, {gone} gone")  # fmt: skip
    print(f"  index: {keep_index(box)}")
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
    # held to the most of it this install has seen, so one cut short is caught
    who = run(HERE / "registry.py", "who", "--reg", inst["registry"],
              "--registrar", inst["registrar"], "--package", pkg,
              "--seen", beside(box) / "registry-seen.json",
              "--names", beside(box) / "registry-names.json")  # fmt: skip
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


INDEXED_BITE = WILLOW / "adapters" / "stdlib" / "indexed-bite" / "indexed_bite.py"


def install(box: Path, policy: Path | None = None, registrar: str | None = None):
    """The install this box is: {policy, registrar}, kept beside the box.
    Given both, it is written, the first time; the registrar never changes
    after (a new one is a new install), the policy may, signed by it."""
    f = beside(box) / "install.json"

    def read():
        try:
            return json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None

    was = read()
    if policy is None:
        return was, None
    with box_lock(box):  # read again under the lock: another may have written
        was = read()
        if was and was.get("registrar") != registrar:
            return (
                None,
                "this box's install has another registrar; a new one is a new install",
            )
        now = {**(was or {}), "policy": str(policy.resolve()), "registrar": registrar}
        if now != was:
            write_atomic(f, json.dumps(now, indent=1) + "\n")
    return now, None


def remember(box: Path, **fields) -> None:
    """Add to what the install keeps (its share identity, its registry)."""
    f = beside(box) / "install.json"
    with box_lock(box):
        was = json.loads(f.read_text(encoding="utf-8"))
        write_atomic(f, json.dumps({**was, **fields}, indent=1) + "\n")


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
    got = run(script, *args, cwd=None)  # its paths are the person's
    out, err = got.stdout, got.stderr
    if "privacy" in held:
        privacy = load(held["privacy"].folder / "privacy.py", "willow_privacy")
        found: dict = {}
        out, err = privacy.scrub(out, found), privacy.scrub(err, found)
        if found:
            err += "withheld by privacy: " + ", ".join(
                f"{n} {k}" for k, n in sorted(found.items())) + "\n"  # fmt: skip
    sys.stdout.write(out)
    sys.stderr.write(err)
    return got.returncode


def lacking(box: Path, question: str, doc: dict) -> dict:
    """Beside each passage served, the question's content words it doesn't
    hold, by the kernel's own matching (`held_by`, with the words list the
    bite was asked with). What is served, and its order, are the kernel's;
    this only says what each passage is missing, so one that holds half the
    words, and not the one that matters, shows as that."""
    sys.path.insert(0, str(WILLOW))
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


def read(box: Path, question: str) -> dict:
    """What `ask` prints, as a dict: the bite, `lacks` and privacy's scrub;
    a refusal as {"state": "refused", "why": ..., "code": ...}. bench.py
    times this, and interview's near() reads by it."""
    held, why = checked(box)
    if why:
        return {"state": "refused", "why": f"refused: {why}\n", "code": REFUSED}
    # Willow's indexed-bite: the kernel's bite from the kept index, brought
    # current first (--keep), or the kernel reading the folder when it can't
    ib = load(INDEXED_BITE, "willow_indexed_bite")
    at = index_of(box)
    code, out, err = ib.bite(box, question, at, keep=True)
    if at.is_dir():
        os.chmod(at, 0o700)
    try:
        doc = json.loads(out)
    except ValueError:  # a refusal: the kernel's words, untouched
        return {"state": "refused", "why": err, "said": out, "code": code}
    doc = withheld(lacking(box, question, doc), held)
    doc["code"] = code
    return doc


def do_ask(box: Path, question: str) -> int:
    doc = read(box, question)
    code = doc.pop("code")
    if doc["state"] == "refused":
        print(doc.get("said", ""), end="")
        print(doc["why"], end="", file=sys.stderr)
        return code
    print(json.dumps(doc, ensure_ascii=False))
    return code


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
    with box_lock(box):  # others' entries, read again, are not lost
        try:
            kept = json.loads(kept_at.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            kept = {}
        kept = kept if isinstance(kept, dict) else {}
        kept[str(f)] = {"details": details(st), "sha256": h.hexdigest(), "at": at}
        try:
            write_atomic(kept_at, json.dumps(kept, indent=1) + "\n")
        except OSError:
            pass  # only a cache: the hash is right, and is read again next time
    return h.hexdigest()


def voice_of(box: Path, held: dict, card: Path) -> tuple[Path | None, str]:
    """The compiled prompt of a persona card, kept beside the box, with its
    hash on the record by persona-card: compiled again only when the card
    changed. (None, why) when there is no voice to give."""
    if "persona-card" not in held:
        return None, "persona-card isn't in this install: no voice"
    script = held["persona-card"].folder / "persona_card.py"
    if run(script, "check", "--box", box, "--from", card).returncode == ALIVE:
        kept = beside(box) / f"{card.stem}.prompt"
        if kept.is_file():
            return kept, ""
    got = run(script, "--box", box, "--from", card)
    if got.returncode != ALIVE or "\n" not in got.stdout:
        return None, (got.stderr or got.stdout).strip()
    kept = beside(box) / f"{card.stem}.prompt"
    kept.write_text(got.stdout.split("\n", 1)[1], encoding="utf-8")
    return kept, ""


def tier(name: str, got: subprocess.CompletedProcess) -> int:
    """Say what a tier said; its exit code."""
    print(f"## {name}")
    sys.stdout.write(got.stdout)
    sys.stderr.write(got.stderr)
    return got.returncode


def prepared(o: dict):
    """What suggest and interview ask with, or why not: (box, held, voice,
    weights), each checked as osier's runtime checks it; an int refuses."""
    import addons

    box = Path(o["--box"]).resolve()
    if "--policy" in o:
        pol, why = addons.read_policy(Path(o["--policy"]), o["--registrar"])
        if why:
            print(f"the policy doesn't check: {why}")
            return ESCALATE
        held, why = addons.holding(box, pol)
    else:
        held, why = checked(box)
        pol = None
        if not why:
            inst, _ = install(box)
            pol, why = addons.read_policy(Path(inst["policy"]), inst["registrar"])
    if why:
        return refuse(why)
    card = (
        Path(o["--voice"]).resolve()
        if o.get("--voice")
        else house_file(box, pol, "voice")
    )
    if card is not None and not card.is_file():
        return refuse(f"{card} is not a file")
    cloud = o.get("--cloud")
    if cloud and "openai-compatible" not in held:
        return refuse("the cloud isn't in this install: it comes in only by the "
                      "registrar's --let, and your own seal (addons.py add "
                      "openai-compatible)")  # fmt: skip
    weights = Path(o["--weights"]).resolve() if o.get("--weights") else None
    if weights is not None:
        if not weights.is_file():
            return refuse(f"{weights} is not a file")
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
    voice, why = voice_of(box, held, card) if card else (None, "the policy gives none")
    if why:
        print(f"(no voice: {why})")
    return box, held, voice, weights


def do_suggest(o: dict) -> int:
    got = prepared(o)
    if isinstance(got, int):
        return got
    box, held, voice, weights = got
    cloud = o.get("--cloud")
    system = ["--system", voice] if voice else []
    q = o["question"]
    # a grant may keep a narrator's words from every model, or from the
    # cloud: a tier that would be given them isn't asked, and says why
    mine = keeps_from(box, q, "assistants")
    if mine:
        print(f"## every model\nnot asked: {mine}")
        return ESCALATE
    if weights is not None:
        script = held["in-process"].folder / "in_process.py"
        code = tier("in this process",
                    run(script, "ask", "--box", box, "--model", weights, *system, q))  # fmt: skip
        if code != ESCALATE:
            return code
    if "local-model" in held:
        script = held["local-model"].folder / "local_model.py"
        local = ["--url", o["--local"]] if o.get("--local") else []
        code = tier("a model server on this machine",
                    run(script, "ask", "--box", box, *local, *system, q))  # fmt: skip
        if code != ESCALATE:
            return code
    else:
        print("## a model server on this machine\nlocal-model isn't in this install")
    if not cloud:
        print("## the cloud\nnot asked: name it for this question with "
              "--cloud URL --model NAME")  # fmt: skip
        return ESCALATE
    off = keeps_from(box, q, "cloud")
    if off:
        print(f"## the cloud\nnot asked: {off}")
        return ESCALATE
    script = held["openai-compatible"].folder / "openai_compatible.py"
    return tier("the cloud", run(script, "ask", "--box", box, "--url", cloud,
                                 "--model", o["--model"], *system, q))  # fmt: skip


# ── interview ────────────────────────────────────────────────────────────────
LIST = "questions.txt"  # the narrator's list, in their folder
WAITING = ".waiting.json"  # the interviewer's question, waiting on the person
#: what the interviewer is told about the job, after its card, when the
#: policy's house says nothing of its own
INTERVIEW = (
    "You are interviewing someone for their own oral history. Ask one short "
    "follow-up question about what they just said, in your own voice: one "
    "line, ending with a question mark. Ask only about what they said or what "
    "the archive's lines below hold; never tell them a fact, and say nothing "
    "but the question."
)
PASSAGES = 3  # the archive's lines the interviewer is shown, at most
LONGEST = 200  # characters in a question the interviewer drafts, at most


def policy_of(box: Path) -> dict:
    """The install's policy, which checked() has already held to its registrar."""
    inst, _ = install(box)
    return json.loads(Path(inst["policy"]).read_text(encoding="utf-8"))


def who_asks(voice: Path | None) -> str:
    """The interviewer's name, from its card's file: riggs.prompt is Riggs."""
    return voice.stem.replace("-", " ").title() if voice else "The interviewer"


def memoir_of(held: dict):
    return load(held["memoir"].folder / "memoir.py", "willow_memoir")


def sealed_list(box: Path, held: dict, given: str) -> str | None:
    """The text of `given` when it is the question list interview-prep holds
    sealed last for its narrator in this box, byte for byte; else None."""
    if "interview-prep" not in held:
        return None
    at = Path(given).resolve()
    root = (box / "written" / "interview-prep").resolve()
    if at.name != LIST or at.parent.parent != root:
        return None
    import kernel

    prep = load(held["interview-prep"].folder / "interview_prep.py", "willow_prep")
    rows, breaks = kernel.read(box / "record.jsonl")
    ok = None if breaks else prep.approved(box, rows, at.parent.name)
    try:
        text = at.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    return text if ok is not None and ok["text"] == text else None


def added(mine: str, new: str) -> list[str]:
    """The lines of `new` to add to the list `mine`: each question it doesn't
    ask yet, with the `then:` lines that follow it; never a pace, a note, or
    a question asked already."""

    def asks(text: str) -> set[str]:
        out = set()
        for ln in text.splitlines():
            s = ln.strip()
            if s and not s.startswith("#") and not s.lower().startswith("every:"):
                out.add(s[5:].strip() if s.lower().startswith("then:") else s)
        return out

    have, out, keep = asks(mine), [], False
    for ln in new.splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or s.lower().startswith("every:"):
            continue
        follows = s.lower().startswith("then:")
        q = s[5:].strip() if follows else s
        if not follows:
            keep = q not in have
        if keep and q not in have:
            out.append(s)
            have.add(q)
    return out


def their_list(
    folder: Path, given: str | None, house: Path | None, box: Path | None = None,
    held: dict | None = None,
) -> tuple[Path | None, str]:  # fmt: skip
    """The narrator's questions, in their folder: copied the first time from
    --questions or the policy's own; never written over by another list. A
    list the person sealed with interview-prep in this box is added to it
    instead: its questions not asked yet, at the end, and nothing else."""
    mine = folder / LIST
    if mine.is_file():
        if given and Path(given).resolve() != mine.resolve():
            text = sealed_list(box, held, given) if box and held else None
            if text is None:
                return (
                    None,
                    f"{mine} is this narrator's list already; it is never written over",
                )
            now = mine.read_text(encoding="utf-8")
            new = added(now, text)
            if new:
                head = f"# added from the list sealed in {Path(given).parent.name}"
                mine.write_text(now.rstrip("\n") + "\n\n" + head + "\n"
                                + "\n".join(new) + "\n", encoding="utf-8")  # fmt: skip
            print(f"(their questions: {len(new)} added from the sealed list)")
        return mine, ""
    src = Path(given) if given else house
    if src is None:
        return None, "the policy gives no questions: name a list with --questions"
    try:
        text = src.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        return None, f"the questions could not be read: {type(e).__name__}"
    mine.write_text(text, encoding="utf-8")
    print(f"(their questions: {mine}, from {src.name})")
    return mine, ""


def near(box: Path, said: str) -> list[dict]:
    """The archive's passages near what they said, a sentence at a time,
    through privacy as `ask` serves them: what the interviewer is shown."""
    out: list[dict] = []
    for sentence in re.split(r"[.!?\n]+", said):
        if len(out) == PASSAGES or not sentence.strip():
            continue
        doc = read(box, sentence)
        for s in doc.get("served", []):
            if s["where"] not in {x["where"] for x in out}:
                out.append(s)
                break
    return out


def drafted(reply: str) -> str:
    """The question in a reply: its first sentence ending in a question
    mark, or "" when it asks nothing (or rambles past LONGEST)."""
    for m in re.finditer(r"[^.!?\n]*\?", reply):
        q = m.group(0).strip().strip("\"'*-– ").strip()
        if q.endswith("?") and len(q) > 1:
            return q if len(q) <= LONGEST else ""
    return ""


def tiers(o: dict, held: dict, weights: Path | None):
    """Each model the interviewer may ask, in order: (name, ask(chat) -> reply), or
    (name, why not). This process first, then a server on this machine,
    then the cloud, only when the person names it for this answer."""
    if weights is not None:
        ip = load(held["in-process"].folder / "in_process.py", "willow_in_process")
        try:
            model = ip.load(weights)
            yield "in this process", lambda chat: ip.answer(model, chat)
        except ImportError:
            yield "in this process", "llama-cpp-python isn't installed here"
    if "local-model" in held:
        lm = load(held["local-model"].folder / "local_model.py", "willow_local_model")
        urls = [o["--local"]] if o.get("--local") else []
        for _, url in lm.known(urls):
            offered = lm.models(url)
            if offered:
                yield (f"a model server on this machine ({url}, {offered[0]})",
                       lambda chat, u=url, m=offered[0]: lm.oc.ask_model(u, m, chat))  # fmt: skip
                break
        else:
            yield "a model server on this machine", "no local model server is running"
    else:
        yield "a model server on this machine", "local-model isn't in this install"
    if o.get("--cloud"):
        oc = load(held["openai-compatible"].folder / "openai_compatible.py",
                  "willow_openai_compatible")  # fmt: skip
        yield (f"the cloud ({o['--cloud']}, {o['--model']})",
               lambda chat: oc.ask_model(o["--cloud"], o["--model"], chat))  # fmt: skip
    else:
        yield "the cloud", ("not asked: name it for this answer with --cloud URL "
                            "--model NAME (your words go with it)")  # fmt: skip


MODELS = ".models.json"  # what the narrator said a model may do, in their folder
MAY = {
    "none": "no model drafts a follow-up to what they say",
    "local": "a model on this machine may draft a follow-up; none off it",
    "any": "a model on this machine or one named in the cloud may draft a follow-up",
}


def say_models(folder: Path, may: str) -> int:
    """The narrator's own say, kept in their folder, whether a model may
    hear their answers to draft a follow-up: none, local or any."""
    if may not in MAY:
        return refuse("--may is none, local or any")
    (folder / MODELS).write_text(json.dumps(
        {"may": may, "said": time.strftime("%Y-%m-%d")}) + "\n", encoding="utf-8")  # fmt: skip
    print(f"kept: {MAY[may]}")
    return ALIVE


def models_may(box: Path, folder: Path) -> tuple[str, str]:
    """How far a model may hear this narrator: (none|local|any, why it
    stops there). Their own say in their folder, held to the stricter of it
    and any grant over what was brought in from it (held-from.json); no say
    is none."""
    try:
        said = json.loads((folder / MODELS).read_text(encoding="utf-8"))["may"]
    except (OSError, ValueError, KeyError, TypeError):
        said = None
    if said not in MAY:
        return "none", (
            "they haven't said whether a model may hear their answers: "
            f"runtime.py interview models --box {shlex.quote(str(box))} "
            f"--to {shlex.quote(str(folder))} --may none|local|any"
        )
    kept, under = held_from(box), mirrors_of(box, folder)
    if kept is None and under:
        return "none", "what their grant keeps from models can't be read"
    reach = {w for r, w in (kept or {}).items() if any(r.startswith(u) for u in under)}
    if "assistants" in reach:
        return "none", "their grant keeps their words from every model and assistant"
    if said == "any" and "cloud" in reach:
        return "local", "their grant keeps their words from a model off this machine"
    why = {"none": "they said no model may hear their answers",
           "local": "they said no model off this machine may hear their answers",
           "any": ""}[said]  # fmt: skip
    return said, why


def mirrors_of(box: Path, folder: Path) -> list[str]:
    """Where in the box a narrators' bringing from FOLDER put it."""
    return [
        f"brought-in/{r.get('reader')}-{NARRATORS}/{folder.name}/"
        for r in brought(box)
        if r.get("as") == NARRATORS and str(folder) in r.get("from", [])
    ]


def kept_out(shown: list[dict], kept: dict | None, to: str) -> list[dict]:
    """The passages a model at TO may be shown: none a grant keeps from it,
    and no narrator's at all when what grants keep can't be read."""

    def held(s: dict) -> bool:
        p = str(s.get("where", "")).rsplit(":", 1)[0]
        if kept is None:
            return p.startswith("brought-in/") and f"-{NARRATORS}/" in p
        return kept.get(p) in ("assistants", to)

    return [s for s in shown if not held(s)]


def follow_up(o: dict, box: Path, held: dict, voice, weights, asked: str,
              said: str, folder: Path, job: str) -> int:  # fmt: skip
    """One follow-up from the interviewer to what they said, kept in their
    folder to wait on the person: never put in their list but by `keep`. A
    model is asked only as far as the narrator said one may be (`interview
    models`), and their grant over what was brought in from their folder
    allows; it is shown no passage a grant keeps from it."""
    may, why = models_may(box, folder)
    if may == "none":
        print(f"## every model\nnot asked: {why}; memoir's own list goes on")
        return ESCALATE
    shown = near(box, said)
    kept = held_from(box)
    system = (Path(voice).read_text(encoding="utf-8") + "\n\n" if voice else "") + job
    for name, ask in tiers(o, held, weights):
        print(f"## {name}")
        if isinstance(ask, str):
            print(ask)
            continue
        to = "cloud" if name.startswith("the cloud") else "assistants"
        if to == "cloud" and may != "any":
            print(f"not asked: {why}")
            continue
        lines = [f"[{n}] {s['where']}: {' '.join(s['text'].split())[:300]}"
                 for n, s in enumerate(kept_out(shown, kept, to), 1)]  # fmt: skip
        user = (f"They were asked: {asked}\nThey said: {said}\n\n"
                + ("The archive holds, near what they said:\n" + "\n".join(lines)
                   if lines else "The archive holds nothing near what they said."))  # fmt: skip
        chat = [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ]
        try:
            reply = ask(chat)
        except (OSError, ValueError, KeyError, IndexError, TypeError) as e:
            print(f"didn't answer: {type(e).__name__}")
            continue
        q = drafted(reply or "")
        if not q:
            print(
                f"{who_asks(voice)} asked nothing this time; memoir's own list goes on"
            )
            return ESCALATE
        (folder / WAITING).write_text(json.dumps(
            {"follows": asked, "asks": q, "by": name, "who": who_asks(voice)}, ensure_ascii=False, indent=1
        ) + "\n", encoding="utf-8")  # fmt: skip
        b, f = shlex.quote(str(o["--box"])), shlex.quote(str(folder))
        print(f"{who_asks(voice)} would ask next: {q}")
        print(f"keep it: runtime.py interview keep --box {b} --to {f} "
              "[--text 'in your own words']")  # fmt: skip
        print(f"or let it go: runtime.py interview drop --box {b} --to {f}")
        return ALIVE
    return ESCALATE


def do_interview(act: str, o: dict) -> int:
    """memoir's interview of one narrator, in their folder, with the policy's
    voice: ask, answer (and it drafts one follow-up), skip, keep or drop it."""
    if act in ("answer",):
        got = prepared(o)
        if isinstance(got, int):
            return got
        box, held, voice, weights = got
    else:
        box = Path(o["--box"]).resolve()
        held, why = checked(box)
        if why:
            return refuse(why)
    if "memoir" not in held:
        return refuse("memoir isn't in this install")
    folder = Path(o["--to"]).resolve()
    if not folder.is_dir():
        return refuse(f"{folder} is not a folder")
    house = policy_of(box).get("house", {})
    mine, why = their_list(
        folder, o.get("--questions"), house_file(box, policy_of(box), "questions"),
        box, held,
    )  # fmt: skip
    if why:
        return refuse(why)
    script = held["memoir"].folder / "memoir.py"
    talk = ["--to", folder, "--questions", mine]
    if act == "ask":
        every = ["--every", o["--every"]] if "--every" in o else []
        return tier("memoir", run(script, "ask", *talk, "--box", box, *every))
    if act == "skip":
        return tier("memoir", run(script, "skip", *talk))
    if act == "models":
        return say_models(folder, o["--may"])
    memoir = memoir_of(held)
    qs, why = memoir.questions(mine.read_text(encoding="utf-8"))
    if why:
        return refuse(f"{mine.name}: {why}")
    if act == "answer":
        i = memoir.next_one(qs, memoir.kept(folder))
        code = tier("memoir", run(script, "answer", *talk, "--text", o["--text"]))
        if code != ALIVE:
            return code
        return follow_up(o, box, held, voice, weights, qs[i][0], o["--text"].strip(),
                         folder, house.get("interviewer", INTERVIEW))  # fmt: skip
    waiting = folder / WAITING
    if not waiting.is_file():
        return refuse("no question waits for this narrator")
    draft = json.loads(waiting.read_text(encoding="utf-8"))
    if act == "drop":
        waiting.unlink()
        print(f"let go: {draft['asks']}")
        return ALIVE
    q = " ".join((o.get("--text") or draft["asks"]).split())
    lines = mine.read_text(encoding="utf-8").splitlines()

    def asks(line: str) -> str:
        s = line.strip()
        if not s or s.startswith("#"):
            return ""
        return s[len(memoir.THEN) :].strip() if s.lower().startswith(memoir.THEN) else s

    at = next((n for n, ln in enumerate(lines) if asks(ln) == draft["follows"]), None)
    if at is None:
        return refuse(f"{mine.name} no longer holds: {draft['follows']}")
    asker = draft.get("who", "The interviewer")
    who = (
        f"{asker} asked it"
        if q == draft["asks"]
        else f"{asker} asked it; you put it in your words"
    )
    new = [*lines[: at + 1], f"# {who}, kept {time.strftime('%Y-%m-%d')}",
           f"{memoir.THEN} {q}", *lines[at + 1 :]]  # fmt: skip
    _, why = memoir.questions("\n".join(new))
    if why:
        return refuse(why)
    mine.write_text("\n".join(new) + "\n", encoding="utf-8")
    waiting.unlink()
    print(f"kept, to be asked next: {q}")
    return ALIVE


# ── backup ───────────────────────────────────────────────────────────────────
#: what the runtime keeps beside the box that a backup takes: never the
#: index (made again from the pile) and never a secret
KEPT = ("install.json", "brought-in.json", "weights.json")


def do_backup(box: Path, to: Path) -> int:
    """Willow's backup of the box, and a zip of what is kept beside it, each
    checked before it is kept (Model-Context-Provider's runtime.backup)."""
    held, why = checked(box)
    if why:
        return refuse(why)
    if not to.is_dir():
        return refuse(f"{to} is not a folder")
    inst, _ = install(box)
    if inst.get("id") and to.resolve() == Path(inst["id"]).parent:
        return refuse(
            f"{to} is where your share identity is; keep the backup elsewhere"
        )
    if "backup" not in held:
        return refuse("backup isn't in this install")
    got = run(held["backup"].folder / "backup.py", "--box", box, "--to", to.resolve())
    if got.returncode != ALIVE:
        return refuse((got.stderr or got.stdout).strip())
    made = re.search(r"willow-backup-\S+\.zip", got.stdout)
    zip_to = to / time.strftime("osier-runtime-%Y%m%d-%H%M%S.zip", time.gmtime())
    if zip_to.exists():
        return refuse(f"{zip_to} is there already; never written over")
    files = [beside(box) / n for n in KEPT if (beside(box) / n).is_file()]
    with zipfile.ZipFile(zip_to, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f.name)
    with zipfile.ZipFile(zip_to) as z:
        same = sorted(z.namelist()) == sorted(f.name for f in files) and all(
            z.read(f.name) == f.read_bytes() for f in files
        )
    if not same:
        zip_to.unlink()
        return refuse("the runtime's copy didn't check out; deleted")
    print(f"the box: {made.group(0) if made else got.stdout.strip()}")
    print(f"beside it: {zip_to.name} ({', '.join(f.name for f in files)})")
    print("neither holds your seal key or your share identity: keep those apart")
    cfg = config(box)
    folders = read_places(cfg) if cfg else []
    if folders:  # the files are the person's, where they live: say so
        print("nor your files, which stay where they are; back these up yourself:")
        for f in folders:
            print(f"  {f}")
    return ALIVE


# ── provider ─────────────────────────────────────────────────────────────────
def provider_root() -> Path:
    """Where Model-Context-Provider's git is: PROVIDER, else a sibling."""
    return Path(os.environ.get("PROVIDER", HERE.parent / "Model-Context-Provider"))


def provider_at_pin(root: Path) -> tuple[Path | None, str | None]:
    """(the provider at its pin, why not): a copy of the pinned commit, made
    once from the provider's git at ROOT and kept in it, as Willow's is, so
    the checkout itself may be on any branch."""
    try:
        commit = json.loads(PROVIDER_PIN.read_text(encoding="utf-8"))["commit"]
    except (OSError, ValueError, KeyError):
        return None, f"no provider pin at {PROVIDER_PIN}"
    if not (root / "runtime.py").is_file():
        return None, f"{root} isn't Model-Context-Provider: set PROVIDER to its git"
    at = willow_pin.pinned_copy(root, commit)
    if at is None or not (at / "set_up.py").is_file():
        return None, f"{root} has no provider at its pin, {commit[:12]}: fetch it there"
    return at, None


def do_provider(box: Path) -> int:
    held, why = checked(box)
    if why:
        return refuse(why)
    root, why = provider_at_pin(provider_root())
    if why:
        return refuse(why)
    names = keep_names(box)
    if names:  # the Provider names who sent a package by what this found
        print(f"the registry, for the Provider: {names}")
    env = {**os.environ, "WILLOW": str(willow_pin.source())}
    got = subprocess.run([sys.executable, str(root / "set_up.py"), "--box", str(box)],
                         capture_output=True, text=True, stdin=subprocess.DEVNULL,
                         cwd=root, env=env, check=False)  # fmt: skip
    sys.stdout.write(got.stdout)
    sys.stderr.write(got.stderr)
    print(f"\nYour seal page, started by you, never by an assistant:\n"
          f"    WILLOW={env['WILLOW']} {sys.executable} {root / 'seal_page.py'} --box {box}")  # fmt: skip
    return got.returncode


def main(argv: list[str]) -> int:
    verbs = ("start", "bring", "ask", "suggest", "interview", "receive", "run",
             "backup", "provider", "refresh")  # fmt: skip
    if not argv or argv[0] not in verbs:
        return refuse(f"usage: runtime.py {'|'.join(verbs)} ... (see the docstring)")
    off = willow_pin.problems(WILLOW)
    if off:
        return refuse(
            f"Willow isn't the pinned one ({off[0]}); python willow_pin.py check"
        )
    verb, rest = argv[0], argv[1:]
    if (
        "--box" in rest[:-1]
    ):  # every verb names its box; none runs from one in its files
        box = Path(rest[rest.index("--box") + 1])
        reads = None
        if verb == "start" and "--pile" in rest[:-1]:
            reads = [Path(rest[rest.index("--pile") + 1]).resolve()]
        stuck = in_reach(box, reads)
        if stuck:
            return refuse(stuck)
    if verb == "backup":
        if len(rest) != 4 or rest[0] != "--box" or rest[2] != "--to":
            return refuse("usage: runtime.py backup --box BOX --to FOLDER")
        return do_backup(Path(rest[1]).resolve(), Path(rest[3]))
    if verb == "refresh":
        if len(rest) != 2 or rest[0] != "--box":
            return refuse("usage: runtime.py refresh --box BOX")
        return do_refresh(Path(rest[1]).resolve())
    if verb == "provider":
        if len(rest) != 2 or rest[0] != "--box":
            return refuse("usage: runtime.py provider --box BOX")
        return do_provider(Path(rest[1]).resolve())
    if verb == "ask":
        if len(rest) < 3 or rest[0] != "--box":
            return refuse("usage: runtime.py ask --box BOX QUESTION...")
        return do_ask(Path(rest[1]).resolve(), " ".join(rest[2:]))
    if verb == "run":
        if len(rest) < 3 or rest[0] != "--box":
            return refuse("usage: runtime.py run --box BOX NAME [ARGS...]")
        return do_run(Path(rest[1]).resolve(), rest[2], rest[3:])
    if verb == "suggest":
        flags = {"--box", "--policy", "--registrar", "--weights", "--local",
                 "--cloud", "--model", "--voice"}  # fmt: skip
        o, i = {}, 0
        while i + 1 < len(rest) and rest[i] in flags and rest[i] not in o:
            o[rest[i]], i = rest[i + 1], i + 2
        if "--box" not in o or i >= len(rest):
            return refuse(f"suggest needs {'a question' if '--box' in o else '--box'}")
        if ("--policy" in o) != ("--registrar" in o):
            return refuse("suggest takes --policy and --registrar together, or neither")
        if ("--cloud" in o) != ("--model" in o):
            return refuse("--cloud names its --model, and --model its --cloud")
        o["question"] = " ".join(rest[i:])
        return do_suggest(o)
    if verb == "interview":
        acts = {"ask": {"--questions", "--every"}, "skip": {"--questions"},
                "answer": {"--text", "--questions", "--policy", "--registrar",
                           "--weights", "--local", "--cloud", "--model", "--voice"},
                "keep": {"--text"}, "drop": set(), "models": {"--may"}}  # fmt: skip
        act = rest[0] if rest else ""
        if act not in acts:
            return refuse(f"usage: runtime.py interview {'|'.join(acts)} --box BOX "
                          "--to FOLDER ... (see the docstring)")  # fmt: skip
        o, i = {}, 1
        while i < len(rest):
            if rest[i] not in acts[act] | {"--box", "--to"} or rest[i] in o:
                return refuse(f"interview {act} takes no {rest[i]}")
            if i + 1 >= len(rest):
                return refuse(f"{rest[i]} needs a value")
            o[rest[i]], i = rest[i + 1], i + 2
        need = {"--box", "--to"} | {"answer": {"--text"}, "models": {"--may"}}.get(
            act, set()
        )
        missing = sorted(need - set(o))
        if missing:
            return refuse(f"interview {act} needs {missing[0]}")
        if ("--policy" in o) != ("--registrar" in o):
            return refuse(
                "interview takes --policy and --registrar together, or neither"
            )
        if ("--cloud" in o) != ("--model" in o):
            return refuse("--cloud names its --model, and --model its --cloud")
        return do_interview(act, o)
    if verb == "receive":
        need, may = {"--box", "--package"}, {"--registry"}
    elif verb == "start":
        need = {"--box", "--policy", "--registrar", "--key"}
        may = {"--pile", "--from", "--words", "--registry", "--archive"}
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
