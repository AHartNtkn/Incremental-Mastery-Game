# Theory review 34 of note 98: ranking evidence where every in-range response is correct (round 18, reader Y)

**Verdict: fail (G1; G2 is minor).** The rule of §5 follows from note 78
§7.2 read link by link in rule 11's order, and every grade 4 conclusion
the note draws holds on the record. But §1's answer on the
`anchor-cnt.choose` context says the anchor has one binding and would
meet condition (a) once the obstruction is lifted. Under the number
field's recorded pick law and cnt.choose's declared ports, the anchor has
more than one legal binding, and only one of them is the stored step's,
so by §2's own range condition it fails (a). Separately, §4 says
`translation.json` is unchanged from 53b6114d through 8da3344f, which is
false, although the values the note reads from it are unchanged.

- **Reviewer:** thread "Review note 98 round 18 (reviewer Y)", one of the
  two independent readers of round 18 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note"). The
  procedure followed is that decision with decision 2026-11-30 "Reviews
  run until clean", note 97's GG (two generalist readers), and decision
  2026-11-26 "Review findings are measured defects" (a finding must be
  shown on stored work or on an input ordinary use reaches).
- **Not read:** reviews 9 to 32 of this note, and the other reader's
  review of this round. I took this review's number from the file names
  on `origin/main` without opening any review of note 98. My first push,
  as review 33, was refused because the other reader had pushed review 33
  meanwhile; in the `git log` that showed this I saw its commit subject
  (a fail on §1's anchor sentence and, minor, on `translation.json`
  changing at `effa512`). This review was written and committed, with G1
  and G2 as they stand here, before that; I renumbered it to 34 and added
  this sentence, and have not opened the other file.
- **Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
  at `8958d3af`, in full.
- **Declared question:** do the note's claims follow from its inputs, and
  does the text it cites (notably notes 78, 91, 69, 80, 99, rule 11) give
  the rule it proposes?
- **Method:**
  - I read note 78 §§5–8 (rules 4 and 5, §7.1, §7.2), note 91 §2, note 69
    §§4–5, note 99 in full, and note 15 §7.18 rules 8, 9 and 11 with their
    amendments (i) to (vi), all at `8958d3af`.
  - I read `procedure/construct.py` `joint_best` and `port_table`, grade
    4's `productions.py` (`cnt.choose`, `fac.pick_side`, `rel.arrays`,
    `PORTS`, `SORTS`), `tools/record.py` (`_route_bound`, the candidate
    rows and their ineligibility markers, the refusal block),
    `tools/catalog.py` (`OtherRectangle`), `tools/teacher.py`
    (`choose_checked`) and `bank/anchor-cnt.choose.json`, at `8958d3af`.
  - I read `translation.json` at `53b6114d`, `8da3344f` and `8958d3af`:
    `candidates.types`, `types`, `results`, `conventions.laws` and
    `conventions.law_grammar`; and `git log`/`git diff` of that file
    between those commits.
  - I listed every candidate in `candidates.types` with ranking e 0 and
    took |R_T| from `results`, to test §2's claim that no template of a
    type with |R_T| ≥ 2 meets the range condition anywhere.

## Checked (holds)

- **§1's table** matches the record at `53b6114d` and `8da3344f`:
  card-drop 0 (declared 0.5) and number-field 0.888888 for both card
  types; `cnt.choose` number-field 0 (declared 0.999956); `fac.pick_side`
  number-board 0 with declared 0 (ineligible), number-field 0 (declared
  0.999999 = 1 − 8/10⁷, the check's runs [2, 9]). R_T of `fac.pick_side`
  is {2, 3, 4}, so "1 − 1/3" is right for one correct response; R_T of
  `card.largest_left` is {1, …, 9}, so "1 − 1/9" for the field is right.
- **§1's route claims.** `OtherRectangle.solve_all` takes
  `dk = (big or valid)[0]`; every `fac.pick_side` step in
  `OtherRectangle.solve` is followed by a step that reads K.
  `choose_checked` always writes `compare(n)` after `cnt.choose`, and
  `cnt.decide_keep` reads the comparisons. `record.py`'s `_route_bound`
  refuses a check type whose check accepts more than one value at a commit
  whose product a later step reads, and records one witness per type.
- **§2's grade 4 claim.** A template meets the range condition only where
  the item's verdict accepts several values, so only check productions
  with whole-number results can. Grade 4 has four: `cnt.choose`,
  `fac.pick_side`, `rel.arrays` (accepts the asked sizes, a few values of
  R_T = 12..60) and the relation checks, whose responses are lists. The
  other zeros in `candidates.types` are `record.py`'s ineligibility
  marker (`"e": 0` with an `ineligible` reason), not computed ranking e.
  So no template of a type with |R_T| ≥ 2 meets the condition, as §1 and
  §2 say.
- **§3's order.** Rule 11 ranks "most distinct original target types
  assigned a drag" before "largest minimum of e_h". `joint_best`'s
  independent case keeps only a type's drag templates when one is
  feasible, and grade 4 has no layout with a non-empty `requires` (186
  families), so it is always in that case. §3's "selectable" set is what
  the selection compares at the fourth criterion.
- **§3 to §5 against note 78 §7.2.** §7.2's argument is (i) knowing R_T is
  knowing the answer, (ii) every template's ranking e is 0, (iii) so every
  build's least is 0, and its "So" switches the law. Option 4 asks (i) of a
  template (condition (a)) and (ii)–(iii) of the type in rule 11's order
  (condition (b)), and switches only templates where (i) holds. Options 2
  and 3 each drop a link, and the note shows a case for each where the
  dropped link fails. The extension beyond |R_T| = 1 is labelled as the
  note's derivation, not §7.2's text. Rule 8's feasibility and note 91's
  free commits are left as they are, as note 91 §2 and §7.18 rule 8 (as
  amended) require.
- **§6.** On the record e* = 0 through card-drop (the card types' only
  drag), so rule 11's fourth criterion ties every grade 4 build, and §5
  does not reach the card types since their field never accepts every
  value of R_T.

## Findings

**G1. The anchor of `cnt.choose` has more than one legal binding, so it
would not meet condition (a) if the obstruction were lifted.** §1 (lines
65–70) says:

> The anchor `anchor-cnt.choose` is the exception: its only step s1 gives
> 33 and nothing reads it, so by the item's verdict it would accept every
> value of R_T there on its one binding and meet condition (a) […]. It is
> not an instance today only because the type is refused and a refused
> type is not ranked.

The inputs say otherwise:

- `cnt.choose`'s ports are `[["number*"]]` (`productions.py` `PORTS`),
  any number of number carriers.
- Its only template is `number-field`, whose law is `binds: ports,
  state: any` (`conventions.laws`), which `law_grammar` defines as "one
  visible carrier per input port of the step type, each holding a value of
  the port's declared sort". §2 of the note states the same law (review
  21, X1).
