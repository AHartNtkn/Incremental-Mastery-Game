# Theory review 18 of note 110: bounding every act at a commit site, undo and the test's cap (round 9, reader B)

- **Reviewer:** thread "Review note 110 round 9 (reviewer B)", reader B of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 18: reader A of a round takes the odd number and reader B the even one.
- **Not read:** reader A's review of this round (review 17). I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `81f94c9c` (round
  9: defect commit `5e2c1447`, note 103 R2 method (a); side commit `81f94c9c`, R3), its index row,
  the drafts [`undo-lessons-tests.json`](../../ask-drafts/undo-lessons-tests.json) and
  [`undo-guide.json`](../../ask-drafts/undo-guide.json), its measurements
  [m2](../../theory/110-measurements/m2-display-offers-at-cap.ts) and
  [m3](../../theory/110-measurements/m3-sort-channel.ts), and the defect commit's edit of theory 69
  §4 item 1.
- **Checked against:**
  - every finding of reviews [15](110-undo-and-test-tries-review-15.md) (reader A, `da40aed6`) and
    [16](110-undo-and-test-tries-review-16.md) (reader B, `525aa16`), one by one (table below);
  - note 103 R2 and R3; note 107 R1; note 42 Q2 steps 1–3 and Q3; note 68 §1 items 1 and 3, §4 and
    §5 (its pattern, `lesson-refusal-cap.json`); note 15 §7.9 item 4, §7.10 item 3 and §7.18 rule 6;
    theory 69 §1, §4 and §5 and the decision 2026-11-26 "Compiled items take their offers from the
    display; until then the gate report says so"; note 105 as adopted (R5, R7, R8 brief 5);
    `docs/research-asks.md` A1–A4 (its exits) and `procedure/ask.py`;
  - the decisions 2026-11-23 "Assessment is honest, not gentle (and not harsh)" and 2026-11-24
    "Interfaces never perform a step that is a skill" (Consequences); CLAUDE.md "Repo conventions"
    and "How to settle" step 2;
  - the code: `interfaces/src/engine/session.ts` (`kept`, `undo`, `submit`), `interfaces/src/engine/compile.ts`
    (`budget`, step `options`), `procedure/construct.py` (`fits`), grade 4's `productions.py`
    (`SORTS`, `PORTS`) and `translation.json` (`conventions.laws`, `field_templates`, `law_grammar`).
- **Method.** Reading; `ask.py` rerun on both drafts; m3 rerun; and
  [`110-undo-and-test-tries-review-18-check.ts`](110-undo-and-test-tries-review-18-check.ts) (run
  from the repository root as its header says; writes nothing): (1) in a test session, a wrong commit
  of the first step's kind, an undo, then the script under F1, with commits made counted against
  `budget`; (2) the sort channel probed on every other template's products with the producer's
  listed wrong options, and m3's pairs that bind a part of a product. Rerun on `47752bc` (main after
  grade 4's translate rerun): same counts.

## Question

Does round 9 resolve every finding of reviews 15 and 16? Are the author's claims true: the undo exits
now come from `ask.py` (a tie for lessons and tests with U0 and U4 infinite, U3 separated for the
guide); F2's exclusion is derived from §7.9 item 4; m3 finds the sort channel (183 pairs on 31
items), legitimate under 69 §1, touching only the test leg; theory 69 §4 item 1 now carries only a
pointer? Is the tie a correct A4 first exit under note 105 R8 brief 5, with no option dominating,
and is U0's and U4's infinity sourced? Is editing the adopted resolution 69, even by a pointer,
lawful before 110 is adopted? Read fresh, does the note follow its governing texts?

## Verdict

**Fail.** One blocking finding:

- **B1.** The tie for lessons and tests is not shown. Round 9 makes note 15 §7.9 item 4's "by the
  deadline" the test's success event and excludes F2 and (iv) because they score runs past it. The
  undo options U1 and U2 do the same in a test: an undo lowers kept, so a run passes after more
  commits than `budget` (172 of 179 items, check 1). The draft `undo-lessons-tests` neither has
  §7.9 item 4 as an input nor evaluates U1 and U2 against its own row "test cap and undo" (68 §1
  item 3). Whether the deadline counts commits made or kept commits decides whether U1 and U2 are
  excluded in a test, and by 2.5 in a lesson, which would leave U3 the only finite option. Two
  readings, no derivation: A2's exit (note 105 R3), not A4's tie.

Four editorial findings, E1 to E4. By note 107 R1 they would fail the round on their own.

**What holds.**
- **The drafts reproduce.** Rebuilding each draft through `ask.py` (`new`, then `set` A1–A4 with its
  stored artefacts) is accepted at every step and stops at A4 with the stored exit: "infinite or
  tie" for `undo-lessons-tests` and "the derivation decides" (separated) for `undo-guide`. The
  rebuilt steps equal the stored ones. Both drafts are in the defect commit with the note that
  states the exits (R7). Review 16 B1 is resolved as asked; 2.5 says why its framing is not a
  construction exit, and the test leg's A2 stop is withdrawn.
