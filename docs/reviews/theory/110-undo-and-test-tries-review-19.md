# Theory review 19 of note 110: bounding every act at a commit site, undo and the test's cap (round 10, reader A)

- **Reviewer:** thread "Review note 110 round 10 (reviewer A)", reader A of round 10 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 19: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `25bd1ea6` (round
  10: defect commit `e4793b58`, note 103 R2 method (a); side commit `25bd1ea6`, R3), its index row,
  the drafts [`undo-lessons-tests.json`](../../ask-drafts/undo-lessons-tests.json) and
  [`undo-guide.json`](../../ask-drafts/undo-guide.json), and the measurement
  [m3](../../theory/110-measurements/m3-sort-channel.ts) with its output.
- **Checked against:**
  - every finding of reviews [17](110-undo-and-test-tries-review-17.md) (reader A, `50b55fd`) and
    [18](110-undo-and-test-tries-review-18.md) (reader B, `d458cf1`), one by one (table below);
  - note 103 R2 and R3; note 107 R1; note 42 Q2 steps 1–3 and Q3; note 44 items 1–4 and its
    finiteness paragraph; note 68 §1 items 1–3, §4 and §5; note 75 §2; note 15 §7.9 item 4; theory 69
    §1, §4 and §5; note 25 C4 (c); note 105 as adopted (R5, R7, R8 brief 5); `docs/research-asks.md`
    A1–A4 and `procedure/ask.py`;
  - the decisions 2026-11-23 "Assessment is honest, not gentle (and not harsh)", 2026-11-24 "Skill
    tests use declarative dragging by default", 2026-11-24 "Interfaces never perform a step that is
    a skill" (Consequences), 2026-11-26 "A lesson item allows three tries at each commit site",
    2026-11-26 "The session log marks each act on its actual inputs after a wrong commit in a test"
    and 2026-11-30 "Durations price each mode as the engine runs it, and refuse unbounded items";
  - every other text in `docs/decisions.md` and `docs/theory/` that mentions undo (searched);
  - the code: `interfaces/src/engine/session.ts` (`kept`, `undo`), `procedure/durations.py`
    (`cap.undo`), `procedure/construct.py` (`fits`), grade 4's `productions.py` (`SORTS`) and
    `translation.json` (`field_templates`), `game/src/ui/Card.tsx`.
- **Method.** Reading, plus three runs.
  1. **ask.py rerun.** In a detached worktree of `25bd1ea6`, each draft's A1–A4 artefacts were stored
     again under a fresh slug with `ask.py new` and `ask.py set` in order. Every step was accepted,
     both stopped at A4 with "the derivation decides", and the rebuilt steps equal the stored ones.
  2. **m3 rerun.** `m3-sort-channel.ts` run from the root reproduces `m3-output.txt` byte for byte.
  3. **m3's whole-number probe.**
     [`110-undo-and-test-tries-review-19-check.ts`](110-undo-and-test-tries-review-19-check.ts) (run
     from the root as its header says; writes nothing) probes m3's pairs with the same whole numbers
     as strings, as m3 does, and as integers, the form the right value has.

## Question

