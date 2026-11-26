# Trace review 24 (P step 4: translation rework after review 23)

Independent reviewer, 2026-11-26. Scope: the work since
[review 23](trace-review-23.md) failed, at 910ce0f: commit 72735e2 (LOG
item 86 and the section "Translation rework after review 23"), with LOG
items 81–85 and the section "Translation rework after review 22" for
context; `TRANSLATE.md`, `proofs/`, `tools/{certify, prove, translate,
catalog, teacher, split_anchor}.py`, `productions.py`, `certificates/`,
`translation.json`, `domain/families.json` and `bank/`. Governing texts:
note 15 §7.3 (Σ_D, steps 1–4), §7.16 rules 1–12 and §7.18 rules 1–14;
resolution of problem 38 §§1, 3, 6 (including "Restriction of Θ"); note
36 (Setting); note 56 §§1, 3, 4, 6; decisions of 2026-11-24 to 2026-11-26
("Interfaces never perform a step that is a skill", "Skills come only
from procedure P", "The workflow is correct by construction", "Grade 4
stores only irredundant methods", "Grade 4 certificates: what the checks
implement"). Reviewer brief: brainstorm 08 §5.

Everything was run on a clean export of 910ce0f in a scratch directory,
so no file of the repository was written.

What was run:

- `python3 procedure/check.py content/grade4 --stage translate`: passes
  (0.26 s). The entry set 𝒯 has 50 types; `card.put` is new in it.
- `tools/build.py` then `tools/split_anchor.py` on a second clean export:
  the bank, `split.json`, `anchors.json` and `families.json` are
  reproduced byte for byte (173 problems; 212 atoms, 132 anchored by
  sampled problems, 80 written).
- `tools/certify.py` on the nine restricted or changed families
  (`factors`, `factors_story`, `factor_test`,
  `multiple_with_factor_test`, `prime_test`, `round_cards`, `dec_plot`,
  `equiv_numerator_model`, `mixed_sub`): 0 failures; every certificate is
  reproduced field for field except the timing and, for `round_cards`,
  the order of `lost_examples` (L-4).
- `tools/prove.py`: 14,124 table tuples, 0 refused; 10 families, 0
  failures. The step types each proof names are all bank types.
- The lost masses recomputed independently of `certify.support`:
  `round_cards` by my own enumeration of the draw (unit and want uniform,
  cards an ordered sample, target uniform over the numbers the cards
  make, a rejected draw drawn again), classified by `run_instance`:
  0.329227, 102,288 instances. `closest_left` by a vectorized sum over
  g, d1, d2 and j: 5.96 × 10⁻⁶ (recorded 6 × 10⁻⁶). The uniform ones
  by hand: `factors(_story)` 10/49, `factor_test` 49/720,
  `prime_test` 3/59, `multiple_with_factor_test` 3/63. All agree.
- The seven families not rerun (`add_missing`, `between_test`,
  `dec_compare_test`, `frac_sum_test`, `mixed_sum_test`, `round`,
  `round_test`): 3,000 seeded draws each through `run_instance`, 0
  failures, none outside Θ′.
- Every bank step type against the record (214 = 214, no type missing
  either way; no step type occurs only nested); the 1,927 top-level
  steps of the 321 bank traces that are not ancestors of the last step;
  `ord.place` and `card.put` on hand-made inputs; the diff of 72735e2
  against the `decisions.md` entry it adds.

## Verdict: fail

Most of review 23 is fixed: `ord.place` now records the gap and refuses
a wrong placement of whole numbers, the changed checks have a decision
entry, the field counts of `name.periods` and `ord.place` come from
their languages, and the record says what a certificate covers. The
lost masses are computed correctly from the draws' own distributions,
and no instance inside the recorded Θ′ uses a step type absent from the
bank. But review 23 H-1 is answered by the wrong tool. The step types
the bank does not show are part of Σ_D, which P defines over the support
of D. P provides for them by writing problems. The work instead cuts
their instances out of Θ. That drops 94% of `round_cards` "least" and
every factor list of 51 to 60 from the target distribution, and the
cut depends on which generated problems happened to be drawn (H-1). The
answer to review 23 H-2 is defensible in substance, but it is recorded
only in the LOG and a code comment (M-1), and it leaves review 23's
other half, decisions that feed nothing, untouched (M-2). The L-1
response turned `card.put` into a typed field because of a degenerate
written anchor (M-3).

## Findings

### High

**H-1. The item support Θ′ drops instances whose step types P must
still cover, not instances a template cannot realize.** *Location:*
`tools/certify.py` `run_instance` and `bank_types`; `prove.py`
`PROOFS["closest_left"]`; `translation.json` `families.<id>.support.
item_support` for `round_cards`, `factors`, `factors_story`,
`factor_test`, `multiple_with_factor_test`, `prime_test` and
`closest_left`; LOG item 86 (H-1); decision 2026-11-26 "Grade 4
certificates", third item. *What is wrong:*

- *The premise is false.* LOG item 86 says "a step type gets a unit
  only from the sampled problems' worked solutions (rule 4 of
  `CLAUDE.md`; §7.3)". But §7.3 defines Σ_D = (⋃_{q∈supp D} τ(q)) \ B,
  the steps of the *support* of D, not of the bank. Step 1 draws the
  bank "extended by a generator". Step 3 writes problems that separate
  steps, and step 4 writes anchors where they are missing. This build
  already relies on that: 79 of its 173 sampled problems are "generated
  from the description", and 80 anchors are written. In this very
  commit, `dec.in_units` gained its atom because the generated problem
  MCAS-2026-36 was redrawn (212 atoms). A step type the certificate
  finds in Θ but not in the bank is a member of Σ_D that the bank has
  not yet witnessed. It is not a type that cannot have a unit.
