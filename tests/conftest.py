"""A made-up house for the tests that need one: a walking club's archive
(no real person in it), a base file whose house mirrors it in, speaks as
Wren and asks the club's questions, a registrar's policy of it, and one
walker's install laid from the archive. And a stand-in model server."""

from __future__ import annotations

import json
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import addons  # noqa: E402

SHARE = addons.WILLOW / "adapters" / "stdlib" / "share" / "share.py"
CARD = """<!-- willow-persona
name: Wren
-->
You are Wren. You have walked with the Larkfield Ramblers for thirty years.
Answer from the archive's own lines and nothing else.
"""
QUESTIONS = """# The Larkfield Ramblers' questions
What was your first walk with the club, and who brought you?
Who carried you home the day you couldn't go on?
"""
HOUSE = {
    "about": "A walking club: its walks' records mirrored in, Wren's voice.",
    "extends": str(HERE / "base.json"),
    "base": {
        "gather": "Brings the archive's JSON into one folder, the photo list left out.",
        "json-paths": "Each walk's record as dotted lines, a passage each.",
        "persona-card": "Wren, the club's voice, compiled the same every time.",
        "memoir": "A question at a time, the answers in the walker's own folder.",
        "backup": "The box and its record in one checked zip.",
    },
    "allow": {},
    "house": {
        "mirror": {
            "into": "club",
            "needs": ["data"],
            "steps": [
                ["gather", "--from", "{archive}/data", "--to", "{work}/json",
                 "--keep", ".json", "--skip", "photos.json"],
                ["json-paths", "mirror", "--from", "{work}/json", "--to", "{to}"],
            ],
        },
        "voice": "wren.md",
        "interviewer": "You are interviewing a walker for the club's own history. "
        "Ask one short follow-up question, ending with a question mark; never "
        "tell them a fact.",
        "questions": "questions.txt",
    },
}  # fmt: skip


def run(*argv, cwd=None) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *map(str, argv)], capture_output=True,
                          text=True, stdin=subprocess.DEVNULL, cwd=cwd)  # fmt: skip


def make_archive(a: Path) -> Path:
    """data/ (a walk's record, and a photo list never mirrored)."""
    (a / "data" / "walks").mkdir(parents=True)
    walk = {"title": "Harmon Ridge Walk", "year": 2004, "led_by": "Ada Fenwick",
            "notes": "The ferry broke down on the way. Write to ada@example.com"}  # fmt: skip
    (a / "data" / "walks" / "harmon-ridge.json").write_text(json.dumps(walk))
    (a / "data" / "photos.json").write_text(json.dumps([{"photo": "ferry"}]))
    return a


def make_house(d: Path) -> Path:
    d.mkdir(parents=True, exist_ok=True)
    (d / "wren.md").write_text(CARD)
    (d / "questions.txt").write_text(QUESTIONS)
    (d / "club.json").write_text(json.dumps(HOUSE, indent=1))
    return d / "club.json"


@pytest.fixture
def walker(tmp_path):
    """The club's signed policy, and a walker's install laid from the archive."""
    key = run(SHARE, "id", "--to", tmp_path / "keeper").stdout.split()[0]
    pol = tmp_path / "policy.json"
    base = make_house(tmp_path / "house")
    got = run(HERE / "addons.py", "policy", "--to", pol, "--id", tmp_path / "keeper",
              "--org", "Larkfield Ramblers", "--base", base,
              "--allow", "local-model")  # fmt: skip
    assert got.returncode == 0, got.stderr
    archive = make_archive(tmp_path / "club")
    box = tmp_path / "boxes" / "sam"
    box.parent.mkdir()
    got = run(HERE / "runtime.py", "start", "--box", box, "--key", tmp_path / "sam.key",
              "--archive", archive, "--policy", pol, "--registrar", key)  # fmt: skip
    assert got.returncode == 0, got.stderr
    return {"tmp": tmp_path, "box": box, "pol": pol, "key": key, "archive": archive,
            "base": base, "out": got.stdout}  # fmt: skip


@pytest.fixture
def box(walker):
    """bench's test asks this box."""
    return walker["box"]


@pytest.fixture
def server():
    """A stand-in model server on 127.0.0.1, in OpenAI's chat JSON: it
    answers each the same and keeps what it was sent."""
    sent: list[dict] = []

    class Model(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def reply(self, doc: dict) -> None:
            body = json.dumps(doc).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            self.reply({"data": [{"id": "wren-test"}]})

        def do_POST(self):
            n = int(self.headers.get("Content-Length", 0))
            sent.append(json.loads(self.rfile.read(n)))
            text = "The ferry broke down on the way [1]. Who stopped for you?"
            self.reply(
                {"choices": [{"message": {"role": "assistant", "content": text}}]}
            )

    httpd = HTTPServer(("127.0.0.1", 0), Model)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    yield {"url": f"http://127.0.0.1:{httpd.server_port}/v1", "sent": sent}
    httpd.shutdown()
