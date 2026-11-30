# Theory review 33 of note 98: ranking degenerate contexts (round 18, reviewer Z)

**Verdict: fail (Z1; Z2 is minor).** The round-17 fixes for link (iii)
hold: §3's "selectable" set and §5 (b) now read rule 11's order as the
selection code applies it on the stored records. But the sentence added
for review 32 P2 says the anchor `anchor-cnt.choose` accepts every value
of R_T by the item's verdict. Note 69 §4 rule 2, the verdict the note
uses in §2, says it does not. And whichever reading holds, the sentence
contradicts the next sentence of §1 and the general claims built on §1
in §§2, 4 and 6.

- **Reviewer:** thread "Review note 98 round 18 (reviewer Z)", one of the
  two independent readers of round 18 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note (note 96,
  note 92 C2)"). The procedure followed is that decision, decision
  2026-11-30 "Reviews run until clean (note 92 C1, status quo kept)" and
  decision 2026-11-26 "Review findings are measured defects, and
  behaviour-preserving changes need no review round". Under the last of
  these, a finding is a defect shown on the stored work. A case that only
  an input no tool writes can reach is listed under Notes, not as a
  finding.
- **Not read:** reviews 9 to 32 of note 98, and the other reader's review
  of this round. I read note 99's review 2 only to see how a theory
  review is laid out.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `8958d3af`, in full.
- **Declared question:** do the note's claims follow from its inputs, and
  does the text it cites (notably notes 78, 91, 69, 80, 99, rule 11) give
  the rule it proposes?
- **Method:**
  - I read note 15 §7.18 rules 7, 8, 9 and 11 with their amendments,
    note 78 in full, note 91 §2, note 69 §§4–5, note 80's rule 6, and
    note 99's head and §§2–3.
  - I read `procedure/construct.py` (`joint_best`, `_score`,
    `_feasible`, `_e`) and grade 4's `tools/record.py` (`_rows`,
    `_route_bound` as added in `2927084`, and the rule 7(d) refusal).
    I also read `tools/teacher.py` `choose_checked`, `tools/catalog.py`
    `OtherRectangle`, and `productions.py` for `cnt.choose` and
    `fac.pick_side`.
  - I read the grade 4 record (`translation.json`) at `53b6114d` and at
    `8958d3af`, and the bank file `anchor-cnt.choose.json`.
  - I took R_T as the union of the 108 certificates' `results`, with
    intervals expanded.

## Question

Do the note's claims follow from its inputs, and does the text it cites
(notably notes 78, 91, 69, 80, 99, rule 11) give the rule it proposes?

## Verdict

Not accepted.

## Findings on the question

### Z1. The anchor sentence of §1 is not given by note 69 §4 rule 2, and the note's later claims contradict it

§1 now says: "The anchor `anchor-cnt.choose` is the exception: its only
step s1 gives 33 and nothing reads it, so by the item's verdict it would
accept every value of R_T there on its one binding and meet condition
(a) (review 32, P2)."

**What the cited text gives.** The fact is right. The anchor's one trace
has one step, s1 (`cnt.choose`, inputs `given:in0` = 17 and `given:in1`
= 49, result 33), and no step reads it. The inference does not follow.
The note defines the item's verdict in §2 by note 69 §4 rules 1, 2 and 4.
Rule 2 reads: "An act is correct exactly when its binding and response
equal an enabled step of a method still alive. Every other act is wrong.
An act that is production-correct but on no alive method is wrong too:
T3's refusal." The anchor stores one method, whose s1 has result 33.
Response 34 is production-correct, since the check is `_int(r) and r >= 1`,
but it is on no alive method, so the item counts it wrong.

Note 91 §2 asks for the same thing. A free commit's responses must each
be "a correct act by the item's own verdict (note 69 §4 rule 2: it
equals an enabled step of an alive method)", and the route must also go
on from each of them. "Nothing reads it" meets only that second
condition. So at the anchor the item accepts 33 alone, while the check
accepts every whole number from 1 up. That is the position note 91 §2
calls an obstruction: "An item that accepted only that place would
disagree with the production (§7.18 rule 7(b))". The anchor is not a
range-condition context, and it does not meet condition (a).

**Inconsistent either way.** Suppose instead the note's reading stands,
and the anchor accepts every value of R_T. R_T has 138 values from 1 to
8,950, and the check accepts all of them. Then these claims are false:

- §1, the next sentence: "either outcome of the measurement leaves no
  context accepting every value of R_T". The anchor is such a context in
  either outcome, because `record.py`'s refusal turns on read commits
  only (`_route_bound`) and does not change what the item accepts at the
  anchor.
- §1: "On grade 4's record, then, §5's exception reaches no type: … no
  such type has an instance". The stored record (`translation.json` at
  `8958d3af`) has no `refused` entry and ranks `cnt.choose`'s field at
  e = 0. On that record the anchor meets (a). (b) holds too: the field is
  the type's only template, and its least is 0.
- §2, last paragraph: "no type with |R_T| ≥ 2 has a template meeting it
  at any context once 'accepted' is the item's verdict".
- §4: "no template of a type with |R_T| ≥ 2 meets the range condition at
  any context (§1)". Also §4: `cnt.choose` leaves "none of the options
  anything to switch by §1's two branches: either one value is correct
  by the item's verdict and the field ranks above 0, or the type is an
  obstruction". In the first branch the field ranks 0 at the anchor
  under rule 4, so it is not above 0, and option 4 would switch it.
- §6: "On grade 4's record the rule changes nothing beyond the |R_T| = 1
  types".

