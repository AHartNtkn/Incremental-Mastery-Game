# Theory review 13 of note 101: chart cells across an instance's methods (round 8, reader B)

**Verdict: fail (BB1).** Round 8 settles the locate term from the
adopted results of notes 80 and 81. This is the right use of "How to
settle an open question" step 2, and it is what reviews 9 K1 and 10 Z1
asked for. Rule K is now per play on copies, it gives instance keys in
7 families, and `mul_then_add`'s open input is named correctly. But the
choice of C″ over O2′ now rests on rule 11's canonical tie-break, read
as "length, then lexicographic (note 35)". That order is note 35's order
for gate realizations, not a definition of rule 11's build encoding. The
note's own round 4 said grade 4's selection has no encoding of cell
assignments. Under a tie, the cited texts do not select C″.

- **Reviewer:** thread "Review note 101 round 1 (reviewer B)", one of the
  two independent readers of round 8 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note"). The
  procedure followed is that decision, decision 2026-11-30 "Reviews run
  until clean", and note 97's GG.
- **Read:** reviews 1 to 10, as the brief asks.
- **Not read:** review 11, the other reader's round 7 review. A round 7
  review of mine was stopped unpushed when round 8 superseded round 7.
  It is not in the repository.
- **Not read:** the other reader's round 8 review. None was on main
  when I wrote this review. When I pushed, reader A's had landed as
  review 12 (`c9f707a`), so this one is review 13. I have not opened that
  file. Its commit subject names `construct._code` as rule 11's encoding.
  I checked that function myself after seeing the subject, and corrected
  the BB1 bullet below, which had said I found no build encoding. The
  finding and its direction are unchanged.
- **Reviewed:** [note 101](../../theory/101-chart-cells-across-methods-resolution.md)
  at `918d60e1`. `measure.py` is unchanged since `40c0b9c1`.
- **Declared question:** do the note's claims follow from its inputs, and
  does the cited text give the rule?
- **Method:**
  - I read the round 8 diff against round 7 in full.
  - I read note 15 §7.18 rule 11's tie clause and note 35 L1 (and its
    summary in note 15 §7, "Generate the gate bank").
  - I read note 101 at `11b596e0` (round 4), §7.
  - I looked for a canonical encoding of builds in grade 4's tools:
    `grep -i canonical content/grade4/procedure/tools/*.py`.
  - I ran `measure.py` and review 10's check.

## Checked (holds)

- **The locate term.** Note 80 §3.1 counts carriers and the values on
  them. In the board build no drop lands on a cell. Pricing a cell
  destination would break note 80's `pv.ones` tie (n_t + r = 11) and
  reverse the adopted carry case. Settling the conflict from the adopted
  results (CLAUDE.md step 2) gives: cells unpriced. A sourced destination
  term would be a change to notes 78, 80 and 81, and §6 records it as
  one.
- **O2′ and C″ tie in study minutes under the adopted model.** They have
  the same keys, so the same copies, and the same commits and responses.
  No declared term reads the cells.
- **Rule K per play on copies.** Per-occurrence dominance, which
  `measure.py` checks, implies dominance at every play. On the bank:
  - 7 families: instance keys need no more copies at any occurrence and
    fewer somewhere. The copy totals are `closest_left` 4 to 1 and 6 to 1,
    `estimate_total` 19 to 4 and 0 to 0, `rect_perimeter_units` 6 to 2,
    and the four families dominated before.
  - `mul_then_add`: one copy each way, both in MCAS-2025-29a, one per
    method. Its input, "the instance's draw over Θ and the method mix",
    is now named correctly (review 10 Z2).
- **What runs on keys.** Instance keys in the 7 families, and trace keys
  (the status quo) in `mul_then_add`, recorded open.
- **C″ dominates O1.** C″ changes no cell of any problem O1 builds, and
  it builds the four that O1 refuses.

## Findings

**BB1. The tie-break that selects C″ over O2′ is not given by the cited
texts. Rule 11 does not define the order of its canonical encoding. Note
35's length-then-lexicographic order is for gate realizations. And the
note's own round 4 found that grade 4's selection does not encode cell
assignments.**

- §7, "Cells under the adopted model": "Rule 11 settles a tie between
  builds by the 'least canonical encoding of the whole tuple'. The
  project orders canonical encodings by length, then lexicographically
  (note 35). … Where they differ, C″'s encoding is shorter. So the
  tie-break selects C″."
- **Note 35 is about something else.** Its order is L1's, "Generate a
  canonical gate bank": "Order **realizations** by constructor count,
  then by the length and lexicographic order of a canonical encoding of
  **the derivation and its realization**." Note 15 §7 carries it as rule
  1 of the gate bank ("Rank realizations by constructor count, then by a
  canonical encoding"). It orders gate realizations of a registered
  task. It does not define rule 11's encoding of a build tuple.
- **Rule 11's own text** gives "least canonical encoding of the whole
  tuple **under renaming**; a perfectly symmetric orbit is returned as
  the orbit". It says nothing about what the encoding contains or how
  encodings are ordered.
  - A chart's cells are positions whose indexes are names, so renaming
    reaches them. Whether a count enters as a number or as a list of
    cells decides which build is shorter.
  - As a number, "22" is not shorter than "5", and it comes first
    lexicographically.
  - As a list of cells, as `translation.json`'s `chart.cells` stores
    them, C″ is shorter.
  - Neither encoding is declared as rule 11's.
- **The note said so itself in round 4.** At `11b596e0` §7 reads:
  "grade 4's translate stage encodes templates and layout ids, not cell
  assignments, so it has no encoding to break this with." Round 8 now
  relies on such an encoding without saying where it comes from or
  withdrawing that sentence. There is one build encoding:
  `procedure/construct.py` `_code`, which `joint_best` uses to break ties
  ("ties by _code"). It encodes each type's mode and template and each
  family's layout id. It encodes no cells. Under it, C″ and O2′ have the
  same code, so the tie-break that exists does not separate them. (My
  first search covered only `content/grade4/procedure/tools/`.)
- **Equal counts.** §7 says that where counts are equal "the two
  assignments can coincide". Where they are equal but the assignments
  differ, which one the lexicographic order picks is not shown, so
  "selects C″" is not shown there either.
- **What follows if the tie-break does not apply.** O2′ and C″ tie, both
  dominate O1, and both are undominated feasible choices (note 37 Q3, as
  §7 quoted it in round 4). The status quo O1 cannot run for the four
  problems. Some rule has to pick between O2′ and C″, and it has to come
  from a text that governs.
- **For a pass, one of these:**
  - Source rule 11's encoding and order from a governing text (a
    decision, or note 15 §7.18), show that C″'s build encodes first under
    it, and withdraw round 4's "no encoding" sentence.
  - Or state the tie as unresolved by the cited texts, and settle what
    runs by a rule that governs it. One candidate: C″ coincides with the
    status quo O1 on every problem O1 builds, and O2′ does not (it
    changes cells in 9 problems, `measure.py`). But "closest to the
    status quo" would itself need a source.
  - Or treat the choice of an encoding as a declared convention under
    rule 6, published by its owner, and cite it.
