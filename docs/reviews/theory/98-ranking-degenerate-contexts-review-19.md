# Theory review: note 98, ranking evidence where every in-range response is correct (review 19; round 10, reader L)

**Verdict: fail.** One finding on the declared question (V1). Note 78
§7.2, read with the sentence note 98 §3 leaves out of its quotation,
grounds its exception on "the criterion would stop separating anything".
It does not ground it on "knowing the range is knowing the answer" alone.
In the case that separates option 2 from option 2′, the type still
separates, so §7.2's text does not give option 2's switch there. The
option the full text gives, which requires both the reason and
"every template's ranking e would be 0", is not evaluated. So §4's
"the derivation decides" (A4) is not shown.

- **Reviewer:** "Review note 98 round 10 (reviewer L)". This thread did
  not write note 98 or any of the notes it cites. Following decision
  2026-11-30 "Two independent reviewers read each review round of a
  theory note", it read no review numbered 9 to 18 and no finding of the
  other round-10 reader.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `dd8f2b00`, read whole, and its diff from `43341162` (§2's close,
  §3, §4 option 2, the new §7 item, and the status line). Main at
  `1913ab4` changes nothing in note 98 or note 78.
- **Cited text read:** note 78 §§6, 7.1, 7.2 and its proposed rules 4 and
  5; note 91 §2 and §5 rules 1 to 5; note 69 §4 rules 1, 2 and 4 and §5.
- **Method:** each claim was checked against the text it cites, and each
  count was recomputed from the stored record. Counts only (CLAUDE.md
  rule 10). A finding is raised only on a defect shown in the stored text
  or record, or in the domain the rule quantifies over
  (workflow-correction.md W1, note 87 R1).

## Question

Do the note's claims follow from its inputs, and does the text it cites
(notably notes 78, 91 and 69) give the rule it proposes?

## Verdict

Not accepted.

## Findings on the question

**V1. §3 quotes note 78 §7.2 without the sentence that states why the
exception exists. §4 then decides between options 2 and 2′ on the
shortened reading.**

Note 78 §7.2 reads, in full:

> Where |R_T| = 1 the convention does not apply. There, knowing the range
> is knowing the answer. For `ang.straight` the range {180} *is* the fact.
> A blind responder who knew it would have the skill, and every
> template's ranking e would be 0. **Under rule 11's "largest least e over
> required contexts", that would give every grade 4 build a least ranking
> e of 0, and the criterion would stop separating anything.** So for these
> types the ranking uses rule 8's declared law unchanged.

Note 98 §3 quotes this with the bold sentence replaced by "…". It then
says that "its stated reason is that knowing R_T is then knowing the
answer, and its stated consequence is that the ranking e is then 0".

In §7.2 the "So" comes right after the bold sentence. The chain has three
links. Knowing R_T is knowing the answer. So every template's ranking e
is 0. So every build's least e is 0, and rule 11's criterion stops
separating. The switch to rule 8's law answers the last link. Two of the
note's own definitions show that it reads the chain more narrowly than
note 78 writes it:

- §4's option 2′ is labelled "§7.2's consequence alone" and defined as
  "a type at which every template's least ranking e is 0". That matches
  note 78's words, "every template's ranking e would be 0".
- §3 and §4 option 2 restate the consequence per template, as "holds for
  every template under which that context's commit is required". That is
  not what note 78 says.

**Where this decides something.** The note's own separating case is the
one in §4 option 2′'s first half (review 12 R1, as the note cites it).
It has:

- |R_T| ≥ 2;
- one binding, at a commit every instance of which accepts all of R_T;
- a note 78 rule 5 board whose detents are R_T, under which that commit
  is free, so the board's least can stay positive;
- a number field.

There:

- §7.2's first link holds for the field: knowing R_T is knowing an
  accepted answer.
- The second link fails: not every template is at 0, because the board
  is not.
- The third link fails: the type's best template is positive, so no
  build is pinned at 0 by this type, and the criterion still separates.

