# Which cards are rivals at an inference site

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

2026-11-26. Claude's research. Procedure only: no subject content. It
settles a question raised by an independent trace review: at an inference
site, do the menu and its rivals include cards whose role is not inference
(constructions, recognitions of the figure, the statement of an identity,
the restating of a fact already held)? How fine must the kind be?

## What the texts already fix

- Note 15 §7.15 item 13: a pick is graded where the card has a rival,
  "another card on the same menu that has a binding at that point and
  concludes a statement of the same kind". The choice gate presents the
  union of the menus at which any caller makes that pick. A correct pick
  among a menu certifies the same pick among any sub-menu (declared
  monotonicity). A gate realized at a smaller menu than a caller presents
  is provisional.
- §7.12 item 3: the menu is the in-palette productions whose output matches
  the goal, with type-correct accessible bindings.
- §7.16 rule 10: decisions are fixed with the trace from the declared
  palette, never from a built interface.
- Note 54 C1: the goal is written with the subject's kind function
  (relation and magnitude types). C3: the menu is computed, and a
  computation that cannot finish is reported as incomplete.

The grain of the kind is therefore already settled by note 54 C1. What
remains is whether a card's role can exclude it.

## Result

**R1. A card's role does not exclude it.** A rival is any card of the
item's declared palette, other than a base gesture, that has a binding on
what is accessible at that point and whose result contains a statement of
the goal's kind. Constructions, recognitions of the figure, identities and
restatements are rivals when they meet that test. A card whose result is
not a statement (a base gesture, a decision whose result is one of its
options) concludes nothing and is never a rival.

**R2. Every palette card is searched or the menu is incomplete.** The
search for bindings covers every card of the palette on every input
signature its production declares. A card the search cannot evaluate
(no run, no listed results, no declared ports) makes the menu
`complete: false` (note 54 C3). It is never left out silently.

**R3. Signatures and conclusions are the production's declarations.** A
production's input ports and the kinds it can conclude are declared with
it, and its runs are held to them. They are never read off the bank's
uses, because the menu is defined over the palette, not over what earlier
traces happened to cite.

*Why.* By R1's test, a card the item's shelf presents is one the learner
can commit at that point and that yields a statement of the kind sought.
Leaving such a card out would certify the pick against a smaller menu than
the item presents, which item 13 makes provisional. Including it never
certifies too much, by declared monotonicity. Item 13 and §7.12 item 3 name
no role, and rule 10 forbids letting the interface's layout (for example a
separate shelf for constructions) decide the menu. So nothing supports a
role filter, and a filter would undercount. The cost of larger choice
gates is a cost of the item's shelf, not a reason to record a smaller one.
R2 is C3 applied to the search itself: an omission the search cannot see
is an incomplete computation. R3 is what makes C3's "in the declared
palette" checkable: a signature learnt from uses excludes every binding no
earlier trace made.

## What this changes

Book I's menu search (`content/euclid-book1/procedure/tools/menus.py`):
every production declares its ports and conclusion kinds, is held to them
at run time, and is searched or reported incomplete. Step ids are scoped
per supposition when the goal is read from later uses.