- **U0 and U4 are sourced as infinite.** U0's runs repeat commit, undo and the same commit without
  end ("undo restores", decision 2026-11-26; note 25 C4), and note 44's finiteness paragraph rules
  them out ("Unrestricted pauses, retries within an item … cannot support a hard wall-clock
  guarantee"). U4's executions are U0's by note 44 items 1 and 2 ("Expand the published task
  protocol into its possible executions"; "Use one count per kind of commit"). Each is quoted as a
  row in both drafts. "Infinite" here is U and H, a constraint row, not the objective's value; the
  first exit's wording ("infinite, or ties, for every option") covers that mix.
- **The tie, given its inputs, meets brief 5.** On the declared class (note 42 Q2 step 1, entered
  as a minimax, not as points), each finite option meets a law that never holds the node: more
  than u undos at a site for U2 (every u), at least one undo for U3, an undo that spends no try for
  U1. Maximin ties at the law that encodes nothing, and minimax regret ties at the node's full
  value. No option dominates: for each pair a law in the class favours each side, and U3's lower
  time does not reach a row the order compares before gain. B1 is about which options are feasible
  in the first place, not about this comparison.
- **The guide's U3.** In the class no law makes encoding depend on the walk's own undos (the class
  names only "the first practice record", which follows the example; "Show me how" is after the
  verdict). The finite options then differ only in U and H, where U3 is least, so U3 is at least as
  good everywhere and strictly better where an undo is possible. Separated, as the draft records.
- **F2's exclusion from §7.9 item 4.** "H_b the chance the search and execution succeed by the
  deadline" is the item's success event, and F2 fails runs whose state passed at kept = `budget`
  (169 items, m2). With 3c's "settled at kept ≤ budget" this follows, and it no longer rests on the
  2026-11-23 decision (review 15 B1). E1 on what "its state there" is; B1 on what the deadline counts.
- **m3 reproduces, and the channel is where it says.** Rerun: 179 compiled, 183 (consumer, input)
  pairs on 31 items, all 183 with the right value fitting and a probe of another sort not. Grade 4's
  sorts are coarse (`number`, `decimal`, `fraction`, `word`, lists), and no `REFINE` is declared, so
  only a template whose language spans sorts can feed the channel. Check 2 confirms this on the
  other templates: of 890 pairs fed by option-drop, number-board, the number, chart and fraction
  fields, card-drop and place-drop, the 5 option-drop pairs with listed wrong options are never
  closed by one. 4a's "under the condition above neither is a reveal" stands as a reading of 69 §1
  ("computed from the public display and the instrument conventions alone"); the sorts are
  instrument conventions published with the translation (§7.10 item 3, §7.18 rule 6). Its fallback
  ("If that reading fails") correctly confines the effect to the test leg: a lesson refuses a wrong
  commit, so no wrong product stays there to close a consumer.
- **69 §4 item 1 carries only a pointer, and that is lawful.** The defect commit replaces round 8's
  clause with "(Note 110 3c, in review, derives what an item's stopping rule does to these offers at
  its cap.)", which states no rule and narrows nothing. No decision or convention forbids a pointer
  in an adopted text: CLAUDE.md requires a pointer when a new rule supersedes old text and "How to
  settle" step 2 points earlier text at a resolution, and neither forbids one before adoption.
  Both round-8 readers asked for at most a pointer (15 E1, 16 E5). It was moved into the defect
  commit, as review 15 E1 asked under note 103 R3. If 110 is rewritten, the pointer goes stale but
  binds nothing.
- **F1 meets both halves of 69 §1.** The budget enters play as a parameter of the published task
  (68 §1 item 1; note 44 item 1, "the published task protocol"), and the runner's gap is handed on.
- **Note 103.** Round 8 was (b), round 9 is (a); defect and side items are in separate commits.

## Measured

| Check | Result |
|---|---|
| `ask.py` rebuild of `undo-lessons-tests` | A1–A4 accepted; exit A4, "infinite or tie"; steps equal to the stored draft |
| `ask.py` rebuild of `undo-guide` | A1–A4 accepted; exit A4, "the derivation decides"; steps equal to the stored draft |
| m3 rerun | 179 compiled; 183 pairs on 31 items; 183 closed by a probe of another sort, right value fits. Output identical to `m3-output.txt` |
| (1) test: wrong commit, undo, script under F1 | 179 items with a slip; all 179 pass; on **172** the run made more commits than `budget` (`budget` + 1), and all 172 pass |
| (2) other templates, producer's wrong options | option-drop 144 pairs (5 with listed wrong options, 0 closed); number-board 547, number-field 156, chart-field 24, card-drop 6, place-drop 6, fraction-field 7, none with listed wrong options. m3's pairs binding a part `#k`: 133 on 29 of the 31 items |

