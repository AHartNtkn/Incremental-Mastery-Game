# Working in this repo

**Read [`UNDERSTANDING.md`](UNDERSTANDING.md) before any work.** It is
Anthony's confirmed statement of what this project is and how to work on
it, and it overrides any conflicting instruction below.

An incremental game whose growth is driven by real mastery learning. Claude
owns this repo's contents: commit and push straight to `main`, no pull
requests, no asking Anthony for permission to change it.

Read this file before any work. It does not replace the governing
documents. It tells you which ones govern your task and how to follow them.

## The binding rules

These come from [`docs/decisions.md`](docs/decisions.md) (2026-11-25
entries unless dated otherwise). The decision text is the authority; this
is a pointer to it.

1. **Research, procedures and decisions are binding.** Find what governs a
   piece of work and follow it exactly. Never substitute a shortcut, a
   familiar convention or an invention, however standard it is elsewhere.
2. **The standard is objective correctness, reached through
   mathematics; theory is a standing research programme that Claude runs**
   (decision 2026-12-01 "Rule 2 restated from UNDERSTANDING.md §2 and §3").
   "There's an objectively correct way to set up a mastery learning
   system", and it "should be derivable from an appropriate mathematical
   formulation of the problem" (Anthony, 2026-11-23). The same standard
   holds everywhere, process design included. When nothing settles a
   question, or the governing text is unclear or contradicts itself, treat
   it as a research question and work toward an objective answer by
   default. Do not ask Anthony to rule on it; he has no special authority
   on what the right answer is ("I have no authority here... I don't know
   the answer to any of these questions", 2026-11-25). Never ask him for
   permission to do the right thing.
   `docs/theory/` is where the mathematical theory needed for any part of
   the project is developed, and the outbox where well-defined problems go
   to the outside researchers and where their answers are posted. Always
   be actively searching for "ambitious research questions whose solutions
   would reduce ambiguity for any part of the project. It's not for
   getting unstuck, its for making things absolutely perfect when it's not
   clear what perfection looks like yet" (2026-11-30). Ask "the most
   ambitious/ideally resolvable conjecture that would most benefit the
   project" (2026-11-23), not the most optimistic one. An ask is
   well-defined enough that any answer is useful, is built by
   `procedure/ask.py`, and asks for procedure only (rule 9); write it and
   say it is there. Orchestrate the research as a programme of many notes,
   not one note at a time (2026-11-30). How the AI work is coordinated is
   itself such a programme for the researchers ([note 92](docs/theory/92-coordination-research-program-resolution.md)).
   Keep the standing search in [`docs/research-candidates.md`](docs/research-candidates.md).
   Theory was never a rulebook: operating rules don't belong in notes
   (2026-11-30). The finished mastery, credit-assignment and scheduling
   research is a result to build on, not the project's ongoing
   description ([`UNDERSTANDING.md`](UNDERSTANDING.md) §3).
   See [How to settle an open question](#how-to-settle-an-open-question).
3. **Done means the governing procedure produced the work** and the work
   was checked against the governing documents. Passing your own checks is
   not done: certification against a hand-written list certifies the list.
   Each review round of a theory note is read by two independent reviewer
   threads, and passes only when both report nothing (decision 2026-11-30
   "Two independent reviewers read each review round of a theory note
   (note 96, note 92 C2)").
4. **Skills come only from procedure P** (P §7.3, in the order of
   work of §7.16) run on stored, step-checked worked solutions of sampled
   problems. Never from topic lists, standards, syllabus headings, chapter
   names or your own sense of what the topics are.
   `procedure/construct.py` derives the units from the stored traces;
   `procedure/check.py` reproduces that construction.
5. **Problems are hands-on tasks in the game's interfaces, not textbook
   exercises with an answer field.** Source exercises only estimate the
   target distribution (P §7.2). Construct tasks using the
   rules of P §7.18 (from the
   [resolution of problem 38](docs/theory/38-hands-on-task-resolution.md)).
   Which steps are typed is decided there by evidence, never declared.
   A look that finds a step's template wrong prompts a reading of the
   family's source for the step's assessed act, and only a stated act
   changes the selection
   ([note 86](docs/theory/86-menu-exclusions-judged-rendered-resolution.md)).
6. **The worked solution comes first.** The stored trace (every step a
   learner takes, with inputs, rule, result and reason) is the primary
   artefact. Interfaces are derived from it, never the reverse. An
   answer-only step ("Write 66.") cannot be stored.
7. **The DAG is fixed up front from content analysis.** One DAG for
   everyone; learner data never add, remove or reorder an edge. Edges are
   containment in execution only (P §7.13); there is no other kind
   of edge. One new unit per lesson.
8. **Interfaces never perform a step that is a skill** (2026-11-24). The
   player commits every step, base steps included.
9. **Research asks are about procedure only** (2026-11-24): no subject
   content, no learner data or experiments, phrased so the answer is a rule
   Claude can apply alone. Write them straight into `docs/theory/` at the
   next free number and say they are there; do not ask whether to send.
10. **Anthony is the future Euclid learner.** Reports to him carry process,
    procedure and numbers only: no Book I theorems, constructions, proof
    strategies or problem content. He does not review or playtest Book I
    content. Subject specifics live beside the content, not in `docs/`.
11. **Research asks are constructed, not checked**
    ([`docs/research-asks.md`](docs/research-asks.md), 2026-11-26). Build
    an ask by steps A1–A9, each producing the artefact the next one reads,
    and write the questions last:
    - start from a place where it is not yet clear what optimal is, pending
      or already running, its options and its status quo, and take the one
      whose answer would most benefit the project;
    - fix every input from a source, which stops the ask while any input
      (objective, premise, parameter) is still open;
    - build the domain from reachable states of named instances, including
      the operating point where the game runs;
    - evaluate every option yourself first, which stops the ask if the
      objective is infinite or ties there, or if the derivation already
      decides;
    - name one unknown for each unseparated comparison, with a cut derived
      from that comparison or one proposition, and its terms quoted from
      their sources;
    - derive the outcome table, with a "not determined" row and labelled
      no-decision rows;
    - write each question from one unknown;
    - have the rendered draft read by two independent readers, and send
      it only when both report nothing (`ask.py review`; note 105 R8).

    Committing sends the ask and freezes it. When an answer shows an ask
    was ill-posed, amend the step that let it through, in the same commit
    that grades the ask in
    [`docs/reviews/research-question-quality.md`](docs/reviews/research-question-quality.md).
    `procedure/check_ask.py` only shows that the construction's trail is
    present. It cannot judge the steps, and editing it to pass is a
    decision that needs a `decisions.md` entry.
12. **Construct, don't check** (2026-11-26,
    [note 56](docs/theory/56-correct-by-construction-resolution.md)).
    Make every artefact by a construction whose steps give its property:
    a value the procedure determines (a step's result, B, the atoms, the
    anchors, the selected template, a certificate's parameter set, an
    item's interface) is computed by the one function that implements its
    rule (`procedure/construct.py`, the subject step builders,
    `interfaces/src/engine/compile.ts`) and never typed by hand; only
    chosen inputs (sampled items, taught methods, reasons, sourced
    conventions, proofs) are written. A construction refuses bad inputs
    instead of writing a failing artefact. A check stays only as a
    reproduction of a construction, an independent oracle (a family's ✓),
    or judgment and proof that no function can decide, and the commit
    that adds one says which and why. Checks do not constrain their own
    editing, and neither do constructors: a refusal or failure is fixed in
    the inputs, and changing a constructor, check, test or gate needs a
    `decisions.md` entry naming the rule it implements, never "to make it
    pass". That clause is enforced by the kernel licence of rule 13.
13. **Tools are the only write path** (2026-11-26,
    [note 66](docs/theory/66-tools-as-the-only-write-path-resolution.md)).
    Start every piece of subject work with
    `python3 procedure/pipeline.py status <subject>`: it shows the order
    of work, where each stage stands and the next command. Derived
    artefacts (bank traces, split, anchors, translation records,
    certificates, items, the DAG) are written only by
    `python3 procedure/pipeline.py run <subject> <stage>`, which records
    their provenance in the subject's `ledger.json`; change their inputs,
    never the outputs. A stage with no tool yet means build the tool and
    declare it in `pipeline.json`, never write its outputs by hand.
    Reviews are recorded with `pipeline.py review` (bound to the reviewed
    outputs), and a tool's review with `pipeline.py review-tool`. Research
    asks are built with `procedure/ask.py`, sent with `ask.py send` and
    graded with `ask.py grade`; other theory notes are numbered by
    `procedure/note.py new`; decisions are entered by
    `procedure/decide.py add`, which writes the banner on what they
    supersede. A file listed in `procedure/kernel.json`
    (constructors, checks, tests, gates, productions, pipelines, the
    guard, the verifier) is changed only by a commit that licenses it
    (note 115 R7): the commit adds a `decisions.md` entry that names the
    file on its **Licenses:** line (`decide.py add --licenses`), or, when
    the change only brings the file into line with the text of an existing
    entry that already licenses it, its message cites that entry with a
    line `Licensed-by: <heading>` (note 87 R3; a subject file may also cite
    a review or a theory note). Nothing is stamped or blessed: the
    commit-msg hook and the push gate check the change and its message.
    `procedure/kernel.json` itself is edited by hand under the same rule. Git hooks in `procedure/githooks`
    (installed by any procedure tool) refuse a commit or merge whose
    staged tree HEAD's `procedure/verify.py` rejects, and a push that the
    remote's verifier rejects; the edit guard (`.claude/settings.json`)
    refuses hand edits of derived files in sessions started in the repo.
    Never work around either with a shell write or `--no-verify`; if a
    gate is wrong, that is a kernel change with a decision.
14. **Change the workflow by its own procedure** (2026-11-26,
    [`docs/workflow-correction.md`](docs/workflow-correction.md)). Before
    changing a stage, tool, constructor, check, gate, the guard, the
    verifier, a rule here or the research-ask construction, read
    workflow-correction.md and follow its eight steps: measure the defect
    first, implement a governing rule, change the tool (any thread may:
    run its tests and tell its last builder in
    [`procedure/owners.json`](procedure/owners.json) if that thread is
    active; a different thread reviews; decision 2026-11-30 "Any thread
    may change a tool (note 92 C4)"), make one object both
    guide and refuse, put the tool on the path and migrate the work in
    flight, state what it cannot enforce, and grade the change later in
    `docs/reviews/workflow-changes.md`.
15. **No backwards compatibility** (2026-11-26, Anthony's standing rule,
    until the game is more or less final). A mechanic change assumes every
    town is deleted and play starts from scratch. Never write save
    migration or conversion, save version fields or checks, legacy
    fallbacks for an older save shape, or tests for them; change the state
    and let old towns be erased. Content growth (new DAG nodes, items,
    buildings) keeps a town's progress because the design is data-driven:
    the save holds only progress keyed by ids and the content is read from
    the package on load, so no code handles that case either. This holds
    only for growth that keeps every existing node id, unit id and node's
    components: a rename or re-split of the DAG is a mechanic change and
    needs a new town. Keep it data-driven: put nothing in the save that can
    be derived from the content, except the current day's plan (`day`),
    which fixes the day's work and is replanned each day.

16. **No byte-for-byte checks** (decision 2026-12-01). No check compares
    bytes for identity, directly or through a stored digest of them: no
    content hashes compared later, no rebuild compared byte for byte, no
    test asserting two files are byte-identical. The question a check has
    to answer is whether something that affects a result changed; byte
    identity stands in for it badly (a comment, a reformat or a fresh clone
    recomputes everything), guards only against hand edits the guard
    already refuses, and costs real compute and review time, while git
    already records what changed. Whether something is stale or may be
    reused is decided by git and by what affects results. More generally,
    a check whose cost is real and whose verdict decides nothing that
    matters is waste: find it and remove it without being told. The same
    goes for invalidation: nothing is stamped to be renewed, and no record
    is voided by its format (note 115 R7, R8). Reuse an output while
    nothing it depends on changed, rerun it when something did. Decision
    2026-12-01 "No byte-for-byte checks"; the checks still in the tools are
    being replaced one by one ([note 115](docs/theory/115-staleness-without-byte-checks-resolution.md)).
    Add none.

## Find what governs your task

Before starting, read every document in the row for your task, then the
decisions in `docs/decisions.md` that mention it. Struck text (`~~…~~`)
and "Superseded" banners mark what no longer applies; follow the pointer.

| Task | Governing documents | Open questions you must not settle by invention |
|---|---|---|
| Identify a subject's skills, build its DAG | [Note 66](docs/theory/66-tools-as-the-only-write-path-resolution.md) ([`procedure/pipeline.py`](procedure/pipeline.py), the subject's `pipeline.json`); [note 56](docs/theory/56-correct-by-construction-resolution.md) (constructions, [`procedure/construct.py`](procedure/construct.py)); [P §7](procedure/P.md#7-identifying-the-skills-and-their-grain) ([§7.3](procedure/P.md#73-the-procedure) procedure, [§7.16](procedure/P.md#716-the-worked-solution-comes-first-rules-from-the-answer-only-guides) order of work and rules 1–13, [§7.9](procedure/P.md#79-rules-from-the-first-trial-run), [§7.10](procedure/P.md#710-rules-for-the-inputs-the-procedure-takes-on-trust), [§7.11](procedure/P.md#711-rules-for-gates-generators-and-ties), [§7.12](procedure/P.md#712-rules-for-pricing-the-dag-decisions-forcing-with-coupled-givens-and-readings), [§7.13](procedure/P.md#713-edges-are-containment-in-execution), [§7.14](procedure/P.md#714-choosing-the-gates-and-what-a-gate-certifies), [§7.15](procedure/P.md#715-rules-from-the-first-independent-review) rules, [§7.17](procedure/P.md#717-three-conflicts-in-this-section-resolved-2026-11-25) conflict resolutions, [§7.18](procedure/P.md#718-from-a-sampled-family-to-a-hands-on-item-rules-from-note-38) translation into hands-on items); [`procedure/README.md`](procedure/README.md); notes [38](docs/theory/38-hands-on-task-resolution.md) (tasks), [39](docs/theory/39-sampling-the-domain-resolution.md) (sampling the domain), [43](docs/theory/43-declaring-the-base-resolution.md) (the base); decisions of 2026-11-25 [The DAG is fixed up front from content analysis](docs/decisions.md#2026-11-25-the-dag-is-fixed-up-front-from-content-analysis), [Edges are containment in execution](docs/decisions.md#2026-11-25-edges-are-containment-in-execution), [Only containment edges exist](docs/decisions.md#2026-11-25-only-containment-edges-exist), [One new unit per lesson](docs/decisions.md#2026-11-25-one-new-unit-per-lesson-review-recommendations-decided), [The worked solution comes first](docs/decisions.md#2026-11-25-the-worked-solution-comes-first), [Research, procedures and decisions are binding](docs/decisions.md#2026-11-25-research-procedures-and-decisions-are-binding), [Skills come only from procedure P](docs/decisions.md#2026-11-25-skills-come-only-from-procedure-p-problems-are-hands-on-tasks) | — |
| Sample the domain | [Note 39](docs/theory/39-sampling-the-domain-resolution.md) (S1–S5); [note 50](docs/theory/50-sampling-from-historical-papers-resolution.md) (H1–H4, historical papers); [P §7.2](procedure/P.md#72-what-is-given-the-domain-as-a-problem-distribution); for grade 4, [`content/grade4/DOMAIN.md`](content/grade4/DOMAIN.md); for Book I, [`content/euclid-book1/DOMAIN.md`](content/euclid-book1/DOMAIN.md) | — |
| Write worked solutions (traces) | [P §7.16](procedure/P.md#716-the-worked-solution-comes-first-rules-from-the-answer-only-guides) rules 1–3, 8–12; [`procedure/README.md`](procedure/README.md) (step format) | — |
| Choose gates, generators, pricing of open choices | Note 15 [§7.11](procedure/P.md#711-rules-for-gates-generators-and-ties), [§7.12](procedure/P.md#712-rules-for-pricing-the-dag-decisions-forcing-with-coupled-givens-and-readings), [§7.13](procedure/P.md#713-edges-are-containment-in-execution), [§7.14](procedure/P.md#714-choosing-the-gates-and-what-a-gate-certifies), [§7.15](procedure/P.md#715-rules-from-the-first-independent-review) (notes [28](docs/theory/28-gates-generators-ties-resolution.md), [31](docs/theory/31-scale-delays-decisions-resolution.md), [32](docs/theory/32-rigid-realization-resolution.md), [34](docs/theory/34-content-blind-pricing-resolution.md), [35](docs/theory/35-containment-gate-resolution.md), [37](docs/theory/37-certifying-route-sets-resolution.md)) | — |
| Build a teaching interface or skill module | [Note 66](docs/theory/66-tools-as-the-only-write-path-resolution.md) (the `interfaces` stage); [note 56 §4](docs/theory/56-correct-by-construction-resolution.md#4-interfaces-compiled-from-the-traces) (items are compiled, [`interfaces/src/engine/compile.ts`](interfaces/src/engine/compile.ts)); [P §7.16](procedure/P.md#716-the-worked-solution-comes-first-rules-from-the-answer-only-guides) rules 4–6, 13; brainstorm 08 [§2](docs/brainstorm/08-building-teaching-interfaces.md#2-the-skill-module-contract), [§3](docs/brainstorm/08-building-teaching-interfaces.md#3-how-problems-annotations-and-the-registry-link), [§4](docs/brainstorm/08-building-teaching-interfaces.md#4-automated-gates), [§5](docs/brainstorm/08-building-teaching-interfaces.md#5-independent-review-and-playtest) as amended by its banner (in [§0](docs/brainstorm/08-building-teaching-interfaces.md#0-short-answer)); [brainstorm 07](docs/brainstorm/07-composing-skill-interfaces.md); [note 25](docs/theory/25-interface-composition-resolution.md) (adopted in [decision 2026-11-24 “Rules for composed skill tests (theory/25)”](docs/decisions.md#2026-11-24-rules-for-composed-skill-tests-theory25)); [`interfaces/README.md`](interfaces/README.md) | — |
| Turn sampled problems into game tasks | Decision [“Skills come only from procedure P; problems are hands-on tasks”](docs/decisions.md#2026-11-25-skills-come-only-from-procedure-p-problems-are-hands-on-tasks); [P §7.18](procedure/P.md#718-from-a-sampled-family-to-a-hands-on-item-rules-from-note-38) (rules from the [resolution of problem 38](docs/theory/38-hands-on-task-resolution.md), which holds the exact tests); [`procedure/README.md`](procedure/README.md#what-every-subject-must-store) step 5 | — |
| Scheduler, memory model, lesson offers | Notes [01](docs/theory/01-formulation.md), [09](docs/theory/09-status-after-three-rounds.md), [10](docs/theory/10-simulation-results.md), [46](docs/theory/46-the-learning-objective.md) (objective), [47](docs/theory/47-lesson-menu-size.md) (lesson offer) and the resolutions of [41](docs/theory/41-learned-unit-value-resolution.md) (value), [42](docs/theory/42-pass-rules-resolution.md) (pass rules) and [44](docs/theory/44-standard-durations-resolution.md) (durations); decision [“The scheduler is derived”](docs/decisions.md#2026-11-24-the-scheduler-is-derived-not-copied-from-math-academy); [`game/src/core/`](game/src/core/) | [48](docs/theory/48-bias-terminal-value-resolution.md) governs the singleton. [49](docs/theory/49-planner-certificates-and-quitting-resolution.md) gives the high-budget continuation, low-budget maintenance rule, day-log guarantees and class-wide quitting result. 49 is answered ([decision 2026-11-26 “Problem 49 answered”](docs/decisions.md#2026-11-26-problem-49-answered-the-high-budget-planner-row-applies-q2b-selects-note-46-quitting-stays-as-applied)): above the hold budget the planner scores leaves with the certified prefix midpoint, with no discount there (implemented in [`game/src/core/prefix.ts`](game/src/core/prefix.ts)). Below it, when every lesson fits, [note 75](docs/theory/75-planner-objective-below-hold-resolution.md) governs: rollouts are scored undiscounted with the basket rule's relative value at the leaf (implemented in [`game/src/core/relative-value.ts`](game/src/core/relative-value.ts); the day log stays on the gain bound until a certified error for that value exists). The discount stays provisional only below B_lesson. Attainment of the maximum bias is open and decides nothing. |
| Economy and pacing | Notes [11](docs/theory/11-open-problem-economy-pacing.md), [12](docs/theory/12-economy-pacing-resolution.md), [13](docs/theory/13-performance-currencies-harvest.md), [14](docs/theory/14-economy-status.md); decisions on [income](docs/decisions.md#2026-11-24-income-is-a-capped-harvest-funded-by-study), [completion](docs/decisions.md#2026-11-24-finishing-a-construction-frees-resources-for-the-next), [failed lessons](docs/decisions.md#2026-11-24-failed-lessons-earn-no-harvest-credit); notes [76](docs/theory/76-side-currency-gated-by-learning-resolution.md), [82](docs/theory/82-side-currency-incentives-resolution.md) and [85](docs/theory/85-coin-parameters-from-the-balance-objective-resolution.md) for the second currency (note 85's Rules S, B, M and k*, [decision 2026-11-26 “Coin levels per building, priced on the reference path, and puzzle bonuses summed”](docs/decisions.md#2026-11-26-coin-levels-per-building-priced-on-the-reference-path-and-puzzle-bonuses-summed)) | [Note 14](docs/theory/14-economy-status.md#still-open)'s ungameable-pacing question (unposed until a playtest). [Note 88 §4](docs/theory/88-puzzle-budget-and-monument-sizes-resolution.md#4-anthonys-three-rules-2026-11-27-0020) computes the puzzle budget and k from Anthony's 2026-11-27 rules ([decision 2026-11-27 “Coin budget and level factor from the completion, leave-one-out and balance rules”](docs/decisions.md#2026-11-27-coin-budget-and-level-factor-from-the-completion-leave-one-out-and-balance-rules); δ₊ = 7 days sourced from him); twelve levels per building are content and their spacing d is computed ([§4b](docs/theory/88-puzzle-budget-and-monument-sizes-resolution.md#4b-a-fixed-number-of-levels-2026-11-27-0033)); monuments hold one puzzle each and cost the reference's base coins over the return after their opening, more than a level and at most one session's earnings for players whose puzzle bonus makes up their level lag (non-puzzlers need about 1.3 sessions; [§4c](docs/theory/88-puzzle-budget-and-monument-sizes-resolution.md#4c-one-puzzle-per-monument-2026-11-27-0042) Rule M″, Anthony 01:09); open: the tail's length if content makes the rules infeasible ([§4a](docs/theory/88-puzzle-budget-and-monument-sizes-resolution.md#4a-anthonys-answer-2026-11-27-0031)); never typed as stand-ins. Every other coin value is computed from the reference path, which [note 90](docs/theory/90-reference-path-member-resolution.md) Rule R defines and the stage `game/reference-path` ([`game/pipeline.json`](game/pipeline.json)) writes |
| What the player sees, any player-facing text | [`docs/vision/gameplay-in-anthonys-words.md`](docs/vision/gameplay-in-anthonys-words.md), [`docs/vision/writing-style-references.md`](docs/vision/writing-style-references.md), [brainstorm 09](docs/brainstorm/09-the-screen.md), [`docs/principles.md`](docs/principles.md) | — |
| Game prototype code | [`game/README.md`](game/README.md) (its "choices made here" are labelled stopgaps, not derivations) plus the rows above | — |
| Write a research ask (an open problem for the researchers) | [`docs/research-asks.md`](docs/research-asks.md) (the construction A1–A9, the note's sections, what it guarantees), built with [`procedure/ask.py`](procedure/ask.py) ([note 66 §5](docs/theory/66-tools-as-the-only-write-path-resolution.md#5-research-asks-a-tool-for-a1a7)); decisions [“Research asks are about procedure only”](docs/decisions.md#2026-11-24-research-asks-are-about-procedure-only), [“Research questions go straight into the docs”](docs/decisions.md#2026-11-24-research-questions-go-straight-into-the-docs) and [“Research asks are constructed, not checked”](docs/decisions.md#2026-11-26-research-asks-are-constructed-not-checked) | — |
| Change the workflow (a stage, tool, constructor, check, gate, guard, rule, or the ask construction) | [`docs/workflow-correction.md`](docs/workflow-correction.md) (W1–W11 and the procedure); [`procedure/owners.json`](procedure/owners.json) (each tool's files, last builder and reviewer; any thread may change a tool); [note 66](docs/theory/66-tools-as-the-only-write-path-resolution.md); note 56 [§3](docs/theory/56-correct-by-construction-resolution.md#3-what-stays-a-check-and-why), [§6](docs/theory/56-correct-by-construction-resolution.md#6-checks-constructors-and-their-editing) | — |
| Review someone else's work | The rows above for that work; [brainstorm 08 §5](docs/brainstorm/08-building-teaching-interfaces.md#5-independent-review-and-playtest) (reviewer brief) | — |

The full map of theory notes, with each one's status and what it governs,
is [`docs/theory/README.md`](docs/theory/README.md). What the research
established but the workflow does not yet enforce is
[`docs/audit-research-vs-workflow.md`](docs/audit-research-vs-workflow.md):
read its open gaps before building, because nothing will stop you from
violating them.

## How to settle an open question

1. Search the governing documents first (`docs/decisions.md`, P §7,
   the theory index). Many "open" questions are already answered in a
   later section or a resolution note.
2. If the texts conflict, settle it from the results themselves, not by
   recency, and record it where the conflict lives (as P §7.17 did),
   editing the earlier text to point at the resolution.
3. If nothing settles it, research it: create a theory note with
   `python3 procedure/note.py new <slug> --title ... --section ... --governs ...`
   (it takes the next free number and writes the index row), stating the question and working it out
   from the existing results and literature. If a well-defined question
   can clear it up, it goes to the outside researchers: build it as an
   open problem by [`docs/research-asks.md`](docs/research-asks.md) with
   `procedure/ask.py` (rule 2). Do not settle by your own design what a
   researcher can settle by a well-defined question; if it rests on
   several decisions, open a program index note (note 92 is the pattern).
4. When the result settles a rule, update the note's index row and carry the rule into
   P §7 (`procedure/P.md`), `procedure/`, or `docs/decisions.md` (`procedure/decide.py
   add`), and into
   a check where one can enforce it.

Do not stop to ask Anthony; do not pick a convention because it is
familiar.

## Order of work for a subject

From P §7.16. A run that skips or reorders these is not following P.
Each subject's `procedure/pipeline.json` declares these steps as stages,
and `python3 procedure/pipeline.py status <subject>` walks them (rule 13).

1. **Sample** the domain (note 39) into `content/<subject>/procedure/domain/`.
2. **Trace** every bank problem as a stored worked solution, step-checked,
   and have the traces reviewed (would a careful teacher accept this?).
3. **Split** and **anchor**: units are labels on trace steps.
4. **Translate** each family into hands-on items (P §7.18): publish
   the instrument conventions, choose one mode and template per step type
   by evidence, lay out the givens, certify the parameter range, select
   the build jointly; record it in `procedure/translation.json`.
5. **Interfaces**, compiled from the traces and the translation
   (`interfaces/src/engine/compile.ts`, note 56 §4), never written by hand
   and then gated.
6. **Gates**, including P, G10 trace conformance and G11 presentation
   (`npm run gates` in `interfaces/`).
7. **DAG** by containment, built only by builders that take their
   units from `construct.split` and call `procedure/guard.py` first.

`python3 procedure/check.py content/<subject>` must pass before step 4,
and `python3 procedure/check.py content/<subject> --stage translate`
before step 5 (the pipeline's `check` and `check-translate` stages).
`python3 procedure/verify.py` shows whether each stage is current (git
reports no change to its inputs since its run, by what affects results;
note 115); the commit-msg and push gates check that every kernel change is licensed.

## Status of the work

The state of every pipeline and tool is generated in
[`docs/status.md`](docs/status.md) (`python3 procedure/pipeline.py status`
prints it; note 87 R6). No status is kept by hand here or in `README.md`,
so the two cannot drift apart (decision 2026-11-30 "Packages are
installed, not tracked, and CI is split by cost").

## Repo conventions

- Layout: [`README.md`](README.md). Decisions in `docs/decisions.md`;
  theory and research in `docs/theory/` (index in its README); exploration
  in `docs/brainstorm/` (nothing there is decided unless a decision or
  note 15 adopts it); Anthony's own words in `docs/vision/`; subject
  content under `content/<subject>/`; the procedure's checks in
  `procedure/`; interfaces in `interfaces/`; the game in `game/`.
- When a new rule supersedes old text, strike or banner the old text with
  a pointer in the same commit. Never leave two live versions.
- Record decisions with `python3 procedure/decide.py add` (date, who
  decided, what, why; `--supersedes <file#heading>` writes the banner on
  the old text). Edit an entry's body by hand if needed; its heading stays.
- Commit subjects are at most 72 characters; the detail (a review's
  findings, the counts) goes in the body after a blank line. The
  `commit-msg` hook refuses a longer subject.
- `procedure/env-setup.sh` sets `pull.rebase` and installs the game's and
  the interfaces' npm packages; `node_modules/` is never tracked.
- There is no CI (decision 2026-11-30 "The push gate runs the test
  suites; there is no CI"). The pre-push hook is the gate: it runs the
  verifier and, on pushes that change code or prose the tests read, the
  Python tests and the typecheck and Vitest suites of `interfaces/` and
  `game/` (about 30 s), unless they already passed on the same code
  (decision 2026-11-30 "The push gate retries itself over a busy main and
  reads what the tests read"). Push with `python3 procedure/push.py`,
  which pulls, pushes and retries when another thread pushed first. A
  refused push is fixed, never pushed past with `--no-verify`. Nothing
  rebuilds a stage to compare it with what is stored (rule 16).
- The project folder (`/mnt/project-files/`) holds snapshots of documents
  as sent to researchers. The repo is canonical; brief from the repo.
- Other threads work in this repo at the same time: pull before you
  start, pull before you commit, and don't move files someone is editing.
- When briefing a thread, name its governing documents. When a thread
  reports, check its result against them before calling it done.
