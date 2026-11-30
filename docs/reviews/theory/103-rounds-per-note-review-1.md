# Theory review 1 of note 103: why a theory note takes so many rounds (round 1, reader B)

**Verdict: fail (B1, B2, B3; B4 minor).** M13's numbers are quoted
correctly, and the model table reproduces exactly. But three claims the
note's conclusion leans on do not follow from M13 and I3:
- the branching estimate's "match" with notes 98 and 101 is an algebraic
  identity, so it is not evidence;
- A1 acts on the class of the item being fixed, but the note subtracts
  the class of the item the fix made, and on the record most side and
  citation findings were made by defect fixes;
- in I3, A1 can lower the correctness term of I1, so "at least as good
  on both terms" is not shown.

- **Reviewer:** thread "Review note 103 round 1 (reviewer B)", one of the
  two independent readers of round 1 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note (note
  96, note 92 C2)"). The procedure followed is that decision, decision
  2026-11-30 "Reviews run until clean (note 92 C1, status quo kept)", and
  decision 2026-11-26 "Review findings are measured defects" (W1).
- **Not read:** the other reader's review of round 1. Neither of us had
  pushed when I took this number.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `836610dd`, with its inputs `92-measurements/m13.py`,
  `m13-findings.csv`, `m13-computed.csv` and `rounds.py`, note 92 §2.1
  (I1) and §2.3 (I3), and the review series of notes 98 and 101 in
  `docs/reviews/theory/`.
- **Declared question:** do the note's claims follow from measurement
  M13 and the I3 model?
- **Method:** I reran `m13.py` at `836610dd` on a full clone. Its
  `--csv` output is byte for byte `m13-computed.csv`. I reran `rounds.py`'s
  `run()` at the note's inputs. I then checked the branching estimate,
  the g split and the A1 claim with
  [`103-rounds-per-note-review-1-check.py`](103-rounds-per-note-review-1-check.py),
  which reads only `m13-computed.csv` and copies `run()` with defects and
  side items kept apart.

## Checked (holds)

- **§1's figures.** m13.py at `836610dd` prints all of them: 70 reviews and
  118 findings; Chapman N of 2.0 (98), 2.0 (101), 4.0 (99) and 9.0 (100),
  with 7 found for note 100; 30 of 33 (98) and 20 of 23 (101) fix-made;
  g 0.91, 0.87 and 0.79 pooled; ι for defects 27/72 = 0.38; the median fix
  diff 56 lines; the median resubmit 1.5 minutes. The CSV has 69 defects,
  31 side, 18 citation, and no off or nondefect rows.
- **The model table.** `run(d=0.6, lam=0, iota=g, D0=X₀)` gives every cell
  (7.0, 4.5, 3.2, 2.7; 9.5, 5.6, 3.9, 3.1) and P correct 0.55 and 0.82 at
  X₀ = 3. d = 0.6 follows from the overlap: pooled over the two-reader
  rounds, 32 of 75 distinct findings were reported by both readers, and
  d/(2 − d) = 0.427 gives d = 0.60.
- **That fixes made most findings.** This holds on M13's origins alone:
  30 of 33 and 20 of 23 findings sit in text a fix added.
- **The arithmetic of §3.** 0.79 − 0.38 = 0.41, 1/0.62 ≈ 1.6,
  1/0.21 ≈ 4.8, and 1/0.09 ≈ 11.
- **A1's per-item arguments.** Deleting a side claim adds no text, and the
  rule does not rest on a side claim by definition. Each holds for a
  single item. B3 is about the series.

## Findings on the question

**B1. The branching estimate's agreement with notes 98 and 101 is an
identity, so it tests nothing (§2, §5).**
- M13's g is fix-made findings over items fixed. Each note's last
  reviewed round reported nothing, so items fixed is every distinct
  finding, T. M13's origins are only "first" (X₀) and "fix", so fix-made
  is T − X₀. Then g = (T − X₀)/T, and X₀/(1 − g) = T exactly. The check
  prints 33.00 and 23.00.
- So "and 33 were found" and "and 23 were found" are T computed back
  from T. The same goes for §5's "Two notes match it". Any series,
  under any mechanism, would match.
- Also, a Galton–Watson total with mean 33 at g = 0.91 from 3 ancestors
  has a standard deviation of about 60 (X₀g/(1 − g)³). So even an
  out-of-sample match at that g would say little.
- What M13 does show is that 30 of 33 findings were fix-made (Checked).
  The note should rest the mechanism on that, and drop the claim that
  the model is confirmed.

