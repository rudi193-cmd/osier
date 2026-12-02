# Contributing

Read [README.md](README.md) first. Its three lines are the design:

1. **One willow per person.** Who may see what is held by where the files
   are, never by a filter on top of them.
2. **Between people, only sealed answers travel**, by Willow's `share`.
3. **Whose a key is is said by the registrar, and checked**, never assumed.

## The rules a change is held to

- **Nothing seals for the person, and nothing reads their key.** A person adds
  an add-on by sealing its proposal with the kernel; a question's answer is
  theirs to seal. The runtime has no verb that seals.
- **The organisation signs; the code checks.** A policy (`addons.py
  policy`) and a registry (`registry.py`) are signed by the registrar's
  `share` identity. Every verb that acts on them checks the signature first,
  and refuses rather than guesses.
- **Local first, the admin decides.** By default nothing leaves the machine
  and nothing hands passages to an assistant. `--let NAME` with a reason is
  the admin's way to allow one, and the reason is signed into the policy and
  shown to every person.
- **Willow by its command line and its pin.** `willow.pin.json` names
  Willow's commit and every file of what runs, by SHA-256. To move it:
  `python willow_pin.py follow` (fetch, repin, check, commit). A change Willow
  needs goes to Willow.
- **Readers and add-ons run as their cards say.** No table of commands in
  the code; a new add-on in Willow is runnable here when its card says how.
- **Every refusal says why**, in plain words, with exit code 2; a finding
  that wants the person is 42; done is 0. Willow's codes.
- **A base needs nothing installed.** An add-on that needs a program or a
  package can be allowed, never in a base.

## Before a pull request

    WILLOW=/path/to/Willow python check.py

The pin, `ruff check`, `ruff format --check` and the tests. CI runs the same
on Python 3.9 and 3.14. Add a line to [CHANGELOG.md](CHANGELOG.md), and any
new file to [FILES.md](FILES.md) (`tests/test_files.py` holds it to the
folder). Fill in the pull request template; "what you didn't check" matters.
