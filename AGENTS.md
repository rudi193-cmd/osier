# For agents

Read [README.md](README.md) first: its three lines are the design.
[CONTRIBUTING.md](CONTRIBUTING.md) has the rules a change is held to; this
page is the part of them that is easy to miss.

- **Never seal, never read the person's key.** Code here searches, reads,
  suggests and records. A person adds an add-on by their own seal, with the
  kernel's own `seal`; nothing here runs it for them. The key file `start`
  makes is the person's; nothing here opens it.
- **Never sign for the registrar.** A policy and a registry are signed by the
  organisation's identity. Tests make their own; never use a real one.
- **Local first.** A card that leaves the machine, or hands passages to an
  assistant, comes in only by the admin's `--let`, with a reason signed into
  the policy. Never loosen `addons.py`'s refusals to get a policy through.
- **Willow by its command line, and by its pin.** Nothing here imports or
  changes Willow's `kernel.py` beyond what the runtime loads by path; when
  Willow lacks something, the fix goes to Willow. `willow.pin.json` names
  the Willow this runs on; `python willow_pin.py repin` (or `follow`, which
  repins, checks and commits) is the only way to move it.
- **Nothing chosen from a table in the code.** A reader or add-on runs by the
  command its own card gives; `addons.py` reads cards, never a list.
- **Never loosen a check to get green.** No skipped test, no `noqa` to hide a
  failure, and no change to what the kernel serves (the half rule is
  Willow's; see docs/OPEN.md).
- **After a change:** `python check.py`, with `WILLOW` naming a Willow git
  checkout: the pin, ruff, and the tests. Then add the file to FILES.md if
  you made one, and a line to CHANGELOG.md.
