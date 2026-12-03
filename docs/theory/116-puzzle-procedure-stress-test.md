# 116. The puzzle-creation procedure, stress-tested on grade 4

**Status:** procedure in use (Claude, 2026-12-01, resumed and finished for grade 4 on 2026-12-03). The procedure as agreed was run on grade 4; it broke in four places (§3), each now fixed in the procedure itself. It runs as grade 4's `puzzles` stage and gives three puzzles (§4b). Open: the thresholds of M3 and M4, more families, and the coin side of the count, which waits on ask 126 (§5). Governs: how monument puzzles are generated, measured and chosen (note 76 §5, note 95).

**The question.** Anthony, 2026-12-01 19:52 UTC: with grade 4's DAG done, build the monument puzzles, compute how many monuments the demo gets, and stress-test the procedure agreed for making them.

## 1. The procedure as agreed

Quoted from `understanding/anthony-chat-verbatim.md` (project files) and the notes.

- **What a puzzle is.** "A little slot to put in a declarative dragging interface. And then the API for that declarative dragging interface is basically a puzzle that could be solved in a bunch of different ways… based on the solution, you get a number out… it's not a question with a definitive answer" (line 890; the Euclid example: "constructing a particular figure in a minimum number of moves"). Zachtronics is named for that open-endedness (Anthony, 2026-12-01 20:00). Several metrics, part of the puzzle's API: "the number of moves, or… the number of unique moves… speed versus cost versus footprint", and "you can fixate on one particular aspect… without undoing previous progress" (915). Hand-made per topic, far fewer than skills, "much more complicated than the actual skill problems themselves" (905). One per monument (1070). Note 76 Prop. 8: opens when the units its moves use are learned, is not study, has a bounded rate and a persistent best.
- **How it pays.** Each puzzle a boost of the same nature, sized by how well it was solved (980); the boosts add, then multiply coin income (985; note 85 rule B). The score combines all the player's solutions: note 76 Prop. 8's hypervolume, which Anthony accepted on 2026-12-01 20:02 as the area of a radial chart of the metrics.
- **How puzzles are made.** After the full DAG and its interfaces: "make lots and lots, sometimes hundreds of different puzzles… play them… pick the ones which are best, as well as which ones are the most unique… the standards really are the collection of puzzles as a whole" (910). The count: a maximal feasible set including the earliest-opening candidate (note 95 P1, P2).

## 2. The procedure

The grade 4 stage `puzzles` (`content/grade4/procedure/tools/puzzles.py`, after `dag`; about 10 s) runs it, family by family:

1. Draw 300 candidates of the family (a seeded draw of its givens).
2. Enumerate every solution of each candidate exactly and take its Pareto front inside the metrics' box.
3. Admit a candidate that passes M1 to M4 (§4); every front point's worked solution is written by the taught method (`tools/teacher.py`) and step-checked as it is written.
4. Choose the family's puzzle: the admitted candidate that opens earliest (§3, B5), ties to the rarest best (M3). M5 keeps one puzzle per family (§4).
5. Store the intended solution and enough others that every rule any solution needs is a move (compileItem offers the rules of the stored solutions), lay the puzzle out as its operation's lessons are (the place-value chart of `tools/chart.py`, derived from its stored solutions as a lesson family's is, note 79 §2.2, note 101), and write `puzzles/<family>.json`.

`interfaces/src/grade4/puzzles.ts` poses each stored puzzle with compileItem on the grade 4 record's own templates, ports and roles, so its moves are the lessons' components (interfaces-in-anthonys-words §8). A solution is read off the carriers the state made validly (`Item.made`): a stated answer whose derivation reads some cards, each once, and which is those cards' numbers combined by the family's operation. `puzzles.test.ts` plays, for every puzzle, the intended solution (scored at the curated best) and a route no stored solution takes (written by the stage, scored by what it made).

## 3. Where the procedure broke, and the fix in each place

