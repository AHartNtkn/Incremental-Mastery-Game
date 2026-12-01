# Open questions: the inputs the construction procedure takes on trust

Resolved in [Choosing the inputs to the skill-graph procedure](26-procedure-inputs-resolution.md).

Questions posed 2026-11-24. Following the rule in
[decisions](../../decisions.md) (2026-11-24, research asks are about procedure
only): these questions are about the general procedure of
[note 15 §7.9](../15-skill-structure-formulation.md#79-rules-from-the-first-trial-run),
contain no subject content, and ask for no learner data. Each asks for a
rule the builder can apply alone.

The procedure now turns every choice into a computation *given* certain
inputs: a prior over learning gates, a typing vocabulary, unlock rules for
tools, a target distribution, and a learner search policy. Building a first
batch showed that these inputs carry most of the remaining judgment.

### Q1. A gate prior from no data

Under formats that allow any step to be supplied, the requirement order is
empty (note 22, T1), so every edge of the common DAG comes from the gate
prior of §7.9 item 2. Give a rule that produces this prior from the traces
and the response model alone, or prove that no trace-only rule can be
better than a stated default (for instance the uniform prior, or the prior
that makes each candidate gate as likely as its implied requirement in
whole problems). Say what loss the default incurs in the worst case.

### Q2. When the best DAG is flat

With a gate prior p_e, costs d_e for a spurious edge and f_e for a missing
gate, and delay costs that compose along paths, characterize when the
optimal common DAG has no edges at all, and when it has a nontrivial
structure. A game needs some unlock structure for reasons outside learning
(a sense of progression); if that is imposed as a constraint (for example
at most k atoms available at once), give the minimum-cost DAG under it.

### Q3. A controlled vocabulary for step keys

The typing key uses a conclusion predicate and a rule field. Decisions and
recognitions have no natural conclusion, and a free-text rule field makes
key equality depend on wording. Give a key definition for choose and
recognize steps (for instance, the decision's output is the identity of the
selected rule and its input is the feature schema that settled it), and a
canonical form for the rule field such that two writers who agree on the
traces agree on the keys. If full agreement is impossible, give the coarsest
invariant on which they must agree.

### Q4. Pricing tool unlocks

When a derived move becomes available as a single tool changes the traces
of every later problem. Given the costs of §7.9 items 2 and 4, give the
optimal unlock time for a tool (as a function of how often later problems
use it and the practice the inline route provides), and say whether a
common unlock rule for all players has a bounded price against each
player's own.

### Q5. Writing a target distribution for "new problems"

When the target includes problems nobody has written, the procedure needs a
generator, and the generator's scope is the target. Give a construction of
a generator from a finite set of declared configuration types and goal
types, with a proof that its decision vocabulary under the typing key is
finite, and a sampling rule that certifies coverage of the generator's
decision types (in the style of note 20 R6's sampling bound).

### Q6. A default search policy

The response law for problems solved by search needs the probability K_b
that a learner's search finds a solution within budget. Before data, state
a default search policy (for example, breadth-first over recalled moves with
a fixed branching order) and give K_b for it, so that pass ceilings and
budgets are computable. Bound how wrong the derived budgets can be if the
true policy differs within a stated class.

### Q7. Graded recognition before data

A recognition step can be posed at any level of distraction. Before data,
should it be one type, one type per level, or a type plus an extra unit for
distraction? Give the choice that minimizes worst-case teaching cost over
the models of §7.9 item 10, and the number of levels worth separating.
