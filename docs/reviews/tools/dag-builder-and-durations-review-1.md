# Tool review: `dag-builder` and `durations` (review 1)

**Verdicts: `dag-builder` fail, `durations` fail.** Reviewer: "Review the
item, gates and graph tools" (owners.json). Builder of both: "Build the
skill graph and durations stages".

- Build: `24c7a53` (note 67, `procedure/dag.py`, `procedure/durations.py`).
- Changed since by `0b2025e`: stages declared for grade 4, and durations
  now reads the compiler's `cap` and `feedback` fields.
- Reviewed on main at `e58146a`.

Judged against:

- `docs/workflow-correction.md` (W1–W10), CLAUDE.md rules 7, 12 and 13,
  note 66;
- note 15 §§7.13–7.16 and §7.18 rule 3, note 35 (L1–L3), note 44, and
  note 42 Q2–Q3;
- note 67, read as the builder's account and checked against the texts it
  cites.

Files: `procedure/dag.py`, `procedure/tests/test_dag.py`,
`procedure/durations.py`, `procedure/tests/test_durations.py`.

Every experiment used scratch inputs outside the repository. Own tests:
13 of 13 pass.

## What was checked and holds

- **The W1 measurement reproduces.**
  - Stand-in compiled items: 253 grade 4 problems, made by `compileItem`
    with a kit offering the result and one wrong value.
  - `dag.build` refuses 38 families, each for a lesson that would
    introduce two or more units across methods.
  - With those 38 removed, it builds 234 nodes and 478 covering edges.
    84 of the gates are generated. These are note 67 §1's figures.
- **What follows the governing text.**
  - Edges are the union over gate items of the calls common to every route
    of an item (§7.15 item 2, §7.13 item 2).
  - The transitive reduction is what gets published.
  - Components are K(v) (C6).
  - A lesson introducing more than one new unit is refused (§7.15 item 1).
  - Lesson availability is checked (§7.14 item 4).
  - Generated gates are marked provisional (§7.15 item 7).
  - A merged atom gets no generated gate.
  - The guard is called first (C11).
  - Nothing is written on a refusal.
- **Durations follow note 44 as note 67 §4 composes them.**
  - τ = U and H = U, the lesson of note 42 Q2, and a review as one item.
  - No defaults: a missing box key is refused.
  - An item with no bound on refused commits is refused. That is note
    44's finiteness condition, and it is why the stage cannot run until
    theory/68 settles the bound.
- **A defect found during this review is already fixed on main.**
  `durations.py` read `commit_cap` and a string `feedback`, while
  `compile_items.ts` writes `cap.refused_in_lesson` and a `feedback`
  object. Every real item would have been refused, and a decision whose
  `options` was null raised a `TypeError`. `0b2025e` fixed both.

## Findings

**F1 (blocking, dag-builder). Merging mutually containing families
reinterprets the text that forbids it.** Note 67 C5 and `dag.py:253–272`
turn a containment cycle between two composition families into one node
listed as `same_task`. The note justifies this with L1's "reuse the same
node for the same certified task". The governing texts say otherwise:

- note 35 L1: "Use one candidate class per registered whole task … the
  normalized root production or registered plan and its whole-interface
  goal as the class key. Identify aliases **only under declared registry
  equivalences**." Two families are two registered whole tasks. No
  registry declares them equivalent. The tool infers it from mutual
  embedding.
- note 35 L2: "Reject a cycle of distinct required nodes."
- note 15 §7.13 item 2: "Containment cannot create a cycle unless the
  bank has a circular call, which is a construction error."

The merge turns what the text calls a construction error into a passing
build. This is the reinterpretation the coordinator asked me to watch
for. The test `test_mutual_containment_is_one_task` asserts the merge as
correct behaviour. On grade 4's buildable subset, 0 nodes are merged, so
nothing stored depends on the merge yet.

**F2 (blocking, dag-builder). A call ignores which object feeds which
port, so a stretch can count as a call when its wiring differs.** C4 sends
a provider's given inputs "to any carrier", one occurrence at a time.
`embeds` never checks that two uses of the same given land on one object.
I tested a provider that runs `a(x)` then `b(x, a1)`, so the same x feeds
both steps. Inside a host that runs `a(p)` then `b(q, a1)`, the tool
counts it as a call (`dag.embeds` returns True).

