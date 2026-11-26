# 79. Where a column digit is committed, and what a mis-drop costs

**Status:** research (Claude, 2026-11-26); revised after [review 1](../reviews/theory/79-column-digits-and-slips-review-1.md) (W1–W5) and [review 2](../reviews/theory/79-column-digits-and-slips-review-2.md) (X1–X3). The results in §§2–5 await re-review. Governs: the template and layout for a step whose product the written method writes at a place (note 15 §7.18 rules 8, 10, 11); the slip term s of drag against entry. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

2026-11-26. Claude's research. Procedure only. Opened from note 78 §8
(review 5 U6) so that the two questions note 78 cannot settle have an
owner and are worked now.

**The questions.**

- **Q1 (fit to the written form).** A column method writes each digit of
  its answer at a place: the ones digit of a column sum under that
  column, a carry above the next one. Grade 4 commits those digits on a
  number board placed apart from the numbers, and the answer is then
  read off. Should the commit instead be made **at the place**?
- **Q2 (slips).** Rule 8's able law has s = 0, so a mis-drop costs
  nothing in the selection. What is s for a drag and for a typed digit,
  for 9- to 10-year-olds, and does it change drag against entry?

## 1. Measured on main, 2026-11-26

All by script on `content/grade4/procedure/` (bank traces,
`translation.json`):

