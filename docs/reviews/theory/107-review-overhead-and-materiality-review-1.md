# Theory review 1 of note 107: review overhead and materiality (round 1, reader A)

**Verdict: fail.** F1, F2 and F3 are findings on the question. Every figure
in §2 reproduces, and R1's verdict that A0 stands follows from the model.
But R2 has no derivation on the program's objective. Its one measured case
is a note that R2 would not have parked. R1's stated reason for sending
no ask names the wrong measurements. S1 to S3 are side and citation items.

- **Reviewer:** reader A, one of the two independent readers of round 1
  (decision 2026-11-30 "Two independent reviewers read each review round
  of a theory note (note 96, note 92 C2)"). This review follows that
  decision and these others:
  - 2026-11-30 "Reviews run until clean (note 92 C1, status quo kept)";
  - 2026-11-26 "Review findings are measured defects" (workflow-correction.md W1, note 87 R1);
  - 2026-11-26 "A review answers its declared question".
- **Reviewed:** [note 107](../../theory/107-review-overhead-and-materiality-resolution.md)
  as added at `595b6a6c`, with `92-measurements/m16.py` and
  `92-measurements/n107-minor-pass.py`.
- **Read:**
  - research-asks.md A2 to A6;
  - note 103 and `n103-two-kind.py`;
  - note 92 §2.1 (I1), the measurement table of §3 (M2, M3) and §4;
  - note 98 §§4 and 6;
  - workflow-correction.md W1 and the W1 decision text.
- **Not read:** reader B's review of this round.
- **Declared question:**
  - Does the note's derivation support R1 and R2 as stated?
  - Does every figure reproduce from its scripts?
  - Does R2 follow from W1's text and A4?
- **Method:**
  - I ran both scripts in a worktree at `595b6a6c`, and also on current
    main.
  - I recomputed the t_p = 3 values of c* to three decimals.
  - I listed every theory review subject that fails, and checked m16.py's
    "minor only" class against them by hand.

## Figures checked

- **§2 reproduces exactly.** The figures are:
  - rounds 4.5 → 3.4 and P 0.871 → 0.739 in the pooled row with d 0.6 and (2, 1);
  - P falls by between 0.116 and 0.514, which the note gives as "0.12 to 0.51";
  - c* is negative at t_p 10 and 30 in all 18 rows;
  - c* is positive at t_p 3 in exactly 5 rows (2.410, 1.987, 0.224, 0.894, 0.030);
  - the largest of those is 2.41, which the note gives as "2.4".
- **c* is linear in t_p.** Because c* = K − t_p, "below A0 everywhere except at
  t_p = 3 with c under 2.4" holds for every t_p ≥ 3, not only at the three
  values the script prints.
- **§1 reproduces with one exception.** The review files per note, the 112
  failing commits and their 6, and the critical-path dates and tool-review
  verdicts all match. The exception is the commit counts, which are off by
  one (S1).

## Findings on the question

**F1. R2 is not derived on the objective, and it changes two decisions'
status quo with no comparison.**

D2 is a decision about the review procedure for theory notes. That makes
it a note 92 program decision, and note 92 §2.1 says every decision of the
program cites I1 as its objective. §2 does this for D1: it states options
A0 and B, names the status quo, and evaluates both on I1.

§3 does none of this for D2. It names no options and no status quo, and
it gives no A4 evaluation. Its "Reading" argues that review time on a
tied note is spent "on a decision that changes no output now". That is a
different objective from I1, and the note does not state it. I1 counts
"artefacts accepted as done that are correct on their governing
questions", and a theory note is an artefact kind there (M2's row). A
tied note reviewed to a clean round adds to I1's numerator. A parked note
adds nothing and costs almost no time. Which of the two I1 ranks higher is
the comparison A4 asks for, and §3 does not make it.

R2 also replaces the status quo of the two review decisions the note
lists for D1. Instead of reviews until clean, with two independent readers
in each round, a tied note gets "its one review", which checks a count. No
derivation in the note compares the two.

A4's first exit does not supply the missing step:
- **The exit is about the objective.** Its text concerns the objective
  tying "for every option at the operating point", and its action is that
  "the pending decision becomes the objective itself for that regime ...
  restarted at A1". It does not park the decision.
- **The note restates it as something else.** §3 restates it as "stops
  an ask when the options tie". Then R2 applies "parked on a tie at the
  operating point" to a count of outputs, not to the objective.
- **W1 only partly supports R2.** W1 does support the half of R2 that
  says "the stage's work does not wait on the decision", because a change
  starts only on a shown defect. It does not support the half that says
  the note is not reviewed.

**F2. The measured case would not trigger R2.**

W1 requires a change to be written against a measurement. R2 changes the
review procedure, and §3's only measured case is note 98, with 36 review
files.

R2's test is "the number of stored outputs ... on which its options give
different outputs". Note 98 §4 says that on grade 4's record "Option 3
would switch the card types ... lifting it to its declared 0.5". It also
says that on the stored record at 53b6114d "option 3 would switch them
too" (`cnt.choose`, `fac.pick_side`). So the count for note 98 is not zero,
and R2 would have sent it through its review rounds as before.

§3's quote from note 98 §6, "its rule changes nothing beyond the |R_T| = 1
types", compares the chosen rule with the status quo. It does not compare
the options with one another. So the note shows no case, among the review
series §1 counts, where R2 would have parked a note and saved its rounds.

**F3. R1's reason for sending no ask names the wrong measurements.**

R1 says "s, c and t_p are this project's own process quantities, measured
by M14, M15 and M3 (note 103)". The measurements do not match:
- **M14** measures neither s nor c nor t_p. It compares patching with
  rederiving as ways to fix a defect (note 103 R2).
- **M15** measures s, but the D1 comparison does not turn on s. The script
  holds s at the measured rates, and the unseparated region is set by t_p
  and c.
- **t_p** is measured by M2, and note 92's table lists M2 as "t_p and the
  other kinds open".

With M3's lower bound of c ≥ 1 t_r and c* = K − t_p, where K is at most
5.4, B wins only at t_p below about 4.4 t_r. So the open unknown is t_p,
and R1 should name M2 and that cut, as note 103 named M15 and its 0.035
cut. The conclusion that A0 stands by A6's no-decision row is not
affected.

## Side and citation items

- **S1. The commit counts are off by one.** §1 says "at the commit that
  adds this note" m16.py prints 290 of 401 and 468 of 1,101. At
  `595b6a6c` it prints 291 of 402 and 469 of 1,102. The note's own commit
  is counted, so the figures were taken before that commit.
- **S2. "Only 6 of 112 failing rounds were minor-only" does not measure
  what it states.** R1 does not rest on this claim.
  - **The 112 are review commits, not rounds.** There are two readers per
    round.
  - **The regex gives one false positive.** It counts review 33 of note
    98, whose Z1 is a defect on the question.
  - **It misses at least three minor-only failures:**
    - 103 reader A round 6 (`10a5b7ed`, "fail, L1 minor");
    - 98 review 27 (TT1 and TT2, "both minor");
    - 97 review 8 ("fail on two minor counts").
  - **Others are arguable.** Review 5 of note 98 (a status-line label),
    review 3 of note 96 and review 5 of note 94 §1 are arguably
    minor-only too.
  - **So the count is wrong.** It is about 8 to 11 commits, not 6.
- **S3. The docstring uses c for two quantities.** `n107-minor-pass.py`
  calls the side-fix defect rate "c" ("a side fix still makes a defect
  with probability c") and also calls the later cost "c*". The note calls
  the rate s. The variable inherits its name from `n103-two-kind.py`, but
  the docstring should say s.