**B1. The kit could not host an open-ended puzzle.** Grade 4's interfaces were compiled from stored worked solutions and offered only their steps, so a slot had at most as many solutions as stored methods. *Fixed.* An act on a template whose law binds ports is taken on any pieces and judged by its production (8e654911), and an act on a template that binds one piece is taken off the stored steps with its inputs named as a ports act's are (`compile.ts` `freeOne`). Only a rule with a mixed signature stays at its stored steps (note 104 §1), and grade 4 has none (0 of its 233 signatures). A column puzzle is laid out on a place-value chart derived from its stored solutions; a route they do not take puts its products on its type's product carrier off the chart.

**B2. Unit-grain moves made puzzles smaller than the skill problems.** A workshop whose moves are single units is solved in a handful of moves. *Fixed.* The families of §4b make the player perform whole skills (column addition, subtraction, division) on numbers they built, through the lessons' own nested components, and M4 (§4) checks the result against the skill's own problems.

**B3. Random generation did not produce trade-offs.** In both 12-01 runs 98 to 99% of candidates had a single best point, because "reach a target" makes the metrics move together. *Fixed by the family's construction*, not by the draw: the player builds the operands from digit cards, so every arrangement is a solution, and the target is the result of one arrangement that uses every card, so only all the cards reach it exactly and fewer cards come only near it. The conflict between distance and cards then holds on every candidate rather than on those a typed target range happens to suit (with a typed range, 14 of 40 sum candidates had a front of two points; with the drawn target, 228 of 300).

**B4. The count was slow to compute.** One evaluation of the coin calculation with four monuments took 4 to 7 minutes. *Moot.* That calculation runs on the reference player, which Anthony ruled out on 2026-12-02 00:25 ("there is no reference anywhere"), so the count no longer uses it (§5).

**B5. Openings were read off the reference player.** The tie-break "opening earliest" (note 95 P1) was the return on the reference path. *Fixed.* A puzzle's monument opens once the node introducing each unit its moves use is learned (decision 2026-11-30 "A monument opens when the units its puzzle's moves use are learned"), and a node is learned only after its prerequisites. So no player opens it in fewer lessons than the nodes those nodes need, themselves included. That count, read off the DAG, is the puzzle's opening: the same for every player, with no simulated player (design.md Part D item 3: "openings, gates and puzzle order by the player's progress through the DAG").

## 4. What a candidate is judged on, from the stated purposes

Each measure is computed from the candidate's exact Pareto front and its worked solutions; none needs player data (decision 2026-11-24 "Research asks are about procedure only").

- **M1, open-ended (890): several solutions.** More than one distinct solution reaches the goal inside the box.
- **M2, the metrics trade off (915): a front of at least two points.** With one point the extra metrics never pay a separate effort, against 915's reason for having them.
- **M3, a trick to find (915: the hint "tells them… there's some trick"): the best is rare.** The front holds under 2% of the solutions. This is the guess-rate test the items already meet (P §7.18 rule 9, gate G14), read for puzzles.
- **M4, more involved than a skill problem (905): the work the full bonus asks for exceeds the skill's gate item.** B_p reaches B̄_p only at the curated gap (`game/src/core/puzzles.ts`), so the full bonus asks for one solution at every curated front point. Their shortest worked solutions, summed, must take more commits than the gate item of the skill the family performs (the family's `skills`, DAG nodes). On 12-01 M4 compared the shortest front solution with the gate items of the composite skills whose components the puzzle uses. Both parts failed on 12-03. M2's trade-off puts a cheap solution at one end of every front, so the shortest solution alone refused all 3 sum candidates M3 admitted. And comparing by full containment found no skill when the puzzle uses all but one of a skill's components (column addition with no column of zeros), so it compared with nothing and admitted every candidate.
- **M5, the set (910): distinct thoughts.** Two puzzles whose best solutions use the same skills ask for the same thought, so the set keeps one puzzle per family.

