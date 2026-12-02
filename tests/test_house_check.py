"""house_check: a house folder held to osier by its pin, its base file made
into a local policy, its own tests run with OSIER set."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from conftest import make_house  # noqa: E402


def check(*argv) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(HERE / "house_check.py"), *map(str, argv)],
                          capture_output=True, text=True, check=False)  # fmt: skip


def test_a_bad_command_line_is_refused():
    assert check().returncode == 2
    assert check("--python").returncode == 2
    assert check(HERE, "--python").returncode == 2


def test_a_house_without_its_pin_or_base_fails_first(tmp_path):
    got = check(tmp_path)
    assert got.returncode == 1 and "no osier pin" in got.stdout
    (tmp_path / "osier.pin.json").write_text(
        json.dumps({"commit": "0" * 40, "base": "x.json"})
    )
    got = check(tmp_path)
    assert got.returncode == 1 and "base file x.json isn't" in got.stdout


def test_another_osier_commit_fails_and_the_rest_is_still_said(tmp_path):
    make_house(tmp_path)
    (tmp_path / "osier.pin.json").write_text(
        json.dumps({"commit": "0" * 40, "base": "club.json"})
    )
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_osier.py").write_text(
        "import os\n\n\ndef test_osier_is_named():\n    assert os.environ['OSIER']\n"
    )
    got = check(tmp_path)
    assert got.returncode == 1
    assert (
        "osier   FAIL" in got.stdout and "isn't osier at the house's pin" in got.stdout
    )
    for line in ("Willow  pass", "policy  pass", "tests   pass"):
        assert line in got.stdout, got.stdout