Does round 10 resolve every finding of reviews 17 and 18? Are the author's claims true: lessons and
tests take U3, with A4 separated; 4d derives that the deadline counts commits made (from §7.9 item
4's "by the deadline", the 2026-11-24 per-move log and 68 §1 item 3) and on that basis excludes U1
and U2 in tests and, by 2.5, in lessons; A1 adds the made-cap options U5–U7 and their primed
variants; with 75 §2 and 68 §5's bias as inputs, U3 dominates under both the worst-case value and
minimax regret; m3 now covers 18 to 31 items; rule 7 sets `cap.undo` to 0 in every mode? Is the
"commits made" reading derived and not chosen? Is the option set complete? Does removing undo from
lessons conflict with adopted text about lessons or practice? Read fresh, does the note follow its
governing texts?

## Verdict

**Fail.** One blocking finding:

- **B1.** "Commits made" is not defined for a refused commit, and the derivation that makes the
  deadline count commits made covers refused commits too. A lesson refuses commits (68 §5), so
  under that derivation one refusal leaves the script unfinishable on 172 of 179 items. That is
  against the three-tries decision, and the note carries the option to lessons by 2.5. Rule 7's
  and 4c's "kept commits and commits made are the same" is false in a lesson with a refusal.

Four editorial findings, E1 to E4. By note 107 R1 they would fail the round on their own.

**What holds.**
- **The drafts reproduce, and the exit is the tool's** (method 1). `undo-lessons-tests` now takes
  A4's second exit. 4d, 4e, the status line and the index row state it.
- **Review 17 B1 is answered.** A2 now has note 75 §2 ("h each policy's bias relative to its own
  gain") and 68 §5 ("Bias is node-days held, less the time spent on attempts"). The derivation
  evaluates both levels of the objective at the worst laws. "The most negative attainable" is
  withdrawn. The worst-case argument holds: for every option the worst law leaves the node never
  held, and gain ties there. In bias, the made-cap options' worst case includes a player who undoes,
  so U3's worst value is at least each of theirs, and larger by the undos' time. The regret argument
  holds too. Pairing L+ and L−, each term of M's bias regret is at least U3's matching term. 68 §5
  is cited as the regret form the project applied to this class. On the test leg, the maximum of
  either criterion sits at a law where the node is never held. A test-leg law gives a gain regret
  of less than one node, since a slip with s ≤ 0.10 does not recur forever. So it never sets the
  lexicographic maximum, and the note is right that the test leg does not enter.
- **In a test, the deadline reading is derived, not chosen.** 68 §1 item 3 makes undo not reopening
  the cap a condition of the cap bounding a test's length, and an undo that gives the cap back is
  exactly a reopening. §7.9 item 4's "by the deadline" and the 2026-11-24 log ("Every drop is logged
  as a named move with its time") make an undone commit part of the run. Note 25 C4 (c), adopted,
  agrees and could be cited: its forced set is defined on "a finite weighted graph with nonnegative
  costs". A budget that an undo gives back prices a commit and its undo at −1 together, and the
  re-commit's path then costs less than its moves. Review 18 check 1 (172 of 179 items pass with
  `budget` + 1 commits made) shows the reading decides. So U1 and U2 are out in a test. B1 is about
  what the same reading does in a lesson.
- **Review 18 B1's missing option is added.** U5–U7 and U5′–U7′ cover the made-cap settings of
  every listed undo value, with both "commits made" and "commits and undos made". U2 and U6 are
  declared families with a `family_arguments` entry (review 18 E2). The guide's draft declares its
  U2 family too. E1 covers what A1 still leaves out.
- **No adopted text requires undo in a lesson or practice item.** The search found these texts on
  undo:
  - note 68 §4 item 3 ("closing the undo loop");
  - note 25 C4 (c)'s undo, which "restores the committed state" after a preview, not a kept commit;
  - note 67 and the durations decisions, which price whatever `cap.undo` says;
  - the two decisions in E3, which presuppose undo in tests but do not require it.
  None governs practice. Removing undo from lessons conflicts with none of them, except through B1's
  reading of the cap.
- **Rule 7 sets `cap.undo` to 0 for the guide, the lesson and the test**, and `durations.py` reads
  that shape (a whole number per mode).
- **Review 17 E1 and review 18 E1 are answered.** 3c reads H_b "on the last state at or under the
  cap", and it says the other reading changes the grade under every form and does not separate F1
  from F2.
- **Review 18 E3 is answered.** m3 counts the part bindings: 133 on 29 items, all from the
  relation-field, so any channel through the parts lies on the same 31 items.
- **Review 18 E4 is answered in the side commit.** 4a cites R5 (a) for the pairs, and the defect
  commit holds no side item (review 17 E3's concern).

## Measured

| Check | Result |
|---|---|
| `ask.py` rebuild of `undo-lessons-tests` (fresh slug) | A1–A4 accepted; A4 exit "the derivation decides"; steps equal to the stored draft |
| `ask.py` rebuild of `undo-guide` (fresh slug) | A1–A4 accepted; A4 exit "the derivation decides"; steps equal to the stored draft |
| m3 rerun | identical to `m3-output.txt` |
| (3) m3's pairs probed with "7", "0", "1000000" as strings | **35 pairs on 18 items** close (m3's "lower bound") |
| (3) the same pairs probed with 7, 0, 1000000 as integers | **0 pairs on 0 items** close |
| (3) the 35 pairs | each probes position 1 or later of a list of integers (e.g. `[15,5]`, right value 5; `[5000,300,50]`, right value 50); 31 relation-field, 4 answer-field; none probes a relation word |

## Blocking findings

### B1. "Commits made" in a lesson: the derivation also counts refused commits, and the option is carried there

**Where.**
- 4d, *What the budget counts*: "A deadline bounds the run, its search and its execution, and an
  undone commit was executed: the decision 2026-11-24 … logs every drop 'as a named move with its
  time'. … So a budget that an undo gives back is not the deadline. … So U1 and U2 (every u) are
  excluded in a test, … and in a lesson by 2.5."
- 4d, *The rest are finite*: "kept ≤ commits made ≤ budget".
- 4c U3: "Kept commits and commits made are the same."
- 3c: "§4 takes U3, under which no undo is made, so kept commits and commits made are the same."
- Rule 7: "So kept commits and commits made are the same, and the budget of rule 3 counts both."
- The draft's A1 component "what the budget counts", with the value "commits made (an undo does not
  give the cap back)", set by U3 and by every made-cap option, scoped to "one-commit lesson" and
  "grade 4 course" in both modes.

