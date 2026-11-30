# Theory review 1 of note 100: counting binding alternatives in grade 4's evidence (round 1, reader A)

**Reviewer:** thread "Review note 100 round 1 (reviewer A)", one of the two
independent readers of round 1 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note (note 96, note 92 C2)").
Generalist reading (note 97: GG stands). I have not read the other reader's
review. I started on `40b65fa0`; the author moved the round to `4436e159`
before I wrote anything, and every finding below is on `4436e159`.

**Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md)
in full at `4436e159`.

**Checked against:**
- note 69 §4 rules 1, 2 and 4, and §5;
- grade 4's `tools/translate.py` `CONVENTIONS` (`law_grammar`, `laws`,
  `ranking_law`), `field_m`, `accepted_in`, and `translation.json`
  (`types`, `conventions.laws`);
- `procedure/construct.py` "port sorts" (`parse_token`, `port_table`,
  `fits`) and grade 4's `productions.py` (`PORTS`, `SORTS`);
- `interfaces/src/engine/compile.ts` (carrier layout, `spec`) and
  `interfaces/src/render/ItemView.tsx` (the pick), both at `4436e159`;
- decisions "Grade 4 counts a check type's accepted field responses over
  the whole field, from stated accepted runs" and "Ranking e: the range
  exception for |R_T| ≥ 2 needs both §7.2's reason and its consequence
  (note 98)";
- the 296 bank files.

## Question

Do the note's claims follow from its inputs, and do note 69 §4 rules 1, 2
and 4, grade 4's recorded laws, the port grammar and the compiler's carrier
layout give the count it states? In particular, does §2 item 3 state the open
choice of what a group pick is, and its options, correctly, and does item 4
(a variadic port admits every length its token allows) follow?

## Verdict

Not accepted.

## Findings on the question

