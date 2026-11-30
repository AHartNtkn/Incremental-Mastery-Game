# Theory review 5 of note 110: bounding every act at a commit site, undo and the test's cap (round 3, reader A)

- **Reviewer:** thread "Review note 110 round 3 (reviewer A)", reader A of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 5: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `433f2a3c`
  (round 3: defect fixes `e05591ac` by patching, note 103 R2 method (a); side and citation fixes
  `433f2a3c`, R3) and its index row. The note is unchanged on main at `42d5460a`.
- **Checked against:**
  - every finding of reviews [1](110-undo-and-test-tries-review-1.md), [2](110-undo-and-test-tries-review-2.md),
    [3](110-undo-and-test-tries-review-3.md) and [4](110-undo-and-test-tries-review-4.md);
  - note 68 §§1, 2, 4 and 5, and the decisions 2026-11-26 "A lesson item allows three tries at each
    commit site" and 2026-11-30 "Every lesson and guide is bounded at each commit site, over all
    methods";
  - note 44 items 1–4, the finiteness paragraph after item 4, and Q3; note 42 Q2 step 1; note 46 R3;
    note 103 R2 and R3;
  - note 67 §4 as it stands at `42d5460a`; `procedure/durations.py`; `docs/reviews/tools/durations-review-2.md`
    and `session-review-1.md`; the decisions 2026-11-30 "Durations read the tries per site that theory
    110 publishes" (now superseded), "Durations drop tries per site and price a lesson's failed Done
    after each act (theory 110 round 3)" and "Durations price a scored item's repeated wrong commits
    exactly (durations review 3)";
  - the decision 2026-11-24 "Interfaces never perform a step that is a skill" (Consequences);
    brainstorm 07 §5 (its table, "Previews") and §8; brainstorm 08's G2 and `gates.ts` `g2ModeBlind`;
  - the session as it runs: `interfaces/src/engine/session.ts`, `guide.ts`, `compile.ts` (`enabled`,
    `apply`, `alive`, `budget`, `site`, `grade`), `game/src/ui/ItemRunner.tsx`, `game/src/content/stub.ts`,
    `fallback.ts`;
  - CLAUDE.md rules 1, 2, 9 and 11 and "Never leave two live versions"; `docs/research-asks.md`
    A2, A4 and A5; `procedure/ask.py` (no draft for this note in `docs/ask-drafts/`);
  - Kruger, Wirtz and Miller (2005), doi:10.1037/0022-3514.88.5.725, and O'Hara and Payne (1999),
    doi:10.1006/ijhc.1998.0234, as review 3 read their records.
