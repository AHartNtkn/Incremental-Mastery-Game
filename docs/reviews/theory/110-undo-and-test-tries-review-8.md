# Theory review 8 of note 110: bounding every act at a commit site, undo and the test's cap (round 4, reader B)

- **Reviewer:** thread "Review note 110 round 4 (reviewer B, retry)", reader B of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 8: reader A of a round takes the odd number and reader B the even one.
- **Not read:** reader A's review of this round (review 7). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `80d74239` (round
  4: defect fixes `71250073` by re-derivation, note 103 R2 method (b); side fixes `80d74239`, R3) and
  its index row. The note is unchanged on main since.
- **Checked against:**
  - every finding of reviews [5](110-undo-and-test-tries-review-5.md) (reader A, `388acf96`) and
    [6](110-undo-and-test-tries-review-6.md) (reader B, round 3), one by one (table below);
  - note 103 R2 and R3; note 107 §3 (what A4's first exit does) and R1; note 46 R3; note 42 Q2
    steps 1–3 and its certificate; note 68 §1 (item 2's end-the-item form), §4 and §5; note 44 items
    1–4 and its finiteness paragraph;
  - `docs/research-asks.md` A2, A4 (its quotation rule and three exits) and A5; note 105 R7 and its
    brief 5 (not yet adopted; read for the exits only);
  - the decision 2026-11-24 "Interfaces never perform a step that is a skill" (Consequences), the
    other 2026-11-24 decisions that cite brainstorm 07 (they adopt §§4, 8 and 9, not §5), brainstorm
    07 §5, and CLAUDE.md's "Repo conventions" on what a brainstorm settles;
  - the code the note governs or reads: `interfaces/src/engine/session.ts` (`commit`, `undo`,
    `submit`, `offers`), `game/src/core/blame.ts` (`outcomeOf`), `game/src/ui/ItemRunner.tsx` (at
    `539ea78`, which now hands on a guide the session ended), `game/src/ui/Card.tsx` (which mode runs
    where), `game/src/content/stub.ts`, `fallback.ts`; `procedure/durations.py` and the decision
    2026-11-30 "Durations drop tries per site and price a lesson's failed Done after each act
    (theory 110 round 3)";
  - CLAUDE.md rules 1, 2, 9 and 11, and "How to settle an open question".
- **Method.** Reading, plus
  [`110-undo-and-test-tries-review-8-check.ts`](110-undo-and-test-tries-review-8-check.ts) (same
  directory; run as its header says; writes nothing; about 2 s). It applies 3d's budget 1 to the
  game's 14 stub items and a fallback item, makes the right commit in a lesson, and records whether a
  commit is still offered, which is what F2 would then end. It also lists the stages of the game's
  lesson card with the mode each runs in. The §3 bounds were measured on 133 items by review 5 and on
  the compiled fixture and hand-written items by review 6. Round 4 does not change 3d, 3e's bound or
  3f under F1, so I did not run those searches again.

## Question

Does round 4 resolve every finding of reviews 5 and 6? Are its four claims right: 2.5 reads the
decision's clause and leaves undo per mode as an open input, with both framings run; 3a adds F2
beside F1 and the cap is enforced at commit (kept ≤ budget + 1); 4a leaves F1 against F2 open; §4's
ties use note 42's declared class with a law per option, and each mode takes A4's first exit? Read
fresh, does the note follow its governing texts?

## Verdict

Not accepted. There are five blocking findings.

- **B1.** 3c says F2 is "the same in every mode" by 2.5's settled part. That part covers only the
  commits offered, and F2 is what follows a commit, which is feedback after a move. So per-mode forms
  are options that 3a and 4a do not list. Uniform F2 also ends a passing lesson failed on 4 of the
  game's 15 hand-written items (measured), and 4a does not record this.
- **B2.** §4d's test tie uses laws outside the class §4 declares. In note 42 Q2 step 1, encoding
  happens at the worked example and the practice item, and the class persists through the unaided
  scored items. The game's test mode is those scored items. No law in the class can depend on a
  test's answer changes, so the test does not take A4's first exit as derived.
- **B3.** §4d excludes U1 in a lesson and a guide by dominance, using 68 §5's "sourced try". The
  class §4 declares lets encoding depend on the practice record in any way, and under it U2 does not
  dominate U1. The status line and index row land an exclusion that is not derived in the stated
  class.
- **B4.** 4a ends "A4 does not separate F1 and F2" and takes none of A4's exits. The quantity it
  names is "a model quantity of the game's memory update, not of learners". Rule 9 does not keep that
  from the researchers, and rule 2 sends such a question to them, unless A4 can derive it.
- **B5.** 2.5 leaves undo per mode open only because of brainstorm 07 §5's Submission row. No
  decision adopts §5. Without it, the decision's clause decides, on the note's own reading ("a
  per-mode undo is not feedback"). The note's round 3 struck 2.6 for the same reason (07 §8 is not
  adopted).

There are four editorial findings, E1 to E4.

**What holds.** Every finding of reviews 5 and 6 is answered in form (table below). 3c's bound
(kept ≤ budget + 1 at commit, under either form) holds. "It changes no lesson of a compiled item,
under either form" holds: at kept = budget every alive method is complete, so F2 is never reached
there. The lesson's U2-against-U3 tie is now 68 §4's argument in note 42's class, with a law shown
for each side. 4a's account of `blame.ts` and of the act lost under undo is right.

## Measured (check items 1–2)

| | Result |
|---|---|
| Hand-written items at 3d's budget 1, lesson, after the right commit | All 15 grade pass. The 10 number stubs and the fallback offer no further commit. The 4 rectangle stubs (`area-lesson`, `area-gate`, `area_perim-lesson`, `area_perim-gate`) still offer 144 resizes each, so under F2 the next one is kept at 2 > budget 1 and ends the lesson, failed. Under F1 none is offered. |
| The game's lesson card (`Card.tsx`) | stage `walk`: mode guide (the worked example); `try`: mode lesson (the practice item); `count`: mode test (the scored items); `show`: mode guide ("Show me how", after a missed verdict). |

## Blocking findings

### B1. F2 is not bound to be the same in every mode, and uniform F2 ends passing lessons

**Where.** 3c: "The cap is a rule on which commits are offered (F1) or what a commit does (F2), so by
2.5's settled part it is the same in every mode." 3a lists F1, F2 and the excluded F3. 4a compares
uniform F1 with uniform F2 on note 44's H and on `blame.ts`, both in a test.

**The defect.**
- 2.5's settled part is "commits offered are the same in every mode". It rests on G2 comparing
  `Session.offers`. F2 offers exactly what the session offers today, in every mode. What it changes is
  what follows the commit: the commit ends the item. The decision's clause allows the modes to differ
  in exactly that: "differing only in feedback after a move". The session already differs there by
  mode. A lesson refuses a wrong commit and ends the item at the third refusal at a site, and a test
  keeps it. So "by 2.5's settled part" does not reach F2.
- That opens options 3a does not list. One example keeps the offers equal: F2 in a test, and in a
  lesson the commit past the cap refused with its reason and counted at its site under 68 §5, so the
  third refusal ends the item. That form is finite, so it is not F3. F3 is excluded only because a
  declined act "can be made again without end". (A mix of F1 in one mode and F2 in another changes
  the offers, so 2.5's settled part does exclude it.)
- The options differ outside the test. Under uniform F2, 4 of the game's 15 hand-written items (the
  rectangle stubs) still offer a commit after a lesson's right answer at budget 1. The next commit
  would be kept past the cap and end a lesson whose state grades pass, failed (check item 1). That
  lesson is note 42's practice item, the record encoding may depend on. 4a records neither this
  nor the per-mode options, so its comparison is between two of the options, on one mode.

**Against.** The decision 2026-11-24 (Consequences); `docs/research-asks.md` A4 ("Record ... for each
option", and no option missing); CLAUDE.md rule 1.

**For a pass.** Derive which part of the cap's form 2.5 binds: the offers (yes) and what follows a
commit (the clause allows it to differ). List the per-mode forms that keep the offers equal, and
evaluate every listed form in every mode, including F2's effect on a lesson of a hand-written item.

### B2. The test's tie is argued over laws outside note 42 Q2 step 1's class

**Where.** §4 preamble: "The declared class for every learner quantity below is note 42 Q2 step 1's".
§4d, Test: "The same class gives every option a law under which the node is never held (a law that
encodes only on a record with a change the option forbids, or with none), so the test ties too: A4's
first exit." §4e: the test's missing input is "how a pass depends on the answer changes allowed",
called a learner quantity.

**The defect.**
- Note 42 Q2 step 1 sets the opportunities: "An encoding during the example or during practice and
  its feedback initializes the unit". The class allows "any probability of encoding at either
  opportunity, including zero or one and dependence on the first practice record", and "immediately
  before scoring, the new unit is either absent or fresh at $S_0$, and both classes persist through
  the remaining *unaided* attempts". Further teaching comes "after the verdict".
- The game's test mode is the scored stage. It runs after the guide's worked example and the
  lesson's practice item (check item 2). A test's answer changes come after both encoding
  opportunities. So a law that "encodes only on a record with a change the option forbids", keyed to
  the test record, is not in the declared class. The note's tie for the test uses a law the class
  does not contain.
- In the class, a test's undo option acts only through the scored channel and time. The channel's
  modes are declared as ranges "for this interface" ($0\le g, s\le0.10$), and the certificate (0.028)
  holds uniformly over them. On note 44, U3 has the smallest U and H. What remains is either a
  comparison A4 can separate, or an input row (does an undo option change the interface's declared
  $g$ and $s$, and what is a verdict or an observation worth in note 46's unit, as in 4a). Neither is
  A4's first exit as derived. §4e's "learner quantity" label also needs that reading. Note 42
  declares $g$ and $s$ per interface, not per learner.

**Against.** Note 42 Q2 steps 1–3 and the certificate; note 46 R3 ("a minimax over a declared
range"); `docs/research-asks.md` A4; review 5 B1 ("the test side names no exit"), which this round
answers with a law outside the class.

**For a pass.** Evaluate the test's options in the class as declared: what each does to the votes'
channel and to H. Then take the exit that follows, A4's second, a comparison for A5, or A2 for the
missing input, and name it. The joint framing (4b) ties through the lesson's leg alone, so it is
unaffected. The per-mode framing is affected.

### B3. U1's exclusion in a lesson and a guide is not derived in the class §4 declares

**Where.** §4d, Lesson and guide: "a right commit undone and a later miss spend a site's tries on acts
68 §5's range says nothing about, and can end the item one sourced try short. U2 never does that. So
U1 is dominated in a lesson and a guide". The status line and the index row: "U1 in a lesson and a
guide are excluded".

**The defect.**
- §4 declares note 42 Q2 step 1's class "for every learner quantity below". That class allows any
  "dependence on the first practice record". The same paragraph uses this freedom to tie U2 and U3
  ("a law that encodes only on a record holding more than u undos at one site").
- U1 produces practice records that U2 does not: an item ended at a site's third try, where one try
  was a re-commit after an undo. A law that encodes only on such a record is in the class. Under it,
  U1 holds the node and U2 never does. So U2 does not dominate U1 in the declared class. U1 also meets
  a law under which it never holds the node, so under 4d's own argument it ties with U2 and U3.
- The dominance argument works in a different range: 68 §5's, where a refused try's value is
  sourced. The note itself says the undone-and-recommitted acts are ones "68 §5's range says nothing
  about", and 68 §5's range is "otherwise free, as in note 42". So the argument mixes two classes. In
  the class the note declares, U1 is in the tie. The exclusion is landed in the status line and index
  row, which carry it to note 67 and the durations builder.

**Against.** Note 46 R3; note 42 Q2 step 1; note 68 §5 (its range and "otherwise free"); A4 ("the
option's objective value or bounds" for each option, in one stated range).

**For a pass.** Run U1 in the declared class with the others, which puts it in the tie. Or declare
68 §5's range for the lesson with its source, and then rerun U2 against U3 in that same range.

### B4. 4a takes no exit

**Where.** 4a, "The comparison": "So A4 does not separate F1 and F2. The missing input is the worth of
one more observation on a failed test in note 46's unit. It is a model quantity of the game's memory
update, not of learners. It is the next item of this note's research."

**The defect.**
- A4 has three exits. If the options are unseparated, go to A5. If an input is missing, A5's exit
  goes back to A2. "The next item of this note's research" is neither. The round-4 claim that each
  open comparison takes A4's first exit does not cover 4a, and 4a names no exit at all.
- The note classes the quantity as a model quantity of the game's memory update, not of learners.
  That is a well-defined procedure question, which rule 9 allows. Rule 2 sends "a decision or
  ambiguity that a well-defined question can clear up" to the outside researchers, built with
  `ask.py`, unless A4 derives it first ("derive what can be derived"). The update the value runs
  through is declared code (`blame.ts`, the FSRS update), so A4 may well be able to derive it.
- Either route is a different result from "Claude's research" with no exit. Review 5 B1 blocked on
  the same omission for the test ("The test side names no exit at all").

**Against.** `docs/research-asks.md` A4 and A5; CLAUDE.md rules 2 and 9; note 107 §3 (A4's first exit
restarts the objective at A1; it is not a resting place).

**For a pass.** Try the derivation in the game's declared memory model. If it separates F1 and F2,
decide (A4's second exit). If it does not, build the ask with `ask.py` (A5), or name the missing A2
row. Record the exit. Do this after B1 has fixed the list of forms.

### B5. 2.5's open input rests on an unadopted brainstorm

**Where.** 2.5, "Not settled": the clause "restricts every difference between the modes, and a
per-mode undo is not feedback. 07 §5's Submission row has the modes differ in a glue act, which can
be read two ways ... Neither text says which, and nothing else in the repository decides it."

**The defect.**
- CLAUDE.md, "Repo conventions": in `docs/brainstorm/`, "nothing there is decided unless a decision
  or note 15 adopts it". The 2026-11-24 decisions that cite brainstorm 07 adopt its §4 ("Details in
  ... §4"), §8 and §9, and cite it for the composition design. None adopts §5's table. Round 3 struck
  2.6 because 07 §8's "Stepping backward is free" is "not a settled text" for this reason, and the
  same test applies to §5.
- Without 07 §5, the binding row is the decision's sentence. The note reads it as restricting
  "every difference between the modes", and says "a per-mode undo is not feedback". A4: "A comparison
  the rows' own text decides takes the second exit". So the clause decides one undo option for
  lessons and tests, and 2.5's open input is not open. (The clause names lessons and tests, not the
  guide. Whether it reaches the guide is a separate reading the note does not make.)
- It changes results. §4 runs one framing, not two. `cap.undo` becomes one value, while note 67 §4
  and `durations.py` read it per mode. B2 then bears only on the per-mode framing. The same point
  touches 3e, whose lesson retry cites "2.5's submission row". That submission can rest on the
  clause, as feedback after the submit act, but the note should say so.

**Against.** CLAUDE.md "Repo conventions" and rule 1; `docs/research-asks.md` A4 (the quotation rule
and "A comparison the rows' own text decides takes the second exit"); the note's own 2.6.

**For a pass.** Cite for 07 §5's Submission row an adopting text, or drop it as a source. Then
derive 2.5 from the decision alone. If a reading of "feedback after a move" still leaves undo open,
quote why, and state whether the clause reaches the guide.

## Editorial

- **E1. Round 3's header still says what round 3 did not do.** "the lesson's evidence is restated as
  an extension" is still in the round-3 paragraph (review 5 E4, first item). Round 3 dropped the
  extension. Round 4's re-derivation removed O'Hara and Payne entirely, so the line now describes
  nothing in the note.
- **E2. Side fixes that change the rule.** `80d74239`, classed as side (note 103 R3), changes what
  rule 6 counts (a refused commit is no longer an act), adds L7 to §1, and adds the guide's and the
  passing submission's clauses to rule 6. These change the rule on the question, so they are defect
  fixes, and note 103 §5 names this misclass as one that inflates s in M15. Class them as defects in
  the next round's split.
- **E3. 3e's hand-on and the guide.** 3e: "An item the session has ended ... The session hands its
  failed verdict on, and the runner shows it". The hand-on is `ItemRunner`'s Done press, not the
  session's. For a guided walk the session ended, it is enabled only since `539ea78`, after round 4.
  Rule 6 says a guide's Done is offered "only once the walk is done", so say that an ended item's Done
  is outside rule 6, for the guide as for the lesson.
- **E4. The guide runs in two places.** The guide mode is both the worked example (`walk`, an
  encoding opportunity in note 42's class) and "Show me how" after a missed verdict (`show`, which
  note 42 puts "after the verdict", outside encoding) (check item 2). §4d's guide tie holds through
  the worked example only, and only if "any probability ... at either opportunity" is read to let the
  example's encoding depend on the example's own record. The class quotes that dependence only for
  "the first practice record". State that reading, and say that under one guide option the tie comes
  from the walk.

## Handed on

- **Durations builder.** `procedure/durations.py` (docstring and line 54) prices "one failed Done
  after each act", counting refused commits as acts. Under round 4's 3e a refused commit is not an
  act. That still bounds above, but the tool cites "theory 110 §3" for a count that 110 no longer
  states. `cap.undo` is still read per mode, which B5 bears on.

## Earlier rounds' findings

| Finding | Status at `80d74239` |
|---|---|
| Review 5 B1: minimax over an undeclared class | Lesson: resolved. Note 42's class is named, a never-held law is shown for each of U2 (each u) and U3, and A4's first exit follows, as in 68 §4. Test: answered with a law outside that class (B2 here). |
| Review 5 B1: minimax regret picks U2 over the laws named | Resolved for the lesson: in the declared class U2 also meets a never-held law. U1's dominance now conflicts with that class (B3). |
| Review 5 B1: the test side names no exit | Answered as A4's first exit, on an argument outside the class (B2). 4a, new this round, names none (B4). |
| Review 5 E1 (what U3 removes in a test; "the case that study counts") | Resolved: 4d now says every change to a right commit and every correction needing a freed slot (109 of 117). The count claim is gone. |
| Review 5 E2 (rule 6's field; `cap.tries_per_site`) | Resolved: rule 6 and the governs line name `cap.done_after_act`, and `cap.tries_per_site` only under U1 for tests. |
| Review 5 E3 (the guide's Done; is a refused commit an act) | Resolved: L7 and 3e, and a refused commit is not an act. See E2 (classed as side) and E3. |
| Review 5 E4 (header, status, 3e/3f) | Status line and order resolved. The round-3 header is not (E1). |
| Review 6 B1 (3c's form; note 68's end-the-item form; blame past the cap) | In part. F2 is listed, the cap is enforced at commit (kept ≤ budget + 1), and 4a records `blame.ts`'s observation and the act lost under U2 or U3. F2 is wrongly bound to every mode, and its lesson effect is not recorded (B1). 4a takes no exit (B4). |
| Review 6 B2 (the decision's clause) | Read now. The open input it leaves rests on an unadopted brainstorm (B5). |
| Review 6 E1 (refused commit as an act) | Resolved (3e). |
| Review 6 E2 (where submissions end; the guide's Done) | Resolved: 3e and rule 6. |
| Review 6 E3 (§4c's tie argument) | Resolved: it is now 68 §4's argument. |
| Review 6 E4 (O'Hara and Payne leftover) | Resolved: removed from the text. Only the round-3 header line remains (E1). |
| Review 6 E5 (Kruger count; "longest route") | Resolved: Kruger is cited for a direction only, and "longest route" is gone. |
| Review 6 E6 (order and labels) | Resolved. |
| Review 6 E7 (round 1's rule live elsewhere) | Resolved: §5 records `2bd350ba`, and the decision is superseded. |
| Review 6, handed on (ItemRunner leaves an ended guide without an act) | Fixed outside the note in `539ea78`. See E3. |
| Note 103 R2 and R3 | R2: round 3 used (a), round 4 (b). R3: two commits, but the side commit holds rule changes (E2). |
