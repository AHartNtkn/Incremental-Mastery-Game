# 151. Which input choices are skills, and how they are keyed

**Status:** ask (Claude, 2026-12-07); open, for the outside researchers. Governs: the where-steps (aux units) of a subject whose operations are not base: which step occurrences carry one and what its key is (note 147 §4 for grade 4). Self-contained: everything it uses is stated below. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

## 0. The problem in one paragraph

A learning game teaches a subject as a set of skills. Each skill is one kind of step, and it is taught and tested with its inputs handed to the learner. A worked solution of a real problem chains many steps, and there nobody hands the learner a step's inputs: the method fixes them (which two digits to combine next, where a carried amount goes, which earlier result feeds the next step). A learner who holds every step's skill can still fail by choosing the wrong inputs. So choosing a step's inputs must itself be taught, as skills of its own ("binding skills"). We need a rule, computed from the stored worked solutions alone, that says which step occurrences carry a binding choice and which occurrences share one binding skill. Section 3 shows that the rule we have gives one method several skills, depending on how many times its loop has run, and that two other rules we tried split it further. We ask for a rule that meets the four requirements of §2, with a procedure and a proof.

## 1. The model

**Productions.** A finite set of productions. Each has a label, a role (*execute*, *infer*, *recognize* or *choose*), and a run function that maps an input tuple to a result. A production may be *base*: anyone it is meant for can apply it. A *choose* production's result is an outcome that only decides which steps come next; no step takes it as an input. A result may be a tuple, called an *object with components* (indexed 0, 1, …, read right to left).

**Worked solutions.** A problem has givens (values, some of them tuples). A worked solution is a finite sequence of steps s₁, …, s_n. Step s_j applies one production to an input tuple. Each input is a *reference*: a given taken whole, a component of a given, an earlier step's result taken whole, or a component of an earlier step's result. Each step can also list earlier steps it must follow (order only, no value passed). Running every production on its actual inputs reproduces every recorded result. The solutions are produced by fixed methods: a method is a deterministic procedure, and a solution is its run on one problem's givens. The methods themselves are not stored: only their runs are.

**Atoms already in the model.** Each non-base production is a skill (a node of the course). Its lesson and test pose one application with the inputs given. A *choose* step's skill is keyed by its production. None of this is in question.

**Learner model.** A learner who holds a production's skill applies it correctly to any inputs placed in front of them. A learner who holds a binding skill selects, at every occurrence that skill covers, the inputs the method selects. Nothing else is assumed.

