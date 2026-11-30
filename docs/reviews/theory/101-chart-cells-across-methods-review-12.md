# Theory review 12 of note 101: chart cells across an instance's methods (round 8, reader A)

**Verdict: fail (M1; M2 and M3 are minor).** Round 8 settles the locate
term soundly, and Rule K per play on copies follows on the bank. But the
step that selects C″ over O2′, "rule 11's tie-break", does not separate
them. Rule 11's canonical encoding, as `procedure/construct.py` implements
it, holds each type's mode and template and each family's layout id. It
holds no cell assignment or count, so the two cell rules encode
identically. The ordering the note takes from note 35 is note 35's order
of gate realizations, and it starts with constructor count, not length.
Under the adopted model C″ and O2′ tie on every priced term. So the cell
dimension is not decided by the cited text.

- **Reviewer:** thread "Review note 101 round 1 (reviewer A)", one of the
  two independent readers of round 8 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean" and decision 2026-11-26 "Review findings are measured defects".
- **Read:** reviews 1 to 11. My review 11 read round 7, and it was pushed
  just after round 8 landed. Its L1 and L2 are taken up below where round
  8 bears on them.
- **Not read:** the other reader's review of round 8. There was none on
  main when I pulled to take a number.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `918d60e1`. `measure.py` is unchanged since round 6, and its table
  was reproduced in review 9.
- **Declared question:** do the note's claims follow from its inputs, and
  does the cited text give the rule (C″ by rule 11's tie-break, Rule K per
  play on copies, `mul_then_add` open)?
- **Method:**
  - I read the round 7 to round 8 diff, §§4–7 in full, note 78 §2 (L) and
    §4, note 80 §3.1, note 81 §§2–3, note 35's ordering sentence, and
    rule 11's tie-break.
  - I read `procedure/construct.py` `_code` and `joint_best`, which
    implement rule 11's selection and its tie-break.
  - I checked grade 4's selected templates in `translation.json`.

## Checked (holds)

- **The locate term is settled from the adopted results.**
  - Note 80 §3.1 counts responses only.
  - The record bears out note 81's carry case: `pv.ones` takes
    `tile-to-cell` and `pv.tens` takes `number-board`.
  - That rests on note 80's n_t + r = 11 tie, which rule 6 leaves to note
    81's carrier count.
  - Pricing the tray's drop on its cell adds at least one item to the tray
    at every `pv.ones` commit and none to the board. Rule 6 would then
    make the tray infeasible for `pv.ones`, which reverses the adopted
    case, as §7 says.
  - Note 78 §4 also bounds L by searching a board's detents, which are
    responses. So the adopted computations all instantiate L as response
    search. That is a settlement from the results (CLAUDE.md "How to
    settle an open question", step 2), not from recency.
- **Rule K per play on copies.**
  - Seven families take instance keys: `angle_missing`, `equiv_test`,
    `larger_perimeter` and `sum_times`, plus `closest_left`,
    `estimate_total` and `rect_perimeter_units`.
  - `measure.py` gives "copies only: O5 dominates" for all seven, occurrence
    by occurrence. That implies dominance per play.
  - `mul_then_add` is mixed per play, one copy each way between the two
    methods of MCAS-2025-29a, and keeps trace keys.
  - Review 11's L2 (a cells-only strict saving) no longer applies,
    because the cells clause is gone.
- **C″ dominates O1.** C″ gives the same cells as O1 on every problem O1
  builds, and it builds the other four.

## Findings on the question

**M1. Rule 11's tie-break does not separate C″ from O2′. Its canonical
encoding holds no cells, and note 35's order is not that encoding's
order.**

- §7: "Rule 11 settles a tie between builds by the 'least canonical
  encoding of the whole tuple'. The project orders canonical encodings by
  length, then lexicographically (note 35). … a chart under C″ is encoded
  in no more cells. … So the tie-break selects C″."
- **What rule 11's tuple and encoding are.** `procedure/construct.py`
  implements rule 11's joint selection (`joint_best`: "The least joint
  build under _score, ties by _code"). Its encoding is
  `_code(tys, lays)`. That is a JSON list of each step type's
  `[mode, template]` and each family's layout `id`.
  - The chart's cells are not in it. They are a count derived afterwards
    by `Tally` and the cell rule.
  - So a build under C″ and the same build under O2′ have the same code,
    and the tie-break cannot tell them apart.
  - Round 4 said the same: "grade 4's translate stage encodes templates
    and layout ids, not cell assignments, so it has no encoding to break
    this with". Round 8 does not say what changed.
- **Note 35's order.** Note 35 orders "realizations by constructor count,
  then by the length and lexicographic order of a canonical encoding of
  the derivation and its realization". That is its rule for choosing a
  least gate realization from the registry. It is not rule 11's encoding
  of a build. Even taken as an analogy, it starts with constructor count,
  which the note leaves out.
- **What the comparison is, then.** Under the adopted model, C″ and O2′
  draw the same responses and commits, so they tie on every priced term.
  Both build the four refused problems, so both dominate O1. Nothing
  cited orders them.
  - C″ does agree with O1 on every problem O1 builds today, and O2′ does
    not: it splits the 114 shared cells, including those in the 9
    problems that build. That would be a reason only if some text
    prefers the option that changes least where the status quo runs.
    The note cites none.
- **For a pass:**
  - Either give a sourced ground that orders C″ and O2′, such as one that
    makes the cells part of rule 11's encoded tuple, with the change to
    `_code` that would need a decision, or a stated least-change rule
    with its source.
  - Or record the cell dimension as tied under the adopted model (A4's
    first exit for that dimension), and say what runs.
  - Drop the note 35 citation, or quote it as written.

**M2 (minor). `mul_then_add`'s open input is now named as the method mix,
but the note does not say whether any permitted source can supply it.**

- §7: "Which is better depends on how often each play is drawn, the
  instance's draw over Θ and the method mix. That input is not fixed,
  which is research-asks.md A2's exit, so no ask is built on it."
- This takes up review 10 Z2 and my review 11 L1, and Rule K's unit and
  `measure.py` now agree.
- But the method mix is which stored method players follow. That is
  player behaviour, which a research ask may not take up (CLAUDE.md rule
  9: no learner data or experiments).
- A2's exit says to settle the input first and return. If no permitted
  source can settle it, the family's trace keys are the standing answer,
  not a wait.
- **For a pass:** say which source could fix the method mix, or record
  that none can, and that trace keys stand for `mul_then_add` until the
  traces change.

**M3 (minor). The conflict over L is settled, but §5 does not banner the
text it settles against.**

- CLAUDE.md "How to settle an open question", step 2: "record it where
  the conflict lives … editing the earlier text to point at the
  resolution".
- The conflicting text is note 78 §2's "L is the time to locate the
  destination". §5 lists a banner only for note 79 §2.2.
- **For a pass:** add to §5 a banner on note 78 §2's L, pointing to §7's
  reading of it as response search.
