# Trial: a made-up toy store, played for a season

Run 2026-12-08, as a game: the shop's days from Dec 8 to Christmas Eve,
played one question and one click at a time, to see what breaks. Osier at
`2db0c0c`, Willow at its pin (`3c69b8d`), the Provider's seal page at its
pin (`c66848e`). Playground Co. Toys and everyone in it are made up; the
registrar was a stand-in made for the trial, and every seal was a made-up
person's, in a throwaway box. Nothing here was run on anyone's real files.

## The shop

Neil Ashby runs his late mother Billie's toy store at 14 Harbor Street. His
box was laid by `runtime.py start` on `base.json`, unchanged, and fed by a
seeded script: the shop book, a register log from Oct 1, stock counts, staff
and story-hour notes, Neil's memo and private notes, eight emails (a recall
and its update, a special order, a complaint, the landlord, the bank, a
supplier, a colleague), a calendar and one Word document. On Christmas Eve
Billie's notebooks, 1987 to 2019, came in from a bread oven: 98 passages
became 458, and a question still took 0.12 s.

Three colleagues (Theo, Marisol) and one supplier (Birchwood) had boxes of
their own and sent Neil sealed answers by `share`; the registrar bound Neil,
Theo and Marisol. Neil read and sealed on the Provider's seal page, by its
buttons.

## What held

- Withheld from answers: email addresses, a card number, a wifi password and
  an alarm code.
- A link in the pile to a file outside it was never read.
- An edited package was caught at `receive`; a package received twice was
  said to be, once.
- A passage's id is its text's: Marisol's answer cited her copy of the shop
  book, and the id was the one in Neil's own box.
- `--now` ran `coming-up`, `digest` and `decisions` as of any day.
- The door refused a cite its bite didn't serve.
- The record's chain held throughout: 126 rows, 4 sealed.

## What broke

Each was run, not guessed. **By design?** marks the ones that may be meant,
and want a decision rather than a fix.

### Privacy and secrets
1. Phone numbers aren't withheld: `ask` prints "555-0188", and `pii-audit`
   doesn't list it. (A fix is under way.)
2. `secrets-audit` flags "wifi password: …" but not "alarm code: 4417" on
   the line above it; `ask` withholds both.

### Finding things
3. The half rule on a short question is often one ordinary word: "are we
   going bankrupt" served three passages on "going"; "are you open until 9"
   served the bank's line of credit. Each says so in `lacks`. (The rule is
   Willow's; see OPEN.md.)
4. No stemming: "take over" doesn't meet "took over"; "yo-yos" is "yo" and
   "yos".
5. What a person seals can't be asked: decisions in `BOX/written/` aren't in
   the index.
6. What a person receives can't be asked: three colleagues' sealed answers
   on Neil's record, and no question finds them.
7. "How many are left" is answered from the register log before the stock
   count, and a three-week-old count comes back with nothing to say it's
   old.

### Bringing files in
8. An email with no headers is dropped, and nothing says so.
9. A calendar cut off mid-event is dropped whole, its good events with it:
   "found nothing to read".
10. A 2.4 MB file of one line is skipped, and nothing says so.
11. A file name with a zero-width space (`barn​aby.md`) is served as if
    it were `barnaby.md`. The registry refuses names that only read the
    same; the pile doesn't look.
12. A folder the box reads in place can't be brought in too, so the git
    history of a box's own repository needs a second clone.
13. A bring that found nothing leaves its `brought-in/` folder behind, and
    the same `--as` is refused after.
14. The mirrors live in the pile: remaking the pile's folder took them with
    it, and the box didn't know until the next bring.
15. `refresh` needs an archive given at `start`; a box without one rebuilds
    only by bringing again.

### Dates
16. A line is dated by the date nearest it: a TODO added today took
    yesterday's, and a count written below later moved older TODOs to its
    own day.
17. "Dec 3" on a receipt isn't read as a date.
18. Without `--now`, `digest` lists today's own lines as coming up. `todo`
    takes no `--now`.

