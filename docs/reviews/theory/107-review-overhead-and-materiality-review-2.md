# Theory review 2 of note 107: review overhead and materiality (round 1, reader B)

**Verdict: fail, B1-B2.** R1's model reproduces, and R1 follows from it by
A6. But two things do not hold:
- **B1:** §1's count of minor-only failures (6 of 112) is wrong by the
  script's own definition.
- **B2:** R2 rests on A4's first exit read as "stops", which is not what
  A4 says.

S1 to S5 are side and citation items.

- **Reviewer:** reader B of round 1 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)"). The procedure followed is that decision, decision 2026-11-30
  "Reviews run until clean (note 92 C1, status quo kept)", decision
  2026-11-26 "Review findings are measured defects" (W1, note 87 R1), and
  decision 2026-11-26 "A review answers its declared question".
- **Not read:** reader A's review of note 107.
- **Reviewed:** [note 107](../../theory/107-review-overhead-and-materiality-resolution.md)
  and its scripts `92-measurements/m16.py` and
  `92-measurements/n107-minor-pass.py`, at `595b6a6c`.
- **Read against:**
  - research-asks A4 and A6;
  - workflow-correction W1;
  - note 103 (§§1, 3, 4, and `n103-two-kind.py`);
  - note 92 §2 and the M2, M3 rows;
  - note 98 §6;
  - `docs/status.md` and the three tool reviews §1 names.
- **Declared question:** does the note's derivation support R1 and R2 as
  stated? Is every figure reproducible from its scripts? Does R2 follow
  from W1's text and A4?
- **Method:** I ran both scripts at `595b6a6c` and at HEAD. I listed every
  failing theory-review subject in the history at `595b6a6c` and
  classified it by hand. I reran the model's deciding rows at seeds 1 to 5.

## Checked (holds)

- **The model is note 103's.** `run()` in `n107-minor-pass.py` is
  `n103-two-kind.py`'s `run()`, with the B branch added and N = 20,000.
  The B branch is the rule §2 states: on a round with no defect on the
  question, fix the found side items, draw new defects at rate s, and stop.
  The rates and starting points are note 103 §1's. The c* formula solves
  note 92 §2.1's I1 = P / (t_p + T + (1 − P) c) for equality.
- **§2's figures reproduce at seed 1:**
  - 18 rows;
  - 4.5 → 3.4 rounds and P 0.871 → 0.739 in the cited row;
  - P falls by 0.116 to 0.514 (the note gives 0.12 to 0.51);
  - B's I1 is lower in every row at t_p = 10 and 30;
  - c* is positive at t_p = 3 in five rows, with a largest value of 2.4.
