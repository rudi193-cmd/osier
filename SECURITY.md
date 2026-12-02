# Security

Osier's job is to let an organisation run Willow without anyone being able to
change what a person runs, read what isn't theirs, or pass off a key as
someone else's. A way around any of these is a security problem, and is
welcome.

## What counts

- an add-on run that the signed policy doesn't hold, or whose files differ
  from the pin, by any verb (`bring`, `ask`, `run`, `suggest`);
- a policy or a registry accepted with a signature that isn't the
  registrar's, or after an edit;
- a name in the registry moved to another key without `--replace`, or one
  key made two people's;
- a received answer reported as from a registered person when it isn't, or
  as checked when a layer or the chain doesn't hold;
- the person's seal key read, copied or printed, or a seal made without the
  person;
- something leaving the machine, or reaching an assistant, without the
  admin's `--let`;
- `privacy` bypassed in what `ask` or `run` prints, where the install holds
  it.

`privacy` missing names, addresses and diagnoses is a known limit of
Willow's add-on (docs/OPEN.md), not a hole here; report a new kind it misses
to Willow.

## How to report

Open a private security advisory on this repository (Security → Report a
vulnerability). Please don't open a public issue for a hole that isn't
fixed yet.