**The defect.**
- **The derivation proves too much.** Its premises are that a deadline bounds what the run executes,
  and that a commit counts because it was executed and logged "as a named move with its time". A
  refused commit in a lesson was executed and logged with its time too: it is a try at its site (68
  §5) and is priced in U and H. Nothing in 4d separates an undone commit from a refused one. Under
  4d's own grounds, a lesson's deadline counts refused commits.
- **In a lesson that contradicts an adopted decision.** The decision 2026-11-26 "A lesson item allows
  three tries at each commit site" ends the item only at the third refusal at a site. On the 172 of
  179 compiled items whose script is as long as `budget` (m1, m2), one refusal followed by the
  script makes `budget` + 1 commits. If the budget counts commits made with refusals included, F1
  offers nothing at the last step, and the lesson cannot be passed after a single refusal. The note
  carries "what the budget counts" to lessons by 2.5, as one setting for both modes (A1, and 4d's
  "in a lesson by 2.5").
- **The identity the rules state is false in a lesson.** Under U3 a test makes no undo and refuses
  nothing, so there kept = made. A lesson refuses wrong commits, so after any refusal commits made
  exceed kept commits. Rule 3 bounds kept commits. Rule 7 says the budget "counts both" because they
  "are the same". In a lesson with a refusal they are not, and the rules do not say which one the
  cap reads there. `cap.kept_at_commit = true`, "meaning that bound", therefore has no fixed meaning
  in lesson mode.
- **The same gap is in the comparison.** The made-cap options' "kept ≤ commits made ≤ budget" and
  the time argument ("commits made are at most `budget` under both") are stated for a test. In a
  lesson, U5–U7's runs depend on whether refusals count, and the draft never says.
- **What rests on it.** Carrying U1 and U2's exclusion to lessons, U3's setting of "what the budget
  counts" in lessons, rule 3's meaning in lesson mode, and rule 7. The decision to take U3 probably
  survives. In a lesson, U3 removes undo whatever the budget counts. But the setting U3 lands is not
  well defined, and as derived it conflicts with the three-tries decision.

**Against.** The decision 2026-11-26 "A lesson item allows three tries at each commit site"; note 68
§5; note 15 §7.9 item 4; the decision 2026-11-24 "Skill tests use declarative dragging by default";
note 105 R5 (a) (an option is one setting of every component, over its scope); the note's 4c, 4d and
rules 3 and 7; the draft's A1 and A4.

**For a pass.** Define "commits made" for every kind of commit a mode has: kept, undone and refused.
Then do one of these:
- Derive from the texts why a refused commit does not count against the deadline while an undone
  one does. For example, H_b may be the scored item's event, with a lesson's refusals bounded
  separately by 68 §5. In that case, say whether "what the budget counts" is one component across
  lessons and tests under 2.5, given that a test refuses nothing.
- Or state the value as "accepted commits, kept or later undone", and show that the deadline
  argument licenses exactly that.

Then restate 3c, 4c's U3, 4d, rule 3's meaning of `cap.kept_at_commit` in lesson mode, and rule 7
so that they agree with the three-tries decision. Re-store A1 and A4 with `ask.py`.

## Editorial findings