Option 2 switches the field to rule 8's law in this case. §7.2's text,
read whole, gives no reason to: the degeneracy its "So" answers is
absent. §4 counts this case against 2′ ("misses a template its reason
reaches"). That holds only on the shortened reading of "reason".

**What the note does not evaluate.** Read whole, §7.2 applies when its
reason and its consequence hold together: at some context, knowing R_T
is knowing an accepted answer, and as a result every template of the
type ranks 0. Call this option 2″. It differs from both of the note's
options:

- from 2, in the board-free case above, where 2″ leaves the field on
  rule 4 at 0 and the board decides the type;
- from 2′, in the case where every template is at 0 through its own
  out-of-range foils, which 2″ leaves to rule 4, as the note rightly does
  for card-drop.

Option 2″ follows §7.2's text in both cases where 2 and 2′ disagree. On
the note's own arguments it would therefore be preferred to both.
Whether §7.2's "So" also reaches a type that is degenerate without the
reason (2′'s extra case) is a question the text leaves open. Either way,
the claim in §4's closing paragraphs is not shown: that "Option 2 is
§7.2's reason applied where it holds, to the templates its consequence
reaches", that 2′ "misses a template its reason reaches", and so that
"the derivation decides". Nor is §5's trigger, which is option 2's.

**Measured scope.** On grade 4's record nothing changes yet. §1's
argument that no |R_T| ≥ 2 type has a context accepting all of R_T was
checked and holds, so 2, 2′ and 2″ coincide there. The finding is on the
rule as stated, which quantifies over every type (W1: "a parameter in
the domain a governing note quantifies over"). The separating case is
built from note 78 rule 5's board and note 91's free commit, both
adopted. It is the case the note itself constructs to separate 2 from
2′, so it is in the domain the rule governs.

**What would answer it.** Either evaluate 2″ beside 2 and 2′, or show
from note 78's text that its exception rests on the first link alone.
Then quote §7.2 without dropping the sentence its "So" follows.

## Checked and found to hold

- **The eleven |R_T| = 1 types (§1, §6).** Recomputed from `results` in
  `content/grade4/procedure/translation.json` at `1913ab4`: 70 types,
  of which 11 have one result. They are the eleven of note 78's table.
- **The 96 occurrences (§7).** The grade 4 bank (296 problem files) has
  96 steps whose rule is `sub.self`, `div.self` or `frac.as_whole`. The
  claim that only one of them has no other numeric carrier was not
  recomputed.
- **`refused` not yet on main (§1, §7).** At `1913ab4`, grade 4's
  `translation.json` has no `refused` key, as the note says.
- **Note 91 (§2, §4).** §2's free commit uses note 91 §2's two
  conditions with rule 4's binding condition. That agrees with note 91.
  Rule 4's "option not alive somewhere in Θ" is implied by "every legal
  response is correct at every θ".
- **Note 69 (§2).** Acts are (binding, response) pairs, and g and e count
  both (rule 4). "Correct" means equal to an enabled step of an alive
  method (rule 2). The note reads both as written.
- **§3's |R_T| = 1 revision.** It agrees with note 78. The note now
  leaves the whole type on rule 8's law, as §7.2 states, and hands the
  multi-binding contexts on (§7; main since has note 99 on it).

## Handed on

- `note 98 §2`: one claim is categorical where the rest of the note
  hedges. §2 says "a context with more than one legal binding does not
  [accept all of R_T], since a wrong binding fails", and gives the same
  reason at lines 86 to 87. Under note 69 §4 rule 2, a second binding is
  wrong only if it is not an enabled step of an alive method. Two legal
  bindings can both be correct where two alive methods take the step on
  different operands. §3's "can be above 0" is the hedged form. No
  stored instance was measured, so under W1 this is a residual, not a
  finding. It belongs with note 99, which now owns the multi-binding
  case.

## Residual (W9)

This reader checked the stored record and the cited text. It did not
rerun the rank stage. §1's reliance on the grade 4 thread's measurement
of `cnt.choose` and `fac.pick_side` is argued so that it does not depend
on that measurement, and the argument holds.
