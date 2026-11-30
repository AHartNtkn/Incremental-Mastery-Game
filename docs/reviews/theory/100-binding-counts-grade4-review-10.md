# Theory review 10 of note 100: counting binding alternatives in grade 4's evidence (round 6, reader A)

**Reviewer:** thread "Review note 100 round 1 (reviewer A)", one of the two
independent readers of round 6 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note (note 96, note 92 C2)").
Generalist reading (note 97: GG stands). I have not read reader B's
round-6 review (review 9, which took the number I first used; I did not open it). I read reviews 7 (mine) and 8 (reader B, round 5) as part
of the reading list. I wrote reviews 1, 3, 6 and 7.

**Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md)
in full at `42cf07e7` (round 6 at `b4403d6e`, plus the side fix to §1).
I reran `100-measurements/pick_orders.py`.

**Checked against:**
- research-asks.md A1;
- note 15 §7.16 rule 4 and §7.18 rules 6, 7 and 11;
- the resolution of problem 38, §3 and §5;
- note 69 §§1–4;
- note 102's ask (decision record, options, outcome table) and its
  resolution §§8–10;
- decision 2026-11-30 "A family refused under rule 7(d) is a reported
  obstruction";
- grade 4's `translation.json` (`candidates.types`);
- reviews 7 and 8.

## Question

Do the note's claims follow from its inputs? Round 6 withdraws the
criterion that picked (H), keeps the measured exclusions, and records the
choice among (H), (H⁻), (H*) and (H_D) as a pending decision under A1,
with (S) as the status quo.

## Verdict

Not accepted.

## Findings on the question

- **F1. The exclusions treat "decodes every trace step" as a requirement.
  The texts cited make a step that does not decode a refusal, which is an
  allowed, reported outcome. So the excluded laws are not excluded, and
  the decision record's status quo is not among its options.**
  - Item 4 says that (O), (O′), (M), (S), (S′) and the mixed readings "are
    excluded by those two requirements": rule 7(a) per candidate commit,
    and the refusal of a type whose every template fails.
  - **Rule 7(a) does not forbid a law.** It is a check on a candidate
    commit. A law under which a trace step does not decode makes that
    step's candidates fail. A type whose every template fails is then
    refused under rule 7(d).
  - **A refusal is not forbidden.** Decision 2026-11-30 "A family refused
    under rule 7(d) is a reported obstruction" makes it "an outstanding
    obligation that is reported, not a pass and not a reason to withhold
    what is covered", with its lost mass. Note 102 res. §9.1 says the
    same: the 147 steps "do not establish lost family weight", and their
    refusal's justification and weight are absent.
  - On grade 4's record the four types' candidates are all `ports`
    templates (`add.fact`: number-board, number-field; `frac.decide_same`,
    `frac.cmp_like`, `frac.via_numerators`: option-drop, word-field). So
    under (S) or (O′) those types and their families are refused, a
    reported obstruction. Under (M) and (S) more types fail, at the 1,142
    and 435 steps.
  - **So the family is a criterion, not a derivation.** "Every restriction
    of (O) that ... decodes every trace step, and is finite" is the first
    clause of note 102's option 1, "Trace-commit fidelity first: the law
    must let every stored trace step be committed and keep every count
    finite". Note 102's answer did not determine that criterion. Item 4
    applies it without a source.
  - (O) is the exception. Its count is infinite, so m is not defined and
    rule 4 cannot be applied. That exclusion stands.
  - **A1's record is malformed.** A1 defines the status quo as "the option
    that runs now and keeps running if nothing is learned". Here the
    options are the family's members, and the status quo (S) is not one
    of them: item 4 has excluded it. A1 needs (S) among the options.
  - **For a pass:** either
    - source "a pick law must let every trace step be committed" in
      governing text (note 38 §5's "Feasibility comes first. Enforce the
      source coverage and fidelity of §§1–2" is a candidate, to be read
      against the refusal decision); or
    - put (O′), (M), (S) and (S′) back among the decision's options, each
      with its measured consequence (the types and families refused and
      their lost mass), so that (S) is the status quo among them.

- **F2 (minor). Two statements are wider than what is shown.**
  - **The set decoders.** Item 4 measures display order and value order,
    then concludes that "only a decoder that reads the traces could decode
    every step". I measured reverse display order as well (a counter added
    to `pick_orders.py`). It fails at 1,346 fixed-port steps (58 types)
    and 381 variadic steps (35 types). So the conclusion holds for the
    three orders measured. A general claim about every display-computed
    order is not shown. Note 38 §3's "a decoder that maps a player's choice
    to the computed correct result fails" may close the rest, but the note
    does not cite it. **For a pass:** state the conclusion for the orders
    measured, or give the argument for all of them.
  - **§1's bound.** The side fix says (O′)'s groups are "among those of
    every law §2 item 4 leaves ((H), (H⁻), (H*), (H_D))". That holds for
    the four named laws. Item 4 leaves a wider family: every display-
    computed restriction of (O) that decodes the trace steps and is finite.
    Such a restriction may forbid distinct-carrier groups that no trace
    uses. **For a pass:** say "of the four named laws", or say that the
    bound holds for the law chosen only if it contains (O′).

## Checked (holds)

- **The rerun reproduces every figure.** `pick_orders.py` gives 5,329
  steps; 147; 1,142 and 679; 435; 125 mixed with 0 cross; 0 repeats within
  a `*` port; 34 types with both value orders.
- **(H*) and (H_D)** are finite, parameter-free and decode every step.
  (H) has 15 lists against (H*)'s 39 at n_s = 3 (review 8 F1).
- **Round 5's criterion is withdrawn and stated as withdrawn,** with the
  reasons of reviews 7 F2 and 8 F1. No text ranks the members.
- **Items 1–3 and §§3, 5** are carried over consistently with the law left
  open. §3 counts the chosen law as classes under the declared symmetries.
- **(O)'s exclusion** stands on rule 4 (a populated `*` port gives an
  infinite B, note 102 res. §8.2), unless a limit sourced outside the
  traces is published.
