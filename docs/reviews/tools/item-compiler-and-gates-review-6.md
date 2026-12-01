# Tool review: `item-compiler` and `gates` (review 6)

**Verdicts: `item-compiler` pass, `gates` fail (F5 only).**

- `5024f397` fixes I5-1, I5-2 and I5-3 of
  [review 5](item-compiler-and-gates-review-5.md), under the decision of
  2026-12-01 "A ports law that states no order is refused at compile".
- The gates stage has still never run through `pipeline.py` (W3).

Both subjects' `interfaces` stages now refuse until their inputs catch
up. These are refusals of missing inputs, not defects of the tool; they
are listed under "Work in flight".

- **Reviewer:** "Review the item, gates and graph tools". **Builder:**
  "Build the item compiler and gates stages".
- **Reviewed:** `5024f397`, on main at `5024f397`.
- **Method:**
  - interfaces typecheck and Vitest (83 of 83 pass);
  - a `git archive` scratch tree, with `compile_items.ts` run there for
    both subjects, and for grade 4 again under a scratch copy of its
    record with `pick.order: "ordered"` on its `ports` laws;
  - `preview.ts` on grade 4's NYSTP-2026-16 from that copy.

  Nothing in the repository was written except this review and its
  image.

## Review 5's findings

- **I5-1, fixed.**
  - A template whose pick binds `ports` under a law with no `pick.order`
    is now refused at compile. It is no longer read as a set.
  - So each law has one reading. The renderer's ordered strip and the
    compiler's ordered group are the same reading, and a law that
    publishes none is not built.
  - Measured on Book I, whose record states no order on its three
    `ports` laws: every refusal of that kind names the missing order
    ("states no order (pick.order), so no reading of its group is
    published"). None reads as a set.
- **I5-2, fixed.** The strip shows only for an ordered pick. Its hint
  now reads "Click what you pick to put it here, in order.", which names
  no subject's carriers (image below).
- **I5-3, fixed.** The summary now counts problems. Grade 4 at HEAD:
  "283 refusals, naming 283 of 296 problems". Book I: "25 refusals,
  naming 24 of 158 problems".

## Work in flight (inputs owed, not findings)

- **Grade 4.**
  - The stored record states no order, so 283 of 296 problems are
    refused. The record rerun under the ordered law waits in the certify
    chain, as the grade 4 thread said on 2026-12-01.
  - Under the ordered copy, 10 problems are still refused (14 refusals).
    The kit gives no caption for two step types: `pv.times_pow10` (10
    refusals) and `pv.times10` (4 refusals). `00737cfd` added the 41
    names the F3 decision counted, but not these two.
- **Book I.** 24 problems are refused:
  - the known suppose step;
  - the rest on its laws' missing order, together with the six caption
    refusals review 5 counted.

  Owed by `book1-translate`: the record stating its order, from its
  TRANSLATE.md §1, and the kit's captions.

## What I saw

![The top of grade 4's NYSTP-2026-16: the goal sentence, the strip's hint, the givens](img/item-compiler-and-gates-review-6-top.png)

The empty strip now says "Click what you pick to put it here, in order."
Below it are the givens. The captioned rows and boards are as in
review 5.

## Would I be proud of it?

Yes, for what this tool draws.

- The pick works as the record says.
- Each row and board says which step it serves.
- The hint fits any subject.

The goal sentence still reads in parameter names ("whether a_n/a_d op
c_n/c_d is true"). That text is the family's declared `requested`, shown
verbatim. The tool's account leaves its wording to the translation
review, so it is not this tool's to fix. I am raising it with the
grade 4 thread.

## For a pass (gates)

1. **F5:** the gates stage run through `pipeline.py`. It needs grade 4's
   interfaces stage to run first, which needs the inputs above.
