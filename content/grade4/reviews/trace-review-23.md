# Trace review 23 (P step 4: translation rework after review 22)

Independent reviewer, 2026-11-26. Scope: the work since
[review 22](trace-review-22.md) failed, at 4a7e76b: commits 6ed89cb,
05e17e6 and 0286f2a (LOG items 83–85 and the section "Translation rework
after review 22"), `TRANSLATE.md`, `proofs/`, `tools/{certify, prove,
translate, catalog, teacher}.py`, `productions.py`, `certificates/`,
`translation.json`, `domain/families.json` and the changed bank traces.
Governing texts: note 15 §7.16 rules 1–12 and §7.18 rules 1–14;
resolution of problem 38 §§1, 3, 6; note 36 (definition of a route);
note 56 §§1, 4, 6; decisions of 2026-11-25 and 2026-11-26 ("The workflow
is correct by construction", "Grade 4 stores only irredundant methods").
Reviewer brief: brainstorm 08 §5.

Everything was run on a clean export of 4a7e76b in a scratch directory,
so no file of the repository was written.

What was run:

- `python3 procedure/check.py content/grade4 --stage translate`: passes
  (0.2 s; it reproduces the record from the stored certificates).
- `tools/certify.py` on every enumerated family with at most 1.2 million
  instances (91 of the 98), 0 failures. 88 certificates are reproduced
  field for field except the timing; for `angle_sum`, `mul_test` and
  `mul_1digit` the rerun's instance counts and failures match (their
  scratch outputs were overwritten before the field comparison). The seven largest (`add_missing`,
  `between_test`, `dec_compare_test`, `frac_sum_test`, `mixed_sum_test`,
  `round`, `round_test`; 2–11.6 million each) were not rerun.
- `tools/prove.py`: 14,121 table tuples, 0 refused; 10 families, 0
  failures. The certificates are reproduced.
- `tools/translate.py --record` against the stored certificates:
  `translation.json` is reproduced exactly (213 types, 164 drag, 49
  entry; 108 of 108 families "certified").
- An independent replay of the ten proof families, 20,000 seeded draws
  each (a different seed from `prove.py`'s), through `run_instance`,
  compared with each certificate's least e and largest results, and with
  the proof's list of types: no failure, no value below a recorded e, no
  result above a recorded bound, no type the proof does not name.
- Every bank problem's answer against its family's checker with the
  `wrong()` perturbations: every one has a non-structural perturbation
  the checker refuses.
- The step types in every certificate against the step types of the
  record and of `split.json`; the step dependencies of every bank trace;
  the draw arguments of every family against its declared parameters;
  the changes to `families.json` since 44d5b05; `ord.next` and
  `ord.place` on hand-made inputs; `other_rectangle` on the 16 instances
  of review 22 M-3; the lost masses of the two `restricted` records.
- The changed traces read as a teacher would: MCAS-2024-39, MCAS-2025-1,
  MCAS-2025-38, MCAS-2026-37, MCAS-2024-12c, and the four that lost a
  method in LOG item 85.

## Verdict: fail

Review 22's two High findings are fixed: every draw argument is now a
declared parameter or a pin, the grid covers them, and all 173 sampled
problems are instances of their families' Θ. Most Medium and Low
findings are fixed too. Two new High findings stop the step. Five step
types occur in the certified Θ but have no unit and no template, so the
build does not realize the families it marks certified (H-1). And the
irredundancy LOG item 85 claims is a pairwise test between stored
methods, not note 36's: a method kept as the only one still contains a
failed try that LOG item 85's own argument removes, and most traces
contain steps no later step consumes (H-2). Review 22 M-2 is fixed for
`ord.next` but not for `ord.place` (M-1). Constructors and checks were
changed without the `decisions.md` entries note 56 §6 requires (M-2).

## Findings

### High

**H-1. Five step types occur in Θ but have no unit and no template.**
*Location:* `tools/translate.py` `record()` (the candidates are built
from `contexts()`, the bank's steps only, and the certificates' values
are looked up for those types only); `split.json` (211 atoms);
`certificates/closest_left.json`, `dec_plot.json`, `factor_test.json`,
`factors.json`, `factors_story.json`, `multiple_with_factor_test.json`,
`prime_test.json`, `round_cards.json`. *What is wrong:* the certificates
enumerate or prove Θ and record evidence for every type they meet. Five
of those types occur in no bank trace, so the record has no candidate,
no selected template and no mode for them, and no atom owns them:

| Type | Family | Instance of Θ |
|---|---|---|
| `card.decide_too_small` | `round_cards` | cards 0, 1, 2, 3, target 1,200, unit 100, want least |
| `card.decide_places_free` | `round_cards` | cards 6, 9, 0, 2, target 10,000, unit 1,000, want least |
| `test.ends_0_or_5` | `factors`, `factors_story`, `factor_test`, `multiple_with_factor_test`, `prime_test` | `factors` n = 51 |
| `dec.in_units` | `dec_plot` | x = 0.1 on 0 to 1 in 10 intervals |
| `cmp.decide_more_places` | `closest_left` | goal 999, parts 50 and 50, options 900 to 1,050 (the proof's own witness) |

The compiler refuses a step type with no record (note 56 §4), so no item
can be built at these instances, yet every one of these families is
recorded `certified`. `card.decide_places_free` is the key review 22 L-3
asked for; it was added to a branch no bank problem reaches.
`card.decide_too_small` is the type LOG item 85 says is "gone" (see
H-2). *Rule:* §7.18 rule 7(d) (one template per step type, used in every
occurrence) and rule 14 (the selected template per type); rule 12 (an
instance that cannot be realized is an outstanding obligation and the
family is not certified); resolution §6 item 4 ("one common interface
per type over the union of cells"); §6 "Restriction of Θ" (a type
belongs to the family's scope exactly when it has a witness there).
The record must either carry these types (with witnesses that give them
atoms and anchors, as P permits) or restrict Θ and record the loss.
*Verdict:* fail.

**H-2. "Only irredundant methods are stored" holds only between stored
methods, not by note 36's definition.** *Location:* `catalog._admitted`;
LOG item 85; decision "Grade 4 stores only irredundant methods";
`RoundCards.solve`; every family's traces. *What is wrong:* note 36
defines a route as a sequence of commits reaching a state the checker
accepts, admitted only if no proper subset of its commits is a success.
LOG item 85 states that definition, but `_admitted` only drops a method
whose step set contains another stored method's, and it does nothing
when a family has one method. Two consequences:

- *A failed try survives where it is the only method.* In `round_cards`
  with want least or greatest, the single taught method tries the
  smallest (or largest) card left, meets one that does not fit
  (`card.decide_too_small` / `card.decide_too_big`) and goes on. The
  failed try's steps feed no later step: the next `card.smallest_left`
  takes the untried cards, which are givens. At cards 0, 1, 2, 3, target
  1,200, unit 100, want least, the trace tries 0 in the thousands and 0
  in the hundreds before reaching 1,203; dropping those six commits
  leaves commits that reach the same accepted answer. This is exactly
  the case LOG item 85 removed for want any ("dropping the failed try
  leaves the other method, which succeeds"), so either both are routes
  or neither is. This is also why `card.decide_too_small` is still in Θ
  (H-1).
- *Steps whose result nothing uses.* In the 401 traces of the bank,
  1,909 top-level steps are not ancestors of the last step. Most are decisions
  (`add.decide_no_carry` 100, `sub.decide_no_regroup` 83,
  `frac.decide_same` 60, `div.decide_divide` 48, the `meth.*` and `*.meth_*`
  choices) and checks (`test.equal` 57). In `other_rectangle`
  (MCAS-2024-12c, "1 by the area") the width, both `test.equal` checks
  and the whole perimeter comparison feed nothing; the answer is
  `fac.one`'s pair. Under ✓_G, which decodes the final response (§7.18
  rule 1), each such method contains a smaller success and is not
  irredundant. `compile.ts` avoids this only by grading success as
  "every step of some stored method is committed", which makes the
  stored methods the definition of success; then a pairwise test is all
  that can fail, and it certifies the list it is given.

Where a step really is required, the dependence belongs in the trace: a
decision is an input of the steps it settles (`round_cards`' `card.put`
already takes its decisions), and a check the answer rests on is an
input of the answer. Where the source claim needs it (the different
perimeter), the answer and ✓ must carry it. *Rule:* note 36 (Setting:
route, admitted, irredundant); §7.16 rule 11; §7.18 rules 1 and 13 (3);
decision 2026-11-25 "certification against a hand-written list
certifies the list". *Verdict:* fail.

### Medium

**M-1. `ord.place` still cannot fail its step check** (review 22 M-2,
half fixed). *Location:* `productions.py` `ord.place`; `catalog.insert_all`.
*What is wrong:* `run` returns its first input, and `in_bounds` only
checks the shape of the comparisons (every one but the last "<", the
last "<" or ">"). Where the number goes is only in the reason text, so a
wrong placement cannot be a wrong result. In a row 5, 9 the number 7
must be compared with 9 ("<") and 5 (">") and go after 5; the step
`ord.place` on [7, "<"], "place 7 at the start of the row", passes the
check. The result (7) also does not say which gap was chosen, so the
gap-drop's one accepted gap cannot be read off the trace. `ord.next` is
fixed: it now fails unless the number taken is below every number left
(`[7, 5, …]` is refused). *Rule:* §7.16 rule 1 (a step records its
result), rule 2 and rule 12 ("fails … on a wrong result").
*Verdict:* fail.

**M-2. Constructors and checks were changed without `decisions.md`
entries.** *Location:* commits 6ed89cb and 0286f2a; `docs/decisions.md`.
*What is wrong:* note 56 §6 and the decision of 2026-11-26 make every
change to a constructor, check, test or gate a change of procedure that
needs an entry in the same commit naming the rule it implements and
showing the old code misread it, "never to make a failing case pass".
Only `_admitted` has one. Without one:

- `certify.wrong` gained the perturbation 10r + 1 in 0286f2a "since an
  answer chosen from a range has right neighbours", that is, because
  checkers accepted r ± 1 and the new check failed them;
- `teacher.Trace.pick` (the step builder) now keys each occurrence of a
  method choice separately;
- `prove.py` gained the type-set, bound and within-cell checks, and
  `certify.py` the bank-membership and checker tests (the substance is
  right; the entries are missing);
- the declared ranges in `families.json` were set to the draws' supports
  (L-3), which is the expected value of the certificate's "ranges
  differ" comparison.

*Rule:* note 56 §6; decision 2026-11-26 "The workflow is correct by
construction" (editing checks and constructors); `CLAUDE.md` rule 12.
*Verdict:* fail.

### Low

**L-1. Some field response counts are not derived from a published
language.** *Location:* `translate.candidates`: `name.periods`
word-field m = 10⁷, `ord.place` word-field m = 10⁷, `card.put`. *What is
wrong:* the word-field's language is "one word or phrase of the type's
vocabulary", but `VOCAB` publishes no vocabulary for `name.periods`. If
it is the name's words, "ten thousand" allows three phrases, m = 3 and
e = 2/3, not 0.999999, so the record overstates e. No selection changes
(e\* ≤ 0.5). `card.put`'s m is read by parsing "in the thousands" out of
the step's reason, a chosen input, which note 56 §1 keeps apart from
derived values. *Rule:* §7.18 rules 6 and 8; G14 (the record never
overstates e); note 56 §1. *Verdict:* pass with correction.

**L-2. Replays still set the "exact" values.** *Location:* `prove.py`
`prove()`; `proofs/README.md` ("A replay … never sets a value").
*What is wrong:* for a pair the proof does not bound, the value written
is `floor6` of the replays' least. The new within-cell agreement test
can refute a claim of constancy, and each proof argues constancy in
words, but no proof states the value per cell, so the number comes from
the replays. Every value checked against 20,000 further draws per family
agrees. State the values in the proofs (they are simple: 0.5, 2/3,
1 − 1/435, 1 − 10⁻⁷, 1 − 10^−digits) and compare, or reword the README.
*Rule:* §7.18 rule 12; resolution §6 item 3. *Verdict:* pass with
correction.

**L-3. Declared ranges were narrowed to the draws' supports without a
source or a restriction record.** *Location:* `domain/families.json`
(written from `catalog.py`), LOG item 83. *What is wrong:* since 44d5b05:
`factors` n 2–60 → 12–60; `other_rectangle` A 4–90 → 6–72;
`whole_times_test` a_d 3–20 → 3–12 and m 1–81 → 1–82;
`multiple_factor_test` m 2–9 → 4–9 and b 12–60 → 24–60;
`mixed_missing_eq` d 2–12 → 3–10; `between_units` low 1,000–8,999 →
1,500–8,900; `div_place_test` a ≤ 900,000 → ≤ 90,000. LOG item 83 calls
three of these overstated descriptions and four "set to their
supports", but cites no source for either value. If a range came from
the domain description, narrowing it is a restriction to record (lost
cases and mass); if it is only a description, it should be derived from
the support, not typed and compared. The two `lost_mass` values (0.2 and
0.0373) are also typed; both are right (recomputed: 2/10, and 0.03728
for `mixed_sub` conditioned on its draw). *Rule:* §7.18 rule 12 and
resolution §6 "Restriction of Θ"; note 56 §1. *Verdict:* pass with
correction.

**L-4. The record says "certified" where §6 items 2–4 are deferred.**
*Location:* `translation.json` `families.<id>.support.status`;
`TRANSLATE.md` §4 "What a certificate does not check". *What is wrong:*
TRANSLATE §4 now says correctly that route correspondence (§6 items
2–4) is left to G10 and G16 at step 6, and the answer relation is
tested in one direction plus one refused perturbation. The record's
status is still the bare word `certified`, which rule 12 reserves for a
family with no outstanding obligation. Record what the certificate
covers and what is outstanding to the gates. *Rule:* §7.18 rules 3, 12
and 14. *Verdict:* pass with correction.

## Review 22's findings

| Finding | Status |
|---|---|
| H-1 grid omits draw arguments | Fixed. Every non-pin argument is declared (the family decorator refuses otherwise); `equiv_test` with over 1, `model_product(_test)` with unit fractions and `from_words` with 4 digits are enumerated, 0 failures |
| H-2 sampled problems outside Θ | Fixed. All 173 sampled problems are instances (digest membership for enumerations, cell membership and word-for-word redraw for proofs) |
| M-1 `run_instance` under-checks | Fixed in substance (a refused perturbation; e ≤ 0 handled by rule 8; no claim of route correspondence); the record's wording is L-4 |
| M-2 `ord.next` vacuous | Fixed for `ord.next`; open for `ord.place` (M-1) |
| M-3 `other_rectangle` divide route | Fixed. The options are the routes traced; on the 16 instances there is one route and no method step |
| M-4 `name.periods` gap-drop | Resolved as rule 8 directs: the gap-drop is discarded and the type takes a field. Its count is L-1 |
| M-5 `prove.py` | Fixed in part: types compared both ways, bounds ≥ 0.5 checked, within-cell agreement checked, witnesses for attained values. The values still come from replays (L-2) |
| L-1 lemma tables | Fixed: 14,121 tuples, 0 refused |
| L-2 rounding | Fixed: floored in `certify.py`, `prove.py` and the record |
| L-3 wrong feature | Fixed with its own key, but the key occurs only off the bank (H-1) |
| L-4 `ans.state` premise | Fixed in LOG item 81 (struck) and in `translate.py` |
| L-5 restrictions | Fixed: `restricted` with what is lost and its mass |
| L-6 half benchmark | Accepted, as review 22 allowed |
| L-7 small inconsistencies | Fixed (comments, the ones-place decision, a 128-bit digest) |

## What passes

- **Θ and the sampled problems.** Θ is the support of the draw over its
  declared arguments; the decorator refuses an undeclared argument with
  a default other than None, the grid ranges over every declared one,
  and `families.json` agrees with the catalogue for all 108 families.
  Bank membership is exact (instance digests), and for proof families
  the problem's cell is found from the draw's definition and the givens
  are redrawn word for word.
- **The enumerations.** 91 of 98 enumerated certificates were rerun
  from the current code with 0 failures, 88 compared field for field, so
  no rerun certificate is stale.
- **The proofs.** The new proofs (`compare_whole_test`,
  `words_compare_test`, `closest_left`, `dec_closest`) and the updated
  ones were read against the solvers. Their Θ descriptions match the
  draws (`close_pair` does draw every pair of different numbers of the
  given length), the totality arguments cover the control flow, and the
  bounds are right. 20,000 independent draws per family found nothing
  outside them. The `name.periods` least e = 0 is right and attained by
  "ten thousand".
- **Evidence floored and the joint selection.** Every recorded e is
  floored to six places; the record reproduces from the certificates;
  `check.py` reproduces the joint selection.
- **`other_rectangle`'s method decision** (`has_fact` and the recall
  routes agree on every A; the divide route exists exactly when
  "choose a side and divide" is offered).
- **The six bank problems of LOG item 85** no longer store a method that
  contains another stored method; the remaining methods of
  MCAS-2024-12c, MCAS-2024-28b, MCAS-2025-13, MCAS-2025-14d,
  MCAS-2026-12a and MCAS-2026-12d are the direct ones.
- **The changed traces.** The regenerated problems MCAS-2024-39
  (14 × 3/5 against 42/5), MCAS-2025-38 (13/10 against 15/12, both
  methods), MCAS-2025-1 (2/10 against 2/4, three methods) and
  MCAS-2026-37 (44 is not prime) are traces a careful teacher would
  accept: every step is shown, each result follows from its inputs, and
  each reason is in the learner's terms. Comparing by a common numerator
  through the product of the numerators (195/150 against 195/156) is
  correct and within 4.NF.2.
- **"Each choice of method is its own"** (`Trace.pick` keyed per
  occurrence) is right in substance: a forced choice for one comparison
  need not be an option of the next (§7.16 rule 11). Its entry is M-2.

## Findings by severity

- High: H-1 (five step types in Θ with no unit and no template; the
  families are marked certified), H-2 (irredundancy tested only between
  stored methods; a failed try kept where it is the only method; 1,909
  steps nothing consumes).
- Medium: M-1 (`ord.place` check cannot fail; its result does not
  record the place), M-2 (constructor and check changes without
  `decisions.md` entries).
- Low: L-1 (field counts not derived from a published language), L-2
  (replays set the exact values), L-3 (declared ranges narrowed to the
  supports without a source; typed lost masses), L-4 ("certified" with
  §6 items 2–4 outstanding).
