# Theory review 1 of note 94 (how a fix is made, when to construct)

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 94 at d698cbad; `docs/theory/92-measurements/n94-c9.py`
**Declared question:** do its claims follow from its inputs (M5, the I3 model, note 92 §4.2's operating point)? In particular:
1. the script and its cuts;
2. "F3 accepts no more defects than F0";
3. the "no ask, A2 exit" reasoning;
4. whether M7 and M8 measure their unknowns.

**Governing:** note 92 §§2.1 (I1), 2.3 (I3), 4.2; docs/research-asks.md A2 and A4; CLAUDE.md rule 2 (decision 2026-11-30 "A question a well-defined question can settle goes to the researchers")
**Verdict:** fail

## (1) The script and its cuts: they reproduce

`n94-c9.py` implements I3 as §2.3 states it:

- each defect reported with probability d;
- Poisson(λ) non-defects;
- each fixed item introduces a defect with probability ι;
- the series stops at a round that reports nothing.

F3 adds a loop of diff checks after each round's fixes:

- each check takes time t_d;
- it reports each fix-made defect with probability d_f, and Poisson(λ·t_d) non-defects;
- every fix can introduce a defect at rate ι;
- the loop ends when a check is clean.

I reran the script at d698cbad. It printed:

- F0: 14.59 t_r, with 0.190 defects accepted;
- the cuts 0.34, 0.44 and 0.53, with F3 accepting 0.110, 0.070 and 0.037 defects at the cuts.

These match the note.

## F1. "F3 accepts no more defects than F0" is false in the model, and the reason given does not prove it (question 2)

**The reason given.** The note argues that "neither option accepts a defect that the other's final clean full review would catch". That is not what governs acceptance in I3. The final review is clean by definition. What is accepted is whatever survives that clean round, and that grows with the defects entering it.

**How F3 can add defects.** F3's diff checks report non-defects (Poisson(λ·t_d)), and fixing those introduces defects at rate ι. Each such defect escapes the next check with probability 1 − d_f. So when d_f is low or t_d is high, F3 adds defects that F0 never makes.

**Measured with the note's own `run`** (N = 40000, otherwise the note's operating point):

| d_f | t_d / t_r | F0 accepts | F3 accepts |
|---|---|---|---|
| 0.9 | 0.3 | 0.191 | 0.037 |
| 0.1 | 1.0 | 0.191 | **0.227** |

**Where the conclusion still holds.** At the cut itself, F3 accepts fewer defects than F0 for low d_f too:

| d_f | cut | F3 accepts at the cut | F0 accepts |
|---|---|---|---|
| 0.1 | 0.070 | 0.177 | 0.190 |
| 0.2 | 0.137 | 0.160 | 0.190 |
| 0.3 | 0.205 | 0.144 | 0.190 |

So at this operating point the application below the cut survives, but the stated reason for it is wrong. It holds only because λ·t_d is small at the cut. M7 will measure the diff check's own λ (see F2), and the claim can fail there.

**To pass:**

- Replace the claim with what the model shows: F3 accepts fewer defects when λ_d and 1 − d_f are small enough.
- Make the application compare both terms at the measured point. Adopt F3 only where its time is below F0's and its accepted defects are no more than F0's, or compare I1's rate directly.

## F2. The script cannot take the input M7 measures (questions 1 and 4)

M7 measures "non-defect findings per check", which is the diff check's own λ. The application says to "rerun `n94-c9.py` with the measured d_f and λ". But the script hard-wires the diff check's non-defect rate as λ·t_d, the full review's λ scaled by time. There is no parameter for a separately measured λ_d, so the cut cannot be recomputed from M7 as stated.

**To pass:** give `run` a separate λ_d. Then state which λ the full review uses, which stays note 92's 0.5.

## F3. C3's application contradicts its own I1 comparison (question 3)

§2's application has two clauses:

- build at once where C_k ≤ c_k·F̂_k;
- "for the others, build when the cost spent on the kind reaches C_k".

**Where the clauses conflict.** For "the others", C_k > c_k·F̂_k. On I1's expected value with the point estimate F̂_k, never building is then the cheaper option. The break-even rule builds anyway and spends up to C_k more.

**Why the note's justification does not cover it.** The note itself says the break-even rule is "a worst-case guarantee, not I1's expected value". It is only preferable if F̂_k is uncertain enough. Which threshold rule is best for a kind with an uncertain number of future occurrences is a well-defined decision question. It is not a property of this project's process.

**Status.** So the second clause is neither derived from I1 nor covered by the A2 exit. Under CLAUDE.md rule 2 it is an ask, or it is dropped (never build when C_k > c_k·F̂_k).

The first clause and the classification are sound.

## F4. M8 does not measure the c_k the derivation defines (question 4)

**The definition and the protocol differ.** §2 A4 defines c_k as the cost of one occurrence: "its finding, its fix, and the defects that fix makes at rate ι". M8 measures c_k as "the mean review and fix time per occurrence". That omits the ι term, which at ι ≈ 0.5 to 0.6 is about half of the follow-on cost, and is the term note 92 §4.2 found dominant.

**"Review time per occurrence" is undefined.** A review round finds several defects in one t_r, and M8 does not say how t_r is apportioned among them.

**To pass:**

- Define both quantities, for example: c_k = (t_r/E[findings per round] + t_f)·(1 + ι_k + ι_k² + …), with ι_k from M5 by kind.
- Then measure those terms.

## Question 3: is the A2 exit sound for C9? Yes

t_d, d_f and ι by who fixes are properties of how this project's threads check and fix. No researcher can supply them, so A2 stops the ask until they are measured. This holds for C9.

It holds for C3's C_k, c_k and the per-kind decidability. It does not hold for the rule in F3 above.

## Question 4: M7 otherwise measures its unknowns, with one note

The blinded retrospective diff check measures d_f and t_d/t_r as the model defines them.

M1's fix windows can contain several commits, so "the fix commit's diff" should be the diff across the whole window (from the review that raised the finding to the next review's revision). Otherwise a fix-made defect in a second commit is outside the check and counts as missed. I record this as a note, not a separate finding.
