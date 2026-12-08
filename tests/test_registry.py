"""The registry's rules, each held by a run of its command line, and the
scene played whole."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import registry  # noqa: E402

SHARE = registry.WILLOW / "adapters" / "stdlib" / "share" / "share.py"
TS = "2026-03-12T09:00:00Z"


def run(*argv) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *map(str, argv)], capture_output=True,
                          text=True, stdin=subprocess.DEVNULL)  # fmt: skip


def ident(path: Path) -> str:
    return run(SHARE, "id", "--to", path).stdout.split()[0]


def opened(tmp: Path) -> tuple[Path, Path, str]:
    idf, reg = tmp / "it", tmp / "reg.jsonl"
    key = ident(idf)
    assert run(HERE / "registry.py", "open", "--to", reg, "--id", idf,
               "--org", "Test", "--now", TS).returncode == 0  # fmt: skip
    return reg, idf, key


def add(reg, idf, name, key, *more) -> subprocess.CompletedProcess:
    return run(HERE / "registry.py", "add", "--reg", reg, "--id", idf, "--name", name,
               "--key", key, "--now", TS, *more)  # fmt: skip


def check(reg, key) -> subprocess.CompletedProcess:
    return run(HERE / "registry.py", "check", "--reg", reg, "--registrar", key)


def test_a_name_never_moves_without_replace(tmp_path):
    reg, idf, key = opened(tmp_path)
    a, b = ident(tmp_path / "a"), ident(tmp_path / "b")
    assert add(reg, idf, "Ana", a).returncode == 0
    got = add(reg, idf, "Ana", b)
    assert got.returncode == 2 and "doesn't say replace" in got.stderr
    assert add(reg, idf, "Ana", b, "--replace", "--why", "new laptop").returncode == 0
    listed = run(HERE / "registry.py", "list", "--reg", reg, "--registrar", key).stdout
    assert "replaced at row 2: new laptop" in listed and "standing" in listed


def test_a_key_is_one_persons(tmp_path):
    reg, idf, _ = opened(tmp_path)
    a = ident(tmp_path / "a")
    assert add(reg, idf, "Ana", a).returncode == 0
    got = add(reg, idf, "Bo", a)
    assert got.returncode == 2 and "was named at row 1" in got.stderr


def test_only_the_registrar_writes(tmp_path):
    reg, _, _ = opened(tmp_path)
    other = tmp_path / "other"
    ident(other)
    got = add(reg, other, "Ana", "a" * 64)
    assert got.returncode == 2 and "doesn't hold under this identity" in got.stderr


def test_an_edited_row_or_a_dropped_one_fails_the_check(tmp_path):
    reg, idf, key = opened(tmp_path)
    for name in ("Ana", "Bo"):
        assert add(reg, idf, name, ident(tmp_path / name)).returncode == 0
    rows = reg.read_text().splitlines()
    row = json.loads(rows[1])
    row["name"] = "Mallory"
    edited = tmp_path / "edited.jsonl"
    edited.write_text("\n".join([rows[0], json.dumps(row), rows[2]]) + "\n")
    got = check(edited, key)
    assert got.returncode == 42 and "row 1 isn't signed by the registrar" in got.stdout
    dropped = tmp_path / "dropped.jsonl"
    dropped.write_text("\n".join([rows[0], rows[2]]) + "\n")
    got = check(dropped, key)
    assert got.returncode == 42 and "row 1 says it is row 2" in got.stdout
    assert check(reg, key).returncode == 0


def test_held_to_the_wrong_registrar_nothing_holds(tmp_path):
    reg, _, _ = opened(tmp_path)
    got = check(reg, ident(tmp_path / "someone"))
    assert got.returncode == 42 and "not the registrar" in got.stdout


def test_the_scene_plays_as_told(tmp_path):
    got = run(HERE / "scene.py", "--to", tmp_path / "scene")
    assert got.returncode == 0, got.stdout + got.stderr


def test_a_reader_who_kept_what_they_saw_catches_a_registry_cut_short(tmp_path):
    reg, idf, key = opened(tmp_path)
    seen = tmp_path / "seen.json"
    a = ident(tmp_path / "a")
    assert add(reg, idf, "Ana", a).returncode == 0
    held = reg.read_text()
    assert run(HERE / "registry.py", "revoke", "--reg", reg, "--id", idf, "--name", "Ana",
               "--why", "left", "--now", TS).returncode == 0  # fmt: skip
    looked = run(
        HERE / "registry.py", "check", "--reg", reg, "--registrar", key, "--seen", seen
    )
    assert looked.returncode == 0 and json.loads(seen.read_text())["rows"] == 3
    reg.write_text(held)  # the revoke cut off the end: every row left still checks
    assert check(reg, key).returncode == 0
    got = run(
        HERE / "registry.py", "check", "--reg", reg, "--registrar", key, "--seen", seen
    )
    assert got.returncode == 42 and "cut short: 2 rows, where 3 were seen" in got.stdout
    assert (
        json.loads(seen.read_text())["rows"] == 3
    )  # what was seen is never moved back


def test_a_registry_that_went_another_way_is_not_the_one_seen(tmp_path):
    reg, idf, key = opened(tmp_path)
    seen = tmp_path / "seen.json"
    first = reg.read_text()
    assert add(reg, idf, "Ana", ident(tmp_path / "a")).returncode == 0
    assert run(HERE / "registry.py", "check", "--reg", reg, "--registrar", key,
               "--seen", seen).returncode == 0  # fmt: skip
    reg.write_text(first)
    assert (
        add(reg, idf, "Bo", ident(tmp_path / "b")).returncode == 0
    )  # same length, other row
    got = run(
        HERE / "registry.py", "check", "--reg", reg, "--registrar", key, "--seen", seen
    )
    assert got.returncode == 42 and "isn't the one seen there" in got.stdout


def test_what_was_seen_is_one_registrars(tmp_path):
    reg, _, key = opened(tmp_path)
    seen = tmp_path / "seen.json"
    other = ident(tmp_path / "other")
    seen.write_text(json.dumps({"registrar": other, "rows": 1, "tip": "0" * 64}))
    got = run(
        HERE / "registry.py", "check", "--reg", reg, "--registrar", key, "--seen", seen
    )
    assert got.returncode == 2 and "another registrar" in got.stderr


def test_what_a_check_found_is_kept_for_a_reader_that_cannot_check(tmp_path):
    reg, idf, key = opened(tmp_path)
    a, b = ident(tmp_path / "a"), ident(tmp_path / "b")
    assert add(reg, idf, "Ana", a).returncode == 0
    assert add(reg, idf, "Bo", b).returncode == 0
    assert run(HERE / "registry.py", "revoke", "--reg", reg, "--id", idf, "--name", "Bo",
               "--why", "left", "--now", TS).returncode == 0  # fmt: skip
    names = tmp_path / "names.json"
    got = run(HERE / "registry.py", "check", "--reg", reg, "--registrar", key,
              "--names", names)  # fmt: skip
    assert got.returncode == 0, got.stderr
    kept = json.loads(names.read_text())
    assert (kept["holds"], kept["org"], kept["registrar"], kept["rows"]) == (
        True, "Test", key, 4)  # fmt: skip
    assert kept["tip"] == registry.line_hash(registry.read(reg)[0][-1])
    assert kept["keys"][a] == {
        "name": "Ana",
        "row": 1,
        "ended": None,
        "how": "",
        "why": "",
    }
    assert kept["keys"][b]["how"] == "revoked" and kept["keys"][b]["why"] == "left"
    assert key not in kept["keys"]  # the registrar's own key is no one's name
    # a registry that doesn't hold names no one, and says why
    reg.write_text(reg.read_text().replace('"Ana"', '"Eve"'))
    got = run(HERE / "registry.py", "check", "--reg", reg, "--registrar", key,
              "--names", names)  # fmt: skip
    assert got.returncode == 42
    kept = json.loads(names.read_text())
    assert kept["holds"] is False and kept["keys"] == {} and kept["why"]


def test_a_reader_whose_seen_file_is_spoiled_is_named_no_one(tmp_path):
    reg, idf, key = opened(tmp_path)
    assert add(reg, idf, "Ana", ident(tmp_path / "a")).returncode == 0
    names, seen = tmp_path / "names.json", tmp_path / "seen.json"
    seen.write_text("not json")
    got = run(HERE / "registry.py", "list", "--reg", reg, "--registrar", key,
              "--seen", seen, "--names", names)  # fmt: skip
    assert got.returncode == 2
    kept = json.loads(names.read_text())
    assert kept["holds"] is False and kept["keys"] == {} and "seen" in kept["why"]


def test_a_name_that_reads_the_same_is_never_bound_to_another_key(tmp_path):
    """After Ana is revoked, no look-alike takes her place; the exact name is
    still the registrar's to bind again."""
    reg, idf, key = opened(tmp_path)
    assert add(reg, idf, "Ana", ident(tmp_path / "a")).returncode == 0
    b = ident(tmp_path / "b")
    for name in ["ana", "ANA", "Ａna", "Ana​", "Аna", "Anа"]:
        for more in ([], ["--replace", "--why", "x"]):
            got = add(reg, idf, name, b, *more)
            assert got.returncode == 2, (name, got.stdout)
    revoked = run(HERE / "registry.py", "revoke", "--reg", reg, "--id", idf,
                  "--name", "Ana", "--why", "left", "--now", TS)  # fmt: skip
    assert revoked.returncode == 0
    for name in ["ana", "Аna", "Ana​", "Ａna"]:
        got = add(reg, idf, name, b)
        assert got.returncode == 2, name
    assert len(reg.read_text().splitlines()) == 3  # nothing was written
    assert check(reg, key).returncode == 0