**B2. A1 removes the side and citation findings that fixes are made to
answer. The note subtracts the side and citation findings that fixes
make, and the two differ (§3, "A1 removes the side-claim and citation
part of g").**
- The 0.41 is split by the class of the child finding. But R1 and R2
  change only how a side or citation finding is answered, which is the
  parent's class.
- I split m13-computed.csv's distinct findings by what the fixing round
  had fixed (check, part 2):
  - Note 98: rounds that fixed only defects (8 items) made 7 defects
    and 8 side or citation findings. Rounds that fixed only side or
    citation items (8 items) made 4 side or citation findings and no
    defects. So the defect fixes made twice as many of the side and
    citation children as the side fixes did.
  - Pooled: rounds that fixed only defects (8) made 15 findings. Rounds
    that fixed only side or citation items (11) made 7.
- So most of the side and citation part of g comes from defect fixes.
  R1 and R2 do not touch those, and only R3 would. The note itself says
  whether a defect fix can be made with less new text is note 94 C9's
  open question (§3, "What is not decided here"). So R3's effect is
  unmeasured.
- So these claims do not follow from M13:
  - g falls "toward the defect part, 0.38";
  - "about X₀ / 0.62 ≈ 1.6 X₀ findings";
  - "the model gives 3 to 4 rounds".
- The 0.38 is itself a child-class rate, averaged over defect and side
  parents alike. It is not the g left after A1.
- Under A1 the measurable change is the children of side and citation
  fixes. Pooled, that is 7 children per 11 such fixes. What g remains
  depends on the defect-parent rate, which M13 measures only roughly (8
  pure-defect rounds, all in note 98).

**B3. "A1 is at least as good as A0 on both terms of I1" is not shown,
and under I3 with M13's rates the correctness term falls (§3).**
- *The note's model.* The run behind "P correct 0.55 → 0.82" puts every
  class into D₀ and ι (λ = 0). So its P correct is the chance that no
  finding of any class is left. I1's numerator counts artefacts "correct
  on their governing questions", and side and citation items are not
  defects on the question. So that figure is not I1's correctness term.
- *Shorter series, fewer reads.* Under I3 with review until clean, a side
  item that is found fails its round. The next round re-reads the whole
  note, so any defect still in it gets another chance to be found. A1
  removes the side children of side fixes, so it ends some series
  earlier. On the record, side fixes rarely made defects: 1 of 7 pooled
  children, and 0 of 4 in note 98. So A1 buys little there, and it loses
  re-reads.
- *The check's numbers.* I copied `run()` with the two kinds kept apart
  (check, part 3) and gave A1 no children from side or citation fixes.
  The table gives rounds, then P(no defect on the question accepted),
  then time in t_r.

  | Child rates | D₀, N₀ | A0 | A1 |
  |---|---|---|---|
  | Pooled split | 2, 1 | 5.0, 0.868, 12.5 | 3.6, 0.846, 8.9 |
  | Pooled split | 4, 1 | 6.4, 0.865, 17.3 | 4.8, 0.831, 12.6 |
  | Note 98's one-class rounds | 2, 1 | 14.4, 0.898, 42.8 | 11.5, 0.772, 31.8 |
  | Note 98's one-class rounds | 4, 1 | 20.6, 0.907, 69.7 | 17.3, 0.755, 52.9 |

- *Reading the table.* A1 is faster in every row, and less correct in
  every row. In note 98's rates it also stays far from 3 to 4 rounds
  (B2). The split is rough, since mixed rounds are shared out by the
  pure-round rates. But the direction holds wherever side fixes make
  few defects, and that is what the record shows.
- *What this means for the decision.* A1 against A0 is a trade-off on
  I1's two terms, not a dominance. Deciding it needs I1's rate, which
  takes t_p and I4 (the later cost of an accepted defect, M3). The note
  gives neither.
- *The exit.* So "the derivation separates the options, so no ask is
  sent (A4, second exit)" is not yet earned. A4 has to be run on the
  rate. It may still separate in A1's favour, since the time saved is
  large, but the note has to show that.

**B4 (minor). X₀ is used in two senses, and one causal sentence
overreaches (§2).**
- §2 sets X₀ = 3 for notes 98 and 101, which counts round-1 findings of
  every class. The next paragraph says "X₀ is 2 to 9", which is §1's
  Chapman count of defects only. §3's "P correct 0.55 → 0.82 at X₀ = 3"
  uses the first sense.
- "This understates the observed 13 to 19 rounds, because it uses the
  pooled g." At the notes' own g, `run()` gives 9.8 rounds (g = 0.87)
  and 12.6 rounds (g = 0.91) at X₀ = 3. That is still below the 12 and
  18 reviewed rounds of notes 101 and 98. So pooling explains only part
  of the gap.

## Handed on

None.
