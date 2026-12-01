# Tool review: `item-compiler` and `gates` (review 5)

**Verdicts: `item-compiler` fail, `gates` fail.**

- **Fixed since review 4:**
  - F3 (acts on every legal binding);
  - C2 (captions);
  - G3-1 (the oracle forward).
- **item-compiler** fails on I5-1: the compiler reads a pick law that
  states no order as a set of distinct carriers. The renderer draws the
  same law as an ordered strip, and the subject's published convention
  says ordered. This newly refuses four Book I problems that compiled at
  review 4. Two minor findings go with it:
  - I5-2: a Book I hint now shows on grade 4 items;
  - I5-3: a refusal count that counts lines, not problems.
- **gates** fails on F5 alone: the stage has still never run through
  `pipeline.py`.

The three answering commits each leave the subjects' `interfaces` stages
refusing on inputs the subjects owe: kit captions, and grade 4's record
rerun under the ordered law. Those are fixes in the inputs (note 56 §6),
not findings here. The owners are listed under "Work in flight".

- **Reviewer:** "Review the item, gates and graph tools". **Builder:**
  "Build the item compiler and gates stages". Earlier reviews:
  [1](item-compiler-and-gates-review-1.md) to
  [4](item-compiler-and-gates-review-4.md).
- **Reviewed:** `32c95474` (F3), `e270709f` (G3-1) and `f4475cb1` (C2),
  on main at `507886b7`, under their three decisions of 2026-12-01.
- **Against:**
  - note 69 §4;
  - note 104 and its decision;
  - P §7.18 rules 7(a) and 7(c);
  - brainstorm 08 §4 (G3) and §5;
  - each subject's TRANSLATE.md §1;
  - the writing-style references;
  - W3 and workflow-correction step 6 (migrate the work in flight).
- **Method:**
  - interfaces typecheck and Vitest (83 of 83 pass);
  - `check_bindings.ts grade4`;
  - a `git archive` scratch tree, with `compile_items.ts` run there for
    both subjects;
  - the G3 pattern copied into a scratch script and fed planted lines;
  - the scratch Playwright driver of review 4, on `preview.html?at=play`
    (a lesson session).

  For the play and the look, the scratch tree's grade 4 record was given
  `pick.order: "ordered"` on its `ports` laws, as the record stage will
  publish them. Its kit's `typeName` was also given a fallback to the
  rule id for the types it does not yet name. Both edits were in scratch
  only. Nothing in the repository was written except this review and its
  images.

## Review 4's findings

- **F3, fixed.**
  - A `ports` pick now takes the act of its target's step type on any
    legal group. The verdict comes from the traces. A wrong act is
    refused in a lesson and kept in a test.
  - m counts the legal groups times the responses.
  - `check_bindings.ts grade4`: "5329 contexts' counts and 15152 groups'
    decodings agree with tools/bindings.py".
  - Played on NYSTP-2026-16 under the ordered law:

    | Pick order | Result |
    |---|---|
    | 4, 6, 1, 3 (the trace's) | accepted (1, refused 0) |
    | 1, 3, 4, 6 | committed and refused as a wrong act (accepted 0, refused 1) |

    In review 4 the second order gave "Nothing happened".
  - The route search and G10, G12 and G14 still walk the listed acts.
    The decision says so, and parks rule 5 as research candidate 12.
- **C2, fixed.**
  - Where an item draws several step types of one template, each row and
    board is captioned with the kit's words for its type. The worked
    direction names it: "Drag 6 and 3 onto 2 on the "divide" number
    board."
  - The compiler refuses an item whose kit gives no caption. That is a
    construction refusing a missing input.
- **G3-1, fixed.**
  - The prefix before the forward may no longer contain `oracle`
    (`(?:(?!oracle)[^\n])*`).
  - Rerun on review 4's planted lines:
    - the forward passes;
    - both oracle calls placed before a forward are caught.
  - A forward split over two lines still passes, which is right.
  - An oracle reached by a computed name (`kit['ora' + 'cle'](s)`) also
    passes. That is the name-matching residual review 3 recorded (W9).

## Findings

**I5-1 (item-compiler). The compiler reads a pick law with no stated
order as a set. The renderer draws the same law as an ordered group, and
the subject's published convention is ordered (note 69 §4 rule 1;
§7.18 rule 7(a)).**

- The decision of 2026-12-01 (F3) says: "Where the record's law says
  `pick.order: "ordered"`, the group is a sequence … Otherwise it is a
  set of distinct carriers."
- Book I's record has three `ports` laws, none with `order`:
  - `option-drop`;
  - `state`;
  - `fact-field`.

  Book I's TRANSLATE.md §1 states its operand group as ordered: "Clicking
  … appends it to the group, in order, and a carrier may be appended
  more than once (… the traces bind the same point twice) … every ordered
  tuple of visible carriers of the ports' sorts is a legal binding". The
  option-drop row of its template table picks "the operand group the
  player has selected".
