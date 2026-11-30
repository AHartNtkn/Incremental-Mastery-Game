# 91. Commits where every response is right: route choices, not required contexts

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

**Status:** rule (decision 2026-11-30 "Note 91 adopted: a commit where every legal response is a correct act that continues a route is free, not a required commit"; theory review 3 passed, docs/reviews/theory/91-free-commits-review-3.md). Research by Claude, 2026-11-29, thread "Build teaching interfaces for each skill"; amended after theory reviews 1 (F1-F3) and 2 (R2-1). Governs: note 15 §7.18 rules 8-9 ("required commit context"); the resolution of problem 38 §3; note 72 §5 second open item; the translate stage's selection over e.

**The question.** The resolution of problem 38 §3 says which commits are
required, and what follows when one cannot discriminate:

- "Test the local correct/incorrect bit for every required commit,
  including base and medium operations, whether or not it separately
  affects the grade. Discard candidates with e ≤ 0 at any such site …"
- "No rule can promise positive evidence for a step with just one allowed,
  always accepted response under both laws."
- Its opening: "A problem for which this construction fails has a
  reportable obstruction."

So every commit on a route is required, and a commit where every response
is accepted makes the family's feasible set empty: the family is reported
and not built. §7.18 rules 8–9 carry that text. This note asks whether
that should hold at a commit where every legal response is a correct act
of the item, and argues from results that it should not. It therefore
changes the resolution's text; it does not read a silent one.

The case that arises: a decision between methods where every option
enters a stored method of the problem (note 69 §4 rule 2), with one legal
binding of its inputs. Measured on the first subject's types record (tool
review 3, R3-1; theory review 1): the method decision has e ≤ 0 at 18 of
its 19 commits, in 8 problems of 8 families, each with one legal binding.
The 19th, with 3 options and 1 right, is the decision's written anchor.
Note 72 §5 left the same question open: whether a plan decision whose
options all apply is a unit a gate must certify, since "a pick recognises
nothing that varies".

**Inputs.** Resolution of problem 38: opening, §3, §5 ("Use value 1 for an
empty set of required sites and require observed work for any mastery
claim"); note 15 §7.15 item 5; §7.18 rules 7–10; note 39 (the sampled
target); note 69 §4 rules 1, 2, 4 and §5; note 72 §5; note 77 and its
decision (2026-11-26, a computed decision with a constant responder is
not an anchor); CLAUDE.md binding rule 8.

## 1. What the evidence measure says at such a commit

e_h = P_able(success | h) − P_blind(success | h). If every legal response
at h is a correct act, then P_blind = 1 = P_able, so e_h = 0 for every
template, every layout and every response law. The defect is in the step,
not in any template: rule 8 chooses between templates by how well each
separates able from blind, and at h they all tie at 0.

## 2. Which commits this covers: the item's verdict (theory review 1, F1)

Freeness is a property of the item as compiled, not of the production's
check. A commit h is **free** when, at every θ in the certified Θ:

- every legal response the step admits is a correct act by the item's own
  verdict (note 69 §4 rule 2: it equals an enabled step of an alive
  method), and
- the route goes on from every such response (some stored method
  continues from its product).

A production that accepts every place does not make a commit free. Where
later steps read a point's place, the stored route goes on only from the
trace's point, so the other places are not correct acts of the item (note
69 §5's trace restriction). Such a commit is required, and rule 9's
coverage holds there: the template must offer a place that makes the step.
The first subject's one such commit (a point taken anywhere) is
therefore not free, and it is not assessable either. Its production
accepts every place, but only the trace's place continues a stored route.
An item that accepted only that place would disagree with the production
(§7.18 rule 7(b); resolution of problem 38 §3 test 2), and it would credit
an able responder with knowing an arbitrary place. So it is an
obstruction under note 69 §5 until the production evaluator exists and
the item can follow a route from any place. The types record marks it
ineligible with that reason (theory review 2, R2-1).

## 3. Refusing or exempting: the results

Under the resolution's text the 8 families are refused. Measured:

- **What refusing loses.** The 8 families carry 7.5 of the 25.0 units of
  sampled in-scope weight (30%), and 8 of 34 families (note 39 estimates
  the target from that weight). Every other step of those families, each
  assessed with its own e > 0, goes with them.
- **What exempting loses.** Nothing assessed. By §1 no template could ever
  grade h, so no evidence is given up: the families' other commits keep
  rule 8's e > 0 test unchanged.
- **What the resolution's sentence was for.** "No rule can promise
  positive evidence for a step with just one allowed, always accepted
  response" warns that such a step cannot be assessed. It does not show
  that a step which grades nothing must be assessed. The resolution's own
  §5 contemplates items with no required sites ("Use value 1 for an empty
  set of required sites"), so an item whose required set omits a commit
  is within its design, as long as mastery claims rest on observed work.

Refusing removes 30% of the sampled target to protect an assessment that
does not exist. Exempting removes nothing that was measured. The results
decide for exempting.

## 4. What the pick grades there (theory review 1, F3)

§7.15 item 5: a correct pick grades recognising that the selected option
applies within the menu. When every option applies at every θ of Θ, that
recognition is constant, so the pick grades nothing. Note 77 removed, for
the same reason, decision anchors that a constant responder passes
(problem 38 C4). The resolution asks for "observed work for any mastery
claim"; a commit that every response passes observes none. So the
occurrence at h is not an observation of the step's unit.

## 5. Rule

1. A free commit (§2) is not a required commit of the resolution of
   problem 38 §3 or of §7.18 rules 8 and 9. The selection takes e over the
   type's other commits, and records every free commit (each site, and
   their count) beside it.
2. The free commit keeps its template's display and gesture, so the player
   commits the route (binding rule 8). Nothing is shown that rule 7(c)
   forbids. It is unscored: no success or failure is recorded for the
   unit at h, and it is never a gate's assessed act.
3. An occurrence at a free commit is not an observation of the step's
   unit (§4). A type whose every commit is free has no assessed occurrence;
   a type with some required commits is assessed at those.
4. A commit with more than one legal binding of its inputs, an option that
   is not alive somewhere in Θ, or a response from which no stored method
   goes on, is required, and rules 8 and 9 apply unchanged.
5. Freeness is certified over Θ by the record stage, not only at the
   bank's instance.

**Pointers (written 2026-11-30):** a banner at the
resolution of problem 38 §3 (its "every required commit" sentence and its
"No rule can promise" sentence) and an applied-by line under note 15
§7.18 rule 8, each pointing here; and the line in note 72 §5 marked
answered.

## 6. What this leaves open

- **The method decision's unit.** On the first subject's bank its only
  required commit is its written anchor. Under rule 3 the unit is
  observed in no sampled problem, only in that anchor. Note 72 §5's first
  item (whether a stated method is a problem the target distribution
  contains) then decides whether the unit should exist at all.
- Whether the split (`construct.split`, procedure-p's tool) should drop
  the unit label at free commits. Carrying rule 3 into the split is that
  tool's change, reported to its builder, not made here.
- Whether a free decision whose options lead to the same next commits
  should be shown at all: a display question for the item compiler under
  rule 7(c).
