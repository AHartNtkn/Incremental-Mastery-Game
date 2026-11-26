# Trace review 22 (P step 4: trace changes, certificate proofs, certifier)

Independent reviewer, 2026-11-26. Scope: the two commits since
[review 21](trace-review-21.md) passed, 44d5b05 (LOG item 81) and c6c6070
(LOG item 82, `proofs/`, `tools/certify.py`, `tools/prove.py`). Governing
texts: note 15 §7.15, §7.16 rules 1–13, §7.18; resolution of problem 38
§§1, 3, 6; `TRANSLATE.md`; LOG items 26, 80, 81, 82. Reviewer brief:
brainstorm 08 §5.

Everything was run on a clean export of c6c6070. The shared working tree
had uncommitted edits by another thread (`catalog.py`, `certify.py`,
`build.py`, `TRANSLATE.md`, an untracked `translation.json`); none of
them is reviewed here. Some of them address findings H-1 and H-2.

What was run:

- `tools/build.py` then `tools/split_anchor.py`: the committed bank is
  reproduced exactly (no diff in `bank/`).
- `tools/prove.py`: 13,133 table tuples, 0 refused; 6 families, 0 failed
  replays.
- Every changed helper on real traces: `order_whole` (MCAS-2026-29, both
  methods), `order_units` (MCAS-2026-13), `round_cards` (MCAS-2026-12a–d
  and a generated target 10,000), `compare_whole_test`, `other_rectangle`
  (whole support, 56 instances), `expanded` (one nonzero digit),
  `frac_compare` callers.
- The certifier's grid against each draw's signature, and every bank
  problem's givens against its family's certified support.
- A structured search of the six proved families (about 45 s each, one
  process): digits biased to 0, 1, 5, 9; small differences for
  `sub_multi`; rounded values near 950–999 and 100–160 for
  `estimate_total`. Every instance was run through `run_instance` and
  compared with the certificate's evidence (to 10⁻⁶) and the proof's
  largest results. Results are under "Proofs" below.

## Verdict: fail

The trace changes of LOG item 81 are right in substance, but the
certificates do not cover Θ: the grid drops draw arguments that the
families' own sampled problems use, and two bank problems lie outside the
certified support, one of which has no worked solution at instances of
the uncertified part (H-1, H-2). `run_instance` checks less than §6
requires per instance while LOG item 82 says "certified" (M-1). Four
Medium findings in the traces and the proof checker follow.

## Findings

### High

**H-1. The certified Θ omits draw arguments, and one omitted part has
no worked solution.** *Location:* `tools/certify.py` `grid()`;
`certificates/equiv_test.json`, `model_product.json`,
`model_product_test.json`, `from_words.json`. *What is wrong:* `grid()`
ranges only over draw arguments that are also keys of the family's
declared `params`. Arguments not declared are left at their defaults:
`equiv_test` `over1` (False only), `model_product` and
`model_product_test` `unit` (False only), `from_words` `digits` (5 only,
while its declared `n` runs from 1,000). The bank's own problems use the
omitted values: MCAS-2025-38 is drawn with `over1=True`, MCAS-2025-30
with `unit=True`. Enumerating `equiv_test` with `over1=True` (60
instances) gives 2 where the solver cannot write a trace:
`{a_n: 11, a_d: 6, c_n: 22, c_d: 12}` and `{11, 6, 33, 18}` both fail
with `div.qdigit out of bounds on [22, 11]` / `[33, 11]`. The
certificate reports 60 instances, 0 failures. (`model_product*` with
`unit=True`, 18 instances each, and `from_words` with 4 digits, 9,000
instances, all pass.) *Rule:* §7.18 rule 12 ("certify the whole declared
parameter set"; an uncovered cell is an outstanding obligation and the
family is not certified); resolution §6 item 1. *Verdict:* fail.