def test_a_name_is_tidied_and_must_be_seen(tmp_path):
    reg, idf, key = opened(tmp_path)
    assert add(reg, idf, "  Ana   Lee ", ident(tmp_path / "a")).returncode == 0
    listed = run(HERE / "registry.py", "list", "--reg", reg, "--registrar", key)
    assert "Ana Lee " in listed.stdout and "  Ana" not in listed.stdout
    b = ident(tmp_path / "b")
    for bad in ["", "   ", "​", "Bo​", "Bа", "Bo‮", "бo"[:0]]:
        got = add(reg, idf, bad, b)
        assert got.returncode == 2 and "refused:" in got.stderr, repr(bad)
    # one script is fine, and so are a hyphen, an apostrophe and Japanese
    for i, ok in enumerate(["Mary-Jane O'Neil", "Ана", "田中さん"]):
        assert add(reg, idf, ok, ident(tmp_path / f"k{i}")).returncode == 0, ok


def test_revoke_finds_a_name_typed_with_stray_spaces(tmp_path):
    reg, idf, key = opened(tmp_path)
    assert add(reg, idf, "Ana", ident(tmp_path / "a")).returncode == 0
    got = run(HERE / "registry.py", "revoke", "--reg", reg, "--id", idf,
              "--name", " Ana ", "--why", "left", "--now", TS)  # fmt: skip
    assert (
        got.returncode == 0
        and json.loads(reg.read_text().splitlines()[-1])["name"] == "Ana"
    )
    got = run(HERE / "registry.py", "revoke", "--reg", reg, "--id", idf,
              "--name", "ana", "--why", "again", "--now", TS)  # fmt: skip
    assert got.returncode == 2 and "reads the same as 'Ana'" in got.stderr


