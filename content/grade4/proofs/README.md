# Grade 4: parameter certificates by proof

2026-11-26. Rule 12 of note 15 §7.18 certifies a family over its whole
parameter set Θ, the support of its draw. `procedure/tools/certify.py`
enumerates the support when it has at most 2,000,000 choice paths per
argument combination, or more when it is run with a larger `--limit`. A
family whose support is too large for that is certified here by a proof
in the cell format of the
[resolution of problem 38 §6](../../../docs/theory/38-hands-on-task-resolution.md#6-certification-across-the-generator-t6).
Sampling never certifies a family.

## What a certificate must establish

A family certificate records three things over Θ (`certify.py`,
`run_instance`):

1. **Every worked solution can be written, and its answer is right.** The
   solver completes at every instance, and the family's checker accepts
   the last result of every trace.
2. **The least evidence of every (step type, template) pair.** This is
   e = 1 − a/m at every commit, as `tools/translate.py` counts m and a.
3. **The largest whole-number result of every step type.** The number
   board must reach it.

**Lemma 0 (step-checking).** `Trace.step` (`tools/teacher.py`) checks
every step as it is written. It checks the production's `in_bounds`, then
runs the production (or checks the given result). For a decision it
checks that the result is the option the production's key picks, and
that the result is among the options. It raises otherwise. So a trace
that a solver completes is step-checked throughout. Item 1 therefore
comes down to two things: every step call receives inputs inside its
production's bounds (with, for a decision, the key whose pick is the
production's result), and the solver's own control flow cannot fail. The
family proofs show both. The bounds they rely on are finite tables of
input tuples, and `tools/prove.py` runs every tuple through the
production itself.

## Format

Each family file:

- **Θ and the cells.** The cells are the combinations of the draw's
  declared arguments. Their union is Θ by definition of the support. Where
  two combinations can give the same instance, they agree on it, because
  the solver reads only the givens.
- **Totality and correctness** (item 1). The proof is by the lemmas in
  [lemmas.md](lemmas.md) together with the family's own steps.
- **Observations** (items 2 and 3). The proof shows, for every pair, one
  of these. Either the pair's response count is a function of the cell
  alone, so the count law evaluated at the cell's representative gives
  its exact value, and every other replay of the cell must agree. Or it gives a lower
  bound on e that holds over Θ. Or it shows the least over Θ exactly and
  names a witness that attains it (`attained`). In every case it gives an
  upper bound on
  every whole-number result.

`tools/prove.py` does the mechanical part of each proof:

- It checks the finite tables.
- It replays every cell. For each cell it replays the draw's least and
  greatest instance, a fixed sample of 400 instances, any witnesses the
  proof names (instances it argues reach an edge case) and the sampled
  problems in the cell. A replay writes and step-checks every worked
  solution, as `certify.py` does.
- It checks that the step types the replays reach are exactly the types
  the proof names, no more and no fewer.
- It checks that every bound the proof states is at least 0.5, the
  premise of the argument below.
- It writes `procedure/certificates/<family>.json` with
  `"method": "proof"`.

A replay can refute a proof but never sets a value. It refutes the proof
if:

- it fails;
- it goes below a bound or a least value the proof claims;
- no replay attains a least value the proof claims is attained;
- it goes above a largest result;
- it produces a whole-number result the proof does not bound;
- it disagrees with a value the proof claims is fixed by the cell: a
  pair the proof does not bound must have the same least e in every
  replay of a cell.

## Why a lower bound suffices for the selection

The joint rule (`procedure/check.py`, `joint_best`) uses a type's
evidence in three ways:

- whether e > 0;
- in e\* = min over types of the best e within the type's mode;
- in the test e ≥ e\* among a type's candidates.

Every binary decision type has an option-drop with m = 2. It is the
type's best drag, so its e is exactly 0.5, and therefore e\* ≤ 0.5. A
pair whose e is only bounded below by 0.5 thus passes every test the
rule applies to it with the bound exactly as with its true value. The
selection is the same either way. The certificate records which values
are exact and which are bounds (`evidence_kind`).

## The binding count only raises e

Under the ordered `ports` pick (note 104, decision 2026-11-30 "Grade 4's
ports pick is ordered, with (H) on unmixed signatures"), a ports
candidate's count at a context is m′ = m·b and a′ = a + Σ acc over the
other accepted bindings A (`tools/translate.py` `candidates`), where b is
the number of legal groups on the display. Each accepted binding is a
legal group, so |A| + 1 ≤ b. Each one is an enabled step of the same type
in the same instance, so its accepted count is that of a context of the
type at that instance. Where the template's m is the same at those
contexts, g′ = a′/(m·b) ≤ (|A| + 1)·max acc/(m·b) ≤ max acc/m. So e′ is at
least the least e without the binding count over the type's contexts in
the instance. A proof that shows that least fixed by its cell therefore
bounds e′ from below at every instance of the cell. `tools/prove.py`
records it as a lower bound, and a replay that goes below it refutes it,
together with the condition on m.

The bound suffices for the selection, as above, while e\* ≤ 0.5. Under
the binding count a binary decision's option-drop is no longer 0.5 at
every context. It still is where one carrier of the port's sort is on the
display (b = 1), as at bank contexts of `add.decide_carry`, so e\* ≤ 0.5
holds on the record of 2026-12-01.

## The families

| Family | Proof | Cells |
|---|---|---|
| add_multi | [add_multi.md](add_multi.md) | 16: digits of a and of b, 3 to 6 each |
| sub_multi | [sub_multi.md](sub_multi.md) | 9: digits drawn for the two numbers |
| estimate_total | [estimate_total.md](estimate_total.md) | 2: two or three numbers |
| order_whole | [order_whole.md](order_whole.md) | 1 |
| digit_ratio | [digit_ratio.md](digit_ratio.md) | 2: four or five digits |
| digit_ratio_test | [digit_ratio_test.md](digit_ratio_test.md) | 2: four or five digits |
| dec_closest | [dec_closest.md](dec_closest.md) | 1 |
| closest_left | [closest_left.md](closest_left.md) | 1 |
| compare_whole_test | [compare_whole_test.md](compare_whole_test.md) | 3: four, five or six digits |
| words_compare_test | [words_compare_test.md](words_compare_test.md) | 1 |

The other families with supports beyond 2,000,000 paths are enumerated
with a larger limit: add_missing, between_test, dec_compare_test,
mixed_sum_test,
frac_sum_test and round_test.

Every proof also covers the family's sampled problems. `prove.py`
finds each problem's cell from the draw's own definition. It checks that
the draw writes exactly the problem's givens for those numbers, including
the story word for word, and replays the problem.