**H-2. Two sampled problems are outside their family's certified
support.** *Location:* `tools/mapping.py` with `certify.py`; bank
MCAS-2025-38 (`equiv_test`) and MCAS-2026-7 (`angle_sum`, drawn with
`total=142`). *What is wrong:* `TRANSLATE.md` §4 defines Θ as the support
of the draw over its default arguments, but a bank problem's instance
can be fixed by a draw argument whose default is `None` or by released
givens. Checking every bank problem drawn with such an argument against
its family's enumerated support: 13 of 15 are inside it; these two are
not (`angle_sum` with no `total` draws parts from 15 to 95 directly,
while `total=142` cuts 142 into parts of at least 10). So the
certificate does not cover the source's own obligation. The draw's
support and the sampled family disagree, and nothing reports it. *Rule:*
§7.18 rule 1 (the input is the family) and rule 12; resolution §6
("Restriction of Θ": an omitted parameter of a mandatory Θ is a coverage
failure to record). *Verdict:* fail.

### Medium

**M-1. `run_instance` checks less than §6 requires, and LOG item 82
calls the result "certified".** *Location:* `tools/certify.py`
`run_instance`; LOG item 82 last paragraph; `proofs/README.md` "What a
certificate must establish". *What is wrong:* per instance it checks
that the solver completes, that the checker accepts each trace's last
result, and it records e and the largest result. It does not check:

- the answer relation in the other direction (that the checker rejects
  wrong responses; rule 3: "both directions");
- the per-cell correspondence of §6 items 2–3 (initial layout, successor
  occurrences, admitted routes, subhistory irredundancy, masses for g);
- §6 item 4 (no extra admitted method, the guess rate).

At step 4, with no interfaces, those cannot yet be checked. They are
outstanding obligations (G10, G16 at step 6). The certificate files and
LOG item 82 should say that, and not "each family is certified over its
whole support". In addition the docstring says an instance where a
recorded template has e ≤ 0 is an outstanding obligation, but
`run_instance` never fails on it. Three certificates record
`name.periods|gap-drop: 0.0` (`from_words`, `expanded_words_test`,
`words_compare_test`) with `failures: 0` (see M-4). *Rule:* §7.18 rules
3 and 12; resolution §6 items 2–4; §7.18 rule 14 (a build records the
replay certificate). *Verdict:* fail.

