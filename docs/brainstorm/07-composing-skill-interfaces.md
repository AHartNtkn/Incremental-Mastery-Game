# Brainstorm 07: one interface per skill, composed by holes

2026-11-24. The project lead's ask, after the Euclid trial
([`theory/21`](../theory/archive/21-trial-run-euclid-book-one-ask.md), answered in
[`theory/22`](../theory/archive/22-euclid-book-one-answer.md)) found problems with
the dragging interfaces of [brainstorm 06](06-declarative-dragging-for-skill-tests.md):

> If there's a skill somewhere corresponding to a particular step, then that
> skill should actually be used rather than being automated. […] The fraction
> reduction applet, whatever that looks like, would be embedded inside the
> linear equation solving applet. It may be useful to create a broad
> framework to implement that consistently and coherently.

This note is that framework, at the level of design. The prototypes stay as
they are: they were sketches of what a dragging interface looks like, and
they break several of the rules below on purpose or by accident (listed in
§6). The research questions the framework leaves open are in
[`theory/23`](../theory/archive/23-interface-composition-ask.md). The examples
here (fractions, linear equations, Euclid) only illustrate the rules. They
are not proposed DAG content.

## 0. Short answer

1. **The rule.** An interface may do only what the DAG treats as below its
   floor: steps of no node anywhere in the DAG. Every step instance whose type
   is a unit of the DAG is performed by the player, in every mode.
2. **One interface per unit.** Each unit has one home interface. Wherever the
   unit is used, it is used through that interface. It is never re-designed
   inside another skill's interface.
3. **Holes.** When a parent move needs a value that another unit produces,
   the parent doesn't compute it. It leaves a **hole**, typed by that unit and
   its inputs. The player fills the hole through the unit's home interface,
   opened in place. The value they produce goes back into the parent, right
   or wrong. Holes nest.
4. **What a problem tests is its call tree.** The units an attempt exercised
   are the parent's moves plus every hole filled, recursively. So a
   problem's components are fixed by its construction and read off the log,
   with no tagging.
