"""The runtime's fast path: a reader the install holds brings files in, and
a question is the kernel's own bite, answered from the kept index."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import addons  # noqa: E402

KERNEL = addons.WILLOW / "kernel.py"
SHARE = addons.WILLOW / "adapters" / "stdlib" / "share" / "share.py"
TS = "2026-12-01T10:00:00Z"


def run(*argv) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *map(str, argv)], capture_output=True,
                          text=True, stdin=subprocess.DEVNULL)  # fmt: skip


@pytest.fixture
def org(tmp_path):
    """A policy allowing notes and mail, a box, notes added by its seal."""
    key = run(SHARE, "id", "--to", tmp_path / "it").stdout.split()[0]
    pol = tmp_path / "policy.json"
    run(HERE / "addons.py", "policy", "--to", pol, "--id", tmp_path / "it",
        "--org", "Test", "--allow", "notes,mail", "--now", TS)  # fmt: skip
    for d, f, text in (("files", "a.md", "# start\n"),
                       ("vault-a", "call.md", "# Call\n\nThe Harlow supplier ships the copper fittings in March.\n"),
                       ("vault-b", "budget.md", "# Budget\n\nThe Harlow fittings budget is four thousand.\n")):  # fmt: skip
        (tmp_path / d).mkdir()
        (tmp_path / d / f).write_text(text)
    box = tmp_path / "box"
    run(
        KERNEL,
        "init",
        "--box",
        box,
        "--pile",
        tmp_path / "files",
        "--key",
        tmp_path / "key",
    )
    run(
        HERE / "addons.py",
        "add",
        "notes",
        "--box",
        box,
        "--policy",
        pol,
        "--registrar",
        key,
    )
    subj = next(w for w in run(KERNEL, "out", "--box", box).stdout.split()
                if w.startswith("proposal:"))  # fmt: skip
    assert run(KERNEL, "seal", "--box", box, subj).returncode == 0
    return {"tmp": tmp_path, "box": box, "pol": pol, "key": key}


def bring(org, reader, label, *froms):
    argv = ["bring", "--box", org["box"], "--policy", org["pol"], "--registrar", org["key"],
            "--reader", reader, "--as", label]  # fmt: skip
    for f in froms:
        argv += ["--from", org["tmp"] / f]
    return run(HERE / "runtime.py", *argv)


def test_brought_in_through_parallel_read_and_asked_as_the_kernel_answers(org):
    got = bring(org, "notes", "vaults", "vault-a", "vault-b")
    assert got.returncode == 0 and "through parallel-read" in got.stdout, got.stderr
    assert "rebuilt" in got.stdout
    q = "when does the Harlow supplier ship the copper fittings"
    fast = run(HERE / "runtime.py", "ask", "--box", org["box"], q)
    slow = run(KERNEL, "bite", "--box", org["box"], q)
    assert fast.returncode == slow.returncode == 0
    f, s = json.loads(fast.stdout), json.loads(slow.stdout)
    assert [x["id"] for x in f["served"]] == [x["id"] for x in s["served"]]
    assert f["served"][0]["where"].startswith("brought-in/notes-vaults/vault-a/")
    assert run(KERNEL, "verify", "--box", org["box"]).returncode == 0
    rows = [
        json.loads(r) for r in (org["box"] / "record.jsonl").read_text().splitlines()
    ]
    a, b = rows[-2], rows[-1]  # the runtime's bite row, then the kernel's
    assert a["kind"] == b["kind"] == "bite" and a["served"] == b["served"]
    assert set(a) == set(b)
    # an edit is seen by the next question: the index is kept current first
    (org["tmp"] / "files" / "a.md").write_text(
        "# start\n\nThe copper fittings ship from Harlow by the supplier late.\n"
    )
    again = json.loads(run(HERE / "runtime.py", "ask", "--box", org["box"], q).stdout)
    assert any(x["where"].startswith("a.md") for x in again["served"])


def test_the_same_bringing_again_is_a_re_mirror_and_another_is_refused(org):
    assert bring(org, "notes", "vaults", "vault-a", "vault-b").returncode == 0
    got = bring(org, "notes", "vaults", "vault-a", "vault-b")
    assert got.returncode == 0 and "current" in got.stdout
    got = bring(org, "notes", "vaults", "vault-a")
    assert got.returncode == 2 and "from another bringing" in got.stderr


def test_only_a_reader_the_install_holds_is_run(org):
    got = bring(org, "mail", "x", "vault-a")  # allowed, but not added
    assert got.returncode == 2 and "isn't a reader this install holds" in got.stderr
    assert not (org["tmp"] / "files" / "brought-in").exists()


def test_a_folder_the_box_reads_already_is_refused(org):
    got = bring(org, "notes", "self", "files")
    assert got.returncode == 2 and "in what the box reads already" in got.stderr