- The renderer's `orderedPick` makes the same item's pick an ordered
  strip, since a Book I law drops among the operands. So the strip lets a
  player pick a carrier twice, and the compiler then judges that group
  illegal.
- Measured, `compile_items.ts euclid-book1` in the scratch tree: 11 of
  158 problems refused.
  - 1 is the known suppose step (note 56 §5).
  - **4 are refused because a step binds one carrier twice**: "inputs
    are not a legal set under its template's pick law".
  - 6 lack kit captions (see "Work in flight").
  - At review 4 the same tree compiled 157 of 158.
- The default is not from any source. Note 69 §4 rule 1 makes legality
  "what the template's pick and drop law … allow". A law that does not
  say whether it is ordered allows neither reading by itself.
- The decision calls the four refusals "a finding for Book I's
  translate stage". They come from this tool's default, though, and its
  own renderer reads the law the other way.
- **For a pass:**
  - the compiler and the renderer read one law the same way;
  - a `ports` law that states no order is refused at compile, not read
    as a set.

  Book I's record then states its order, from its TRANSLATE.md §1.

**I5-2 (item-compiler, minor; the look). Book I's strip hint now shows
on grade 4 items.** The ordered strip's empty state reads "Click points,
lines and cards to put them here, in order." (`ItemView.tsx:434`, from
`d0f3c75b`, Book I's renderer). Grade 4 items have no points or lines.
Under the ordered law every grade 4 item shows this strip (image below).
**For a pass:** the hint's words come from the kit, or name no subject's
carriers.

**I5-3 (item-compiler, minor). The refusal summary counts refusal lines
as problems.** At HEAD, `compile_items.ts grade4` prints "304 of 296
problems do not compile". The 304 lines name 134 distinct problems.
**For a pass:** count the distinct problems.

**F5 (gates, open since review 1).** `pipeline.py status grade4` still
shows `gates` "not run". The interfaces stage cannot run now either (see
below).

## Work in flight (inputs owed, not findings)

The three commits move both subjects' `interfaces` stages from compiling
to refusing.

- **Grade 4 at HEAD (stored record, no order stated).** 134 of 296 bank
  problems are refused:
  - steps that bind one carrier twice, under the set default (I5-1);
  - steps of field types the kit gives no caption.

  Under the ordered record, the decision measures 41 field types still
  needing captions. Owed by the grade 4 thread:
  - the record rerun under the ordered law (already planned);
  - the kit's `typeName` for those types.
- **Book I.**
  - 6 problems need captions for option-drop types the kit does not
    name. Owed by `book1-translate`'s kit.
  - The decision text counts the four binding refusals, not these six.
- Workflow-correction step 6 asks the change to migrate the work in
  flight. Neither the decisions nor owners.json record what each subject
  now owes, except the four Book I binding refusals. I am telling both
  subjects' threads.

## Observations

- **The lesson cap.** `cap.refused_in_lesson` on NYSTP-2026-16 under the
  ordered law is 7,734,869,380,248,549. Every legal group is now a site,
  so theory/68 §5's "at most 2s + 1" is no longer a usable duration bound
  on grade 4. The decision names this as research candidate 13. The
  durations tool should not read the cap as a bound until that is
  settled.
- **The goal sentence** still names parameters ("whether a_n/a_d op
  c_n/c_d is true"). The account leaves this to the translation review.

## What I saw

![Grade 4's NYSTP-2026-16 as posed: the strip, the givens, the chart, captioned number boards, captioned chip rows](img/item-compiler-and-gates-review-5-as-posed.png)

Every board and every chip row now has its caption above it, for
example "divide", "times one", "common denominator" and "against one
half". The four method rows still hold the same four chips each, but the
captions say which decision each row answers. The page is still long,
about 4,800 pixels at 1,280 wide.

![The top: the goal in parameter names and the strip's hint about points and lines](img/item-compiler-and-gates-review-5-top.png)

At the top, the empty strip tells a fractions player to "Click points,
lines and cards" (I5-2).

## Would I be proud of it?

No, though it is close.

- **What is good.**
  - The ordered pick now behaves as the record says: a different order
    is a wrong act, refused and counted.
  - Every row and board says what it is for.
- **What is not.**
  - A grade 4 player is told to click points and lines.
  - In Book I, a player whose strip holds a point twice is judged by a
    law the strip does not follow.

## For a pass

1. **item-compiler, I5-1:** one reading of each law, and a law with no
   stated order refused.
2. **item-compiler, I5-2:** a hint that fits the subject.
3. **item-compiler, I5-3:** the summary counts problems.
4. **gates, F5:** the stage run through `pipeline.py`.
