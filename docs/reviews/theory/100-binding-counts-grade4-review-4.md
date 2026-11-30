# Theory review 4 of note 100: counting binding alternatives in grade 4's evidence (round 2, reader B)

**Verdict: fail (F1 to F3; F4 is minor).** The round 1 corrections hold:
the status quo now comes from the code, and the counts of steps, types
and `*` tokens are right. But §2 item 3's derivation does not follow.
Rule 7(a) is a test on a candidate commit for one step, applied after
the conventions are published. It makes a template infeasible for a type;
it does not rule out a convention. The note also leaves unstated what
(O) decides: at 1,248 bank steps, picking the same carriers in another
order gives the same result and would be a wrong act. Item 4's limit is
read off the traces' input lists, which is not how `DIGITS` is sourced.

- **Reviewer:** thread "Review note 100 round 1 (reviewer B)", reader B of
  round 2 (decision 2026-11-30 "Two independent reviewers read each review
  round of a theory note (note 96, note 92 C2)"; decision 2026-11-30
  "Reviews run until clean (note 92 C1, status quo kept)"; note 97's GG).
  Findings are measured on the stored work (workflow-correction.md W1).
- **Not read:** reader A's round 2 review (review 3). When I pulled to
  take a number, after F1, F2 and F4 were found and measured, I saw the
  subject line of `f3fb8e1` in `git log`. I have not opened the file.
  - I had already noted, before that pull, that item 4's source conflicts
    with rule 1's "No offer depends on the traces". I measured it (F3)
    afterwards.
  - I wrote review 2 of round 1 (F1 to F5). This review judges round 2
    on its own text.
- **Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md)
  at `eff05633`.
- **Declared question:** do the note's claims follow from its inputs? In
  particular:
  - does §7.18 rule 7(a) admit only the ordered group (O) (§2 item 3)?
  - does rule 1 with rule 6 give a published pick limit sourced like
    `DIGITS` (§2 item 4)?
  - are §1's figures correctly labelled as bounds?
- **Method:**
  - I read note 15 §7.18 rules 6 and 7, and the resolution of problem 38
    §3 tests 1 and 2.
  - I read note 69 §4 rules 1 to 3.
  - I read grade 4's `CONVENTIONS` (`laws`, `law_grammar`, the field
    templates), TRANSLATE.md §1's conventions table, `productions.SORTS`
    and `PORTS`, and construct.py's port grammar.
  - I measured with scripts over every bank trace (the record at
    `eff05633`'s main):
    - the longest input list of a `ports` step;
    - for each of the 176 `ports` types, whether a signature takes two or
      more inputs of one sort;
    - for every `ports` step of 2 to 5 distinct inputs with a `run`, every
      other order of its own carriers that `construct.fits` accepts and
      whose `run` equals the step's result;
    - the sort memberships of every given and result value;
    - the largest whole number in the bank's givens and results.
  - I reuse my round 1 reproduction of §1 (review 2).

## Checked (holds)

- **§1's counts of steps and types.**
  - 183 bank steps bind one carrier twice, of six types. Two of the types
    are `one` laws (`card.put` on card-drop, `pv.all_zero` on
    tile-to-cell). 147 of the steps are in the four `ports` types.
  - 45 `ports` types have an unbounded `*` token.
  - These match my round 1 measurements.
- **§4, the status quo.** It matches `ItemView.tsx`: the pick is ordered
  only where a law drops among `operands` (line 112), toggled otherwise
  (line 246), and matched by `sameSet` (line 159).
- **The longest `ports` input list is 12.** It is `ans.state` (answer-field)
  at `GEN-factors_story-test.ends_0_or_5` s73. The next longest are 10
  (`mix.meth_wholes`, `mix.meth_convert`).
- **"Grade 4's sorts are disjoint" (§3).** No given or result value in the
  bank belongs to two of `SORTS`, and the membership tests exclude one
  another on non-empty values. So counting |B| by sort is sound.
- **§1's bounds, read with §3's b.** §3's B is ordered groups of lengths 1
  to 12 with repeats. Every group of §1's rows (length fixed at the step's
  arity, distinct or not) is in it. So §1's b is a lower bound on §3's, as
  labelled, and the 13 types are qualified "under these bounds". (For a,
  see F4.)

## Findings

**F1. Rule 7(a) refuses candidate commits, not conventions, so it does not
"admit (O) only".**

- §7.18 rule 6 publishes the conventions "before candidates". The pick is
  part of a one-drag template's declaration there. Rule 7 then says "A
  candidate commit **for a step** passes four checks", of which (a) is
  decoding to the step's input occurrences.
- So a pick reading under which some type's commit fails 7(a) makes that
  template infeasible for that type. Rule 7(d) refuses a type only when
  no template is feasible for it. Nothing in rules 6 or 7 makes the
  convention itself inadmissible because some type fails.
