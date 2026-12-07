# 116. The puzzle-creation procedure, stress-tested on grade 4

## Philosophy: puzzle design and quality

> **Locked.** Approved by the project lead on 2026-12-03; plain wording on 2026-12-07. It changes only when the project lead approves the specific change. Propose edits; never make them.

**What puzzles are for.** Lessons and reviews teach the skills and check them. Puzzles are where the player gets to use those skills freely. Each puzzle is a building problem: the player puts together their own solution out of the tools they've learned, and any solution that works counts. The pleasure is in making something that's yours, and then finding a cleverer way to make it.

**Room to go deep.** A good puzzle keeps rewarding thought long after it's first solved. Seeing that better results exist tells the player there's a trick still to find. Hunting for it pushes them to understand their tools well enough to use them in ways no lesson showed.

**Made from the finished kit.** Puzzles are designed after the skill graph and its interfaces are complete, from those same components. A puzzle's moves are the moves the player learned in lessons.

**Held to the standard of a good puzzle game.** Each puzzle is a carefully designed piece of work, not a dressed-up exercise. It should be worth playing even for someone who isn't trying to earn anything from it.

**Scores fit the subject.** Each puzzle defines its own scores, chosen to suit what it's about: moves, pieces used, size, or whatever matters there. They're picked so that pushing on one costs something on another.

**Make designs, then choose.** We make many different designs and keep the good ones. A design that fails is dropped or replaced by a different one. It's never adjusted just to get past the tests.

**Qualities are measured, not assumed.** Whether a puzzle has several solutions, real trade-offs, a hard-to-find best answer and more depth than a skill problem is checked on its actual solutions, worked out in full.

**Judged as part of the set.** A puzzle is kept for what it adds to the whole collection. Two good puzzles that ask for the same thought make the set worse than one of them alone.

**Playing it is the final test.** Measurements can't tell whether a puzzle is interesting. Before a puzzle is kept, we play it through in the game and judge whether it asks for a thought worth having.

**Status:** procedure in use (Claude, 2026-12-01; rebuilt 2026-12-03 to generate designs and filter them, note 116 "Puzzle design and quality"). It runs as grade 4's `puzzles` stage. Open: M3's threshold, and the coin side of the count (ask 126). Governs: how monument puzzles are generated, measured and chosen (note 76 §5, note 95).

**The question.** The project lead, 2026-12-01 19:52 UTC: with grade 4's DAG done, build the monument puzzles, compute how many monuments the demo gets, and stress-test the procedure agreed for making them.

## 1. The procedure as agreed

Quoted from `understanding/project-lead-chat-verbatim.md` (project files) and the notes.

- **What a puzzle is.** "A little slot to put in a declarative dragging interface. And then the API for that declarative dragging interface is basically a puzzle that could be solved in a bunch of different ways… based on the solution, you get a number out… it's not a question with a definitive answer" (line 890; the Euclid example: "constructing a particular figure in a minimum number of moves"). Zachtronics is named for that open-endedness (the project lead, 2026-12-01 20:00). Several metrics, part of the puzzle's API: "the number of moves, or… the number of unique moves… speed versus cost versus footprint", and "you can fixate on one particular aspect… without undoing previous progress" (915). Hand-made per topic, far fewer than skills, "much more complicated than the actual skill problems themselves" (905). One per monument (1070). Note 76 Prop. 8: opens when the units its moves use are learned, is not study, has a bounded rate and a persistent best.
- **How it pays.** Each puzzle a boost of the same nature, sized by how well it was solved (980); the boosts add, then multiply coin income (985; note 85 rule B). The score combines all the player's solutions: note 76 Prop. 8's hypervolume, which the project lead accepted on 2026-12-01 20:02 as the area of a radial chart of the metrics.
- **How puzzles are made.** After the full DAG and its interfaces: "make lots and lots, sometimes hundreds of different puzzles… play them… pick the ones which are best, as well as which ones are the most unique… the standards really are the collection of puzzles as a whole" (910). The count: a maximal feasible set including the earliest-opening candidate (note 95 P1, P2).

## 2. The procedure

The project lead's procedure is generate, then filter (11-26 19:35; 12-03 01:26), with no cap on generation: "the plan isn't to generate a bunch of puzzles and throw them away. It's to generate puzzles until you have enough distinct and high quality puzzles" (12-03 01:38). The grade 4 stage `puzzles` (`content/grade4/procedure/tools/puzzles.py`, after `dag`) runs it:

