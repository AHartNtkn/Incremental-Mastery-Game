# Theory review 12 of note 100: counting binding alternatives in grade 4's evidence (round 7, reader B)

**Verdict: fail (F1, F2; F3 is minor).**

Round 7 answers review 10 F1's first half correctly: rule 7(a) no longer
excludes a law, and a refusal is stated as a reported obstruction. It then
picks (H⁻) by a rule it reads into note 38 §3: start from the least
expressive pick and take each extension only where measured steps require
it. That rule does not settle the law.
- The rows of the extension table are the note's own choice of what one
  extension is. With finer rows the same rule gives a law narrower than
  (H⁻); with a coarser row it gives one with repetition in `*` ports.
  This is the same defect reviews 7 and 8 found in round 5's
  least-restriction criterion, with the direction reversed.
- The sentence of note 38 §3 it rests on can be read more than one way. The
  note quotes only the reading it needs.

- **Reviewer:** reader B of round 7 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading.
- **Not read:** reader A's round 7 review. No review of round 7 was on main
  when I started (`origin/main` at `e187548d`: reviews 1 to 10).
- **Read:** reviews 9 and 10 (round 6).
- **Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md)
  at `3e402061`. That is the defect fix `55930859` (method (a), note 103
  R2) plus the side fix `3e402061` (note 103 R3). I also read the
  counter change `e187548d` against §§3 and 5.
- **Checked against:**
  - note 38 resolution §3 (T3, the paragraph "A finite implementation …"
    and tests 1 to 4) and §5 (T5, "Feasibility comes first"), and its
    Result paragraph;
  - note 102's ask (options, outcome table) and its resolution §§9 and 10;
  - research-question-quality.md row "102 → 102 res.";
  - decision 2026-11-30 "A family refused under rule 7(d) is a reported
    obstruction";
  - `content/grade4/procedure/tools/bindings.py` at `e187548d`.
- **Method:**
  - I reran `100-measurements/pick_orders.py` from
    `content/grade4/procedure`.
  - I measured two more things with a scratch script that is not committed:
    - the multiplicity of every repeated carrier in a `ports`-law trace
      step;
    - for each of the 176 `ports` types, the largest number of
      single-input ports of one sort in any of its signatures
      (`construct.parse_token`, hi ≤ 1).

## Question

Do the note's claims follow from its inputs? In particular, round 7 claims
three things:
- note 38 §3's rule for growing the vocabulary, applied to the measured
  steps, gives (H⁻);
- this settles round 6's pending decision without note 102's objective;
- the side fix states §1's bound for (H⁻).

## Checked (holds)

- **The figures.** The rerun gives:
  - 5,329 steps;
  - `repeat_fixed` 147 in 4 types;
  - `inv_fixed` 1,142 in 52 types, of which `inv_fixed_changes` is 679 in
    35 types;
  - `inv_variadic` 435 in 20 types;
  - `mixed` 125 in 14 types;
  - no `repeat_variadic` and no `repeat_cross`;
  - 34 types taken in both value orders.

  Every figure in item 4's two tables matches, and 1,577 = 1,142 + 435.
- **Refusal is not forbidden.** This matches review 10 F1 and the refusal
  decision. (O)'s exclusion by rule 4 stands.
- **The redefined (H⁻) decodes every step.** The row now reads "ordered;
  one carrier may fill several single-input ports; otherwise each carrier
  at most once". It also forbids a repeat within the bounded port
  `cnt.decide_keep` `word{1,2}`, which the round 6 (H⁻) allowed.
  `pick_orders.py` counts bounded ports as variadic (hi = 2), and finds
  `repeat_variadic` = 0 and `repeat_cross` = 0. So the new definition
  still decodes all 5,329 steps. It is finite: outside the single-input
  ports, each display carrier is used at most once.
- **The side fix (§1).** It now says (O′) ⊆ (H⁻) ⊆ (O) at one length. Both
  inclusions hold under the new definition. This answers reviews 9 F2 and
  10 F2 for the law the note names.
- **The order row's limit.** Review 10 F2 asked the note either to state
  the conclusion for the decoders measured or to argue it for all of them.
  The note states the limit in the row and in the closing sentence.
- **Note 102's no-decision row.** research-question-quality.md says the
  set pick stays "while note 100 derives the reading from rules 1 and 2".
  So deriving the law in note 100 does not contradict the ask's applied
  outcome.

## Findings on the question

**F1. "Take each extension only where measured steps require it" does not
determine (H⁻). The result depends on how the extensions are cut into rows,
and no governing text says how to cut them.**

- Item 4 starts from (S′) and takes an extension only if some step
  requires it. It concludes "each of (H), (H*) and (H_D) adds an extension
  no step requires", and that "Each row is decided by the steps alone, so
  the order in which the extensions are considered does not matter".
  - That is true for the five rows as written.
  - But the outcome is fixed by which rows exist, and the note gives no
    source for them.
