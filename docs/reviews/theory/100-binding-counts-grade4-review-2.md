# Theory review 2 of note 100: counting binding alternatives in grade 4's evidence (round 1, reader B)

**Verdict: fail (F1 to F5).** §1's measurements reproduce, and items 1, 2
and 4 of §2 hold as texts. But item 3's open choice is not stated
correctly. Its status quo is wrong: grade 4's item picks a set today, not
an ordered group. Its count of the affected steps names two types the
choice cannot touch. Two of its three readings give an infinite B once
item 4 is applied. §5's test for when a reading "decides nothing" is not
the decision's objective, and the note does not weigh §7.18 rule 7(a),
the text that governs how a pick decodes to a step's inputs.

- **Reviewer:** thread "Review note 100 round 1 (reviewer B)", one of the
  two independent readers of round 1 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note (note
  96, note 92 C2)"). The procedure followed is that decision, decision
  2026-11-30 "Reviews run until clean (note 92 C1, status quo kept)", and
  note 97's GG (two generalist readers). Findings are measured on the
  stored work (workflow-correction.md W1, as note 87 R1 binds it to
  reviews).
- **Not read:** reader A's review. When I pulled to take a number, after
  F1 to F5 below had been found and measured, I saw the subject line of
  `95f4176` (review 1 of note 100) in `git log`. I have not opened the
  file. F1 and F3 were found from `ItemView.tsx` and the port grammar
  before that pull.
- **Reviewed:** [note 100](../../theory/100-binding-counts-grade4-resolution.md)
  at `4436e159`. I started on `40b65fa0`, as first briefed. The author
  then moved the review to `4436e159`, which makes item 3 an open choice
  because of the 138 steps. I had measured the same 138 steps on
  `40b65fa0`. Only `4436e159` is judged here.
- **Declared question:** do the note's claims follow from its inputs?
  Do note 69 §4 rules 1, 2 and 4, grade 4's recorded laws, the port
  grammar and the compiler's carrier layout give the count it states? In
  particular: does §2 item 3 state the open choice and its options
  correctly, and does a variadic port admit every length its token
  allows (item 4)?
- **Method:**
  - I read note 69 §§4–5, note 15 §7.18 rules 6 and 7, and
    research-asks.md A1 to A4.
  - I read grade 4's `law_grammar`, `laws` and `drag_templates`
    (`tools/translate.py` `CONVENTIONS`) and TRANSLATE.md §1.
  - I read construct.py's "port sorts" (`parse_token`, `port_table`,
    `fits`) and grade 4's `PORTS` and `PRODUCTIONS`.
  - I read compile.ts (`compileMethod`, the component carriers, `display`,
    `operands`, `gradeAct`) and `interfaces/src/render/ItemView.tsx` (the
    pick and its matching).
  - I re-counted §1 with my own script. It walks every bank trace and
    tracks the visible carriers: the givens, the given components some
    step of the trace reads, earlier results, and the read components of
    earlier results. At each step of the 176 `ports`-law types, it
    enumerates assignments at the step's arity under `construct.fits`.
    The accepted bindings are the same type's steps in the trace from
    this one on whose inputs are all shown. The cut is at 400,000
    assignments. I ran it under three readings: distinct and ordered,
    distinct as sets, and repeats allowed (ordered and as multisets).

## Checked (holds)

- **§1's table.** My counts, against the note's:
  - contexts: 5,329 (5,232 enumerated + 97 too many; with repeats,
    5,225 + 104);
  - more than the accepted bindings, ordered or as multisets: 4,946 for
    both (the note gives 4,945);
  - distinct, ordered: 4,949 (4,948);
  - distinct, as sets: 4,738 (4,736);
  - too many: 97 to 104 (the note gives 98 to 105).

  The differences of one or two come from small differences in how the
  carriers are built, and they touch no claim. The row label "more than
  one legal binding beyond the accepted ones" counts b > a, meaning at
  least one beyond. Read literally, it would mean two or more beyond,
  which gives 4,751 and 4,540. The label should say "at least one".
- **The 13 types with a = b at every context (multisets).** These
  reproduce exactly: `ang.count_degrees`, `ang.decide_inner`,
  `ang.full_turn`, `ang.is_straight`, `ang.straight`, `cnt.intervals`,
  `cnt.level`, `geo.name_angle`, `rel.arrays`, `rel.equation_addend`,
  `test.is_greater`, `unit.area`, `unit.perimeter`.
