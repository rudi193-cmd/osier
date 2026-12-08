"""The house: what a base file says of an organisation's own, signed into
its policy, and what the runtime does with it: the archive mirrored in at
start, the voice suggest and interview speak in, the interviewer's job and
the question list. With backup and the provider by its pin."""

from __future__ import annotations

import json
import os
import socket
import subprocess
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import addons  # noqa: E402
from conftest import HOUSE, make_house, run  # noqa: E402

KERNEL = addons.WILLOW / "kernel.py"
Q = "what broke on the Harmon Ridge Walk"
SAID = ("My first was the Harmon Ridge Walk. "
        "The ferry broke down on the way, and Ada carried my pack.")  # fmt: skip


def rt(*argv, env=None, cwd=None) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(HERE / "runtime.py"), *map(str, argv)],
                          capture_output=True, text=True, env=env, cwd=cwd,
                          stdin=subprocess.DEVNULL)  # fmt: skip


def closed_port() -> str:
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return f"http://127.0.0.1:{port}/v1"


def add(walker, name, pol=None):
    """The walker adds an allowed add-on, by their own seal (a test key)."""
    got = run(HERE / "addons.py", "add", name, "--box", walker["box"], "--policy",
              pol or walker["pol"], "--registrar", walker["key"])  # fmt: skip
    assert got.returncode == 42, got.stderr
    subj = next(w for w in run(KERNEL, "out", "--box", walker["box"]).stdout.split()
                if w.startswith("proposal:"))  # fmt: skip
    assert run(KERNEL, "seal", "--box", walker["box"], subj).returncode == 0


def policy(tmp, base, *more):
    return run(HERE / "addons.py", "policy", "--to", tmp / "p.json", "--id",
               tmp / "keeper", "--org", "Club", "--base", base, *more)  # fmt: skip


# ── the policy ───────────────────────────────────────────────────────────────
def test_the_house_is_signed_into_the_policy_with_its_files_text(walker):
    pol = json.loads(walker["pol"].read_text())
    house = pol["house"]
    assert house["mirror"]["into"] == "club" and house["mirror"]["needs"] == ["data"]
    assert (
        house["voice"]["name"] == "wren.md" and "You are Wren" in house["voice"]["text"]
    )
    assert house["questions"]["text"].startswith("# The Larkfield Ramblers")
    assert house["interviewer"].startswith("You are interviewing a walker")
    pol["house"]["interviewer"] = "Tell them what happened."
    edited = walker["tmp"] / "edited.json"
    edited.write_text(json.dumps(pol))
    got = rt("start", "--box", walker["tmp"] / "b", "--key", walker["tmp"] / "k",
             "--policy", edited, "--registrar", walker["key"])  # fmt: skip
    assert got.returncode == 42 and "isn't signed by the registrar" in got.stdout


def test_a_policy_without_a_house_has_an_empty_one(tmp_path):
    run(conftest_share(), "id", "--to", tmp_path / "keeper")
    got = policy(tmp_path, HERE / "base.json")
    assert got.returncode == 0, got.stderr
    assert json.loads((tmp_path / "p.json").read_text())["house"] == {}


def conftest_share() -> Path:
    return addons.WILLOW / "adapters" / "stdlib" / "share" / "share.py"


def test_a_house_is_refused_for_what_it_may_not_say(tmp_path):
    run(conftest_share(), "id", "--to", tmp_path / "keeper")
    mirror = HOUSE["house"]["mirror"]
    for change, why in (
        ({"extra": 1}, "house says only"),
        ({"voice": "nowhere.md"}, "FileNotFoundError"),
        ({"interviewer": ""}, "a line of words"),
        ({"mirror": {**mirror, "into": "../up"}}, "one plain folder name"),
        ({"mirror": {**mirror, "needs": ["/etc"]}}, "files inside the archive"),
        ({"mirror": {**mirror, "steps": [["gather", "{home}/x"]]}}, "names {home}"),
        ({"mirror": {**mirror, "steps": [["web-pages", "mirror"]]}}, "isn't in the base"),
        ({"base": "memoir"}, "its interviewer, but memoir"),
        ({"base": "persona-card"}, "its voice, but persona-card"),
    ):  # fmt: skip
        d = tmp_path / str(len(list(tmp_path.iterdir())))
        base = make_house(d)
        doc = json.loads(base.read_text())
        if "base" in change:  # the add-on that uses a part, taken out of the base
            doc["base"].pop(change.pop("base"))
        doc["house"] = {**doc["house"], **change}
        base.write_text(json.dumps(doc))
        got = policy(tmp_path, base)
        assert got.returncode == 2 and why in got.stderr, (change, got.stderr)
        assert not (tmp_path / "p.json").exists()


