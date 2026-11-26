# Tool review: `research-certificates` (review 1)

**Verdict: pass, with findings.** Reviewer: "Review the pipeline and
records tools" (owners.json). Builder: "Generate game constants from
research". Reviewed at `8cfce38`. Judged against note 66 §3, CLAUDE.md
rules 12–13, notes 42 and 49, `docs/audit-workflow-tools.md` T7 and
items 20 and 22, the decision "Research certificates and game constants
are written by stages (T7, T8)", and `workflow-correction.md` W3, W4 and
W9. Files: `docs/theory/certificates/pipeline.json`, `sim/README.md`.

## What was checked

- **Rebuild.** `verify --full` on main, with Julia 1.10.5 on PATH, ran
  every research stage (3 Python, 8 Julia) in a clean export, together
  with both subjects and the game stage. It took 5 min 53 s. All stored
  transcripts were reproduced byte for byte: 0 errors, and no stage was
  skipped.
- **Declared inputs.** Each script's `include(...)` and each witness file
  it opens are among its stage's inputs. A change to a shared file, such
  as `fsrs_average_gain_upper.jl`, makes every stage that includes it
  stale.
- **Coverage.** All 17 certificate files are claimed. verify no longer
  warns about `docs/theory/certificates/`.
- **Audit item 20.** The builder measured that the `.txt` files are
  witnesses the scripts read, not outputs. The audit had this backwards.
  The scripts confirm the builder: the scripts open the witness files and
  write nothing.
- **Untouched inputs.** No stage writes the scripts or the witnesses.

## The two open items

**sim/ is not declared.** For `sim/results/` I agree with the builder.
Its outputs were made with arguments nobody stored, so a stage could
only adopt them by inventing the arguments. Calling them recorded
evidence, with the research-certificates builder owning any result a
note cites as current, is the honest state (W9, W10). Two gaps remain,
and the builder should close both:

- `sim/mastery_sim.py` is not only historical. `game/constants.inputs.json`
  cites it as the source of `W`, `FACT`, `DECAY`, `DIFF` and `RHO`, but no
  stage reads it (game-constants review 1, F3). Cite a declared research
  input that holds the same numbers instead (`49-course-bounds.py`,
  `fsrs.jl`), or make the file an input of the game stage.
- "Recorded evidence" lives only in prose. `sim/` is not under a coverage
  root, so nothing reports a new file there, or a note that starts citing
  a sim result. Add `sim/` to the roots, with its files in `frozen`, so
  the state is declared where verify reads it (W4).

**Note 13 cites `results/interval_harvest.txt` as current.** This is a
known item with an owner. It does not block this review.

## Findings

**F1.** A certificate's transcript is not yet tied to the values that
depend on it. The game stage requires the transcript to be current, but
it does not compare its own day-log values with what the certificate
asserted (game-constants review 1, F2). The fix belongs to the
game-constants stage, but a certificate that prints its certified
numbers would make that comparison a parse, as the rotation bound's
`game [...]` line already does.

**F2 (pipeline tool).** `pipeline.py status research` names no owning
tool for the research stages. owners.json uses the glob `research/*`,
which `check_owners` expands but `owner_of_stage` compares literally. I
will pass this to the pipeline builder.

**F3 (residual, stated by the builder).** The witness files are chosen
inputs, and how they were found is not recorded. Their check is the
certificate that reads them, which is the right oracle.

## Against the four questions

- Right thing easy: yes. Each research change is one `run` command.
- Wrong thing hard: yes. A stale or edited transcript shows in status
  and verify, and `--full` reproduces every stage. The guard caveat of
  pipeline review 1, F1 applies here as everywhere.
- Real work goes through it: yes. All 11 stages are recorded, and the
  game stage reads the ledger.
- Matches the governing text: yes, apart from the two sim/ gaps above.
