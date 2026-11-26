# Tool review 8: game-constants

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 4df03894 (constants-review declares its question) and a8b4d0dc (TIMBER_RATE_SCALE → INSPIRATION_RATE_SCALE), files at cf057432: `game/pipeline.json`, `game/constants.inputs.json`, `game/src/core/constants.generated.ts`
**Verdict:** pass

- **The declared question reads right.** It quotes CLAUDE.md rule 12 and sets one test per kind of constant: derived, sourced and provisional, matching the three labels the generator writes. The decision "The game constants review declares its question" licenses the `game/pipeline.json` edit, and the change follows the decision "A review answers its declared question". The question covers the whole of the stage's output and nothing beyond it.
- **a8b4d0dc is a pure rename,** like 2116670d (game-constants review 7): the value is still 10, README choice 2 is unchanged, and the constant stays on the PROVISIONAL list. The stage is current, and verify.py reports 0 errors.

The stage review recorded against the new question, game/reviews/constants-review-1.md, is Not accepted. Nine provisional values cite a README choice that does not name them. That is a defect in the inputs (`readme_choice` and the README text), not in the tool, which faithfully writes what the inputs say.
