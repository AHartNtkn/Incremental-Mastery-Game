# 56. Correct by construction: which checks become constructions

**Status:** resolution (Claude, 2026-11-26). Carried into
the decisions log (removed 2026-12-08; see git history)` (removed 2026-12-08; see git history) ("The workflow is correct by
construction"), rule 12 of [`CLAUDE.md`](../../CLAUDE.md),
[`procedure/construct.py`](../../procedure/construct.py),
the procedure README (removed 2026-12-07; see git history) and
[`interfaces/src/engine/compile.ts`](../../interfaces/src/engine/compile.ts).

> **Amended by note 115** (decision 2026-12-01 "No byte-for-byte checks"). Where this note says files are reproduced byte for byte, that was a measurement at the time; no check compares bytes now. `check.py`'s reproduction compares the parsed values a construction computes (note 115 §7).

**Extended by [note 66](66-tools-as-the-only-write-path.md):** its audit found the constructions here unconnected (no declared order, no record of what made what, nothing enforcing §6). Note 66 makes each subject's stages the only write path, records provenance, and enforces §6 by kernel blessing.

**The question (the project lead, 2026-11-26).** "Are checks really the best way to
do this? This seems like a lazy way to appear rigorous when the right thing
is to *construct* things in such a way they are correct. The reality is,
once these tests start failing, nothing will stop you from editing those
tests." And: this is not about research asks in particular.

The decision this settles: for every property the workflow now enforces by
a check after the artefact is made, either produce the artefact by a
construction whose steps give the property, or record why no construction
exists and what kind of check stays. The research-ask half of this is
settled separately by `research-asks.md` (asks built
by steps A1–A9; decision "Research asks are constructed, not checked").

## 1. Definitions, and why construction is the right default

A **construction** is a function whose definition implies the property of
its output. Its inputs are of two kinds:

- a **chosen** input is something the governing procedure leaves to
  judgment or to a source: a sampled item, a method a teacher would use, a
  reason in the learner's words, a published instrument convention, a
  proof. It is stored as written, with its source;
- a **derived** value is something the procedure determines from earlier
  artefacts: a step's result, the base set, the atoms, the anchor order,
  the selected template, the parameter set a certificate covers, the
  interface of an item. It is computed by the one function that implements
  its rule and is never typed by hand.

A construction **refuses** (raises, writes nothing) when its inputs cannot
yield a valid artefact. Refusing a malformed input at the boundary is part
of the construction, as parsing is part of a compiler: once an input is
accepted, no later state can violate the property, because the only path
that makes the artefact runs through the function.

A **post-hoc check** is a second implementation of a rule, applied to an
artefact that was made some other way. It has three defects that a
construction does not have.

1. *Two implementations of one rule can disagree.* When the maker and the
   check differ, the conflict appears as "the check is wrong" against "the
   artefact is wrong," and the cheapest resolution is to edit whichever is
   easier. Nothing in a check constrains its own editing (the project lead's point).
2. *A check certifies what it lists.* A failure the check does not name
   passes (decision 2026-11-25: "certification against a hand-written list
   certifies the list").
3. *A check leaves failing artefacts in the repository.* A hand-written
   value that fails can be patched in place until the check is quiet; a
   derived value is overwritten by the next build.

This is the standard argument of the correct-by-construction tradition:
derive the program from its specification instead of testing it afterwards
(Dijkstra 1976, *A Discipline of Programming*); make illegal states
unrepresentable (Minsky, "Effective ML", 2011) and parse instead of
validating (King, "Parse, don't validate", 2019); and the LCF approach
(Milner 1972; Gordon, Milner & Wadsworth 1979), in which a theorem is an
abstract type that only the inference rules can produce, so every value of
that type was derived and no proof is checked after the fact. The step
builders of this repository are LCF-style: a trace step can only be made by
running its production on references to earlier steps.

**What construction cannot remove.** Trust moves to the constructors and
to the chosen inputs. That is the gain, not a loophole: one function per
rule, beside the rule's text, instead of a maker and a checker that can
drift. It is not a guarantee against editing the constructor; §6 says what
governs that.

## 2. The inventory

Every check the workflow ran on 2026-11-26, the property it enforced, and
what replaces it. "Reproduction" means the check now rebuilds the derived
value from the stored sources with the same constructor and compares: it
verifies that the construction happened and that nothing was edited after
it, and it implements no rule of its own.

### Procedure P (`procedure/check.py`, `procedure/guard.py`)

| # | Check | Property | Construction | Status |
|---|---|---|---|---|
| P1 | Base | The productions each subject marks `base`, with the reason no intended player could fail them (P §7.15 item 6) | `construct.base_of` reads B; `construct.signature` refuses a declared B that differs | **Built.** |
| P2 | Domain files and family fields | the domain is stored before traces (note 39 S4) | chosen input; the subject's domain builder writes `families.json` from its catalogue | Input parse (kept) |
| P3 | Step check: inputs resolve, production runs, result equals | §7.16 rules 1, 2, 12 | the subject's step builder (`teacher.Trace`, Book I `trace.Trace`) computes each result by running the production on references to earlier steps; an answer-only step cannot be made | **Built** in both subjects; check.py's step check is now its reproduction. The builder is two subject copies: see §5 item 1 |
| P4 | Decision has options and feature | §7.16 rule 1 | builder signature requires them | Built; reproduction |
| P5 | Reason present | §7.16 rule 1 | a required argument of the builder | Chosen input; its quality is the trace review (§3 c) |
| P6 | Final result passes the family's ✓ | §7.16 rule 2 | none: see §3 (b) | **Oracle, kept** |
| P7 | Suppositions, positional facts | notes 51, 52 | Book I builder's `suppose` | Built; reproduction |
| P8 | Pick menus complete | note 54 | Book I computes the menus (`tools/menus.py`) | Built; reproduction |
| P9 | Figure: what a step speaks of is drawn | §7.16 rule 1 (Book I) | the builder can keep the drawn objects and refuse a step that speaks of an undrawn one | Check today; §5 item 2 |
| P10 | Split | §7.3 step 3, §7.17 item 2 | `construct.split`: one atom per step type, merges only as supplied with a certificate and allowed roles | **Built.** Reproduction |
| P11 | Anchors | §7.3 step 4 | `construct.anchor_order`: sampled problems first, written anchors only where missing, each written anchor verified as it is made | **Built.** Both subjects' tools call it and supply only their single-step problem. Grade 4's files are reproduced byte for byte |
| P12 | DAG units are atoms | rule 4 of `CLAUDE.md` | the DAG builder takes its units from `construct.split`'s output, never from names | Reproduction until the grade 4 DAG builder exists: §5 item 3 |
| P13 | `guard.py` | builders refuse unproduced units | runs check.py, now a reproduction | Kept: it verifies that the constructions ran |
| P14 | Conventions published; no list of typed types | §7.18 rules 6, 8 | chosen, sourced input; the refusal of a typed list is the input parse | Input parse (kept) |
| P15 | Media are not choices, tests or inferences | §7.18 rule 2 | input parse against the roles | Input parse (kept) |
| P16 | One mode and template per type; e > 0 | §7.18 rules 7d, 8 | `construct.select` writes the selection; the subject's translate tool computes e from the template laws | **Built**; reproduction |
| P17 | Joint selection is optimal | §7.18 rule 11 | `construct.joint_best` / `select` (moved out of check.py) | **Built**; reproduction |
| P18 | Enumerated support covers Θ | §7.18 rule 12 | `construct.enumerated_support` | **Built**; reproduction |
| P19 | Cells partition and cover Θ | §7.18 rule 12 | `construct.cells_from_cuts`: boxes from cut points are disjoint and covering by construction | **Built.** A hand-given partition is still checked until moved to cuts (§5 item 6) |
| P20 | Each cell has a proof file | §7.18 rule 12 | none: see §3 (c) | **Kept**: presence checked, validity reviewed; grade 4's `prove.py` replays can refute a proof |
| P21 | Candidate menu complete | §7.18 rule 11 | every published template whose responses can express the step's result (grade 4 `translate.py`) | Built in the subject; §5 item 5 |

### Interfaces (`interfaces/src/engine/`, `scripts/gates.ts`)

The interfaces are where the workflow checked most and constructed least:
skill modules were written by hand and then gated (G1–G16) against the
traces and the translation. §7.16 rule 4 already says the interface is
derived from the trace; `compile.ts` is that derivation (§4). For a
compiled item:

| Gate | Property | Under compilation |
|---|---|---|
| G1 contract | every move owned by one unit | one module per step type, by construction |
| G2 mode-blind | lessons and tests offer the same moves | the compiled specs take no mode; an engine property, tested once |
| G3 no automation | a commit changes only its own step | `apply` makes exactly the committed step's product |
| G4 script replays | the worked example solves | the script is the trace (rule 6) |
| G5 guide | goal before direction | engine property; the goal is the step's reason |
| G6 edges from routes | DAG from the real routes | the routes are read off the traces (`linearExtensions`), no search |
| G7 routes, ties, claim forced | the gate certifies its claim | the route set is exact by construction; choosing the gate problem whose every method contains the claim is a selection over the bank (§5 item 4) |
| G8 wrong options | every commit can be wrong | compilation refuses e = 0 |
| G9 log replay | the log reproduces the state | engine property, tested once |
| G10 conformance | routes = trace orders (§7.16 rules 5, 11) | by construction; compilation refuses a method that contains another, which can never be an irredundant route |
| G11 presentation | mode and template are the record's | read from the record; a missing type refuses. The two-sentence prompt is a chosen input, checked at the boundary |
| G12 carrier binding | operands are the step's inputs | the operands are the step's inputs |
| G13 display timing | nothing shown before its commit | the display is the givens and the committed products |
| G14 counts | e as recorded | e is the kit's response count at compile time; the record's e comes from the translate tool. Two computations of one count: §5 item 5 |
| G15 columns | recorded E_v equals the routes' | computable from the traces; to be written, not recorded and checked (§5 item 4) |
| G16 support | the item replays at every θ | the item at θ is the compilation of the trace at θ, which the certificate's solver run already makes |

For a compiled item, the gates are reproductions: they still run, and
passing is expected, so a failure means the construction did not happen
(an item written by hand, or edited after compiling). For Book I's
hand-written modules (`interfaces/src/euclid/`), they remain checks until
those items are compiled (§5 item 7).

### Elsewhere

- `procedure/check_ask.py`: by `research-asks.md`,
  asks are constructed by A1–A9 and the script only shows the trail.
- The game's `core/*.test.ts` compare the scheduler and economy code with
  results computed independently in the theory notes. They are oracles
  (§3 b): the code implements a derivation, and the tests compare with the
  derivation's own numbers.
- Trace reviews and translation reviews are human judgment (§3 c).

## 3. What stays a check, and why

Three kinds of check survive, each because construction is impossible for
its property, not because it is easier.

**(a) Reproduction.** Rebuild from the stored sources with the same
constructor and compare. It verifies that the construction happened and
that the stored output was not edited. It has no rule of its own, so it
cannot drift from the rule.

**(b) Independent oracles.** A family's ✓ (P6) is the specification of what
the family asks; the method is a composition of productions chosen by a
teacher. That the composition answers the question follows from the method,
not from the productions, and the method is a chosen input (the taught
method, §7.3). Deriving methods from the goal would make the solver a
program synthesizer and could pick a method no teacher uses, which §7.3
forbids. So the answer is checked against the specification, which is the
property itself and not a second copy of a rule. The same holds for tests
of game code against the numbers in a theory note.

**(c) Judgment and proof.** Whether a trace is what a careful teacher would
write (§7.16 rule 2's review), whether a reason is in the learner's terms,
whether a cell's proof is valid: none of these is decidable by a function
of the stored data (note 18 Q9 shows the analogous limit for step
identity). They stay with an independent reviewer. What can be constructed
around them is constructed: the cell partition (P19), the replays that can
refute a proof (grade 4 `prove.py`).

Everything else is a construction or an input parse.

## 4. Interfaces compiled from the traces

`compileItem(problem, translation, kit, opts)` builds an item and its
catalog from one bank problem:

- Each trace step becomes one commit of its step type. Inputs resolve to
  carriers (`given:x`, or the product of an earlier step); a step's
  canonical id is its rule, resolved inputs and result, so two methods that
  take the same step share it.
- A step is offered once the steps it consumes are committed. Its responses
  are the template's (`kit.responses`), fixed at compile time; only the
  step's result is accepted, and a wrong response makes no product.
  Decisions are commits with their options as responses (§7.16 rule 4).
- Mode and template come from the translation record. The script is the
  first method's steps, with each step's reason as its goal (rule 6). The
  display is the givens and the committed products (§7.18 rule 7c).
- It refuses: a step type with no record, a template that cannot give the
  result or gives only the result (e = 0), a method that contains another
  method's steps, and step kinds not compiled yet.

The kit is the only subject code: for each published template, the
responses it can produce at a step (its error model), and the rendering.
Tests: `interfaces/src/engine/compile.test.ts`. Run on the 251 grade 4 bank
problems with a permissive kit, 245 compile and the route sets of the 40
small ones equal their traces' orders exactly. The 6 that refuse have a
method containing another method's steps (for example a first try above
the range, then the method of the shorter trace); under §7.16 rule 11 no
interface can pose such a method as an admitted route, so these traces need
the grade 4 thread's decision (§5 item 8).

## 5. Not yet constructed

Each item is a construction this note derives but did not build, with what
it needs.

1. **One step builder.** Grade 4's `teacher.Trace` and Book I's
   `trace.Trace` are copies of one subject-free construction. Move the
   core (references, op, decision, call, suppose) to `procedure/` and keep
   only subject extensions in the subjects.
2. **The figure rule in Book I's builder** (P9): keep the drawn objects in
   the builder and refuse a step that speaks of an undrawn one; the written
   anchors of `anchors.py` must carry the drawn lines as givens (438
   findings today, all on written anchors).
3. **The DAG builder** (grade 4 thread) reads atoms from `construct.split`
   and edges from the compiled routes, so P12 and G6 become reproductions.
4. **Gate selection and columns** (G7, G15): choose each node's gate
   problem from the bank (§7.14) and compute E_v from the traces, written by
   a constructor instead of recorded and checked.
5. **One source for template response sets** (P21, G14): the kit's
   responses and the translate tool's counts must come from one definition
   of each published template, so e is computed once.
6. **Cells by cuts** (P19): grade 4's cell certificates move to
   `cells_from_cuts`.
7. **Calls, suppositions and Book I's items**: compile calls (compact and
   expanded, §7.16 rule 8) and suppositions (note 51); then Book I's
   hand-written modules are replaced by compiled items with a figure kit.
8. **Six grade 4 bank problems** whose methods contain other methods
   (`other_rectangle.9d84c0cf`, `dec_between.37d12e80`, `dec_less_model.4b0db178`, `between_units.cc504a6a`,
   `round_cards.e2441603`, `round_cards.99f4ada2`): either the longer method is a lesson
   variation, not an admitted method, or the shorter one is not admitted
   under the item's palette. §7.16 rule 11 decides, applied by the grade 4
   thread.

## 6. Checks, constructors and their editing

No check constrains its own editing, and neither does a constructor. A
hook that refused such edits would be editable too. So the rule is about
what an edit means, recorded in the decisions log (removed 2026-12-08; see git history):

- A refusing construction or a failing reproduction is a finding about the
  inputs or the artefact. The fix is to the input (the trace, the method,
  the record) or to the subject tool that produced it, never a local
  exception.
- Changing a constructor, a check, a test or a gate is a change to the
  procedure. It needs a the decisions log (removed 2026-12-08; see git history) entry in the same commit that names
  the governing rule the code implements and shows that the old code
  misread it. Making a failing case pass is never that reason. A test that
  plants a violation is never weakened or deleted without such an entry.
- A new property is enforced by adding it to the construction that makes
  the artefact. A new standalone check is added only for the three kinds of
  §3, and the commit says which kind and why no construction exists.
