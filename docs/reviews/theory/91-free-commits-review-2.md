# Theory review: note 91, commits where every response is right (review 2)

**Verdict: fail, on one finding (R2-1).** Review 1's F2 and F3 are
answered. F1's definition is answered too: freeness is now judged by the
item's verdict, and the route has to go on. But the claim that the free
point "was a template defect" that is now fixed does not hold. The fix
narrows what the item accepts at a step whose production accepts every
place. The commit then shows e = 0.993 while grading nothing that the step
asks for. That is the loophole the rule is meant to close.

- **Reviewer:** "Review the item, gates and graph tools". This thread did
  not write note 91 or the types tool change.
- **Reviewed:** [note 91](../../theory/91-free-commits-carry-no-evidence-resolution.md)
  at `0f3ef1d` (main at `4e9c0119`); decision 2026-11-30 "Book I types
  stage: a point taken anywhere is placed on free places over the frame";
  `5c47dcb0`.
- **Method:** the types stage's own functions on the first subject's bank.
  Counts only (rule 10).

## Review 1's findings

- **F1, the definition: answered.**
  - §2 defines a free commit by the item's verdict (note 69 §4 rule 2), and
    asks that the route goes on from every response.
  - Rule 4 makes a commit required where no stored method goes on.
  - Rule 9's coverage holds at required commits.
- **F2: answered.**
  - The question quotes the resolution's three sentences and calls the
    rule a change, not a reading.
  - §3 settles it from results. I reproduced the figures from
    `domain/items.csv`: the 8 families carry 7.5 of 25.0 units of in-scope
    weight (30%), and every one of the 34 families carries weight.
  - Exempting gives up no assessed act (§1). The pointers are named: a
    banner at the resolution's §3, an applied-by line under §7.18 rule 8,
    and note 72 §5.
- **F3: answered.**
  - Rule 3 now rests on item 5's first part, note 77, and the resolution's
    "observed work".
  - §6 states that the method decision's unit is observed only in its
    written anchor, and ties that to note 72 §5's first item.
- **Reproduction.** The types stage reruns byte-identically: 81 types and
  1,215 commits, with `plan` the one type with no candidate where e > 0.
  `types` and `sweep` show current.
  - The real-range declarations (`207e71d3`, procedure-p's schema) and the
    sweep belong to `book1-tools` and `procedure-p`, which this thread does
    not review.
  - That the types stage reran on them is confirmed: `families.json` is
    one of its inputs, and the ledger is current.

## Finding

**R2-1. The free point is not fixed. The item now accepts 1 of the 135
places that the step's production accepts, so the commit fails §7.18 rule
7(b). Its e = 0.993 assumes an able responder who knows the trace's
arbitrary place.**

- The change (`right_places`) makes the only right place the trace's
  point, within half the hit target, on a new grid over the frame.
  Measured at that commit:
  - m = 135 places;
  - a = 1;
  - the production (`_point_on_check`, "take any point") accepts all 135.
- §7.18 rule 7(b), from the resolution's §3 test 2: "the correct acts
  must implement exactly the registered production … The acceptance
  relation on responses must agree in both directions." Here it disagrees
  at 134 of 135 responses.
- The evidence also means nothing at this step.
  - The resolution's able responder is "a performer of the step". Someone
    who can take a point anywhere has no way to find the trace's one
    place, so P_able(success) is not 1.
  - The recorded e = 0.993 comes from defining "correct" as the trace's
    choice. That makes a commit that grades nothing look like the
    best-evidenced place-on site in the bank.
  - So the commit is neither free under note 91, because the item rejects
    134 places, nor assessable, because no performer can meet the item's
    acceptance.
- **The cause is not a template.** It is note 69 §5's trace restriction:
  - the stored route goes on only from the trace's point;
  - no production evaluator yet re-solves later steps from another place.

  Until that exists, the commit is an open obstruction. It should be
  recorded as one, as `plan` was before this note, not made eligible by
  narrowing acceptance.
- The same restriction makes rule 7(b) fail more mildly at the other 9
  place-on commits of this type. There the production accepts 6–21 places
  on the object, and the compiled item (the kit's `right`) accepts one.
  The types stage counts a by the production there, so e is not
  overstated. Only at the free point does the narrowing create the
  evidence.
- **Review 1's share in this.** F1 asked that a non-free commit keep rule
  9's coverage. It did not say that rule 7(b) also binds there, and the
  fix met coverage by breaking 7(b).
- **For a pass:**
  - §2's last paragraph should say the free point is a required commit
    that fails rule 7(b) under note 69 §5's restriction, an obstruction
    until the production evaluator exists. It should not say it was a
    template defect now fixed.
  - Note 91's rule then needs nothing new. When the evaluator lets the
    route go on from every place, the commit becomes free under §2 as
    written.
  - The types tool should record the free point as ineligible, or as an
    obstruction, with that reason, not e = 0.993. That is a change to
    `book1-translate`, which I review. The 2026-11-30 decision's "e = 0.44
    at its 10 commits" should then be corrected.

## For a pass

1. R2-1: §2 states the free point as note 69 §5's obstruction under rule
   7(b), and the types record stops crediting it with evidence.
