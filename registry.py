"""registry.py: who a share key belongs to, as a registrar says. Python 3.9+.

    python registry.py open   --to REG --id IDFILE --org NAME [--now TS]
    python registry.py add    --reg REG --id IDFILE --name NAME --key KEY [--replace] [--why TEXT]
                              [--outside WHAT] [--now TS]
    python registry.py revoke --reg REG --id IDFILE --name NAME --why TEXT [--now TS]
    python registry.py check  --reg REG --registrar KEY [--seen FILE] [--names FILE]
    python registry.py list   --reg REG --registrar KEY [--seen FILE] [--names FILE]
    python registry.py who    --reg REG --registrar KEY --package FILE [--seen FILE] [--names FILE]

Willow's `share` proves which key signed each layer of a package, and says
how often that key's packages held on your own chain. It can't say whose the
key is: "a key is first met somewhere". In an organisation someone already
vouches for who people are. This is that someone's list, kept so a reader
can check it without trusting the file: a registry.

**A registry** is a file of rows, one JSON object a line, each linked to the
one before by its SHA-256 and signed by the registrar's own `share` identity
(an IDFILE from `share.py id`; never anyone's seal key). The first row opens
it and names the registrar's key. After it:

- `add` binds a name to a key. A name already bound is never moved to
  another key without `--replace` (willow-gate's rule: a quiet swap is how
  an attacker installs their own), and the old key is then *replaced*, from
  that row on. A key bound to one name can't be bound to a second.
- a name is held to what a reader sees. `add`, `revoke` and `open --org`
  tidy what they are given (Unicode NFC, any run of spaces made one, the
  ends trimmed) and refuse one that is empty, holds a control, zero-width or
  other invisible character, or mixes scripts in one name (a Cyrillic "а"
  among Latin letters). `add` also refuses a name that *reads the same* as
  one the registry already holds in another spelling: the same once
  compatibility forms, case, spacing and invisible characters are folded
  ("ana", "Ana ", fullwidth "Ａna"), a revoked name's too, since a stranger's
  key must not take a left colleague's place in a reader's eye. The spelling
  the registry has is the one to use, and `--replace` moves that name and no
  other. What it can't see is a look-alike wholly in another script ("Ана"),
  which needs a confusables table, and two names differing only by an accent.
- `revoke` ends a name's key from that row on, with the reason: someone
  left, or a key was seen.
- `add --outside WHAT` binds a party outside the organisation, by what they
  are to it ("supplier", "auditor", "the bank"): most of what a business
  receives comes from outside, and "no one this registry names" says
  nothing of a supplier the registrar already knows. They are held to the
  same rules as a person, and `who` says it: `Birchwood, outside
  (supplier), the key registered at row 4`. Only such a row carries the
  field, so a registry with none is the same bytes as before it.

**The reader's one trust** is the registrar's key, met once (handed over
with a laptop, read off a card): `--registrar KEY`. `check` holds every row
to it: each signed by it, each linked to the last, and each obeying the two
rules above when the rows are read again in order. A file someone else
wrote, or one changed after, fails there.

**Rows already on disk** are held to the rules they were written under: a
registry that held before these name rules still `check`s. After its first
line, `check` says `note:` for each row whose name or organisation is
invisible, mixed-script or untidy, or reads the same as an earlier name, so
the registrar can see it and `revoke` it. The refusals apply to what is
written from now on.

**A registry cut short** would hide a revoke: every row still checks, and
the rows after are simply gone. So a reader keeps what they have seen:
with `--seen FILE`, the most rows this reader has held and the hash of the
last, written there each time the registry is longer. A registry with
fewer rows than that, or whose row at that place isn't the one seen (a
copy that went another way), doesn't hold. The file is the reader's, one
registrar's: kept beside the install by `runtime.py receive`.

**What the check found, for a reader that can't check:** with `--names
FILE`, each key the registry ever named (its name, its row, and whether and
why it was replaced or revoked), with the organisation, the registrar, how
many rows and the last row's hash, written there whole each time it is
asked. When the registry doesn't hold, the file says that and why, and
names no one. It holds public keys and names, nothing else: it is what the
Model Context Provider reads to say who sent a package (`runtime.py
provider` and `receive` keep it beside the install).

**`who`** reads a package (it must hold, by `share`'s own check: a broken
one's keys prove nothing) and says, for each layer, outside in, who signed
it, as the registry says:

    layer 0  Walt, the key registered at row 3
    layer 1  Ines, by her signed rotation from the key registered at row 2
    layer 2  not registered: 4d5d8190b177… is no one this registry names

A key is the registry's when it, or a key its signed rotations (carried in
the layer, checked by `share`) lead from, is bound there. A revoked or
replaced key is said with its row and reason, and beside it the time the
layer says it was signed, which is the sender's own clock and nothing more.

Exit codes, the kernel's: 0 done, or every layer is someone registered and
standing; 42 a layer is not registered, revoked or replaced, or the
registry doesn't check; 2 refused.

**Never:** reads a seal key or a box; signs anything but the registry's
rows; goes online; writes anything but REG (made new by `open`, added to by
`add` and `revoke`) and the reader's own `--seen` and `--names` files.
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import willow_pin  # noqa: E402

WILLOW = willow_pin.default_root()
sys.path.insert(0, str(WILLOW / "adapters" / "stdlib" / "share"))
import share  # noqa: E402  (it imports Willow's kernel and ed25519 itself)

ed25519 = share.ed25519
kernel = share.kernel

ALIVE, ESCALATE, REFUSED = 0, 42, 2
MARK = b"osier-registry/1\x1f"  # what a row's signature is over
KINDS = {"open", "add", "revoke"}
ROW = {"n", "kind", "org", "name", "key", "why", "replace", "ts", "prev", "by", "sig"}
OUTSIDE = "outside"  # an add only, and only when said: a party outside the organisation
FLAGS = {
    "open": ({"--to", "--id", "--org"}, {"--now"}),
    "add": ({"--reg", "--id", "--name", "--key"}, {"--replace", "--why", "--outside", "--now"}),
    "revoke": ({"--reg", "--id", "--name", "--why"}, {"--now"}),
    "check": ({"--reg", "--registrar"}, {"--seen", "--names"}),
    "list": ({"--reg", "--registrar"}, {"--seen", "--names"}),
    "who": ({"--reg", "--registrar", "--package"}, {"--seen", "--names"}),
}  # fmt: skip
SWITCHES = {"--replace"}


def tidy(s: str) -> str:
    """What a person typed, as one spelling: NFC, spaces made one, trimmed."""
    return " ".join(unicodedata.normalize("NFC", s).split())


def fold(s: str) -> str:
    """What a name reads as: compatibility forms, case and spacing folded,
    and what can't be seen dropped."""
    f = unicodedata.normalize("NFKC", s).casefold()
    f = "".join(c for c in unicodedata.normalize("NFKC", f)
                if not unicodedata.category(c).startswith("C"))  # fmt: skip
    return " ".join(f.split())


