# Tool review: `item-compiler` and `gates` (review 4)

**Verdicts: `item-compiler` fail, `gates` fail.**

- **item-compiler** fails on F3, now measured in play, and on the look
  (C2).
  - F3: once grade 4's record publishes the ordered pick, picking the
    right carriers in another order is neither committed nor counted. The
    record counts those bindings in m.
  - C2: the look answers No. A grade 4 item shows every decision's chips
    and every number board at once, with nothing saying which step each
    serves.
- **gates** fails on G3-1 and F5.
  - G3-1: G3's new forward exemption lets an oracle call through when a
    forward ends the same line.
  - F5: the gates stage has still never run through `pipeline.py`.

Fixed since review 3:

- the cap counts every method's sites;
- Book I compiles;
- the direction half of F4.

The grade 4 thread asked for the ordered pick of `a088002e` (note 104 §6
step 3) to be reviewed. Its renderer half is in this tool's files, so it
is covered here. Its translate, bindings, certify and record halves are
`grade4-tools`', reviewed by that tool's own reviewer.

- **Reviewer:** "Review the item, gates and graph tools". **Builder:**
  "Build the item compiler and gates stages". Earlier reviews:
  [1](item-compiler-and-gates-review-1.md),
  [2](item-compiler-and-gates-review-2.md),
  [3](item-compiler-and-gates-review-3.md).
- **Reviewed:** main at `3f9fe687`. That covers the changes to this
  tool's files since review 3, from `332c7f65` to `a088002e`, including:
  - `833aa731` (G3);
  - `89003a7d` and `54db5a0f` (the session bound);
  - `8a0e6386` (Book I compiles again);
  - `083916fd` (goals as values);
  - `a088002e` (the ordered pick).
- **Against:**
  - note 56 §4;
  - note 69 §4 (offers, wrong acts and counts);
  - note 104 §§3–4 and §6 with its decision of 2026-11-30;
  - P §7.18 rules 1, 7(c) and 8;
  - brainstorm 08 §4 (G3) and §5;
  - the writing-style references;
  - W3.
- **Method:**
  - a `git archive` scratch tree, with `compile_items.ts` run there for
    both subjects;
  - the interfaces typecheck and Vitest (73 of 73 pass);
  - a scratch copy of the G3 source test, fed planted sources;
  - a scratch Playwright driver over `preview.html?at=play`, which picks
    carriers and drops them on a chip as a player would. It ran on one
    compiled grade 4 family twice: with the record's laws as stored, and
    with `pick.order: "ordered"` added to each `ports` law, as
    `translate.py` now publishes them and the record stage will write
    them.

  `verify.py --full` was started too. It had not finished at my 28-minute
  limit: it had rebuilt up to Book I's types stage and reported no
  difference by then. So the reproduction here rests on the scratch
  compile.

  Nothing in the repository was written except this review and its
  images.

## What holds

- **Reproduction (grade 4).**
  - `compile_items.ts grade4` in the scratch tree compiles 287 items, and
    9 problems are not built, their families refused by the record.
  - Against the stored `interfaces/src/grade4/items.json`, every item is
    identical except its `cap`. The cap formula changed after the stored
    run, and the stage shows stale. The stage last ran through
    `pipeline.py` (`content/grade4/procedure/ledger.json`), so F5 is
    answered for grade 4's interfaces stage.
- **The cap (review S1's note for this tool).**
  - `cap.refused_in_lesson` is now 2·s + 1, where s is the distinct step
    keys over all methods (`compile_items.ts:141`). That is theory/68 §5
    as amended.
- **Book I compiles again.**
  - `compile_items.ts euclid-book1` reaches 157 of 158 problems. The
    124 anchors now compile, since their goal is phrased by the kit.
  - The one refusal is a suppose step, a refusal the account declares
    (note 56 §5).
  - So Book I's `interfaces` stage still cannot run, and the account says
    so.
- **F4, direction half: fixed.** A worked step's direction is now built
  from the record's law and the step's inputs, with no ids. For example:
  "Drag 6 and 3 onto "÷"." and "Drag 4, 6, 2 and 6 onto ">".".
- **The ordered pick follows note 104 §6 step 3.**
  - `orderedPick` makes the pick an ordered group where a law has
    `pick.order: "ordered"`. A click appends, a carrier may be picked
    twice, and the strip removes an entry.
  - The commit then matches an offer's operands in sequence
    (`ItemView.tsx:163`).
  - Measured in play: with the ordered law, the four givens picked in
    the trace's order and dropped on the decision's chip are accepted.
  - Under the set pick, a step that binds one carrier twice could not be
    committed at all. 85 compiled grade 4 steps do.

## Findings

**F3 (item-compiler; open since review 1, now measured in play). The
ordered pick makes the item refuse, without counting it, every binding
the record now counts (note 69 §4 rules 1, 3 and 4; §7.18 rule 7(c)).**

- The record's law and counts.
  - `translate.py` now publishes each `ports` law as an ordered group
    under (H). Its law text: "the commit is the step whose input
    occurrences are the group in port order".
  - Its counts take the binding alternatives into m: "m is the legal
    groups times the responses" (`candidates()`, note 69 §4 rule 4).
- The compiled item still offers each step only on its trace inputs.
  - `operands` is the step's stored `inputs` (`compile.ts:422`), and
    `offers` lists only enabled trace steps (`compile.ts:405`).
  - So a legal group other than the trace's matches no offer. The
    renderer then shows a guard message instead of a commit.
- Measured in play, on grade 4's NYSTP-2026-16.
  - The four givens were picked in another order (1, 3, 4, 6, not 4, 6,
    1, 3) and dropped on the first decision's chip.
  - Under the stored set law the act is accepted (`data-accepted` 1).
  - Under the ordered law it is not (0), and the item says "Nothing
    happened: no step takes those cards there."
  - Under note 69 §4 the act is wrong (rule 2). It should set its product
    and count at its commit site (rule 3). Instead it neither commits nor
    counts, which is the guard §7.18 rule 7(c) forbids.
  - Under the ordered law this applies to every one of the 2,473
    compiled `ports` steps (of 4,017) that have two or more distinct
    inputs: any order but the trace's is refused this way. Under the set
    pick only a wrong carrier set was.
- Why it matters now: the counts and the offers disagree.
  - Once the record reruns, the record's e and G14's m count bindings the
    item cannot take.
  - Note 69 §5's residual (the gates ran on the trace-restricted move
    space) states this only in general terms.
