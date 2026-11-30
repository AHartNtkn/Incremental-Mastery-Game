# Theory review 2 of note 110: tries per commit site in every mode, undo and the test's cap (round 1, reader B)

- **Reviewer:** thread "Review note 110 round 1 (reviewer B)", reader B of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 2: reader B of a round takes the second number of the pair.
- **Not read:** reader A's review of this round.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `8ca44f12`
  (unchanged on main at `6e90a593`).
- **Checked against:**
  - note 68 (§§1 to 5) and decision 2026-11-26 "A lesson item allows three tries at each commit
    site"; decision 2026-11-30 "Every lesson and guide is bounded at each commit site, over all
    methods";
  - note 44 items 3 and 4 and its finiteness paragraph; note 46 R3; note 67 §§4 and 6;
  - `docs/reviews/tools/durations-review-2.md` (D1, D2) and decision 2026-11-30 "Durations price
    each mode as the engine runs it, and refuse unbounded items (durations review 2)";
  - the session as it runs: `interfaces/src/engine/session.ts`, `guide.ts`, `compile.ts`
    (`enabled`, `site`, `budget`), `interfaces/scripts/compile_items.ts`,
    `game/src/ui/ItemRunner.tsx`, and the game's hand-written items (`game/src/content/stub.ts`,
    `fallback.ts`);
  - note 79 §2.2 and decision 2026-11-26 "The session log marks each act on its actual inputs
    after a wrong commit in a test"; brainstorm 07 §5 (via note 25);
  - CLAUDE.md rules 1, 2, 8, 11 and 12; `docs/research-asks.md` A1 to A4.
- **Method.** I read the note against each source above, rederived the bounds of §4 on the
  session's code, and ran one probe on the running session (B3, below). Nothing was written to the
  repository except this file.

## Question

Is note 110 a derivation from the governing texts (and where it is not, is it sourced or run
through the construction a decision needs)? Do its rule's bounds hold for every item the session
runs?

## Verdict

Not accepted. Three blocking findings:

- **B1.** The step that makes this a reading and not a choice rests on a claim about 68 §5's
  sources that the sources do not make. Without it, how undo is bounded is an open decision with
  options the note does not evaluate.
- **B2.** The rule adds two acts the session declines, and they are not bounded or declared. §4's
  "its acts are bounded by these counts" is false for them, against note 44.
