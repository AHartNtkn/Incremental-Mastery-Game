# 116. Stress test of the puzzle-creation procedure on grade 4

**Status:** research (Claude, 2026-12-01); in progress. The procedure as agreed was run on grade 4 for the first time. It breaks in four places (§3). §4 derives the measures a candidate is judged on from Anthony's stated purposes; §5 says what is still open. Governs: how monument puzzles are generated, measured and chosen (note 76 §5, note 95). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Anthony, 2026-12-01 19:52 UTC: with grade 4's DAG done, build the monument puzzles, compute how many monuments the demo gets, and stress-test the procedure agreed for making them.

## 1. The procedure as agreed

Quoted from `understanding/anthony-chat-verbatim.md` (project files) and the notes.

- **What a puzzle is.** "A little slot to put in a declarative dragging interface. And then the API for that declarative dragging interface is basically a puzzle that could be solved in a bunch of different ways… based on the solution, you get a number out… it's not a question with a definitive answer" (line 890; the Euclid example: "constructing a particular figure in a minimum number of moves"). Zachtronics is named for that open-endedness (Anthony, 2026-12-01 20:00). Several metrics, part of the puzzle's API: "the number of moves, or… the number of unique moves… speed versus cost versus footprint", and "you can fixate on one particular aspect… without undoing previous progress" (915). Hand-made per topic, far fewer than skills, "much more complicated than the actual skill problems themselves" (905). One per monument (1070). Note 76 Prop. 8: opens when the units its moves use are learned, is not study, has a bounded rate and a persistent best.
- **How it pays.** Each puzzle a boost of the same nature, sized by how well it was solved (980); the boosts add, then multiply coin income (985; note 85 rule B). The score combines all the player's solutions: note 76 Prop. 8's hypervolume, which Anthony accepted on 2026-12-01 20:02 as the area of a radial chart of the metrics. Sizes by note 88 §4 (1035, 1040); monument prices by Rule M″ (1080).
- **How puzzles are made.** After the full DAG and its interfaces: "make lots and lots, sometimes hundreds of different puzzles… play them… pick the ones which are best, as well as which ones are the most unique… the standards really are the collection of puzzles as a whole" (910). The count: a maximal feasible set including the earliest-opening candidate, the choice among maximal sets favouring spread openings (note 95 P1, P2). Note 76 §5 leaves how candidates are generated and judged to be worked out.

## 2. What was run

- **The course.** Grade 4's reference path by note 90 Rule R (`game/tools/reference_path.ts` `referencePath` on `content/grade4/dag.json`, no monuments; 221 s): 172 daily returns, 283 buildings, Q = 1. With ℓ_max = 12 (the town's building files) and no puzzles, the coin schedule gives d = 0.4536 days of reference income per level (9.5 s).
- **Candidates.** Two generators, stored in `116-measurements/`. Each poses a *number workshop*: number cards on the table and a target; a move applies one skill to cards, which are used up, and puts its result down; done when the target is on the table. A target is the end of a random walk of 3 to 5 moves, so every candidate is solvable. Each candidate is solved exactly to its Pareto front up to 5 moves (breadth-first over states), its opening is the return after the last node introducing one of its skills is built on the path, and (second run) 400 random playouts measure how often random play reaches a best solution.
  - `units_workshop.py`: the moves are grade 4's units, the registered productions of `content/grade4/procedure/productions.py` (their own `run` and `in_bounds`), the 23 whose run takes and gives whole numbers. Metrics: moves, distinct units used.
  - `skills_workshop.py`: the moves are grade 4's whole-number skills (DAG nodes `add_multi`, `sub_multi`, `mul_1digit`, `mul_2by2`, `mul_tens_by_ones`, `div_exact`, `round`), each the operation its worked solutions compute. Metrics: moves, distinct skills, largest number written.

| Run | Candidates | Solved in ≤ 2 moves | One best point (no trade-off) | Trade-off and ≥ 3 moves | …and the best rare in random play (< 20%) |
|---|---|---|---|---|---|
| units | 300 | 254 | 295 | 2 | — |
| skills | 300 | 152 | 297 | — | 1 (opens at return 158) |

## 3. Where the procedure breaks

**B1. The kit cannot host an open-ended puzzle.** Grade 4's interfaces are compiled from stored worked solutions (note 56 §4): an item's state belongs to one bank problem (`CState.item`), and its offers are the steps of the methods still alive. 322 of the 389 compiled items have exactly one stored method; the most is 8. A slot built on them has at most as many solutions as stored methods, on a stored problem's numbers only. The skills' rules on arbitrary inputs exist only in the Python procedure (`productions.py`, 195 productions with `run` and `in_bounds`); nothing in the game can pose a skill on numbers a puzzle or the player chooses. So candidates can be generated and solved only on the procedure side today, and a playable puzzle needs the slot's moves to run the subject's rules in the game (the `run` of each production its moves use). This was hidden while the placeholders replayed gate items: they were one-route exercises, not puzzles.

