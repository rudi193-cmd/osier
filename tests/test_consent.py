"""Narrators' words come into a box only by their grants: a bringing --as
narrators is read beside the box, and only the files a standing grant lets
out (consent-register's lets_out) go where the box reads, so nothing that
asks the box (ask, a model, the Provider) can serve the rest. A refresh lets
them in again by the grants as they stand: a grant sealed, a death sealed,
a withdrawal, each reaches the box. People die wherever an archive keeps
their words; the keys here are the tests' own."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import addons  # noqa: E402
from test_runtime import KERNEL, SHARE, TS, bring, run  # noqa: E402

CONSENT = (
    addons.WILLOW / "adapters" / "stdlib" / "consent-register" / "consent_register.py"
)
MIRROR = "brought-in/notes-narrators"
BASE = {
    "about": "A club that keeps its narrators' words, and only what they let out.",
    "extends": str(HERE / "base.json"),
    "base": {
        "consent-register": "Each narrator's grant over their story.",
        "notes": "A narrator's folder of answers, as notes.",
    },
    "allow": {},
}


@pytest.fixture
def told(tmp_path):
    """A policy holding consent-register and notes; a box; two narrators'
    folders, nobody's grant yet."""
    key = run(SHARE, "id", "--to", tmp_path / "it").stdout.split()[0]
    (tmp_path / "base.json").write_text(json.dumps(BASE))
    pol = tmp_path / "policy.json"
    got = run(HERE / "addons.py", "policy", "--to", pol, "--id", tmp_path / "it",
              "--org", "Test", "--base", tmp_path / "base.json", "--now", TS)  # fmt: skip
    assert got.returncode == 0, got.stderr
    for who, text in (("ada", "# Moab\n\nWe rode to Moab in the rain, Ada said.\n"),
                      ("ben", "# Gotham\n\nUnder the bridge at Gotham, Ben said.\n")):  # fmt: skip
        (tmp_path / "stories" / who).mkdir(parents=True)
        (tmp_path / "stories" / who / "first.md").write_text(text)
    (tmp_path / "files").mkdir()
    (tmp_path / "files" / "a.md").write_text("# start\n")
    box = tmp_path / "box"
    got = run(KERNEL, "init", "--box", box, "--pile", tmp_path / "files",
              "--key", tmp_path / "key")  # fmt: skip
    assert got.returncode == 0, got.stderr
    return {"tmp": tmp_path, "box": box, "pol": pol, "key": key}


def seal_what(said: str, box: Path) -> None:
    subj = re.search(r"proposal:[0-9a-f]{64}", said)[0]
    assert run(KERNEL, "seal", "--box", box, subj).returncode == 0


def grant(t, who: str, may: str, *more: str) -> None:
    got = run(CONSENT, "grant", "--box", t["box"], "--narrator", who.title(),
              "--files", f"{MIRROR}/{who}", "--may", may, "--held-by", "the club", *more)  # fmt: skip
    assert got.returncode == 42, got.stderr
    seal_what(got.stdout, t["box"])


def refresh(t):
    return run(HERE / "runtime.py", "refresh", "--box", t["box"])


def in_box(t) -> list[str]:
    at = t["tmp"] / "files" / MIRROR
    return sorted(p.relative_to(at).as_posix() for p in at.rglob("*") if p.is_file())


def served(t, q: str) -> list[str]:
    got = run(HERE / "runtime.py", "ask", "--box", t["box"], q)
    return [s["text"] for s in json.loads(got.stdout).get("served", [])]


def test_no_grant_and_nothing_comes_in(told):
    got = bring(told, "notes", "narrators", "stories/ada", "stories/ben")
    assert got.returncode == 42, got.stderr
    assert f"held back  {MIRROR}/ada: no standing grant" in got.stdout
    assert f"held back  {MIRROR}/ben: no standing grant" in got.stdout
    assert "consent_register.py grant" in got.stdout
    assert in_box(told) == []
    assert not any("Moab" in s for s in served(told, "rode to Moab in the rain"))
    assert not (Path(f"{told['box']}.runtime") / "narrators-stage").exists()


def test_a_grant_sealed_lets_their_folder_in_and_no_one_elses(told):
    bring(told, "notes", "narrators", "stories/ada", "stories/ben")
    grant(told, "ada", "publish")
    got = refresh(told)
    assert got.returncode == 0, got.stderr
    assert "1 files in, 1 held back" in got.stdout
    assert [f.split("/")[0] for f in in_box(told)] == ["ada"]
    assert any("Moab" in s for s in served(told, "rode to Moab in the rain"))
    assert not any("Gotham" in s for s in served(told, "under the bridge at Gotham"))
    got = refresh(told)
    assert got.returncode == 42 and "as before" in got.stdout


