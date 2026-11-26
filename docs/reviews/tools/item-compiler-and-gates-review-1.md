# Tool review: `item-compiler` and `gates` (review 1)

**Verdicts: `item-compiler` fail, `gates` fail.** Reviewer: "Review the item,
gates and graph tools" (owners.json). Builder of both: "Build the item
compiler and gates stages". The build is `49e0644`; reviewed on main at
`e58146a`, which adds `refusedCap` (`128de2d`) and puts every
`interfaces/scripts/*.ts` and `interfaces/src/engine/*.ts` file in the kernel.

Judged against `docs/workflow-correction.md` (W1–W10), CLAUDE.md rules 5,
6, 8, 12, 13, note 66 §§3–4 and §6 item 1, `docs/audit-workflow-tools.md` T1
and T2, note 15 §7.16 rules 4–6 and 8–11, §7.18 rules 3, 7–13, the
resolution of problem 38 §3, and the builder's own account
(`docs/tools/item-compiler-and-gates.md`). The account was used only to
find what to measure.

Files: `interfaces/src/engine/compile.ts`, `compile.test.ts`, `types.ts`,
`interfaces/scripts/compile_items.ts` (item-compiler);
`interfaces/scripts/run_gates.ts`, `scripts/gates.ts`,
`src/engine/gates.ts`, `conformance.ts`, `presentation.ts`, `enumerate.ts`
(gates).

Every experiment used scratch scripts that were deleted afterwards. No
repository file was changed. Own tests: vitest 49 of 49 in `src/engine`,
`tsc --noEmit` clean.

## What was checked and holds

- **The W1 measurement reproduces exactly.** I wrote my own stand-in kit
  (each step offers its result and one wrong value). On grade 4's stored
  bank and `translation.json`, 253 of 262 problems compile. The 9 refusals
  are all "step type has no mode and template in the translation record"
  (5 `test.ends_0_or_5`, 2 `card.decide_places_free`, 1
  `cmp.decide_more_places`, 1 `card.decide_too_small`). 247 route searches
  are exhausted at 20,000 states, and all 247 pass G10.
