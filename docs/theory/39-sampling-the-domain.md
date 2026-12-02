# Where the sample problems come from

2026-11-25. Procedure only: no subject content. Answers a question the
procedure leaves open, under the decision of 2026-11-25 that unsettled
questions are research questions. The application to grade 4 is
in [`content/grade4/DOMAIN.md`](../../content/grade4/DOMAIN.md).

## The question

Procedure P (note 15 §7.3) starts with *Sample: draw a bank Q₀ from D*.
§7.2 defines the domain as (𝒬, D, ✓), with D "the problems someone with the
skill must be able to solve, with their frequencies", and says source
material is used only to estimate D: "its exercises, worked examples and
exam problems are samples, and a generator can extend them". Its headings
and named concepts are never input.

That fixes what D is, and what may not be read. It does not say which
source material to sample, how to weight what is sampled, what decides a subject's scope, or what a
build must record. The deleted 4th-grade run had no sample at all: it
started from topic names and standards (audit of 2026-11-25, gap 1 and the
§7.2 row).

## Result

Five rules, each applied by the builder alone.

**S1. Sample from material built to sample the target.** Where the target
has an instrument whose purpose is to sample it (an end-of-course or
end-of-grade assessment assembled from a published test specification),
take the bank from its forms, not from practice material.

*Why.* D is a target distribution: what a master must solve, at the
frequencies it must be solved. A test form is drawn from its specification
precisely so that its items are representative of that target; the
specification is the publisher's own statement of D, item by item. Practice
material is drawn from a teaching distribution: easy cases first,
scaffolded and partly supplied work, frequencies set by how much practice a
step needs. As an estimator of D it is biased by construction, in the
direction §7.1 warns about (it over-weights the vanilla cases a textbook
presents and under-represents the composite problems), and its supplied
work cannot be a gate format anyway (§7.13: gates are whole problems with
no supplied work). The four kinds of source §7.2 lists remain admissible;
S1 is the order of preference when more than one exists.

**S2. Pool independent forms.** Take every form available from at least two
independent publishers of such instruments, over the administrations given
under the current version of their specification. Each form contributes its
operational items, released or described: an unreleased item the publisher
describes (its alignment tag, item type and a one-line description) counts
toward the weights even though its numbers are unknown, and the generator
writes its instances from the description.

*Why.* One publisher's specification has its own idiosyncrasies (which
standards it emphasises, which item types it uses). Pooling makes D the
mixture of the publishers' statements of the target rather than one of
them, and more forms lower the variance of every frequency estimate. Only
items written under the current specification estimate the current target.

**S3. The goal names the target; nothing filters a source's items by its
tags.** The target is the subject Anthony's goal names (design A11). An
instrument built to sample that target (S1) is taken whole: every
operational item of every pooled form is in D. Where an instrument samples
more than the target (a paper set on several parts of a text when the goal
is one part), an item is in D exactly when its stored worked solution uses
only the target's own content, which is checked on the trace (P step 2), not
read from the item. A worked solution here is any valid one: the item is in when
some solution uses only the target's definitions, postulates, axioms and
propositions, and that solution is then the one stored ([note 134](134-when-the-sample-has-every-skill.md) C4).
How much of D must be traced before the skill set is complete is note 134
C1–C3. No publisher's tag, standard, reporting category or
blueprint decides whether an item is in D; tags are stored on the item row
as the source's record (S4) and nothing reads them.

*Why.* Design A6: "Sources can inform what content a topic contains. That's
it" (Anthony, 12-02 16:38), and "Exams as content only" (12-02 16:54): no
standard or tag decides which skills exist. In a mastery DAG the scope is a
goal set of skills and its prerequisite closure; procedure P already builds
the closure (every unit a traced problem executes becomes a skill, §7.13),
so the only input scope needs is the goal, and the goal is Anthony's
(design, top: goals come from his words). An instrument built for the named
target is the sources' own sample of it, and pooling independent publishers
(S2) keeps any one of them from defining it. A slice narrower than the goal
needs a criterion; none of his goals gives one, and a tag table or a list of
topic names would be a source's organization deciding scope, which A6
forbids. The trace test for an instrument wider than the target uses only
the goal's content and the stored solution, so two builders reach the same
set without reading any label.

**S4. The domain is a stored artefact.** Before any trace is written, the
build stores: each source (publisher, administration, link, licence); one
row per item (source, item number, tag, item type, in scope or not, answer
key, and the publisher's difficulty statistic where published); the
weights; and, for each in-scope item, a family: a template in the builder's
own words with its parameters, their declared ranges and the constraints a
generator must respect. A parameter's declared range is the range the
specification states for the item's tag, widened to the sampled values
([note 132](132-family-ranges.md) §3). Source text is stored only where its licence
allows; otherwise the row holds the reference and the family. The checker
✓ is stated per family.

*Why.* The audit found that no build records D, so nothing could show
whether P started from problems. A stored domain is what step 1 of P
produces and what step 2 reads; it makes "the procedure produced the work"
checkable (decision of 2026-11-25, *done*).

**S5. The source's format is not the problem.** A family records the
problem's givens and its requested result. The source's answer format
(multiple-choice options, a blank, a grid) is the publisher's way of
scoring it and is not part of the family. How a family becomes a task in
the game is the separate step posed as open problem
[note 38](archive/38-hands-on-tasks-ask.md).

*Why.* Distractors are written to catch errors on a paper or screen test.
Kept, they would put a recognition among foils on every trace, a step the
target problem does not need. §7.13 grades whole problems, and the trace is
of the problem.

**Where no such instrument exists.** S1 has nothing to choose from when a
subject has no assessment (a classical text read on its own, for
instance). Then the weights of D are a design input, declared and stored
under S4, as §7.9 item 7 already says for how much D weighs using,
reproducing and new problems.

**Where the instruments are historical papers.** Tags on a whole paper or a
run of questions, papers on part of the scope, discontinued specifications
and classing items for §7.9 item 7's weights: see
[note 50](50-sampling-from-historical-papers.md) (H1–H4).

## What this changes in note 15

§7.2 gains a pointer to S1–S5. Nothing in §7.3 changes: step 1 still
draws a bank from D; these rules say what to draw from and what to store.