- Of note 69 §5's three inputs, two now exist:
  - the port sorts;
  - the pick law as data (`binds` and `order`), with grade 4's
    `bindings.py` able to enumerate legal groups.

  The production evaluator is the one still missing.
- **For a pass:** offers follow note 69 §4 rule 1 on the published law,
  with wrong bindings set and counted by rules 2–3.

**C2 (item-compiler; the look, G13). A grade 4 item shows all its
decision rows and number boards from the start, and nothing says which
step each one is for.**

- Measured on NYSTP-2026-16 as posed (image below):
  - eight number boards;
  - a hundreds-tens-ones chart about fifteen rows tall;
  - two rows of comparison chips;
  - four rows of the same four method chips;
  - two × ÷ rows and two + − rows;
  - a no/yes row.
- None is labelled, and all are live before any step that uses them.
- The renderer hides a step type's chips until its step only when steps
  of that type offer different options (`perStep`, `ItemView.tsx:153–156`).
  So four decision types with one shared vocabulary each draw a full row
  at all times.
- The worked example's direction says "onto 2 on the number board" when
  there are eight boards.
- Book I's look passed on this point (each chip only at its decision,
  `daf05fa4`). Grade 4's does not.
- **For a pass:** each row and board can be told apart by the step it
  serves, or appears only at its step, and a look that is a Yes.

**G3-1 (gates). The forward exemption removes the whole line, so an
oracle call that comes before a forward on the same line passes G3
(brainstorm 08 §4 G3; decision 2026-12-01 "G3: an oracle that forwards
to another oracle is not a call").**

- The exemption's pattern is
  `^\s*oracle\s*:\s*\(\s*(\w+)\s*\)\s*=>[^\n]*\.oracle…\(\s*\1\s*\)…$`. Its
  `[^\n]*` admits anything before the final forward, other oracle calls
  included.
- Run on planted sources with the same two regular expressions:

| Planted line | Result |
|---|---|
| `oracle: (s) => of(s, unit)?.oracle?.(s) ?? [],` (the forward) | passes |
| `oracle: (s) => (commit(other.oracle(s)[0]), of(s, unit)?.oracle?.(s) ?? []),` | caught |
| `oracle: (s) => session.commit(mod.oracle(s)[0]) && of(s, unit)?.oracle?.(s) ?? [],` | **passes G3** |
| `oracle: (s) => autoplay(kit.oracle(s)) \|\| of(s, unit).oracle(s)` | **passes G3** |

- The last two are oracles that commit or autoplay another oracle's move,
  which G3 exists to refuse.
- The decision's planted cases cover a call after the forward, not one
  before it. This is the same shape as review 3's G2 exemption.
- **For a pass:** exempt the forward by its whole form, with no oracle
  call allowed before it (for example `[^\n]*` replaced by an access chain
  that contains no `oracle`). Add the two lines above as planted cases.

**F5 (gates, open since review 1). The gates stage has never run
through `pipeline.py`.** `pipeline.py status grade4` shows `gates` "not
run", and the ledger has no entry for it.

## What I saw

I opened grade 4's NYSTP-2026-16 live, under the ordered law, and picked
the four givens in an order other than the trace's.

![The item as posed after a pick: the goal, the operand strip, the givens, an empty chart, eight number boards and the chip rows](img/item-compiler-and-gates-review-4-as-posed.png)

The page is about 4,300 pixels tall at 1,280 wide. The givens and the
strip are at the top. Below them are a tall empty chart, eight unlabelled
number boards and eleven rows of chips, all live at once.

![The top: the goal sentence names parameters; the strip holds 1, 3, 4, 6](img/item-compiler-and-gates-review-4-ordered-pick.png)

The strip shows the ordered group. The picked givens in the display turn
pale, with their numbers hard to read. The goal reads "whether
a_n/a_d op c_n/c_d is true", in parameter names. The account lists this
as a residual for the translation review, so it is not a finding here.
It is still what a player sees.

![The bottom: four rows of method chips, the operation rows, and "Nothing happened: no step takes those cards there."](img/item-compiler-and-gates-review-4-nothing-happened.png)

The chip "use a common denominator" was dropped on. The right cards, in
another order, give "Nothing happened". Under the stored set law the
same gesture is accepted.

## Would I be proud of it?

No.

- **What is good.**
  - The ordered pick lets a step that uses one number twice be committed
    at last.
  - The directions read as instructions.
- **What is not.**
  - A player faced with eleven unlabelled chip rows and eight boards
    cannot tell where a step goes.
  - The right numbers picked in another order meet "Nothing happened"
    instead of a refusal with a reason.

## For a pass

1. **item-compiler, F3:** offers on every legal binding of the published
   law, and wrong bindings set and counted (note 69 §4).
2. **item-compiler, C2:** rows and boards told apart by their step, or
   shown only at it, and a look that is a Yes.
3. **gates, G3-1:** the forward exempted by its whole form, with the
   planted cases.
4. **gates, F5:** the stage run through `pipeline.py`.