def test_after_their_death_waits_on_a_sealed_death(told):
    bring(told, "notes", "narrators", "stories/ada", "stories/ben")
    grant(told, "ben", "named", "--after", "death")
    got = refresh(told)
    assert f"held back  {MIRROR}/ben: Ben's grant waits on their death" in got.stdout
    assert in_box(told) == []
    got = run(CONSENT, "died", "--box", told["box"], "--person", "Ben", "--on",
              "2026-11-30", "--said-by", "his sister")  # fmt: skip
    assert got.returncode == 42, got.stderr
    assert refresh(told).returncode == 42, "not sealed: nothing moves"
    seal_what(got.stdout, told["box"])
    assert refresh(told).returncode == 0
    assert [f.split("/")[0] for f in in_box(told)] == ["ben"]
    assert any("Gotham" in s for s in served(told, "under the bridge at Gotham"))


def test_a_withdrawal_reaches_the_box(told):
    bring(told, "notes", "narrators", "stories/ada")
    grant(told, "ada", "named")
    refresh(told)
    assert any("Moab" in s for s in served(told, "rode to Moab in the rain"))
    grant(told, "ada", "none")
    got = refresh(told)
    assert got.returncode == 0 and "Ada's grant says taken back" in got.stdout
    assert in_box(told) == []
    assert not any("Moab" in s for s in served(told, "rode to Moab in the rain"))


def test_a_story_naming_someone_waits_on_their_say(told):
    (told["tmp"] / "stories" / "ada" / "rosa.md").write_text(
        "# Dawn\n\nRosa said we'd ride to Ogden at dawn. Ada told Rosa no.\n"
    )
    bring(told, "notes", "narrators", "stories/ada")
    grant(told, "ada", "publish")
    got = refresh(told)
    assert "it names Rosa, who hasn't had their say" in got.stdout
    assert "grant --as subject" in got.stdout
    assert any("Moab" in s for s in served(told, "rode to Moab in the rain"))
    assert not any("Ogden" in s for s in served(told, "ride to Ogden at dawn"))
    got = run(CONSENT, "grant", "--box", told["box"], "--narrator", "Rosa",
              "--files", f"{MIRROR}/ada", "--may", "named", "--held-by", "the club",
              "--as", "subject")  # fmt: skip
    assert got.returncode == 42, got.stderr
    seal_what(got.stdout, told["box"])
    got = refresh(told)
    assert got.returncode == 0 and "2 files in, 0 held back" in got.stdout
    assert any("Ogden" in s for s in served(told, "ride to Ogden at dawn"))


def test_a_name_the_keeper_listed_holds_a_story_found_or_not(told):
    (told["tmp"] / "stories" / "ada" / "bud.md").write_text(
        "# The coast\n\nWe took the long road to the coast with Bud.\n"
    )
    bring(told, "notes", "narrators", "stories/ada")
    grant(told, "ada", "publish")
    assert "held back" not in refresh(told).stdout.replace("0 held back", "")
    got = run(CONSENT, "known", "--box", told["box"], "--person", "Joseph Hale",
              "--also", "Bud; Grandpa Joe", "--said-by", "the tree")  # fmt: skip
    assert got.returncode == 42, got.stderr
    seal_what(got.stdout, told["box"])
    got = refresh(told)
    assert "it names Joseph Hale, who hasn't had their say" in got.stdout
    assert not any("coast" in s for s in served(told, "long road to the coast"))


def suggest(t, q: str, *more: str):
    return run(HERE / "runtime.py", "suggest", "--box", t["box"], *more, q)


def held_from(t) -> dict:
    f = Path(f"{t['box']}.runtime") / "held-from.json"
    return json.loads(f.read_text())["files"]


def test_words_kept_from_every_model_are_never_handed_to_one(told):
    bring(told, "notes", "narrators", "stories/ada", "stories/ben")
    grant(told, "ada", "named", "--not-to", "assistants")
    grant(told, "ben", "named")
    refresh(told)
    assert held_from(told) == {f"{MIRROR}/ada/first.md.txt": "assistants"}
    assert any("Moab" in s for s in served(told, "rode to Moab in the rain")), (
        "the keeper still reads it"
    )
    got = suggest(told, "rode to Moab in the rain")
    assert got.returncode == 42, got.stderr
    assert (f"## every model\nnot asked: it would be given {MIRROR}/ada/first.md.txt, "
            "which a grant keeps from every model and assistant") in got.stdout  # fmt: skip
    got = suggest(told, "under the bridge at Gotham")
    assert "## every model" not in got.stdout, "Ben's words may go to a model"
    grant(told, "ada", "named")  # she changes her mind: the newest stands
    refresh(told)
    assert held_from(told) == {}


def test_words_kept_from_the_cloud_stay_on_this_machine(told):
    bring(told, "notes", "narrators", "stories/ada")
    grant(told, "ada", "named", "--not-to", "cloud")
    refresh(told)
    assert held_from(told) == {f"{MIRROR}/ada/first.md.txt": "cloud"}
    import runtime

    q = "rode to Moab in the rain"
    assert runtime.keeps_from(told["box"], q, "assistants") is None, (
        "a model on this machine may be given it"
    )
    assert runtime.keeps_from(told["box"], q, "cloud") == (
        f"it would be given {MIRROR}/ada/first.md.txt, "
        "which a grant keeps from a model off this machine"
    )
    got = suggest(told, q)
    assert "## every model" not in got.stdout