- *§6's restriction is for a template's limits.* Resolution §6 defines
  Θ′ for a fixed template by P(θ): "representable inputs and required
  outputs, geometric bounds, rounding/readability, one-drag limits,
  evidence, valid layout and complete replay". None of these fails at
  `factors` n = 55 or at `round_cards` cards 0, 1, 2, 3, target 1,200,
  unit 100, want least. What fails is the absence of a unit, an upstream
  gap in Split and Anchor. For that case §6 says: "If witnesses may
  still be constructed outside the sampled support, count them where P
  permits", and "If Θ is mandatory, any omitted parameter is a coverage
  failure. Record it and seek another realization." Θ here is the
  family's own declared estimate of D (`families.json`). Nothing
  declares it optional.
- *The target distribution changes, and by chance.* What is lost:

  | Family | Lost | Mass |
  |---|---|---|
  | `round_cards` | every try of a card too small, and the places-free decision | 0.329 overall; 94% of "least" (0.3127 of its 1/3) |
  | `factors`, `factors_story` | every n from 51 to 60 | 0.204 |
  | `factor_test` | k = 5 with n from 51 to 99 (49 of the 90 k = 5 instances) | 0.068 |
  | `prime_test` | 53, 55, 59 | 0.051 |
  | `multiple_with_factor_test` | m = 56 with k = 5 | 0.048 |
  | `closest_left` | the option 1,050 | 6 × 10⁻⁶ |

  `test.even` is in the bank and its twin `test.ends_0_or_5` is not.
  `card.decide_too_big` is in the bank, through MCAS-2026-12b (want
  greatest), and `card.decide_too_small` is not. So "greatest" keeps its
  failed tries, which LOG item 86 says "the item poses", while "least"
  keeps 6% of its mass. Which side survives depends on the seeds of the
  generated problems (`build.instance`, `random.Random(key)`). A redraw
  of MCAS-2026-12d, which is generated, to a "least" instance with a card
  too small would restore the lost mass, exactly as the redraw of
  MCAS-2026-36 restored `dec.in_units`. Rule 14 says a translation
  "never authorizes a different target distribution". `card.decide_places_free`,
  the key review 22 L-3 asked for, now exists only outside Θ′.