- **F1. §5's status quo is wrong for grade 4. The item as built today picks
  a set, (S), not an ordered group, (O).**
  - §5 says: "The item as built today behaves as (O): the operand group in
    ItemView is ordered, each click appends a carrier, a carrier can go in
    twice, and compile.ts decodes the group in that order against the
    trace's ports."
  - In `ItemView.tsx` at `4436e159` the pick is ordered only where some
    law drops among the operands: `const ordered =
    Object.values(instrument.laws).some((l) => l.drop?.among ===
    "operands")` (line 112). The file's header says this is Book I's cite
    (TRANSLATE.md §1 "Selecting an operand group").
  - None of grade 4's `conventions.laws` has `drop.among: "operands"`. So
    for grade 4 `ordered` is false, the selection is set whole
    (`setPicked(ids)`, line 252), and the commit is matched by `sameSet`
    (line 159, defined at line 52). That compares sorted carrier lists of
    equal length, so it is a set of distinct carriers, reading (S).
  - Under `sameSet` a step whose inputs are `[given:d, given:d]` (length
    2) never matches a pick of distinct carriers. So today's grade 4 item
    cannot make those commits. This is (S)'s obstruction in practice.
  - `compile.ts` does not decode a group against ports. Its moves are
    `[step key, response]`, and `operands` returns the step's stored
    `inputs`. No binding is carried by a move. The source given for the
    sentence is "the item compiler's owner, 2026-11-30", which is not a
    stored text.
  - So §5's tie rule ("if they select the same build ... (O), which is how
    the compiler already names a step's operands, is recorded") rests on a
    status quo that does not hold. What the record does today is count
    responses only (no binding), and what the renderer does is (S).
  - **For a pass:** state the status quo from the code (grade 4: (S) in
    the renderer, no bindings in the record; Book I's operand group: (O)),
    and give the tie rule a ground that does not rest on (O) being current.

- **F2. With item 4, readings (O) and (M) make B infinite for every type
  with an unbounded variadic port. §5's evaluation cannot run as described.**
  - Item 4: "a variadic port admits every number of carriers its token
    allows". `parse_token` gives `<sort>*` lo 1 and hi None (unbounded).
  - Under (O) and (M) a carrier may fill several ports. So a `number*` port
    admits sequences or multisets of any length over even one visible
    carrier. |B| is then infinite, m = Σ_B |L| is infinite, and rule 8's
    e is 1 for the type at every context.
  - On the record, 45 of the 176 `ports`-law types have a signature with
    a `*` token (`pv.compose`, `pv.term_*`, `ans.state`, `rel.*`,
    `meth.*`, ...).
  - Only (S) gives a finite B there (at most 2^n − 1 sets over n
    carriers). Item 4's own counting sentence ("the sets that fit a
    signature are counted") is written for (S).
  - So item 3's readings do not just change b. Two of them, together with
    item 4, give no finite count for a quarter of the types. Either item 4
    needs a bound under (O) and (M) (none is in the grammar or the law), or
    (O) and (M) must say they forbid repeating a carrier inside a variadic
    port. Neither reading is stated in the note.
  - **For a pass:** state what (O) and (M) give at a `*` port. If the
    reading must bound repetition there, it is a further option for §5 to
    evaluate, not a detail of the count.

- **F3. Item 3's three readings are not shown to be all of them, and the
  enumeration's facts do not reproduce.**
  - **A missing reading.** The law's words are "one visible carrier per
    input port ..., picked as one group". A fourth reading fits them and
    keeps the repeated-input steps: (S′) the group is a set of distinct
    carriers, and the binding assigns one of the group's carriers to each
    port, each carrier used at least once. A pick of {d} then binds
    `[d, d]`. It is not (M): at arity 4, (M) counts
    multisets of size 4, while (S′) counts sets of size 1 to 4 that cover
    the ports. It is not (S): it does not refuse the 138 steps. The note
    gives no argument that "Three readings remain".
  - **The count of steps.** Counting bank trace steps whose `inputs` list
    names one carrier twice, I get 183 steps over all traces, in exactly
    the six types the note names (`add.fact` 52, `frac.decide_same` 52,
    `frac.cmp_like` 35, `card.put` 30, `frac.via_numerators` 8,
    `pv.all_zero` 6). That is 147 in the four `ports`-law types, 118
    distinct by (problem, rule, inputs, result) and 105 distinct by
    (problem, step id). None of these is 138. The note does not say what
    it counted.
  - **Two of the six types do not bind ports.** `card.put` is selected
    with `card-drop` and `pv.all_zero` with `tile-to-cell`. Both are `one`
    laws, and the note says itself that for them "the count is the response
    count already". So (S) does not refuse them under their selected
    templates. It affects only their `ports` candidates. The sentence "(S)
    ... so rule 7(d) refuses their types" holds for the four `ports`
    types only (`add.fact` on `number-board`; `frac.decide_same`,
    `frac.cmp_like`, `frac.via_numerators` on `option-drop`).
  - **For a pass:** add (S′) or show it is excluded, state the count's
    method, and say which types (S) refuses under their selected and
    candidate templates.

- **F4. §3's a leaves out a check type's accepted responses.**
  - §3: "a = the number of (binding, response) pairs equal to an enabled
    step of an alive method". A step has one result, so this gives one
    response per accepted binding.
  - For a check production, grade 4 counts the field's accepted responses
    at the step's binding from `accepted_runs`, over the whole language
    (`translate.accepted_in`; decision "Grade 4 counts a check type's
    accepted field responses over the whole field, from stated accepted
    runs"). Its a at one binding is that count, not 1.
  - Read as written, §3 would lower a for every check type and raise its e,
    against a current decision.
  - **For a pass:** define a as the pairs whose binding is an enabled
    step's and whose response that step accepts (its result, or for a
    check type the responses its stated runs accept).

- **F5. §3's ranking e is stated for every type. Note 78 rule 4, as amended
  by note 98, restricts it.**
  - §3: "rule 4's ranking e keeps note 78 rule 4's restriction of L to
    the responses in R_T, so e = 1 − a/(|B|·|W|)".
  - The record's `ranking_law` is that law "where |R_T| >= 2 ...
    otherwise blind_law". The decision on note 98 adds the switch back to
    rule 8's law when its (a) and (b) both hold. Types with |R_T| = 1 are
    note 99's.
  - **For a pass:** state the formula for |R_T| ≥ 2 outside note 98's
    switch, and point to rule 8's e and note 99 for the rest.

- **F6. §1's figures are not the count §§2–3 define. The note uses them as
  its size without saying so.**
  - §1 fixes the binding's length at "the step's own number of input
    ports", and takes the accepted bindings from "steps of the same type in
    the same trace".
  - §2 item 4 admits every length a variadic token allows. §2 item 2 takes
    a over every alive method, not one trace.
  - So for the 45 variadic `ports` types §1 undercounts b (F2 applies
    under (O) and (M)). At problems with several methods it may undercount
    a, so the row "more than one legal binding beyond the accepted ones"
    can overstate a < b.
  - §1's conclusion ("not a correction at the margins") likely survives
    both, but the figures are lower or upper bounds and should say which.
  - **For a pass:** label §1's figures as measured at the trace step's
    arity on one trace, or remeasure under item 2 and item 4.

- **F7. Item 4's "51 selected types" counts six types it does not apply
  to.**
  - Of the 188 types in `translation.json`, 52 have a signature with a `*`
    or `{lo,hi}` token. 51 of them have a selected template (all but
    `cnt.choose`). Six of those 51 have a `one` law (`card.largest_left`,
    `card.smallest_left`, `card.put`, `ord.next`, `ord.place`,
    `pv.all_zero`), where the pick binds one carrier and item 4's b does
    not arise.
  - The types item 4 governs are the 45 `ports`-law ones.
  - **For a pass:** say 45, or say what 51 counts.

## Checked (holds)

- **§1's 5,329 contexts.** Bank trace steps of the 176 types whose
  selected template's law is `binds: ports` number 5,329. Of the 188
  types, 176 are `ports`, 10 are `one` and 2 (`cnt.choose`,
  `fac.pick_side`) have no template.
- **Item 3 is open on the law's text.** "One visible carrier per input
  port ... picked as one group" says neither whether the group carries
  order nor whether a carrier may fill two ports. The repeated-input steps
  are in six types, as stated. Treating it as a research question
  (CLAUDE.md rule 2) is right.
- **Item 1.** `compile.ts` lays out each given on the family layout's
  carrier, each component a step reads on its own carrier (given and
  product components), and each product on its own carrier. The display
  in §2 item 1 matches.
- **Item 4's grammar.** `parse_token` and `fits` admit any length within
  a token's lo and hi, and the law defers to "construct.fits on the
  values". Read with item 3 as (S), item 4 follows. Grade 4's sorts are
  disjoint (number, decimal, fraction and word exclude each other's
  patterns; list and dict sorts are separate types), so counting sets by
  their sort composition is exact.
- **§3's m.** Rule 1 offers every response on every legal binding, so m =
  Σ_B |L|. Grade 4's field languages (`field_m`) and board detents do not
  depend on the binding, so a common W across bindings holds for ranking.
- **Rule 4's last sentence** is carried over correctly.

## Handed on

- Grade 4's renderer cannot make the repeated-input commits today (F1).
  That is a gap of the item under any reading but (S), and it is the
  interfaces stage's, not a finding on note 100's question.