1. **The design space**, every combination of:
   - **Chains of operations** that combine numbers made from digit cards: one of +, −, ×, ÷, or two of +, −, × (the course's whole-number skills, whose taught methods `tools/teacher.py` writes); 4 to 7 cards; numbers of up to 2, 3 or 4 digits; one of three target rules (the result of a random arrangement of all the cards, of some of them, or a whole number drawn evenly between the least and greatest result); and the scores kept besides the distance from the target (cards used, the largest number made, both, and for ÷ what is left over).
   - **Family designs**: every other grade 4 family whose givens are numbers, posed on numbers made from cards (rounding to a unit; adding like fractions, two or three of them; a fraction from a whole; a whole times a fraction; to and from mixed numbers; adding and subtracting mixed numbers; converting and regrouping units; turning degrees; thousands expressions). The family's own fixed givens (a denominator, a unit, a turn) vary across designs. Each answer is checked by the family's checker and written by the course's taught method, so the moves are the lessons' components. Families whose givens are pictures or stories (area, perimeter, angle diagrams, models) cannot take card-made givens and are not in the space. The cards, digits, target rules and scores vary as for chains.

   4,257 designs over 19 sets of skills.
2. **The count** (§5): at most one puzzle per set of skills the designs perform (M5), 19 sets.
3. **Generate** designs at random from the space, separately for each set of skills, until that set has a passing instance. There is no cap: a set whose designs all fail is a gap in the design space, reported as such.
4. **Draw** 300 instances of each design by its one fixed rule (the generator as a tool for finding a design's good numbers, design.md A7), enumerate every solution exactly, take the Pareto front inside the box, and **filter** by M1 to M4 (§4). Every front point's worked solution is written by the taught methods and step-checked.
5. **Choose**: per set of skills, the passing instance that opens in the fewest lessons on the DAG (B5), then the rarest best. Its stored solutions cover every rule a solution needs, and it is laid out on the place-value chart derived from them (`tools/chart.py`).

`interfaces/src/grade4/puzzles.ts` poses each puzzle with compileItem on the grade 4 record's own templates, so its moves are the lessons' components. A solution is read off the carriers the state made validly: a stated answer whose derivation makes numbers from cards, each card once, and which is those numbers combined by the design's operations. `puzzles.test.ts` plays each puzzle's intended solution and a route no stored solution takes.

## 3. Where the procedure broke, and the fix in each place

**B1. The kit could not host an open-ended puzzle.** Grade 4's interfaces were compiled from stored worked solutions and offered only their steps, so a slot had at most as many solutions as stored methods. *Fixed.* An act on a template whose law binds ports is taken on any pieces and judged by its production (8e654911), and an act on a template that binds one piece is taken off the stored steps with its inputs named as a ports act's are (`compile.ts` `freeOne`). Only a rule with a mixed signature stays at its stored steps (note 104 §1), and grade 4 has none (0 of its 233 signatures). A column puzzle is laid out on a place-value chart derived from its stored solutions; a route they do not take puts its products on its type's product carrier off the chart.

**B2. Unit-grain moves made puzzles smaller than the skill problems.** A workshop whose moves are single units is solved in a handful of moves. *Fixed.* Every design of §2 has the player perform whole skills (column addition, subtraction, multiplication, division) on numbers they built, through the lessons' own nested components, and M4 checks the result against those skills' own problems.

**B3. Random generation did not produce trade-offs.** In both 12-01 runs 98 to 99% of candidates had a single best point, because "reach a target" makes the metrics move together. *Not fixed by construction.* On 12-03 the target rule was changed until draws passed, which tunes the generator to the filter (note 116 "Puzzle design and quality"). The trade-off is now one of the filter's tests (M2) on designs generated broadly: boards where the player builds the operands from cards give a front of two or more points on 6,214 of 14,796 candidates (§4b).

**B4. The count was slow to compute.** One evaluation of the coin calculation with four monuments took 4 to 7 minutes. *Moot.* That calculation runs on the reference player, which the project lead ruled out on 2026-12-02 00:25 ("there is no reference anywhere"), so the count no longer uses it (§5).

**B5. Openings were read off the reference player.** The tie-break "opening earliest" (note 95 P1) was the return on the reference path. *Fixed.* A puzzle's monument opens once the node introducing each unit its moves use is learned (decision 2026-11-30 "A monument opens when the units its puzzle's moves use are learned"), and a node is learned only after its prerequisites. So no player opens it in fewer lessons than the nodes those nodes need, themselves included. That count, read off the DAG, is the puzzle's opening: the same for every player, with no simulated player (design.md Part D item 3: "openings, gates and puzzle order by the player's progress through the DAG").

## 4. What a candidate is judged on, from the stated purposes

Each measure is computed from the candidate's exact Pareto front and its worked solutions; none needs player data (decision 2026-11-24 "Research asks are about procedure only").

- **M1, open-ended (890): several solutions.** More than one distinct solution reaches the goal inside the box.
- **M2, the metrics trade off (915): a front of at least two points.** With one point the extra metrics never pay a separate effort, against 915's reason for having them.
- **M3, a trick to find (915: the hint "tells them… there's some trick"): the best is rare.** A player who has not found the trick reaches some front point at most as often as a player without a skill passes an item: the front holds at most MAX_GUESS = 0.05 of the solutions, the bound G14 holds random play to (P §7.18 rule 9; `interfaces/src/engine/presentation.ts`, read by `construct.guess_bound`). The front's whole share is bounded, not each point's, because the bonus pays from the first front point reached.
- **M4, more involved than a skill problem (905): the work the full bonus asks for exceeds the skill's gate item.** B_p reaches B̄_p only at the curated gap (`game/src/core/puzzles.ts`), so the full bonus asks for one solution at every curated front point. Their shortest worked solutions, summed, must take more commits than the gate items of the skills the design performs (the DAG nodes whose taught methods its operations are). On 12-01 M4 compared the shortest front solution with the gate items of the composite skills whose components the puzzle uses. Both parts failed on 12-03. M2's trade-off puts a cheap solution at one end of every front, so the shortest solution alone refused all 3 sum candidates M3 admitted. And comparing by full containment found no skill when the puzzle uses all but one of a skill's components (column addition with no column of zeros), so it compared with nothing and admitted every candidate.
- **M5, the set (910): distinct thoughts.** Two puzzles whose best solutions use the same skills ask for the same thought, so the set keeps one puzzle per set of skills (the DAG nodes of the design's operations).

M1 to M4 admit a candidate; M5 and note 95 choose the set. "Most interesting thought" beyond these is the project lead's judgement in play (910: "they play them"), and grade 4 is a subject he can play (CLAUDE.md rule 10 bars Book I only).

## 4b. Runs of 2026-12-03

- **Hand-designed kinds (withdrawn).** Four kinds (sum, difference, product, share) were designed by hand, and the target rule of the first three was changed until their draws passed. The project lead pointed out on 12-03 01:26 that this is not generate-then-filter, so the stage was rebuilt as §2.
- **Every design, 12 draws each.** 14,796 candidates: 13,361 pass M1, 6,214 M2, 222 M3, 221 M4. Six of the seven sets of skills have a passing puzzle; multiplication alone has none at 12 draws a design.
- **A batch of 120% of the count (withdrawn).** 9 designs, 300 draws each: one passed. The project lead ruled on 12-03 01:38 that generation has no cap, so the stage now runs to §2's stopping rule.
- **Generate until each set of skills passes (§2).** 27 designs, 300 draws each, 8,100 candidates: 7,285 pass M1, 3,703 M2, 242 M3, 242 M4. Every one of the 7 sets of skills has a puzzle, multiplication alone included (7 cards, numbers of up to 3 digits, scored on cards and the largest number made). Openings run from 4 lessons to 13, and front shares from 0.14% to 1.9%.
- **The family designs added (§2 step 1), M3 at MAX_GUESS.** Every design of the 19 sets, 300 draws each until its set passes: 2,306 designs, 691,800 candidates; 374,798 pass M1, 48,406 M2, 399 M3, 399 M4. Ten sets have a puzzle: the seven whole-number sets, rounding (7 cards, numbers rounded to the thousand), and adding and subtracting mixed numbers in tenths. The other nine families had no passing design among all of theirs, and every one fails at M3: the least front share of a design passing M2 is 18% (units, thousands expressions), 22% (like fractions), 29% (to mixed numbers), 50% (whole times a fraction) and 75% (turning degrees), and fractions from a whole never pass M2. These families have few solutions per board, so even a 2-point front holds more than one solution in twenty: a player without the trick would reach the best too often.
- **The pass rate of a design.** Of 40 designs drawn at random, 13 have a passing instance in 300 draws, about one in three.

## 5. The count, and what is open

**The count.** Note 95 P2's set is maximal under three conditions:
- fewer puzzles than skills;
- note 76 Prop. 8 for each puzzle;
- rule (b) and Rule M″, which are coin prices.

M5 keeps one puzzle per set of skills. Of the 19 sets the design space performs, 10 have a passing puzzle, so the count before the coin conditions is 10 (`sub-1`, `round-2`, `add-sub-3`, `mixed-add-4`, `add-5`, `mul-6`, `div-7`, `mixed-sub-8`, `add-mul-9`, `sub-mul-10`). The count itself is [note 142](142-puzzle-count-from-the-walls.md)'s, from the leave-one-out wall; with the content ending at the last lesson it waits on the project lead's choice in [note 138](138-coins-on-the-memory-clock.md) §5. The rest of the coin side is [ask 126](126-coin-prices-from-the-course-ask.md); the game's coin stages still price monuments on the stand-in until then.

**Open.**
- *M5 against P2.* Note 95 P2 favours more puzzles (coverage). M5 keeps one per set of skills, because two puzzles performing the same skills ask for the same thought ("the most unique", 910). Whether a second puzzle of a set of skills is worth its coverage has no source.

No ask is sent: the designs are content (rule 9 keeps content out of asks), M1 to M5 are derived here, and the coin side is already ask 126.