def script_of(ch: str) -> str:
    word = unicodedata.name(ch, "UNKNOWN").split(" ")[0]
    return "CJK" if word in {"CJK", "HIRAGANA", "KATAKANA"} else word


def name_problem(s: str) -> str | None:
    """Why S can't stand as a name or an organisation, or None."""
    for ch in s:
        if ch != " " and unicodedata.category(ch)[0] in "CZ":
            return f"holds a character a reader can't see (U+{ord(ch):04X})"
    if not s:
        return "is empty"
    if s != tidy(s):
        return "isn't tidy: spaces at its ends or doubled, or not in NFC"
    scripts = {script_of(c) for c in unicodedata.normalize("NFKC", s)
               if unicodedata.category(c)[0] == "L"}  # fmt: skip
    if len(scripts) > 1:
        return f"mixes scripts ({', '.join(sorted(scripts)).lower()}) in one name"
    return None


def refuse(why: str) -> int:
    print(f"refused: {why}", file=sys.stderr)
    return REFUSED


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def is_key(s: object) -> bool:
    return share.is_hex(s, 64)


def line_hash(row: dict) -> str:
    return hashlib.sha256(kernel.canon(row).encode()).hexdigest()


def signed_part(row: dict) -> bytes:
    return MARK + kernel.canon({k: v for k, v in row.items() if k != "sig"}).encode()


