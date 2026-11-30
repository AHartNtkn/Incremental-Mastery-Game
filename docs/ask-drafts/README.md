# Research-ask drafts

Drafts kept by `procedure/ask.py` (docs/research-asks.md; note 66 §5). A draft
is not sent: an ask is sent when `python3 procedure/ask.py send <slug>` writes
it into `docs/theory/` and that commit lands. Do not edit a draft by hand; use
`ask.py set`, which checks the step and drops the steps built from it.

A draft that stops at an exit of the construction is saved here with every
step it reached and the step that stopped it, and `ask.py` stages it: commit
it with the note that states the exit. It is removed only by `ask.py send`,
or by a note that withdraws it and says why (note 105 R7). A draft is read
by two readers before it is sent (`ask.py review`, note 105 R8).

Drafts stored before 2026-11-30's rules (note 105) keep their old artefacts;
the new parsers run when a step is set again, from the first step that
changes.
