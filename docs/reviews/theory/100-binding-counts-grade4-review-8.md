# Theory review 8 of note 100: counting binding alternatives in grade 4's evidence (round 5, reader B)

**Verdict: fail (F1).** Round 5 meets review 5 F2: §2 item 3 now says a
binding is a port function up to the productions' declared symmetries,
which grade 4 owes, and §3 counts over the classes they make. It also
names (H⁻), which review 5 F1 asked for.

But the criterion that selects (H) over (H⁻) is not in any governing
text. As the note states it, the criterion does not select (H) either.
There are parameter-free laws, finite and decoding every trace step, that
restrict a `*` port less than (H) does. The claim "with no parameter the
only finite allowance is one use per carrier" is false.

- **Reviewer:** this thread, reader B of round 5 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note (note
  96, note 92 C2)"; decision 2026-11-30 "Reviews run until clean (note 92
  C1, status quo kept)"; note 97's GG). Findings are measured on the
  stored work (workflow-correction.md W1). I wrote reviews 2, 4 and 5.
- **Read:** reviews 5 and 6 (round 4), as the brief asks.
- **Not read:** reader A's round 5 review. No round 5 review was on main
  when I took the number (`git pull` at `ad2a7d2a`: reviews 1 to 6). This
  review was written and committed as review 7. My push was refused
  because reader A had pushed review 7 (`03d1e02`) in the meantime. I
  aborted the merge without opening their file, and renumbered this
  review 8. I saw only the start of their commit subject.
- **Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md)
  at `ef5d6f2e`, with the side fix `ad2a7d2a` (§1), `tools/bindings.py`
  at `0239a920`, and `100-measurements/pick_orders.py` rerun from
  `content/grade4/procedure`.
- **Declared question:**
  - Do the note's claims follow from its inputs?
  - In particular, is the criterion that selects (H) over (H⁻), "restricts
    the ports' sorts only where rule 4 requires", stated and sourced in
    governing text, or only asserted?
- **Method:**
  - I read note 69 §4 rules 1, 2 and 4.
  - I read note 15 §7.10 rule 3 and §7.18 rules 6 and 7.
  - I read note 38 §1, §3 (the paragraph on enumerating bindings, and
    tests 1 and 2) and §5.
  - I read note 102's resolution, §§7–10.
  - I searched `docs/decisions.md`, `docs/principles.md`, note 15 §7, note
    38 and note 69 for a rule that a pick law's restriction of the sorts
    needs a ground, or must be least. Terms: "restrict", "least
    restrictive", "minimal", "only where", "ground".
  - I checked the bounded token against `productions.PRODUCTIONS[...]
    ['ports']` after the `MERGED` fold.

## Correction to review 5

Review 5's "Checked" said no `ports` type has a bounded variadic token. That
was wrong.

- I read `productions.PORTS`, which is the per-production table.
- `productions.py` folds merged decisions into the step type's own
  `PRODUCTIONS[...]['ports']` (the `MERGED` loop after `PORTS`). So
  `cnt.decide_keep` (option-drop) carries `[['word*'], ['word{1,2}']]`,
  with `word{1,2}` from `cnt.decide_try_again`.
- Review 6 found this, and round 5's text is right on it.

## Checked (holds)

- **`pick_orders.py`.** It reproduces every figure in round 5's table:
  - 5,329 steps;
  - `repeat_fixed` 147 and `inv_fixed` 1,142;
  - `inv_fixed_changes` 679 and `inv_variadic` 435;
  - `mixed` 125;
  - 34 types taken in both value orders.