def test_a_file_that_extends_another_takes_its_house_and_says_its_own(tmp_path):
    run(conftest_share(), "id", "--to", tmp_path / "keeper")
    base = make_house(tmp_path / "house")
    (tmp_path / "house" / "kin.md").write_text(
        "<!-- willow-persona\nname: Kin\n-->\nYou are Kin.\n"
    )
    child = tmp_path / "house" / "kin.json"
    child.write_text(json.dumps({"extends": base.name, "base": {},
                                 "house": {"voice": "kin.md"}}))  # fmt: skip
    assert policy(tmp_path, child).returncode == 0
    house = json.loads((tmp_path / "p.json").read_text())["house"]
    assert house["voice"]["name"] == "kin.md" and house["mirror"]["into"] == "club"


# ── start ────────────────────────────────────────────────────────────────────
def test_start_mirrors_the_records_not_the_photos(walker):
    mirror = walker["box"].with_name("sam-files") / "club"
    every = "\n".join(p.read_text() for p in mirror.rglob("*") if p.is_file())
    assert "The ferry broke down" in every and "Ada Fenwick" in every
    assert '"photo"' not in every and "photos" not in str(list(mirror.rglob("*")))
    inst = json.loads(
        (walker["box"].with_name("sam.runtime") / "install.json").read_text()
    )
    assert inst["archive"] == str(walker["archive"])
    assert "--reader json-paths" in walker["out"] and "all holding" in walker["out"]


def test_ask_answers_the_archive_and_withholds_an_email(walker):
    got = rt("ask", "--box", walker["box"], "Harmon Ridge ferry Fenwick")
    assert got.returncode == 0, got.stderr
    doc = json.loads(got.stdout)
    walk = next(s for s in doc["served"] if "ferry" in s["text"])
    assert "ada@example.com" not in walk["text"] and doc["withheld"]


def test_start_refuses_what_isnt_the_archive_or_lies_in_it(walker, tmp_path):
    pol, key, archive = walker["pol"], walker["key"], walker["archive"]
    base = ["start", "--policy", pol, "--registrar", key, "--key", tmp_path / "k"]
    for argv, why in [
        (["--box", tmp_path / "b", "--archive", tmp_path / "boxes"],
         "isn't Larkfield Ramblers's archive: no data"),
        (["--box", tmp_path / "b", "--archive", archive, "--pile", archive / "p"], "only read"),
        (["--box", tmp_path / "b", "--archive", archive,
          "--pile", walker["box"].with_name("sam-files")], "takes the archive once"),
        (["--box", tmp_path / "b"], "name it with --archive"),
    ]:  # fmt: skip
        got = rt(*base, *argv)
        assert got.returncode == 2 and why in got.stderr, (argv, got.stderr)
        assert not (tmp_path / "b").exists() and not (tmp_path / "k").exists(), argv


def start_with(walker, tmp_path, steps):
    """A policy whose mirror runs STEPS, and a start of it."""
    doc = json.loads(walker["base"].read_text())
    doc["house"]["mirror"]["steps"] = steps
    base = walker["base"].with_name("other.json")
    base.write_text(json.dumps(doc))
    pol = tmp_path / "other-policy.json"
    got = run(HERE / "addons.py", "policy", "--to", pol, "--id", walker["tmp"] / "keeper",
              "--org", "Larkfield Ramblers", "--base", base)  # fmt: skip
    assert got.returncode == 0, got.stderr
    return rt("start", "--box", tmp_path / "b", "--key", tmp_path / "k", "--archive",
              walker["archive"], "--policy", pol, "--registrar", walker["key"])  # fmt: skip


def test_a_failed_mirror_leaves_nothing_behind(walker, tmp_path):
    got = start_with(walker, tmp_path, [["json-paths", "mirror", "--from", "{archive}/none",
                                         "--to", "{to}"]])  # fmt: skip
    assert got.returncode == 2 and "json-paths refused" in got.stderr, got.stderr
    assert not (tmp_path / "b").exists() and not (tmp_path / "b-files").exists()
    assert not (tmp_path / "k").exists()


