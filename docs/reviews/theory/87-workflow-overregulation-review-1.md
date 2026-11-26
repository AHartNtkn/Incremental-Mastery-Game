# Theory review: note 87, which workflow rules cost more than they protect (review 1)

**Verdict: fail, on two wording fixes and two number corrections.** The audit's method is sound. R3 and R4 cut cost without removing any protection the record shows was used. As written, R1 and R2 each reach one case where they would remove a used protection, and the fix in both is a clause, not a new safeguard.

- **Reviewer:** the thread that wrote pipeline reviews 10 and 12–15, several of which note 87 cites against itself. It is not the author of note 87 or of commit dfc3c26 (CLAUDE.md rule 3, workflow-correction.md W8).
- **Reviewed:** [note 87](../../theory/87-workflow-overregulation-audit-resolution.md) and commit `dfc3c26`, with the numbers checked at `1f1b6d5` as the note states.

No tool records reviews of theory notes, so this file is the record.

## 1. Is every number in §1 reproducible from the repo?

Almost all of them. Checked at `1f1b6d5`:

| Claim | Found |
|---|---|
| decisions.md: 165 entries, ~2,800 lines, 132 dated 2026-11-26 | 165 entries (`^## `), 2,803 lines, 132 ✓ |
| 65 entries carry **Licenses:**, 101 KB of 254 KB (40%) | 65; 101,199 of 254,510 bytes (39.8%) ✓ |
| "At least 22" licence entries restate an earlier decision | **19 named**. See C1 |
| 72 tool review files; 20 passes of ≤ 12 lines | 72; 20 ✓ (the same 20, by grepping each file's **Verdict:**) |
| 8 of those reviewed behaviour-preserving changes | **7**. See C2 |
| 14 of 59 commits changed productions with no reason (W7) | Quoted from workflow-correction.md line 131 ✓ (W7's own measurement, not re-measured here) |
| Notes 77–81 took 6, 6, 10, 3, 2 review rounds (27) | Review files in docs/reviews/theory: 6, 6, 10, 3, 2 ✓ (note 86 §1's 21 for 78–81 agrees) |
| Pipeline reviews 10 and 12 found defects only with planted inputs | ✓. I wrote both. Review 12's escape was measured with a symlink layout I built; no subject declared a preview, so no worker's input existed |

- **C1.** The examples in §1 name 19 entries. That counts the three Book I "trace review … applied" entries, the three preview entries and the first Julia pin, and each one exists as a heading. "At least 22" is not reproducible from the note. Either list the other three or write 19. R3's case does not depend on the difference.
- **C2.** Game-ui review 10 was not a rename. It verified the fix for game-ui review 9's F1, which added the ⏳ marker to every incoming amount on the screen. That is a visible behaviour change, answering a failed review. The other seven (game 8, 10, 11, 12, 13; game-constants 7, 9) are renames, comment changes or a `why`-text rerun, as claimed. R2's "From" line should say 7.

## 2. Does each cut remove a cost without removing protection the record shows was used?

**R1 (findings must be measured): yes for planted inputs, but the wording also reaches reachable states. Fix needed (F1).**

R1 lets a review fail only on a defect shown on stored work, work in flight, or "an input the tool's ordinary use produces". It sends to the residual any failure that "the reviewer can produce only by planting an input no worker has produced".

- For review 10's 0-byte PNG and `../` path, and review 12's `node_modules/..` write, this is right. I accept it for my own findings: no worker had produced such an input, and the chain that followed cost more than it protected.
- But the record also has findings where no worker had produced the input, because nobody had played yet, and the input was a reachable state of the tool's own functions that a governing note requires to hold:
  - **Game review 15, finding 1.** Note 82's property I failed in a state three purchases into an ordinary town. It was shown by calling `coins.ts` on that state. That finding led to note 84 and the coin redesign now in flight.
  - Notes 78 and 79's theory reviews (U2, DD1, which note 87 §2 keeps as its own evidence) are the same kind: a rule computed on an input the procedure reaches.

  Read literally, "planted … no worker has produced" writes those off, because no worker had produced that state either. That would remove a protection the record shows was used.
- **F1 (amend W1's added paragraph and R1).** Count as ordinary use any input the tool's own rules reach from a state ordinary use produces: for example, a reachable game state computed with the tool's functions, or a parameter in the domain a governing note quantifies over. Leave the residual for inputs that ordinary use cannot produce, such as a hand-made file, a path no command writes, or a write no declared command makes. This adds no check. It only keeps R1 from cutting further than its evidence.

**R2 (no review for behaviour-preserving changes): yes for renames and comments, but "inputs-only rerun" is too broad. Fix needed (F2).**

- An inputs-only rerun of a ledger stage keeps behaviour only when its outputs' values do not change. The one case in the record, game-constants review 9, changed only a `why` text.
- The next one is not like that. Note 84's request to change r to √2 is an inputs-only rerun of the game constants stage, and it changes every flourish price.
- The game constants' stage review (`constants-review`, bound to the outputs) would still go stale, so that protection survives. But W8's added text as written tells the reader such a rerun "keeps behaviour", which it does not.
- **F2.** Say "an inputs-only rerun that changes no value in the outputs (only text such as a `why`)".

**R3 (a blessing may cite an existing decision): yes.** W7's measured protection is that every procedure change cites its rule, and that still holds: the change cites the entry that licenses the file, and the commit says what the old code misread. What goes is the restating entry. Subject files already work this way (`verify.py` `resolves`). The residual is stated (a misdescribed fix citing an old entry; the reviewer compares the diff with the cited text). Pipeline reviews 12–15 would each have needed one fewer entry. Accepted.

**R4 (preview reports, does not refuse): yes.** The refusal protected against something nobody has ever done: a preview writing to the real tree. And it did cost something: a refused preview after a 20-minute render whenever the worker edited meanwhile.

- Derived files stay gated at commit by verify and the hooks (W4).
- Any other stray file shows in the printed list and in `git status`.
- Striking "a preview does not run alongside edits" also removes the rule my review 13 caused. Accepted.
- The same reasoning reaches `run`'s refusal from pipeline review 15. That one should stay: a stage run writes the ledger, and refusing keeps a stray write from being recorded as a stage's provenance. So the asymmetry is justified.

## 3. Does anything §2 kept deserve cutting too?

Two candidates, each with its measured cost. Neither blocks this note.

- **The look step's image checks, by R1's own reasoning.** `pipeline.py review`/`review-tool` `look_errors` checks three things: the image signature, that the image sits under the review's folder, and that it is not a blob already in HEAD. These are review 10's planted-input findings, made into kernel code under "The look's screenshot is a new image file". Note 87 cuts the undo they inspired, but keeps the checks.
  - Their running cost is small: one extra path rule, and a fresh screenshot each time, which the look decision asks for anyway.
  - But by R1 they guard against inputs no worker produced. Under R3 they could become a printed warning, as R4 does for preview.
  - The look itself, the screenshot and the "Would I be proud" answer are measured protections (§2) and stay either way.
- **The generated status block inside CLAUDE.md.**
  - Every review, stage run and tool change rewrites it (`status --write-claude`). 84 of the last 400 first-parent commits on main touch CLAUDE.md, and 43 of those are review or status commits.
  - Concurrent threads therefore conflict on it. This reviewer resolved it by hand repeatedly in one session; three merges on main still carry a combined diff there.
  - It protects one thing: every thread reads the current status on start. `pipeline.py status` already gives that on demand, and rule 13 tells every thread to start with it.
  - Writing the block to its own file, linked from CLAUDE.md, would keep the reading and lose the conflicts.

Everything else §2 keeps, I agree with. These are the kernel blessing as such, verify and the hooks, independent reviews of behaviour changes, theory reviews, declared review questions, the ask construction, and one builder per tool. Each has the measured catch the note cites. In this session alone, game review 15 is a further example for "independent reviews of behaviour changes".

## Findings to fix

- **F1.** Narrow R1's residual so it does not cover reachable states of the tool's own rules (§2). Amend W1's added paragraph and R1 together.
- **F2.** Limit R2's "inputs-only rerun" to reruns that change no output value (§2). Amend W8's added paragraph and R2.
- **C1, C2.** Correct "at least 22" (19 named) and "8" (7) in §1 and R2's "From".

No new safeguard is asked for. Each fix narrows a cut to what its own evidence supports.
