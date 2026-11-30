# Supposing a position in an indirect proof

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

> A positional fact is also an input where the item states it as a given (note 61 F2); see the decision "Book I: trace review 8 applied".

2026-11-26. Claude's research. Procedure only: no subject content. It
extends [note 51](51-indirect-proofs-in-traces-resolution.md), which says
how a worked solution that argues by contradiction is stored and checked.

## The question

Note 51 N1 asks every supposition to carry a figure: named points at which
the supposed fact and every recognition used inside the scope hold. That
works when the supposed fact is about magnitudes (one length greater than
another): the figure is drawn with that length longer, and the argument's
recognitions read it. It fails when the supposed fact is itself about
positions (three points in one straight line, a point between two others)
and contradicts the positions of the rest of the figure. No figure
realizes it, yet the argument needs it as the premise of a recognition.
The texts draw such figures deliberately false. How is that step stored
and checked, without letting a trace assume positions the figure does not
show?

## Result

**P1. A position may be stated as a fact.** A subject may declare kinds of
positional fact (for points in one straight line, a point between two
others). They are facts like any other: they can be supposed, and their
negation can be a result.

**P2. Inside a scope, the supposed position stands for the figure.** A
recognition whose positional premise is exactly the supposed fact takes
that fact as an input (`arg:0`) instead of reading the premise off the
scope's figure. Every other positional premise of every recognition in the
scope is still read off the scope's figure, which must realize it (N1
unchanged for them).

**P3. Nowhere else.** A positional fact is never an input in place of
reading the figure outside that role: not as a given, not carried into a
scope as `arg:k` for k ≥ 1, not as an earlier step's result. Positions
outside a supposition are always read.

**P4. The check.** `procedure/check.py` fails a step that takes a value of
a declared positional kind (`POSITIONAL_FACTS` in the subject's
productions) from any input other than `arg:0` of a scope. The production
that accepts it checks that the stated position is the one its
recognition needs.

*Why.* N1 asks for a figure because recognitions are about positions and
the argument's recognitions are about the figure as supposed. When the
supposition is a magnitude, a figure can show it. When it is a position
that the rest of the figure excludes, no figure can, and the text's own
proof takes the supposed position as a premise and nothing more. Making it
the explicit input `arg:0` keeps that dependence visible, exactly as N1
does for supposed magnitudes, and is the only input the contradiction
depends on that the figure does not show. P3 confines the exception to
the one place where the premise is false by design: anywhere else a
stated position would let a trace assume what the figure does not show,
which §7.16 rule 2 forbids. Requiring every other recognition to be
realized keeps the rest of the argument checkable on coordinates, so the
exception adds one premise and no unchecked inference.

## What this changes

`procedure/check.py` (P4) and its test; `procedure/README.md` under
`kind: "suppose"`. The subject declares its positional kinds beside its
productions.
