# Theory review 2 of note 94 (how a fix is made, when to construct)

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 94 at 4e9c0119 (review 1 applied in abc3d70d; M8's result and §2's reading of it); `n94-c9.py`; `m8.py` and `m8-kinds.csv`
**Declared question:** as review 1, plus whether §2's reading of M8 follows: the N*_k table, and the remaining-work counts it compares against
**Verdict:** fail

## Review 1's findings

| Finding | Status | What changed |
|---|---|---|
| F1 | Fixed | F3 is compared on time and accepted defects at the measured point, and the false claim is withdrawn with my counter-example. |
| F2 | Fixed | `run` takes `lamd` and the command line takes λ_d. |
| F3 | Fixed | The break-even clause is dropped. A kind whose E[F_k] interval straddles the cut goes to an ask. |
| F4 | Fixed | c_k = (r_k + f_k)/(1 − ι), the geometric sum of the follow-on fixes, with equal apportioning of a round's review time and a window's fix time. |

**Not yet applied.** Review 1 suggested that M7 use the whole fix window. The thread reports that it does, but M7's second bullet still says "the fix commit's diff" (line 86). It should say the window's diff.

## The N*_k arithmetic reproduces

I recomputed the N*_k column from its inputs, and every value matches:

- unreproducible: 12/(26·0.40) = 1.15
- count: 12/(3.3·0.73) = 5.0
- unconstructed: 54/(5.7·1.40) = 6.8
- domain-range: 5718/(25·15) = 15.2

`m8.py` prints the rates and C_k as quoted.

## G1. The two "decided" builds do not follow the note's own application rule

The application builds only where C_k ≤ c_k·E[F_k] "holds at both ends of E[F_k]'s interval", and M8's protocol asks for "the per-artefact rate's 95% interval". Neither the note nor `m8.py` gives the intervals, and the decisions are read from the point rates. Exact Poisson 95% intervals on the counts behind the rates give:

| Kind | Occurrences / series | Rate interval | N*_k interval | Compared against |
|---|---|---|---|---|
| unreproducible | 2 / 5 content | 0.048–1.45 | 0.32–9.5 | about 8 remaining content stages |
| count | 11 / 15 theory | 0.37–1.31 | 2.8–9.9 | not stated (see below) |

- **unreproducible** straddles the cut. N*_k runs up to 9.5 against the note's own count of about 8 remaining content artefacts. By the application, it is an ask, not "Decided: build".
- **count** is compared against "about 3 notes a day … under two days". That is a pace, not a count of theory artefacts still to produce. M8's protocol takes the remaining work from the remaining stages in `pipeline.py status`, and theory notes are not stages. With no remaining-work count from a source, E[F_count] is not determined and the rule cannot decide.

**To pass:**

- Print the intervals in `m8.py`.
- Apply the both-ends rule.
- Give the remaining theory work from a source, or route `count` as undetermined.

## G2. C_k leaves out what the constructions cost to run

C_k is taken as the one-time time to build a comparable tool, up to its first passing review. The two constructions decided here have a cost every time they are used, and §2's comparison against c_k·E[F_k] does not count it.

- **unreproducible.** The construction is "every content stage's outputs are rebuilt from their inputs and compared before a review is requested" (`verify.py --full` on the path). For grade 4 that rebuild includes `certify`, about 2.5 hours a run (note 92 §2.2). This is set against c_k·rate ≈ 26 × 0.40 ≈ 10 minutes of expected defect cost per content artefact. A per-review rebuild of that length would cost more than it saves on these numbers. The note does not compare the two.
- **count.** "Every number a theory note reports is printed by a stored script" has a cost per note: writing and storing the script. The expected defect cost it removes is c_k·rate ≈ 3.3 × 0.73 ≈ 2.4 minutes per note. The one-time 0.2 hours of game-constants measures neither cost.

**What C_k must include.** I1 counts all agent time. So C_k must include the construction's per-use time multiplied by its uses over the remaining work, as well as its build time.

**A further problem with the unreproducible comparable.** Its C_k comes from `research-certificates`, "its pass later overturned". M8's protocol measures C_k to the first passing review of a construction that removed the kind. A pass that was overturned does not show that the kind was removed, so that value is at best a lower bound.

**To pass:**

- Add per-use cost × expected uses to C_k (or to the right-hand side of the comparison).
- Recompute both decisions.

## (3) The A2 exits and the C3 ask route are sound

C9's unknowns and C3's C_k, c_k and decidability are properties of this project's process. Routing a straddling kind to the researchers satisfies rule 2.

## (4) M7 and M8 measure their unknowns, except where G1 and G2 apply

With the window wording fixed, M7 measures its unknowns. M8 measures them except for the intervals (G1) and the per-use cost (G2).