M1 to M4 admit a candidate; M5 and note 95 choose the set. "Most interesting thought" beyond these is Anthony's judgement in play (910: "they play them"), and grade 4 is a subject he can play (CLAUDE.md rule 10 bars Book I only).

## 4b. The families and the puzzles (run of 2026-12-03)

Every family deals digit cards and a target. The player makes numbers from the cards, each card once, combines them with one of the course's operations, and aims at the target. Metrics: how far the answer is from the target, and how many cards are used (for division also what is left over). The box counts a result within a tenth of the target, and every card count. The board and its pieces are the lessons' own: the cards are numbers to drag, each number made is written into the place-value chart (`pv.split`) as a lesson's given numbers are, and the column work is the lesson's.

| Family | Skill it performs | Candidates | M1 | M2 | M3 | M4 | Chosen puzzle |
|---|---|---|---|---|---|---|---|
| `sum` (make two numbers and add them; 6 or 7 cards) | `add_multi` | 300 | 300 | 228 | 82 | 82 | cards 6 8 1 0 2 5 9, target 9,886; front (0 away, 6 cards), (19, 5); 0.3% of solutions on it; opens after 8 lessons |
| `difference` (make two numbers, take the smaller from the larger; 5 or 6 cards) | `sub_multi` | 300 | 300 | 143 | 41 | 41 | cards 5 4 9 1 4 3, target 9,531; front (0, 6), (1, 5); 1.7%; opens after 8 lessons |
| `product` (make two numbers and multiply them, in the course's shapes: up to four digits by one, two by two; 4 or 5 cards) | `mul_1digit`, `mul_2by2` | 300 | 297 | 4 | 0 | 0 | none: products are too coarse for fewer cards to come near, so a front is almost always one point. Not admitted |
| `share` (make a number and divide it by one other card; 5 to 7 cards; the 12-01 family) | `div_1digit` | 300 | 259 | 154 | 9 | 9 | cards 4 8 5 7 6 5 3, target 613; front (9 away, 5 cards, 1 left), (11, 5, 0); 1.6%; opens after 14 lessons |

The puzzle that `share` chose changed from 12-01's, because the opening is now counted on the DAG and not on the reference path.

## 5. The count, and what is open

**The count.** On 12-01 the count was put at most 7 monuments, and 5 if their openings are spread. That came from the coin calculation (rule (b) and Rule M″ of note 88, `coinSchedule`) on the reference path. Anthony ruled the reference player out on 12-02, so that ceiling does not stand. Note 95 P2's feasible set has three conditions:
- fewer puzzles than skills: 3 against 301;
- note 76 Prop. 8 for each puzzle: each opens by its units, is not study, and has a bounded rate and a persistent best, by construction;
- rule (b) and Rule M″: these are coin prices, and prices from the course alone are [ask 126](126-coin-prices-from-the-course-ask.md).

So the set today is every admitted family's puzzle, three, which is maximal in the pool under the first two conditions. The game's existing coin stages (`game/reference-path`, `game/coin-schedule`) still run, on the reference player, so that the monuments can be priced and bought in the demo. Their prices are stand-ins until ask 126 is answered, which may then refuse a monument or admit more.

**Open.**
- *Families.* More puzzles need more families. A family is admitted when its candidates pass M1 to M4 at a useful rate, which the stage measures. Candidates whose trade-off comes from the board: rectangles from cards, area near a target against perimeter (`area_perimeter`); fractions from cards near a value against the size of the denominator; rounding boards (`round_cards`). Product needs a third metric or another board.
- *M5 against P2.* Note 95 P2 favours more puzzles (coverage). M5 keeps one per family, because two puzzles of one family ask for the same thought ("the most unique", 910). Whether a second puzzle of a family is worth its coverage has no source.
- *Thresholds.* M3's 2% has no source; G14's bound for items is its precedent.

No ask is sent: the families are content (rule 9 keeps content out of asks), M1 to M5 are derived here, and the coin side is already ask 126.
