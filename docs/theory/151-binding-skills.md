# 151. Which input choices are skills, and how they are keyed

**Status:** Claude's research (2026-12-07); open. Written first as an ask and withdrawn the same day: its Q1 asked whether a rule class captures "the same move of the method, as a careful teacher would call it", which is a definition we owe, not a mathematical problem (the project lead asked, 01:01, what the formal problem was), and its Q2 is computable here once that definition is fixed. Governs: the where-steps (aux units) of a subject whose operations are not base: which step occurrences carry one and what its key is (note 147 §4 for grade 4). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

## 0. The problem in one paragraph

A learning game teaches a subject as a set of skills. Each skill is one kind of step, and it is taught and tested with its inputs handed to the learner. A worked solution of a real problem chains many steps, and there nobody hands the learner a step's inputs: the method fixes them (which two digits to combine next, where a carried amount goes, which earlier result feeds the next step). A learner who holds every step's skill can still fail by choosing the wrong inputs. So choosing a step's inputs must itself be taught, as skills of its own ("binding skills"). We need a rule, computed from the stored worked solutions alone, that says which step occurrences carry a binding choice and which occurrences share one binding skill. Section 3 shows that the rule we have gives one method several skills, depending on how many times its loop has run, and that two other rules we tried split it further. This note derives a rule that meets the four requirements of §2.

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
- **R3 (sound).** Two occurrences share a key only if one selection rule, from a class Σ, picks the actual inputs at both. Σ is defined in §4.
- **R4 (coarsest).** Among rules meeting R1–R3, the fewest keys; ties broken by a stated canonical order, so the key set is a function of the stored solutions and the productions.

## 3. What we have tried, with the numbers

The test set is one subject's 376 sampled problems, each with its first stored solution (5,084 steps in all), over 139 productions (2 of them base). The counts below are over those solutions.

**A. Key = (production, purpose), purpose by reach.** The purpose of an occurrence is the first later step, in solution order, that takes the occurrence's result, or the result of a step already reached, as an input, and is not base and not a *restatement* (a production the subject declares as only saying what is already there, such as reading a tuple as a number). If none is reached, the purpose is the first non-base step reached; an occurrence that reaches nothing has no binding skill. A sibling subject (plane geometry, where every chosen operation is a base construction) uses this rule and it behaves well there.

Here it fails R2. Take a method that processes two tuples position by position, right to left: at each position it combines the two components, and if the combination overflows it passes a carry into the next position's combination; at the end it reads the per-position results as one number. The combination at position 0 reaches, first, the carry step and then the combination at position 1, which is not a restatement, so its purpose is "the next combination". At the last position the first non-restatement step reached is the read-out. At a position whose carry joins by a different production, it is that production. One rule ("combine the two components at the current position") gets three keys, by position: on the test set the combining production gets 10 different purposes, 3 of them inside this one method.

**B. As A, but passing through every per-position step.** Declare as pass-through every step that works inside one position (it takes a component of a tuple, or only results of such steps, and does not assemble a number from several positions). Then every combination in the method above has the read-out as its purpose, and R2 holds for that method. But which productions "assemble from several positions" is not recorded on the solutions; inferred from the productions' input signatures it misclassifies some (a production that takes a variable number of inputs is used both to assemble and, after canonicalisation, to pass a single component through). Result: 305 keys over 78 productions, many of them incidental wiring (writing a number as a tuple "for" a later pass-through step).

**C. Key = (production, input signature).** The signature lists, for each input, the label of the production that made it and whether a component was taken. This meets R2 for fixed-arity steps but splits a rule whenever the arity varies with the problem (an assembling step over 2, 3 or 4 positions), and it cannot tell "the same position" from "the next position": 638 keys, 264 of them seen in two or more method families.

None of A, B, C meets R2 and R4 together. A rule we could write by hand for each method (the method's own statement of where each input comes from) would, but the methods are not stored, and a rule typed per method is exactly what the project forbids: keys must be computed from the solutions.

## 4. Σ: the definition of "the same choice" (ours)

A binding skill is held when the learner can make every choice it covers. So two choices can be one skill only if one rule makes both, and the rule can use only what the learner has: what is on the screen and where they are in the method. It cannot use values (a rule that looks at the digits would be a different step, a decision, which the model already types separately). This fixes Σ as the class of selection rules over the visible work: for each input slot, which earlier object (by the production that made it, or a given), whole or which component, with a component's index fixed or set relative to an earlier slot of the same step or to the same slot at the previous use of the same rule, and "the most recent such object". R4 then asks for the fewest rules in Σ that cover every binding occurrence, which is computed from the solutions.

## 5. What is left to derive here

- Whether Σ as stated covers every binding occurrence of the grade 4 solutions; any occurrence it cannot cover shows what the visible work must also record (for example where a sub-method's call begins and ends).
- The covering itself: the fewest rules, with the canonical tie order, and a check that one more run of a loop adds no rule (R2).
- Whether the purpose (§3 A) adds anything once the selection rule is the key: a pair of occurrences with one rule and different purposes that a learner could know one of and not the other.
- Until this is done, grade 4 has no binding skills and the gap is reported, not filled by a guess.
