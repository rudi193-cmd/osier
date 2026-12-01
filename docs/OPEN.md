# Open

What the registry doesn't do yet, and what an organisation needs that isn't
here. Each is a question for the owner before it is built.

## The registry

- **It sits beside `share`, not in it.** `share receive` still says only how
  often a key's packages held on your own chain. Whether the registry's
  answer belongs in `receive` (a Willow add-on that uses `share`) or stays
  a product of its own is a decision, not a build.
- **A registry cut short hides a revoke.** Each row is signed and chained,
  so an edited or dropped row fails `check`; rows cut off the end don't,
  exactly as with a box's record (Willow's LIMITS.md, and `tip-pin`). A
  reader should keep the highest row count they have seen, or the registrar
  should publish the tip somewhere else.
- **How a reader gets the registry and the registrar's key** is not said.
  The registrar's key is the one trust: met once, out of band.
- **The registrar's own key can't be rotated.** A new registrar today means
  a new registry.
- **When a revoke counts.** A layer's time is its sender's own clock. A
  package signed after a revoke can claim an earlier time; `share witness`
  pins a sender's record by what others kept, and could say more.
- **willow-gate's `agent_keys.json`.** The registry holds the same binding
  `MessageVerifier` does. Writing one from the other, so agents on the bus
  and people in willow are named by one list, is untried.
- **Who may be registrar.** Willow's constitution reserves minting an
  identity to the Operator Key (CONST-I.3). Here the registrar is whoever
  holds the identity that opened the file.
- **More than one organisation.** Two registries, each with its own
  registrar, meeting is federation, which the constitution reserves
  (Article XIII).

## The rest of an organisation

Found reading Willow's cards on 2026-12-01; none built here.

- An answer set aside with `retire` is still served by the kernel; that is
  the kernel's to change.
- No suggestion names its `model-card` yet, so `sent-log` can't say which
  model a passage went to by an attested card.
- No reader for SharePoint, OneDrive or Google Drive exports; `confluence`
  and `teams` are planned. `slack` and `notion` stop at 20,000 members and
  5 MB a member.
- `privacy` and `pii-audit` miss names, addresses and diagnoses.
- `kart` needs bubblewrap, which Ubuntu 24.04 holds behind AppArmor.