- The anchor shows two number carriers, `in0` = 17 and `in1` = 49, and
  its one stored step binds them as (in0, in1).

So the field offers at least (17, 49) and (49, 17), and with `number*`
also (17) and (49) alone. Only a fixed arity of two with order ignored
and no carrier used twice gives one binding, and neither the law nor the
port declaration states that. By note 69 §4 rule 2 an act is correct
only when its binding equals an enabled step of an alive method; the one
stored method binds (in0, in1), so acts on the other bindings are wrong
even with the production evaluator. §2's range condition then fails ("a
binding on which no alive step takes the act fails it"), and so does
condition (a) of §5. Note 99 §2 measures the same law: under
`number-field` most bank occurrences of the |R_T| = 1 types have more
than one legal binding.

What this changes: the note's conclusion ("neither type is an instance")
still holds, now for two reasons rather than one. But the stated reason,
"only because the type is refused", is false, and so is the prediction
that lifting the obstruction makes the anchor an instance of §5. With
bindings counted, the field at the anchor ranks 1 − 1/b > 0 (b ≥ 2 legal
bindings, the stored one accepted for every value of R_T), so there is no
zero there to switch. Fix: state the anchor's bindings under the number
field's law and draw the conclusion from them. Whether the anchor's
bindings are counted on today's record is note 99's measurement, and the
note may hand the count on, but it should not assert one binding.

**G2 (minor). `translation.json` changed between 53b6114d and 8da3344f.**
§4 (line 235) says "The stored record (53b6114d, and `translation.json`
unchanged through 8da3344f; review 31, N2)". `git log 53b6114d..8da3344f
-- content/grade4/procedure/translation.json` lists `effa512` ("Grade 4:
the record is tools/record.py; min_evidence is rule 8's e …"), and the
diff is 63,269 insertions and 8,348 deletions: at `53b6114d` `types` is
empty, at `8da3344f` it holds a selection of 190 types. The values the
note reads are unchanged (`candidates.types` for the four types are
identical, and the new selection takes card-drop, and the field for
`cnt.choose` and `fac.pick_side`, each with `min_evidence` 0.0), so the
sentence it supports, "still ranks both fields at 0", holds. Fix: say
that the candidates and their e are unchanged through 8da3344f, or cite
8da3344f's selection, which shows the same zeros.

## Notes (not findings)

- **N1.** §5 reads note 80 rule 6's eligibility under rule 4's law
  "before any switch" for condition (b), then lets the selection read the
  switched e. It does not say whether rule 6 is re-read on the switched e
  in that selection. The case where it would matter needs a drag that rule
  6 made ineligible against another drag at 0 and that has a context
  meeting the range condition. No grade 4 type has one (above), so this is
  a residual, not a finding.
- **N2.** Condition (a) is met by any template of the type, selectable or
  not, while (b) is about the selectable ones. When the only template
  meeting the range condition is not selectable (a field beside a drag at
  0 through its own foils), the switch changes no selectable template and
  the type still pins every build at 0. The switch is then idle, not
  wrong, and grade 4 has no such type.
- **N3.** The independent case of `joint_best` is the only one in which
  "a feasible drag template exists" is the same as "every compared build
  gives the type a drag". With a layout that requires a template,
  "fewest auxiliary families" is compared before drag count and could
  select a build where a type with a feasible drag takes entry. No
  subject's layouts require a template today.

## Handed on

- `grade4/record`: `translation.json` at `8958d3af` predates the record
  changes it is described by. Its selection takes `pv.tens` on
  `tile-to-cell` with `min_evidence` 0, although the candidate row is
  marked ineligible under note 80 rule 6, and decision 2026-11-30 "Grade
  4's record is its own tool, writes rule 8's e as min_evidence, and
  refuses a record without a selection" says the ineligible tile is never
  selected (its row still carries `e_declared` 0.9, which `record.py` at
  `effa512` already sets to 0 for such a row). `translation.json` has not
  changed since `effa512`, and `pipeline.py status grade4` shows certify
  and rank stale, so this is likely the known pending rerun; it is listed
  so the rerun is checked for it before anything reads the selection.
