# Theory review: note 77, a two-way test on one feature is one unit (review 4)

**Verdict: fail, one small finding.** Rule 3's construction now follows
review 3 O1 and is right for every unit whose decision shows more than one
outcome on the bank. It gives no separating anchor for a unit whose
decision shows one outcome on the whole bank, and rule 4 then leaves that
unit with no admissible gate (S1). Two corrections (S2, S3). Reviewer: the
thread that wrote reviews 1 to 3, not note 77 (CLAUDE.md rule 3,
workflow-correction.md W8). Reviewed at `2046e86`
([note 77](../../theory/77-two-way-decisions-are-one-unit-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- Rule 3 (steps 1 and 2) and rule 4 against note 15 §7.3 step 4, §7.15
  item 5 (a unit no gate's route calls is not a node), §7.18 rule 12;
  note 38 C4; `procedure/construct.py` `anchor_order`; the grade 4
  certificates (`content/grade4/procedure/certificates/`: 98 enumerated,
  10 by proof over cells).
- By script on `2046e86`, with the proposed key simulated as in reviews
  2 and 3: for the three families review 3 found giving both outcomes but
  not isolating the unit, the family generator was drawn 20,000 times and
  each isolating trace's outcomes recorded (step 1 exactly). Every
  rule-1 unit's outcomes on the bank were counted.

## Review 3's finding

| Finding | Status | Where |
|---|---|---|
| O1 rule 3 had no construction for sampled anchors | Resolved, except S1 | Rule 3 steps 1 and 2 |

## Common-sense look (would a careful designer ship this?)

Yes. Carry and no carry become one lesson that shows both cases, which is
how the skill is taught by hand; a lesson that only ever showed "carry"
for a node called "decide to carry" would not be shipped. The anchor
rule makes the lesson's items show both cases. Nothing in the result
looks wrong once S1 is fixed.

## Findings

**S1 (one outcome on the whole bank). Must fix.** Step 2's Θ is "the set
of input tuples the decision takes on the bank's traces", which "by
definition gives every outcome on the bank". Two rule-1 units have one
outcome on the bank: `cnt.decide_keep` (3 instances, all "keep it"; its
sibling `cnt.decide_try_again` is unused) and `card.decide_places_free`
(2 instances, all "no longer binds"; no sibling). Their step-2 family
gives one outcome, so the constant responder passes their anchor, and
rule 4 says such an item "is not evidence for the decision unit and
cannot be its gate". The note then promises a separating anchor it
cannot build, and leaves two units that are atoms (they need an anchor)
but can have no gate. Say which applies, for example: where the
production's bounds are finite (both units' are: comparison signs), step
2's Θ is the bank's input tuples together with every input in bounds,
which gives every outcome `run` can return; where they are not finite
and the bank shows one outcome, the decision is constant on the sampled
domain, so it is committed on the trace but is not a unit (as §7.15 item
13 treats a choice no admissible state can give a rival). Either is
computable; the note must pick one with its reason.

**S2 (the step-1 count). Correction.** The note says that of the 10
sampled one-outcome anchors "only 3 … pass step 1; the other 7 move on",
citing review 3. Review 3 counted families that gave every outcome and
isolated the unit in every draw; it did not compute step 1, which
restricts to isolating parameters first. Computed: `factors` passes step
1 (of 19,610 isolating traces, 14,271 show both outcomes), while
`mixed_sum_test` (1,106 isolating traces, all "keep") and `mixed_sub`
(6,628, all "no trade") fail it. So 4 pass, 6 move on, on these draws.

**S3 (certificates by proof). Correction.** "Both steps compute on what
is stored" holds for an enumerated Θ. Ten grade 4 families are certified
by proof over cells, among them `dec_closest`, `estimate_total` and
`closest_left`, which are sampled anchors here. For those, restricting Θ
to the parameters where the unit is isolated is not read off an
enumeration; it needs a per-cell argument, which rule 12 allows but no
function produces. Say that step 1 applies to an enumerated certificate
(or to cells whose proof states the trace's atoms), and otherwise the
construction goes on to the next row.

## The rule after the fix

With S1 settled, rules 1 to 5 can be adopted.