- **E1. A1's undo values omit the landing place's own form.** `cap.undo` is "a whole number per
  mode, lesson, guide and test" (`durations.py`; the decision 2026-11-30 on durations), so it is a
  bound on undos per item, not per site. A1's "undo offered" lists none, at most u per site, a try
  per site, and unbounded. It has no "at most N undos per item" family, which is the value the
  landing place takes (R5 (b): "A1 lists the values the landing place can take"). The result does
  not change. With a kept cap, one undo and the re-commit pass at `budget` + 1 commits made. With a
  made cap, L+ and L− and the time comparison apply to any option that allows a record with an
  undo. But neither the evaluations nor `family_arguments` say so. Also say that "none" with "kept
  commits" or with "commits and undos made" gives U3's acts, so those settings are U3 under other
  words (R5's residual), and are not missing options. Add the per-item family, or state the two
  arguments over every option that allows at least one undo.
- **E2. m3's "lower bound" of 18 items comes from the probe's type, not from the sorts.** m3 probes
  with the strings "7", "0" and "1000000". On all 35 pairs they close, the probed position is an
  integer inside a list, such as the quantity 5 in a relation-field product `[15,5]`, and the
  consumer's port is `numbers`. That sort takes only integers in a list, while `number` takes an
  integer or a digit string. Probed with the integers 7, 0 and 1000000, none of the 35 closes
  (method 3). The right value is an integer, so a typed whole number that the field parses into the
  same role list has the right value's form, and it opens the consumer as the right value does. So
  whole numbers close no pair. The note's reason, "there a port takes a narrower sort than 'a
  number', such as a relation word", is not what happens: no closing probe replaces a relation word.
  The upper bound of 31 items stands where a fraction, a decimal or a word is in the producing
  field's language. The lower bound measured is 0, and "at least 18" is unsupported. This appears in
  the status line, L8, 4a, the round-10 summary, "What would change it" and the index row. Restate
  it as "at most 31 items", or probe each field with entries its parse produces.
- **E3. Two adopted decisions presuppose undo in tests, and the note does not name them.** The
  2026-11-24 decision "Skill tests use declarative dragging by default" (Anthony) lists among the
  wasted moves "tracked against mastery" the "moves undone". The draft's `moves logged` row quotes
  only the sentence's first half. The 2026-11-26 decision "The session log marks each act …" says
  "Undo restores the state before the wrong commit." Neither requires undo to be offered, so U3
  conflicts with neither. But under U3 the first names an empty category, and the second describes
  an act no mode offers. CLAUDE.md's conventions ask for a pointer on old text when a new rule makes
  it idle ("Never leave two live versions"). Say in 4d or §5 why neither binds U3: the 2026-11-24
  decision records moves and leaves their use as evidence "an engine question". Name both in the
  "Governs" line, so that adoption points them at the rule.
- **E4. The guide's derivation omits the corrective walk that the three-tries decision names.**
  4d's guide leg and `undo-guide` A4 cover the two walks `Card.tsx` runs, the worked example and
  "Show me how". The decision 2026-11-26 (the draft's own row `three tries`) says "the third refusal
  at one commit site ends the item, failed, and the corrective walk follows". That walk comes after
  the practice item and before the scored items. It is plausibly part of "practice and its
  feedback", one of the class's two opportunities, and its record may be part of "the first practice
  record". If so, L+ and L− apply to it, and "the options then differ only in time" does not hold
  there. U3 still wins, by the lesson leg's paired argument. Name the walk, and either show it is
  outside both opportunities or apply that argument. Note also that `Card.tsx` does not run it today.

## Handed on

- **Durations builder:** `procedure/durations.py` (lines 48–51) still prices a test at `budget + 1`
  with `cap.undo.test` undos while 110 is open. Unchanged until 110 is adopted. Under B1's fix it
  must also follow what the lesson's budget counts.
- **Session owner:** `session.ts`'s comment "Kept moves (the cap counts these; undo is free)" states
  the kept-cap reading, which 4d now excludes in tests. It changes when 110 lands.

## Earlier rounds' findings

| Finding | Status at `25bd1ea6` |
|---|---|
| Review 17 B1 (the tie omits the bias level) | Resolved: 75 §2 and 68 §5 are inputs. Both levels are evaluated, and U3 is ahead in bias under the worst-case value and under minimax regret. The −∞ centring is withdrawn. |
| Review 17 E1 (which state "there" names) | Resolved: the last state at or under the cap. The other reading is said to touch the grade under every form. |
| Review 17 E2 (m3's probes outside the templates' languages) | Partly: per-template counts are given, and 31 is the upper bound. The new lower bound is a probe-type artefact (E2 here). |
| Review 17 E3 (side items in the defect commit) | Resolved for this round: the R5 citation is in the side commit, and the defect commit holds the patches. |
| Review 17, handed on (durations; the 69 pointer) | Durations: open, see Handed on. The 69 pointer is unchanged and still lawful. |
| Review 18 B1 (U1 and U2 pass a test past its deadline) | Resolved in a test: derived from 68 §1 item 3, §7.9 item 4 and the per-move log, with the made-cap options added. Carrying it to lessons raises B1 here. |
| Review 18 E1 ("its state there" needs "last") | Resolved. |
| Review 18 E2 (U2 a family) | Resolved in both drafts, with `family_arguments`. E1 here covers the per-item form. |
| Review 18 E3 (the shape channel) | Resolved: the 133 part bindings on 29 items lie within the 31. |
| Review 18 E4 (R5 (c) cited for infinity) | Resolved in the side commit: R5 (a), for the pairs. |
| Review 18, handed on (durations; `session.ts` comment) | Open: see Handed on. |
