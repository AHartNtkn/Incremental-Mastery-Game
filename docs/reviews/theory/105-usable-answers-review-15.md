# Theory review 15 of note 105: what makes every answer to a research ask usable (round 8, reader A)

- **Reviewer:** thread "Review note 105 round 8 (reviewer A)", reader A of round 8 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 15: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round.
- **Reviewed:** [note 105](../../theory/105-usable-answers-resolution.md) round 8 at `ca73635f`
  (method (b) of note 103 R2: R6 rederived whole). The round changed R6, R8's brief 5, §6's R6 row,
  §7's `puzzle-set-standard` and `research-asks.md` items, and the status line.
- **Checked against:**
  - `docs/research-asks.md` A1 to A9 (A2's input kinds, A4's three exits, A5); `procedure/ask.py`;
    every draft in `docs/ask-drafts/`;
  - `docs/workflow-correction.md` W1, W2, W6, W9, W10;
  - CLAUDE.md rules 2, 11 to 14 and its table "Find what governs your task"; decisions 2026-11-26
    "Research asks are constructed, not checked" and 2026-11-30 "A question a well-defined question
    can settle goes to the researchers";
  - notes 46 (R3), 68 (§§4, 5), 95, 103 (R2, R3) and 107 (R1);
  - the cases: note 102, its resolution and its row in `research-question-quality.md`; note 100
    reviews 10 to 16; note 101 review 1; note 104 at round 6 (`a0079ec5`, §§1 to 5) and its
    reviews;
  - reviews 1 to 14 of note 105, finding by finding.
- **Method.** [`105-usable-answers-review-15-check.py`](105-usable-answers-review-15-check.py)
  (same directory; reads git objects only) reproduces every quote below, lists each stored draft's
  objective rows, runs the two toy tables of B1 and B2, and counts, over every three-act table
  with 2 or 3 readings and values 0 to 2 where the status quo S is dominated by an act X, how often
  Laplace, maximin, Hurwicz (½) or minimax regret picks S (5,346 tables).

## Question

Does round 8's R6 give the right exit on every case it can meet, and on the stored ones? Are the
findings of reviews 1 to 14 resolved?

## Verdict

Not accepted. B1, B2 and B3 are blocking, and none has a live instance: on every stored draft and
on note 104 at round 6, R6 gives the exit the note says. E1 to E4 are editorial. Every blocking
finding of reviews 13 and 14 is resolved, and so is every editorial one, except that review 13
E5's suggested end state is withdrawn here as B3.

## Blocking findings

**B1. R6 makes every context of the operating point a reading, whatever the objective says about
contexts, and never says how several objective rows combine. Where the objective aggregates over
contexts, a pair the derivation separates is classed unseparated, and the tool builds an ask that
A4 and CLAUDE.md rule 11 stop. No live instance.**

- R6: "A reading is one context of the operating point (each context the operating-point instance
  holds …) together with a value of each input". A pair is unseparated unless one is "at least as
  good on every reading and better on at least one", or they tie. The source given is practice:
  "Reading 'better' across contexts is what the stored comparisons do" (check item 1).
- Contexts are not uncertain states. The game runs at all of them, and the objective row says how
  they count. The menus rule picks per menu, so per context suits it. Rule 11 ranks by "the least e"
  over a type's contexts, which is the `evidence` row of note 104 and an objective row of
  `pick-reading`.
- Take least e over two contexts, X = (0.5, 0.9) and Y = (0.6, 0.6) (item 1). Per context, neither
  dominates, so under R6 they are unseparated. The objective's own text gives Y. A4: "The
  derivation separates the options. Decide". CLAUDE.md rule 11: the construction stops "if the
  derivation already decides". Under R6 the same pair takes the third exit (or case 4) instead.
- Per-context dominance is safe for *dropping* under any objective that is monotone in each
  context's value. The defect is only in what it leaves unseparated.
- **Several objective rows.** Five of the seven stored drafts with an A4 carry two objective rows
  (`fidelity` and `menus`, `fidelity` and `evidence`, or two scheduler rows; item 1). R6's "good"
  names neither row. Taking every row as a coordinate gives "unseparated" wherever the rows
  disagree. Taking a stated order (as note 104 does, fidelity in §3 and then menus in §§4–5)
  decides it. On the stored drafts the rows never disagree, so the exits are the same either way.