5. **Lessons and tests use the same interface.** They differ in feedback
   (a lesson says after a move whether it was right, and why), in worked
   examples, and in which problems are chosen. They never differ in which
   moves are offered or what the interface computes, and no mode refuses a
   move (decision 2026-12-01 "Items are playgrounds, not replays of one
   stored method"). That removes the lesson/test mismatch note 22 found,
   because both modes leave the learner the same steps.
6. **Scaffold by choosing problems, never by computing.** To keep a unit out
   of a problem, pick numbers or figures in which its step never arises.
   That is allowed: the step is absent, not automated.

The open questions (theory/23) were about how to choose the grain of what is
observed, which wrong options a choice must offer, how to score moves made
after an earlier error, and how a hole's two forms relate. The researchers'
answers are in [`theory/25`](../theory/archive/25-interface-composition-answer.md);
§9 below turns them into rules, and the interim working rules in §3, §4
and §8 now point there.

## 1. The floor

Every interface does some work for the player: it draws, moves symbols, keeps
values attached to the things they belong to. The question is where that must
stop. The project lead's rule draws the line at the DAG itself:

- The **units** U are all step types that are nodes, or parts of nodes, in
  the DAG.
- The **floor** is every other step type: steps the DAG takes for granted
  and never teaches (reading a numeral, copying a term to the next line,
  moving a symbol without changing it, drawing the circle that a compass
  physically draws).
- An interface I computes a set of step instances C_I. The rule is that no
  instance in C_I has a type in U.

In note 22's notation, the interface trace is τ_I(q) = τ(q) \ C_I. The rule
makes C_I contain only floor instances, so τ_I(q) ∩ U = τ(q) ∩ U: the
interface removes nothing that the DAG counts.

Two consequences:

- **The floor depends on the DAG.** If the DAG later grows downward and a
  step that was floor becomes a unit (say the DAG gains a node for writing a
  negative denominator in standard form), every interface that computes that
  step becomes invalid and must turn it into a player move or a hole. So the
  check "C_I ∩ U = ∅" is re-run whenever a unit is added.
- **The floor is not the base repertoire.** Note 15's B is what learners
  already do reliably, a fact about learners. The floor is what the DAG
  doesn't teach, a fact about the DAG. A step can be reliable for every
  player and still be a unit (it was taught earlier in the DAG). Then it is
  still performed, which is the project lead's point: the skill is used.

### Tool physics

A real compass draws the whole circle as you move it. Paper keeps what you
wrote. An interface may reproduce what the tools and the medium do by
themselves, because on paper those aren't steps either. What it may not do is
what the person does with the tool: decide where to put it, read off a
result, rewrite an expression. The test: if the action appears in a careful
teacher's written solution as a step (note 15 §7.3), and its type is a
unit, the interface doesn't do it.

## 2. One home interface per unit

Each unit u gets one **home interface** H_u:

- an input type (what the unit is given: a fraction, two lines, a goal and a
  set of premises),
- a state type, a render function and a move set (the dragging interface),
- an output type (what the unit produces: a fraction, a point, a derived
  statement), read off its final state,
- a checker that says whether an output is correct for an input.

Consistency comes from never building a second interface for the same unit.
Reducing a fraction looks and works the same whether it is the whole problem,
a step in solving an equation, or a step inside adding fractions inside
solving an equation. This is note 22's "one vocabulary across lesson, gate
and target rows", applied across skills as well as across modes.

## 3. Holes

A parent interface's move often needs a value that belongs to another unit.
Moving −5 onto 20 in `3x = 20 − 5` needs 20 + (−5). Dividing `3x = 15` by 3
gives 15/3, and the answer needs it in lowest terms. Under the rule the parent
can't produce either value. It leaves a hole.

**A hole** is a placeholder in the parent's state, labelled with a unit and
that unit's input: `add(20, −5)`, `reduce(15/3)`. The parent renders it as a
blank in the place the value will go. To fill it the player opens the unit's
home interface on that input, in place (it expands where the blank was), and
works it there. When they finish, the output replaces the blank and the
parent continues.

Rules for holes:

- **The player's value is used, right or wrong.** The parent continues from
  whatever the player produced. A wrong value is a wrong step of the child
  unit, logged as such, and the parent's later moves are judged on the state
  they acted on (error carried forward). Refusing a wrong value would be
  feedback; that is allowed in lessons and not in tests (§5).
- **A hole is an opportunity of its own.** It has its own onset (when the
  hole appeared), its own moves and its own outcome in the log. The log is a
  tree: the parent's moves, with each hole's sub-log under the move that
  created it.
- **Holes nest.** The child's home interface may leave holes of its own
  (reducing 15/3 by dividing top and bottom by 3 needs two division facts).
- **Deciding to fill is part of the skill.** Where the answer format requires
  a value in a certain form (lowest terms), the parent doesn't open the hole
  by itself. The player decides that a reduction is needed and starts it,
  because noticing that is a step too.
- **Who decides whether a value must be resolved.** The grader. If the
  target answer accepts `x = 15/3`, no reduction hole needs to arise. If it
  requires lowest terms, reduction is in the problem. Either way the choice
  is visible in the problem's definition, not hidden in the interface.

### Expanded and compact forms

A hole can be filled in two ways:

- **Expanded:** the child's full home interface, with its own moves and its
  own holes. Every sub-step is observed.
- **Compact:** the player gives the output directly (types `5`, picks the
  point), with no sub-steps shown.

Both are the player doing the step. Neither is automation. They differ in
what is observed and what it costs: expanded is slower and longer (note 15
§7.9 item 8: long items have a pass ceiling) but locates errors; compact is
fast but gives one bit for the whole child.

Citations and tools are the same thing. Citing a construction already proved
(using a construction as one tool) is the compact form of that construction's
hole. Writing the construction out is the expanded form. So note 22's "cite
or inline" question and note 15 §7.9 item 4 (a derived move needs a budget
before an item can force it) are about the compact form.

Which form to use when was theory/23, C2. Theory/25 answers it with a
recursion over the whole item, not a per-hole rule (§9, "Choosing the form").
The old working rule (expanded for the unit a stage introduces and after a
wrong compact answer, compact for mastered units) is a reasonable default
for a lesson, but it is a hole-only rule and theory/25 shows such rules can
lose to the item-level choice.

