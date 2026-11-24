# Mastery engine: what is published, and how we avoid rolling our own

> **Historical (2026-11-24).** The process proposed here (copy Math Academy,
> fill gaps from published components) was overtaken by deriving the engine
> from a formal model: [`theory/`](theory/). The derived scheduler beat a
> reconstruction of Math Academy's published rules in every simulated
> condition. Kept for the record of what Math Academy publishes.

Research note, 2026-11-23. Context: Anthony's past attempts at a mastery engine
"half worked" because the implementation was stitched together from papers
plus improvised glue, and because design questions about the algorithm were
put to him. Neither should happen here (see principle 12).

## What the reference actually publishes

Primary source: Justin Skycak, *Individualized Spaced Repetition in
Hierarchical Knowledge Structures* (Math Academy's "Fractional Implicit
Repetition", later retitled HSRS):
<https://www.justinmath.com/individualized-spaced-repetition-in-hierarchical-knowledge-structures>.
Book-length context: *The Math Academy Way*,
<https://www.justinmath.com/files/the-math-academy-way.pdf>.

The article says outright: "While the specific implementation is proprietary,
I can talk about the high-level ideas here." The FSRS maintainers reached the
same conclusion ("we only know the outline instead of the implementation
details"):
<https://github.com/orgs/open-spaced-repetition/discussions/28>. We found no
open implementation of it. (The closest open project, Mathua, MIT licensed,
does per-concept SM-2 plus prerequisite gating. That is the Anki-style
per-card approach, not hierarchical credit: <https://github.com/chuma-beep/mathua>.)
The follow-up post "Precision Spaced Repetition…" currently only redirects
and adds nothing.

### Stated (implement exactly as written)

- **Two graphs.** The prerequisite graph is "forwards" (what can be learned
  next). The encompassing graph is "backwards" (where repetition credit flows).
  Don't use the prerequisite graph for credit; that gives wrong credit.
- **Encompassing weights** are in [0, 1], hand-set by a domain expert. A
  weight means roughly "the fraction of the simpler topic practised by the
  advanced one". 1 means full encompassing. Weights are only set for
  nontrivial pairs that are close in the graph and not inferable by flow; all
  others are 0.
- **Direction.** A pass sends credit *down* to encompassed topics, any number
  of layers deep. Credit travels unhindered along a trunk of full
  encompassings and fades along partial ones. A failure sends a penalty *up*
  to topics that encompass the failed one.
- **State per student-topic.** Repetition count, memory, and learning speed.
  The update has this published shape:
  - `repNum ← max(0, repNum + speed · decay^failed · rawDelta)`
  - `memory ← max(0, memory + rawDelta) · 0.5^(days / interval)`
  - `rawDelta` is positive on a pass and negative on a fail, bigger for better
    passes or worse fails, and discounted when the review is early.
  - `decay` starts at 1 and grows as a review gets more overdue.
- **Speed.** Speed is (student ability) / (topic difficulty), estimated from
  performance. A review at speed 2 counts as 2 repetitions. If speed < 1 on a
  topic, discard implicit credit to it and require explicit reviews.
- **Due reviews never wait** to be knocked out implicitly; a due topic gets an
  explicit review.
- **Plateau remediation.** Failing a lesson twice in a row with no progress on
  the second attempt triggers remedial work on the prerequisites the student
  got stuck on.
- **Sizes.** Lessons are about 10 questions. Reviews are 3 to 5 questions.
- **Task selection ("repetition compression").** Prefer tasks whose implicit
  credit knocks out other due reviews. When nothing is due, choose tasks that
  fend off future reviews, and climb the graph evenly.

### Not published (an implementer must supply these)

1. How `interval` is computed: its initial value and growth per repetition.
2. The "sufficiently low memory" due threshold.
3. How review results map to `rawDelta`, including mixed results across 3 to 5
   questions.
4. The early-review discount function.
5. The overdue `decay` function.
6. The speed formula and how it's estimated.
7. How credit fades along partial paths and combines across multiple paths
   or parents.
8. Whether penalties attenuate per layer.
9. The task-selection / compression algorithm.
10. The diagnostic and return-from-break procedure.
11. The actual encompassing graph and weights for any course. These are
    content, authored by experts.

## Consequence

"Be completely unoriginal" can be met for the structure but **not** for the
functions above, from public material alone. Pretending otherwise is how the
duct tape happened last time. So we name the gap and close it in an order
that minimizes invention.

## Proposed process

1. **Ask the source.** The cleanest fix is to get the missing pieces from the
   people who built it, by asking Skycak / Math Academy whether they'd share
   details or license the engine. This is Anthony's call, since it's outreach.
2. **Implement the stated structure exactly**, with each rule citing the
   sentence above that it comes from, and conformance tests built from the
   article's own examples (credit down, penalty up, speed scaling, speed < 1
   blocking implicit credit, due reviews forced explicit).
3. **Fill each gap from an established, published component, never
   improvised glue.** The per-topic memory numbers (items 1 to 5) are what
   standard schedulers like FSRS exist to answer. Before adopting one, check
   that it slots into the published update shape without adapters. If it
   needs translation layers to fit, that *is* the duct tape, so stop and flag
   it.
4. **Anything still open after 1 to 3** is picked as the simplest choice
   consistent with the published semantics, exposed as a named parameter,
   and listed below as provisional. Nothing is silent.
5. **Anthony is never asked to adjudicate the algorithm.** Open items go to
   sources, not to him. If a question about the algorithm would have to go to
   him, the process has failed and the note above gets fixed.

## Provisional choices

_None yet._

## See also

[`theory/01-formulation.md`](theory/01-formulation.md) (2026-11-23): a
component-level model in which the published FIRe rules are derived, and the
theorems needed to derive the unpublished functions.
