# Does §7.16 apply as written?

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

2026-11-25. Procedure only: no subject content. Note 15 §7.16 ("the worked
solution comes first") was written the same day, and Anthony chose to
review it before anything was rebuilt on it. Under the decision of
2026-11-25 that unsettled questions are research questions, this note
checks §7.16 against the documents that govern it: the decision "The worked
solution comes first", procedure P (§7.3), the rules of §§7.9–7.15,
brainstorms 07 and 08, and the audit of 2026-11-25
([`docs/audit-research-vs-workflow.md`](../audit-research-vs-workflow.md)).

## Result

**§7.16 applies as written.** Its seven rules follow from §7.3 (step 2 asks
for "the semi-formal solution a careful teacher would write: every step a
learner actually takes, each one explicit") and from the decision that the
procedure, not the guides, must make an answer-only guide impossible. None
of the seven is contradicted by a governing text that outranks it.

**Six places are unclear or meet an older rule that points the other
way.** Read literally, two of them make rule 5 fail on interfaces the other
rules require (F1, F4), and one leaves the old answer-only trace passable
(F5). Each is settled below from the governing text, and the settled
form is added to §7.16 as rules 8–13. Rules 1–7 are unchanged.

## Findings

### F1. Compact holes against "a trace step with no commit fails"

Rule 4 says "compact holes stay compact in the interface, but the callee's
step is still on the trace". Rule 5 says "a trace step with no commit ...
fails the gate". If the callee's steps are on the caller's trace and the
hole is filled compactly, those steps have no commit, and rule 5 fails
every compact hole.

Brainstorm 07 §3 defines the two forms: *compact*, "the player gives the
output directly"; *expanded*, the player works the child's interface and
"every sub-step is observed". In both forms the callee's **result** is a
player commit. What a compact fill leaves out is the callee's internal
steps, not its result.

**Settled (rule 8).** A use of another node is one step of the caller's
trace, a *call step*: its inputs are what the caller passes, its rule is
"node u on these inputs", its result is u's output, and its reason is the
caller's reason for needing that value. The callee's own trace hangs under
the call step as its expansion. Conformance matches the call step to one
commit (the callee's result) when the item declares the compact form, and
matches the expansion's steps when it declares the expanded form (form per
item: decision of 2026-11-24, note 25 C2).

This also settles something rule 4 implies but does not state. A value a
later step uses must be the result of some step, and every step has a
commit. So a commit whose value needs a result that no commit states (a
step done "in the head" and folded into a later commit) fails
conformance: the folded step has no commit. The only exception is a
declared free reading (F2).

### F2. Base steps against free readings

Rule 3 puts every base step on the trace as a player commit. §7.12 item 8
grants "stated givens and the literal outputs of declared readers of public
cues" as free readings, and §7.15 item 6 makes the interface's direct
operations base. Read literally, rule 3 would make reading a displayed
value a commit, which no worked solution writes and §7.12 item 8 excludes.

**Settled (rule 9).** A free reading is how a displayed value becomes a
step's input. It is not a step and has no commit. A base *operation* is a
step: its result is a value that is not displayed. The test is mechanical:
a step input that is literally displayed (a given, or the output of a
declared reader) needs no step; any other input is the result of a step,
base or not, and that step is a commit.

### F3. Decisions computed from the interface's menus

§7.16 rule 4 replaced §7.15 item 8 ("a choice is a step only where the
interface poses it"). But three older rules still compute decisions from
what an interface shows: §7.12 item 3 ("skip [a choice] when the interface
supplies or fixes the option"), §7.15 item 10 ("a choice is emitted only
when that menu has two or more options") and §7.15 item 13 (rivals on the
same menu). Taken as they stand, an interface that fixes an option deletes
a decision from the trace, which is the loop rule 4 exists to break.

The menu rules themselves do not need an interface: a menu is "in-palette
productions whose output matches the goal, with type-correct accessible
bindings" (§7.12 item 3), and the palette is declared (§7.12 item 7: a
palette mask is a format operator, declared and enforced in the checker).

**Settled (rule 10).** A trace's decisions are computed when the trace is
written, by §7.12 item 3 and §7.15 items 10 and 13 applied to the item's
*declared* palette: the registered productions available to the learner,
under the item's declared mask if it has one. Nothing built later can
remove them: the interface must pose each as a commit (rule 4). An
interface that supplies or fixes the option of a trace decision fails
conformance. Supplying a decision remains allowed in lesson formats
(§7.13 item 4), never in gates or targets. Changing a mask is a format
change: the traces are recomputed before any interface is touched.

### F4. One trace, or one per method

Rule 5 speaks of "the trace" of an item. §7.11 item 9 says to keep a trace
per method for items that accept any valid answer, and brainstorm 08 §1
was written because a real interface "admits routes the author did not
think of". If an interface admits a valid method that has no stored trace,
rule 5 has nothing to match it against.

**Settled (rule 11).** An item stores one checked trace per method it
admits. Conformance holds when every admitted route matches some stored
trace (in an order that trace allows) and every stored trace is matched by
some admitted route. An admitted route that matches none fails the gate
until a trace for its method is written and passes rule 2, or the
interface is changed to refuse it. The route search of brainstorm 08 §4
therefore still runs; its job is to find untraced methods, shortcuts and
ties, never to supply a trace.

### F5. The step check verifies correctness, not grain

Rule 2 rejects a step whose rule is "the answer to this problem". It does
not reject a step that applies a real but coarse rule. A one-step trace
"perimeter: the sum of the sides, 66" records inputs, a rule and a result,
and the result follows from the inputs by the rule, so it passes rule 2.
Yet its sum is several additions, and the guide it produces is the same
answer-only guide the decision was about. The reviewer question in rule 2
would probably catch it, but by judgment, not by a check.

§7.3 already defines the grain: a trace refines a module "until a learner
can do it in one step, which is the definition of B". §7.10 item 3 already
requires every rule to be a registered production with typed ports, and
§7.11 item 3 says a composite of productions is a plan, whose selection is
one decision and whose body is its productions.

**Settled (rule 12).** Each step's rule is one registered production: a
base operation within the base's declared bounds, or one unit. A step
whose computation uses another production's result must show that result
as an earlier step (or a call step, F1). A rule that is a composite of
productions is a plan and is expanded into its steps. The step check
executes the production on the recorded inputs; it fails if the inputs are
outside the production's ports or bounds, as well as if the result
differs. The reviewer question stays as a second, independent check.

### F6. "The answer to this problem" is not defined

Rule 2 forbids a rule that is "the answer to this problem (no rule over
stated inputs)", without saying how to tell. Rule 12 settles it: a rule is
a registered production, a function of its ports. A production that takes
none of the step's inputs, or whose definition names the problem
instance, is not admissible. No separate test is needed.

### F7. Brainstorm 08 says the opposite (audit, contradiction 3)

Brainstorm 08 §0 item 1 and §1 say "the interface is the trace" and "the
trace is read off the interface, and the hand trace is a test". §7.16
rule 4 says the interface is derived from the trace. The decision of
2026-11-25 ("The worked solution comes first") adopts §7.16, decisions
outrank brainstorms, which are proposals, and the later, specific rule
governs. **Settled (rule 13):** where
brainstorm 08 makes the interface the source of a trace, §7.16 governs;
the route search keeps the role given in F4. Brainstorm 08 gets a
pointer at both places.

## Two dependencies, not defects

- **Problems to tasks.** Rule 4 says each step is a commit "made on the
  step's inputs as the interface lays them out". How a sampled problem's
  givens become objects to lay out is open problem
  [note 38](38-open-problem-hands-on-tasks.md). §7.16 constrains its answer
  (one commit per trace step, decisions posed, base steps shown) but does
  not depend on it for the first steps of the order of work. Sample, trace,
  split and anchor can follow §7.16 now; interfaces wait for note 38.
- **Code.** The audit found no stored trace format, no step check and no
  G10 in the gate runner. That is implementation, not a question about
  the text; it is the first engineering work of any rebuild under §7.16.

## Checked and found consistent

Rule 7 with §7.14 item 1 (smallest gate picks the problem, not the
method); rule 6 with the 2026-11-24 decision that base steps may be
non-instructional in the guide; rule 3 with §7.15 item 6 (base is
performed by the player); rule 1's unit labels with §7.10 item 3 (keys
from a published signature); the order of work with §7.13 (whole-problem
gates) and §7.9 item 1. Not checked here: the contradictions of the audit
that do not involve §7.16 (edge choice in §7.3 step 4, co-occurrence
merging in step 3, data and the DAG in §9).