- **Live instance:** none. On `pick-reading` the least-e objective ties every ordered option and
  per context the wider readings dominate. Both give the first exit.
- **For a pass:** say that "good" is what the objective rows state, both of these.
  - A context enters as the objective row aggregates it: per context where the row's objective is
    per context or per commit (the menus rule), and through its aggregate where the row states one
    (rule 11's least e).
  - Say how several objective rows enter: each as a coordinate of dominance, or in an order that a
    source gives.

  Say also what the source is for each.

**B2. With an infinite family, the second exit can decide an option that the objective ranks below
members of the family. No live instance.**

- R6's second exit: "One undominated class with one member: decide it". On a finite set this is
  sound, because the one undominated option then dominates every other. In an infinite family with
  no best member, every member is dominated by a later one and dropped. It need not be dominated by
  the option that is left.
- Toy (item 2): two contexts. X = (10, 0), and O_L = (0, L) for L = 1, 2, …. Each O_L is dominated
  by O_{L+1}, and X is dominated by none. So the undominated classes are {X}, and R6 decides X.
  Under Laplace, every O_L with L > 10 is above X, and there is no optimum. Hurwicz (½) is the same.
  Maximin ties X with every O_L. So X is the unique optimum under none of the four criteria. The
  case is note 25 C3(a)'s "only a supremum" on a part of the contexts, which the first exit is meant
  to catch.
- **Live instance:** none. In note 104 §5 (draft `pick-star-ports`) every finite option is below
  (O_L) for some L, so no option is undominated and the first exit applies, as R6 says.
- **For a pass:** let the second exit decide only an option that dominates or ties every other
  option. This follows on a finite set. Where an infinite family is not dominated by the option
  left, send the decision to the first exit. Have the tool take this from the family's stated
  argument (the "one entry" of R6's mechanism).

**B3. Case 4's end state keeps a dominated status quo, the one act that §3 item 2 and R6's own
"Why" say no criterion chooses. Its gloss also leaves out an excluded status quo, whose "keeps
running" breaks a sourced constraint. No live instance.**

- Case 4: "If that research note finds no sourced way to choose what runs among the undominated
  options, the dominated status quo keeps running, and the note states its cost" (item 3).
- §3 item 2: "An act that another beats on every reading is never chosen". R6's "Why": "A strictly
  dominated act is rejected by every criterion Milnor compares". Over the 5,346 tables of item 3,
  where S is dominated by X, S is among a criterion's optima 2,990 times, always together with X,
  and it is the unique optimum 0 times. Any act that dominates S is at least as good as S on every
  reading. So keeping S is the one choice that every source rejects, and the "cost" the note states
  is a loss with no reading that offsets it.
- This reopens what earlier rounds closed. Review 7 recorded "The dominated status quo is never
  kept, so the conflict with §3 item 2 and strong domination is resolved". Review 10 F2 objected to
  D4's outcome: "The dominated status quo then runs with no end stated". Round 8 makes that the
  stated end. Review 13 E5 asked for this end state ("the beaten status quo, with its cost
  stated"). That suggestion was wrong for the reason above, and this review withdraws it.
- **The gloss.** Case 4 begins "Otherwise", and its gloss names "the status quo dominated" or
  "more than two undominated classes". An excluded status quo (R6's "Exclusions first") with two
  undominated classes is neither of these. Only "Otherwise" catches it, and then "keeps running"
  runs an act that fails a sourced constraint. `lesson-refusal-cap` shows the shape: its status quo,
  "no bound", is "excluded by the finiteness constraint". It reached the first exit (ties), so it
  never met case 4.
- **Live instance:** none. The only stored case 4 is 102, whose decision note 104 now takes at its
  second and first exits.
- **For a pass:** give case 4 an end state that never runs an act that is dominated or excluded.
  For example, the research note lands an undominated option that dominates (or, for an excluded
  status quo, meets the constraint where) the status quo. That needs no ranking among the
  undominated options, only against what runs. If several do, say what the note does. Then
  restart at A1 with that option as the status quo. Or keep the status quo, and give a reason that
  survives §3 item 2. Name the excluded status quo in the gloss either way.

## Earlier rounds' findings

- **Review 13 (round 7, reader A).**
  - B1 is resolved. Contexts are named in the readings, weak dominance drops an option with the
    reason reviews 11 and 12 gave, and "On the cases" runs note 104 §§3–5 and its four drafts. On
    each stored draft R6 now gives the exit that note 104 at round 6 states. What "better" across
    contexts is measured by is B1 here, a new finding.
  - B2 is resolved. A4's artefact gives "dominates, with the winner", and the tool computes from it.
  - E1 is resolved ("Exclusions first"). The example it uses is E1 here.
  - E2 is resolved. A learner range is "not a reading", and the residual and R8's brief 5 name it.
  - E3 is resolved. §7 points the decision's **Governs:** line and note 95's status line at the
    commit that holds the draft.
  - E4 is resolved. A5's and A6's sentences are struck. The route §7 gives in their place is E3
    here.
  - E5 is answered, but the answer is B3 here.
- **Review 14 (round 7, reader B).**
  - B1 is resolved, as review 13 B1. §6 and "On the cases" for 102 now agree: S is dominated.
  - B2 is resolved. "A finite family enters as its members. An infinite family is compared by a
    stated argument over its parameter." How the second exit treats such a family is B2 here.
  - E1 is resolved ("taking the first case that applies"; the second exit applies "whether or not
    it is the status quo").
  - E2 is resolved. The "each built case has a measured instance" scoping is gone.
  - E3, E4 and E5 are resolved, as review 13 E2, E3 and E4.
  - E6 is resolved ("A refusal is an exit under R7").
- **Reviews 1 to 12** stay resolved, as reviews 13 and 14 recorded. Round 8 touched none of R1 to
  R5, R7 or §§1 to 4.

## Checked (holds)

- **Weak dominance on a finite set.** It is transitive and irreflexive, so some option is
  undominated. A single undominated option dominates every other, and a tie merged into a class
  keeps every dominance. The "Why"'s argument that a weakly dominated act is never the unique
  optimum holds for minimax regret too: the regrets are pointwise no larger.
- **The stored exits under round 8.** `pick-set-or-ordered`: second exit, (ordered). `pick-fixed-ports`:
  second exit, (H), as note 104 §4 decides at round 6. `pick-star-ports` and `pick-reading`: first
  exit (no option undominated). `carrier-per-act`: first exit (tie). `lesson-refusal-cap`: the
  status quo excluded, the rest tied, first exit. `regime-l-terminal-value`: first exit (infinite).
  Note 104 §5 now hands its supremum case to this note, and R6's first exit names it.
- **102.** Options 3 and 4 fail the `conventions` and `offers` constraint rows. S is dominated by
  option 2, and options 1 and 2 are unseparated: case 4, so no ask is built and D4 cannot occur.
- **No conditional ask.** Case 4 narrows by research note first and then restarts at A1, so Q19 and
  the A2 parser stand.
- **Method.** Note 103 R2's alternation holds: round 7 used (a), round 8 (b).

## Editorial (no change to what the procedure does on a stored case)

- **E1. The exclusion example names an objective row.** "Exclusions first" drops an option that
  fails "an input row of kind constraint", and cites "`pick-fixed-ports`'s (S) under rule 7(a)".
  In all three of note 104's drafts, rule 7(a) is the `fidelity` row, of kind objective (item 4),
  and "On the cases" calls the same (S) "dominated". Cite a constraint row, or treat (S) as
  dominated in both places. The exit is the same either way.
- **E2. The "Why" calls review 14's check random.** It says "20,000 and 21,384 random tables".
  Review 14's were every table "with 2 or 3 states, values 0 to 2", by brute force (item 5).
- **E3. §7's route for "a pair that needs several quantities".** It says such a pair "is split by
  R5 (c) into components, whose mixed settings give more than two undominated classes". R5's
  components are "the separate things that land". A5's own example ("exists, is finite and is
  attained") is three facts about one setting, not three things that land, so no component split
  applies. Mixed settings also *may* give more than two classes, not *do*. State what such a pair
  does under one unknown: one indicator P that conjoins the facts (R4), or A2's exit.
- **E4. Note 103 R3 asks for two commits.** Round 8's one commit carries citation fixes (review 13
  E3 and review 14 E4, the references to the withdrawn draft) along with the R6 defect fix. Keep
  them apart from the next round on.

## Handed on

None. Every finding is on the note's text.
