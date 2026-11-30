# Theory review 18 of note 98: ranking degenerate contexts (round 9, reader J)

**Verdict: fail, on one finding (U1).** The round-9 change makes the
range condition a condition on acts, with bindings counted (note 69 §4
rule 4). The note's claims about |R_T| = 1 were not brought into line
with it. Under the note's own definition, |R_T| = 1 types have stored
contexts that do not accept every value of R_T. So the claim that option 2
at |R_T| = 1 "is §7.2 as written" no longer follows. §5's rule itself,
stated only for |R_T| ≥ 2, is not affected.

- **Reviewer:** thread "Review note 98 round 9 (reviewer J)", the second
  independent reader of round 9.
- **Not read:** reviews 9 to 17 of note 98. Reader I's review 17 was
  pushed while I was writing this one, so this one is review 18. I saw
  only its commit subject in `git log` when I pulled to take a number,
  after U1 below was found and checked. I have not opened the file.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `43341162`, and the diff since `9de3c6c8`.
- **Declared question:** do the note's claims follow from its inputs, and
  does the text it cites (notably notes 78, 91 and 69) give the rule it
  proposes?
- **Method:**
  - I read note 78 §§5–7 (rule 4, §7.1, §7.2, rule 5), note 91 in full,
    note 69 §§4–5, and note 15 §7.18 rules 8, 9 and 11 with their
    amendments.
  - I recomputed the §1 table from grade 4's certificates, ranks and
    productions.
  - I checked the bindings claim on a stored bank trace, using
    `construct.fits` with grade 4's `PORTS` and `SORTS`.

## Checked (holds)

- **The §1 table.**
  - `card.largest_left` has R_T = [1, 9] (`certificates/round_cards.json`).
    Card-drop ranks 0 (`ranks/round_cards.json`). The number field ranks
    1 − 1/9 = 0.888888, and card-drop's declared e is 0.5.
  - `fac.pick_side` has R_T = {2, 3, 4} (`other_rectangle.json`). Its
    check accepts 2–9, which gives 1 − 8/10⁷ = 0.999999. By the item's
    verdict there is one value, `dk = (big or valid)[0]`
    (`catalog.py` 1977), so the field ranks 1 − 1/3. The board is
    ineligible on the record at 53b6114d.
  - `cnt.choose`: the check gives r ≥ 1, so e = 10⁻⁷ when computed from
    the check, against 0.999956 on the record. `choose_checked` keeps one
    `inside`, and later steps read it: `frac.cmp_like`, `compare_big`,
    `dec.write`, and `cnt.decide_keep` on the comparisons.
  - There is no `refused` entry at 056c32e3 or at 43341162.
- **The item's verdict is a subset of the check.** An act the item
  accepts equals a step of an alive method, and stored steps are checked.
  So reading by the item's verdict can only raise e, and the record
  bounds the instances from above (§1).
- **§2's two kinds of zero, and case (b).** Both follow under the act
  definition. In case (b), a required template is refused by rule 8
  (e_h ≤ 0 at a required site).
- **§4 option 2 against 2′.** The board and field example holds:
  - the board's commit is free, so its least can stay positive;
  - the field's commit is required and ranks 0 under rule 4;
  - 2 switches the field, and 2′ does not fire.
- **The free-commit restatements in §4.** They drop note 91 §2's second
  bullet, that the route goes on. By note 69 §4 rule 2, an accepted act
  is an enabled step of an alive method, so a method goes on from it,
  and the restatements are equivalent. Note 91 states freeness over "the
  legal responses the step admits", and §1 there says e_h = 0 "for every
  template". The per-template reading that note 98 uses ("free under a
  template") is the one the implementing decision takes: decision
  2026-11-30 "Evidence is taken over required commits; free commits are
  listed beside it" gives a candidate's `e` over its required commits,
  and `free_commits` per candidate in `construct.py`.
- **§6.** Criterion 2 (most target types assigned a drag) comes before
  e, and card-drop is the card types' only drag. So every build that
  survives to criterion 4 has e* = 0, and that criterion ties.