*Since 8e654911 (rules run in the game).* An act on a template whose law binds ports (`number-field`, `number-board`, `chart-field`, `option-drop` and the other fields) is now taken on any pieces and judged by its production: in MCAS-2026-14, `add.fact` on a column pair no trace stores and `pv.compose` on any digits are accepted and judged right. The rules on templates that bind one piece are still offered only at stored steps: `pv.ones` (`tile-to-cell`), `copy` (`slot-fill`), `card.put`, `card.largest_left`, `card.smallest_left` (`card-drop`), `pv.all_zero`, `pv.zero_out`, `pv.place_of`, `ord.next`, `ord.place`, `name.periods` (`pv.ones` on a digit the trace never wrote: "move not offered"). Of grade 4's 284 families, those whose every rule binds ports can host a puzzle today (among the whole-number operations: `mul_tens_by_ones`, `div_exact`, `div_1digit`, `factors`); the column charts of `add_multi`, `sub_multi`, `mul_1digit`, `mul_2by2` and every card family cannot, because `pv.ones` or `card.put` stays a replay.

**B2. Unit-grain moves make puzzles smaller than the skill problems.** Grade 4's units are digit-level operations (`add.fact`, `pv.times10`, …). A workshop of units is solved in a handful of moves, while a gate item takes 17 to 27 commits (`add_multi` 21, `mul_2by2` 25, `factors` 26). That fails "much more complicated than the actual skill problems" (905). Moves at the grain of skills (DAG nodes, whose interfaces nest, `UNDERSTANDING.md` §4) are the reading that meets it, and they still open the monument by the units the moves use (a node's components), as Prop. 8 condition 1 requires.

**B3. Random generation does not produce trade-offs.** In both runs 98 to 99% of candidates have a single best point: one solution is best on every metric at once. Then the second and third metrics add nothing, and "fixate on one aspect… without undoing previous progress" (915) never arises: there is one thing to find. "Reach a target" makes the metrics move together (fewer moves means fewer skills and smaller numbers). A trade-off has to be built into the puzzle's structure, as Zachtronics' cycles against cost come from parallel parts that cost to place. That is a property of the family and its metrics, which are authored (note 76 §4 item 5: the puzzle and its metrics are chosen inputs), not of the instance a generator draws.

**B4. The count was slow to compute.** Note 95 P2 tests maximality with the coin calculation on the real path. One evaluation with four monuments first did not finish in 600 s; after bf2ee282 it takes 4 to 7 minutes, enough for §5's count.

## 4. What a candidate is judged on, from the stated purposes

Each measure is computed from the candidate's exact Pareto front and its play tree; none needs player data (decision 2026-11-24 "Research asks are about procedure only").

- **M1, open-ended (890): several solutions.** More than one distinct solution reaches the target.
- **M2, the metrics trade off (915): a front of at least two points.** With one point the extra metrics never pay a separate effort, against 915's reason for having them.
- **M3, a trick to find (915: the hint "tells them… there's some trick"): the best is rare in random play.** The share of random playouts that solve it on the front is small. This is the guess-rate test the items already meet (P §7.18 rule 9, gate G14), read for puzzles: a front that random play reaches does not ask for thought.
- **M4, more involved than a skill problem (905): the shortest solution takes more commits than the gate items of the skills it uses.** With moves at skill grain that is about a few skill applications each performed in full.
- **M5, the set (910): distinct thoughts.** Two puzzles whose best solutions use the same skills ask for the same thought; the set maximises the least pairwise distance between the skill sets of the puzzles' fronts, within note 95's feasible set, with openings spread (note 95 §2).

M1 to M4 admit a candidate; M5 and note 95 choose the set. "Most interesting thought" beyond these is Anthony's judgement in play (910: "they play them"), and grade 4 is a subject he can play (CLAUDE.md rule 10 bars Book I only).

## 4a. Families with a built-in trade-off (2026-12-01, after B3)

B3 says the conflict between metrics must come from the family. Three families were tried, each stored in `116-measurements/`:

| Family | Idea | Candidates | Front of ≥ 2 points | M2 and M3 (front ≥ 3, best < 2% of solutions) |
|---|---|---|---|---|
| `shop_workshop.py` | buy cards from a shop at a price per digit; moves against coins spent | 8 of 120 solvable within 6 moves | 0 | 0 |
| `heavy_or_light.py` | skills cost the work they write (digits); few heavy moves against many light ones | 187 | 1 | 0 |
| `closest_cards.py` | digit cards; build two numbers (each card once) and combine them with one skill; distance from a target against cards used | 200 | 141 | 95 |

