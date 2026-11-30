# Theory review 13 of note 100: counting binding alternatives in grade 4's evidence (round 8, reader A)

**Reviewer:** thread "Review note 100 round 8 (reviewer A)", one of the two independent readers
of round 8 (decision 2026-11-30 "Two independent reviewers read each review round of a theory
note (note 96, note 92 C2)"). I have not read reader B's round-8 review. I read reviews 11 and 12
(round 7) as part of the reading list. Recorded by this thread.

**Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md) at `a9210e12`:
round 8's declared change `429fc6ec` (§2 item 4 re-derived whole, method (b), note 103 R2) and
its side commit `a9210e12` (§1's bound, §3's counter description, the Status line; note 103 R3).

**Checked against:**
- the resolution of problem 38: its Result line, §3 (the vocabulary), §5 (feasibility first,
  coverage);
- note 15 §7.18 rules 6, 7 and 14;
- note 102 (the ask, its outcome table) and its researchers' resolution, §§8–10; note 102's grade
  in `docs/reviews/research-question-quality.md`;
- `docs/research-asks.md` A1 and A6 (the decision record, the status quo, the no-decision row);
- `docs/vision/anthony-in-his-own-words.md`, "When a choice is left open" (2026-11-24 19:13);
- decisions 2026-11-30 "A family refused under rule 7(d) is a reported obstruction" and
  "Two independent reviewers read each review round of a theory note";
- reviews 9 to 12 of this note;
- `content/grade4/procedure/productions.py` signatures, `tools/bindings.py` at `e187548d`,
  `translation.json`'s `refused`.