This is against:

- L1: "record calls with their typed operands, result, **wiring** and
  scope";
- L2: the sub-call must "satisfy the registered skill contract";
- §7.18 rule 3: binding identity, "which object feeds which port,
  including repeated uses".

It is also what makes two families with "the givens wired differently"
embed in each other. That is the case F1 then merges.

**F3 (dag-builder). The realization search is not L1's least feasible
tuple, and its refusal says more than it shows.**

- The search is greedy. Note 67 C2 says it is L1's "lexicographically
  least feasible tuple in stable class order". The loop at
  `dag.py:306–333` moves every refused family to its next realization at
  once. It never goes back. Once a family has run out of realizations, it
  is not retried after other families change.
- So it can return a tuple that is not the least. Example: (a0, b0)
  refuses both families, and (a0, b1) is feasible. The greedy loop goes to
  (a1, b1).
- It can also refuse falsely. If a1 is infeasible and a0 is A's other
  realization, A is exhausted at a1 and the build is refused with "no
  realization can ship", although (a0, b1) is feasible.
- The menu is only the bank's compiled problems. L1's menu is generated
  from the registry, and §7.14 item 1 says nonexistence "needs an
  exhaustion argument or a domain proof, not a search cutoff". The refusal
  text cites L1 for a claim about the registry. What it shows is a claim
  about the bank.
- 11 of the 38 refused grade 4 families have 2–5 realizations. Their
  refusals are local, one family at a time, so on this bank the greedy
  order gives the same result. The equivalence is still not true in
  general, and nothing in the note proves it.

**F4 (both, W3). Not on the path.** Grade 4 now declares the `durations`
and `dag` stages (`0b2025e`). Neither has ever run:

- `durations` refuses every item until theory/68 settles the bound on
  refused commits, and needs the box (`fdc676c`);
- `dag` needs the interfaces and gates stages current. Gates cannot become
  current: see the item-compiler and gates review, F1.

Book I declares no `durations` stage. owners.json says `missing`, which
is accurate.

**F5 (both, effectiveness: what the tools refuse in practice).** Measured
on main at `e58146a`:

- **The edit guard does not run in thread sessions.** A Write of
  `content/grade4/dag.json` succeeded in this thread. Fed the same input,
  the hook script returns `deny`. The file was deleted at once.
- **The commit gate accepts a hand-written `dag.json`.** I staged one and
  ran `procedure/githooks/pre-commit`: exit 0. `verify.py --commit`
  reports only "grade4/dag: never run through the pipeline". The same
  holds for `durations.out.json`.
- **Both files reach the player.**
  - `game/src/content/load.ts` loads `content/grade4/dag.json` directly,
    whoever wrote it.
  - `dag.py` reads `durations.out.json` without checking how it was made.
    Its minutes become each node's harvest award τ and day budget H.
- **What does refuse in practice** is `dag.py`'s guard call and
  durations' refusals. Each binds only someone who runs the tool. The
  verifier and the hook belong to the `pipeline` tool. They are recorded
  here because they decide whether these outputs are protected at all.

**F6 (residual not stated, W9).** Note 67 §6 does not name:

- F2's loss of binding identity, which it treats as a feature (C4);
- F3's greedy search, which it calls equivalent to L1's.

Its residual says that matching by contract "decides calls from wiring and
rule names". As F2 shows, the matching does not use all of the wiring.

## What the builder needs to change for a pass

1. F1: refuse every cycle of distinct families (§7.13 item 2, L2). If two
   families really are one task, that is a registry equivalence the
   subject declares. The tool does not infer it.
2. F2: bind each provider given to one host carrier across all its uses,
   as rule 3's binding identity requires.
3. F3: search the tuples in L1's order, or prove in the note that the
   greedy order equals it under stated conditions and refuse outside them.
   Word the refusal as a claim about the bank.
4. F4: run both stages through `pipeline.py` once their inputs are
   current.
