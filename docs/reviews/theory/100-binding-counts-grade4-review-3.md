# Theory review 3 of note 100: counting binding alternatives in grade 4's evidence (round 2, reader A)

**Reviewer:** thread "Review note 100 round 1 (reviewer A)", one of the two
independent readers of round 2 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note (note 96, note 92 C2)").
Generalist reading (note 97: GG stands). I have not read reader B's
round-2 review. I wrote review 1. Review 2 is on main because the author's
round-2 commit carries it, and I did not open it.

**Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md)
in full at `eff05633`.

**Checked against:**
- note 15 §7.18 rules 6 and 7 (in full);
- the resolution of problem 38 (§"A concrete decision procedure", and the
  meaning of ε, N and d there);
- note 69 §4 rules 1, 2 and 4;
- grade 4's `tools/translate.py` (`DIGITS`, `CONVENTIONS`),
  `translation.json` and `productions.py` (`PORTS`);
- `procedure/construct.py` "port sorts";
- the 296 bank files.

## Question

Do the note's claims follow from its inputs? In particular:
- does §7.18 rule 7(a) admit only the ordered group (O) (§2 item 3)?
- do rule 1 and rule 6 give a published pick limit sourced like `DIGITS`
  (§2 item 4)?
- are §1's figures correctly labelled as bounds?

## Verdict

Not accepted.

## Findings on the question

- **F1. The pick limit is sourced from the traces, which is what the note
  uses rule 1 to exclude.**
  - §2 item 4 excludes the trace step's own number of inputs as the limit,
    by rule 1's "No offer depends on the traces."
  - It then sets `pick_limit` = 12 as "the longest input list of any
    `ports` step in the bank". I reproduce 12 (`ans.state`,
    `GEN-factors_story-test.ends_0_or_5` s73). But an input list is part of
    a stored worked solution, a trace, not of the problem.
  - So the limit, and with it every |B| at every `*` port, changes when a
    trace's input list changes. That is an offer depending on the traces.
    Being a single global constant rather than a per-step one does not
    remove the dependence, and rule 1's sentence makes no such distinction.
  - **The analogy with `DIGITS` does not carry.** `DIGITS` = 7 is the
    longest numeral in the bank ("the bank's largest is 1,000,000",
    `translate.py` line 28). That is a fact about the sampled problems'
    numbers, the target distribution (§7.2), and it bounds the field's
    language, a response. The pick limit is a fact about how the traces
    were written, and it bounds the bindings.
  - **Rule 6 does not name such a limit.** Rule 6's "any bounds ε, N, d",
    and the problem 38 resolution's "any limits ε, N or d", are a guess-rate
    bound (a ≤ ⌊εm⌋), a bound on the number of distinct responses or states
    (m ≤ N), and d. None is a bound on a group's length. What rule 6 does
    publish that could hold one is the one-drag template's "pick". So a
    limit there is a convention the translate stage publishes. Its value
    still needs a source that is not the traces, or an argument that rule
    1 allows this one.
  - **For a pass:** either source the limit outside the traces (for
    example from the problems or the canvas, as `DIGITS` and `BOARD` are),
    or show from the texts why a global constant read off the traces is not
    an offer that "depends on the traces". If neither settles it, item 4 is
    open and goes to A1.

- **F2. §1's "a < b" rows are not bounds in either direction. Only b is
  labelled correctly.**
  - §1 says the measured b "is a lower bound on §3's", and the "a < b" rows
    "can overstate where several methods are alive".
  - The measured a is also a lower bound, since one trace's enabled steps
    are a subset of the alive methods' enabled steps. So the true a can be
    larger, which can turn a measured a < b into a = b (overstating). The
    true b can also be larger, which can turn a measured a = b into a < b
    (understating).
  - So 4,945, 4,948 and 4,736 bound the true count of contexts with a < b
    neither from above nor from below. The same holds for "13 types have
    a = b at every bank context" wherever a type has a `*` port.
  - The b row's label is right for the first table row under (O): at
    every step the arity is at most 12, so lengths up to `pick_limit`
    include the measured one.
  - The two "distinct carriers" rows measure readings that §2 item 3 now
    rejects. They are bounds on nothing in §3.
  - **For a pass:** label the "a < b" rows as estimates with the two
    opposite biases named, and say that the distinct-carrier rows are kept
    only to show how much the reading matters. Alternatively, remeasure
    under §3.

- **F3. Item 3's weighing leaves out ordered groups of distinct carriers,
  (O′). It is excluded on other grounds than rule 7(a), and that changes
  the case for a limit.**
  - (O′) is an ordered group in which a carrier may not repeat. It is §1's
    own "distinct carriers, ordered" row. Every act decodes to one
    assignment, so rule 7(a) admits it just as it admits (O).
  - (O′) fails only at the 147 `ports` steps that bind one carrier twice.
    That is the ground on which (S) is also excluded: the trace steps must
    be commits. Item 3's conclusion "rule 7(a) admits (O) only" is
    therefore not what rule 7(a) alone gives. It comes from rule 7(a)
    together with the 147 steps.
  - This matters for item 4. Under (O′), B at a `*` port is finite without
    any limit (at most Σ_k n!/(n−k)! over n carriers). The limit, and F1's
    problem with it, is needed only because (O) admits repeats at a `*`
    port as well as at the fixed-length ports the 147 steps use.
  - The 147 steps are all in fixed-arity signatures (`add.fact`
    `[number, number]`, `frac.decide_same` `[number, number]`,
    `frac.cmp_like` and `frac.via_numerators` `[number ×4]`). So a reading
    that allows repeats and caps a `*` port at its distinct carriers would
    commit every trace step, decode under 7(a), and need no `pick_limit`.
    Item 3 does not weigh it.
  - **For a pass:** list (O′) and that reading, give the ground that
    excludes each, and say whether the limit is still needed. If two
    readings remain that the texts do not separate, item 3 is open.

## Checked (holds)

- **Rule 7(a) separates ordered from unordered groups.** Its soundness
  clause (O(z) = O(z′) implies v(z) = v(z′)) fails for an unordered pick of
  two same-sort carriers at a production that is not symmetric, because
  one observed group decodes to two assignments. So (M), (S) and (S′) fail
  7(a) at such steps.
  - The note's example is a weak witness. At `MCAS-2024-12b` s3
    (`div.fact` on 49 and 7), 7 ÷ 49 has no whole result, so only one
    assignment fits the production at all. A step where both orders give a
    product (a subtraction or comparison of two same-sort carriers) would
    show it without leaning on the production.
- **§1's facts.** The 5,329 contexts; 183 repeated-input steps in six types,
  147 in the four `ports` types; `card.put` and `pv.all_zero` on `one`
  laws; 45 `ports` types with a `*` token. All reproduce.
- **§2 item 2** now counts a check type's accepted responses (review 1 F4).
  **§3's ranking e** is scoped to |R_T| ≥ 2 outside note 98's switch, with
  |R_T| = 1 left to note 99 (review 1 F5).
- **§4's status quo** matches the code. Grade 4's renderer matches by
  `sameSet` (reading (S)), the record counts responses only, and Book I's
  operand group is ordered (review 1 F1).
- **§3's m = |B|·|L|.** It is right for option-drop, number-board and the
  fields, whose language does not depend on the binding. Counting |B| by
  sort is exact because grade 4's sorts are disjoint.