**Reran:** `100-measurements/pick_orders.py` and `100-measurements/fallback_s.py` (every figure
reproduces), a reverse-display-order variant of `pick_orders.py`, and
[`100-binding-counts-grade4-review-13-check.py`](100-binding-counts-grade4-review-13-check.py)
(this review's measurements). I also compared `bindings.count(law="H")` with a brute-force
enumeration on 528 random displays (3 per `ports` type, 0 to 3 carriers per sort, no symmetries):
all agree.

## Question

Do the note's claims follow from its inputs? Round 8 makes two claims in §2 item 4:
- set or ordered is decided by what the choice costs, under the vision's rule for an open
  choice: the set pick refuses 123 families and 144.75 of 154.0 in-scope weight, and every
  ordered reading refuses nothing, so the pick is ordered;
- the choice among the ordered readings (H₂), (H⁻), (H), (H*) and (H_D) is a pending decision
  (research-asks.md A1). Its next step (A4) computes the record under (H⁻) and (H), "the two ends
  that differ at the most types". If the two records agree, "the choice changes no selection or
  certification".

## Verdict

Not accepted.

## Findings on the question

- **F1. The pending decision's A4 step compares two readings that differ at one type. So its
  conclusion "the choice changes no selection or certification" does not follow from their
  agreeing. The decision record also has no status quo among its options.**
  - **What the step claims.** "The record is computed under (H⁻) and under (H), the two ends
    that differ at the most types, and compared on the selected templates and the certified
    families. If they agree, the choice changes no selection or certification."
  - **Measured.** The check script reads every `ports` signature (176 types):
    - (H⁻) and (H) give a different |B| at **one** type, `cnt.decide_keep`. Its bounded
      `word{1,2}` port may repeat a carrier under (H). No signature has a run and a single-input
      port of the same sort. So the 125 "mixed" steps in 14 types join ports of different sorts.
      Under disjoint sorts, (H⁻)'s "otherwise at most once" never binds there.
      `bindings.count` agrees: with 1 to 5 carriers of every sort, its two laws differ only at
      `cnt.decide_keep`.
    - (H₂) and (H⁻) differ at **17** types. Each has a signature with three or more
      single-input ports of one sort; `frac.cmp_like` and `frac.via_numerators` are two of them
      (review 11 F1 named these).
    - (H) and (H*) differ at the **45** types with a `*` port. So do (H*) and (H_D) wherever
      the display holds a carrier of another sort.
    - Taken together, the named readings differ at **61** of the 176 types.
  - **So (H⁻) and (H) are neither ends of the family nor the pair that differs most.** (H₂) is
    narrower than (H⁻), and (H*) and (H_D) are wider than (H). Two records that agree under (H⁻)
    and (H) test the choice at `cnt.decide_keep` alone. They say nothing about the 60 other
    types where (H₂), (H*) or (H_D) change |B|, and with it m and e. Two other parts of the
    note fix the same two-reading scope:
    - §3 counts "under (H⁻) and under (H) until its pending decision is taken";
    - `bindings.py` implements only `LAWS = ("H-", "H")`.
    The "readings between them" of the option list are not evaluated at all. Review 9 F1 made
    the same finding: the options are an unbounded family, and only some members are evaluated.
  - **No status quo among the options.** research-asks.md A1 defines the status quo as "the
    option that runs now and keeps running if nothing is learned". A6 maps "not determined" to
    it. The record names it as "none runs; the record counts no bindings and the renderer picks
    a set (§4)". That is (S), which the paragraph above it has just decided out. So if the
    pending decision becomes an ask, as the note plans when the records differ, its
    no-decision row has no option to map to. Review 12 F2 described this malformed record
    (review 10 F1's) as what returns unless (S) stays among the options. Round 8 removes (S)
    from the options and keeps it as the status quo.
  - **For a pass:**
    - Make A4's comparison cover the family it decides. Either compute the record under every
      named reading, or under the narrowest and the widest ((H₂) and (H_D)) together with a
      proof that every reading between them gives the same selection when those two do.
      Selection by least e is not obviously monotone in |B| across templates, so that proof
      is needed. Also bound or list the "readings between them".
    - Name the status quo as one of the ordered readings: the one that will run if nothing is
      learned.

- **F2 (minor). The cost figures that decide set against ordered are stated without the
  refusals every law shares, and one figure has no script.**
  - **The shared refusals.** "Every other ordered reading … refuses nothing", and "(S) … 123
    families, 144.75 … (O′) … 50 families, 72.166". But the record already refuses
    `cnt.choose` and `fac.pick_side` under every pick law (translation.json `refused`: 5
    families, 1.917 of the weight). Four of (S)'s 123 families are among those five, and three
    of (O′)'s 50. The difference the choice makes is:
    - **142.833** of the weight for (S);
    - **70.5** for (O′);
    - 0 for the ordered readings, which still lose the shared 1.917.
    The direction of the decision does not change. But "refuses nothing" is true only of
    refusals for decoding, and the note should say so.
  - **The (O′) figure has no script.** The paragraph cites `fallback_s.py` for its figures.
    That script fixes its undecodable set to `inv_fixed ∪ inv_variadic`, so it prints only
    (S)'s. (O′)'s 4 types, 50 families and 72.166 come from no script. They reproduce when
    `repeat_fixed` is substituted (this review's check script).
  - **The reverse-display counts still have no counter.** The figures 1,346 steps in 58 types
    and 381 steps in 35 types are still cited from review 10 F2, with no counter in
    `pick_orders.py`. Review 11 F2 found this, and round 8 left it. The figures are right: they
    reproduce with `pick_orders.py`'s two inversion tests reversed.
  - **For a pass:**
    - State the cost as the weight the choice adds beyond the refusals every law shares.
    - Let a committed script print every figure the paragraph cites.

## Checked (holds)

- **The figures reproduce.**
  - `pick_orders.py` gives:
    - 5,329 steps;
    - 1,142 inverted fixed-port steps (52 types), 679 of them changing the result (35 types);
    - 435 inverted `*`-port steps (20 types);
    - 147 repeat steps (4 types);
    - 125 mixed steps (14 types);
    - 34 types with both value orders.
  - `fallback_s.py` gives 68 undecodable types, 58 refused, 123 families, 144.75 of 154.0.
  - The other 10 undecodable types have a `slot-fill` candidate, a `one` law, so they are not
    refused for decoding.
- **Set against ordered, in direction.** The vision line is Anthony's general statement of
  how an open choice is decided. It is quoted exactly, and it agrees with CLAUDE.md rule 2's
  "work toward an objective answer". The 7(d) decision treats a refused family as an
  outstanding obligation with its lost weight. Measured that way, the gap is 142.833 against 0
  beyond the shared refusals. Note 102's grade says the set pick stays only "while note 100
  derives the reading", so replacing the no-decision row by a derivation is what that grade
  anticipated.
  - **One condition of the conclusion.** (S)'s cost is measured with a display-order decoder.
    The note says those are "the decoders tried". A trace-independent set decoder that decoded
    every step would remove the gap, and none is known.
  - **Not a finding.** The note does not compare the other sense in which the choice matters,
    |B| and through it e. Ordered port functions are at least as many as sets at every display,
    so that sense runs the same way.
- **(O)'s exclusion** (rule 4, note 102 res. §§8.2, 9.2) and the **(O′) ⊆ readings ⊆ (O)**
  inclusion at one length (side fix to §1) hold.
- **The side fixes answer review 12 F3 and most of review 11 F2.**
  - §3 now names the counter's Burnside count and its 399 displays.
  - §5 no longer calls the counter's law stale.
  - The Status line again names the pick law under "Governs".
  - The index row (`docs/theory/README.md`) still omits the pick law, as review 11 F2 noted.
    This is a side item.
- **`bindings.count(law="H")`** matches brute-force enumeration on 528 random displays (no
  symmetries).

## Handed on

None.