# ── reading ──────────────────────────────────────────────────────────────────
def read(reg: Path) -> tuple[list[dict], str | None]:
    try:
        text = reg.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        return [], f"could not read {reg}: {type(e).__name__}"
    rows = []
    for i, line in enumerate(text.splitlines()):
        try:
            row = json.loads(line)
        except ValueError:
            return [], f"line {i + 1} of {reg} is not a row"
        rows.append(row)
    if not rows:
        return [], f"{reg} has no rows"
    return rows, None


class State:
    """The registry read again in order: who each name is bound to, and what
    became of every key it ever named."""

    def __init__(self):
        self.org = ""
        self.registrar = ""
        self.live: dict[str, tuple[str, int]] = {}  # name -> (key, row)
        self.keys: dict[str, dict] = {}  # key -> {name, row, ended, how, why}
        self.spelt: dict[str, tuple[str, int]] = {}  # reads as -> (first spelling, row)
        self.names: set[str] = set()  # every spelling a row has
        self.notes: list[str] = []  # what an older row holds that a new one couldn't

    def look(self, n: int, what: str, name: str) -> None:
        """Note, without refusing, what the name rules would refuse in a row."""
        bad = name_problem(name)
        if bad:
            self.notes.append(f"row {n}: the {what} {name!r} {bad}")
        if what == "name":
            was = self.spelt.setdefault(fold(name), (name, n))
            if was[0] != name and name not in self.names:
                self.notes.append(f"row {n}: the name {name!r} reads the same as "
                                  f"{was[0]!r} at row {was[1]}")  # fmt: skip
            self.names.add(name)

    def apply(self, row: dict) -> str | None:
        """Why this row breaks the rules, read after the rows before it."""
        n, kind, name, key = row["n"], row["kind"], row["name"], row["key"]
        if kind == "open":
            if n != 0:
                return f"row {n}: only the first row opens"
            self.org, self.registrar = row["org"], row["by"]
            self.look(n, "organisation", row["org"])
            return None
        if n == 0:
            return "row 0 must open the registry"
        if kind == "add":
            if not name or not is_key(key):
                return f"row {n}: an add names a person and a key"
            if key in self.keys:
                return f"row {n}: {share.short(key)} was named at row {self.keys[key]['row']}"
            if name in self.live:
                if not row["replace"]:
                    return (
                        f"row {n}: {name} is bound already, and it doesn't say replace"
                    )
                old, _ = self.live[name]
                self.keys[old].update(ended=n, how="replaced", why=row["why"])
            elif row["replace"]:
                return f"row {n}: replace, but {name} is bound to nothing"
            self.look(n, "name", name)
            if OUTSIDE in row:
                bad = name_problem(row[OUTSIDE])
                if bad:
                    return f"row {n}: what {name} is to the organisation {bad}"
            self.live[name] = (key, n)
            self.keys[key] = {
                "name": name,
                "row": n,
                "ended": None,
                "how": "",
                "why": "",
            }
            if OUTSIDE in row:
                self.keys[key][OUTSIDE] = row[OUTSIDE]
            return None
        if kind == "revoke":
            if name not in self.live:
                return f"row {n}: revokes {name}, who is bound to nothing"
            if not row["why"]:
                return f"row {n}: a revoke says why"
            old, _ = self.live.pop(name)
            self.keys[old].update(ended=n, how="revoked", why=row["why"])
            return None
        return f"row {n}: no kind {kind!r}"


def problems(rows: list[dict], registrar: str) -> tuple[State, list[str]]:
    """(the state, why the registry doesn't hold under REGISTRAR's key)."""
    state, out, prev = State(), [], ""
    for i, row in enumerate(rows):
        if (
            not isinstance(row, dict)
            or row.keys() not in (ROW, ROW | {OUTSIDE})
            or row.get("kind") not in KINDS
            or (OUTSIDE in row and row["kind"] != "add")
        ):
            return state, out + [f"row {i} is not a registry row"]
        if row["n"] != i:
            out.append(f"row {i} says it is row {row['n']}")
        if row["prev"] != prev:
            out.append(f"row {i} doesn't follow the row before it")
        if row["by"] != registrar:
            out.append(
                f"row {i} is by {share.short(str(row['by']))}, not the registrar"
            )
        elif not share.is_hex(row["sig"], 128) or not ed25519.check(
            bytes.fromhex(registrar), signed_part(row), bytes.fromhex(row["sig"])
        ):
            out.append(f"row {i} isn't signed by the registrar")
        broke = state.apply(row)
        if broke:
            out.append(broke)
        prev = line_hash(row)
    return state, out


