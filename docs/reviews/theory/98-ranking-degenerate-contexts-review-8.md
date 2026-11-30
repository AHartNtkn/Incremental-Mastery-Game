# Theory review 8 of note 98: ranking where every in-range response is correct (round 4, second reader)

**Reviewer:** "Review note 98 ranking rule (reviewer B)", one of the two
independent readers of round 4. I read no review of note 98 numbered 7
or later before recording this one. It is numbered 8 so that it does not
take the first reader's number.
**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md) at `fa49bfed` (diff from
`bf91164d`), against note 78 §7.2 and rule 4, [note 91](../../theory/91-free-commits-carry-no-evidence-resolution.md) §2 and rule 1,
and grade 4's `catalog.py` and `translate.py`.
**Declared question:** are review 6's M1 and M2 answered, and does the
amended rule state its trigger without ambiguity?
**Verdict:** fail, one finding (N1).

## Round 3

- **M1, answered.** §1 now reads "accepted" as the item's verdict (note 91
  §2), takes `fac.pick_side` out as an instance on either outcome, and §§2,
  3, 4 and 6 say the rule changes nothing on grade 4 beyond |R_T| = 1. The
  step from the check-based record to "no type on grade 4's record" holds
  without a recount: for a run production the item accepts the run's one
  result, and for a check production it accepts a subset of what the check
  accepts, so the item's verdict can only raise a ranking e, never make a
  new zero. The note could say this in a sentence, but the claim follows.
- **M2, answered.** The status line names round 4.

## Findings

**N1. §5's trigger, "a required context", does not say under which
template, and note 91 makes requiredness depend on the template.** Note 91
§2: freeness "is a property of the item as compiled", and a commit is free
when every *legal* response is a correct act. The legal responses are the
template's: at a context where the item accepts every value of R_T, a
template whose responses all lie in R_T (a number board whose detents are
R_T, note 78 rule 5; a card set inside R_T) makes that context free if the
route goes on from each, while a number field, whose language reaches
outside R_T, makes it required. Then:

- read as "required under some template", the type is ranked under rule
  8's law, and the field gets its declared e there;
- read as "required under every template", the exception does not fire,
  and the field ranks 0 there: e* = 0 for the build, the outcome §7.2
  rejects.

§7.2's reason (knowing R_T is knowing an accepted answer) holds at the
context whatever template is shown, so it supports the first reading.
But the rule as written leaves the choice open, and it is the rule that
would be carried into note 78. The fix is a few words in §5, e.g. "a
context, required under at least one of its templates, at which the
item accepts every value of R_T". There is no grade 4 instance, so §6 is
unaffected.

## Holds

- §1's table and the `cnt.choose` and `fac.pick_side` analyses.
- §2's two kinds of zero, §3's reading of §7.2, and the separation of
  options 2, 2′, 3 and 4.
- The note 91 paragraph of §4 in its general form.
- §6–§7: the rule leaves e* at 0 through card-drop on grade 4, and the
  question of rule 11's order is left open, not settled here.
