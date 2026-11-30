# Theory review 9 of note 100: counting binding alternatives in grade 4's evidence (round 6, reader B)

**Verdict: fail (F1; F2 is minor).**

Round 6 does what reviews 7 and 8 asked:
- it withdraws the least-restriction criterion;
- it keeps the measured exclusions of (O), (O′), (M), (S), (S′) and the
  mixed readings;
- it records the choice of law as a pending decision with research-asks.md
  A1's four parts.

The decision record's next step has two gaps:
- It says that if the members give "the same outputs, the choice does not
  reach any decision the record takes". But the record's own landing
  places include the law's text and the renderer's pick, and the recorded
  e differs between members wherever |B| does. So that test cannot leave
  the decision moot. Nor does the note say what A4 does then.
- The options are a family with no least member and no bound on its
  members, and the plan evaluates four of them.

- **Reviewer:** this thread, reader B of round 6 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note (note
  96, note 92 C2)"; decision 2026-11-30 "Reviews run until clean (note 92
  C1, status quo kept)"; note 97's GG). Findings are measured on the
  stored work (workflow-correction.md W1). I wrote reviews 2, 4, 5 and 8.
- **Read:** reviews 7 and 8 (round 5), as the brief asks.
- **Not read:** reader A's round 6 review. No review of round 6 was on main
  when I took the number (`git pull` at `42cf07e7`: reviews 1 to 8).
- **Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md)
  at `b4403d6e`, with the side fix `42cf07e7`. I reran
  `100-measurements/pick_orders.py` from `content/grade4/procedure`.
- **Declared question:** do the note's claims follow from its inputs? In
  particular, does round 6 withdraw the criterion that picked (H), keep the
  measured exclusions, and record the choice among (H), (H⁻), (H*) and
  (H_D) correctly as a pending decision under research-asks.md A1, with (S)
  as the status quo?
- **Method:**
  - I read note 69 §1 ("When a restriction is a guard") and §4, and
    research-asks.md A1 to A4.
  - I read note 102's resolution, §§8.2, 9.2 and 10.
  - I diffed round 6 against round 5 (`ef5d6f2e..42cf07e7`).
  - I reran `pick_orders.py`.

## Checked (holds)

- **The figures.** `pick_orders.py` gives:
  - 5,329 steps;
  - `repeat_fixed` 147 and `inv_fixed` 1,142;
  - `inv_fixed_changes` 679 and `inv_variadic` 435;
  - `mixed` 125;
  - 34 types taken in both value orders.

  Every number in item 4's table and text matches. 15 against 39 lists at
  n_s = 3 is Σ n!/(n−j)! against Σ n^j.
- **The exclusions.** Each of (O), (O′), (M), (S), (S′) and the mixed
  readings fails rule 7(a) at a measured trace step, or is unbounded with
  no limit sourced outside the traces. The reasons are as in reviews 5 to
  8.
- **(H*) and (H_D) are rightly added.** Both decode every trace step: no
  trace step repeats a carrier within a `*` port, and a list of distinct
  carriers is no longer than n_s. Both are finite and both have no
  parameter.
- **The withdrawal.** The least-restriction criterion is withdrawn, with
  the reason reviews 7 and 8 gave: no text states it, and there is no
  least finite restriction. Item 4 now says no governing text ranks the
  members, and quotes note 102 res. §9.2.
- **Note 69 §1's quote.** "An offer set is legitimate if it can be
  computed from the public display and the instrument conventions alone"
  is note 69 §1's text ("When a restriction is a guard").
- **The A1 record has A1's four parts.**
  - What is decided: the law within the family.
  - Where it lands: the law's text in the conventions, `bindings.py`, and
    the renderer's pick.
  - The options: a stated family, with four named members.
  - The status quo: (S), as §4 measures it. (S) is note 102's no-decision
    row, and the record says it fails rule 7(a) at the measured steps.
- **Items 3 and 4 and §3.** They no longer claim more than the texts
  give. Item 3 still owes the symmetries, and §3 counts "the law §2 item 4
  leaves to decide".

## Findings

**F1. The plan's test of whether the choice matters cannot come out
"moot", and it does not cover the stated options.**

- The record's next step says: evaluate the members "on grade 4's own
  outputs (the selected templates, the certified families and the
  refusals under each law) … If they give the same outputs, the choice
  does not reach any decision the record takes."
- The same record says the choice lands in three places: "the law's text
  in `tools/translate.py`'s conventions, `tools/bindings.py`'s count, and
  the renderer's pick".
  - Equal selections and refusals decide none of those three.
  - The renderer still offers or refuses, say, `[x, x]` at a `*` port, and
    rules 1 to 3 then make it an act with a product, or nothing.
- The record also writes each type's e (`min_evidence`,
  `ranking_evidence`). Since m = |B|·|L| (§3), e differs between members
  at every context where |B| differs and a > 0. That covers every
  populated context of the 45 `*` types: 15 against 39 lists at n_s = 3.
  So "the same outputs" holds only if e is not counted among them, and
  then it is not the record's whole output.
- research-asks.md A4's tie exit does not end a decision. When the
  objective ties, "the pending decision becomes the objective itself …
  restarted at A1". The note does not say which exit applies. It also
  gives no objective that "grade 4's own outputs" are evaluated on (A2's
  first row).
- The options are "every restriction of (O) that is computed from the
  display and the conventions, decodes every trace step, and is finite".
  That family has no least member (round 6 says so) and no bound on its
  members. A4 evaluates every option, and the plan evaluates four named
  ones.
- **For a pass:**
  - Either restrict the options to the named members, with a reason that
    covers the rest of the family, or state the family by a parameter A4
    can range over.
  - Name the objective, or the A2 input still owed, that the evaluation
    uses.
  - Say which A4 exit follows if the members agree on selection and
    refusals while their law text, renderer pick and e still differ.

**F2 (minor). §1's bound is stated for "every law §2 item 4 leaves", but
holds only for the four named members.**

- The side fix says (O′)'s groups "are among those of every law §2 item 4
  leaves ((H), (H⁻), (H*), (H_D))". From that, the (O′) row's b is a lower
  bound on §3's.
- That holds for the four: each admits every ordered group of distinct
  carriers.
- Item 4's family is wider. Its membership conditions (computed from the
  display, decodes every trace step, finite) do not require admitting
  every (O′) group. A member may forbid distinct ordered groups that no
  trace step uses, and for such a member the (O′) b bounds nothing.
- **For a pass:** say "the four named members", or add "admits every
  ordered group of distinct carriers" to the family's definition.

## Handed on

None.