## 4. What a problem tests

Given the rule and holes, the units an attempt exercised are exactly the
labels on its call tree:

    units(attempt) = parent moves' types ∪ units of every hole filled, recursively.

So K(q) for a problem comes from running its intended solution through the
interface and reading the labels, which is what note 15 §9.1 wanted
("K(q) comes from the generator, not from tagging"). Two complications:

- **The tree depends on the path.** A wrong value can make a later hole
  arise that the intended solution never needs (a wrong sum produces a
  fraction that now needs reducing). That hole may be for a unit not yet
  taught, which would break note 15's coverage condition in the middle of an
  item. How to score such a branch was theory/23, C4; §9 ("After a wrong
  value") gives the rule. Dropping the branch's attempts from the data is
  not it: that biases the earlier units.
- **The tree depends on the repertoire.** A player with a tool (a compact
  form) has a different tree from one without it (note 15 §7.9 item 6). The
  tree records which one happened.

### Blame per skill, not per problem (the project lead)

Because every move happens inside a known interface, the call tree says which
skill was in use at every moment. So when a player is slow or wrong, the
slowness and the error can be attributed to the skill whose interface they
were in, not spread over the whole problem. A failed equation in which every
transposition was right and fast but a reduction hole came back wrong points
at reduction. A pass in which reduction holes took three times as long as the
player's usual points at a reduction that is slipping, even though nothing
failed.

That is a much sharper signal than whole-problem pass/fail, which is all
Math Academy's published approach has to go on when it decides which topics
to review after a failed problem. Uses:

- **Reviews go to the weak skill.** A skill that is slow or wrong inside
  other skills' problems is under-practised, and gets reviewed, even when
  those problems pass.
- **Implicit practice is credited per skill.** A hole filled fast and right
  is good evidence for its skill, not just a share of a problem's pass.
- **It closes a known gap.** The scheduler results were derived assuming the
  game sees each component's outcome separately, while a plain game sees one
  right/wrong per problem (brainstorm 04 §3 flagged this as the most
  important thing to re-check). The call tree puts the game much closer to
  the per-component observation the theory assumed.

Two cautions. Time is attributed to the interface in focus, but a pause
before a parent move may be the player planning a child step, or the reverse,
so time attribution is a model, not a reading. And an error inside a child
changes the parent's later state, so what follows it is carried-forward
evidence (theory/23, C4). How to turn per-interface times and errors into
per-skill evidence for the scheduler is theory/23, C7.

### Keeping units out by choosing the problem

Note 15's evidence condition wants each new unit tested in an item whose
other units are all earlier. With holes, every hole in an item adds its unit
to the item, and each multiplies the success probability by that unit's
recall (note 15 Proposition 6). The allowed way to keep a hole out is to
choose the problem so it never arises: coefficients that divide evenly, a
figure where the needed point is already given. That is selection, not
automation, because the step is absent from the trace. The integrative items
that do contain the hole are still needed later, because the composite has
units of its own (note 15 Proposition 9c).

## 5. Lessons and tests

The prototypes made lessons easier by offering only legal moves and showing
results. Both are automation under the rule: filtering legal moves performs
the recognition step, and showing a computed result performs the execution
step. They are also what made note 22's coverage counterexamples possible
(lessons left out steps that tests required).

Under the framework:

| | Lesson | Test |
|---|---|---|
| Moves offered | same | same |
| What the interface computes | floor only | floor only |
| Holes | same | same |
| After a move breaks a rule | kept, with the reason | kept, consequences follow |
| After a wrong hole value | kept, with the reason | kept |
| Submission | names the unmet requirement; retry, and the third wrong submission ends the lesson for the day | pass or fail; one submission |
| Worked examples | yes (read, then do) | no |

Feedback after a committed move doesn't do the step for the player: the
player already made the choice. So lessons and tests require the same units,
and note 22's coverage condition reduces to sequencing: practise each unit
before a gate row uses it.

### Choices must offer wrong options

When recognising which move applies is a unit (note 15 §7.9 item 6), the
interface has to let the player make the wrong move. A drag in a dragging
interface has a finite list of targets, so the list is a menu, and the menu
decides the guess rate and which confusions can show up. Offering every move
the interface's grammar can form (any term to any place, any card on any
card) is the natural default. Whether that is the right menu, and what to do
where it is too large or too small, is open (theory/23, C3).

