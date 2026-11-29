# Theory review: note 91, commits where every response is right (review 1)

**Verdict: fail, on three findings.**

- The decision half of the rule is sound in substance.
- The gesture half is wrong as stated (F1).
- The note presents as a gap-filling reading what is a change to the
  resolution of problem 38's text (F2).
- One step of its derivation does not follow from the text it cites (F3).

**Reviewer:** "Review the item, gates and graph tools", reviewer of
`book1-translate`, whose review 3 (R3-1) measured the gap this note
answers. This thread did not write note 91.

**Reviewed:** [note 91](../../theory/91-free-commits-carry-no-evidence-resolution.md)
at `78714a34`.

**Checked against:**
- note 15 §7.15 item 5 and §7.18 rules 2 and 7–10;
- the [resolution of problem 38](../../theory/38-hands-on-task-resolution.md)
  §3 (evidence (a), existence (b)) and its opening;
- problem 38's criteria C1–C5;
- note 69 §4;
- note 72 §5;
- decision 2026-11-26 on note 77.

The measurements use the types stage's own functions (`contexts`,
`counts`, `places`) on the first subject's bank at `78714a34`. Under rule
10 they are given as counts only.

## What holds

- **§1's arithmetic.** If every legal response at h is correct, then
  P_blind = P_able = 1, and e_h = 0 under every template and every law.
  No instrument can change that.
- **The decision case.** A decision with one legal binding of its inputs,
  whose every option is an alive method at every θ, has a constant
  correct/incorrect bit. Each option enters a stored method, so the route
  goes on from every response (note 69 §4 rule 2). On the bank:
  - 18 of the 19 method-decision commits are like this, and they all have
    `bindings` = 1.
  - The one that is not is the decision's written anchor. It has 3
    options and 1 right.
- **Rule 2** keeps the commit with the player (binding rule 8) and shows
  nothing that rule 7(c) forbids.
- **Rule 4.** A second legal binding, or an option that is not alive
  somewhere, makes the commit required again. That is the right boundary:
  the binding or the option is then graded.
- **Rule 5.** Freeness is certified over Θ, not at the sampled instance.
- **It agrees with note 77.** Note 77 removed decision anchors that a
  constant responder passes (problem 38 C4). Rule 3 keeps such commits
  from being a unit's assessed occurrence, which is the same aim.

## Findings

**F1. A gesture is not free because its production accepts every place.
The rule must ask that every response is a correct act under note 69 §4
rule 2 and continues an admitted route. Rule 9's coverage must still
hold.**

- §4 defines a free gesture as one where "every reachable place makes the
  step". Measured at the one free-point commit of the bank:
  - The template offers 15 places, and the production accepts all 15
    (a = m).
  - All 15 lie on drawn objects. The trace's point lies on none of them:
    it is 164 px from the nearest offered place.
  - Two later steps of the trace read that point.
- Note 69 §4 rule 2 makes an act correct when it equals an enabled step
  of an alive method. The stored route goes on only from the trace's
  point. The kit's `product` gives the step's result only for the listed
  `right` response.
- So the other 14 places are not correct acts in the item as compiled.
  Neither is the right one, because it is not the trace's point. Nothing
  makes a route from them until a production evaluator exists (note 69
  §5).
- By rule 1, a free commit is not a required context of rule 9. So
  declaring this commit free would also waive the coverage test, which
  this commit fails: no offered place is the required output. The
  exemption would hide a template defect behind a property of the step.
- **For a pass:**
  - Define freeness by the item's own verdict: every legal response is an
    act of an alive method, and the route goes on from it.
  - Keep rule 9's coverage for free commits.
  - Under that definition the decision case holds. The free point is not
    free until the template reaches the trace's point and the route can
    go on from other places.

**F2. The resolution of 38 already says which commits are required. The
note changes that text, so it must settle the conflict from results and
point the earlier text at the resolution (CLAUDE.md, "How to settle an
open question", step 2).**

- The note's question says rules 8 and 9 do not say "which contexts are
  required". The resolution's §3 does:
  - "Test the local correct/incorrect bit for every required commit,
    including base and medium operations, whether or not it separately
    affects the grade."
  - Its last sentence there: "No rule can promise positive evidence for a
    step with just one allowed, always accepted response under both
    laws."
  - Its opening: "A problem for which this construction fails has a
    reportable obstruction."
- So under the resolution, a commit on the route is a required commit
  whether or not it is graded. A step whose response is always accepted
  makes the feasible set empty, and that is reported as an obstruction.
- Rule 1 moves such commits out of "required". That may be right:
  - the resolution's own §5 contemplates items with no required sites
    ("Use value 1 for an empty set of required sites");
  - refusing 8 of the bank's families for a step that grades nothing
    loses sampled target mass for no evidence (note 39).

  But that is an argument the note has to make against the resolution's
  text. It is not a reading of a silent text. This is the kind of
  reinterpretation the review was asked to watch for.
- **For a pass:**
  - quote the three sentences;
  - give the results that decide between refusing and exempting, for
    example the sampled mass the 8 families carry against what the
    exemption gives up (no assessed act is lost, by §1);
  - say where the resolution's §3 and §7.18 rules 8–9 get a pointer to
    the new rule.

**F3. §2 derives rule 3 from §7.15 item 5's last sentence, which does not
say that.**

- §7.15 item 5: "A unit that no gate's route calls is not a DAG node." A
  gate's route that passes through a free decision does call it in
  execution. The sentence is about units that no route calls. It says
  nothing about occurrences where a pick grades nothing.
- Rule 3's conclusion is supported elsewhere:
  - item 5's first part (a pick grades recognising that the option
    applies, and here that is constant);
  - note 77's removal of constant-responder anchors;
  - the resolution's "require observed work for any mastery claim".

  The note should ground rule 3 there.
- It should also state the consequence it implies. On this bank the
  method decision's only non-free commit is its written anchor. Under
  rule 3 its unit is assessed in no sampled problem, only in a written
  anchor. Note 72 §5's first open item (whether a stated method is in the
  target distribution) then decides whether that unit should exist at
  all. That residual belongs in §5.

## For a pass

1. F1: freeness defined by the item's verdict and the route's
   continuation, and coverage kept.
2. F2: the conflict with the resolution's §3 settled from results, with
   the pointers named.
3. F3: rule 3 grounded in what supports it, and the written-anchor
   consequence stated as a residual.
