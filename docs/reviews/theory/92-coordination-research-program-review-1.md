# Theory review 1 of note 92 §4.3 (C4, who may change a tool)

**Reviewer:** Review the pipeline and records tools (independent; at the coordinator's request)
**Reviewed:** note 92 §4.3 at main, against `docs/theory/92-measurements/m1.py`, `m1-findings.csv`, `m4.py` and `m4-waits.json` (m4 rerun at its measurement commit ce0885c7, m1 rerun at HEAD on the full history)
**Governing:** note 92 §§2.1 (I1), 2.4 (M1, M4); docs/research-asks.md A4 (a derivation decides only where it separates the options); workflow-correction.md W1 and note 87 R1 (a finding is a measured defect)
**Verdict:** fail

## What the section concludes

§4.3 compares the status quo (one builder per tool) with open editing on two terms.

- **Time.** The status quo costs measured waiting.
- **Quality.** "the record shows no quality it buys: other threads' changes were no more defective, and no tool file needed a conflict resolved by hand". It supports this with 59 of 61 tool defects introduced by the tool's builder and 1 by another thread, which gives about 0.15 defects per builder change against 0.02 per other thread's change (95% upper bound 0.10).

From these it says the derivation favours open editing, and it puts that to Anthony.

The time term reproduces. `m4.py` gives:

- a median of 2.2 minutes from request to change;
- 245 minutes blocked over 19 requests;
- W37 open for 70.4 hours across the usage-limit stop;
- three requests open about 74 hours on the certify run.

## F1. Three tool files did need a conflict resolved by hand, in the measurement the section cites

`m4.py` run at its own measurement commit ce0885c7 lists 41 merges with a hunk matching neither side. That is the count the section quotes. The same list includes:

- `game/src/core/coin-schedule.ts`: 1
- `game/src/core/coin-schedule.test.ts`: 1
- `game/src/core/coins.test.ts`: 1

All three come from one merge, 0233dae8 (2026-11-26 23:26). Each is a file of the `game` tool (`game/src/core/*` in owners.json). So "and no tool file" is false on the record the section cites. A hand-resolved conflict on a tool file happened while one builder per tool was in force.

The count is small, but the sentence is used as evidence that exclusive building buys nothing on collisions. That evidence does not hold.

## F2. The quality comparison does not measure what it states

**How M1 attributes defects.** For a tool review, m1.py's ATTRIBUTION gives every defect present at the review to "the last commit that changed the artefact before … this review". Tool reviews are requested by a tool's builder right after the builder's own change, so that last commit is the builder's almost by construction.

**Measured with `m1.py --csv` at HEAD on the full history:**

- The 60 attributed tool defects come from only 25 distinct commits.
- 24 of those commits are builders' commits.
- One is another thread's: 715eb9ce, constants on the `game` tool, attributed by game review 9, with 1 defect.

**What the section's rates divide.**

- The "0.02 per other thread's change" divides that 1 defect by 45 other-thread file changes.
- Almost none of those 45 changes could ever receive a defect: a builder's commit came between them and the next review, and the method gives every defect to that later commit.
- A defect another thread introduced and a builder's later commit left in place is counted against the builder.
- The numerator and the denominator are also in different units: defects attributed per reviewed commit, against file changes.

**What the record can support.** On the record, exactly one other-thread change was the reviewed change. One observation, with 1 defect, does not separate the two rates. The upper bound of 0.10 rests on the wrong denominator.

There is also a mix in the 45. 16 of them are constants' changes to `game` files while `game` had no builder (m4 §3, "builder none"). These are not changes against an exclusive builder at all.

**Consequence under A4.** The quality term is not measured, so the options are not separated on it. A4's second exit (decide by derivation) does not apply to that term. The text should say the quality term is unmeasured, rather than that the record shows none, and the derivation then does not "favour" open editing on quality.

**To pass:**

- Measure the quality term on commits that can be attributed. For example:
  - attribute each tool defect to the commit that introduced the faulty lines (the blame of the fixed hunk, which m1 calls out as an approximation it does not make); or
  - restrict both rates to reviewed changes: defects per review whose last preceding change was by the builder, against by another thread.
- Then state the separation, or state that it is not separated and what measurement would separate it.

## Not a finding

- **The time measurements reproduce.** The 74-hour waits are correctly assigned to the tree lock rather than to the builder.
- **The decision is not adopted.** It is put to Anthony with the status quo running, so nothing changes on this derivation.