**M-2. `ord.next` cannot fail its step check.** *Location:*
`productions.py` `ord.next` (`run=lambda v: v[0]`); used by `line_up`
(`tools/catalog.py`). *What is wrong:* the result is its first input. The
check never reads the rankings, so a step "791,262 comes first" on the
inputs [791,262, the rankings] passes. Only the final checker catches a
wrong order. The step's result does not follow from its inputs by its
rule; it is restated. (`ord.place` has the same form and predates these
commits; it was not raised before, so it is recorded here as part of the
same finding.) *Rule:* §7.16 rule 2 and rule 12 ("the step check
executes the production on the recorded inputs and fails … on a wrong
result"). *Verdict:* fail.

**M-3. `other_rectangle`: the divide route is promised but untraced on
16 of 56 instances.** *Location:* `tools/catalog.py` `OtherRectangle.solve`
(the `opts` feature) and `solve_all` (`valid` now needs `A // k ≥ 2`).
*What is wrong:* LOG item 82 removes the side k = A (A ÷ k = 1), because it
gives the 1-by-A rectangle again. Where no other side exists — (A, l) =
(6, 2), (8, 2), (10, 2), (14, 2), (6, 3), (15, 3), (21, 3), (27, 3),
(8, 4), (10, 5), (15, 5), (35, 5), (14, 7), (21, 7), (35, 7), (27, 9) —
the method decision still offers "choose a side and divide" and records
the feature "1 by the area and a chosen side always work". There is no
trace for that route, and no refusal is recorded. Choosing side A is a
route a learner can take: the checker accepts [6, 1] for A = 6, l = 2.
The trace cannot be written because `mul.missing_fact` refuses [6, 6].
So the recorded feature is false on these instances. The admitted route
then either has no trace or must be refused with a reason. *Rule:*
§7.16 rule 1 (a decision records the feature that settles it) and rule
11 (one trace per admitted method, or the interface refuses it).
*Verdict:* fail.

**M-4. A forced commit is left in `name.periods`, against LOG item 81's
own rule.** *Location:* `from_words` (`tools/catalog.py`, the
`name.periods` step), and its certificates. *What is wrong:* for a
two-word name ("ten thousand", "fifteen thousand", "twenty thousand",
all in `from_words`' support) the gap-drop has m = 1. The commit has no
wrong response: e = 0 under any template that counts gaps between words.
LOG item 81 removed the three steps with this property and states the
rule. This fourth one, found by the certificates themselves, is neither
removed nor reported. It also changes the selection: the bank-only
`translation_types.json` gives `name.periods` gap-drop e = 0.8, while
the certified least is 0, so the type cannot take a drag. *Rule:* §7.18
rule 8 and LOG items 26, 81; §7.18 rule 12 (a certificate's failure is
an outstanding obligation). *Verdict:* fail.

**M-5. `prove.py` does not perform two of the checks the README says
refute a proof, and its set of keys comes from sampling.** *Location:*
`tools/prove.py` `prove()`; `proofs/README.md` "A replay … refutes the
proof if … it disagrees with a value the proof claims is fixed by the
cell". *What is wrong:*

- For "exact" pairs the code keeps only the least e per cell. The set
  `vals` is computed and never used. So a replay that disagrees with a
  value claimed fixed in its cell is never detected, and the exact value
  is simply the sample's least.
- The (type, template) pairs and largest results written are those that
  occur in the 402 replays per cell. A type that occurs in Θ but in no
  replay (for example `ans.state` in `sub_multi`, which needs a − b ≤ 9,
  about 0.2 % of a (4, 4) cell) is missing from the certificate. The
  proof's list of types is not compared with the certificate. In this
  run every listed type was hit, so no value is wrong today.

The certificate's content still depends on sampling, which TRANSLATE.md
§4 and the README exclude ("sampling never certifies a family"; "a replay
never sets a value"). *Rule:* §7.18 rule 12; resolution §6 item 3 ("bound
or compute costs and evidence over the entire cell"). *Verdict:* fail.

### Low

**L-1. Two lemmas claim tables wider than they enumerate.**
*Location:* `proofs/lemmas.md` L2 and L7; `tools/prove.py` tables.

- L2 claims every input of three-number column addition is in table L2.
  A carry into a column of three 0s writes `pv.bring_down` on
  (c, 0, 0, 0), which is not in the table. For example 105 + 105 + 105
  gives (1, 0, 0, 0) in the tens. The production accepts it, and
  `estimate_total` never reaches it: its tens are all 0 with no carry,
  and three hundreds 0s occur only for 1000 + 1000 + 1000, with nothing
  carried in. So the family proof stands, but the lemma as stated is
  false.
- L7 cites table rows `ord.decide_settled` [0, 1], [0, 1, 2, 3] and
  `ord.decide_next_place` [0, 0, 0, 0], [0, 1, 1]. The real inputs are
  any rank list, such as [1, 0], [1, 0, 1, 1] or [0, 0]. The
  productions' bound is only "is a list", and the key is chosen by the
  same test the run applies, so nothing is out of bounds.

Several bounds (`pv.combine` on the rounded sums, `rel.join`, `ord.next`,
the method steps) are argued in the text, not tabled. That is acceptable
as proof, but the README says the bounds "rest on finite tables".
*Rule:* resolution §6 ("checked in a decidable language or discharged by
a checked mathematical proof"). *Verdict:* pass with correction.

**L-2. Certificates round e to 6 places, which can overstate it.**
*Location:* `certify.py` and `prove.py` (`round(e, 6)`). *What is wrong:*
a number-field with m = 10⁷ has e = 0.9999999, recorded as 1.0. The
search found it at every `add_multi` instance. No selection changes,
because e\* ≤ 0.5, but G14 requires that the record never overstate e.
Round down. *Rule:* §7.18 rule 8; G14. *Verdict:* pass with correction.

**L-3. `card.decide_high_free` at the new place-count site records the
wrong feature.** *Location:* `RoundCards.solve`, the
`len(H) > len(cards)` branch. *What is wrong:* the decision's options
carry the feature "the card equals the bound's digit in this place". Here
it is settled by comparing the count of cards with the places of the
greatest number. Sharing the key with the per-place decision is
consistent with §7.15 item 13 (keyed by goal and option). The trace
itself (count places, count cards, compare, decide; the decision an input
of every later `card.put`) is one a careful teacher would accept.
*Rule:* §7.16 rule 1. *Verdict:* pass with correction.

**L-4. LOG item 81 and `translate.py` state a false premise about
`ans.state`.** *Location:* LOG item 81 ("`ans.state` occurs only for
answers of two or more parts"); `translate.py` `candidates`, the
slot-fill refusal ("a one-part answer has no step"). *What is wrong:*
LOG item 26 keeps `ans.state` for a one-part answer produced earlier.
The bank has 10 such steps (MCAS-2024-28c s37, MCAS-2025-14d, MCAS-2025-6
s26, MCAS-2026-18, NYSTP-2024-39 s23, NYSTP-2026-19 s80). The
`expanded` change of LOG item 82 adds more (n = 50,000 gives
`ans.state` on [s3]). The selection is unchanged, because the
multi-part occurrences force a field under one template per type (rule
7d), but the recorded reason is wrong. *Rule:* §7.18 rule 14 (a failed
check names its cause). *Verdict:* pass with correction.

**L-5. Θ restrictions are not recorded as restrictions.** *Location:*
LOG item 82: the `equiv_numerator_model` draw now rejects k·a_d > 12,
which loses (5, 3) and (6, 3), 2 of the 10 (a_d, k) pairs. *What is
wrong:* `mixed_*` (two whole numbers) is a correction of the family to
its description. `equiv_numerator_model` is a restriction to what a
production supports (`cnt.parts` ≤ 12). Rule 12 requires the lost cases
and mass to be recorded, the law conditioned and rule 4's checks
recomputed. LOG item 82 records the change but not the lost mass. The
source item is inside the retained scope. *Rule:* §7.18 rule 12;
resolution §6 "Restriction of Θ". *Verdict:* pass with correction.

**L-6. The half benchmark is withdrawn by a production bound.**
*Location:* `productions.py` `_half_settles` (numerators > 12). *What is
wrong:* comparing 13/24 with one half is a method a teacher accepts, and
doubling 13 can be done by `multiply`. The refusal is recorded with a
reason (LOG item 82), which meets rule 11's "or the interface refuses
it", but the reason is about a production's bound, not the subject. No
instance in any certified support is affected: a search of every
enumerable family found none where the withdrawal removes a method that
would settle. *Rule:* §7.16 rule 11. *Verdict:* pass (judgment call,
recorded).

**L-7. Small inconsistencies.**

- Code comments cite "LOG item 80" for the changes of LOG item 81
  (`catalog.py` `insert_all`, `line_up`, `RoundCards`; `productions.py`
  `ord.next`).
- `_order_group` still emits `ord.decide_settled` / `ord.decide_next_place`
  at the ones, where `compare_big` no longer decides (§7.15 item 13). No
  instance reaches it: `order_whole`'s numbers always differ above the
  ones.
- `prove.py`'s `EdgeRNG` "least and greatest instance" is the all-first
  and all-last choice path, not the least and greatest instance.
- `certify.py` dedupes by Python `hash()` of the JSON, a 64-bit key, so
  a collision would silently drop an instance. The chance is negligible,
  but it is not exact.

*Verdict:* pass with correction.

## What passes

- **LOG item 81, the forced placements.** The first item of an insertion
  (m = 1: an empty row has one gap), the last card of a card puzzle (one
  card, one place), and the last number when lining up are commits with
  no wrong response, so they are rightly not steps. The checks that let
  the last card go there stay, and they keep their rivals ("too small",
  "too big"), so a stuck permutation still backs up. `ord.next` is a
  separate recognition from `ord.place`: picking the number for the next
  place, against picking the place for a given number. The two keys are
  right by §7.15 items 9 and 10, apart from M-2. `contexts_of` counts are
  right: `ord.place` m = row + 2 starts at 2, and `ord.next` m = 4, 3, 2.
- **`compare_big` at the ones.** No place is left, so "compare the next
  place" has no binding and the decision has no rival (§7.15 item 13).
  `compare_whole_test` with 123,456 against 123,457 ends on `cmp.digits`
  and goes straight to the test. Callers (insertion, rounding, the mass
  range) use the sign and are unaffected.
- **`round_cards` with a 5-place bound.** Before the change the
  thousands of 10,499 (0) was compared with the cards, wrongly. The new
  steps are correct, and the generated trace for cards 9, 8, 5, 0 →
  least 9,508 is right throughout.
- **`mixed_*`, `expanded`, `other_rectangle`'s `has_fact`.** These are
  correct; `has_fact` agrees with the recall routes written.
- **The proofs' arithmetic.**
  - L1, L3, L4, L5, L6 and L8 were checked line by line against
    `column_add_many`, `_bring_down`, `column_sub`, `as_number`,
    `compose`, `compare_big`, `round_digit`, `round_half`, `add_any` and
    `digit_value`. Every case of the control flow is covered, including
    a carry into a column of 0s, lending across 0s, a leading 0 left by
    lending, and H = 9 rounding up.
  - The invariants are right.
  - Largest results and evidence bounds are right: `copy` m ≥ 2 in each
    family, `ord.by_digit` ≥ 0.99, `ord.next` and `ord.place` least 0.5.
  - The structured search found no failure, no evidence below a
    certificate value beyond rounding, no result above a proof's bound,
    and no unlisted type: `add_multi` 181,249 instances, `sub_multi`
    176,109, `estimate_total` 14,051, `order_whole` 45,307,
    `digit_ratio` 297,748, `digit_ratio_test` 265,616.
- **The README's lower-bound argument.** It is sound. Every binary
  decision type has both candidates at e = 0.5, so e\* ≤ 0.5 and every
  tuple's least e is ≤ 0.5. A pair bounded below by b ≥ 0.5 then passes
  e > 0 and e ≥ e\*, cannot lower e\*, and cannot change any tuple's
  least e. That holds in `joint_best`'s decomposed path and in
  `brute_best`. Its premise, every bound ≥ 0.5, holds (0.5 and 0.99) but
  is not checked by `prove.py`.
- **Cells cover Θ as `certify.py` defines Θ.** The cells are the grid's
  argument combinations, whose union is that Θ by construction. The
  definition of Θ is what fails (H-1, H-2).
- **The certifier's enumeration.**
  - `BranchRNG` is a correct depth-first walk of the choice tree:
    `randint` is inclusive, `sample` yields ordered draws without
    replacement, and `shuffle` gives every permutation.
  - Every draw uses `random()` only as a threshold test (0.3, 0.5, 0.6),
    and 0.0 and 0.999999 fall on both sides of each.
  - No draw uses another random function, or module-level randomness.

## Findings by severity

- High: H-1 (grid omits draw arguments; `equiv_test` `over1=True` has
  unsolvable instances), H-2 (two bank problems outside the certified
  support).
- Medium: M-1 (`run_instance` checks less than §6; e ≤ 0 is not flagged;
  "certified" is overstated), M-2 (`ord.next` step check is vacuous), M-3
  (`other_rectangle` divide route promised but untraced on 16
  instances), M-4 (forced `name.periods` commit kept, e = 0 not
  reported), M-5 (`prove.py` exactness and key set rest on sampling).
- Low: L-1 (lemma tables narrower than claimed), L-2 (rounding
  overstates e), L-3 (wrong feature on the new `card.decide_high_free`),
  L-4 (false `ans.state` premise), L-5 (Θ restriction not recorded), L-6
  (half benchmark withdrawn by a production bound), L-7 (small
  inconsistencies).