- **The G10 changes are readings of §7.16, not loosenings made to pass.**
  The coordinator asked for this check against the text. Each change is
  checked below:
  1. A decision matched as a commit. Rule 4 says "a decision on the trace
     is posed as a commit". The old G10 accepted only menu events, so it
     contradicted rule 4. The new matcher still fails a route when a
     decision has neither a commit nor its event. It also fails a route
     when a step that consumes a decision is committed before that
     decision.
  2. `after` kept apart from consumption. This is the decision of
     2026-11-26 "A route's success includes the method's scored work":
     `after` orders, and only inputs consume. Rule 5 compares a commit's
     consumed commits with the step's inputs.
  3. One commit per repeated step: rule 4 ("every trace step is one
     player commit").
  4. A route realizing every trace it matches: rule 11 ("every stored
     trace is matched by some route").
  5. The result encoding and component inputs: representation fixes with
     no change of meaning.
- **The item gates run as a stage.** The stage is declared in grade 4's
  `pipeline.json`, its outputs are declared, and the compiler refuses and
  writes nothing on any failure (W2, W4).
- **Kernel.** An earlier gap is closed on main (`kernel.json` classes): the
  stage commands, `types.ts`, `enumerate.ts` and `session.ts` are kernel
  files now.

## Findings

**F1 (blocking, gates). G2 and G12 fail on every compiled item, and the
cause is in this tool, not in any kit.** I ran `run_gates.ts`'s gate list
on 25 compiled grade 4 items with my stand-in kit:

- G2 failed 25 of 25 with "src/engine/compile.ts: refers to a mode".
  `run_gates.ts` passes `compile.ts` to G2 as a module source. G2's
  pattern `\bmode\b` is meant for session modes (lesson, test, guide).
  It matches the gesture mode `mode: tr.types[rule].mode` in
  `compile.ts:187`.
- G12 failed 25 of 25 with "given:n is shown as given, which is not a
  published carrier template". `compile.ts:233` displays every given
  under the template `"given"`. It ignores the record's carriers and the
  family's `layout_id`. §7.18 rule 10 (initial layout) is therefore not
  compiled at all. The `compile.ts` header says commits are "made on the
  step's inputs as the interface lays them out".

Section 1 of `item-compiler-and-gates.md` lists what the gates "fail
honestly" on: G16, G4's copy test and two G14 limits. G2 and G12 are not
on that list. Because `pipeline.py run` leaves the ledger unchanged when a
command exits non-zero, the gates stage can never become current while
these fail. `guard.require_procedure_p` then refuses the dag stage
whatever the kit is (W9: the residual is not stated).

**F2 (blocking, item-compiler). The generated module does not meet the
game's contract.** Audit T1 specifies `index.ts` with `CATALOG` and
`ITEMS`. `compile_items.ts:119` writes `CATALOGS`, a record of catalogs
keyed by item. `game/src/content/load.ts:20,25` reads `mod.CATALOG` and
falls back to the placeholder catalog. So every compiled item would run
its moves against the wrong catalog. Nothing in either stage checks the
consumer's contract.

**F3 (needs a research note, item-compiler). A compiled item offers only
the trace's steps, and a wrong act makes no product.** `enabled()`
(`compile.ts:170`) offers only steps of the methods still alive. Each
offer names a trace step: its rule, its inputs and its result, all in the
`sig`. A wrong value is stored in `wrong` and sets no product (`apply`,
line 195). Two texts are in tension with this:

- the resolution of problem 38 §3 test 2: "Wrong acts must set the
  product they express … An offer that restricts required alternatives …
  fails";
- §7.18 rule 7(c): "no guard leaving only the correct target".

A real rendering of a drag over these offers must accept drops only on
the trace step's operands, which is a guard leaving only correct targets.
Otherwise it has no move for a wrong operand at all. Committing a step of
one method also removes the other methods' steps from the offers. §7.16
rule 11 does allow "the interface refuses" an untraced method, so the
texts need settling. By CLAUDE.md "How to settle an open question", that
is the builder's research question, not something to settle in code.

The gates cannot see the problem. G10, G12 and G14 run on the same
restricted move space, so for compiled items they reproduce the
construction instead of testing it. The route search expands only the
oracle's moves (`enumerate.ts:47`), which are the trace steps with their
results. "Certified" in `routes.json` therefore means "the trace's linear
extensions". The compile header already states this ("rule 5 and rule 11
hold by construction"), but the gate report does not.

**F4 (item-compiler). The worked example's direction text is internal
ids.** `compile.ts:226` writes the direction as
`` `${st.rule} on ${st.inputs.join(", ")}` ``, for example
`add.digit_on on given:a, product:<sig>`. A `sig` contains the earlier
result. This text reaches the player through `index.ts`. §7.16 rule 6
makes the direction "the step's rule applied to its inputs". The style
references govern player-facing text, and no gate judges this text. The
residual in §4 of the builder's account names only the prompt. Separately,
every offer's `args[0]` contains the step's correct result before commit.
That is safe only if no kit ever renders or keys on `args[0]`. Nothing
checks it (§7.18 rule 7(c): no preview of a product before commit).

**F5 (both, W3). Not on the path yet.** Neither stage has ever run through
`pipeline.py`: grade 4's `record` stage and its kit are missing. Book I
declares neither stage. The legacy runner (`scripts/gates.ts`,
`npm run gates`) is still live. The builder's account says all of this,
and owners.json says `partial`. By W3, a tool that nothing has run on the
stored work is not done.

**F6 (both, effectiveness: what the tools refuse in practice).** Measured
on main at `e58146a`:

- **The edit guard does not run in this thread.** A Write of
  `content/grade4/dag.json` succeeded. Fed the same input,
  `procedure/hooks/protect.py` returns `deny`, so the hook is right but
  never loaded. (The file was deleted at once.)
- **The commit gate accepts hand-written outputs of a stage that has
  never run.** I staged a hand-written `content/grade4/dag.json` and ran
  `procedure/githooks/pre-commit`: exit 0. `verify.py --commit` gives
  "0 errors" plus the warning "never run through the pipeline". A
  hand-written `interfaces/src/grade4/items.json` behaves the same way.
  The git hooks were not installed in this clone until a procedure tool
  ran (`core.hooksPath` was empty before `pipeline.py status`).

So `items.json`, `index.ts`, `routes.json` and `report.md` can be written
by hand and committed today, because none of these stages has a run on
record. What does refuse in practice is inside the tools:

- `compile_items.ts` writes nothing if any problem fails to compile;
- `run_gates.ts` exits 1, so the ledger is not updated;
- `dag.py`'s guard call refuses while a stage before it is not current.

Each of these binds only someone who runs the tool. The two gaps above
belong to the `pipeline` tool (verify and the hook), not to these tools.
They are recorded here because they decide whether these tools' outputs
are protected at all.

## What the builder needs to change for a pass

1. F1: settle G2's pattern against the gesture mode, or rename the field,
   under a decision naming the rule. Compile §7.18 rule 10's layout, so
   that givens sit on published carriers. List every gate that fails on
   every item in the residual.
2. F2: emit what the game's contract names, or change the contract with
   its owner.
3. F3: a research note settling 38 §3 test 2 and §7.18 rule 7(c) against
   §7.16 rule 11 for compiled items. Then either make the compiler follow
   it or state the residual where each gate reports.
4. F4: direction text from a source, and offers that carry no result.
5. F5: run grade 4's stages through `pipeline.py` once their inputs exist.