- **Method.** [`110-undo-and-test-tries-review-5-check.ts`](110-undo-and-test-tries-review-5-check.ts)
  (same directory; run as its header says; writes nothing; about 50 s). It applies round 3's §3
  (3a, 3c, 3d and 3f; 3b dropped) as a filter on the running session's offers. It then searches every
  play-through as a graph of session states, memoized, so a cycle shows an unbounded run. Acts are
  commits (the right response and the listed wrong ones), undo and Done. It runs in lesson, test and
  guide mode, under three undo options: none (U3, which is also "undo set aside"), U2 with u = 1 a
  site, and free undo (U0, today's session). Items: the compiled 27 + 45 fixture of `compile.test.ts`;
  117 compiled grade 4 bank problems (every non-chart one-method item with s ≤ 4, and every non-chart
  item of two or more methods with s ≤ 9, eight of them); all 14 stub items and a fallback item, each
  with budget 1 (3d). It also shows what a test with no undo still allows (§4 of the script).

## Question

Does round 3 resolve every blocking and editorial finding of reviews 1–4? Do §3's bounds hold on
every item the session runs, in every mode, once 3b is gone? Does §4 take each exit the procedure
allows, from the inputs' own words? Do the citations say what the note says they do?

## Verdict

Not accepted. There is one blocking finding.

- **B1.** §4c leaves the lesson open by a minimax "over an undeclared class". Note 46 R3 admits a
  minimax only over a declared range. Over the two kinds of law the note names, minimax regret selects
  U2; it does not tie. The tie that 68 §4 found needs note 42 Q2 step 1's declared class and laws under
  which each option never encodes, and the note gives neither. The test side names no exit at all.

There are four editorial findings, E1 to E4.

**What holds.** Every blocking finding of rounds 1 and 2 is resolved (table below). §3's bounds hold
on all 133 items probed, in every mode, with undo set aside and under U2 (u = 1). Free undo loops on
every item where an undo can be made. 3c changes no lesson of a compiled item, 3f's bound
(submissions at most acts + 1) holds, and no run reaches a state with no act while the item is open.

## Measured (check items 1–3)

All 133 items pass every check. Two of them in full:

| Item | Mode | Undo | Max kept | Max commits | Max refused | Max undos | Max Done | Bound (note 110) |
|---|---|---|---|---|---|---|---|---|
| fixture q1 (budget 4, s 6, s_g 4) | lesson | none | 4 | 14 | 11 | 0 | 15 | kept ≤ 4; refused ≤ 2s + 1 = 13; Done ≤ acts + 1 |
| | test | none | 4 | 4 | 0 | 0 | 1 | commits ≤ budget = 4 |
| | test | U2, u = 1 | 4 | 10 | 0 | 6 | 1 | budget + s = 10 commits, s = 6 undos (§4b): attained |
| | guide | none | 4 | 12 | 9 | 0 | 1 | s_g = 4 accepted; 2s_g + 1 = 9 refused: attained |
| NYSTP-2024-11 (2 methods; budget 6, s 9, s_g 6) | lesson | none | 6 | 20 | 15 | 0 | 21 | 2s + 1 = 19 |
| | test | U2, u = 1 | 6 | 15 | 0 | 9 | 1 | budget + s = 15, s = 9: attained |
| | guide | none | 6 | 18 | 13 | 0 | 1 | 2s_g + 1 = 13: attained |

- Free undo: a cycle on every item in every mode, except a guide of one step, so L1 is the one loop
  left, as §3e and §4d say. A one-step guide cannot loop: its only kept commit finishes the walk, and
  `ItemRunner` disables undo then.
- U2 in a lesson or guide was searched over right commits only. With refusals as well the fixture's
  state space passes 1.6 million. Refusals are bounded per site whatever undo does, because
  `refusedAt` survives an undo.
- 3d holds on the hand-written items: with budget 1, 3c offers nothing after the one commit, in every
  mode. On those items 3c does change a lesson (after the right answer the session still offers the
  answer move today). The note claims "changes no lesson" only for compiled items, and that claim
  holds: no compiled item reached kept = budget in a lesson with a commit still offered.

## Blocking finding

### B1. §4c's "minimax ties U2 and U3" is over an undeclared class, and the laws it names select U2

**What the note says.** §4c, Lesson: "Under note 46 R3, the learning value of withdrawing a right
commit (switching methods) enters only as a sourced convention or as a minimax over a declared range,
and none is declared. Over an undeclared class, some law values the switch and some does not, so
minimax ties U2 and U3. This is A4's first exit, as in 68 §4." §4b: "On note 44, U3 < U2 in U and H.
On note 42 they are equal."

**The defect.**
- **R3 has no minimax over an undeclared class.** Note 46 R3: a learner quantity enters "only as a
  declared convention with a stated source, or a minimax over a declared range". The note says none is
  declared, then takes a minimax anyway.
- **The laws it names do not tie.** Take the two kinds of law the sentence names, with bias as 68 §5
  measures it (node-days held, less the time of attempts).
  - Where the switch has value (the unit encodes only for a player who can change method), U3 can
    lose the node. Its regret is large, or unbounded if the node is never held.
  - Where the switch has none, U2 loses at most the time of the undos and re-commits that §4b
    already bounds (s undos and s commits).
  - So the largest regret is U3's, and minimax regret picks U2. That is A4's second exit, not the
    first.
- **What 68 §4 actually did.** It used a declared class, note 42 Q2 step 1's ("any probability of
  encoding at either opportunity, including zero or one and dependence on the first practice
  record"). It showed that every option meets a law in that class under which the node is never held,
  so every regret is infinite and the options tie. The same can probably be shown here. In that class
  the encoding may depend on the practice record, so a law can withhold encoding from a record that
  holds an undo, and that law makes U2's regret infinite too. But the note neither names the class
  nor shows a law for each side. A4 asks for "the option's objective value or bounds" and "whether
  that value is finite" for each option. The note records them for neither.
- **The test side names no exit.** §4c, Test: the options "differ in which answer changes survive",
  and Kruger et al. do not give a change's worth. No class is named, no value or bound is recorded,
  and the A4 exit is not stated. It may be the same tie, or A5's "go back to A2 for the missing input"
  for a sourced range. Which one it is decides whether the gap is "the pending decision becomes the
  objective itself" (A4's first exit) or a missing input row (A2). The note's last paragraph treats
  both modes as a missing range.
- **Why it blocks.** §4c's result is what the round lands for undo: open in each mode, as Claude's own
  research. As written, the lesson's stated derivation decides U2, and the test's states no
  derivation. The outcome may well survive, but only once the derivation is the one the note claims.

**Against.** Note 46 R3; `docs/research-asks.md` A4 (the record each option needs, the three exits)
and A5's exit; note 68 §4 as the precedent the note cites; CLAUDE.md rules 1 and 2.

**For a pass.** For each mode, name the declared class (note 42 Q2 step 1's, as 68 §4 does, or a
sourced range). Give each option's regret or bound in it, and show the laws that make them tie. If
they do not tie, take the exit that follows. If what is missing is a sourced range (68 §4's "What is
missing"), say so as an A2 gap and name it per mode, as 68 §4 does for N.

## Editorial findings

- **E1. §4b's account of what U3 removes in a test is too narrow, and review 3's E5 is only partly
  resolved.**
  - §4b: "U3 removes only the changes that need a slot freed: a slip on a method's longest route."
    It also removes every change to a right commit. A done step is no longer enabled, so in a test with
    no undo a right answer can never be changed (check item 4: after a right `add.tens`, no `add.tens`
    response is offered). That covers Kruger et al.'s right-to-wrong changes and switching methods
    after a right commit narrowed `alive` (after `add.tens`, only `tens_first` is alive).
  - "A method's longest route" also understates the reach. On an item with one method, the budget is
    that method's length, so every slip needs a slot freed. 109 of the 117 grade 4 items probed have
    one method, so on them U3 removes every correction.
  - "U2 with u = 1 keeps one change per site, the case that study counts" still says more than the
    method shows. Review 3 E5 noted that eraser marks record that an answer changed, not how many
    times. Round 3 added the DOI and "one study", but not this.
  - None of this changes the round's result, since the test is left open. But it is the description
    the open research will price.
- **E2. Rule 6 publishes no field, and the governs line names one no tool reads.**
  - `procedure/durations.py` and note 67 §4 (since `2bd350ba`) refuse an item unless it publishes
    `cap.done_after_act`, citing "theory 110 §3". The note never names that field. Rule 3 names
    `cap.kept_at_commit`, but rule 6 names nothing, and the status line and index row govern
    `cap.kept_at_commit`, `cap.undo` and `cap.tries_per_site`.
  - `cap.tries_per_site` is now read by no tool (the durations decision that read it is superseded),
    and of §4's options only U1 in a test would define it.
  - Name `cap.done_after_act` in rule 6 and the governs line. Drop `cap.tries_per_site`, or say it
    is defined only if U1 is taken for tests.
- **E3. 3f leaves two cases unstated.**
  - **The guide's submission.** `Session.submit` ends only a test (`if (this.mode === "test")`), so
    in guide mode the session alone repeats Done without end, as it did in a lesson (L6). The game
    bounds it: `ItemRunner` disables Done until the walk is done, and its first press calls `onDone`.
    §1 lists L6 for the lesson only, and 3f and rule 6 are for the lesson only. Say that the guide's
    bound is the runner's, or put the guide under rule 6.
  - **What counts as an act.** 3f says "an act (a commit or an undo)". A refused commit is a commit the
    session logs. If it did not count, then after a failed Done and three refusals the ended item would
    offer no Done. `ItemRunner` needs that Done to hand the failed verdict on to the corrective walk
    (session review 1). The search counted refused commits as acts, and then 3f holds with no dead
    end. Say so.
- **E4. Wording left from earlier rounds.**
  - The round-3 header says "the lesson's evidence is restated as an extension". §4b says O'Hara and
    Payne "is not used". The header should say what §4b does.
  - The status line ("U1 (in a lesson)") and the index row ("U1 excluded in lessons") omit the guide,
    where §4c also excludes U1.
  - 3e is headed "What 3a to 3d bound" but lists 3f's bound, and it comes after 3f.

## Checked (holds)

- **2.5 (review 3 B1, review 4 B1).** The decision's Consequences are quoted exactly: "lessons and
  tests offer the same moves and compute the same things, differing only in feedback after a move".
  So is 07 §5's table ("Moves offered | same | same"; "Submission | names the unmet requirement;
  retry | pass or fail; one submission"). The derivation reads the term from the texts that use it, as
  A4 asks. G2 compares `Session.offers()` (`g2ModeBlind`) and states, and walks no undo. Submit and
  undo are logged as `unit: "glue"`. The table makes submission differ by mode. So "the same moves"
  does not reach undo, and per-mode undo agrees with note 67 §4's per-mode `cap.undo`. 07 §5's
  "Previews" ("try a move and take it back for free") is about a drag before its commit, not undo, so
  it does not bear on this.
- **3c in every mode.** No compiled item reached kept = budget in a lesson with a commit offered, under
  no undo, U2 or free undo. The argument (every kept commit is a step of every alive method) is the
  one review 3 gave. "What it removes" now holds with undo (review 4 E2): the act's mark stays in the
  log (2.7), and under U3 no such act exists.
- **3b dropped (review 4 B2).** The slip-and-correct run passes again within the budget (check
  item 4 (b): after a slip at `add.tens`, both `add.tens` responses are still offered). Test commits
  stay at most `budget` without undo (measured).
- **3f and rule 6 (review 4 B3).** On every item and mode, (submissions − acts) is at most 1 on every
  run, and under U3 no run reaches a state with no act while the item is open. The rule removes no
  verdict, because `grade` is a function of the state and `submit` adds only `kept`. The durations
  builder now prices it (note 67 §4, `2bd350ba`). It prices one failed Done per act, and that matches
  3f on completed runs: the run ends by a pass or by the third refusal, so failed Dones are at most
  the acts.
- **U4 excluded, no ask (review 3 B2, review 4 B4).** The quotes are exact: note 44 item 1 ("Expand
  the published task protocol into its possible executions"), item 2 ("Use one count per kind of
  commit"; "Include other timed interface actions only through declared features"), the finiteness
  paragraph ("Unrestricted pauses, retries within an item ... One must declare what time the model
  covers, including any bounds on those actions"), and Q3 ($\sum_i n_i H_i\le B$; "Each summand bounds
  its corresponding execution"). Item 2 counts the re-commit, so a declaration cannot leave it out.
  With it counted, U4's executions are U0's and no H bounds them. 68 §1 item 1 and §2 read the same
  paragraph about runs in the same way. A4's second exit applies, U4 and U0 are treated alike, and no
  ask is built, so A2's and A6's exits (review 3 B2's second part) are moot.
- **O'Hara and Payne, and the 1998 claim (review 3 B3, review 4 B4 second part).** Round 3 does not
  use the 1999 study for the lesson. It states why: no learning measure, and undo of a move that went
  badly in a task that refuses nothing. The 1998 claim is gone. So the extension review 3 found is no
  longer made, and §4b's lesson side rests on 68 §5's range and `alive` alone.
- **The `alive` use (review 4 E3).** Now named in §4b as the one use of a lesson undo, valued by no
  source. Check item 4 shows it.
- **U1 in a test (review 4 E6).** §4a now says U1 is a candidate in the test's open question, not
  dominated there.
- **Citations of note 44 (review 2 E2, review 3 E2, review 4 E1).** 2.1 and U4 now cite "the
  finiteness paragraph after item 4".
- **2.6 (review 3 E3, review 4 E4).** It is struck, with a pointer, and §4c's guide paragraph says
  that a later adoption would rule out U3 there.
- **Note 103.** Round 3 uses method (a) after round 2's (b), as R2 alternates. The defect and side
  fixes are separate commits (R3, review 4 E7). The split is right: the side commit's items are
  citations, the struck 2.6 and DOIs.
- **Rule 9 for the remaining gaps.** The open quantities describe learners, so they are Claude's
  research and not an ask, as 68 §4's was (reviews 3 and 4 agreed).

## Earlier rounds' findings

| Finding | Status at `433f2a3c` |
|---|---|
| Review 1 B1, B2, B3; review 2 B1, B2, B3 | Resolved in round 2 (reviews 3 and 4). They stay resolved: dropping 3b reopens nothing, because 3c and 3d close L2 and L4 (measured). |
| Review 1 E1 (finished guide's extra site) | Resolved (3a, rule 5). |
| Review 1 E2, review 2 E1, review 4 E2 (what 3c removes) | Resolved (3c "What it removes"). |
| Review 1 E3, review 2 E3 (status line, reader) | Superseded by E2 here (the field rule 6 needs is not named). |
| Review 1 E4 ("the third try") | Moot. |
| Review 2 E2, review 3 E2, review 4 E1 (note 44 cited as item 4) | Resolved. |
| Review 3 B1 (rule 3 per mode against 2.5) | Resolved: 3c in every mode, 2.5 quoted and derived. |
| Review 3 B2 (U4's exit, the ask on open inputs) | Resolved: U4 excluded from note 44's text, no ask. |
| Review 3 B3 (O'Hara and Payne extended) | Resolved: not used, and the reason is stated. |
| Review 3 E1 ("the commit is kept") | Moot: 3b is dropped, and the phrase is gone. |
| Review 3 E3, review 4 E4 (2.6) | Resolved. |
| Review 3 E4, review 4 E5 (round 1's rule live in note 67, `durations.py`, the decision) | Resolved outside the note by the durations builder (`2bd350ba`: the decision is superseded, note 67 §4 and the code dropped the tries bound). What is left in the note itself is E2 here. |
| Review 3 E5 (Kruger: DOI, "those studies", eraser marks) | In part: DOI and "one study" fixed. "The case that study counts" is not (E1). |
| Review 4 B1 (2.5 misquoted) | Resolved. |
| Review 4 B2 (3b's test clause) | Resolved: dropped. |
| Review 4 B3 (lesson Done unbounded) | Resolved by 3f (measured). The guide's case is E3. |
| Review 4 B4 (U4) | Resolved. |
| Review 4 E3 (`alive` use), E6 (U1 in a test), E7 (one commit) | Resolved. |
| Reviews 2–4, handed on (ItemRunner's undo button) | Still open for whichever §4 option is taken. 3a ("shows the reason without an act") now states what the widget must do. |

## Handed on

- **Durations builder.** The decision 2026-11-30 "Durations price a scored item's repeated wrong
  commits exactly (durations review 3)", written after round 3, says the search's wrong-commit branch
  goes "if theory 110's rule that a site holding a standing commit offers nothing lands in the
  session". That rule was 3b, which round 3 dropped. As 110 stands, the branch stays.
- **Session owner.** §3 (rules 1, 3–6) is not in `session.ts` yet. When it lands, the check above can
  run on the session's own offers, with the filter removed.
