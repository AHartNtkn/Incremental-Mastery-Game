# Tool review: `item-compiler` (review 7)

**Verdict: `item-compiler` fail**, on R7-1 and R7-2. R7-3 is minor.

`63e7d47f` adds `bindings.countFree`, which counts the legal ordered
groups on a display where a carrier is in two sorts. Measured against
brute-force enumeration, it is exact. But:

- **R7-1.** It counts each `*` run only up to the reading's reach. The
  session's legality test puts no length bound on a run, so under a free
  reading the item accepts groups that m never counts.
- **R7-2.** Displays whose carriers are each in one sort still go to
  `countOrdered`. That function enumerates the set partitions of each
  sort's ports. Under a free reading two Book I problems still do not
  compile within 60 s each, and the whole subject did not compile in
  25 minutes. Sent through `countFree` instead, each compiles in about
  a second.

`gates` is not re-reviewed here. Its verdict (review 6, fail on F5)
stands.

- **Reviewer:** "Review the item, gates and graph tools". **Builder:**
  "Build the item compiler and gates stages".
- **Reviewed:** `63e7d47f`, on main at `63e7d47f`, under the decision of
  2026-12-01 "Ordered groups over carriers in two sorts are counted
  exactly (note 69)".
- **Against:** note 69 §4 rules 1 and 4 (the item takes every legal
  group, and m counts them); note 56 §1 (a construction that refuses
  rather than runs unbounded); note 104 §1 (the readings).
- **Method:**
  - interfaces typecheck and Vitest (85 of 85 pass);
  - scratch property tests that import `bindings.ts`;
  - a `git archive` scratch tree, with `compile_items.ts euclid-book1`
    run on every family with a 60 s limit each, and V8's tick profiler on
    one that timed out.

  Book I's record states no `pick.order` on main, and Book I publishes no
  reading. So in scratch I set its three `ports` laws to ordered and gave
  it the reading "H*" (no cap, no repeater limit, every run may repeat,
  reach "sort"), which the decision names as Book I's. If Book I's
  reading reaches "all", the counts change but the profile does not.

  Nothing in the repository was written except this review.

## What holds

- **`countFree` equals enumeration.**
  - The test: 3,000 random productions (one or two signatures of one to
    three ports, mixing single, optional, bounded and `*` ports, with
    refinements), each on one to four carriers. 40% of the carriers are
    in two sorts.
  - The truth: every word over the carriers, up to the longest any
    signature allows, kept when `legalOrdered` accepts it and some parse
    keeps each `*` run within its reach.
  - Result: **2,216 of 2,216 testable cases agree, 1,440 of them with
    carriers in two sorts**. The rest were mixed signatures or too large
    to enumerate.
- **It agrees with `countOrdered`** where both apply (each carrier in one
  sort, a free reading): 3,125 of 3,125 random cases with no empty run,
  and 2,836 of 2,836 with optional runs among other ports. The only
  difference is the empty group (R7-3).
- **Refusal.** A display with a carrier in two sorts under a reading with
  caps or unrepeated runs is refused at compile (`compile.ts:783`), not
  enumerated or bounded.
- **Gate B.** The commit message reports `check_bindings grade4` still
  agrees (5,329 contexts, 15,152 groups). I did not rerun it: grade 4's
  sorts are disjoint, so this commit does not change its path.

## Findings

**R7-1. Under a free reading, the item accepts ordered groups that m does
not count (note 69 §4 rules 1 and 4).**

- `countFree` and `countOrdered` cut each `*` run at the reading's reach:
  the display's carriers of its sort, or all of them. The decision says
  the same: "each `*` run no longer than the reading's reach".
- `legalOrdered` decides whether the item takes a group
  (`compile.ts:510`). It puts no bound on a run's length, and a free
  reading lets a run repeat carriers.
- A minimal case: one `*` port of points, and two points on the display.
  - `countFree` gives 6 (2 words of length 1, 4 of length 2).
  - `legalOrdered` accepts `[0,0,0]` and `[0,1,0,1]` too, and any longer
    run.
  - So the item takes groups without limit while m counts 6.
- In the property test, the session accepted more groups than the count
  in **223 of 428** cases with a `*` port.
- Under grade 4's (H) a `*` run is of distinct carriers, so its length
  is bounded anyway. That is why gate B, which checks grade 4, does not
  see this. It bites under the free readings this commit is for.
- **For a pass:** one bound for the item and the count. `legalOrdered`
  should refuse a run past its reach.

**R7-2. Single-sort displays still go to the enumerating counter, and
Book I does not compile under a free reading (note 56 §1).**

- `groupsAt` (`compile.ts:515–526`) sends a display whose carriers are
  each in one sort to `countOrdered`, and only mixed displays to
  `countFree`.
- `countOrdered` sums over every set partition of each sort's
  single-input ports (`partitions`, a Bell-number enumeration). Under a
  free reading there is no cap and no repeater limit, so every partition
  counts.
- Measured in the scratch tree:
  - **156 of 158 problems compile in under 2 s each. 2 hit the 60 s
    limit.**
  - The whole subject ran 25 minutes without finishing.
  - Profiled with `node --prof`, about 85% of the ticks of one timed-out
    problem are in `partitions` under `countOrdered`.
  - With `groupsAt` changed in scratch to send ordered types under a free
    reading to `countFree`, both problems compile, in 1 s and under 1 s.
    The property test shows the two counters agree on such displays.
- So "fixes Book I's 2-hour hang" holds for mixed displays, not for
  every display. I measured it under the reading the decision names for
  Book I. Book I's own record does not yet publish one.
- **For a pass:** under a free reading, count without enumerating
  partitions, for example through `countFree`, and Book I compiling
  under its reading within a stated time.

**R7-3 (minor). The two counters disagree on the empty group.**

- On a signature with no ports (Book I's `plan` and `g.point`):
  - `countOrdered` gives 1;
  - `countFree` gives 0 ("the empty group is no pick").
- m guards this with `Math.max(groups, 1)`. The site count for the
  lesson cap (`compile.ts:786`) does not, so a no-input step is one site
  or none depending on whether some carrier is in two sorts.
- **For a pass:** one convention for the empty group in both counters.

## What I saw

Nothing this commit changes is drawn: it changes counts and the cap. To
check that what is drawn still works at this commit, I compiled grade 4's
NYSTP-2026-16 at `63e7d47f` under the ordered copy of the record. I
rendered it after its worked example.

![Grade 4's NYSTP-2026-16 in a lesson after its worked example: the products row, captioned boards and rows](img/item-compiler-and-gates-review-7-end.png)

All seven worked moves are committed through the session, and the
session refused none. The products row reads "use a common denominator",
"scale one fraction", ÷, 2, 2, > and "yes", and the captions are as in
review 6. The hundreds-tens-ones chart stays empty and runs most of the
page's height. That comes from the family's layout in the record, not
from this commit.

## Would I be proud of it?

No.

- **What is good.** The new counter is exact, and fast where it is used.
- **What is not.**
  - Book I still does not compile under the reading it is meant to use.
  - Under that reading the item would take groups that its own count
    leaves out.

## For a pass

1. **R7-1:** the item's legality and its count share one bound on `*`
   runs.
2. **R7-2:** no partition enumeration under a free reading, and Book I
   compiling within a stated time.
3. **R7-3:** one convention for the empty group.