- **The traces already place the digits.** `pv.split` writes each number
  "in the place-value chart, one digit per place" (result: the digits by
  place), and `pv.compose` reads the answer "off the chart". In between,
  the step reasons say where each product goes ("keep the 0 in the
  tens", "the 1 ten of 10 goes to the hundreds").
- **The place is computable from the stored inputs**, without reading
  the reasons. Follow a step's inputs back to `pv.split` components
  (`step:sX#k` is place k). A step whose inputs all come from one place
  has that place, and `pv.tens` (the carry) has the place one up. On
  the bank this gives a place to 53 of 54 `pv.ones`, 53 of 53 `pv.tens`,
  42 of 43 `pv.bring_down`, 58 of 63 `sub.lend` and 62 of 62
  `pv.add_ten` steps.
- **Which products are written digits is computable too.** The inputs of
  `pv.compose` are the digits read off the chart. On the bank they come
  from ten number-board types (`add.fact` 101 times, `pv.zero_out` 97,
  `pv.all_zero` 64, `div.qdigit` 61, `sub.fact` 60, `pv.ones` 53,
  `pv.bring_down` 39, `sub.self` 14, `pv.digit_up` 13, `pv.tens` 1) and
  `copy` (88, slot-fill). So 503 commits on the bank's traces put an
  answer digit on a board, not at its place.
- **The layout has no places.** All 108 families take the neutral rack
  (TRANSLATE.md §5): givens as cards in public order and "an empty,
  unlabelled place for each product". The chart the traces write into
  is not on the screen, except as the `pv.split` chart-field.

So the common-sense failure of note 78 §6 item 4 has a precise source.
The traces carry a place for every column digit, and both the layout
(rule 10) and the template (rule 11) ignore it.

## 2. Result: the digit is committed at its place (rule 10; review 1 W1)

Rule 10 (note 15 §7.18) requires the initial layout to reserve empty
places for products, to "carry the same object forward", and to keep
given relations "where a method uses them". In these families the method
writes each number into a chart (`pv.split`), puts digits at places, and
reads the answer "off the chart" (`pv.compose`). The chart's places are
therefore a relation the method uses, and the chart is the object it
carries forward. A neutral rack with "an empty, unlabelled place for
each product" drops both.

So, for a step whose product has a computed place (§1), the reserved
place of that product is that cell of the chart, and the commit is made
there. This is **required by rule 10**, not a candidate.

**Finding against grade 4.** Its selected layout, the neutral rack for
all 108 families (TRANSLATE.md §5), fails rule 10 for every family whose
traces use `pv.split` and `pv.compose`. This is a finding for the grade
4 translation review and for grade4-tools, which builds the layout
candidates. A chart layout has to be added to the menu for those
families.

**The template at the place, for every occurrence (review 2 X3).** Rule
7(d) allows one template per step type in every occurrence. Four of the
ten digit types also occur outside chart traces on the bank: `add.fact`
72 times, `sub.fact` 58, `div.qdigit` 16 and `sub.self` 13. So the
template has to serve both kinds of occurrence.

`slot-fill` (TRANSLATE.md §1: pick one value shown, drop it on "the slot
the step fills") does this with a tray of the type's recorded results
R_T (note 78 §7.1). Its destination is the chart cell where the product
has a computed place, and a rack place where it has none. It is one drag,
with ranking e = 1 − 1/|R_T| under note 78 rule 4, the same as the
type-sized board. A field typed at the slot is the entry alternative.
Rule 11 ranks drags first, so:

> **Every step type whose product has a computed place at any occurrence
> takes `slot-fill` with an R_T tray, in every occurrence.** On the bank
> that is the ten types of §1: `add.fact`, `pv.zero_out`, `pv.all_zero`,
> `div.qdigit`, `sub.fact`, `pv.ones`, `pv.bring_down`, `sub.self`,
> `pv.digit_up` and `pv.tens`.

This covers `add.fact`. Where a column sum is below 10, it is itself the
digit (101 of its commits feed `pv.compose`), and it is dropped in its
cell. Where it is 10 or more, it has no place and is dropped in a rack
place, and `pv.ones` and `pv.tens` put its digits in their cells. Types
with one recorded result (`pv.all_zero`, `pv.zero_out`, `sub.self`) have
a one-tile tray, which rule 8 makes infeasible (e = 0), as note 78 rule 5
does for a one-detent board. They take the field at the slot, the next
template under rule 11. Rule 8 and the decision of 2026-11-24 agree: the
interface puts nothing in the chart that the player did not commit.

## 3. Result: the place labels are part of a declared template (W2)

The chart-field that `pv.split` already uses shows a chart with labelled
places. Its place structure is part of a declared field template (rule
6; rule 7(c): every shown thing has a declared origin), not a given and
not a reader. The place labels carry no value that any step computes, so
they are not readers in note 43 Q1's sense. Rule 10's test ("nothing
labelled that the player must infer") is not in play, because the player
does not infer a digit's place (§4). The chart layout of §2 uses the same
declared chart.

## 4. Result: the place is a consequence of the step (W3)

§7.16 makes the trace decide what the interface poses, and §7.15 item 6
says "choosing where to apply an operation is a separate step". The
traces have no placement step, and §1 shows the place is a function of
the step's inputs. So the place follows from the step, and the drop
target is the one computed cell.

If a careful teacher holds that placing the digit is work a learner can
get wrong (misaligned columns are a known error), the remedy is a
trace-review finding that adds a placement step to the traces. The cell
then becomes the player's choice under the same rules. That decision
belongs to the trace review, not to the interface or to this note.

**Whether 15 is written at all (W5).** By hand, a child writes 5 and
carries 1 without writing 15 anywhere. The trace commits 15 because
`add.fact` is a step, and every step is committed (§7.17 item 4).
Whether `add.fact`'s result is a written or a mental product in a column
method is a question for the grade 4 trace review. §2 fixes the template
`add.fact` takes in either case. The trace review decides only whether a
commit of 15 stays on the trace.

## 5. Slips: what they can change, per template (W4; review 2 X1, X2)

Rule 11 ranks "most types assigned a drag" before evidence. So a slip
rate s can change the choice between drag and entry only by making a
drag infeasible under rule 8, which needs e ≤ 0, that is s ≥ 1 − g.
Every tray and board here has g at most 1/2 (two values), so s would have
to reach 1/2.

**What the source measures.** Inkpen, Booth & Klawe (UBC TR-96-20; the
study reported in Inkpen 2001, *ACM TOCHI* 8(1)) tested 68 children aged
9 to 13 on source and target boxes of 32 or 64 px. It counts two kinds of
error, and **neither is a wrong response committed**:

- a **pickup error** misses the source, and the child tries again;
- a **drop error** misses the target into empty space, and the trial
  continues until a drop succeeds.

The paper's overall "approximately 15% of the trials" lumps both kinds
and both styles, so it is not a slip rate. For drag, the drop errors
average 4.25 per child for girls and 3.73 for boys. Over 64 trials per
style, which the paper implies but does not state as the unit, that is
about 6.6% and 5.8% of trials.

**A bound at 44 px.** It follows from two premises:

1. Errors do not rise as the target grows. Hourcade, Bederson, Druin &
   Guimbretière (2004), "Differences in pointing task performance
   between preschool children and adults using mice", *ACM TOCHI*
   11(4), report children's accuracy by target size. Fitts-law work
   generally finds the same.
2. The two target sizes had equal trials, as the design gives.

Then the rate at 32 px is at most twice the pooled rate. So the drag
drop-error rate at any size at least as large as 32 px is at most about
13% (twice 6.6%, girls). This holds only if 44 CSS px is physically at
least as large as Inkpen's 32 px. Neither source gives the physical
size, so **that premise is open**.

**Which error is s depends on the template.**

- **Number board** (note 78): a missed drop lands on a neighbouring
  detent and commits a wrong number. Drop errors map to s, so s is at
  most about 13% under the bound.
- **`slot-fill` with one destination cell** (§2): a missed drop lands on
  nothing and is retried, so s from drops is about 0. The slip that
  commits a wrong value is a mis-pick of a neighbouring tile, which is
  Inkpen's pickup error, about 14 to 17% per trial on the same unit
  assumption. That holds unless the template lets the player see the
  picked tile and put it back before dropping. TRANSLATE.md §1 should
  declare which, and if it allows that, s from picks is about 0 as well.
- **Field**: s is the typing-slip rate, which this source does not
  measure.

Each of these is far below 1/2. So **under the current rules no sourced
slip rate changes which template is selected.** s changes only the e
reported for each commit and the time cost of retries in the durations
box. Donker & Reitsma (2007, *Interacting with Computers* 19(2)) studied
Kindergarten 2 and Grade 1 children, so their figures do not fit.

Whether rule 11 *should* weigh slips, putting drag first even where it
errs more, is a question about rule 11's order. Note 78 §6 item 3 names
it, and nothing here changes it.

## 6. What stays open

- **The physical-size premise of §5's bound** (is 44 CSS px on the
  game's displays at least Inkpen's 32 px?). This premise is needed only
  for the reported e and the retry time. If no source settles it, it
  becomes a research ask built by `procedure/ask.py`.
- **Whether `slot-fill` lets the player put a picked tile back** before
  dropping. TRANSLATE.md §1 declares it, and it decides which s applies
  (§5).
- **Time before practice**, which KLM does not model and rule 11 does not
  price.

Passed to others: the rack's rule-10 failure (grade 4 translation review,
grade4-tools); whether `add.fact` is a written product in column methods,
and whether placing a digit is a step (grade 4 trace review).
