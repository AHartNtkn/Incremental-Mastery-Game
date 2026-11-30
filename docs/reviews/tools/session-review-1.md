# Tool review: `session` (review 1)

**Verdict: fail, on one finding (S1).** The refusal bound of theory/68 §5
holds only for items that declare their commit sites. Any other item runs
an unbounded lesson. In the running game a fourth refusal at one site
leaves the item open, so the look answers No.

- **Reviewer:** "Review the item, gates and graph tools", assigned by the
  coordinator on 2026-11-30. This is the first review of the tool.
  **Builder:** "Build the item compiler and gates stages".
- **Reviewed:** `interfaces/src/engine/session.ts`, `guide.ts` and
  `annotate.ts`, on main at `f8cb881d`. Their last changes were
  `cc75854c` and `d91eed63`.
- **Against:**
  - brainstorm 07 §§5 and 8 (the three modes; the guide);
  - note 44 item 4 (every execution bounded);
  - theory/68 §§3 and 5 (at most three tries at each commit site; the
    third refusal ends the item);
  - theory/79 §2.2 (grading after a kept wrong commit).
- **Method:**
  - the engine's tests;
  - a scratch driver that runs one compiled two-method item of the first
    subject in a lesson session and refuses twice at every reachable site;
  - the game's own runner, played in Chromium against the stub content.

  Under rule 10 the first subject's item is given by counts only. Nothing
  in the repository was written except this review and its images.

## What holds

- **The three modes** (brainstorm 07 §5).
  - In a lesson, a wrong commit is refused with the module's explanation.
  - In a test, the commit is kept, and `afterWrong` makes later acts be
    graded on their actual inputs (theory/79 §2.2). If the item cannot
    grade them, the session raises instead of guessing.
  - In a guide, only the directed move is accepted, compared by the spec's
    canonical key.
  - What is offered and what a move computes do not depend on the mode.
- **The guide** (brainstorm 07 §8).
  - It never calls `apply`.
  - It shows the goal at once and the direction only after the delay.
  - A refusal before the reveal repeats the goal, never the direction.
  - Undo steps it back.
  - `annotate.ts` marks steps of earlier units non-instructional.
- **The per-site rule, where an item declares it.**
  - `refusedAt` counts refusals per site: `item.site(state, move)`, or
    `guide:<step>` in a guide. The item ends, failed, and logs `end` when a
    site exceeds `refusedPerSite`.
  - For compiled items, `refusedPerSite` = 2 and the site is the trace
    step, so the third refusal at a site ends the item, as theory/68 §5
    says.
  - The compile tests cover both this and the older item-wide bound. 45 of
    45 pass in `chart`, `compile` and `gates`.
- **Undo** is free, and is refused after the end. `submit` keeps one
  submission in a test.

## Findings

**S1. The bound applies only to items that declare `site` and
`refusedPerSite`. Every other item has unbounded refusals in a lesson and
a guide (theory/68 §5; note 44 item 4).**

- `commit()` takes `refusedPerSite ?? Infinity` and `refusedCap ??
  Infinity`. A move whose item gives no `site` counts toward neither.
- theory/68 §5's rule is for every lesson or guided session: "A lesson or
  guided session ends the item at the third refusal at any one commit
  site." §2 excluded the unbounded status quo.
- **Measured in the running game** (stub content; screenshot below):
  - I opened a lesson and gave four wrong answers at its one commit site.
  - Each was refused with the reason, and the item stayed open after the
    fourth.
  - The stub's items declare neither field, so the session never ends
    them.
- The session accepts the item silently instead of refusing it. That is a
  check left to each item, not a construction (note 56).
- **For a pass:** a lesson or guide session refuses to start on an item
  without `site` and `refusedPerSite`, or derives the site itself, so that
  the rule holds for every item it runs.

## What I saw

I ran the game (`npm run dev` in `game/`), opened a building's lesson,
and played its guided walk and its practice item as a player would.

![The guided walk after a wrong entry: the goal, the direction, and "Not that one."](img/session-review-1-guide.png)

In the guided walk, the goal ("Work out 7 × 5.") and the direction
("Enter 35.") are shown together, since the game passes a guide delay of
0. A wrong entry is refused with "Not that one." The session's own
message repeats the goal and direction, but the game shows its fixed
words instead. Since both are already on the card, nothing is lost. Next
stays disabled until the directed entry is made.

![The practice item after four wrong entries at its one site: still open, with the fourth refusal's reason](img/session-review-1-lesson.png)

In the practice item, each wrong entry is refused with its reason ("Not
1004. Look at 8 × 9 again."). The fourth refusal at the same site leaves
the item open, with Enter and Next still live.

## Would I be proud of it?

No.

- **What is good.** The refusals read well, and the guide shows the goal
  before the direction, as brainstorm 07 §8 asks.
- **What is not.** An item the published rule says ends at the third
  refusal takes a fourth and more. The rule depends on each item
  remembering to declare its sites, and the items the game runs today do
  not.

## For other tools (not findings here)

- **The item compiler: the published bound is not an upper bound.**
  - `compile_items.ts` publishes `cap.refused_in_lesson` = 2·budget + 1,
    where the budget is the longest method's steps. That is theory/68 §5's
    "at most 2s + 1".
  - The per-site rule counts every site of every method. On one compiled
    item of the first subject (two methods of 83 and 80 steps, 160
    distinct sites, cap 167), my driver was refused 168 times at 84
    reachable sites, and the session was still open.
  - So durations that rely on the cap understate the worst case wherever
    the methods differ. The bound should count every method's sites, or
    the rule's sentence should be restated.
- **The item compiler at HEAD.** `dc6b3482` ("a worked step's direction
  names the move") parses each step's right response as JSON. A cite's
  right response is a card id, not JSON, so `compile_items` now refuses
  the first subject's items ("Unexpected token … is not valid JSON"). The
  same family compiled before that commit.
- **The game's runner** (`game/src/ui/ItemRunner.tsx`), read but not
  reached.
  - After the session ends an item, the widget and Undo are disabled.
  - In a lesson, Done answers "Not quite yet. Have another look." and
    never calls `onDone`. So the corrective walk that theory/68 §5 says
    follows would not start.
  - The game cannot reach this today, by S1.

## For a pass

1. **S1:** the refusal bound holds for every item a lesson or guide runs,
   and a look that is a Yes.