### Pages and add-ons
19. `people` finds "Next" (from "Next: the winter one") and misses Marisol,
    Neil and Ruth.
20. `why-not` doesn't read the decisions on the record: a "no" written down
    is not why-not's answer to "why did we not".
21. A reopened "no" can't be closed: `chose --replaces` refuses a "no" row,
    and a new "no" beside it is the only way.
22. **By design?** A reopen condition is a note ("yours to check"): Neil
    reopened after one small Saturday where it said two.
23. `stale-answers` can't see what's new: a later email made a sealed
    decision wrong, and it said 0 stale, because the passages that decision
    cites hadn't changed.
24. `stale-answers` counts a sealed add-on as an approved answer.
25. A price on the command line lost its dollar sign to the shell
    (`--answer "…$22…"` became "…2…") on an append-only record, put right
    only by a row that replaces it.

### Sealing
26. **By design?** A proposal citing nothing passes the door, and is filed
    under the last bite, whose question it never used. Only the seal stops
    it.
27. An answer may say more than it cites: "6 train sets" sealed twice, once
    caught and once not, with no source for the 6.
28. Two proposals may wait to write one file, and a seal over a file
    already sealed reads the same as a first write.
29. `kernel.py out` names what waits by its hash only; the seal page is
    where its words are read.

### The seal page
30. It counts what a proposal cites ("2 passages of your folder") without
    showing them.
31. **By design?** Every decline is final; there is no "send it back".
32. In the Room view a card offers Allow and Not now; Decline is only in a
    card opened, or the List.
33. An add-on to add reads like an answer citing nothing: raw JSON, and "no
    passage of your folder".
34. Started from a shell that then closed, it stopped with nothing in its
    log.

### Policy and receiving
35. **By design?** The work base has no backup; IT re-signed the policy
    before Neil could add one.
36. **By design?** Backup keeps the box and the record, not the person's
    files (15 KB for the season), and nothing on the page says so.
37. **By design?** A package that doesn't hold still gets a `received` row
    (with its warning, exit 42).
38. **By design?** The registry names only the organisation's people: a
    supplier is always "no one this registry names".

## Decided, 2026-12-08

The seven marked **By design?**, with the owner:

| | Decided | Where |
|---|---|---|
| 22 | Keep a reopen condition the person's call, but warn when a reopen comes before it is met | Willow's `decisions` |
| 26 | A proposal citing nothing says so on purpose, and isn't filed under the last bite | Willow's kernel |
| 31 | The seal page gets "send back": a decline that carries a note to whoever proposed it; the kernel's decline stays final | the Provider's seal page |
| 35 | Backup is in the work base | here: base.json |
| 36 | Backup names the folders it leaves out | here: runtime.py backup |
| 37 | Still to talk over: keep the row as evidence, and change its word | here or Willow's `share` |
| 38 | The registrar may name a party outside the organisation | here: registry.py add --outside |

## The van: a signature on something false

Played after the season, Jan 4 to Jan 11, to see what a false signature costs.
Big Ed sells used cars on Big Jim Motors' lot, the made-up dealer of Nestor's
`demo/big_jim.py` (Nestor at `d94a5c7`). Ed registered here at row 5 as
`--outside "used car dealer"`.

1. **At the lot.** The machine drafted the van's disclosure ("one owner, never
   in a flood, 48,112 miles, clean title"), and Ed sealed it on the desk as
   verifier `ed` without checking it. From then on, the desk served it as
   verified.
2. **At the shop.** Ed signed the same words in his box and sent them to Neil.
   Neil received them ("Big Ed, outside (used car dealer)"), signed a decision
   that repeated them, sent it to the bank to draw $11,500, and forwarded
   Ed's package with it.
3. **The garage's report**, Jan 11: a salvage title (flood), and an odometer
   rolled back from 131,400.

What it showed:

