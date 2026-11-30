# Theory review 11 of note 100: counting binding alternatives in grade 4's evidence (round 7, reader A)

**Reviewer:** thread "Review note 100 round 7 (reviewer A)", one of the two independent
readers of round 7 (decision 2026-11-30 "Two independent reviewers read each review round of
a theory note (note 96, note 92 C2)"). I have not read reader B's round-7 review. I read
reviews 9 and 10 (round 6) as part of the reading list. Recorded by the author's thread as review 11 (the reviewer was briefed read-only).

**Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md) in full at
`3e402061` (round 7 at `55930859`, method (a), plus the side fix `3e402061`), read against
HEAD `e187548d` (the counter change). I reran `100-measurements/pick_orders.py` (every figure
reproduces) and counted signatures and repeat multiplicities over the bank myself.

**Checked against:**
- the resolution of problem 38, §3 (the vocabulary's growth) and §5 (feasibility first), and
  its Result line;
- note 15 §7.18 rules 6, 7 and 14;
- note 102's resolution, §§8.2, 9.2, 9.3 and 10;
- decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction";
- reviews 7 F2, 8 F1, 9 and 10 (F1, F2);
- `content/grade4/procedure/productions.py` signatures, `tools/bindings.py` at `e187548d`.

## Question

Do the note's claims follow from its inputs? Round 7 replaces round 6's pending decision with a
derivation: note 38 §3's rule for growing the vocabulary, applied to the measured steps, gives
grade 4's `ports` law as (H⁻).

## Verdict

Not accepted.

## Findings on the question

- **F1. The extension rule, as the note states it, does not give (H⁻). (H⁻) itself takes an
  extension no step requires, which is the ground on which (H), (H*) and (H_D) are excluded.
  Which law the rule gives depends on how the extensions are cut into rows, and no governing
  text fixes that cut.**
  - **The rule applied.** Item 4 says the law "takes each extension only where measured steps
    require it", and that "each of (H), (H*) and (H_D) adds an extension no step requires".
  - **(H⁻) also takes an extension no step requires.** Its repetition row is "one carrier at
    several single-input ports". Measured on the bank, every one of the 147 repeating steps
    uses its carrier exactly twice. (A carrier at 3 or more ports occurs 0 times.) But 17
    `ports` signatures have three or more single-input ports of one sort. They include
    `frac.cmp_like` and `frac.via_numerators` (four `number` ports each), which are two of the
    four types that repeat. (H⁻) lets one carrier fill three or four of those ports.
  - **A narrower reusable law also decodes every step:** "a carrier may fill at most two
    single-input ports". It is not a list of types. It changes |B|: at `frac.cmp_like` with
    three `number` carriers, `bindings.count` gives 81 under (H⁻) (3⁴), against 54 with
    the cap. So applied consistently, the stated rule does not stop at (H⁻).
  - **What the cut decides.** If the rows are cut by count, the rule gives the capped law. If
    they are cut by port kind (the note's table), it gives (H⁻). If repetition is one row
    ("a carrier at several ports"), it gives an (H)-like law. Note 38 §3 says only that "the
    least expressive vocabulary can consist of individual value tokens, neutral slots and
    fields", that a domain needing more "returns a missing realization", and that a vocabulary
    is extended "by an explicit, reusable carrier or gesture law". It names no menu of
    extensions and no rule that an extension be least. Without one, "the extension the steps
    require" is not defined. This is review 7 F2's "no least restriction exists", turned from
    restrictions to extensions.
  - **The constant.** If the answer is that a cap of 2 is a constant taken from the traces, the
    (O) row's premise ("none has a source outside the traces", note 102 res. §§8.2, 9.2), then
    what excludes the cap is parameter-freeness, not the extension rule. The note states "finite
    with no parameter" only as a property of (H⁻). Neither note 38 §3 nor the note's rule makes
    it a selection criterion. "Reusable" in §3 may favour coarse rows. But then "one carrier at
    a single-input port and in a `*` port", and "twice within a bounded port", need a reason
    for being rows of their own instead of parts of "a carrier at several ports".
  - **Whether §3 obliges any extension.** The note reads §3 as making extension the remedy
    "not a refusal". The same resolution's Result line says that a problem for which the
    construction fails "has a reportable obstruction. It need not have a hands-on translation".
    Note 15 §7.18 rule 14 says "exhaustion proves infeasibility within the declared vocabulary".
    §5's "Feasibility comes first" filters tuples on "a declared menu". It does not rank a
    vocabulary extension above a refusal. So the step from "missing realization" to "extension,
    not refusal" is a reading, and the note does not argue it against those texts. Even
    granting that step, the bullets above stand.
  - **For a pass,** either:
    - source the extension menu and the least-extension criterion (including how a
      count-capped row compares with an uncapped one), and show that (H⁻) is the unique
      result; or
    - keep round 6's decision record, with (S) as the status quo among the options, and send
      what separates the members (the row cut, or parameter-freeness as a criterion) as an
      ask (CLAUDE.md rule 2).

- **F2 (minor). Text left behind by the fixes.**
  - **The set-decoder claim is still general.** The paragraph after the readings table still
    says "no set is bound in two orders at one display, so only a decoder that reads the
    traces could decode every step, which rule 1 forbids". The new closing sentence of item 4
    says the order row "rests on the decoders tried", and that a trace-independent set decoder
    is not ruled out. Both versions are live. The premise (no set bound in two orders at one
    display; `inv_any_decoder` is 0 on the rerun) does not give the conclusion. Review 10 F2
    asked for the conclusion to be stated for the orders measured.
  - **"reverse display order, review 10 F2"** is cited as a decoder tried, but
    `pick_orders.py` has no counter for it. The 1,346 and 381 figures are only in review 10.
  - **Stale at HEAD after `e187548d`:**
    - §5 says `tools/bindings.py` "counts (H⁻) (it counts (H) today)". It now counts (H⁻),
      with "H" kept for comparison.
    - §3 says the counter was "checked against enumeration on 300 random displays". The
      counter commit reports 399, with and without symmetries.
  - **The Status line dropped its "Governs:" clause** (round 6 named "grade 4's `ports` pick
    law (§7.18 rule 6)" there) and its reminder to update the line and the index row. The
    index row does not name the pick law.

## Checked (holds)

- **The rerun at `e187548d` reproduces every figure.** 5,329 steps; 147 repeat at fixed ports
  (`add.fact` 52, `frac.decide_same` 52, `frac.cmp_like` 35, `frac.via_numerators` 8);
  1,142 / 679 inverted fixed-port steps; 435 within a `*` port; 125 mixed; 34 types with both
  value orders; 0 repeats within a variadic or bounded port; 0 cross repeats.
- **(H⁻) as now defined decodes every step.** `pick_orders.py` counts a bounded port (`hi`
  = 2) among the non-single-input ports, so `repeat_variadic` = 0 and `repeat_cross` = 0 cover
  the new definition, which also forbids repeats within a bounded port. The row was redefined
  in this round: round 4–6's (H⁻) allowed those repeats. Earlier reviews' figures for "(H⁻)"
  (review 5: differs from (H) at 14 types) refer to the old law.
- **(H⁻) is finite with no parameter.** Outside the single-input ports each carrier is used
  at most once.
- **(O)'s exclusion** stands on rule 4 and note 102 res. §8.2.
- **The refusal reading of review 10 F1 is taken up correctly.** The excluded readings now
  give rule 7(d) refusals, which are allowed and reported.
- **§1's bound, restated for (H⁻) (side commit),** holds. (O′) ⊆ (H⁻) ⊆ (O) at one length.
- **§§3–5 are consistent with (H⁻),** apart from the stale lines in F2.