- **Item 3 (review 5 F2).** The note now does three things right:
  - it reads rule 2's equality as equality up to the declared port
    symmetries (note 15 §7.10 rule 3; note 38 §3, "Use the declared port
    symmetries only");
  - it says grade 4 owes those symmetries and that the missing field is
    not the identity group;
  - it bounds which swaps a declaration could hold: 679 of 1,142 swap
    steps change the result, 463 keep it at their instance.

  §3 counts classes. §5 switches the counter on only after the
  declarations exist. Item 3 is now stated as "the rules' text with one
  owed input".
- **(H⁻) in the table (review 5 F1).** It decodes all 5,329 steps and is
  finite, as the row says.
- **The bounded port.** `cnt.decide_keep`'s `word{1,2}` is the one
  bounded token among the `ports` types (after the fold).

## Findings

**F1. The criterion that selects (H) is not in governing text, and as
stated it does not select (H).**

The note's step (§2 item 4, last paragraph):
- the sorts allow every sort-respecting port function;
- "so a restriction the law adds to the sorts needs a ground in the
  rules";
- within a `*` port, rule 4's finiteness is the ground, and "with no
  parameter the only finite allowance is one use per carrier";
- elsewhere nothing grounds a restriction;
- so (H), which "restricts the ports' sorts only where rule 4 requires".

1. **Rule 1 does not say this.** It makes a binding legal "when the
   template's pick and drop law **and** the ports' declared sorts allow
   it". That is two conditions, and the law is the one that may restrict
   beyond the sorts.
   - §7.18 rule 6 and note 38 §3 have the law published as an
     instrument convention, "before generating candidates".
   - Note 38 §3 lets a vocabulary be extended "by an explicit, reusable
     carrier or gesture law".
   - None of these makes the sorts the default, or asks a law to justify
     what it forbids. My search found no text that does.
2. **Note 38 §3 test 2 does not supply it either.** "An offer that
   restricts required alternatives … fails" concerns the alternatives a
   step requires: its options, deciding feature, response and port
   wiring, listed in the sentence before it. It does not say that every
   sort-respecting binding is required.
   - If it did, (H) would fail it too. (H) forbids repeated carriers
     within a `*` port, and rule 4's finiteness does not exempt an offer
     from test 2.
   - So either the test does not reach (H⁻)'s cross-port restriction, or
     it rules out (H) as well.
3. **Note 102's answer says finiteness does not choose the restriction.**
   Res. §9.2: "There is no general theorem that a finite variadic law
   must be H. Other trace-independent restrictions could be stated …
   Finiteness alone does not choose the restriction."
4. **The criterion, taken as stated, does not pick (H).** "With no
   parameter the only finite allowance is one use per carrier" is false.
   Take (H*): as (H), but a `*` list may repeat carriers, and its length
   is at most n_s, the display's carriers of the port's sort.
   - It has no parameter. Like (H)'s bound, the length bound is the
     display's (note 102 res. §8.2 calls that "a display-dependent
     restriction, rather than a constant").
   - It is finite: Σ_{j=1..n_s} n_s^j lists.
   - It decodes every trace step. No trace step repeats a carrier
     within a `*` port (`repeat_variadic` 0), so every trace list has
     distinct carriers, and its length is at most n_s.
   - It forbids strictly less than (H). Every (H) list is an (H*) list,
     and (H*) adds `[x, x]` wherever n_s ≥ 2.
     - At n_s = 3, (H) offers 15 lists at the port and (H*) offers 39.
     - This holds at every populated context of the 45 `*` types.
   - A bound by the whole display's carriers is parameter-free too, and
     forbids less again.

   Finite allowances can always be enlarged by more lists, so "the least
   restriction that keeps the count finite" has no least element. Among
   parameter-free laws, (H) is not the least restrictive.
5. **The selection between (H) and (H⁻) is therefore not derived.** The
   other parameter-free laws, (H*) and the display-bounded law, are not
   derived away either. All of them decode every trace step with a finite
   count.
   - What ranks them is a choice of convention (§7.18 rule 6), or the
     objective note 102 asked for and did not determine.
   - The no-decision row of note 102's table keeps (S). Note 100 sets
     that aside on the ground that (H) is derived, and that ground does
     not hold.

**For a pass:** source the criterion in governing text (a rule that a
pick law forbids no binding the sorts allow unless a rule requires it, and
a reason it then picks (H) over (H*)), or record it as a new decision
through `decide.py`. Otherwise, carry the choice among (H), (H⁻), (H*) and
the display-bounded law as an open decision under research-asks.md A1,
with note 102's no-decision row as the status quo until it is taken.

## Handed on

None.