def test_a_step_that_finds_nothing_is_said_and_passed(walker, tmp_path):
    (walker["archive"] / "empty").mkdir()
    got = start_with(walker, tmp_path, [
        ["json-paths", "mirror", "--from", "{archive}/data", "--to", "{to}/records"],
        ["json-paths", "mirror", "--from", "{archive}/empty", "--to", "{to}/more"]])  # fmt: skip
    assert got.returncode == 0, got.stderr
    assert "the mirror: json-paths found nothing" in got.stdout
    assert (tmp_path / "b-files" / "club" / "records").is_dir()


# ── refresh ──────────────────────────────────────────────────────────────────
def test_refresh_brings_in_what_the_archive_gained_and_lost(walker):
    box, walks = walker["box"], walker["archive"] / "data" / "walks"
    got = rt("refresh", "--box", box)
    assert got.returncode == 42 and "nothing moved" in got.stdout, got.stderr
    walk = {"title": "Copperbeck Night Walk", "year": 2011, "led_by": "Tam Oduya"}
    (walks / "copperbeck.json").write_text(json.dumps(walk))
    (walks / "harmon-ridge.json").unlink()
    got = rt("refresh", "--box", box)
    assert got.returncode == 0, got.stderr
    assert "1 new, 0 changed, 1 gone" in got.stdout, got.stdout
    doc = json.loads(rt("ask", "--box", box, "Copperbeck night walk").stdout)
    assert any("Tam Oduya" in s["text"] for s in doc["served"])
    mirror = box.with_name("sam-files") / "club"
    every = "\n".join(p.read_text() for p in mirror.rglob("*") if p.is_file())
    assert "Copperbeck" in every and "Harmon Ridge" not in every
    assert not list(box.with_name("sam.runtime").glob("mirror-*"))


def test_a_refresh_that_fails_leaves_the_mirror_as_it_was(walker):
    box, mirror = walker["box"], walker["box"].with_name("sam-files") / "club"
    before = {p: p.read_bytes() for p in mirror.rglob("*") if p.is_file()}
    data = walker["archive"] / "data"
    data.rename(walker["archive"] / "moved")
    got = rt("refresh", "--box", box)
    assert got.returncode == 2 and "no data in it" in got.stderr, got.stderr
    data.write_text("a file where the folder was: gather refuses it")
    got = rt("refresh", "--box", box)
    assert got.returncode == 2 and "found nothing" in got.stderr, got.stderr
    assert "the mirror is as it was" in got.stderr
    after = {p: p.read_bytes() for p in mirror.rglob("*") if p.is_file()}
    assert after == before and not list(box.with_name("sam.runtime").glob("mirror-*"))


def test_refresh_needs_an_install_that_took_an_archive(walker, tmp_path):
    got = rt("refresh", "--box", tmp_path / "nobox")
    assert got.returncode == 2 and "isn't an install" in got.stderr, got.stderr
    assert rt("refresh", "--box").returncode == 2


# ── suggest ──────────────────────────────────────────────────────────────────
def suggest(walker, *argv):
    return run(HERE / "runtime.py", "suggest", "--box", walker["box"], *argv, Q)


def test_a_model_on_this_machine_answers_first_in_the_house_s_voice(walker, server):
    add(walker, "local-model")
    got = suggest(walker, "--local", server["url"])
    assert got.returncode == 0, got.stdout + got.stderr
    assert "## a model server on this machine" in got.stdout
    assert "waiting on your seal" in got.stdout and "## the cloud" not in got.stdout
    (req,) = server["sent"]
    system = req["messages"][0]["content"]
    assert system.startswith("# Wren\n") and "thirty years" in system
    said = json.dumps(req["messages"])
    assert "The ferry broke down" in said, "the passage the bite served"
    card = walker["box"].with_name("sam.runtime") / "house" / "wren.md"
    assert (
        card.read_text()
        == json.loads(walker["pol"].read_text())["house"]["voice"]["text"]
    )
    persona = addons.WILLOW / "adapters" / "stdlib" / "persona-card" / "persona_card.py"
    got = run(persona, "check", "--box", walker["box"], "--from", card)
    assert got.returncode == 0 and got.stdout.startswith("same"), (
        "its hash on the record"
    )
    assert run(KERNEL, "verify", "--box", walker["box"]).returncode == 0