- **"(O) and (M) give the same contexts with a < b, and different b."**
  This holds at the step's arity: 4,946 contexts both ways. Under item 4
  it no longer holds (F3).
- **Item 1.** compile.ts's `display` lays out each given, each read
  component of a given, each committed product and each read component
  of a product. That is the note's list.
- **Item 2.** This is rule 2's text: the alive methods' enabled steps,
  not only the trace's next step.
- **Item 4, as a reading of rule 1 and the grammar.** Rule 1 makes legal
  every binding that the law and the declared sorts allow. `fits` takes
  any length its signature's tokens allow, and `<sort>*` is "one or
  more" (`parse_token` returns lo 1, hi None). The note is right that the
  trace step's length does not bound the offer.
  - 51 selected types have a variadic signature, as the note says. Six
    of them have `one` laws (`card.largest_left`, `card.put`,
    `card.smallest_left`, `ord.next`, `ord.place`, `pv.all_zero`). So 45
    of them are counted by item 4.
  - No variadic type declares a fixed `arity`, and grade 4 declares no
    `extras`. So nothing else bounds the length.

## Findings

**F1. The status quo §5 gives is wrong: grade 4's item picks a set today,
not an ordered group.**

- §5 says the item as built "behaves as (O): the operand group in
  ItemView is ordered, each click appends a carrier, a carrier can go in
  twice".