39. Every check held, and every check said yes to the lie. The signatures were
    real and the chain was whole. A signature says who stands behind an
    answer. It doesn't say the answer is true, and nothing on any page says
    so.
40. `stale-answers` said 0 stale after the report came in (23 again). The
    decision cites only Ed's email, and that email hadn't changed.
41. The correction's card said "Allowing writes it to decisions/van.md", the
    same words as on the false decision's card. It never said that this
    replaces something Neil had already signed (28, now with a cost). The
    "Sign: writes X" button from the vocabulary work must say "replaces"
    when it does.
42. Neil's first correction had its own wrong date, and was signed too.
    Asking the same question again returned that signed answer word for word
    (`state: sealed`), with no passages served, so a fix can't be cited under
    the question that was answered wrong. The fix needed a reworded question.
43. Neil's false decision stays on his record, signed, for good: 7 seals, the
    chain holds. The file holds only the latest correction. Nothing marks the
    old seal "found false"; only replacing it says so.
44. The registrar revoked Ed (row 7, with the reason). `who` on Ed's package,
    and on the layer Neil forwarded, now says "but revoked at row 7 (…); the
    layer says it was signed …, by its sender's own clock". Neil's own layer
    shows nothing against him, and his key is still "steady" at the bank.
    The bank's only sign is the replacing package.
45. `send --replaces` takes a package's id, not the file. `receive` still
    says "good", not "holds".
46. On Nestor's desk, Big Jim could stop the lie being served:
    `reject` holds for every query on the car's key. He couldn't put the
    truth there. Drafting the correction onto the sealed key returned the
    sealed row, and the demo printed it as "~ draft queued", amber, showing
    the old false text. The correction was lost, and the queue stayed empty.
    (Nestor's `add_pair` returns the existing sealed row for a draft; the
    conflicting-draft check covers only a draft already there.)

## The two Marisols

Played after the van: Willow's money-hour demo (copied into play, Willow
unchanged) met the shop. Neil joins Teo Marinescu's monthly money call as
her new client; there, Marisol Archuleta, who keeps her grandmother Femia's
ofrenda, orders a wooden puzzle cube, sealed. The shop already has a
Marisol: Marisol Vega, on the register, registered at row 3 as "Marisol",
and her nephew is the registrar.

47. Neil asked his box "who is Marisol" and "what did Marisol order". Every
    answer was Marisol Vega's register lines; "on: Jun, Marisol, Neil … 8
    puzzle cube" reads like an answer to the second. The order itself is a
    received package, which no question finds (6, with a cost).
48. The registry held twice: "Marisol" was refused (bound already), and
    "marisol" as reading the same as row 3. The first refusal says "it
    doesn't say replace", and `--replace` is what a hurried registrar
    reaches for. On a copy of the registry, before the full name was
    added: `add --name Marisol --replace` moved an employee's name to an
    outside customer's key, with no reason asked for, and every package
    Marisol Vega ever sent now reads "replaced at row 8 ()".
49. Nothing in osier sends by name, so a person does: `list` shows keys cut
    to 12 characters, the names file has them whole, and Theo took the first
    name that starts "Marisol". Row 3. Marisol Vega received a decision
    about a stranger's grandmother's ofrenda, "steady", and it read fine.
50. "For" names the addressee and keeps no one out. Marisol Archuleta's box
    said `not-for-you` and printed the whole answer: a package is signed,
    not sealed shut.
51. The resend to Archuleta `--replaces` the misdirected one, and says so to
    her. Marisol Vega, who got the wrong one, is never told.
52. With Teo's minutes brought in, `people` makes one Marisol of two: "in 8
    files, 2023-03-06 to 2027-01-24". Neil's own sealed decision says
    "Marisol's puzzle cube": the ambiguity is in signed text now.

## Mistakes of the trial's own

A register log written two weeks into the future (it filled `coming-up`);
lines put in the wrong table of the generator; the `$22` above; and a
correction signed with the wrong purchase date (42), which had to be
replaced in its turn.