## Finding

**U1. With bindings counted, |R_T| = 1 is not the case where every
context accepts all of R_T. Option 2 at |R_T| = 1 is therefore not "§7.2
as written".**

- §2 now defines "the item accepts every value of R_T at h" on every
  legal binding: every act (b, v), with b a legal binding and v ∈ R_T, is
  accepted. It says that with a wrong legal binding "the condition fails".
  This follows note 69 §4 rules 1 and 4. The offers are every legal
  binding of visible carriers to the type's ports, and e counts the
  bindings.
- Three statements carried over from round 8 still treat |R_T| = 1 as
  satisfying the condition everywhere:
  1. §2, last paragraph: "|R_T| = 1 is the case where every context
     accepts all of R_T."
  2. §3: "With |R_T| = 1 that reason holds at every context, and the
     consequence holds for every template that has a required context."
  3. §4 option 2: "With |R_T| = 1 this is §7.2 as written: every template
     with a required context switches."
- **Measured on stored work.** Take `bank/MCAS-2026-36.json`, trace 1,
  step 5: `div.self` on `step:s4#0` and `step:s4#1`, with R_T = {1} (note
  78's table).
  - Number carriers 3 (`s1#0`), 10 (`s1#1`, s2, s3) and the givens are
    visible.
  - `construct.fits(P, 'div.self', [3, 10])` is True, so (s1#0, s1#1) is
    a legal binding under the number field's law (`pick.binds: ports`,
    `translate.py`).
  - Its act (with response 1) is no enabled step of an alive method, so
    the item's verdict is wrong.
  - So at this context the ranking law, uniform on the acts whose response
    is in R_T, gives g_h < 1 and e_h > 0. The context does not accept
    every value of R_T in §2's sense.
  - Every `sub.self` and `div.self` commit with another number carrier on
    the display is the same.
- **Consequences.**
  - Statements 1 and 2 are false at such contexts.
  - Statement 3 fails for any |R_T| = 1 template with no required context
    on which every legal binding is correct. Option 2's trigger would
    leave that template under rule 4, with a positive least. §7.2 (note
    78) switches every template of the type regardless.
  - So option 2 restricted to |R_T| = 1 is not §7.2. Note 78 §7.2's own
    premise, "every template's ranking e would be 0", is true under note
    69 §4 rule 4 only at contexts with no wrong legal binding.
  - The note's case for option 2 ("§7.2's reason applied where it holds",
    with §7.2 as its |R_T| = 1 instance) rests on that equivalence.
- **What it does not affect.** §5 is stated for |R_T| ≥ 2 and leaves
  |R_T| = 1 to note 78 rule 4 unchanged. So the proposed rule's text
  stands. What fails is the derivation's claim that it agrees with §7.2.
- **For a pass, both of these:**
  - Restate the three sentences so that they hold under §2's act
    definition. One way is to say that at |R_T| = 1 the reason holds at a
    context only when every legal binding there is correct.
  - Say what follows for the comparison with §7.2. Either option 2 and
    §7.2 differ at |R_T| = 1 (§7.2 is per type and §5 leaves it so), or
    §7.2's per-type switch rests on a premise that note 69 §4 rule 4
    weakens. The second is a question about note 78 rule 4's
    |R_T| = 1 clause, handed to its owner, not settled here.
  - Option 2's standing should rest on the |R_T| ≥ 2 argument (the reason
    holds at the context, so the template's least under rule 4 is 0),
    which stands on its own.

## Handed on

- **Note 78 rule 4 (|R_T| = 1 clause), to the owner of note 78 and the
  grade 4 rank stage.** §7.2's premise that "every template's ranking e
  would be 0" for |R_T| = 1 does not hold under note 69 §4 rule 4 at
  contexts with several legal bindings. Example: `div.self` at
  MCAS-2026-36, trace 1, step 5. The clause's conclusion, rule 8's law for
  those types, still gives a positive e, so nothing on grade 4's record
  changes. But its stated reason needs restating if bindings are counted
  in the ranking. This is not a finding on note 98's question.