def test_the_cloud_is_asked_only_when_named_and_let_in(walker, server):
    add(walker, "local-model")
    got = suggest(walker, "--local", closed_port())
    assert got.returncode == 42 and "not asked: name it" in got.stdout
    got = suggest(walker, "--local", closed_port(), "--cloud", server["url"],
                  "--model", "wren-test")  # fmt: skip
    assert got.returncode == 2 and "registrar's --let" in got.stderr
    assert not server["sent"]
    let = walker["tmp"] / "let.json"
    let.write_text(json.dumps({"let": {"openai-compatible": "Wren, when no model "
                                       "runs on a walker's machine"}}))  # fmt: skip
    pol = walker["tmp"] / "cloud.json"
    got = run(HERE / "addons.py", "policy", "--to", pol, "--id", walker["tmp"] / "keeper",
              "--org", "Larkfield Ramblers", "--base", walker["base"],
              "--allow", "local-model,openai-compatible", "--let", let)  # fmt: skip
    assert got.returncode == 0, got.stderr
    add(walker, "openai-compatible", pol)
    got = suggest(walker, "--policy", pol, "--registrar", walker["key"], "--local",
                  closed_port(), "--cloud", server["url"], "--model", "wren-test")  # fmt: skip
    assert got.returncode == 0, got.stdout + got.stderr
    assert got.stdout.index("## a model server") < got.stdout.index("## the cloud")
    assert "waiting on your seal" in got.stdout and len(server["sent"]) == 1


def test_suggest_takes_its_flags_in_pairs_and_a_voice_that_is_there(walker):
    for argv, why in ((["--cloud", "http://x"], "names its --model"),
                      (["--policy", "p"], "together, or neither"),
                      (["--voice", "/no/such.md"], "is not a file")):  # fmt: skip
        got = suggest(walker, *argv)
        assert got.returncode == 2 and why in got.stderr, argv


# ── interview ────────────────────────────────────────────────────────────────
def iv(walker, act, folder, *argv):
    return run(HERE / "runtime.py", "interview", act, "--box", walker["box"],
               "--to", folder, *argv)  # fmt: skip


def test_the_voice_asks_a_follow_up_kept_only_by_the_person(walker, server):
    add(walker, "local-model")
    folder = walker["tmp"] / "sam-story"
    folder.mkdir()
    got = iv(walker, "ask", folder)
    assert got.returncode == 42, got.stdout + got.stderr
    assert "question 1 of 2: What was your first walk" in got.stdout
    house_q = json.loads(walker["pol"].read_text())["house"]["questions"]["text"]
    assert (folder / "questions.txt").read_text() == house_q
    got = iv(walker, "models", folder, "--may", "local")
    assert got.returncode == 0 and "a model on this machine may draft" in got.stdout
    got = iv(walker, "answer", folder, "--text", SAID, "--local", server["url"])
    assert got.returncode == 0, got.stdout + got.stderr
    assert "Wren would ask next: Who stopped for you?" in got.stdout
    (req,) = server["sent"]
    system, user = (m["content"] for m in req["messages"])
    assert (
        system.startswith("# Wren\n")
        and "a walker for the club's own history" in system
    )
    assert "They said: My first was the Harmon Ridge Walk" in user
    assert (folder / "questions.txt").read_text() == house_q, "it waits on the person"
    got = iv(walker, "keep", folder, "--text", "Who got you going again?")
    assert got.returncode == 0, got.stderr
    lines = (folder / "questions.txt").read_text().splitlines()
    at = lines.index("What was your first walk with the club, and who brought you?")
    assert lines[at + 1].startswith("# Wren asked it; you put it in your words")
    assert lines[at + 2] == "then: Who got you going again?"
    assert not (folder / ".waiting.json").exists()


def test_without_a_model_the_answer_is_kept_and_nothing_waits(walker):
    folder = walker["tmp"] / "story"
    folder.mkdir()
    iv(walker, "models", folder, "--may", "any")
    got = iv(walker, "answer", folder, "--text", SAID)
    assert got.returncode == 42, got.stdout + got.stderr
    assert "kept your answer to question 1" in got.stdout
    assert "local-model isn't in this install" in got.stdout
    assert not (folder / ".waiting.json").exists()
    got = iv(walker, "keep", folder)
    assert got.returncode == 2 and "no question waits" in got.stderr


