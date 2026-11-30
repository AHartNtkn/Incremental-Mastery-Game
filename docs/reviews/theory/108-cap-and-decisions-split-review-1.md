# Theory review 1 of note 108: a cap on workflow notes, and splitting decisions.md (round 1, reader B)

**Verdict: fail, B1.** D3 follows from §1 and W1. Every figure that
`m17.py` prints reproduces. The critical-path claims match `docs/status.md`
and `verify.py`. But §1's hand classing of M5's 38 rows is wrong. D4 rests
on that classing, and R2 names a trigger that the uncounted rows bear on.
S1 and S2 are side items.

- **Reviewer:** reader B of round 1 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)"). The procedure followed is that decision, decision 2026-11-30
  "Reviews run until clean (note 92 C1, status quo kept)", decision
  2026-11-26 "Review findings are measured defects" (W1, note 87 R1), and
  decision 2026-11-26 "A review answers its declared question".
- **Not read:** reader A's review of note 108.
- **Reviewed:** [note 108](../../theory/108-cap-and-decisions-split-resolution.md)
  at `7c7dc210`, with `92-measurements/m17.py`. Neither file has changed
  since.
- **Read against:**
  - workflow-correction.md W1 in full;
  - research-asks A4 and A6;
  - note 92 §2.1;
  - `docs/decisions.md` at `1099dd28`;
  - `docs/status.md` at `1099dd28`, and `procedure/verify.py` run now;
  - the 38 M5 rows in their review files.
- **Declared question:**
  - Do D3 and D4 follow from the measurements and W1?
  - Does every figure reproduce?
  - Do the critical-path claims match the repo?
- **Method:**
  - I ran `m17.py 1099dd28`.
  - I read each of the 38 misread-rule and two-versions rows in
    `m5-kinds.csv` at its finding in the review file. Where the review
    file's first hit for a label was a status-table row, I used the
    finding's own heading.
  - I listed the 94 entries in `decisions.md` that carry a **Licenses:**
    line.
  - I ran `verify.py`.

## Checked (holds)

- **`m17.py 1099dd28` reproduces every printed figure.**
  - The theory-only commits come to 311 = 131 + 177 + 3.
  - Notes 98, 100, 101 and 104 account for 150 of the 177 other-note
    commits.
  - `decisions.md` has 211 entries, 94 with a **Licenses:** line, and
    343,178 bytes.
  - M5 has 38 rows of the two kinds, and the script's text match flags 4.
  - The META set matches the index: the notes on the workflow itself.
- **The critical path matches the repo.**
  - `status.md` at `1099dd28` shows grade 4's types, certify, rank and
    record as ✱ (stale).
  - It shows interfaces, gates, durations and dag as ○ (not run).
  - `verify.py` now gives the same picture: 0 errors, the four stages
    stale and the four never run.
- **The open tool verdicts do not contradict "waits on an input, not on a
  thread".**
  - dag-builder's last review (3) fails "on W3 alone", meaning not run on
    the path.
  - `durations.py` changed at `dada0110`, ten minutes after the review
    that failed it (`2884e6a3`).
  - So both of those fails turn on running on the path, which needs the
    upstream outputs.
- **D3 follows.**
  - The objective is taken from the audit, and §2 says why I1 does not
    rank the chain's work.
  - The cap can only act through thread time on the chain.
  - At the operating point that the repo and the reports show, the chain
    waits on compute and on upstream outputs.
  - W1 starts no change without a shown defect, and §5 states the claim's
    short shelf life as a residual.

## Findings on the question

**B1. Four of M5's 38 rows involve `decisions.md`, not one.** §1 says
"one of the 38 is a defect located in `decisions.md`" (trace review 6 of
Book I, M4). It says the other 37 "misread or duplicate a note,
`productions.py`, a stage file or a note's own text". It also says the
script's 4 flags are entries "cited as sources read". On reading each
finding, the rows fall as follows.

**Located in `decisions.md` (two-versions):**
- **Trace review 6 (Book I), M4,** as §1 says. The script does not flag
  this row: its regex matches the first "M4" in the file, which is a
  status-table row about review 5's M4.
- **Note 88 review 6, AB4.** This is one of the script's flags, and it is
  not a source citation. Its list of live versions of the withdrawn
  result names two places in `decisions.md` that need a banner or a
  strike:
  - "`docs/decisions.md` 2026-11-27 'Still open. The monument share φ and
    sizes D_j'";
  - "the 2026-11-26 entry's '(k, D_j)'".

**A worker misread or missed a `decisions.md` entry:**
- **Note 88 review 9, AE1.**
  - The note's amendment rules out a searched price as "the kind of
    picked number Anthony ruled out".
  - The review quotes the rule "as recorded (decisions.md, the 2026-11-26
    coin entry)": "trial and error is not a calculation".
  - It finds the amendment's reading wrong. That is a misread of a
    `decisions.md` entry.
- **Game review 19, finding 1.** This is a script flag, and it too is not
  a source citation.
  - "Monuments follow struck Rule M′; the decision in force is Rule M″."
  - "In decisions.md (Rule M bullet, and the 2026-11-27 entry's
    'Monuments' bullet), p = 0 is struck."
  - The code missed the entry in force.

**Why this is a defect on the question:**
- **D4's derivation** rests on "one defect located in `decisions.md`
  among M5's 623 findings". The count is two, and P would not change
  either one: both are stale entry text, which would move with its entry.
- **R2's reopening trigger** is "a finding that a worker missed or
  misread a decisions.md entry because of how the file is laid out".
  AE1 and game review 19's finding 1 are findings that a worker missed or
  misread an entry. The note neither counts them nor says whether layout
  caused them.
- **What the record suggests.** It points to "not because of layout":
  - game review 19 notes that the decision landed 27 seconds before the
    reviewed commit, so the work was in flight;
  - AE1 is a misreading of what the entry says.

  If so, D4 may stand. But §1's measurement and §3's derivation must
  class these rows and show that, rather than assert one row and 37
  others.

## Side items

**S1. "Eight decisions" leaves out note 94's C9.** The theory index row
for note 94 gives both "C3 decided 2026-11-30" and "C9: F0 stands". C9 is
a ninth workflow decision settled since 2026-11-26, and it kept the
status quo. The count of three that changed is not affected.

**S2. "Mostly rules a worker must follow" is not measured.** §3 says
this of the 94 **Licenses:** entries. Listing them shows a mix:
- **Rules a worker follows,** such as "Long stages keep finished units
  and do not lock the tree" and "A lesson item allows three tries at
  each commit site".
- **Per-change justifications that bind no one later,** such as
  "Book I: trace review 11 applied", "Book I: the legacy build is
  retired", and "CI pins Julia 1.10.5" (superseded by "CI pins Julia
  1.10.14").

The argument that there is "no clean line" is secondary to W1, but
"mostly" should be counted or dropped.