def test_an_organisation_is_seen_too(tmp_path):
    idf = tmp_path / "it"
    ident(idf)
    for org in ["", "   ", "Org​", "Oрg"]:
        got = run(HERE / "registry.py", "open", "--to", tmp_path / "r.jsonl",
                  "--id", idf, "--org", org, "--now", TS)  # fmt: skip
        assert got.returncode == 2, repr(org)
        assert not (tmp_path / "r.jsonl").exists()


def test_a_registry_from_before_these_rules_still_holds(tmp_path):
    """Rows already written, with look-alikes in them, still check; the
    registrar is told, and the old spelling can still be revoked."""
    reg, idf, key = opened(tmp_path)
    seed, _ = registry.signer(idf)
    rows, _ = registry.read(reg)
    for i, name in enumerate(["Ana", "ana", "Ana​", ""]):
        rows.append(registry.append(reg, seed, rows, kind="add", name=name or "x",
                                    key=ident(tmp_path / f"k{i}"), ts=TS))  # fmt: skip
    got = check(reg, key)
    assert got.returncode == 0 and got.stdout.startswith("holds:")
    assert (
        got.stdout.count("note:") == 3
        and "reads the same as 'Ana' at row 1" in got.stdout
    )
    old = run(HERE / "registry.py", "revoke", "--reg", reg, "--id", idf,
              "--name", "Ana​", "--why", "left", "--now", TS)  # fmt: skip
    assert old.returncode == 0 and check(reg, key).returncode == 0