- The note's own case shows the reading passes at many types:
  - an ambiguity of the kind the note shows (two carriers of one sort at
    two ports of that sort) needs a signature that takes two or more
    inputs of one sort;
  - of the 176 `ports` types, 106 have such a signature and 70 have none;
  - at the 70, a set or multiset of carriers of distinct sorts decodes to
    one assignment, so (M), (S) and (S′) pass 7(a) there exactly as (O)
    does;
  - at the 106, (M), (S) and (S′) fail only at contexts where two
    assignments fit.
- So the readings differ in which types keep a `ports` template, and in
  b and e where they all pass. That is a choice among conventions with
  different consequences: a pending decision (research-asks.md A1). The
  note's last paragraph provides for this ("a review that finds rule
  7(a) admits a second reading reopens item 3").
- Round 1's point stands as well (review 2 F4): no objective is named by
  which to judge the readings.
- **For a pass:** reopen item 3 as a decision. Name its objective from a
  source, and evaluate (O), (M), (S) and (S′) on it by A4, using each
  reading's feasible types and e from the record.

**F2. What (O) decides is not stated: at 1,248 bank steps, another order
of the same carriers gives the step's result and is a wrong act.**

- Under (O), the binding is the ordered group. Note 69 §4 rule 2 makes an
  act correct only when its binding equals an enabled step's. A pick of
  the step's own carriers in another order is a different binding.
- I counted `ports` steps with 2 to 5 distinct inputs and a `run`, 2,637
  in all. At 1,248 of them, of 36 types, another order of the same
  carriers fits the signature and `run` on it equals the step's result:
  - `add.fact` 258, `mul.fact` 236, `test.equal` 92, `sub.self` 88,
    `pv.compose` 78, `frac.decide_same` 61, `sub.decide_no_regroup` 54,
    `cmp.digits` 44, and others.
- Example: at `GEN-area_perimeter-gate` s2, `mul.fact` on
  `[step:s1#0, step:s1#1]` gives 20. Under (O), picking s1#1 first and
  dropping 20 is wrong. In a lesson it is refused and counted at the
  commit site (rule 3).
  - The resolution of problem 38 §3 test 2 (rule 7(b)) asks that "on each
    legal binding the correct acts … implement exactly the registered
    production". Note 69 rule 2 qualifies that only for acts "on no alive
    method".
  - Whether a reordered pick of the same carriers is "an untraced
    method" is the question (O) answers yes to, without saying so.
- This is also where the readings differ most for the player. Under (M)
  or (S), the same act is the enabled step.
- **For a pass:** state this consequence of (O) with its count. Weigh it
  in the evaluation F1 asks for, against rule 7(b) / test 2 and note 69
  rule 2.

**F3. `pick_limit` is read off the traces' structure, and `DIGITS` is not
sourced that way.**

- Item 4 rejects the trace step's own length because rule 1 says "No
  offer depends on the traces". It then takes the limit as "the longest
  input list of any `ports` step in the bank", which is a property of the
  stored worked solutions and of nothing else. Every offer at a `*` port
  then depends on the traces, through that constant.
- `DIGITS` is sourced from the numbers of the bank ("The largest number in
  the bank is 1,000,000", TRANSLATE.md §1). That is a bound on values that
  the problems show and the field must accept, not on the shape of a
  solution.
  - Its stated source does not reproduce on the bank files either. The
    largest whole number in any given or result is 860,327 (a given of
    `NYSTP-2026-1`). That is handed on below and is not counted here.
- The quoted rule 6 and resolution text, "any limits ε, N or d", names
  three bounds: the guess-rate bound, the menu size and the dimension. A
  group length is none of them. Rule 6 can still declare a group length,
  as part of declaring a one-drag template's pick. But then the value is
  a declared convention that needs a source that is not the traces, or
  it is part of F1's decision.
- **For a pass:** give `pick_limit` a source that rule 1 allows, or
  derive it from the reading chosen under F1. For example, under a
  reading without repeats the display's carriers bound the group and no
  limit is needed.

**F4 (minor). §1's "a" is not §3's a.**

- §1 counts accepted *bindings*, and its rows read "a < b". §3 defines a
  as accepted (binding, response) pairs (item 2, check types included).
  For a check type with several accepted responses, §3's a can exceed |B|
  while §1's row reports a < b.
- §1 says its a can overstate where several methods are alive, but not
  that it is a different quantity.
- **For a pass:** name §1's quantity (accepted bindings), or write the
  rows as "b exceeds the accepted bindings".

## Handed on

- `translate` (grade 4, TRANSLATE.md §1, the number-field row): the stated
  source of `DIGITS`, "the largest number in the bank is 1,000,000", is not
  found in the bank's givens or results, whose largest whole number is
  860,327 (`NYSTP-2026-1`). Either the source names where 1,000,000 occurs
  (an item's text, a domain row), or the limit is restated from the bank.