§1's "It is not an instance today only because the type is refused" also
conflicts with §1's own "That record is not yet written". On the stored
record the type is ranked, not refused. Only `record.py`'s code, from
`2927084`, would refuse it on a rerun.

**What would close it.** Two ways are open.

- If the note follows note 69 §4 rule 2, the anchor sentence says the
  item accepts 33 only. The anchor then disagrees with the check, like
  note 91 §2's point-anywhere commit. With that, §1's "no context
  accepting every value of R_T" and the claims after it stand. The
  premise "a later step reads the product at every bank commit" then
  stops carrying the argument: under rule 2 the trace's value alone is
  correct at every stored commit, read or not.
- If the note keeps the anchor as a range-condition context, it has to
  carry that through each claim listed above.

For the second way, one more fact matters. The field's rule-8 e at the
anchor would be 1 − (10⁷ − 1)/10⁷ = 10⁻⁷, the note's own table figure,
and `record.py` floors it to 0. So the field would fail rule 8's
feasibility, and the type would be refused under rule 7(d) on that
ground. Whether "changes nothing on grade 4" then survives depends on
that floor, which the note does not cite.

### Z2 (minor). "translation.json unchanged through 8da3344f" is false

§4 reads: "The stored record (53b6114d, and `translation.json` unchanged
through 8da3344f; review 31, N2)". `translation.json` changed after
`53b6114d` (07:28 UTC), at `effa512` (07:34 UTC, "the record is
tools/record.py; min_evidence is rule 8's e …"). At `53b6114d` the record
has no selection: `types` is null for every type. At `effa512` and after,
it has one. The candidate rows the note reads are the same at both
commits for `cnt.choose`, `fac.pick_side`, `card.largest_left` and
`card.smallest_left` (e 0 and e_declared 0.999956; 0 and 0.999999; 0 and
0.5 beside the field's 0.888888), so no conclusion changes. The citation
is still wrong. The record the note reads is the file at `effa512`
(unchanged through `8958d3af`), and §1's "Grade 4's record at 53b6114d"
needs the same correction.

## Checked (holds)

- **The table in §1.**
  - The card types: card-drop has e 0 and e_declared 0.5, and the field
    0.888888.
  - `fac.pick_side`: the board is ineligible and the field has
    e_declared 0.999999. R_T is {2, 3, 4}, so the field ranks 1 − 1/3
    when one side is correct.
  - `cnt.choose`: e_declared 0.999956 on the record, and the check is
    r ≥ 1.
  - All of these match the record and `productions.py`.
- **The stored routes.**
  - `choose_checked` always runs `compare(n)` after `cnt.choose`.
  - In `OtherRectangle.solve`, every `fac.pick_side` is followed by
    `test.divides` or `divide`, both reading K, and `solve_all` takes
    `dk = (big or valid)[0]`.
  - `record.py`'s `_route_bound` refuses a check type with more than one
    accepted whole number at a commit a later step reads, as §1 reports.
- **The pick laws** in §2 (`conventions.laws`): number-field and
  number-board bind `ports`, and tile-to-cell and card-drop bind `one`.
- **Note 78 §7.2** is quoted verbatim in §3. Its three links are read
  fairly, and the extension past |R_T| = 1 is stated as this note's step,
  not as note 78's text.
- **Link (iii) in rule 11's order (§3, §5 (b)).**
  - Rule 11 ranks "most distinct original target types assigned a drag"
    before "largest minimum of e_h".
  - `joint_best` keeps a type's drag candidates when it has a feasible
    one, and sets e* as the least over types of the best e within the
    type's mode.
  - So "every selectable template has least ranking e 0" is exactly the
    condition under which the type forces e* = 0.
  - On the record, the card types satisfy (b) and not (a), as §6 says.
    Their only drag is card-drop at 0, and the field's 0.888888 is not
    selectable.
- **§6's tie.** With e* = 0, every candidate has e ≥ e*, so the fourth
  criterion ties every grade 4 build on the response-only record.
- **Option 3** would lift card-drop to 0.5 by the foil rule 4 discounts,
  as §4 says.
- **The tray example in §3** is consistent. Take R_T ⊂ 0–9, a tray 0–9
  and a rejected tile outside R_T. The commit is then required, rule 4
  ranks it 0, and rule 8 ranks it above 0, so all three links hold.

## Notes (not findings)

- **N1. Rule 11's first criterion.** §3 defines "selectable" with drag
  count as the first thing that separates templates. Rule 11 puts
  "fewest additional families for declared auxiliary obligations" first,
  and `joint_best` keeps only a type's drag candidates on its fast path
  alone, which applies when no layout requires a template. Where a layout
  requires a template, an entry template can win on auxiliary families
  over a feasible drag. "Selectable" as §3 defines it then names the
  wrong set. Neither subject's record has a layout with `requires` or
  with `auxiliary_families` above 0 (grade 4: 186 families, 0 of each;
  Book I has no record yet), and no tool writes one. So under decision
  2026-11-26 "Review findings are measured defects" this is a residual
  line, not a finding. A clause in §3 saying the definition holds while
  no layout requires a template would state it.
- **N2. Note 78 rule 2 (§7.18 rule 11 amendment (i)).** This amendment
  also compares e: a drag is infeasible where "the entry template has e
  at least the drag's". §5 (b) says which law eligibility reads only for
  note 80 rule 6. Under the declared box note 78 rule 2 removes no drag
  (note 78 §3, L_min = 0), so nothing turns on this today.

## Handed on

Nothing is handed on: both findings are on the note.