def test_a_party_outside_is_named_as_outside(tmp_path):
    reg, idf, key = opened(tmp_path)
    supplier = ident(tmp_path / "birchwood")
    got = add(reg, idf, "Birchwood", supplier, "--outside", "supplier")
    assert got.returncode == 0 and "Birchwood, outside (supplier)" in got.stdout
    assert add(reg, idf, "Ana", ident(tmp_path / "a")).returncode == 0
    assert check(reg, key).returncode == 0
    listed = run(HERE / "registry.py", "list", "--reg", reg, "--registrar", key).stdout
    assert "(outside: supplier)" in listed
    rows, _ = registry.read(reg)
    state, bad = registry.problems(rows, key)
    assert not bad
    said, stands = registry.named(state, {"from": supplier, "rotations": [], "ts": TS})
    assert (
        stands and said == "Birchwood, outside (supplier), the key registered at row 1"
    )
    said, _ = registry.named(state, {"from": rows[2]["key"], "rotations": [], "ts": TS})
    assert said == "Ana, the key registered at row 2"
    names = tmp_path / "names.json"
    run(
        HERE / "registry.py",
        "check",
        "--reg",
        reg,
        "--registrar",
        key,
        "--names",
        names,
    )
    assert json.loads(names.read_text())["keys"][supplier]["outside"] == "supplier"


def test_outside_is_only_an_adds_and_held_to_the_name_rules(tmp_path):
    reg, idf, key = opened(tmp_path)
    b = ident(tmp_path / "b")
    got = add(reg, idf, "Birchwood", b, "--outside", "sup​plier")
    assert got.returncode == 2 and "can't see" in got.stderr
    got = add(reg, idf, "Birchwood", b, "--outside", "  ")
    assert got.returncode == 2 and "is empty" in got.stderr
    assert not reg.read_text().strip().count("\n")  # nothing written past the open
    assert add(reg, idf, "Ana", ident(tmp_path / "a")).returncode == 0
    rows = [json.loads(line) for line in reg.read_text().splitlines()]
    assert "outside" not in rows[1]  # a row without it is the bytes it always was
    rows[0]["outside"] = "supplier"  # on an open: no registry row
    bad = tmp_path / "bad.jsonl"
    bad.write_text("".join(json.dumps(r) + "\n" for r in rows))
    got = check(bad, key)
    assert got.returncode == 42 and "row 0 is not a registry row" in got.stdout