def test_a_list_that_cant_be_read_keeps_every_narrators_word_from_models(told):
    bring(told, "notes", "narrators", "stories/ada")
    grant(told, "ada", "named", "--not-to", "cloud")
    refresh(told)
    (Path(f"{told['box']}.runtime") / "held-from.json").write_text("{not json")
    got = suggest(told, "rode to Moab in the rain")
    assert "what grants keep from models can't be read" in got.stdout


def test_the_interview_holds_to_their_grant_and_shows_no_kept_word(told):
    import runtime

    bring(told, "notes", "narrators", "stories/ada", "stories/ben")
    grant(told, "ada", "named", "--not-to", "cloud")
    grant(told, "ben", "named", "--not-to", "assistants")
    refresh(told)
    for who, said, why in (
        ("ada", "any", "their grant keeps their words from a model off this machine"),
        ("ben", "any", "their grant keeps their words from every model and assistant"),
        (
            "ben",
            "local",
            "their grant keeps their words from every model and assistant",
        ),
    ):
        folder = told["tmp"] / "stories" / who
        assert runtime.say_models(folder, said) == 0
        may, got = runtime.models_may(told["box"], folder)
        assert (may, got) == ("local" if who == "ada" else "none", why), who
    ada = runtime.mirrors_of(told["box"], told["tmp"] / "stories" / "ada")
    assert ada == [f"{MIRROR}/ada/"]
    shown = [{"where": f"{MIRROR}/ada/first.md.txt:3"},
             {"where": f"{MIRROR}/ben/first.md.txt:3"}, {"where": "a.md:1"}]  # fmt: skip
    kept = runtime.held_from(told["box"])
    assert runtime.kept_out(shown, kept, "assistants") == shown[::2]
    assert runtime.kept_out(shown, kept, "cloud") == shown[2:]
    assert runtime.kept_out(shown, None, "assistants") == shown[2:]


#: what a box holds of ada's first.md, as the notes reader mirrors it
FIRST = ["ada/first.md.txt"]


def standing_list(t, who: str, *files: str) -> None:
    (t["tmp"] / "stories" / who / ".standing.json").write_text(
        json.dumps({"files": list(files)})
    )


def test_a_withdrawal_where_the_words_were_kept_reaches_the_box_with_no_seal(told):
    """An Intake Desk keeps its narrators' grants in its own consent chain and
    writes which of its files still stand beside its export, at every export
    and every refusal. A narrator withdrawn there is gone at the next refresh,
    though their grant here still stands: narrowing waits on no seal."""
    (told["tmp"] / "stories" / "ada" / "second.md").write_text(
        "# Ogden\n\nWe reached Ogden by dusk, Ada said.\n"
    )
    standing_list(told, "ada", "first.md", "second.md")
    bring(told, "notes", "narrators", "stories/ada")
    grant(told, "ada", "named")
    got = refresh(told)
    assert got.returncode == 0 and "2 files in" in got.stdout, got.stdout
    assert any("Ogden" in s for s in served(told, "reached Ogden by dusk"))
    standing_list(told, "ada", "first.md")
    got = refresh(told)
    assert got.returncode == 0, got.stderr
    assert "left out  1 file the folder's own standing list" in got.stdout
    assert in_box(told) == FIRST
    assert not any("Ogden" in s for s in served(told, "reached Ogden by dusk"))
    assert any("Moab" in s for s in served(told, "rode to Moab in the rain"))
    standing_list(told, "ada")
    assert refresh(told).returncode == 0
    assert in_box(told) == []
    assert not (Path(f"{told['box']}.runtime") / "narrators-standing").exists()


def test_a_standing_list_lets_nothing_unlisted_in_and_is_not_brought_itself(told):
    standing_list(told, "ada", "first.md", "../ben/first.md", "/etc/passwd")
    (told["tmp"] / "stories" / "ada" / "draft.md").write_text("# Draft\n\nNot yet.\n")
    (told["tmp"] / "stories" / "ada" / ".hidden.md").write_text("# Hidden\n")
    grant(told, "ada", "named")
    got = bring(told, "notes", "narrators", "stories/ada")
    assert got.returncode == 0, got.stdout + got.stderr
    assert "left out  1 file" in got.stdout
    assert in_box(told) == FIRST


def test_a_standing_list_that_cant_be_read_lets_nothing_in(told):
    standing_list(told, "ada", "first.md")
    bring(told, "notes", "narrators", "stories/ada")
    grant(told, "ada", "named")
    assert refresh(told).returncode == 0 and in_box(told)
    (told["tmp"] / "stories" / "ada" / ".standing.json").write_text("{not json")
    got = refresh(told)
    assert got.returncode == 2
    assert "can't be read, so nothing of ada is let in" in got.stderr
    assert "nothing of the narrators is served" in got.stderr
    assert in_box(told) == []
    assert not any("Moab" in s for s in served(told, "rode to Moab in the rain"))