- *Rule 12's other obligations for a restriction are not met.* Rule 12
  says to "condition the law". No generator or compiler conditions on
  Θ′. `certify.in_scope(fid, g)` (line 181), the only membership test, is
  shadowed by `in_scope()` (line 349) and is never called (L-2).

*Rule:* note 15 §7.3 (Σ_D over supp D; steps 1, 3, 4); §7.18 rules 12
and 14; resolution §6 "Restriction of Θ" (the template predicate; "count
them where P permits"; "if Θ is mandatory … seek another realization");
decision 2026-11-25 "Research, procedures and decisions are binding"
(no shortcut). *What would fix it:* for each type the certificates find
outside the bank, add a bank problem of its family that shows it, under
P step 1's generator or step 3's written problems, and record its
origin. Then rerun Trace, Split and Anchor, and certify the full Θ. A
restriction stays only where a template predicate of §6 fails, and then
the law is conditioned where items are drawn. *Verdict:* fail.

### Medium

**M-1. The success predicate ✓_G is changed for every item, but only the
LOG and a code comment record it.** *Location:* `translate.record`
(`"success"`, with its comment citing LOG item 86); LOG item 86 (H-2);
`docs/decisions.md` (no entry); `translate.candidates` (`card.put`,
`name.periods`, `ord.place` counts). *What is wrong:* LOG item 86 reads
§7.18 rule 1's "including required scored work", together with decision
2026-11-24 "Interfaces never perform a step that is a skill", as "every
step of one stored method is scored work". So a route succeeds only when
it completes a stored method, and note 36's irredundancy reduces to
"contains no other stored method".

The reading is supported. §7.16 rule 5 fails conformance for "a trace
step with no commit", so an admitted route must commit every step of its
method. Rule 11 lets the interface "refuse" a route that matches no
stored trace. I accept it in substance. But it settles a conflict
between note 36 (admitted against the checker) and §7.16 rules 4 and 5,
and it fixes the meaning of success for every item of every subject. By
`CLAUDE.md` ("How to settle an open question", step 2), that resolution
belongs where the conflict lives, as §7.17 did, with the earlier text
pointing to it. By note 56 §6, the new `success` field and the changed
counts in `translate.candidates` are constructor changes that need a
`decisions.md` entry naming the rule. The entry "Grade 4 certificates:
what the checks implement" covers neither. The entry "Grade 4 stores
only irredundant methods" still argues "contains a shorter success",
which is now true only relative to stored methods. *Rule:* `CLAUDE.md`
"How to settle an open question" step 2; note 56 §6; decision 2026-11-26
"The workflow is correct by construction" (editing constructors).
*Verdict:* fail (a record is missing; no artefact changes).

**M-2. Decisions still feed nothing, so a decision can be committed
after the work it settles** (the unaddressed half of review 23 H-2).
*Location:* `teacher.Trace` callers in `catalog.py` (for example
`add_any`/column addition, column subtraction, `factor_pairs`,
`frac.*` comparisons); `compile.ts` (a step is offered once the steps it
consumes are committed). *What is wrong:* review 23 asked that "a
decision is an input of the steps it settles". LOG item 86 does not
answer this. 1,927 top-level steps of the 321 bank traces are still not
ancestors of the answer: `add.decide_no_carry` 100, `sub.decide_no_regroup`
82, `frac.decide_same` 60, `add.decide_carry` 50, `div.decide_divide`
48, `meth.divide` and `meth.recall_factor` 42 each, and others.

Under M-1's ✓_G these steps are required, but not in order. In
`add_multi`'s bank trace, `s6 add.decide_carry` takes `s5`, and the
carry itself (`s7 pv.ones`, `s8 pv.tens`) also takes only `s5`. So the
order s5, s7, s8, s6 is one "the trace allows" (§7.16 rule 5), and the
player can carry first and decide to carry afterwards. G10 replays
orders the trace allows, so no gate will see it. The decision then
records no choice. Its deciding feature is matched to no port it
settles. *Rule:* §7.16 rules 1, 4 and 10 (a decision is posed as a
commit and settles the steps after it); §7.18 rule 3 (decision options,
deciding feature and binding identity matched at the ports); resolution
§6 item 3 (realizable orders). *Verdict:* fail.

**M-3. `card.put` records only its card, and the L-1 fix made it a typed
field because of a degenerate anchor.** *Location:* `productions.py`
`card.put` (`run=lambda v: v[0]`); `translate.candidates` (`card.put`);
`bank/anchor-card.put.json`; `translation.json` `types["card.put"]`
(was card-drop, e = 0.5; now number-field, e = 0.999999). *What is
wrong:*

- The step's result is its first input, the card. The place it goes is
  only in the reason, so the step check cannot fail on a wrong place.
  `card.put` on [4, "it fits", "it fits"] with the reason "put the 4 in
  the hundreds" passes where 4 belongs in the thousands. This is review
  23 M-1's defect, fixed for `ord.place` but not for its twin.
- The new count is "the cards shown and not yet placed", and for the
  written anchor that is its one integer given. So the card-drop has
  m = a = 1 and e = 0 at the anchor, and rule 8 moves `card.put` to a
  number-field in every card puzzle. But a commit whose every response
  is right is LOG item 81's case: there, the last card's placing was
  removed as a step, not handed to a field. Rule 8 also says entry is
  faithful only "when the assessed act is producing the written string".
  Typing the digit of a card that is already chosen and shown is not the
  registered act, which is placing it.

The anchor should pose the step with its place and the cards still free,
and the result should name the place, as `ord.place`'s now does. *Rule:*
§7.16 rules 1, 2 and 12; §7.18 rules 7(b) and 8; LOG item 81.
*Verdict:* fail.

### Low

**L-1. `TRANSLATE.md` §4 is stale.** *Location:* `TRANSLATE.md` §4 "By
enumeration" and "The sampled problems"; LOG item 86 (L-3). *What is
wrong:* §4 still says the enumerator tries "a value below and one above
every threshold of `random()`", but a draw that calls `random()` is now
refused. It describes `restricted` only as "a deliberate correction that
loses part of the source's support", says nothing of Θ′ or the
`item_support` record, and its list of what a certificate establishes
omits that it does so over Θ′. LOG item 86 (L-3) says restrictions are
recorded "only where a draw deliberately loses part of it", which is
contradicted by the six Θ′ records. *Rule:* `CLAUDE.md` repo
conventions (never leave two live versions); §7.18 rule 14. *Verdict:*
pass with correction.

**L-2. The Θ′ membership function is dead code.** *Location:*
`certify.py` lines 181 and 349. *What is wrong:* the second
`def in_scope()`, which lists the in-scope families, replaces the first,
`in_scope(fid, g)`. Calling `certify.in_scope(fid, g)` raises a
`TypeError`. Nothing calls it, which is also why the law is not
conditioned anywhere (H-1). *Rule:* §7.18 rule 12 ("condition the
law"); note 56 §1 (one function per rule). *Verdict:* pass with
correction.

**L-3. `ord.place` checks its comparisons only for whole numbers.**
*Location:* `productions._place_gap`. *What is wrong:* for items that
are not whole numbers (`order_units`: unit words), the comparisons'
truth and which row member each compares are not checked.
`["3/4", "1/2", "5/6", ">"]` is accepted with gap 2, though 3/4 < 5/6.
The comparison steps upstream are checked, so no bank trace is wrong
today. But the production accepts a binding that no comparison made.
*Rule:* §7.16 rule 12 ("fails on inputs outside its ports"); §7.18 rule
3 (binding identity). *Verdict:* pass with correction.

**L-4. The certificates are not fully reproducible, and three lost
masses are still typed.** *Location:* `certify.certify` (`lost_ex` is
filled under `imap_unordered`); `catalog.py` `restricted` for
`equiv_numerator_model`, `mixed_sub`, `mixed_missing(_eq)`. *What is
wrong:* the rerun of `round_cards` gives different `lost_examples` from
the stored certificate (another five of the 102,288), because the
parallel order decides which five are kept. The masses of the three
deliberate restrictions (0.2, 0.0373) are typed, while Θ′'s are
computed, and they are rounded to different precisions. Both values are
right (review 23 L-3). *Rule:* note 56 §1 (derived values computed,
never typed; a reproduction must reproduce). *Verdict:* pass with
correction.

## Review 23's findings

| Finding | Status |
|---|---|
| H-1 step types in Θ with no unit or template | Not fixed. Answered by restricting Θ instead of witnessing the types as P permits (H-1). The bookkeeping is right: the masses are exact, the bank problems are all in Θ′, and no instance in Θ′ uses a type outside the bank |
| H-2 irredundancy only between stored methods | Answered in part. The ✓_G reading (rule 1, §7.16 rules 5 and 11) is accepted in substance, but it is unrecorded (M-1). Decisions that feed nothing are unaddressed (M-2) |
| M-1 `ord.place` cannot fail | Fixed for whole numbers: the result is the gap, and [7, 5, 9, "<"] is refused. Residual L-3. The same defect remains in `card.put` (M-3) |
| M-2 changes without decision entries | Fixed for the changes review 23 listed. The new `success` field and the changed counts have none (M-1) |
| L-1 field counts | Fixed for `name.periods` (the name's words; e = 0.5 for "ten thousand") and `ord.place`. The `card.put` change caused M-3 |
| L-2 exact values from replays | Fixed by rewording: the count law at the representative sets the value, and every replay must agree |
| L-3 ranges narrowed | Fixed: ranges describe the support, and no certificate reports a difference. Typed lost masses remain (L-4) |
| L-4 "certified" with routes outstanding | Fixed: `covers` states rule 12's scope and defers route conformance to G10 and G16 |

## What passes

- **`check.py --stage translate`** passes and reproduces the record and
  the joint selection from the stored certificates.
- **The bank is a construction.** `build.py` and `split_anchor.py`
  reproduce every bank file, the split and the anchors byte for byte.
  The redraw of MCAS-2026-36 comes from its seeded key, not from a choice.
- **The lost masses** are the draws' own distributions: each choice
  path's probability, conditioned on the draw's acceptance. A draw no
  longer calls `random()`. All seven were recomputed independently and
  agree.
- **No instance inside Θ′ uses a step type absent from the bank.** This
  holds by construction in `run_instance` for enumerated families, by the
  proofs and their replays for proof families (every named type is a
  bank type), and on 3,000 draws each of the seven largest families.
- **The certificates rerun** with 0 failures and match field for field,
  except L-4's examples. `prove.py` reproduces its ten families.
- **`ord.place`** now records where the item goes and refuses a wrong
  gap for whole numbers. Its anchor reason states the gap.
- **The decision entry of 2026-11-26** names the rule each changed check
  implements, and why the old code misread it.

## Findings by severity

- High: H-1 (Θ′ cuts Σ_D types that P should witness; the target
  distribution changes by about a third of `round_cards` and a fifth of
  `factors`, depending on generated seeds; the law is not conditioned).
- Medium: M-1 (✓_G's new meaning and the changed counts are not
  recorded in `decisions.md` or note 15), M-2 (decisions feed nothing
  and can be committed after what they settle), M-3 (`card.put` cannot
  fail on its place, and it became a typed field through a degenerate
  anchor).
- Low: L-1 (`TRANSLATE.md` §4 stale), L-2 (`in_scope(fid, g)`
  shadowed), L-3 (`ord.place` unchecked for non-whole items), L-4
  (nondeterministic `lost_examples`; typed masses).