def test_a_draft_can_be_let_go_and_a_list_is_never_written_over(walker, server):
    add(walker, "local-model")
    folder = walker["tmp"] / "story"
    folder.mkdir()
    iv(walker, "models", folder, "--may", "local")
    got = iv(walker, "answer", folder, "--text", SAID, "--local", server["url"])
    assert got.returncode == 0, got.stdout + got.stderr
    before = (folder / "questions.txt").read_text()
    got = iv(walker, "drop", folder)
    assert got.returncode == 0 and "let go: Who stopped for you?" in got.stdout
    assert (folder / "questions.txt").read_text() == before
    other = walker["tmp"] / "other.txt"
    other.write_text("Where did you live?\n")
    got = iv(walker, "ask", folder, "--questions", other)
    assert got.returncode == 2 and "never written over" in got.stderr


def test_a_narrator_who_says_no_model_is_heard_by_none(walker, server):
    add(walker, "local-model")
    folder = walker["tmp"] / "story"
    folder.mkdir()
    got = iv(walker, "answer", folder, "--text", SAID, "--local", server["url"])
    assert (
        got.returncode == 42 and "haven't said whether a model may hear" in got.stdout
    )
    assert "interview models" in got.stdout and server["sent"] == [], (
        "no model hears them before they say one may"
    )
    assert iv(walker, "models", folder, "--may", "none").returncode == 0
    got = iv(walker, "answer", folder, "--text", SAID, "--local", server["url"])
    assert got.returncode == 42 and "kept your answer to question 2" in got.stdout
    assert "they said no model may hear their answers" in got.stdout
    assert server["sent"] == []
    got = iv(walker, "models", folder, "--may", "anyone")
    assert got.returncode == 2 and "--may is none, local or any" in got.stderr


def test_interview_takes_its_flags_by_what_it_does(walker, tmp_path):
    for argv, why in ((["chat"], "usage"),
                      (["answer", "--box", "b", "--to", "f"], "needs --text"),
                      (["keep", "--box", "b", "--to", "f", "--cloud", "x"], "takes no --cloud"),
                      (["answer", "--box", "b", "--to", "f", "--text", "t", "--cloud", "x"],
                       "names its --model"),
                      (["models", "--box", "b", "--to", "f"], "needs --may")):  # fmt: skip
        got = run(HERE / "runtime.py", "interview", *argv)
        assert got.returncode == 2 and why in got.stderr, argv
    got = iv(walker, "ask", tmp_path / "nowhere")
    assert got.returncode == 2 and "not a folder" in got.stderr


# ── backup and the provider ──────────────────────────────────────────────────
def test_backup_keeps_the_box_and_what_is_beside_it_never_a_secret(walker, tmp_path):
    usb = tmp_path / "usb"
    usb.mkdir()
    got = rt("backup", "--box", walker["box"], "--to", usb)
    assert got.returncode == 0, got.stderr
    (mine,) = usb.glob("osier-runtime-*.zip")
    with zipfile.ZipFile(mine) as z:
        assert z.namelist() == ["install.json"]
    assert any(usb.glob("willow-backup-*.zip"))
    pile = json.loads((walker["box"] / "kernel.json").read_text())["pile"]
    assert "nor your files" in got.stdout and str(Path(pile).resolve()) in got.stdout
    got = rt("backup", "--box", walker["box"], "--to", walker["box"].parent)
    assert got.returncode == 2 and "share identity" in got.stderr
    got = rt("backup", "--box", walker["box"], "--to", tmp_path / "nowhere")
    assert got.returncode == 2 and "not a folder" in got.stderr


def test_provider_is_used_only_at_its_pin(walker, tmp_path):
    env = dict(os.environ, PROVIDER=str(tmp_path / "none"))
    got = rt("provider", "--box", walker["box"], env=env)
    assert got.returncode == 2 and "isn't Model-Context-Provider" in got.stderr
    other = tmp_path / "other"
    other.mkdir()
    (other / "runtime.py").write_text("# not the provider\n")
    for argv in (["init", "-q"], ["add", "."],
                 ["-c", "user.email=t@example.com", "-c", "user.name=t", "commit", "-qm", "x"]):  # fmt: skip
        subprocess.run(
            ["git", "-C", str(other), *argv], check=True, capture_output=True
        )
    got = rt(
        "provider", "--box", walker["box"], env=dict(os.environ, PROVIDER=str(other))
    )
    assert got.returncode == 2 and "has no provider at its pin" in got.stderr
    got = rt("provider", "--box", walker["box"], "x")
    assert got.returncode == 2 and "usage" in got.stderr