# ── writing ──────────────────────────────────────────────────────────────────
def signer(idfile: Path) -> tuple[bytes | None, str | None]:
    seed, why = share.read_id(idfile, None)
    return seed, why


def append(reg: Path, seed: bytes, rows: list[dict], **fields) -> dict:
    row = {"n": len(rows), "org": "", "name": "", "key": "", "why": "",
           "replace": False, "prev": line_hash(rows[-1]) if rows else "",
           "by": ed25519.public(seed).hex(), **fields}  # fmt: skip
    row["sig"] = ed25519.sign(seed, signed_part(row)).hex()
    with reg.open("a", encoding="utf-8") as f:
        f.write(kernel.canon(row) + "\n")
    return row


def mine(reg: Path, seed: bytes) -> tuple[list[dict], State | None, str | None]:
    """The rows, checked under the key that is about to write."""
    rows, why = read(reg)
    if why:
        return [], None, why
    state, bad = problems(rows, ed25519.public(seed).hex())
    if bad:
        return [], None, f"{reg} doesn't hold under this identity: {bad[0]}"
    return rows, state, None


def spelling(
    state: State | None, raw: str, what: str = "name"
) -> tuple[str, str | None]:
    """(the name as it will be written, why it can't be). A spelling a row
    already has stands as it is, so an older row can still be moved or
    revoked; any other is tidied, held to the name rules, and refused if it
    only reads the same as a name the registry holds."""
    if state is not None and raw in state.names:
        return raw, None
    name = tidy(raw)
    bad = name_problem(name)
    if bad:
        return raw, f"the {what} {raw!r} {bad}"
    if state is not None and name not in state.names:
        was = state.spelt.get(fold(name))
        if was:
            return raw, (f"the {what} {name!r} reads the same as {was[0]!r}, "
                         f"at row {was[1]}; use that spelling")  # fmt: skip
    return name, None


