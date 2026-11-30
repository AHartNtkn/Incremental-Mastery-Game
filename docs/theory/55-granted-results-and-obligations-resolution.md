# A result the item grants by name is not an obligation

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

2026-11-26. Claude's research. Procedure only: no subject content. It
settles a conflict between note 15 §7.12 item 4 and §7.16 rule 10, raised
by a sampled item that asks for a consequence of a named result.

## The conflict

- §7.12 item 4: a result r is an obligation of an item "iff some
  substitution maps its conclusion to the item's goal and its premises
  into the item's givens", and every citation that reaches an obligation
  is forbidden. The rule speaks of generated items, but a family's
  generated items carry the sampled item's statement, so it binds the
  family.
- §7.16 rule 10: an item is posed under the palette its statement
  declares, with the masks the statement requires.
- Some statements grant a result by name and ask for a consequence of it
  ("having proved this proposition, prove its corollaries", "assuming
  Proposition N, deduce ..."). When the consequence has the same conclusion
  and premises as the granted result, item 4 read alone makes the granted
  result an obligation and forbids the citation the statement grants. The
  item then asks for the proof of the granted result, which is a different
  task and, where the text prints that proof, a reproducing one.

## Result

**G1. A result the statement grants by name is a premise of the statement,
not an obligation.** Item 4's obligations are the results the statement
does not grant. A grant is part of the statement, so every generated item
of the family carries it and the family declares it (the granted results,
with the words that grant them).

**G2. A grant covers what it names and nothing more.** A grant of a
proposition covers its enunciation. A corollary, lemma or scholium printed
with it is a separate statement of the text and is covered only if the
statement names it. What is not granted stays under item 4 and under the
family's mask: when a consequence is asked for and a stronger statement of
the text (a corollary that already contains it) is not granted, the mask
withholds it.

*Why.* Item 4 exists so that an item cannot be answered by citing the very
result it asks for. A granted result is not what the item asks for: the
statement says it is already had. Forbidding it would replace the
requested task with another one, which §7.2 (the bank estimates the target
distribution) does not allow. G2 keeps item 4's purpose for everything the
statement does not grant: the statement fixes what the learner may cite,
and a reading that widened a grant to statements it does not name would
let the item be answered by citation.

## What this changes

§7.12 item 4 points here. A family whose statement grants a result records
it in `families.json` (`granted`, with the words that grant it), and a
family whose requested consequence is contained in an ungranted statement
of the text masks that statement in its palette.