def test_provider_runs_at_its_pin_whatever_branch_its_checkout_is_on(walker):
    """The provider beside this, by its git, run from a copy of the pinned
    commit: setup prints the lines for the person's assistant, all of them
    into that copy, none into the checkout as it happens to be."""
    root = Path(os.environ.get("PROVIDER", HERE.parent / "Model-Context-Provider"))
    pin = json.loads((HERE / "provider.pin.json").read_text())["commit"]
    got = rt("provider", "--box", walker["box"])
    assert "claude mcp add" in got.stdout, got.stderr
    copy = root / ".git" / "willow-pinned" / pin
    assert str(copy / "seal_page.py") in got.stdout
    assert str(root / "seal_page.py") not in got.stdout


def test_nothing_is_asked_of_a_box_start_didnt_make(tmp_path):
    for verb in (["ask", "--box", tmp_path, "anything"], ["backup", "--box", tmp_path,
                 "--to", tmp_path], ["provider", "--box", tmp_path]):  # fmt: skip
        got = rt(*verb)
        assert got.returncode == 2 and "isn't an install" in got.stderr, verb


def test_a_sealed_list_adds_its_new_questions_and_nothing_else(tmp_path):
    from conftest import SHARE, make_archive

    key = run(SHARE, "id", "--to", tmp_path / "keeper").stdout.split()[0]
    base = make_house(tmp_path / "house")
    doc = json.loads(base.read_text())
    doc["base"]["interview-prep"] = (
        "Questions from what the walker drops in, sealed by them."
    )
    base.write_text(json.dumps(doc))
    assert policy(tmp_path, base).returncode == 0
    drop = tmp_path / "dropped"
    drop.mkdir()
    (drop / "letter.md").write_text(
        "We lived in Coldbrook, NE that winter.\nNell said the ferry was late again.\n"
    )
    (drop / "ferry.jpg").write_bytes(b"\xff\xd8\xff\xe0\x00\x10JFIF\x00")
    box = tmp_path / "boxes" / "sam"
    box.parent.mkdir()
    got = rt("start", "--box", box, "--key", tmp_path / "sam.key", "--policy",
             tmp_path / "p.json", "--registrar", key, "--archive",
             make_archive(tmp_path / "club"), "--from", f"dropped={drop}")  # fmt: skip
    assert got.returncode == 0, got.stderr
    sam = {"box": box}
    story = tmp_path / "story"
    story.mkdir()
    iv(sam, "ask", story)  # the house's own list, the first time
    house_list = (story / "questions.txt").read_text()

    got = rt("run", "--box", box, "interview-prep", "propose", "--narrator", "Sam")
    assert got.returncode == 42, got.stderr
    subj = next(w for w in got.stdout.split() if w.startswith("proposal:"))
    written = box / "written" / "interview-prep" / "sam" / "questions.txt"
    stray = tmp_path / "stray.txt"
    stray.write_text("Who drove the van?\n")
    for unsealed in (written, stray):  # waiting on the seal, or never offered
        got = iv(sam, "ask", story, "--questions", unsealed)
        assert got.returncode == 2 and "never written over" in got.stderr, unsealed
    assert run(KERNEL, "seal", "--box", box, subj).returncode == 0

    got = iv(sam, "ask", story, "--questions", written)
    assert got.returncode == 42, got.stdout + got.stderr
    assert "3 added from the sealed list" in got.stdout
    now = (story / "questions.txt").read_text()
    assert now.startswith(house_list.rstrip("\n")), "the house's list stays as it was"
    tail = now.split("# added from the list sealed in sam\n")[1].splitlines()
    assert tail == [
        "Tell me about this photo, dropped/ferry.jpg: who is in it, where, and when?",
        "What do you remember of Coldbrook?",
        "What can you tell me about Nell?",
    ], tail
    assert now.count("every:") == 0, "the person's own pace stays theirs"
    got = iv(sam, "ask", story, "--questions", written)
    assert "0 added" in got.stdout and (story / "questions.txt").read_text() == now
    written.write_text(written.read_text() + "Who paid for the ferry?\n")
    got = iv(sam, "ask", story, "--questions", written)
    assert got.returncode == 2 and "never written over" in got.stderr
