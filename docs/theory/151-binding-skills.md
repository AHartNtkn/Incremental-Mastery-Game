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

## 4. Where a choice's rule comes from

A binding skill is held when the learner can make every choice it covers. So two choices are one skill exactly when one rule makes both, and a rule can use only what the learner has: the work on the screen, the method they are running, and the skills they hold. It cannot look at values: a rule that does is a decision, which the model types already. There are two places such a rule can come from, and they give the two kinds of key.

**(a) A taught method fixes the inputs.** In a column method the inputs are fixed by where the step stands in the method's layout: the two digits of the current column, the carry from the column to the right, the next digit brought down. The rule is the method's own, so it is part of the key, and so is the position the rule picks, because one method has several rules for one operation (the column's digits and the carry are both added, by different rules, and the carry is the one learners forget). The test set shows that neither half can be dropped:

- Positions alone (which earlier object, whole or which component, a component's index equal to another input's or not) split one rule wherever the value in a cell was changed in place (a regrouped digit is made by another production than the digit it replaces): 554 keys. Following each in-place change back to its cell joins those (`sub.fact` on the current column's two cells becomes one key whether or not the top was regrouped) but still gives 543, because two methods with the same positions are one key and one method's positions differ where its layout does.
- The method alone joins rules that learners hold separately (the column's digits and the carry).

So the key is `aux:<operation>:<method>:<positions>`: the method whose run made the step, recorded on the step when the solution is written (the solution writer knows which taught method it is running; nothing about it is inferred), and the positions of the inputs in that method's layout, with in-place changes followed back to their cell and a variable number of inputs read as one position class. A loop that goes round once more repeats the same (method, positions), so it adds no key (R2), and the keys are bounded by the taught methods' rules, whatever problems are sampled.

**(b) No method fixes the inputs: they complete what the step they are for needs.** A construction in a proof, and the choice of which objects a proposition is applied to, are fixed by no method: the learner picks the objects that make the premises of the step they are aiming at hold. That is one rule for every target, whose argument is the target, so the key is the operation alone, `aux:<operation>`. What varies with the target is held elsewhere: knowing a proposition's premises is the proposition's own skill, recognising where in a figure a proposition applies is that proposition's binding (`aux:<proposition>`, by this same rule), and choosing which of several applicable steps to aim at is a pick (keyed by goal and card, note 149).

**Q4, whether the purpose adds anything.** It does not. In (a) the method fixes what the step is for, so the purpose is a function of the method and the positions. In (b) the purpose is the rule's argument, supplied by skills held separately. Book I's test pair, the same join of two points made for I.4 in one solution and for I.8 in another, is one skill, `aux:g.join`. A learner who can make the join for I.4 and not for I.8 is missing either where I.8 applies (`aux:I.8`) or the pick that aims at I.8, both of which are units of their own. Keying by the purpose, as note 147 §4 did, made one key for every (choosing step, target) pair, which is why Book I's keys did not saturate (note 134 C7: about 1.2 new keys per problem traced, against 60 of 69 choosing rules already traced when keyed by the rule).

**Which kind an occurrence is.** It is (a) when a taught method made it, which the solution writer records; otherwise (b). A step inside a taught construction's expansion is (a), with the construction as its method; a call is one step (P §7.16 rule 8) and has no inside.

## 5. What each subject does

- **The shared code.** `construct.step_types` keys a step's `aux` field as `aux:<rule>:<aux.key>` where the field gives a key, and `aux:<rule>` where it does not.
- **Grade 4.** The solution writer records, on each step a method made whose inputs are not all whole givens, `aux: {method, positions}`. Its anchor poses the operation inside a run of its method, with every earlier step done and the step's inputs to be chosen, and is accepted when the inputs chosen are the method's.
- **Book I.** Construction and application choices are keyed `aux:<operation>`. The anchor poses the step it is for with its premises not yet complete, as now; the key no longer names that step.

## 6. Status

The rule is settled here. Its implementation for grade 4 is the next work in the grade 4 bag thread; Book I re-keys in its own thread.
