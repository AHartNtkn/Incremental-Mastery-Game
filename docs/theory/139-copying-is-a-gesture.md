# 139. Copying the worked example copies a gesture

**Status:** resolution (Claude, 2026-12-03), built. Settles what note
131's copy replay replays where an act is a piece dropped on carriers the
player picks. Governs: G4's copy replay (interfaces/src/engine/gates.ts);
point lettering of stored problems
(content/euclid-book1/procedure/tools/relabel.py, instances.py); a
written anchor's other problems (instances.py `anchor`).

**The question.** Note 131 holds the share of posed problems on which the
worked example's answers, copied, pass to MAX_GUESS = 0.05, and G4
measures it by replaying the example's script on each other stored
problem. On Book I, 182 of 240 items failed it, most with every problem
copied. What does a player without the skill carry from the example, and
what must the stored problems be for that copy to fail?

## 1. What the replay copied

A Book I act is a gesture: the player picks a group of visible carriers
(points, fact cards, products) and drops one piece on it (a proposition
card, a tool, an option chip). The compiled script names a stored step by
its key, and a stored step's move carries that step's inputs with it
(compile.ts, a `one` pick "names a stored step by where the piece is
dropped"). Replayed on another problem, the key resolves to that
problem's own step, so the replay handed the copier the right carriers
and copied only the piece. That is not what a copier has: the example
shows which carriers were picked, never which stored step they served.

**Rule 1.** The copy is the example's gesture: the same piece dropped on
the same carriers, where "the same" is what a player sees without the
skill. A given carrier is the same when it has the same id (a point by its
letter, a fact card by its place among the givens); a product is the same
when it was made by the same move of the copy (the third thing made, made
again by the copy's third move). On another problem the stored step's
move is committed only where its own inputs are those carriers; otherwise
the act on those carriers is committed and judged by its production, as
every act is (decision 2026-12-01 "Items are playgrounds"). Grade 4's
moves are unchanged by this: their stored steps sit on the same chart
cells on every problem, so the copy commits them as before.

## 2. What makes the copy fail

With Rule 1, a copy passes another problem exactly where the example's
pieces, dropped on carriers of the same names in the same order, make a
valid derivation of its goal. Two properties of the stored problems made
that happen everywhere:

- **One lettering.** A pool problem is lettered as the solver lettered the
  family's sampled problem, so every stored problem of a family names its
  points alike and the same letters play the same parts. A copier who
  drops the cards on the letters the example used passes; a player
  holding the skill reads the parts from the figure. So every stored
  problem other than the sampled one is posed with its points renamed
  (`tools/relabel.py`): a renaming that keeps the letters' order (so a
  name written in sorted letters stays sorted) and never uses the two
  letters the subject reserves for other meanings, chosen per problem from
  a seeded stream, applied to its givens, worked solutions, parameters and
  its family's statement and goal, and the renamed problem replayed by the
  bank's checks and the family's checker before it is stored. A figure that
  names nearly every letter has no other order-keeping lettering and is
  posed as lettered. A renamed problem is the same problem as a figure,
  but not to a copy, which is the only thing this changes; each stored
  problem is still its own for recall (note 129), as before.
- **One problem.** A written anchor (one step posed alone) took as its
  other problems only occurrences of its step that posed the anchor's own
  goal on givens of the same names, because the item's prompt was the
  family's goal. Few occurrences do, so 90 anchors had no problem but
  their own: every scored attempt was the worked example again, which no
  bound on copying or recall can pass. The prompt is now per problem
  (`posed`, phrased by the kit), so an anchor's other problems are every
  occurrence of its step in the stored worked solutions, each posing its
  own result (a decision, what it decides on that figure), chosen farthest
  first as before.

Rule 1 alone, without the renaming, would leave the lettering failure;
the renaming alone, without Rule 1, changes nothing, since the old replay
never looked at the letters. Note 135's constant steps are untouched: a
step whose result is the same at every stored occurrence is still the
unit when copied.

## 3. When the copied gesture is the unit

Note 135 §2 exempts a step whose result is the same on every problem the
domain poses: retrieving it unaided is executing the step. The argument
is about what the player commits, and on grade 4 that is the result. A
Book I cite commits a card and the carriers it is dropped on, and the
production writes the result. So the same argument applies to the
commit: where a step is posed alone (one scored move), its piece is the
card naming the step itself, and the copied gesture passes every stored
problem the item poses, the commit is the same wherever the step is posed
alone (P §7.15 item 10 poses exactly its premises, so the carriers are the
ones shown, in the order every problem shows them). Retrieving that commit
is holding the unit; G4 counts neither the copy nor the answer sheet of
note 136 for it, nor fails its recognition for having one answer. Where
the copy fails any stored problem (a role read from the figure, a
renamed point), the commit varies and the item stays held to the bound.

The recognition test compares, for the same reason, the commit and not
the response alone: the card and the carriers it is dropped on (a given
by its id, a product by the step that made it), `rightSteps[].on` in
compile.ts.

## 4. A defect found on the way

An item posed as a group is copied from its bank problem posed alone
(`Item.one(0)`, index_source.ts). That item was compiled under the bank
problem's id, which is also the group's, so the one catalog dispatched
its moves to the group's catalog, every copy threw, and the old replay
counted the throw as "not copied": G4's copy test passed every grouped
item without testing it. The single problem now has a catalog key of its
own.