- **Finer rows give a narrower law.**
  - Every repeated input in the bank is one carrier used exactly twice: all
    147 of the 147 steps have one repeated carrier, with multiplicity 2.
  - 17 of the 176 `ports` types have a signature with 3 or 4 single-input
    ports of one sort. Two of them are repeat types (`frac.cmp_like` and
    `frac.via_numerators`, with 4 `number` ports). The others include
    `eq.write_product`, `rel.join` and `frac.meth_common`.
  - Split the row "one carrier at several single-input ports" into "…at
    two" (required by the 147 steps) and "…at a third" (required by no
    step).
  - The same rule then gives (H⁻₂): a carrier fills at most two
    single-input ports, and no more than one carrier repeats. It decodes
    every trace step and is finite.
  - (H⁻₂) is strictly inside (H⁻). |B| differs at every context of the 17
    types: at 4 same-sort ports with n carriers, (H⁻) has n⁴ groups and
    (H⁻₂) has fewer.
  - Under the note's own method, "at most two" is no more drawn from the
    traces than "several". Both are read from what the 147 steps use.
- **A coarser row gives a wider law.**
  - Note 38 §3 asks for "an explicit, reusable carrier or gesture law".
  - Read as one extension, "a carrier may be picked again" is required by
    the 147 steps, and it then applies at every kind of port.
  - With a finite bound, that is (H*) or (H_D), not (H⁻).
  - The note splits repetition by port kind (single-input, cross,
    within `*`, within a bounded port). The only thing that tells those
    parts apart is which ones this bank happens to use.
- **The starting point is chosen too.** Note 38 §3's least expressive
  vocabulary is "individual value tokens, neutral slots and fields". (S′),
  "a set of carriers, one per port", is already a grouped pick, not that
  base.
- **No minimality rule is in the text.**
  - "The least expressive vocabulary can consist of …" says what a base
    may be. It does not rank extensions or say they must be least.
  - "A domain requiring richer objects then returns a missing realization"
    says when one is needed. It does not say an extension may cover only
    the steps measured.
  - So the rule round 7 applies is a least-extension criterion. Like round
    5's least-restriction criterion (withdrawn after reviews 7 F2 and 8
    F1), it is in no governing text. It also has no least member unless
    the granularity is fixed, as the (H⁻₂) example shows.
- **For a pass:** do one of these.
  - Source, in governing text, both the rule that an extension is taken
    only where steps require it and what counts as one extension (the
    unit of "an explicit, reusable … gesture law"). Then show that with
    that unit, (H⁻) is the result and (H⁻₂) and (H*) are not.
  - Or return the choice to a pending decision. Its options are the laws
    that decode every step and are finite, including (H⁻₂) and the
    coarse-repetition laws. Under CLAUDE.md rule 2, that decision goes to
    an ask once its inputs are fixed.

**F2. Item 4 reads note 38 §3 as making extension, rather than a reported
missing realization, the required outcome. The text does not say that, and
the note quotes only part of it.**

- The note says: "A trace step the pick cannot decode is a missing
  realization, and the remedy the text names is an explicit extension of
  the gesture law, not a refusal". It closes: "the status quo (S) is the
  unextended vocabulary whose missing realizations note 38 §3 says to
  repair by extension".
- Note 38's text gives two outcomes and does not order them:
  - §3: "A domain requiring richer objects then returns a missing
    realization. Extend a vocabulary by an explicit, reusable carrier or
    gesture law and re-certify it." The second sentence can be read as
    "do extend", or as "this is how a vocabulary is extended".
  - Note 38's Result: "A problem for which this construction fails has a
    reportable obstruction. It need not have a hands-on translation."
  - Nothing in §3 says "not a refusal".
- "Feasibility comes first" (§5) orders the selection among tuples, ahead
  of evidence. It holds within a fixed vocabulary, and decision 2026-11-30
  reports an empty feasible set as an obstruction. It does not say a
  vocabulary must be extended until every step is feasible. Review 10 F1
  offered this sentence as a candidate "to be read against the refusal
  decision". The note quotes it without that reading.
- This decides the outcome. Unless extension is required, (S) and
  refusal of the four types (and (O′), (M), (S′)) stay among the options.
  Then review 10 F1's malformed A1 record returns: a decision whose status
  quo is not among its options.
- **For a pass:**
  - Either show from governing text that a missing realization must be
    repaired by extension, against the Result's "need not have a hands-on
    translation" and the refusal decision.
  - Or keep (S), with its refusals and their lost weight, among the
    options of the decision that F1 sends back.

**F3 (minor, side). §3 and §5 are stale against `bindings.py` at
`e187548d`.**

- §5 says "`tools/bindings.py` counts (H⁻) (it counts (H) today)". Its
  docstring and `count(law="H-")` now count (H⁻), with "H" kept for
  comparison.
- §3 says the counter was "checked against enumeration on 300 random
  displays". It also says the counter "counts port functions, so it gives
  |B| as it stands only where no symmetry is declared; it counts classes
  once the declarations exist". But the `e187548d` message says 399 of 399
  displays, with and without symmetries, and the counter now counts
  classes under declared symmetries (Burnside).
- The docstring cites `construct.port_symmetries`, which
  `procedure/construct.py` does not define. That is consistent with §5,
  where the symmetry field is still owed by procedure-p, but §3 should
  say what the counter reads today.
- **For a pass:** bring §3 and §5 in line with the counter as it stands,
  as a side fix (note 103 R3).

## Handed on

None. (The missing `construct.port_symmetries` belongs to procedure-p's
symmetry field, which §5 already names.)