- `ItemView.tsx` makes the group ordered only where a law drops among
  `operands`: `const ordered = Object.values(instrument.laws).some((l) =>
  l.drop?.among === "operands")` (line 112; the header comment at lines
  15–17 calls that Book I's cite). None of grade 4's laws drops among
  `operands`. Theirs are `vocabulary`, `board`, `empty-product`,
  `gaps-of-row`, `places-of-chart` and `cell-of-product`.
- So for grade 4, `ordered` is false and the item behaves as (S):
  - a click toggles a carrier in or out of the pick (line 246), so a
    carrier cannot be picked twice;
  - a drag carries `picked`, with the pressed carrier added only if it
    is not already in it (line 224);
  - the commit matches with `sameSet` (lines 52 and 159), which needs
    equal length and equal sorted contents.
- A step whose operands are `[given:d, given:d]` has length 2. A pick
  holds at most `[given:d]`, so none of the 138 steps can be committed in
  the rendered grade 4 item today.
- compile.ts does not order the group either. It offers each step on
  its trace inputs (`operands` returns `steps.get(S(m))!.inputs`), and
  ItemView compares those as a set.
- §5 uses the status quo as the default ("(O) … is recorded" when the
  selections agree), and A1 needs the status quo stated correctly.
- **For a pass:** state the status quo as the code has it: (S) for
  grade 4's `ports` laws, and ordered only for laws that drop among
  `operands`. Say that the 138 steps cannot be committed in the rendered
  item today.

**F2. "138 trace steps of 6 types" mixes two counts, and two of the six
types are outside item 3.**

- Bank-wide, 183 trace steps bind one carrier to two ports:
  - `add.fact` 52, `frac.decide_same` 52, `frac.cmp_like` 35,
    `card.put` 30, `frac.via_numerators` 8, `pv.all_zero` 6;
  - `card.put` takes card-drop and `pv.all_zero` takes tile-to-cell. Both
    are `one` laws, which pick a single carrier. Item 3's reading of a
    `ports` group cannot affect them.
- The `ports`-law steps that bind one carrier twice are 147, of 4 types.
  138 of them are at contexts that §1 enumerates, and 9 are at contexts
  that are too many. So "138" is the enumerated subset of the four
  `ports` types, not the six types.
- Consequence: (S) says "rule 7(d) refuses their types". That names
  `card.put` and `pv.all_zero`, which (S) does not touch. The types (S)
  refuses are `add.fact`, `frac.decide_same`, `frac.cmp_like` and
  `frac.via_numerators`.
- **For a pass:** give the count as 147 `ports`-law steps of 4 types
  (138 at enumerable contexts), and name the four types (S) refuses.

**F3. Under (O) and (M), with item 4, B is infinite at every variadic
`ports` type.**

- (O) and (M) both let a carrier fill several ports. Item 4 lets a
  variadic port take every length its token allows.
- All 45 variadic `ports`-law selected types have an unbounded token
  (`<sort>*`, hi None). Examples are `ans.state`, `cnt.decide_keep`,
  `cnt.meth_choose`, `fac.is_prime` and `geo.rect_sides`.
- With repeats allowed, one carrier of the port's sort already fits
  `[x]`, `[x, x]`, `[x, x, x]` and so on. So |B| is unbounded at every
  context of those types that shows a carrier of the sort, and §3's
  m = Σ over B of |L| is infinite.
- Under (S), B is finite: at most 2^n − 1 subsets of n carriers.
- Consequences:
  - §5's plan, "Each of (O), (M) and (S) is run through certify, rank
    and record", cannot run for (O) or (M) as stated;
  - item 3's "(O) and (M) give the same contexts with a < b … and
    different b" holds only at the step's arity, which item 4 rejects;
  - item 4's counting method, "the sets that fit a signature are
    counted", assumes (S) and was not updated when item 3 opened.
- **For a pass:** state what bounds a repeated carrier at a variadic port
  under (O) and (M), from a source, or state that those readings are
  undefined there. Count item 4 under each reading item 3 keeps.

**F4. §5's test, "if they select the same build, the reading decides
nothing that matters here", is not the decision's objective, and part of
its run is already decided.**

- The reading lands in the `ports` law, and rules 1 to 3 apply that law
  to every act of the item: what is offered, which acts are correct, and
  which product a wrong act sets. The selection is only one place it
  lands. Two readings can select the same build and still grade the same
  physical act differently.
  - Example: `div.fact` (number-board) at `MCAS-2024-12b` step s3,
    inputs `[step:s1#0, step:s1#1]`, result 7.
  - Under (O), picking s1#1 and then s1#0 and dropping 7 binds the ports
    the other way round. That act is not the enabled step, so rule 2
    makes it wrong.
  - Under (M) or (S), the same act is the enabled step, so it is right.
  - The recorded e also differs between readings at the same build,
    since b differs (§1, 4,946 against 4,738 contexts with b > a).
- (S)'s build cannot equal (O)'s or (M)'s. Under (S), rule 7(d) refuses
  the four types of F2 and the families that use them. That follows
  from the note's own text, so running certify for (S) only to compare
  builds is not needed (A4: derive what can be derived).
- research-asks.md A4's tie exit does not record the status quo. When
  the objective ties, it makes the objective the pending decision and
  restarts at A1. §5 names no objective at all (A1, A2).
- **For a pass:** name the objective the reading is judged by and its
  source, covering what the law decides (rules 1 to 3, the recorded e).
  Evaluate the readings on it, and follow A4's exits as written.

**F5. The governing text on how a pick decodes is not weighed, and the
convention's rule is miscited.**

- Item 3 says the law is "the translate stage's published convention
  (§7.18 rule 7)". The rule that publishes the instrument conventions,
  pick included, is §7.18 rule 6. Rule 7 holds the four checks on a
  candidate commit.
- Rule 7(a) requires "the picked and dropped carriers … decode to the
  step's input occurrences". That speaks directly to item 3:
  - (S) cannot decode a pick of `{d}` to the two occurrences
    `[d, d]` (the note says this as rule 7(d)'s refusal);
  - (M) and (S) give two decodings of `{s1#0, s1#1}` for `div.fact`'s
    ordered ports (F4's example). Only the response tells them apart.
- Whether 7(a) separates the readings, and so whether A4's second exit
  applies, is the author's to derive. §2 says "this does not settle
  what a binding is" without weighing it.
- **For a pass:** cite rule 6 for the convention, and evaluate the three
  readings against rule 7(a).

## Handed on

- `item-compiler` (`interfaces/src/render/ItemView.tsx`): independent of
  how note 100 settles item 3, no grade 4 item can commit a step that
  binds one carrier to two `ports`, at the 147 bank steps of F2. The
  pick toggles and matches by `sameSet`. Under the note's (S) that is the
  intended refusal. I have not checked whether the record or the gate
  report lists those types and families as refused (decision 2026-11-30
  "A family refused under rule 7(d) is a reported obstruction").
