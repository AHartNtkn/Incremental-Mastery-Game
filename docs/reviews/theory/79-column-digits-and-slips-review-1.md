# Theory review: note 79, where a column digit is committed, and what a mis-drop costs (review 1)

**Verdict: fail as a resolution; the measurements are sound.** The note
is in progress, and most of what it leaves open is already settled by
the sources:
- Q1's main question follows from §7.18 rule 10 (W1).
- Both of §3's open points follow from existing text (W2, W3).
- Q2's bearing on the drag-against-entry choice can be derived now from
  rule 11's order, with no slip rate (W4).

The note should state these as results and keep open only what the
sources leave open. Reviewer: the thread that reviewed notes 77 and 78,
not note 79's author (CLAUDE.md rule 3, workflow-correction.md W8).
Reviewed at `028f9fa`
([note 79](../../theory/79-column-digits-and-slips-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §§1 to 4 against:
  - note 15 §7.15 item 6 (choosing where to apply an operation is a
    separate step);
  - §7.16 (the trace decides what the interface poses);
  - §7.18 rules 7, 8, 10 and 11;
  - the resolution of problem 38 §§4 and 5;
  - the decision of 2026-11-24 (interfaces never perform a step);
  - `content/grade4/TRANSLATE.md` §§1, 2 and 5.
- The cited sources on children's mouse errors, read at their source:
  - Inkpen, Booth & Klawe, UBC TR-96-20, the study the 2001 TOCHI paper
    reports. 68 children aged 9 to 13; source and target boxes of 32 or
    64 px. Errors occurred on about 15% of trials. Girls made
    significantly more drop errors with drag. Point-and-click was about
    60 ms faster, or about 250 ms counting error trials.
  - Donker & Reitsma (2007), abstracts only: Kindergarten 2 and Grade 1
    children.
- The §1 measurements were not re-run. Their method is sound: places
  traced back to `pv.split` components, and `pv.compose`'s inputs.

## What holds

- §1. The traces give a place to almost every column digit. That place
  is computable from stored inputs. The neutral rack drops it.
- §2's reading of rule 8 and of the decision of 2026-11-24.
- Opening this note in answer to note 78's open questions was the right
  procedure.

## Findings

**W1 (Q1's main question is settled by rule 10). Must fix.** Rule 10
requires the layout to:
- reserve empty places for products;
- "carry the same object forward";
- keep given relations "where a method uses them".

In these families the method writes the number into a chart
(`pv.split`), puts digits at places, and reads the answer "off the chart"
(`pv.compose`). So the chart's places are a relation the method uses. A
neutral rack with "an empty, unlabelled place for each product" loses
it. The commit at the place is therefore required by rule 10, not a
candidate. State it as derived. Record that grade 4's current layout
fails rule 10 for every family whose traces use `pv.split` and
`pv.compose`, a finding for the translation review and grade4-tools.

**W2 (open point 1, the place labels, is settled). Must fix.**
- The chart-field that `pv.split` already uses shows a chart with
  places. Its place structure is part of a declared template (rule 6:
  field templates; rule 7(c): a declared origin), not a given or a
  reader.
- Place labels carry no value any step computes, so they are not
  readers under note 43 Q1.
- Rule 10's test ("nothing labelled that the player must infer") is not
  in play: the place of a digit is not inferred by the player (W3).

**W3 (open point 2, whether the place is part of the step, is settled).
Must fix.**
- §7.16 makes the trace decide what the interface poses. §7.15 item 6
  says "choosing where to apply an operation is a separate step".
- The traces have no placement step, and §1 shows the place is a
  function of the step's inputs. So the place is a consequence of the
  step, and the drop target is the one computed cell.
- If a careful teacher holds that placing the digit is work a learner
  can get wrong (misaligned columns are a known error), the remedy is a
  trace-review finding that adds a placement step. Then the cell becomes
  the player's choice, by the same rules. It is not an interface choice.

Neither branch is open for this note.

**W4 (Q2's bearing on the drag-against-entry choice can be derived
now). Must fix.**
- Rule 11 ranks "most types assigned a drag" before evidence. A slip
  rate can therefore change the choice between drag and entry only by
  making a drag infeasible under rule 8, which needs e ≤ 0, that is
  s ≥ 1 − g.
- Inkpen's children aged 9 to 13 erred on about 15% of trials, and not
  all of those were drop errors. That is far from 1 − g for any board or
  tray here.
- So, under the current rules, no sourced slip rate changes which
  template is selected. s changes only the reported e, and the time cost
  of retries in the durations box.
- Say this, and narrow Q2 to those two uses.
- For those uses, Inkpen's population fits: ages 9 to 13, though at
  32/64 px rather than 44 px. Donker & Reitsma's does not:
  Kindergarten 2 and Grade 1.
- Whether rule 11 *should* weigh slips (drag first even when drag errs
  more) is a question about rule 11's order. Note 78 §6 item 3 already
  names that question.

**W5 (the column sum on its own board). Correction.** §3 keeps a column
sum such as 15 on note 78's board, then moves its digits to their places
by `pv.ones` and `pv.tens`. By hand, a child writes 5 and carries 1
without writing 15 anywhere. The trace commits 15 because `add.fact` is
a step, and every step is committed (§7.17 item 4). So whether that is
too heavy is a question for the trace review (is `add.fact`'s result a
written or a mental product here?), not for this note. Say where it goes.

## What a passing version needs

- State W1 to W3 as results, with the layout finding against grade 4.
- Derive W4, and narrow Q2 to reported e and retry time.
- Keep open only:
  - children's slip rates at 44 px, for those two uses (an ask by
    `procedure/ask.py` if Inkpen's full text does not give them);
  - time before practice.