## Blocking findings

### B1. The tie for lessons and tests skips a constraint the note itself applies: U1 and U2 pass a test past its deadline

**Where.** 3c: "The cap is the item's `budget`, the move budget of note 15 §7.9 item 4. With it an
item's success is the search and execution succeeding 'by the deadline' (its H_b) … The undo
clause is met by the undo option's own bound (§4): an undo lowers kept, and each undo option bounds
the undos, so the run stays finite." 3c (iii): "whether a run succeeded is settled at kept ≤
`budget` … grading the state after `budget` + 1 kept commits scores another item's event. … F2
scores another event than the item's success, and it is excluded as (iv) is." 4d *Together*: "The
options' worst case over both legs is the lesson's … This is A4's first exit". The draft
`undo-lessons-tests`, A2 and A4.

**The defect.**
- **The note's own constraint.** Round 9 makes §7.9 item 4's H_b ("the search and execution succeed
  by the deadline", with "a move or time budget b") the event a test scores, and excludes two
  forms because they score runs past that deadline. That is a constraint on what a test may count
  as a pass, applied before the objective.
- **U1 and U2 do what (iv) did.** Both offer undo in a test, and an undo lowers kept (3c). So a run
  can make more commits than `budget` and still pass: a slip at the first step, its undo, then the
  script, passes on all 179 items, and on 172 of them it makes `budget` + 1 commits (check 1;
  review 10 check 3 found the same passes). `session.ts` calls kept commits "moves" ("Kept moves
  (the cap counts these; undo is free)"; "uses N moves; the cap is B"), while it logs each undo as
  a move (`move: { kind: "undo" }`) and the 2026-11-24 decision "Every drop is logged as a named
  move". So the code counts the deadline on kept commits by its own choice, and no governing text
  is cited for that choice.
- **68 §1 item 3 reads the cap on a test's length.** "A test keeps every commit; its length is
  bounded by its cap only if the cap is enforced at commit time and undo does not reopen it." Under
  U1 and U2 an undo at kept = `budget` reopens the cap, so the length is not bounded by it. 3c's
  "The undo clause is met by the undo option's own bound" swaps in another bound: finiteness holds,
  but the clause is not met. The draft quotes this sentence as its constraint row "test cap and
  undo" and its A4 never evaluates an option against it.
- **Two readings, and they decide the decision.** If the deadline counts the commits a run makes
  (68's "length", §7.9's "move budget"), U1 and U2 pass runs past it in a test, and they are
  excluded there as F2 and (iv) are. 2.5 gives lessons and tests one option, so they are excluded
  in lessons too, and the finite options reduce to U3: the decision is taken, not tied. If the
  deadline counts kept commits, the tie stands, but that reading is a premise the note does not
  state or derive. (iv)'s exclusion turned on forcing ("a derived move with d₀ = b + 1 is no
  longer forced"), which kept ≤ `budget` preserves under undo; F2's turns on "by the deadline",
  which is the clause the two readings split.
- **The draft misses the text.** §7.9 item 4 is not an input row of `undo-lessons-tests`, though 3c
  uses it to settle the test's form; the rows the draft names do not link it, so R1's disposal list
  does not reach it, and R8 brief 2 ("a governing text that bears on the decision and is not an
  input row") applies. Research-asks A4: "where they give two readings, the term is a pending input
  and the construction takes A2's exit (note 105 R3)". The tool recorded A4's tie because the author
  wrote it.
- **A missing option, under the first reading.** An undo that does not give back the cap (commits
  made count toward `budget`, undo withdraws the product only) keeps the test within its deadline
  and still lets a slip be withdrawn. No value of the component sets it; U1's "every commit is a
  try" speaks of tries per site, not the cap. Brief 5: "that no option is missing (R5 (b))".

**Against.** Note 15 §7.9 item 4; note 68 §1 item 3; note 110 3c (iii), (iv) and its undo clause;
`docs/research-asks.md` A4 and A2; note 105 R1, R3, R5 (b) and R8 briefs 2 and 5; the drafts'
A2 and A4; `session.ts` `kept`, `undo`, `submit`; check 1.

**For a pass.** Derive from the governing texts what §7.9 item 4's deadline counts in a test with
undo (commits made, or kept commits), with the quotation and the reason it decides. If kept, say so
in 3c, restate the undo clause of 68 §1 item 3 as not met but replaced by the undo bound, and add
§7.9 item 4 and that derivation to the draft's A2 and A4. If commits made, exclude U1 and U2 in a
test, carry that to lessons by 2.5, list the undo setting that does not give back the cap, and
rerun A4. If the texts give both readings, the draft stops at A2's exit with the deadline as its
pending input, and 4d, 4e, the status line and the index row say so.

## Editorial

- **E1. "Its state there" needs "last".** 3c (iii): "whether a run succeeded is settled at kept ≤
  `budget`, by the grade of its state there"; (i): "Under F1 the run's verdict is the grade of its
  state at kept ≤ `budget`, which is the item's H_b event." A run passes through several states
  with kept ≤ `budget`. Read as "a passing state was reached by the deadline", F1 also departs from
  H_b where a run passes below the cap and a later act fails the grade (on the 7 short-script items,
  or by a shorter method), and F2's exclusion becomes comparative: F2 departs on those runs and on
  the runs that pass at the cap. Read as "the last state with kept ≤ `budget`", F1 is H_b exactly.
  Say which, and that the exclusion holds under either.
- **E2. U2 is a family, and the drafts declare none.** Both drafts list "U2: … a site takes at most
  u undos" with `"family": null`. Note 105 R5 (b): "A family names its parameter and range; A4
  evaluates it over the range by a stated argument", and `ask.py` then asks for a
  `family_arguments` entry. The derivation does argue "for every finite u", so the result holds;
  the record does not carry it where the tool and brief 5 ("each infinite family's argument")
  look. Declare `{parameter: u, range: positive integers}`.
- **E3. The shape channel is bounded by m3's own cases.** 4a: "A product's parts are carriers too,
  and their number can depend on the value; m3 does not measure that." Of m3's 183 pairs, 133 bind
  a part (`#k`) of a relation-field product, on 29 of the 31 items (check 2), and a product whose
  number of parts varies comes only from the answer- and relation-field templates, which m3 already
  scans. So any shape channel lies on the same 31 items, and the fallback's "on those 31 items"
  holds for both. Say so rather than leave it unmeasured.
- **E4. 4a cites note 105 R5 (c) for U0 and U4 being infinite.** "(U0 and U4 are infinite, 4c;
  note 105 R5 (c))". R5 (c) is about an unknown's pair differing only on the components it names,
  which bears on taking the test's options as (form, undo) pairs, not on infinity. Move the
  citation to the sentence about pairs, or cite R5 (a) ("Each option is one setting of every
  component").

## Handed on

- **Durations builder:** `procedure/durations.py` still prices a test at `budget + 1` while 110 is
  open. Under B1's first reading the price would also change with the undo option; nothing to do
  until 110 is adopted.
- **Session owner:** `session.ts`'s comment "the cap counts these; undo is free" states the reading
  B1 asks the note to derive; it changes only if the derivation picks commits made.

## Earlier rounds' findings

| Finding | Status at `81f94c9c` |
|---|---|
| Review 15 B1 (F2's exclusion not from the 2026-11-23 decision) | Resolved: derived from §7.9 item 4, as (iv)'s, with the act at the cap shown not to enter. E1 on "its state there"; B1 on what the deadline counts, a new consequence of this derivation. |
| Review 15 B2 (the sort channel survives 69 §4) | Resolved: recorded, measured on all items (m3: 183 pairs, 31 items, reproduced), 4a, L8, status line and "What would change it" restated, its effect on the undo comparison stated. E3 on the shape channel. |
| Review 15 E1 (69 edit in a side commit; budget from the traces) | Resolved: 69 keeps a pointer, in the defect commit; F1 reads the budget as a published task parameter. |
| Review 15 E2 (rule 8's stub clause) | Resolved: dropped; rules 3 and 4 make the case unreachable. |
| Review 15 E3 (eleven templates; m2's scope and citation) | Resolved in `81f94c9c`: twelve; 169 a lower bound; m2's header cites `display`. |
| Review 15, handed on (durations; compiler) | Durations: open, see Handed on. Compiler: handed on in §4e. |
| Review 16 B1 (exits taken without a draft) | Resolved: both drafts built with `ask.py` and committed; 2.5's framing said not to be a construction exit; the test leg's A2 stop withdrawn. The tie itself has B1 here. |
| Review 16 E1 (twelve templates) | Resolved. |
| Review 16 E2 (4a's condition on the checker's verdict) | Resolved. |
| Review 16 E3 (both halves of 69 §1) | Resolved; the runner's gap handed on in §4e. |
| Review 16 E4 (grade at submit; the 7 short items) | Resolved: added to (iii). |
| Review 16 E5 (69 edit as a pointer) | Resolved, and lawful (What holds). |
| Review 16 E6 (rule 8's stub clause) | Resolved. |
| Review 16 E7 ((iv) under 69 §4) | Resolved: (iv) states the run under 69 §4. |
| Review 16, handed on (durations; runner) | Open: see Handed on; the runner is handed on in §4e. |
