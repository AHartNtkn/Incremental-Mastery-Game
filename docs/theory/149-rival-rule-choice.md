# 149. A choice between rival rules is tested both ways

**Status:** resolution (Claude, 2026-12-07), carried into P §7.15 item 13 and built in Book I's `tools/definitions_hook.py`. Limits P §7.15 item 13 and [note 54](54-choices-at-inference-sites.md) C2 the way [note 77](77-two-way-decisions-are-one-unit.md) rule 3 limits them for computed decisions. Governs: the problems a pick unit's set must contain, and what its definition in skills.json says (`procedure/definitions.py`, a subject's `tools/definitions_hook.py`).

**The question.** At an inference site the player commits one card from a menu of rival rules,
each with a binding that concludes a statement of the goal's kind (note 54 C1). The choice is the
unit `pick:<goal>:<rule>`, keyed by the option picked (§7.15 item 13, note 54 C2), with the rule
itself as its predecessor. Every problem of the unit `pick:G:X` is a site where X is the right
card. An independent review of the Book I bag (2026-12-07) found that a player who always commits X
passes every such problem. Is the unit tested, and what must its problems hold?

## 1. The constant responder

Note 77 §2 showed, for a decision keyed by the option picked, that the responder F who ignores
the feature and answers that option passes every problem of the node, "vacuous by construction".
The same holds here. Every problem of `pick:G:X` has X as its right card, so F = "commit X" never
fails on it. The binding F still has to find is X's own skill, which F holds, since X is the unit's
predecessor and is mastered first. So the unit's votes are passed by every player who holds X,
whether or not they can tell when X is the card. Note 136 §2 counts a fixed answer sheet among the
skill-free strategies that the bound g must cover, and the locked "It must take the skill to pass"
says the same. On Book I, 179 of the 395 nodes were such units when this was written (178 of 341 once the where-to-apply units are keyed by the operation, note 151 §4).

Note 77 kept item 13's key for picks among rival productions. Its reasons are the following: each
card has its own applicability condition, adding cards must not multiply nodes, and a correct pick
among a menu certifies the same pick among any sub-menu. These reasons are about the *key*, and they
still hold. What they do not settle is what the key's problems contain, and that is where F wins.

## 2. Rule

**R1. The unit is keyed by card, and by which of the card's conclusions is needed.** What the
player learns is when card X is the one that gives the statement the goal needs: one applicability
condition per card. That is item 13's key, and it does not multiply with the menu. Two picks of X
are one skill exactly when one rule makes both (note 151 §4), and the rule sees the needed
statement as its argument. So the goal enters the key only where it selects among X's own
conclusions. One application of I.4 concludes a side, two angles and a triangle, and a player can
know one of these and not another (P §7.15 item 14), so the kind the step uses is part of the
key, and a step using several of them carries one key per kind: the step that needs I.4's side and
its angles is made by the two rules together and adds no third. Conclusions of one kind (the whole
greater than each of its parts, a construction's two equal sides) are one statement for this
purpose, and so is a construction: its facts are one specification of the figure it makes,
whichever of them a later step reads. A card whose application
concludes one statement concludes it whatever the magnitudes: putting
equals for equals in an equation of squares and in one of angles is the same condition, and so is
splitting a triangle or a quadrilateral by a cut. Its goal is `any`, and the key is `pick:any:X`.
Keyed by the statement's kind instead, the common notions held 84 of Book I's 178 pick keys (ax.subst
alone had 17, one for each mixture of magnitudes it was cited for). Those keys grew with the sample
and kept splitting one condition.

**R2. Its problems show both outcomes.** The set of `pick:G:X` holds sites of two kinds:

- *Applies*: X, on some binding, concludes the statement needed. The player commits X with that
  binding.
- *Does not apply*: X has a binding that concludes a statement of kind G, but none of its bindings
  concludes the statement needed. The player commits that X is not the card.

The negative is a judgment that the interface asks for as an explicit commit, so it is graded (P
§7.15 item 5: "A negative judgment is a unit only where the interface asks for it as an explicit
commit"). It needs no other card. A player without the skill is then held by the posing of a finite
outcome over a group (note 137 §2). With k sites, n of them positive, the rate is n!(k−n)!/k!, which
is 1/20 at k = 6 and n = 3, within MAX_GUESS = 0.05.

**R3. Nothing else changes.** The edges stay the same: X → `pick:G:X`, because on the positive
sites the commit executes X, and the negative judgment reads X's premises. In a larger problem a
pick still grades only the selected card (§7.15 item 5). The rejected cards are rejected by
complement there, and each card's own unit tests its negatives.

**The negative commit.** A negative site's stored step applies Book I's production `pick.not`:
its inputs are every value accessible at the site, its result `{"not": X, "needed": S}`, and it holds
exactly when X has a binding concluding a statement of S's kind and none concluding S, by the menus'
exhaustive binding search (note 54 C1–C3; a search that runs out of budget certifies nothing). Its
pick names the card (`pick.card = X`), so `construct.step_types` keys it as `pick:G:X`.

## 3. What crosses to the problem side

The definition of `pick:G:X` (skills.json `steps`) states the two outcomes and what makes a site
negative, in the terms of R2. It carries no site of a sampled problem: the anchor's figure stays on
the skill side (procedure/tasks.md §3). Book I writes this through `tools/definitions_hook.py`.

## 4. Why not a key by the menu

Keying the choice by its goal and its menu, as note 77 does for a computed decision, would show
every outcome. On Book I, though, the 100 sampled traces have 585 distinct (goal, menu) pairs at
their pick sites, with menus of 2 to 32 cards. The menu is the state's accident, not a fact about
the skill, and item 13's reason against it stands. A key by pairs of rivals makes a learner who
knows each card's condition learn each pair again, which (H) says transfers through the cards. R2
tests each card's condition directly.