def do_open(o: dict) -> int:
    org, why = spelling(None, o["--org"], "organisation")
    if why:
        return refuse(why)
    o = {**o, "--org": org}
    to = Path(o["--to"])
    if to.exists() or not to.parent.is_dir():
        return refuse(f"{to} must be new, in a folder that exists")
    seed, why = signer(Path(o["--id"]))
    if why:
        return refuse(why)
    fd = os.open(str(to), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    os.close(fd)
    row = append(to, seed, [], kind="open", org=o["--org"], ts=o.get("--now") or now())
    print(f"opened {o['--org']}'s registry at {to}; registrar {row['by']}")
    return ALIVE


def do_add(o: dict) -> int:
    reg = Path(o["--reg"])
    seed, why = signer(Path(o["--id"]))
    if why:
        return refuse(why)
    rows, state, why = mine(reg, seed)
    if why:
        return refuse(why)
    name, why = spelling(state, o["--name"])
    if why:
        return refuse(why)
    outside = {}
    if "--outside" in o:
        outside = {OUTSIDE: tidy(o["--outside"])}
        bad = name_problem(outside[OUTSIDE])
        if bad:
            return refuse(f"--outside {o['--outside']!r} {bad}")
    trial = {"n": len(rows), "kind": "add", "name": name, "key": o["--key"],
             "why": o.get("--why", ""), "replace": "--replace" in o, **outside}  # fmt: skip
    broke = state.apply(trial)
    if broke:
        return refuse(broke)
    append(reg, seed, rows, kind="add", name=name, key=o["--key"],
           why=o.get("--why", ""), replace="--replace" in o, ts=o.get("--now") or now(),
           **outside)  # fmt: skip
    said = f", outside ({outside[OUTSIDE]})" if outside else ""
    print(f"row {len(rows)}: {name}{said} is {o['--key']}")
    return ALIVE


def do_revoke(o: dict) -> int:
    reg = Path(o["--reg"])
    seed, why = signer(Path(o["--id"]))
    if why:
        return refuse(why)
    rows, state, why = mine(reg, seed)
    if why:
        return refuse(why)
    name, why = spelling(state, o["--name"])
    if why:
        return refuse(why)
    trial = {"n": len(rows), "kind": "revoke", "name": name, "key": "",
             "why": o["--why"], "replace": False}  # fmt: skip
    broke = state.apply(trial)
    if broke:
        return refuse(broke)
    append(reg, seed, rows, kind="revoke", name=name, why=o["--why"],
           ts=o.get("--now") or now())  # fmt: skip
    print(f"row {len(rows)}: {name} revoked: {o['--why']}")
    return ALIVE


# ── what a reader has seen ───────────────────────────────────────────────────
def seen_of(seen: Path, registrar: str) -> tuple[dict | None, str | None]:
    """(what this reader last held of the registrar's registry, or None for
    nothing yet; why it can't be read)."""
    try:
        was = json.loads(seen.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None, None
    except (OSError, ValueError, UnicodeDecodeError) as e:
        return None, f"{seen} can't be read: {type(e).__name__}"
    if not isinstance(was, dict) or not isinstance(was.get("rows"), int) \
            or was["rows"] < 1 or not share.is_hex(was.get("tip"), 64):  # fmt: skip
        return None, f"{seen} isn't what a reader keeps"
    if was.get("registrar") != registrar:
        return None, f"{seen} is kept for another registrar"
    return was, None


def short_of(rows: list[dict], was: dict | None) -> str | None:
    """Why REG is not the registry this reader saw, or None: it may be
    longer, never shorter, and never another from where they parted."""
    if was is None:
        return None
    if len(rows) < was["rows"]:
        return (f"cut short: {len(rows)} rows, where {was['rows']} were seen; "
                f"a row cut off the end can hide a revoke")  # fmt: skip
    if line_hash(rows[was["rows"] - 1]) != was["tip"]:
        return (
            f"row {was['rows'] - 1} isn't the one seen there: this is another registry"
        )
    return None


def keep_seen(seen: Path, registrar: str, rows: list[dict], was: dict | None) -> None:
    """The reader's tip moved on to these rows, whole or not at all."""
    if was is not None and was["rows"] >= len(rows):
        return
    now = {"registrar": registrar, "rows": len(rows), "tip": line_hash(rows[-1])}
    part = seen.with_name(seen.name + ".part")
    part.write_text(json.dumps(now) + "\n", encoding="utf-8")
    os.replace(part, seen)


def keep_names(
    names: Path, registrar: str, rows: list[dict], state: State | None, bad: str | None
) -> None:
    """What this check found, whole or not at all: every key the registry
    named, or, when it doesn't hold, that and why, and no one."""
    now: dict = {"registrar": registrar, "rows": len(rows)}
    if bad is not None or state is None:
        now.update(holds=False, why=bad or "it doesn't hold", keys={})
    else:
        now.update(holds=True, org=state.org, tip=line_hash(rows[-1]),
                   keys={k: dict(v) for k, v in state.keys.items()})  # fmt: skip
    part = names.with_name(names.name + ".part")
    part.write_text(json.dumps(now, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(part, names)


# ── asking ───────────────────────────────────────────────────────────────────
def checked(o: dict) -> tuple[list[dict], State | None, int | None]:
    if not is_key(o["--registrar"]):
        return [], None, refuse("--registrar is a public key, 64 hex")
    seen = Path(o["--seen"]) if o.get("--seen") else None
    names = Path(o["--names"]) if o.get("--names") else None
    was = None
    if seen is not None:
        was, why = seen_of(seen, o["--registrar"])
        if why:
            if names is not None:
                keep_names(names, o["--registrar"], [], None, why)
            return [], None, refuse(why)
    rows, why = read(Path(o["--reg"]))
    if why:
        if names is not None:
            keep_names(names, o["--registrar"], [], None, why)
        return [], None, refuse(why)
    state, bad = problems(rows, o["--registrar"])
    cut = short_of(rows, was) if not bad else None
    if bad or cut:
        for b in bad or [cut]:
            print(f"doesn't hold: {b}")
        if names is not None:
            keep_names(names, o["--registrar"], rows, None, (bad or [cut])[0])
        return rows, None, ESCALATE
    if seen is not None:
        keep_seen(seen, o["--registrar"], rows, was)
    if names is not None:
        keep_names(names, o["--registrar"], rows, state, None)
    return rows, state, None


def do_check(o: dict) -> int:
    rows, state, code = checked(o)
    if code is not None:
        return code
    print(
        f"holds: {state.org}'s registry, {len(rows)} rows, {len(state.live)} standing"
    )
    for note in state.notes:
        print(f"note: {note}")
    return ALIVE


def do_list(o: dict) -> int:
    rows, state, code = checked(o)
    if code is not None:
        return code
    for key, k in state.keys.items():
        said = (
            f"{k['how']} at row {k['ended']}: {k['why']}" if k["ended"] else "standing"
        )
        out = f" (outside: {k[OUTSIDE]})" if OUTSIDE in k else ""
        print(f"{k['name']:12} {share.short(key)}  row {k['row']}, {said}{out}")
    return ALIVE


def named(state: State, layer: dict) -> tuple[str, bool]:
    """(who signed this layer, as the registry says; whether that stands)."""
    key = layer["from"]
    line = [t["old"] for t in layer["rotations"]] + [key]
    found = [(i, state.keys[k]) for i, k in enumerate(line) if k in state.keys]
    if not found:
        return (
            f"not registered: {share.short(key)} is no one this registry names",
            False,
        )
    names = {k["name"] for _, k in found}
    if len(names) > 1:
        return (f"two people: its rotations run through keys registered to "
                f"{' and '.join(sorted(names))}"), False  # fmt: skip
    i, k = found[-1]
    who = k["name"] + (f", outside ({k[OUTSIDE]})" if OUTSIDE in k else "")
    if line[i] == key:
        said = f"{who}, the key registered at row {k['row']}"
    else:
        said = f"{who}, by a signed rotation from the key registered at row {k['row']}"
    if k["ended"] is not None:
        said += (f"; but {k['how']} at row {k['ended']} ({k['why']}); "
                 f"the layer says it was signed {layer['ts']}, by its sender's own clock")  # fmt: skip
        return said, False
    return said, True


def do_who(o: dict) -> int:
    _, state, code = checked(o)
    if code is not None:
        return code
    pkg, why = share.read_package(Path(o["--package"]))
    if why:
        return refuse(why)
    bad = share.problems(pkg)
    if bad:
        print(
            f"broken: {bad[0]}; a package that doesn't hold proves nothing of who sent it"
        )
        return ESCALATE
    good = True
    for i, layer in enumerate(share.layers(pkg)):
        said, stands = named(state, layer)
        good = good and stands
        print(f"layer {i}  {said}")
    return ALIVE if good else ESCALATE


# ── the command line ─────────────────────────────────────────────────────────
def parse(argv: list[str]) -> tuple[str, dict, str | None]:
    if not argv or argv[0] not in FLAGS:
        return (
            "",
            {},
            "usage: registry.py open|add|revoke|check|list|who ... (see the docstring)",
        )
    verb, rest, opts = argv[0], argv[1:], {}
    need, may = FLAGS[verb]
    i = 0
    while i < len(rest):
        flag = rest[i]
        if flag not in need | may:
            return verb, {}, f"{verb} takes no {flag}"
        if flag in SWITCHES:
            opts[flag] = True
            i += 1
            continue
        if i + 1 >= len(rest):
            return verb, {}, f"{flag} needs a value"
        opts[flag] = rest[i + 1]
        i += 2
    missing = sorted(need - opts.keys())
    if missing:
        return verb, {}, f"{verb} needs {missing[0]}"
    return verb, opts, None


def main(argv: list[str]) -> int:
    verb, opts, why = parse(argv)
    if why:
        return refuse(why)
    off = willow_pin.problems(WILLOW)
    if off:
        return refuse(
            f"Willow isn't the pinned one ({off[0]}); python willow_pin.py check"
        )
    return {"open": do_open, "add": do_add, "revoke": do_revoke, "check": do_check,
            "list": do_list, "who": do_who}[verb](opts)  # fmt: skip


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