### Previews

A dragging interface shows the state a drop would produce. Under the rule,
that state contains only floor work and blanks for holes, so a preview never
shows a unit's result. What a preview still does is let the player try a
move and take it back for free, as sketching and erasing does on paper. That
turns predicting a move's result into trying it. It is not automation, but
it changes what a correctness-only item can force, in the same way a derived
move does (note 15 §7.9 item 4): an item forces prediction only if trying
would take longer than the time allowed. So previews are allowed, and the log
records how long a drag hovered and over which targets. Whether that hover
record is usable evidence is part of theory/23, C4.

### One commit per unit

A single drag that performs several units (note 21's proof card that
recognises the triangles, applies side-angle-side and picks the conclusion
in one drop) is a leap that the log can't see (note 22 T5c). Each unit
instance gets its own committed gesture: choose the rule, then match the
parts, then choose the conclusion. That lengthens items, which is the same
observation-grain trade-off as expanded holes (theory/23, C2).

## 6. The trial's interface issues, mapped

Issues raised by notes 21 and 22, and where each lands. The prototypes are
not being changed; the right column says what a real interface built under
this framework does.

| Issue | Framework |
|---|---|
| Intersections are computed by the interface (21 §1.5, 22 T5) | Marking an intersection is a player move: choose the two curves and which crossing. Whether the existence of the crossing must also be justified is a question about the target domain D, not the interface; if D requires it, it is its own committed step. |
| Lessons filter legal moves; tests don't (22 T5) | Same moves in both modes; no mode refuses a move (§5). |
| Lesson previews show computed results; the number line and area show readouts | Readouts of unit results are automation and are removed. Previews show only floor work (§5). |
| The equation prototype reduces fractions and adds numbers for the player | Holes for addition and reduction, filled through those units' home interfaces (§3). |
| Choosing the sign after a transposition was only asked in tests | The sign is part of the transposition step in every mode. |
| A proof card bundles recognition, execution and conclusion (21 §1.5, 22 T5c) | One commit per unit (§5). |
| Cite or inline a construction (21 §1.2) | Compact or expanded form of the same hole (§3). |
| Lesson/test mode is an optional switch, with no required order (22 T5) | Modes are not a switch the player flips. The stage sequence decides which problems come in which mode (note 15 §7.9 item 5). |
| The checker grades one drawn instance (21 T9, 22) | Replay on fresh givens with orientation-recorded branch choices (note 15 §7.9 item 9). Holes make replay straightforward, because each recorded step names its inputs. |
| Logs have no timestamps (22 T8) | Every opportunity (each move and each hole) records its onset, drag start and release, the targets offered, hover, undo and whether it ended without a move (note 22's list). The call tree gives per-unit time directly. |

## 7. What changes in the content package

Brainstorm 04's package held topics, edges, components and templates. With
this framework a template is:

- the problem's parent interface (a home interface of some unit),
- a generator of inputs, with the constraints that keep unwanted holes out
  where the stage needs that,
- the grader, including which forms of the answer it accepts,
- the intended solution, run through the interface, which gives K(q) as its
  call tree.

And the package gains one table: each unit's home interface, with its input
and output types and checker. Adding a unit means adding its home interface,
and re-checking every existing interface against the floor rule (§1).

## 8. Annotated solutions: one script for explaining, correcting and checking

Added after the project lead's answer (2026-11-24): supplied work is fine in lessons'
worked examples, and every problem should carry an annotated intended
solution that guides the player through it step by step. Corrected the same
day: the guide never plays a step itself. Each annotation directs the player
to make a specific move, and the explanation advances only when they make it.

**What it is.** A problem's intended solution is written as a **script** in
the problem's own interface: the sequence of committed moves (and, for each
hole, the child's script), each with a short annotation. Because the moves
are model-level ("drag −5 onto 20", "circle centre A through B"), the script
is the call tree of §4 with words attached.

**The guide.** The guide walks the player through the script at their own
pace, and the player does every move. At each step it shows the annotation
and highlights what to drag and where ("move this over here"). It advances
only when the player makes that move. A different move is not taken: the
guide says so and repeats the direction. There is no "next" button that
makes the move for them, because the explanation is meant to need active
participation (the project lead). Holes open in place as they would in the problem.
Stepping backward is free.

**Three uses of one script.**

1. **First explanation.** A lesson's worked example is the script, done
   by the player under the guide's directions. This is where supplied work
   belongs: the guide supplies which move to make, and the player makes it. It never appears in gate or target rows (the project lead,
   2026-11-24).
2. **Correction after a failure.** After a failed lesson attempt, or a
   failed test once it is scored, the guide takes the player through the
   script from the start or from the point where their attempt went wrong.
3. **Solvability check.** Running the script through the interface and the
   grader must pass, before the problem ships. For generated problems the
   script is generated with the inputs, so every generated instance is
   checked; for constructions it is also replayed on fresh givens (note 15
   §7.9 item 9). The check proves only that the intended route works in this
   interface, not that it is the only route.

**Instructional and non-instructional steps.** Each step in a script is
marked instructional or not. The player makes every step either way; the
difference is how much the guide says. An instructional step is directed
move by move, with its annotation. A non-instructional step gets no
explanation and no move-by-move direction: the guide only names what to do
("reduce this") and the player does it themselves, usually in compact form
(typing the reduced fraction). If they get it wrong there, that step turns
instructional (below). In the project lead's example, by the time a player reaches
linear equations, fraction reduction is mastered, so its steps inside a
linear-equation script are non-instructional and the correction stays on the
steps that matter for this problem.

- **Default marking, by the graph.** A step is instructional when its unit
  is one this problem's stage teaches or one of the stage's integrative units
  (note 15 Proposition 9c). Steps of units from earlier in the graph are not.
  This needs no hand-marking, because each step's unit is known from the call
  tree.
- **Override, by the attempt.** If the player's own call tree shows the
  error was inside a non-instructional step (a wrong reduction inside a
  linear equation), that step becomes instructional for this correction. The
  guide then expands that hole and directs the player through it move by
  move, since the failure was about it. The same happens when a player gets
  a non-instructional step wrong during the guide itself.
- **Authors can still mark by hand,** for steps the graph rule gets wrong.

**Annotations compose like interfaces.** Each unit's home interface carries
the annotation templates for its own moves. A parent script's holes pull in
the child's annotated script. So explanations are as consistent across
skills as the interfaces are, and a unit's explanation is written once.

**Going through the guide fast is evidence (the project lead).** Because the player
makes every move, someone who already knows the skill can get through the
guide quickly by just solving it. Moves made faster than the directions
could have been read are evidence that the player already has the skill, so
the scheduler can shorten or skip teaching and reviews they clearly don't
need, and the player isn't stuck revising what they already know.

One design detail makes that evidence clean. If the highlight ("drag this
here") appears at once, a fast player may just be following the highlight,
which tells us about dragging, not about choosing the move. So each guide
step reveals in order: first the goal ("isolate x"), then, after a short
delay, the annotation and highlight. A correct move made before the
highlight appears was chosen by the player, unaided. A correct move made
after it was directed. The log records which (with the step's onset, the
reveal time and the move time). A player who knows the skill sees almost no
highlights; a player who doesn't waits a moment and gets full directions.

How to set the delay and how to turn these times into evidence of mastery
is not settled: note 22 showed latency alone gives no absolute recall, and
a reading-speed or motor-speed difference between players can mimic it.
That was theory/23, C6. Theory/25 keeps the shape of the working rule
(unaided correct moves are evidence, they can move a player along faster,
the gate certifies) and makes it exact; see §9, "Fast guides".

**Two things this doesn't settle.**

- **When the player used another valid method,** the correction should
  probably follow the player's route up to their mistake, not jump to the
  intended one. Choosing the reference solution and the point to start from
  was theory/23, C5; §9, "Corrections", gives the rule.
- **How the guide counts as practice** for the memory model. Since the
  player makes every move, the guide is practice, but not of everything:
  - *Non-instructional steps* are done unaided: the guide names the goal and
    the player chooses and makes the moves. They are ordinary practice of
    their units, and of their decisions too.
  - *Directed steps* supply the decision (the guide says which move) and
    leave the execution to the player. They practise executing the step
    but not choosing it. Note 15 §7.9 item 1 already requires every
    supplied part of a step to have a declared reading type (the same unit,
    a separate unit, or nothing); a directed step is a step whose decision
    is supplied, so its decision part needs that declaration and its
    execution part counts as the unit.
  - Both happen right after a failure or in a lesson, with feedback, which
    is not a clean retrieval. How much such practice moves a unit's memory
    state is the engine's question (CLAUDE.md's "Calculate, don't guess and check"), the same one lessons
    already raise. Until it is settled, the engine logs guide moves with
    their units and the directed/unaided flag, and doesn't treat them as
    review.

## 9. What theory/25 settles

The researchers answered theory/23 in
[`theory/25`](../theory/archive/25-interface-composition-answer.md). The rules
below are the parts the builder applies; the proofs and the worked
counterexamples are in the note. Everything here is about procedure. None
of it needs learner data, but several rules need the designer to *state* a
model (how a slip shows up, what a player does when their preferred answer
isn't on the menu) before they can be applied.

### What the log must record (C1a)

The call tree can be read off the log exactly if and only if no two
attempts with different trees produce the same log. One format that
guarantees it, checkable on the interface declarations and on each run:

1. Every unit has one home interface. Every committing move has an id unique
   in its state, exactly one owning unit and one step label (a joint gesture
   is an explicitly declared, ordered bundle). A foreign unit is reached
   only through its hole, and the call is typed by callee and input, so two
   units returning the same kind of value stay distinguishable.
2. The log records the root, the move that created each hole, which slot
   among siblings, which frame instance, and whether the hole was filled
   compact or expanded. A return goes only to its own open slot, once, with
   a value of the declared type (a wrong value still has the right type).
   Every required slot closes before its parent returns.
3. The log has enough to replay every change that affects the labels. If
   only a checker bit is scored, that's fine, but private values or hidden
   random steps must leave the later record distinguishable wherever the
   trees differ.

Without ownership, two symmetric unlogged callees can give the same record
for different trees, and no rule can pick the right one. So ownership is
logged, never inferred.

A compact fill contributes its own unit's label, not its expansion's.
Treating a compact answer as having exercised the expansion's units needs a
stated model (C2c below).

### When a problem's requirements are fixed (C1, constancy)

A problem has one requirement set only if its admissible routes agree. The
check: walk every route through the interface's state graph carrying the set
of units used so far (pairs of state and accumulated set; this terminates
even with cycles). At the accepting ends, the **intersection** of the sets is
the units the problem forces and the **union** is the units it can cover.
If they differ, the problem has no single K(q), and reading the intended
script gives only that script's set. To claim constancy for wrong attempts
too, compare all ends, not just accepting ones.

### When the success probability is a product of recalls (C1b)

Note 15's component law (pass = g + (1−s−g)·∏R_u over K) holds for a
composite for every recall vector **exactly when** the pass probability,
computed with each unit either fully available or fully missing, equals one
value whenever all of K is available and another single value whenever any
unit of K is missing. That is a finite check: fill in the pass table at the
corners and compare. A sufficient design contract that passes it at every
depth:

- each child's noiseless verdict is the conjunction of the units it needs,
  and the parent's is the conjunction of its children's verdicts and its own
  units;
- every correct value a child can return leads to the same acceptance rule
  for the rest of the item (or at least the same pass probability);
- noise sits in one place, the root's false-pass and false-fail rates.
  Independent slips that can only spoil a correct pass on a fixed route can
  be folded into the success rate.

Three ways to break it, all of which a builder can create by accident:

- **Children with their own guess rates.** Two children each correct with
  probability (1+R)/2 (a guessable child) do not compose into the product
  law, even if fully independent.
- **Fresh retrieval of the same unit twice.** If the same unit is used twice
  and each use can fail independently, the law has R², not R. Whether the
  model shares one availability per attempt or draws fresh ones must be
  declared; it isn't determined by the per-use laws.
- **A correct value that skips a later unit.** If one correct child value
  makes a later hole unnecessary and another doesn't, the item's law is a
  mixture, not a product. Score such an item by summing over the routes the
  actual values lead to; don't condition on the units the player happened to
  use, because which ones they used depends on how they did.

### Checking the floor (C1c)

The floor rule (§1) is checked over an audited list of primitive effects.
Every automatic effect must be a floor effect, and every unit effect must
come from exactly one player commit. The check covers **guards, menu
construction, previews, checkers and call/return glue**, not only move
bodies: a menu that only offers the right answer, or a preview that shows
the result of a still-open decision, performs the decision. Scoring a
committed answer may look at its correctness; deciding or supplying an open
move may not. For a decision unit, the choice must have a real wrong
alternative and must not already disclose the answer. Lessons and tests get
the same pre-commit checks.

If each interface passes, any composition of them passes (induction over
transitions, including glue), so the check is local. It needs faithful
effect declarations: no general checker can verify arbitrary code, because
that would decide halting. Recheck callers when the unit list or floor
changes.

### Choosing the form while the item runs (C2)

Fix which units the decision is about **before** choosing forms; otherwise a
policy can make its own gate easier by picking a form that exercises fewer
units. Then choose compact or expanded (or split or joint) at each hole by
the item-level recursion in theory/25 C2a: minimize expected decision error
at the end (gate: probability of misjudging "all target units above
threshold"; diagnosis: probability of naming the wrong weakest unit) plus a
price per minute, over the posterior on all the item's units. The designer
must supply each observation's law, including what a slip produces and what
a compact answer reveals.

A rule that looks only at the hole (its own prior, laws, time and slip)
cannot be optimal in general: theory/25 builds a two-unit example where the
best hole-only rule loses a fixed amount, because whether to expand depends
on what an earlier move revealed about another unit. So the form choice
belongs to the item, not the hole.

When it's unclear whether a compact answer exercises the expansion's units
or a compiled unit of its own, carry both models in the posterior and update
them together. A choice is safe for every prior weight on the two models
when its first action lies on the lower envelope of complete plans across
the whole weight range (theory/25 C2c gives the test).

### Which wrong options a menu offers (C3)

§5's rule ("choices must offer wrong options") stands, and C3 says how many
and which:

- The designer states how players respond to each menu (what someone who
  wants an answer that isn't shown does), for the competent player and for
  each error type. An unrestricted answer distribution doesn't determine it.
- **Coverage first.** If the unit is a per-move applicability decision, the
  menu keeps at least one live option per detector the decision needs. If it
  is a discrimination between confusable moves, the menu keeps both ends of
  every pair the decision must separate (only the pairs with the correct
  move, if only those compete). A sole legal option, or a cue that solves
  the choice, removes the decision.
- **Then information.** Among menus that contain the correct move and the
  required coverage, and fit the size and search budget, choose by expected
  information about the target (mastery, error type, or both) minus a price
  for search, by enumeration. Bigger is not always better: a smaller menu can
  separate error types that a bigger one lets collapse onto one common
  answer. Offering the whole grammar is optimal only when no smaller feasible
  menu beats it.
- **Comparing items with different menus.** Update the same latent state
  with each item's own menu-conditioned likelihood. With calibrated guess
  and slip rates for a menu, (pass − g)/(1 − s − g) is an unbiased recall
  score. Without calibration, items are comparable only if the whole response
  channel (options, protocol, search conditions) is held fixed. An m-option
  menu has a 1/m guess floor before anything else.

### After a wrong value; uncovered branches; previews (C4)

- **Carry forward and score the state the player reached.** The likelihood of
  an attempt is the forward product of each move's probability given the
  state that player actually reached, not a sum of local right/wrong bits.
- **An uncovered branch** (a wrong value led into a hole for a unit not yet
  taught) is handled by ending scoring at the move that triggered it,
  keeping the probability of reaching it, i.e. summing over every record the
  branch could have produced. Dropping those attempts from the data biases
  the earlier units. Censoring doesn't fix coverage: if the item must stay
  covered, the gate design has to end the branch before the uncovered demand
  or use another row.
- **Previews.** A preview lets the player explore without committing, so it
  changes which routes are affordable. A unit is forced, with previews, when
  the cheapest successful route avoiding it costs more than the preview
  budget while the cheapest route overall fits (shortest paths on the
  explore-and-commit graph). Previews can make a unit avoidable; they can't
  make an optional unit compulsory. If hovering is logged, it is evidence
  only through a stated search model.

### Corrections (C5)

- **Where to start.** Moves that don't interact can be reordered, so "where
  the player left the reference solution" can be a set of points, not one.
  Resume from the largest prefixes that are compatible with some valid
  method after such reordering. Two moves count as independent only if
  swapping them leaves labels, verdicts, outputs and attachments unchanged.
- **Which reference.** The solution with the longest match to the player's
  work and the one cheapest to repair from their state can differ. Choose by
  repair cost (theory/25 C5b gives it), not by longest match.
- **Which steps to explain.** Mark as instructional every step whose scope
  contains the diagnosed unit, at all its occurrences, plus the earlier
  steps the explanation needs. For each optional step, direct it only when
  directing it costs less than leaving it unaided, given the probability
  the player gets it right and the cost of failing (theory/25 C5c).

### Fast guides (C6)

- "Unaided" means the commit wins the race against the reveal. A move under
  way at the reveal is cancelled or counted by a declared tie convention.
  Failures to commit before the reveal are data too, not missing.
- Calibrating reading and motor speed is needed but not enough: latency can
  mimic recall, so unaided evidence enters as a likelihood with a stated
  time model. There is no universal best delay: choose it per step by
  enumerating the allowed delays and maximizing expected information about
  the target minus a price on waiting time (theory/25 C6b), and state which
  waiting is charged (only players who end up directed, or everyone), since
  that changes the answer.
- Each action the evidence could trigger (shorten the lesson, advance the
  gate, skip a review) has its own threshold, of the form "act if the cost
  of acting wrongly times its probability is below the cost of not acting
  times its probability". Skipping a review additionally needs a retention
  model.
- Certification still needs a scored gate row. A guide step can serve as a
  gate row only under the gate protocol: the player's unaided first decision
  is scored before any direction appears. A move made after a highlight is
  prompted imitation, not a decision.

### Per-skill blame (C7)

- **Time is exclusive per node.** The parent's clock stops while a child is
  open. Time that can still leak across nodes (planning a child during the
  parent's pause) is modelled as a leakage row, with a stated time model.
- **Identifiability is a rank check.** Per-unit effects can be separated
  exactly when the stacked design (which units each observed interval and
  outcome loads on, plus the player's general speed) has no feasible nonzero
  difference in its null space. If two units always appear together in the
  same way, no amount of data separates them; change the item set.
- **Joint beliefs.** A compact failure is correlated evidence about every
  unit it might hide; carry the joint posterior, not independent per-unit
  updates. A censored opportunity the player reached is data; a step never
  executed is not. Shared intervals are counted once.
- **Slow but right** is weighed by a Bayes factor: correctness ratio times
  time ratio under the time model.
- **How much the tree is worth.** Full per-unit information ≥ the call tree
  ≥ whole-problem pass/fail for the scheduler only when the coarser record
  can be simulated from the finer one. Depth or the share of compact fills
  alone guarantee nothing about the gap; the bounds in theory/25 C7c depend
  on the missing decision-relevant information. A scheduler result proved
  with full information carries over to the tree only if the tree determines
  the optimal action; otherwise plan on the posterior and accept a loss term.

## Settled with the project lead

1. Supplied work (a worked step shown as given) appears only in lessons'
   worked examples, never in gate or target rows. Yes (2026-11-24), and it
   is delivered through the annotated-solution guide of §8.
