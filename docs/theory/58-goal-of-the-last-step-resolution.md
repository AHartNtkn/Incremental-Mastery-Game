# The goal of the last step at an inference site

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

2026-11-26. Claude's research. Procedure only: no subject content. It
settles a question raised by an independent trace review: the goal of a
step, against which its rivals are counted (note 54 C1, note 57 R1), is
read from the steps that use its result. The last step's result is used by
no later step. What is its goal?

## What the texts already fix

- Note 54 C1: the goal is "the kind of statement the step concludes",
  written with the subject's kind function.
- Note 57 R1: a rival is a palette card with a binding at that point
  whose result contains a statement of the goal's kind.
- Note 15 §7.15 item 13: a pick is graded where the card has a rival
  that "concludes a statement of the same kind". A gate realized at a
  smaller menu than a caller presents is provisional.
- The menu search already reads a step's goal from what its later uses
  read: the components of its result that later steps take as inputs.
  A component no step reads is not part of the goal.
- Every bank problem's last result is read by its family's check (✓),
  which accepts the trace when the result states the family's declared
  goal. The ✓ is the only reader of the last result.

## Two readings, and why C1 alone does not choose

1. The goal is every kind the result has.
2. The goal is the kinds of what the result's reader reads.

For an inner step the search uses reading 2. For the last step, C1's
words ("the kind of statement the step concludes") fit both, because a
result can conclude several statements, of which the ✓ reads some.

## Result

**L1. A step's goal is the kinds its readers read, and the last step's
reader is the item's check.** The goal of the last step of a trace (in
the trace's outer scope) is the set of kinds of the facts of its result
that the family's ✓ reads: the facts it matches to the declared goal
statements (for a goal of equivalent alternatives, the facts of the
alternative it accepts). When the ✓ is a predicate that reads the result
as a whole, every fact of the result is read.

**L2. One rule for every step.** The same rule then holds at every step:
what a step is picked for is what is read from it next, whether by a later
step or by the check.

*Why.* A pick is graded against the cards that could serve the same
purpose at that point (§7.15 item 13). The purpose of the last step is to
state what the item asks; the ✓ is how the item says so. Facts the result
also states but nobody reads are not why the card is picked. With reading
1, a card that states what the item asks, but not the extra facts, is left
off the menu. The pick is then certified against a smaller menu than the
learner has, which item 13 makes provisional and note 57's argument
forbids (leaving out a rival undercounts; including one never certifies
too much, by declared monotonicity). Reading 2 is also the rule already
applied to every inner step, so it is the consistent reading of C1. The
cost is larger final menus, which is a cost of the item, not a reason to
record a smaller one.

## What this changes

Book I's menu search (`content/euclid-book1/procedure/tools/menus.py`)
takes the goal of the last step from the facts the family's ✓ reads
(`productions.read_by_check`), and stored menus are regenerated.
