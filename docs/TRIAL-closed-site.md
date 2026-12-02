# Trial: the closed site example, with no network at all

Run 2026-12-02. The site, Kestrel Systems, and everything in its files are
made up (`trials/closed-site/files/`): a working drive (a security plan, a
design note marked CUI, a change log, a service's config, a little code, a
Python and an npm project, a wheel waiting to be installed) and the media
carried in (an advisory database, a list of popular packages, an SBOM, a
scanner's SARIF report, a build server's log). The advisories are synthetic
(`TRIAL-2026-000N`) against real package names. The questions, the hit
rule, what each tool should find, and a rule that every step runs with no
network were frozen in one commit (`c75b10f`) before any was asked, after
a dry run of nonsense served nothing. The registrar is a stand-in, and
nothing was sealed.

    unshare -rn python tools/trial.py BOX trials/closed-site/questions.json

## No network, every step

Every command, from signing the policy to the last tool, ran in a network
namespace of its own (`unshare -rn`): no interface but a loopback that is
down. A fetch from inside it fails (`URLError`). **Nothing needed one.**
The base is 40 add-ons, all holding; the advisory database and the list of
popular packages were read from the media, as the site would carry them in.

## What it answered

**Questions the files answer: 10 of 11 right first. Questions they don't:
1 of 10 served something** ("which antivirus version is installed",
lacking "antivirus"). A small folder of precise documents answers almost
cleanly; the half rule's noise is a big folder's.

- **The miss: why build 813 failed.** The build server's own log
  (`2026-02-27T08:03:10Z ERROR build 813 failed: disk full`) is none of
  the three kinds `logs` reads (syslog, journald, a web server's access
  log), so it was skipped, and `bring` said "logs found nothing to read".
- **A password came back in an answer.** "what port does the service
  listen on" served the whole config file as its passage, with
  `DB_PASSWORD=Tr1al-kestrel-pw-0001` in it. Privacy withheld nothing:
  it, and secrets-audit with it, know a password by its label
  (`password: …`), not an environment file's `NAME_PASSWORD=…`.
- **A marked document's answer carries no marking.** "what frequency is
  the receiver tuned to" served the paragraph with the frequency; the
  `CUI//SP-EXPT` banner is its own passage, two away, and wasn't served.
  OPEN's "Markings and need to know" said a passage carries no marking of
  its own; here it is.

## The tools

| Tool | Expected | Found |
|---|---|---|
| advisories `--db` | requests 2.19.1 and lodash 4.17.4 | both, with their ids and dates, from the media; no fetch |
| typosquat `--top` | reqeusts | "reqeusts -> looks like requests" |
| secrets-audit | DB_PASSWORD in the config | **nothing**: "no password, key or card number in 11 files" (see above) |
| risky-code | pickle.loads, shell=True | both, by class, file and line |
| install-scripts | esbuild's postinstall | found, not run |
| package-contents | the wheel's .pth | "the line runs at every Python start" |
| fixity | a file changed by hand flagged | `rot  docs/change-log.md` |
| removed | the wheel on the record before it goes | once the archive existed: "row 26: 1 file, archived to 2026-q1.zip", name, size and SHA-256 |
| backup, restore-drill | a backup that restores | 2 files, 26 rows, "the chain holds" |
| three-two-one | short of an away copy | "2 copies on 2 kinds of storage, none away from home"; with a copy cut 3 rows short as the away one, "3-2-1 holds", each copy saying how far behind it is |
| diverge | a copy cut short found | "the same for 24 rows, then A runs on 3 more" |
| merkle | a row proven under the root | "row 5 of 26 stands under your root" |
| prov, record-history | the record, never its words | PROV written; the history in sentences, the places each answer came from, no question's words |

`merkle prove` and `prov` write JSON, which `run` left as made and said
so: a proof or a provenance file rewritten by privacy would no longer
check.

## What it found, open

- **A password in an environment file** is neither withheld by privacy nor
  found by secrets-audit. Willow's, and the first to fix: on a closed site
  it is served to anyone who asks the port.
- **A marking isn't carried to the passages it covers.** The answer to a
  CUI question went out bare. Whether a box on a site with markings must
  hold only what its holder is cleared for (one box per need to know) or a
  marking travels with each passage is the same question as the medical
  practice's, and the law firm's matters; see OPEN.md.
- **An application's own log** isn't one of the kinds `logs` reads.
- **A copy cut short counts toward 3-2-1.** It says how far behind it is;
  whether a site's rule should refuse it is the site's.
- `removed` needs the archive to exist first: the person packs it, then
  records it. Its card says so; the first try here didn't read it closely.

## Run again on Willow's fixes

Repinned to Willow `41904543ff00` (its branch `ccr-6c0068f2-8upbin`, with
the fixes this trial asked for, merged over the branch holding forge's), a
fresh box and policy, still with no network. **11 of 11 right first**:
"why did build 813 fail" is the build server's log, which `logs` now reads
as an application's own (an ISO time, then its level). The port's answer
reads `DB_PASSWORD=[withheld: password]`, and secrets-audit lists
`config/service.env:3`, its value not shown. The unanswerable stayed at 1 of
10. The CUI marking and a short copy toward 3-2-1 are still open.
