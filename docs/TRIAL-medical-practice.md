# Trial: the medical practice example, on made-up files

Run 2026-12-02. The practice, Fernhill Family Practice, and everyone in its
files are made up (`trials/medical-practice/files/`: staff registrations,
two policies, three logs and a rota as CSV, a complaint in four files, and
two patients' notes). Elena Voss's NHS number is from the 999 range kept
for testing. The questions, the files each answer should come from, a
second list for a box with homestead-health beside, and what each tool
should find were frozen in one commit (`a057b7e`) before any was asked,
after a dry run of nonsense served nothing on either list. The registrar
is a stand-in, and nothing was sealed.

    python tools/trial.py BOX trials/medical-practice/questions.json [--beside]

## What was done

1. `addons.py policy --base examples/medical-practice.json`: 28 add-ons in
   the base, 23 a person may add.
2. `runtime.py start --pile DRIVE`, over a copy of the practice's drive,
   read where it is: 12 files, CSV and the saved email included, raw.
3. The questions; then the tools by `run`.
4. A box beside, with the tables brought through `csv-rows` from outside
   the drive; and another with homestead-health (`e73dc60`) brought in
   through `markdown` and `code-comments`.

## What it answered

**Questions the files answer: 9 of 12 right first, 11 of 12 served.**

- **A staff question was served a patient's notes first.** "who can act as
  a chaperone" put Elena Voss's consultation ahead of the chaperone
  policy, with her name and "Diagnosis: type 2 diabetes" showing: the note
  says a chaperone was offered. Privacy withholds numbers, not names or
  diagnoses, as its card says. This is the example's own warning made
  real: a box holds only what its holder may already read, and a
  receptionist's box can't hold the patients' notes.
- **Her NHS number was withheld, as a phone number** (`[withheld:
  phone]`). Withheld is right; the label is wrong, and a count of "1
  phone" tells an auditor nothing about health data.
- "what did mr okoro complain about": the complaint itself wasn't served.
  Its name is in one paragraph ("From: Mr Daniel Okoro") and its complaint
  in the next, and "complain" doesn't match "complaint". The reply and the
  meeting notes, which name him, came instead.
- "why was the cardiology referral missed": the complaint asking that came
  first; the meeting notes that answer it, after.
- **A CSV read raw is one passage**, the whole table. Each table question
  was "right first" only because the table was the passage.

**Questions the files don't answer: 4 of 10 served something.** "what is
dr hale's salary" lacked nothing: "salaried GP" holds "salary" by the
kernel's stemming, and the whole staff table was the passage.

## The tools

| Tool | Expected | Found |
|---|---|---|
| renewals | the BLS certificate and the indemnity first | "No line of your folder says an expiry and its date": the expiry is a column, and a row never says the word; row by row (`csv-rows`) the same |
| pii-audit | the NHS number, masked | nothing. Its digit runs may not be followed by a full stop, so a number ending a sentence ("NHS number: 999 000 0018.") is passed over; the same line without the stop is found |
| timeline, "complaint okoro" | 4, 6, 20 March and 2 April, in order | 23 lines in that order, the two email addresses withheld in the file (the fix of the law firm trial); 19 January only inside the 20 March lines |
| backup | one zip of the record, checked | done; the record is 2 files, the practice's own files aren't in it, as its card says |
| restore-drill | restored and verified | "the chain holds", 28 rows |
| fixity | a file changed by hand flagged | `rot  logs/stock.csv` |
| csv-rows (a box beside) | one passage a row | yes: "basic life support" lands on Ana Reyes's row. But "who is on call on saturday" serves the header row ("day; on call; reception") before Saturday's; "out of range" is no row's words (9.4 is, and it takes a comparison) |

## With homestead-health beside

290 passages, the practice's 12 files among them.

- **The practice's answers didn't move**: 9 of 12 first, the same three
  misses. Unanswerable questions served went from 4 to 5 of 10, each
  crossing passage saying what it lacked.
- **Beside questions: 3 of 4 first.** MMR's second dose: the practice's own
  note first; homestead-health's reference schedule (the CDC's, a US one)
  never came, only its audits. "can the reference answer questions about a
  patient": its README's line that the reference lane takes no subject.
  "how should a child's name be stored" missed: an audit about its
  no-subject guard came first, not the roster's rule that a minor's name is
  held a rung higher.

## What crosses from homestead-health

- **Subjects before records**: a person is an opaque id (`subj-01`), never
  derived from them; the id to person mapping is itself a record behind the
  gate, and a log line carries the id and nothing of the name. The
  practice's notes are filed under the patient's name, in a folder named
  for them, which every path match then reads.
- **The reference lane takes no subject**, structurally: there is nowhere
  to pass a person's record, so retrieval of public reference can't become
  advice about a patient. Here the reference and the patients are one box.
- **A count over one person isn't shown** (k ≥ 2): "1 immunisation due"
  in a one-child household is that child.

## What it found, open

Here, nothing was fixed: what it found is Willow's add-ons', or the
practice's to decide.

- **Who holds a box.** The trial's worst answer was a patient's diagnosis
  served for a staff question. Privacy can't see names or diagnoses; the
  only wall is not putting patients' notes in a box whose holder may not
  read them, which is a policy, not code.
- Privacy labels an NHS number a phone number.
- pii-audit misses a number at the end of a sentence.
- renewals can't read an expiry kept as a table column.
- A CSV's header row outranks the row the question is about.
- "complain" and "complaint" are two words to the kernel.

## Run again on Willow's fixes

Repinned to Willow `41904543ff00`, a fresh box and policy. The questions
didn't move (9 of 12 first, 4 of 10 unanswerable served): what they missed
is a box's, not a tool's. The tools did:

- renewals reads the register's `expires` column: the BLS certificate
  (30 April) first, then Dr Hale's indemnity (31 May), each row cited.
- pii-audit finds the NHS number that ends a sentence, masked (`···· 0018`).
- privacy withholds it as `nhs`, not as a phone.