**Binding occurrences.** A step occurrence has a binding choice when not all of its inputs are givens taken whole (those the problem's statement hands over). A *choose* step's inputs are included. Occurrences whose inputs are all whole givens have none.

## 2. Requirements

A rule assigns to each binding occurrence in each stored solution a key; occurrences with the same key are one binding skill.

- **R1 (sufficient).** A learner who holds the skills of every production in a solution and every binding skill keyed in it can produce that solution. Under the learner model this holds for any assignment, so it only rules out leaving an occurrence without a key.
- **R2 (method-invariant).** Two runs of the same method on different givens introduce the same keys. In particular, a run whose loop goes round once more (one more position of a tuple processed) introduces no new key. The rule cannot see the methods, so this must hold for every method that could have produced the stored runs, or the rule must say what extra structure a solution has to record to make it hold (see Q3).
- **R3 (sound).** Two occurrences share a key only if one selection rule, from a class Σ, picks the actual inputs at both. Σ is part of the question (Q1); our starting point is in §4.
- **R4 (coarsest).** Among rules meeting R1–R3, the fewest keys; ties broken by a stated canonical order, so the key set is a function of the stored solutions and the productions.

## 3. What we have tried, with the numbers

The test set is one subject's 376 sampled problems, each with its first stored solution (5,084 steps in all), over 139 productions (2 of them base). The counts below are over those solutions.

**A. Key = (production, purpose), purpose by reach.** The purpose of an occurrence is the first later step, in solution order, that takes the occurrence's result, or the result of a step already reached, as an input, and is not base and not a *restatement* (a production the subject declares as only saying what is already there, such as reading a tuple as a number). If none is reached, the purpose is the first non-base step reached; an occurrence that reaches nothing has no binding skill. A sibling subject (plane geometry, where every chosen operation is a base construction) uses this rule and it behaves well there.

Here it fails R2. Take a method that processes two tuples position by position, right to left: at each position it combines the two components, and if the combination overflows it passes a carry into the next position's combination; at the end it reads the per-position results as one number. The combination at position 0 reaches, first, the carry step and then the combination at position 1, which is not a restatement, so its purpose is "the next combination". At the last position the first non-restatement step reached is the read-out. At a position whose carry joins by a different production, it is that production. One rule ("combine the two components at the current position") gets three keys, by position: on the test set the combining production gets 10 different purposes, 3 of them inside this one method.

**B. As A, but passing through every per-position step.** Declare as pass-through every step that works inside one position (it takes a component of a tuple, or only results of such steps, and does not assemble a number from several positions). Then every combination in the method above has the read-out as its purpose, and R2 holds for that method. But which productions "assemble from several positions" is not recorded on the solutions; inferred from the productions' input signatures it misclassifies some (a production that takes a variable number of inputs is used both to assemble and, after canonicalisation, to pass a single component through). Result: 305 keys over 78 productions, many of them incidental wiring (writing a number as a tuple "for" a later pass-through step).

**C. Key = (production, input signature).** The signature lists, for each input, the label of the production that made it and whether a component was taken. This meets R2 for fixed-arity steps but splits a rule whenever the arity varies with the problem (an assembling step over 2, 3 or 4 positions), and it cannot tell "the same position" from "the next position": 638 keys, 264 of them seen in two or more method families.

None of A, B, C meets R2 and R4 together. A rule we could write by hand for each method (the method's own statement of where each input comes from) would, but the methods are not stored, and a rule typed per method is exactly what the project forbids: keys must be computed from the solutions.

## 4. A starting point for Σ

A *selector* for one input slot names: the label ℓ of the production (or "given") whose result the input comes from; whether the input is the whole result or a component; for a component, its index as either a fixed number, or the index of a reference plus δ ∈ {−1, 0, +1}, where the reference is an earlier slot of the same step or the same slot at the previous occurrence of the same key in the solution; and "the most recent result with label ℓ meeting these conditions". A selection rule is one selector per slot. This class can express "the components at the same position of the two most recent tuples", "the next position after the one used last time", and "the result of the most recent carry step", and it cannot express anything that depends on values.

## 5. The questions

- **Q1.** Is Σ of §4 adequate, in the sense that for the method shapes common in arithmetic and in step-by-step proofs (loops over positions, carries and borrows that skip positions, nested methods called inside other methods, a method whose sub-results are combined by a final step) every occurrence is picked by some rule in Σ, and two occurrences that a careful teacher would call "the same move of the method" are picked by one rule? If not, give the smallest class that is, with an example of what Σ misses.
- **Q2.** With the class from Q1, give the rule of §2: a procedure that assigns keys meeting R1–R4, its running time on inputs of the size in §3, and a proof that it meets R2 (or the precise condition on methods under which it does).
- **Q3.** If no rule computed from solutions as defined in §1 can meet R2 and R4, give the least structure a solution writer must record on each step so that one can (for example, marking which steps belong to one call of a sub-method, as scopes), the rule given that structure, and a proof.
- **Q4.** Is the purpose of a choice (§3 A: what the choice is made for) part of the key at all, once the selection rule is? Give a pair of occurrences with the same selection rule and different purposes that a learner could plausibly know one of and not the other, or show that the selection rule determines the purpose for the method shapes of Q1.

## 6. What each answer changes

- A rule in Σ (Q1, Q2) is implemented as the subject-blind function that writes each occurrence's key on the solutions; every subject uses it, and the plane-geometry subject's construction choices are re-keyed by it if it disagrees with rule A there.
- An answer to Q3 changes what every solution writer must record, in both subjects, and the rule follows.
- If Q4 shows the purpose is redundant, the key is the selection rule alone; if not, the key is (production, selection rule, purpose) and the posed test of a binding skill includes the step it is for.
- Until an answer arrives, the subject in §3 has no binding skills: its course has its step skills only, and the gap is reported, not filled by a guess.