The first two still "reach a target", so a state has few routes to it and the metrics still move together. The third is a different kind of board: the player builds the operands, every arrangement is a solution, and getting closer takes more digits, so precision trades against economy by construction (a median 294 solutions per candidate, and the best points are under 1% of them). It is built from grade 4's own skills (placing digit cards, `card.*`, the families `closest_left` and `round_cards`; the operation's skill: `add_multi`, `sub_multi`, `mul_1digit`, `mul_2by2`). It cannot be posed yet: placing a digit card (`card.put`) and writing a column's digit (`pv.ones`) bind one piece (B1).

## 4b. The first puzzle: "share it out" (2026-12-01)

A family whose every rule binds ports can be posed today (B1). Division's are all free, so the first family is `closest_cards` with division: digit cards and a target; make a number from some cards and divide it by one other card, each card once. Metrics: the quotient's distance from the target, cards used, what is left over. A nearer quotient takes a longer number and a divisor that leaves nothing is rarely the nearest, so the three pull apart.

The procedure runs as the grade 4 stage `puzzles` (`content/grade4/procedure/tools/puzzles.py`, after `dag`): 300 candidates drawn; every solution enumerated exactly and its front taken inside the box (a quotient more than a tenth of the target away counts nothing; one card more than there are and a remainder of 9 count nothing); M1 to M4 applied; the admitted candidate opening earliest on the reference path chosen (note 95 P1), ties to the rarest best. Each solution's worked solution is written by the taught method (`teacher.compose`, `teacher.divide`) and step-checked. The puzzle stores the intended solution and enough others that every rule any solution needs is a move (compileItem offers the rules of the stored solutions), so it opens when all of those are learned.

| Candidates | M1 | M2 | M3 | M4 | Chosen |
|---|---|---|---|---|---|
| 300 | 259 | 154 | 9 | 9 | opens at return 69; 366 solutions in the box; front (0, 5, 1), (19, 5, 0); 1.1% of solutions on it; the shortest front solution takes 20 commits against 17 for the longest division gate item |

It is posed by `interfaces/src/grade4/puzzles.ts` with compileItem on the grade 4 record's own templates, ports and roles, so its moves are the lessons' components. A solution is read off the carriers the state made validly (`Item.made`): a stated answer [q, r] whose every quotient digit is taken against one card b, whose other cards are each read once, with q·b + r the number those cards make. A route no stored solution takes (the cards 7, 8, 2, 4 shared by 6) solves it and scores (19, 5, 0) (`puzzles.test.ts`). To let a player act on the digits of a number they split themselves, an act's product is now read by component as its rule's stored products are (`act:<k>#<i>`, compile.ts).

M5 keeps one puzzle per family: two division puzzles ask for the same thought. More puzzles need more families, and the families richest in trade-offs (`closest_cards` with add, subtract, multiply, and the card families) wait on the one-piece templates (B1).

## 5. The count, and what is open

**The count.** First order, rule (b) (note 88 §4a) at k = 1 gives a_p = (h − δ₋)/(I_p + h): 0.083 for a puzzle opening at return 1, 0.095 at 80, 0.130 at 120, 0.356 at 160, 0.750 at 169, so at most 12 early or 8 spread. The exact calculation (game/src/core/coin-schedule.ts `coinSchedule` on grade 4's reference path, ℓ_max = 12, hypothetical monuments at chosen openings) is tighter, because Rule M″ binds before rule (b) does: late in the course the level due at a monument's opening costs more than the monument may. Evenly spread openings (returns 1 + ⌊168 i / n⌋): 4 and 5 are feasible, 6 is refused by Rule M″ at the fifth. All opening at once early (returns 1 to n): 6 and 7 are feasible, 8 is refused by Rule M″. So grade 4's demo holds **at most 7 monuments**, and **5** if their openings are spread over the course; the maximal set for real puzzles is computed on their own openings, about 4 to 7 minutes per evaluation.

**Open.**
- *Families.* Which board, moves and metrics give built-in trade-offs (B3) is authored content; this note does not choose it. A family is admitted when instances drawn from it pass M1 to M4 at a useful rate, which the generators here measure.
- *B1's rest.* A template that binds one piece names a stored step by where the piece is dropped, and only a stored step has a place reserved. Its act off the stored steps now names its inputs as a ports act does: the player picks the pieces it is made from, then drops the tile on a free cell (`compile.ts` `freeOne`, `ItemView.tsx`); the act is judged by its rule on them and its product sits off the chart. In MCAS-2026-14, `pv.ones` on a column sum the player made (15, response 5) is now taken and judged right, and on a sum below ten it is out of the rule's inputs. A rule whose ports mix sorts (`card.put`, `ord.next`, `ord.place`) has no ordered reading (note 104 §1) and stays at its stored steps. Column-arithmetic puzzles also need a chart sized over the operation family's Θ with places for the puzzle's own solutions (the rack layout has no cells); that is the next family's work.
- *Thresholds.* M3's cut and M4's margin have no source; G14's for items is the precedent.

No ask is sent yet: the family is content (rule 9 keeps content out of asks), and M1 to M5 are derived here.