- **R1 follows.** B beats A0 only in a small corner of the domain (t_p = 3,
  c near M3's low end). So the options are not separated, and A6's
  no-decision row keeps A0, as note 103 R1 did. R1 stands under every
  seed I ran (S2).
- **§1's other figures:**
  - the review-file counts per note;
  - `dag.py` and `durations.py` last changed on 2026-11-26;
  - the last reviews of item-compiler, gates, dag-builder and durations are
    each a fail on 2026-11-26;
  - `docs/status.md` shows ○ (not run) on grade 4's interfaces, gates,
    durations and dag;
  - note 98 §6's sentence is quoted correctly.
- **W1 is quoted correctly,** and R2's "inputs counted by W1" carries its
  reachable-input clause.

## Findings on the question

**B1. "6 of 112 fail on minor items only (by their subjects)" is not what
the subjects say.** `m16.py`'s docstring counts subjects that say "minor"
only. Its regex matches `: fail[^;]*\(minor` or `: fail on \w+ only,
minor`. That misses subjects which label every finding minor without a
parenthesis right after it, and it matches one subject with a defect on
the question. At `595b6a6c`, by their subjects:

- **Missed (minor only):**
  - `10a5b7ed`, review 11 of note 103: "fail, L1 minor";
  - `d85bb3d7`, review 20 of note 101: "fail, R1-R2 minor";
  - `aa6e0b52`, review 8 of note 97: "fail on two minor counts";
  - `e2e9a1b3`, review 5 of note 94 §1: "fail on two small corrections".
- **Matched but not minor only:** `ace50a8f`, review 33 of note 98, "fail
  on Z1 (...contradicts §1's next sentence and the claims of §§2, 4, 6)
  and Z2 (minor: ...)". Z1 is a defect on the question.

So the count by subjects is at least 9 of 112, not 6:
- the 5 correct matches (reviews 26, 28, 29 and 30 of note 98, and review
  17 of note 101);
- plus the 4 missed above.

§2's closing sentence uses the figure to say that B "would also save
little". R1 itself rests on the model, not on this count, so the rule
does not move. But a measured figure of the note does not match its
declared measurement.

**B2. R2 reads A4's first exit as a stop, but A4 restarts the work.** §3
says "Research-asks A4's first exit stops an ask when the options tie at
the operating point". R2 then has a tied note "record the count and stop,
parked". A4's text says that when the objective ties for every option at
the operating point, "the objective does not rank this decision where the
game runs. The pending decision becomes the objective itself for that
regime. That is Claude's research note ..., restarted at A1, and no ask
is sent from here." So the exit sends no ask, but it does not park the
decision. It turns the decision into research on the objective. Reviews 1
and 2 of note 106 failed a note on the same reading ("the first exit
restarts at A1 rather than deciding").

R2's parking can still be derived from W1 alone:
- no defect is shown, so no change to the stage starts;
- the decision therefore does not block the stage.

If so, the note should derive it from W1 alone, or say why A4's restart
does not apply when the tie is on every output. Then the claim that R2
follows from A4 would no longer be made. As written, the A4 premise of
§3's reading does not hold.

## Side and citation items

**S1. §1's commit shares are off by one.** At the commit that adds the
note, `m16.py` prints 291 of 402 since 2026-11-29 and 469 of 1,102 since
2026-11-23. §1 says 290 of 401 and 468 of 1,101. `595b6a6c` touches only
`docs/theory/` files, so it counts itself. §1 says "at the commit that
adds this note prints", so the figure should be the one including that
commit, or the sentence should say "before".

**S2. The cut of 2.4 and the count of "5 rows" are single-seed values.**
- For the two pooled d = 0.6 rows that set the cut, c* at t_p = 3 over
  seeds 1 to 5 is 2.34–3.17 for (2, 1) and 1.63–2.71 for (2, 3).
- For the notes 98+101 d = 0.32 row (2, 1), c* is −0.53 to 0.75. It
  changes sign, so the row count is 4 or 5 depending on the seed.

R1 holds over that whole spread. But "c under 2.4 t_r" in §2 and R1 should
read as a range of about 2.4 to 3.2, or the script should state its seed
error.

**S3. R1 names the wrong measurements.** R1 says "s, c and t_p ... measured
by M14, M15 and M3". M14 measures the defect-fix method (note 103 R2), not
t_p. t_p is M2 (note 92's table), whose t_p is still open there. The
correct pairing is s by M15, c by M3 and t_p by M2.

**S4. It is unclear what "Its one review" means.** R2 gives a tied note
"one review" that reproduces the count. Decision 2026-11-30 "Two
independent reviewers read each review round of a theory note" says each
round has two readers. R2 should say whether "one review" means one round
(two readers) or one reader. If it means one reader, it should name the
decision it amends.

**S5. The measured case is not shown to be a tie under R2's count.** Note
98 §6 says its rule changes nothing "on the record as it counts today",
which counts responses only. It also says that whether the tie holds with
bindings counted is measured on note 99's record, "and this note makes no
claim about it". That record is work in flight, which W1, and so R2's
count, includes. §3 offers note 98 as the measured case, but on R2's own
count the case's number is not shown to be zero.