- **B3.** The rule never declines a fourth try at a site when that try would be accepted. For items
  whose step stays enabled after a commit (the game's hand-written items), tries are unbounded in
  every mode. Measured: 50 accepted commits at one site, in a test and in a lesson.

## Blocking findings

### B1. "The studies count responses to a question, whatever happened to the earlier response" is not in the studies

**Where.** §1 item 3, and §2: "Item 1.3 does not exempt a response because an earlier one was
withdrawn. ... It is not a new choice." "What would change it" also treats the reading as the
sourced default.

**The defect.** Note 68 §5 cites three studies: Attali 2015, Schwerter et al. 2022 and Kortemeyer
2014. In each one, a further try follows only a wrong response. A right response ends the question,
and the third miss shows the answer. No study has a response that is withdrawn, and none has a try
after a right response. So the sources say nothing about "whatever happened to the earlier
response". They cover one case only: the earlier responses were wrong and were refused with
feedback. 68 §5's range (i) to (iii) is a range on encoding from tries **after a refusal with its
reason**.

Under note 110, a site's tries can be spent where the range says nothing:

- **Lesson.** A lesson accepts only right commits, so every undo in a lesson withdraws a right
  commit. Take a right commit, an undo, and the same right commit again: that is two tries, with no
  refusal and no reason shown. A player who does this once, and then misses twice, fails the item
  after two refused tries. Under 68 §5 the same player would have had three.
- **Test.** No feedback is given, so ranges (i) and (ii) (a try after a refusal with its reason) do
  not apply. 68 §5 says so: "Scored tests (§4 item 3) are not changed here." Three tries in a test
  is an extension too. The note's "What would change it" names this case, but its §1 item 3 and
  §2 present the value as sourced.

68 §5 extended its range to the guided walk and said "This extends the range beyond what the
sources studied, and it is stated as such." Note 110 extends the range further, and says the
opposite ("It is not a new choice").

**Why it blocks.** Once item 1.3's premise goes, the texts do not settle how undo is bounded. That
makes it a decision (CLAUDE.md rules 1 and 2). It is to be decided by the construction
(`docs/research-asks.md` A1 to A4, as 68 §4 ran it) or by a source (note 46 R3). It is not to be
decided by a reading. The options are not equivalent under the texts' own models:

- (a) every commit is a try (the note);
- (b) no undo in a lesson or a guided walk, and undo in a test bounded;
- (c) undo free of tries, with its own bound per site.

Under note 44 alone, (b) has the smaller U and H in a lesson and a guide: up to 2s undo-and-redo
pairs fewer (§4's own count). Under 68 §5's range, (b) leaves every site all three tries after a
refusal, while (a) can spend them on withdrawn right commits. What undo is worth in a lesson
(switching methods in a multi-method item, after a right commit closes the others) is the unpriced
input. It plays the part that "the learning value of a retry" played in 68 §2. I do not claim that
(b) is right. I claim that the note has not evaluated it, and that on the cost side and on 68's
range it is at least as good as (a). So the note's choice is not derived.

**For a pass.** Do one of the following:

- give a source for counting a withdrawn response, and a response after a right one, as a try;
- or run A1 to A4 over the undo options in each mode and take the exit A4 gives. Run the test's
  try count the same way, or state it as a declared extension, with its own line in "What would
  change it".

Either way, remove "It is not a new choice", unless a source supports it.

### B2. The declined acts are unbounded, and the note says every act is bounded

**Where.** §3 (the undo is declined; the test commit at kept = budget is declined), rule 3 and rule
4, and §4: "Every run is finite, and its acts are bounded by these counts, so note 44's U and H are
finite for every mode."

**The defect.** Both declines are acts the player makes and the session answers "with a reason that
names the bound". Rule 4 says a declined commit "is not a try". So nothing bounds how often it is
made:

- a player at kept = budget can drag a piece onto the board again and again, and each drag is
  declined;
- a player can press undo again and again after a third try, and each press is declined.

The first is the same physical act as a refused commit: a gesture of the step's mode, answered with
a line of text. It is the act the note set out to bound, and in a lesson it is priced as
`commit:<mode>` plus a feedback sentence (note 67 §4). Note 44's finiteness paragraph says:
"Unrestricted ... retries within an item ... cannot support a hard wall-clock guarantee. ... One must
declare what time the model covers, including any bounds on those actions." The note does neither.
It does not bound the declined acts, and it does not declare them outside the model. It also does
not say whether a declined act is logged.

**Ordinary use** (W1): the player only has to keep committing after the test's last kept move, or
keep pressing undo. Today the game's undo button is disabled only when nothing is kept
(`ItemRunner.tsx:98`), and the widget only after submit or a finished guide.

**For a pass.** Make the bound a state with no act at it. At kept = budget the session offers no
commit, and after a site's third try the undo is not offered. In both cases the reason is shown
without an act, and the same is shown for a right commit and a wrong one, so 1.5 still holds.
Then §4's claim is true. The other way is to bound the declined acts and publish the bound for the
durations to price. Either way, say whether a declined act is logged.

### B3. A fourth try that would be accepted is never declined, so items whose step stays enabled are unbounded in every mode

**Where.** §2: "A site holds at most one accepted commit, and after it no further act happens
there." §4: "Tries ... at most 3s". Rules 1 to 4.

**The defect.** The rule ends the item at a refused third try (rule 2), declines an undo of a third
try (rule 3), and declines a test commit at kept = budget (rule 4). Nothing declines a fourth
commit at a site that would be **accepted**. The note relies on §2's premise for that. The premise
is a property of compiled items: `compile.ts` `enabled` drops a step once it is in `done`, and a
wrong commit kept in a test also writes `done`. It is not a property of the session. The session
also runs hand-written items, and the decision of 2026-11-30 that put the bound in the session
names them: "Hand-written items (the game's stub and fallback) declare one commit site per item,
the move's kind." Their moves stay offered after a commit (`stub.ts`: `resize.*` and the answer
entry offer every value at every state). Their `budget` is `Infinity`, so rule 4 never fires.

**Measured** on main, in the running session (`npx tsx`, the game's `STUB` package):

```
area-lesson test   budget Infinity  accepted right commits at one site: 50  kept 50  ended false  site resize.area
area-lesson lesson budget Infinity  accepted right commits at one site: 50  kept 50  ended false  site resize.area
```

Rules 1 to 4 decline none of these 50 commits: none is refused, none is an undo, and kept never
equals `Infinity`. So for these items, tries at a site are unbounded in a test and in a lesson, and
§4's 3s and "every run is finite" fail. This is the defect of session review 1 S1: a bound that
holds only for items with a certain property. The decision answered it by making the bound "a
construction of the session, not a check left to each item (note 56)". Note 110 leaves its own
bound to `compile.ts`'s `enabled`.

**For a pass.** State the rule as the session's construction: in every mode, a site with three
tries made offers no further commit (or the commit is declined, subject to B2). Each item's step
structure then has no part in the bound. Check that 1.5 holds: the same holds for a right and a
wrong commit. §2's equivalence with 68 §5 without undo then needs restating. For compiled items it
holds as written. For items whose step stays enabled, 68 §5 counted refusals only, and the new rule
also counts the accepted commits.

## Checked (holds)

- **The loops measured.** Durations review 2 D2 reports 500 kept wrong commits and 300
  commit-then-undo pairs on MCAS-2024-25 in `test` mode. The durations decision records the lesson
  loop. Note 68 §1 item 3 and §4 item 3 name the test cap and the undo loop as open, with the
  session's owner to close them. The note's framing matches.
- **The undo bound, given the rule as written, for compiled items.** Each undo pops the most
  recent kept commit (`session.ts` `undo`), and that commit cannot be undone again. Under rule 3,
  only a site's first or second try can be withdrawn, so a site takes at most 2 undos and a run at
  most 2s. An earlier commit can be reached only by undoing later ones first, so a declined undo
  of a later third try only lowers the count. The guided walk is the same, with sites
  `guide:<step>`, s_g = `script.length`. The bound is fixed per compiled item, because compiled
  items have no `scriptFor`.
- **Tries ≤ 3s and refusals ≤ 2s + 1 for compiled items.** s counts distinct step keys over all
  methods, which is `compile_items.ts`'s count, and the site is `m.args[0]`, the step key. A done
  step is not offered, so the only way back to a site is an undo (subject to B3 for other items).
- **The test, against note 67 §4.** Kept ≤ budget at every point under rule 4. Commits = final
  kept + undone ≤ budget + 2s. This matches "at most `budget` commits, plus `cap.undo.test` undos
  and redos".
- **1.4 and 1.5.** Declining makes no move for the player (rule 8). The undo decline and the cap
  decline say the same thing for a right and a wrong commit.
- **Ending at the undo is excluded** (§3) on the note's own reading: a request to withdraw is not a
  response. This holds whatever B1 decides about what counts as a try.
- **Citations.** 68 §5's unit and value; 79 §2.2 (its rule that a mark follows the actual inputs,
  §2.2's last part) and its decision; brainstorm 07 §5 via note 25; the decision "Every lesson and
  guide is bounded at each commit site, over all methods" for s.

## Editorial (no change to an act)

- **E1.** §3: declining "removes no outcome that could be reached at submit". It removes one: the
  over-cap failure (`uses N moves; the cap is B`). It also removes the marks that an over-cap act
  would have logged (1.6). The argument holds if it says the decline removes only a failure the
  player can avoid by not making the act, and only marks of acts that are then never made.
- **E2.** "The question": "Note 44 item 4 refuses unrestricted retries" quotes the finiteness
  paragraph that follows item 4, not item 4 itself. Note 68 cites it as "note 44 items 3–4, its
  finiteness paragraph".
- **E3.** Rule 5 adds `cap.tries_per_site = 3` next to `refused_per_site = 2`, but the status line
  lists only `cap.undo` and `cap.kept_at_commit`. Name it there too, and name the reader
  (`durations.py` reads `refused_per_site`).

## Handed on

- `item-compiler` / `session` (once the note is settled): the game's undo button is disabled only
  when nothing is kept (`game/src/ui/ItemRunner.tsx:98`). Whatever B2 settles needs the button and
  the widget to show the bound, not to send a declined act.
