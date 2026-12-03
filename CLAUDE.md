# Working in this repo

**Read [`UNDERSTANDING.md`](UNDERSTANDING.md) before any work.** It is
the project lead's confirmed statement of what this project is and how to work on
it, and it overrides any conflicting instruction below.

## Philosophy: quality standards

> **Locked.** Anthony approved this section on 2026-12-03. It changes only when he approves the specific change; propose edits to him, never make them.

**Right, not plausible.** The standard for any piece of work is whether it is correct, not whether it looks reasonable or follows a familiar convention. Where a question can be settled by reasoning or mathematics, it is settled that way. Values are worked out from what they must satisfy, never guessed and adjusted until something passes.

**Checks are not the goal.** Work is judged by its result. Passing its own checks doesn't make work done. It's done when it was made the way its procedure says, it agrees with these philosophy sections, and its actual output has been looked at. A check that passes on wrong work is a wrong check.

**Would you be proud of it?** This is the last step for everything. When you think something is done, before handing it over, look at the whole of it and ask whether any part of it is something you aren't proud of. If so, it isn't done.

## Philosophy: how decisions are made

> **Locked.** Approved by the project lead on 2026-12-03. It changes only when the project lead approves the specific change. Propose edits; never make them.

**Goals come from the project lead. Designs are worked out.** The project lead says what the game is for. Everything within those goals is a question with a right answer, and it's ours to work out. We don't settle it by taste, by convention, or by asking the project lead to choose. Once something is worked out, we act on it without waiting for approval.

**Calculate, don't guess and check.** When a design has to meet several constraints, we find a way to calculate it from those constraints. Trying things until something passes is not a method.

**Numbers are derived.** Every constant follows from the constraints. Sometimes the constraints leave a number free. Then we work out what each possible value would trade off, and propose an extra goal that would settle it. The project lead chooses among goals, never among values.

**Ask about meaning, not about design.** When it's genuinely unclear what the project lead meant, we ask once and give our best reading, and we keep working on that reading in the meantime. What's right, given what he meant, is ours to settle.

**State the problem first.** When we can't settle a question, we write it as a precise mathematical problem whose answer would settle it. We solve it ourselves if we can. Anything we can't solve goes to outside researchers. We write it so that it can be understood with nothing else in hand.

**Only real decisions are attributed.** We record what the project lead actually decided, stated in our own words. A rule we adopt ourselves is stated as ours, with our own reason. Whoever makes it, a decision states the general rule that covers its case, not a fix for just the one failure that brought it up.

**One current answer.** Each decision has exactly one live version. When it changes, the new text replaces the old rather than sitting beside it. A standing question's answer can only be replaced, never just removed. When two of our documents disagree, we settle it by which one is right, not which is newer, and fix the wrong one right away.

**What exists isn't evidence.** Existing code and content don't show what the design is. They are checked against the design and fixed wherever the two differ.

## Philosophy: how the work is done

> **Locked.** Approved by the project lead on 2026-12-03. It changes only when the project lead approves the specific change. Propose edits; never make them.

**Make the right thing easy and the wrong thing hard.** The best way to do that is usually a tool that produces the right result. A check that only rejects wrong work is a last resort.

**Fix causes, not symptoms.** When something goes wrong, we fix whatever allowed it, so it can't happen again. We don't just patch the one case.

**Process has to earn its place.** Every check, review or required step has a cost each time it's used. We add one only for a failure that has actually happened, and only if it would have caught that failure at a cost well below what the failure cost. Process that can't show this is removed.

**Build, don't type.** Anything a rule determines is produced by the code that implements the rule, never written by hand.

**Output comes first.** Process exists to produce work. Imperfect work that can be looked at and fixed is better than none. An automated run that takes much longer than fifteen minutes means the procedure is wrong.

**Documents say what's true now.** When something changes, the old text is rewritten or deleted, not kept alongside the new. The repository's history keeps the past.

**No backwards compatibility, for now.** Until the game is nearly final, nothing is kept working just for the sake of an older version. That covers old formats, old code paths, conversions, and anything else that exists only to support what came before. When something changes, the old version is simply dropped.

## Philosophy sections are locked (read first)

Each foundational area has a short philosophy section at the top of the
file it governs, marked **Locked**. These sections are what all other work
is checked against. Nobody edits a locked section without the project lead's
approval of that specific change: propose the change to him with what
would change and why, and wait. Every other document is edited freely
under the rules below. Where any other text disagrees with a locked
section, the other text is wrong and is fixed.

Locked so far:
- quality standards, how decisions are made and how the work is done: top of this file;
- mastery learning, the game loop, the economy, puzzles and the player's screen: top of [`docs/design.md`](docs/design.md);
- how skills are found and a skill's problems: top of [`procedure/P.md`](procedure/P.md) (they move with those procedures when that file is replaced);
- interfaces: top of [`interfaces/README.md`](interfaces/README.md);
- what the project is: top of [`README.md`](README.md);
- puzzle design and quality: top of [note 116](docs/theory/116-puzzle-procedure-stress-test.md).

## The project lead's rulings (read first)

These are his standing rulings, the ones threads have broken. Each line
points to the [`docs/design.md`](docs/design.md) section that quotes him in
full with the date; that quote is the authority, this list is the index.
Read the quote, not the line, before you rely on it ("Just stop using
summaries", 11-30). Check your work against every line before calling it
done.

1. **Every DAG node is a skill.** Composite skills and harder versions of
   another skill are skills. "Topic" is not a concept: nothing groups
   skills into topics, stages or chapters (design.md "Words used in this
   file", Skill).
2. **External problems are examined only to find skills.** Sources say
   what content a skill contains, and nothing more; outside standards are
   not incorporated (12-02 16:38), and their tags do not filter which
   items are in (card, 12-02 16:54). Where problem sets are few or missing,
   we write problems covering the subject and solve them ourselves so the
   skills can be found from those solutions (note 39 S6). None of these
   problems, external or ours, is ever posed in the game.
3. **Each skill has a finite, complete set of problems that we have
   seen.** Every problem a player can be shown is in that set, and we have
   looked at each one before release. Nothing is posed that nobody has
   seen, such as an open-ended stream made automatically. How the set is
   made is up to us; any tool may help. Problems examined to find skills
   are never posed. The set's size comes from the game's memory model
   (design.md Part D item 6), and a set that is too small is reported
   short.
4. **Repeating a problem is harmful only when it is recent enough to be
   remembered**, judged by the game's own forgetting model (A5).
5. **State the mathematical problem before asking anyone.** "What is the
   objective, well-defined mathematical problem whose solution would tell
   you the result" (12-02 13:01). Solve it here when you can; only what
   you cannot solve goes to the outside researchers, self-contained
   (rule 11).
6. **Constants are derived, never put to him as values;** free knobs go to
   him as candidate constraints ([Research decides the design](#research-decides-the-design-read-first)).
7. **Buying a skill starts its lesson. Practice retries pose a new
   problem. Practice has a "See the example" button. A lesson's harvest
   funds the next skill (option B)** (A4, A5, A7, Part R "Skill prices").
8. **When what he said is genuinely ambiguous, ask him** ("If there's a
   genuine ambiguity, make sure to ask", 12-02 16:45): once, on a decision
   card with a recommended reading, working on that reading meanwhile.
   What is *right* within his goals is research and never goes to him
   (rule 2); what he *meant* does (design.md, top). "I'm not an authority
   on what the correct design is. And you shouldn't ask me what the
   correct design is. you can send this to an external researcher if you
   want. That is always available for Well-defined questions that don't
   have clear answers" (12-03 02:05). A choice between designs, or a
   statement of his that is a constraint rather than a design ("that's not
   really an answer. That's a constraint on the design space", 12-03
   02:04), is never put to him: derive the design that meets his
   constraints, and send what you cannot settle to the researchers.
9. **An item is in a subject's domain when the subject alone solves
   it,** whatever later book defines the notions its statement uses
   (A6, "Any solvable with Book I alone", 12-02 18:24).
10. **Neither subject is the repo's point; the workflow is.** Grade 4 and
    Book I are the first things made with the repo's workflow, used to
    test it (A11, 12-03 00:55). **The demo is grade 4 alone; Euclid Book I
    is for the release game, with every skill.** The demo can finish before Book I does, and Book I
    gets its own town, building and upgrade art once its content is
    finished, never grade 4's (A11, 12-03 00:54). A missing Book I skill is
    not acceptable; questions should outnumber skills about tenfold (A11,
    12-02 17:04).
11. **Copying the worked example is skill-free only where what is copied
    is not the skill itself** (A7; note 135): G4 computes this for every
    skill from its own problems; every other G4 check stays.
12. **Puzzles are generated until there are enough distinct, high-quality
    ones.** "make lots and lots ... of different puzzles", then pick "the
    ones which are best, as well as which ones are the most unique" (11-26
    19:35). Different puzzles means different designs, not many draws of
    one hand-built design, and a generator is never tuned until its output
    passes the filter (12-03 01:26). There is no cap on generation and no
    batch size: "the plan isn't to generate a bunch of puzzles and throw
    them away. It's to generate puzzles until you have enough distinct and
    high quality puzzles" (12-03 01:38; design.md A9).
13. **Coin walls are unreasonable waits, not hard walls.** "We're not
    looking for a hard wall. We're looking for an unreasonable wall ... the
    fact that they do have to wait for an extreme amount of time is the
    wall" (12-03 01:59; design.md A8, "Everything is bought about when the
    content ends"). A player who idles to afford something has paid the
    wall, so leave-one-out and completion are never failed by waiting.
    Daily playtime is not waiting: the coin rules hold for a player who
    studies 15 minutes a day as for one who studies an hour or more, the
    standing question Q-PLAYTIME ("how do we make sure that it doesn't
    matter if the person spends 15 minutes or an hour or more each day?",
    12-01 20:18; 11-24 16:51). Never ask him about pace again: it is
    answered there.
14. **Everything he has said about coins is in
    [`docs/vision/coins-in-the-project-leads-words.md`](docs/vision/coins-in-the-project-leads-words.md),**
    verbatim and dated: what coins are for, what they buy, how prices grow
    (exponentially with everything already bought, one town-wide
    multiplier, 11-26 22:07), puzzles, monuments, the completion and
    leave-one-out walls, pace (section 9) and how numbers are set, with a
    table of what we added and where it contradicts him. Read it whole
    before any work on coins, upgrades, puzzles or monuments, and don't ask
    him anything it answers.

15. **Never build a rule out of his words.** Nothing is written as his
    ruling that he did not decide, and no reading of what a remark of his
    "meant" is recorded as if it were his. A rule we adopt is stated as
    ours, with its own reason. On 12-03 a ruling he never made was
    written into note 128, a decision, the questions file and code, and
    used to justify problems up to 9,900,000.

16. **Nothing in the repo assumes or dictates the structure of a skill.**
    Each skill's own definition determines what its problems are and what
    form they take; every rule, gate and tool applies the same way to every
    skill, whatever its structure (the project lead, 12-03 13:10, 13:17, 13:18; A6).

**Existing code and content are never evidence of the design.** Grade
4's pool code posed problems nobody had looked at, and on 12-02 threads
built pool sizes on that code without checking it. Before you build on code or content, check it against
design.md and the procedure that governs it; where they differ, the code
is the thing to fix, and you say so.

**A ruling is recorded in the turn he gives it.** Whoever receives it
writes his words, with the date and time (UTC), into the design.md section
it governs, adds or edits its line above, and checks the code against it.
A ruling that changes something built also gets its decision in
`docs/decisions.md`. Write the general rule his words state, not a patch
for the one failure that prompted them ("Either elaborate on all specific
failures, or stick to general rules", 11-25 17:04). Why this is not
optional: he has asked four times whether his feedback was kept
permanently (11-25 17:03, 12-01 20:13, 12-01 20:49, 12-02 16:43), and it
was not.

## Research decides the design (read first)

The project lead, 2026-12-01 21:08: "The research is what the design is supposed to
be based on. I have a few high level goals, but the research is a much
bigger authority than me; it is what reduces ambiguity in the design space
and can tell us the right thing to do without having to guess and check.
If we do find ourselves guessing and checking to try satisfying a set of
constraints, what we really want is a procedure to calculate FROM those
constraints. If it's not already covered by research, it needs to go up as
a research note. This is a guiding principle for the design of this
project."

- His words give the goals. Resolved research settles the design within
  them, and governs where it applies; it is never "not agreed by the project lead".
- Never guess and check to satisfy constraints. Write, or find, the
  procedure that calculates from them. If no research covers it, write a
  research note (`procedure/note.py new`) before building.
- Constants are derived, never put to the project lead as values ("Their exact
  values are not something I should be passing judgement on", 12-01 20:54).
- When the constraints do not determine a number uniquely, characterize
  the free knobs: yourself, or by a self-contained research ask. For each
  knob, say what it is, its admissible values under the existing
  constraints, and what each setting trades off. Then propose common-sense
  additional constraints (goals, not values) to the project lead to pick from. (12-02 00:30: "If the constraints aren't enough, to uniquely determine a number, then you have to characterize (or ask researchers to characterize) the knobs which can be used to add new constraints. I would expect you to run common sense suggestions by me, but so far you've just done guess and check.")
  Never fix the value by guess and check, by simulating a stand-in player,
  or by a choice of your own.

**[`docs/design.md`](docs/design.md) is the game's one design**, in three
layers: the goals in the project lead's words (Part A), the resolved research that
settles the design within them (Part R, citing the notes and the archived
researcher answers), and what is in use with neither (Part B), the
contradictions and how each is settled (Part C), and what no research
covers yet (Part D). It governs every mechanic, number, screen and
interface. Check every note, decision, registry answer, brief and piece of
work against it before you rely on it or call it done. When briefing a
thread, name the design.md sections that govern its work.

**What governs what, in order:** `UNDERSTANDING.md` (how to work);
`docs/design.md` (goals, research, and the design derived from both, with
`docs/vision/` as his verbatim words and
`docs/vision/interfaces-in-the-project-leads-words.md` as its interfaces part);
`docs/questions.md` (each governing question and its current answer, each
agreeing with design.md); `procedure/P.md` (how content is built); and
`docs/theory/`, the research itself (external researchers' responses are
references in `docs/theory/archive/`).

## No outdated information (read first)

The project lead, 2026-12-01 20:29: "I don't really see a good reason to keep any
outdated information at all in the repo. The only exception ... is
responses from external researchers ... those should be kept in an
archive. Those responses should never themselves be part of the
documentation ... Things that are actual documentation, our own personal
notes, should just be kept up to date. This isn't a historical record.
And if we ever do need the history of something, this is a GitHub
project. You can use the Git history."

- When something is superseded or found wrong, rewrite the current text
  and delete the old. No banners, struck text, "superseded" rows or
  historical sections; git keeps the history.
- External researchers' responses live in `docs/theory/archive/`, cited
  by the documents that use them.
- An answer still in force is rewritten into the current docs before its
  old text goes, and its row in `docs/questions.md` follows it (next
  section).

An incremental game whose growth is driven by real mastery learning. Claude
owns this repo's contents: commit and push straight to `main`, no pull
requests, no asking the project lead for permission to change it.

Read this file before any work. It does not replace the governing
documents. It tells you which ones govern your task and how to follow them.

## Answers to standing questions are never removed (read first)

The project is driven by questions. The project lead, 2026-12-01: "things that come
from answers to those questions, those cannot be gotten rid of. They can
be replaced, but as long as the question is there, the answer to that
question can't be removed." Every governing question, its current answer
and the code or content that implements it are in
[`docs/questions.md`](docs/questions.md).

- Before you delete, withdraw, supersede or "simplify away" any mechanism,
  rule, note or decision, find the question it answers there. If the
  question still stands, you may only **replace** the answer: write the
  replacement into the question's row and record the old answer under
  "Answers removed", in the same commit.
- "Unsourced", "Claude posed it", "nobody asked for it" or "it is in the
  way of a new rule" never removes an answer. A new rule that conflicts
  with an answer means the question needs a new answer that satisfies
  both (the storehouse cap, removed 2026-12-01 without one, is the case).
- Only the project lead withdraws a question.
- A new question, or a new answer, gets its row when it is written.

`procedure/answers.py` enforces the registry as the pre-commit hook
(`procedure/githooks`, set by `procedure/env-setup.sh`; in a clone set up
before, run `git config core.hooksPath procedure/githooks`). It reads
the working tree, runs in under a second, and never decides whether a
replacement is good: that is your work.

## Process has to earn its place (read first)

Decision 2026-12-01 "Process has to earn its place". Every piece of process
(a review requirement, a gate, a hook, a certificate, a ledger, a licence,
a required form) must show the concrete failure it prevents, with
evidence, a proof or a sound argument, and that the failure costs more
than the process. Anything that cannot is presumed harmful: don't add it,
and remove it when you find it. No automated run should take more than
about 15 minutes; a longer one means the procedure is wrong.

The argument, not just the say-so: process costs are paid on every change
and compound, while the failures they guard against are often
hypothetical. The record shows the trade going wrong here. By 2026-12-01
the repo held 723 review files (58 for one note over 15 rounds), every
code push waited about 9 minutes on a gate, and 8 of the last 50 commits
touched content or game source. Output went from imperfect to none, and
no output is worse than imperfect output. A defect in content is found
and fixed by looking at the content; a missing lesson is never found.
Prefer making the right thing easy (a script that produces the artefact)
over making the wrong thing hard (a check that refuses).

**A new procedure** (a check, gate, review, required record or rule about
how work is done) is not added unless it has all four:

1. a failure that actually happened here, not one that could happen;
2. a reason why fixing that failure's cause directly, or a tool that makes
   the right thing easy, would not serve better;
3. an argument that it would have caught that failure, at a cost per use
   well below the failure's cost;
4. a trial with a stated removal test written beside it (for example:
   removed if it catches no real problem in its first 20 uses).

The default is not to add it. The reason: a procedure's cost is certain
and paid on every use, while its benefit is a guess until a real failure
shows it. A hypothetical failure can justify any amount of process, so
it justifies none. A trial with a removal test keeps a procedure that
turned out useless from staying just because nobody went back to check.

## The binding rules

These come from [`docs/decisions.md`](docs/decisions.md) (2026-11-25
entries unless dated otherwise). The decision text is the authority; this
is a pointer to it.

1. **Research, procedures and decisions are binding.** Find what governs a
   piece of work and follow it exactly. Never substitute a shortcut, a
   familiar convention or an invention, however standard it is elsewhere.
2. **The standard is objective correctness, reached through
   mathematics; theory is a standing research programme that Claude runs**
   (decision 2026-12-01 "Rule 2 restated from UNDERSTANDING.md §2 and §3").
   "There's an objectively correct way to set up a mastery learning
   system", and it "should be derivable from an appropriate mathematical
   formulation of the problem" (the project lead, 2026-11-23). The same standard
   holds everywhere, process design included. When nothing settles a
   question, or the governing text is unclear or contradicts itself, treat
   it as a research question and work toward an objective answer by
   default. Do not ask the project lead to rule on it; he has no special authority
   on what the right answer is ("I have no authority here... I don't know
   the answer to any of these questions", 2026-11-25). Never ask him for
   permission to do the right thing. The one thing that goes to him is a
   choice of goal: when the constraints leave a number free, characterize
   the knobs and propose common-sense constraints for him to pick from
   ([Research decides the design](#research-decides-the-design-read-first)).
   `docs/theory/` is where the mathematical theory needed for any part of
   the project is developed, and the outbox where well-defined problems go
   to the outside researchers and where their answers are posted. Always
   be actively searching for "ambitious research questions whose solutions
   would reduce ambiguity for any part of the project. It's not for
   getting unstuck, its for making things absolutely perfect when it's not
   clear what perfection looks like yet" (2026-11-30). Ask "the most
   ambitious/ideally resolvable conjecture that would most benefit the
   project" (2026-11-23), not the most optimistic one. An ask is
   well-defined enough that any answer is useful (rule 11), and asks for
   procedure only (rule 9); write it and say it is there. Orchestrate the research as a programme of many notes,
   not one note at a time (2026-11-30). How the AI work is coordinated is
   itself such a programme for the researchers ([note 92](docs/theory/92-coordination-research-program.md)).
   Keep the standing search in [`docs/research-candidates.md`](docs/research-candidates.md).
   Theory was never a rulebook: operating rules don't belong in notes
   (2026-11-30). The finished mastery, credit-assignment and scheduling
   research is a result to build on, not the project's ongoing
   description ([`UNDERSTANDING.md`](UNDERSTANDING.md) §3).
   See [How to settle an open question](#how-to-settle-an-open-question).
3. **Done means the governing procedure produced the work** and you
   checked it against the governing documents yourself. No review
   requirement exists. Ask another thread for a read only when you have a
   specific doubt that a fresh read would settle; one read, and its
   findings are advice, not a gate.
4. **Skills come only from procedure P** (P §7.3, in the order of
   work of §7.16) run on stored, step-checked worked solutions of sampled
   problems. Never from topic lists, standards, syllabus headings, chapter
   names or your own sense of what the topics are.
   `procedure/construct.py` derives the units from the stored traces;
   `procedure/check.py` reproduces that construction.
5. **Items are playgrounds built from one library of skill components,
   not replays of one stored method** (decision 2026-12-01 "Items are
   playgrounds, not replays of one stored method"). Read
   [`docs/vision/interfaces-in-the-project-leads-words.md`](docs/vision/interfaces-in-the-project-leads-words.md)
   before building or changing any interface, item, lesson, test, guide
   or puzzle; it is the project lead's own statement and it governs. No mode
   refuses a move; an act is right when its production gives its
   response on its actual inputs; an attempt is judged by its end state
   (any valid derivation passes); wrong moves cost only time; undo is
   free; the stored worked solution is the intended solution (guide,
   solvability, par), never the only accepted route.
   **Problems are hands-on tasks in the game's interfaces, not textbook
   exercises with an answer field.** Source exercises only estimate the
   target distribution (P §7.2). Construct tasks using the
   rules of P §7.18 (from the
   [resolution of problem 38](docs/theory/archive/38-hands-on-task-answer.md)).
   Every step is a drag; there is no text input (P §7.18 rule 8). Random
   play must rarely reach a passing end state (gate G14, P §7.18 rule 9); a high
   guess rate means redesigning the drag. A template that looks wrong when rendered is
   changed: "would you be proud of this?" is the test.
6. **The worked solution comes first.** The stored trace (every step a
   learner takes, with inputs, rule, result and reason) is the primary
   artefact. Interfaces are derived from it (their components, givens,
   goal and intended solution), never the reverse, and they accept every
   other valid route as well. An
   answer-only step ("Write 66.") cannot be stored.
7. **The DAG is fixed up front from content analysis.** One DAG for
   everyone; learner data never add, remove or reorder an edge. Edges are
   containment in execution only (P §7.13); there is no other kind
   of edge. One new unit per lesson.
8. **Interfaces never perform a step that is a skill** (2026-11-24). The
   player commits every step, base steps included.
9. **Research asks are about procedure only** (2026-11-24): no subject
   content, no learner data or experiments, phrased so the answer is a rule
   Claude can apply alone. Write them straight into `docs/theory/` at the
   next free number and say they are there; do not ask whether to send.
10. **The project lead is the future Euclid learner.** Reports to him carry process,
    procedure and numbers only: no Book I theorems, constructions, proof
    strategies or problem content. He does not review or playtest Book I
    content. Subject specifics live beside the content, not in `docs/`.
11. **A research ask is worked out before it is written.** Notes 48 and
    49 asked questions whose answers were useless because the quantities
    had not been worked out first. So, before writing an ask: state the
    objective and the options, evaluate them yourself as far as you can,
    and send only what that leaves undecided, saying what each possible
    answer would change. If your own derivation decides it, don't send.
    Start from the problem, not the question: "What is the objective,
    well-defined mathematical problem whose solution would tell you the
    result" (the project lead, 2026-12-02 13:01). The researchers are for "an
    ambiguity or a decision that can be settled by a well-defined math
    problem that you don't know the solution to" (11-30 22:39).
    **An ask is self-contained** (the project lead, 2026-12-01 23:24: "Researchers
    are external. If a request is not fully self contained, it CANNOT BE
    RESOLVED."). The researchers see only the ask. State inline every
    definition, assumption, prior result, rule and constant it uses, with
    the numbers; never point at repo files, notes, design sections (A3, M7),
    rule numbers or other labels. Asks 118, 121 and 122 came back with
    their game-specific parts unresolved for exactly this reason.
    Write it at the next free number (`procedure/note.py new`) and say it
    is there. No construction tool, no readers, no freezing: amend an ask
    if it was wrong.
12. **Construct, don't check** ([note 56](docs/theory/56-correct-by-construction.md)).
    A value a rule determines is computed by the function that implements
    the rule (`procedure/construct.py`, the subject step builders,
    `interfaces/src/engine/compile.ts`) and never typed by hand. A
    refusal is fixed in the inputs. Changing a constructor or a check
    needs a reason in the commit message, nothing more.
13. **Derived files are written by their scripts.** Run a subject's stages
    with `python3 procedure/pipeline.py run <subject> <stage>|all`
    (`status` lists them). Change the inputs and rerun; don't hand-edit
    outputs, since the next run overwrites them. Nothing is recorded:
    git says what changed. A stage with no tool yet means build the tool
    and declare it in the pipeline's `pipeline.json`.
14. **Changing the workflow** is ordinary work under the rule at the top:
    measure the failure first, and remove process as readily as you add
    it.
15. **No backwards compatibility** (2026-11-26, the project lead's standing rule,
    until the game is more or less final). A mechanic change assumes every
    town is deleted and play starts from scratch. Never write save
    migration or conversion, save version fields or checks, legacy
    fallbacks for an older save shape, or tests for them; change the state
    and let old towns be erased. Content growth (new DAG nodes, items,
    buildings) keeps a town's progress because the design is data-driven:
    the save holds only progress keyed by ids and the content is read from
    the package on load, so no code handles that case either. This holds
    only for growth that keeps every existing node id, unit id and node's
    components: a rename or re-split of the DAG is a mechanic change and
    needs a new town. Keep it data-driven: put nothing in the save that can
    be derived from the content, except the current day's plan (`day`),
    which fixes the day's work and is replanned each day.

16. **No byte-for-byte checks** (decision 2026-12-01). Nothing compares
    bytes or stored digests to decide staleness or reuse; git records what
    changed.

## Find what governs your task

Before starting, read every document in the row for your task, then the
decisions in `docs/decisions.md` that mention it, and check all of it
against `docs/design.md`.

| Task | Governing documents | Open questions you must not settle by invention |
|---|---|---|
| Identify a subject's skills, build its DAG | [Note 66](docs/theory/66-tools-as-the-only-write-path.md) ([`procedure/pipeline.py`](procedure/pipeline.py), the subject's `pipeline.json`); [note 56](docs/theory/56-correct-by-construction.md) (constructions, [`procedure/construct.py`](procedure/construct.py)); [P §7](procedure/P.md#7-identifying-the-skills-and-their-grain) ([§7.3](procedure/P.md#73-the-procedure) procedure, [§7.16](procedure/P.md#716-the-worked-solution-comes-first-rules-from-the-answer-only-guides) order of work and rules 1–13, [§7.9](procedure/P.md#79-rules-from-the-first-trial-run), [§7.10](procedure/P.md#710-rules-for-the-inputs-the-procedure-takes-on-trust), [§7.11](procedure/P.md#711-rules-for-gates-generators-and-ties), [§7.12](procedure/P.md#712-rules-for-pricing-the-dag-decisions-forcing-with-coupled-givens-and-readings), [§7.13](procedure/P.md#713-edges-are-containment-in-execution), [§7.14](procedure/P.md#714-choosing-the-gates-and-what-a-gate-certifies), [§7.15](procedure/P.md#715-rules-from-the-first-independent-review) rules, [§7.17](procedure/P.md#717-three-conflicts-in-this-section-resolved-2026-11-25) conflict resolutions, [§7.18](procedure/P.md#718-from-a-sampled-family-to-a-hands-on-item-rules-from-note-38) translation into hands-on items); [`procedure/README.md`](procedure/README.md); notes [38](docs/theory/archive/38-hands-on-task-answer.md) (tasks), [39](docs/theory/39-sampling-the-domain.md) (sampling the domain), [43](docs/theory/archive/43-declaring-the-base-answer.md) (the base); decisions of 2026-11-25 [The DAG is fixed up front from content analysis](docs/decisions.md#2026-11-25-the-dag-is-fixed-up-front-from-content-analysis), [Edges are containment in execution](docs/decisions.md#2026-11-25-edges-are-containment-in-execution), [Only containment edges exist](docs/decisions.md#2026-11-25-only-containment-edges-exist), [One new unit per lesson](docs/decisions.md#2026-11-25-one-new-unit-per-lesson-review-recommendations-decided), [The worked solution comes first](docs/decisions.md#2026-11-25-the-worked-solution-comes-first), [Research, procedures and decisions are binding](docs/decisions.md#2026-11-25-research-procedures-and-decisions-are-binding), [Skills come only from procedure P](docs/decisions.md#2026-11-25-skills-come-only-from-procedure-p-problems-are-hands-on-tasks) | — |
| Sample the domain | [Note 39](docs/theory/39-sampling-the-domain.md) (S1–S6); [note 50](docs/theory/50-sampling-from-historical-papers.md) (H1–H4, historical papers); [P §7.2](procedure/P.md#72-what-is-given-the-domain-as-a-problem-distribution); for grade 4, [`content/grade4/DOMAIN.md`](content/grade4/DOMAIN.md); for Book I, [`content/euclid-book1/DOMAIN.md`](content/euclid-book1/DOMAIN.md) | — |
| Write worked solutions (traces) | [P §7.16](procedure/P.md#716-the-worked-solution-comes-first-rules-from-the-answer-only-guides) rules 1–3, 8–12; [`procedure/README.md`](procedure/README.md) (step format) | — |
| Choose gates, generators, pricing of open choices | Note 15 [§7.11](procedure/P.md#711-rules-for-gates-generators-and-ties), [§7.12](procedure/P.md#712-rules-for-pricing-the-dag-decisions-forcing-with-coupled-givens-and-readings), [§7.13](procedure/P.md#713-edges-are-containment-in-execution), [§7.14](procedure/P.md#714-choosing-the-gates-and-what-a-gate-certifies), [§7.15](procedure/P.md#715-rules-from-the-first-independent-review) (notes [28](docs/theory/archive/28-gates-generators-ties-answer.md), [31](docs/theory/archive/31-scale-delays-decisions-answer.md), [32](docs/theory/archive/32-rigid-realization-answer.md), [34](docs/theory/archive/34-content-blind-pricing-answer.md), [35](docs/theory/archive/35-containment-gate-answer.md), [37](docs/theory/archive/37-certifying-route-sets-answer.md)) | — |
| Build a teaching interface or skill module | **[`docs/vision/interfaces-in-the-project-leads-words.md`](docs/vision/interfaces-in-the-project-leads-words.md) first**; decision 2026-12-01 "Items are playgrounds, not replays of one stored method"; [Note 66](docs/theory/66-tools-as-the-only-write-path.md) (the `interfaces` stage); [note 56 §4](docs/theory/56-correct-by-construction.md#4-interfaces-compiled-from-the-traces) (items are compiled, [`interfaces/src/engine/compile.ts`](interfaces/src/engine/compile.ts)); [P §7.16](procedure/P.md#716-the-worked-solution-comes-first-rules-from-the-answer-only-guides) rules 4–6, 13; brainstorm 08 [§2](docs/brainstorm/08-building-teaching-interfaces.md#2-the-skill-module-contract), [§3](docs/brainstorm/08-building-teaching-interfaces.md#3-how-problems-annotations-and-the-registry-link), [§4](docs/brainstorm/08-building-teaching-interfaces.md#4-automated-gates), [§5](docs/brainstorm/08-building-teaching-interfaces.md#5-independent-review-and-playtest) as amended by its banner (in [§0](docs/brainstorm/08-building-teaching-interfaces.md#0-short-answer)); [brainstorm 07](docs/brainstorm/07-composing-skill-interfaces.md); [note 25](docs/theory/archive/25-interface-composition-answer.md) (adopted in [decision 2026-11-24 “Rules for composed skill tests (theory/25)”](docs/decisions.md#2026-11-24-rules-for-composed-skill-tests-theory25)); [`interfaces/README.md`](interfaces/README.md) | — |
| Turn sampled problems into game tasks | [`docs/vision/interfaces-in-the-project-leads-words.md`](docs/vision/interfaces-in-the-project-leads-words.md); Decision [“Skills come only from procedure P; problems are hands-on tasks”](docs/decisions.md#2026-11-25-skills-come-only-from-procedure-p-problems-are-hands-on-tasks); [P §7.18](procedure/P.md#718-from-a-sampled-family-to-a-hands-on-item-rules-from-note-38) (rules from the [resolution of problem 38](docs/theory/archive/38-hands-on-task-answer.md), which holds the exact tests); [`procedure/README.md`](procedure/README.md#what-every-subject-must-store) step 5 | — |
| Scheduler, memory model, which skills are offered | Notes [01](docs/theory/01-formulation.md), [09](docs/theory/09-status-after-three-rounds.md), [10](docs/theory/10-simulation-results.md), [46](docs/theory/46-the-learning-objective.md) (objective), decision 2026-12-01 "No cap on the lessons a player takes" (every ready skill is offered; skill, lesson and review as in design.md's glossary) and the resolutions of [41](docs/theory/archive/41-learned-unit-value-answer.md) (value), [42](docs/theory/archive/42-pass-rules-answer.md) (pass rules) and [44](docs/theory/archive/44-standard-durations-answer.md) (durations); decision [“The scheduler is derived”](docs/decisions.md#2026-11-24-the-scheduler-is-derived-not-copied-from-math-academy); [`game/src/core/`](game/src/core/) | [48](docs/theory/archive/48-bias-terminal-value-answer.md) governs the singleton. [49](docs/theory/archive/49-planner-certificates-and-quitting-answer.md) gives the high-budget continuation, low-budget maintenance rule, day-log guarantees and class-wide quitting result. 49 is answered ([decision 2026-11-26 “Problem 49 answered”](docs/decisions.md#2026-11-26-problem-49-answered-the-high-budget-planner-row-applies-q2b-selects-note-46-quitting-stays-as-applied)): above the hold budget the planner scores leaves with the certified prefix midpoint, with no discount there (implemented in [`game/src/core/prefix.ts`](game/src/core/prefix.ts)). Below it, when every lesson fits, [note 75](docs/theory/75-planner-objective-below-hold.md) governs: rollouts are scored undiscounted with the basket rule's relative value at the leaf (implemented in [`game/src/core/relative-value.ts`](game/src/core/relative-value.ts); the day log stays on the gain bound until a certified error for that value exists). The discount stays provisional only below B_lesson. Attainment of the maximum bias is open and decides nothing. |
| Economy and pacing | For coins, [`docs/vision/coins-in-the-project-leads-words.md`](docs/vision/coins-in-the-project-leads-words.md) first. Notes [11](docs/theory/archive/11-economy-pacing-ask.md), [12](docs/theory/archive/12-economy-pacing-answer.md), [13](docs/theory/archive/13-performance-currencies-harvest-answer.md), [14](docs/theory/14-economy-status.md); decisions on [income](docs/decisions.md#2026-11-24-income-is-a-capped-harvest-funded-by-study), [completion](docs/decisions.md#2026-11-24-finishing-a-construction-frees-resources-for-the-next), [failed lessons](docs/decisions.md#2026-11-24-failed-lessons-earn-no-harvest-credit); notes [76](docs/theory/76-side-currency-gated-by-learning.md), [82](docs/theory/82-side-currency-incentives.md) and [85](docs/theory/85-coin-parameters-from-the-balance-objective.md) for the second currency (note 85's Rules S, B, M and k*, [decision 2026-11-26 “Coin levels per building, priced on the reference path, and puzzle bonuses summed”](docs/decisions.md#2026-11-26-coin-levels-per-building-priced-on-the-reference-path-and-puzzle-bonuses-summed)) | [Note 14](docs/theory/14-economy-status.md#still-open)'s ungameable-pacing question (unposed until a playtest). [Note 88 §4](docs/theory/88-puzzle-budget-and-monument-sizes.md#4-the-project-leads-three-rules-2026-11-27-0020) computes the puzzle budget and k from the project lead's 2026-11-27 rules ([decision 2026-11-27 “Coin budget and level factor from the completion, leave-one-out and balance rules”](docs/decisions.md#2026-11-27-coin-budget-and-level-factor-from-the-completion-leave-one-out-and-balance-rules); δ₊ = 7 days sourced from him); twelve levels per building are content and their spacing d is computed ([§4b](docs/theory/88-puzzle-budget-and-monument-sizes.md#4b-a-fixed-number-of-levels-2026-11-27-0033)); monuments hold one puzzle each and cost the reference's base coins over the return after their opening, more than a level and at most one session's earnings for players whose puzzle bonus makes up their level lag (non-puzzlers need about 1.3 sessions; [§4c](docs/theory/88-puzzle-budget-and-monument-sizes.md#4c-one-puzzle-per-monument-2026-11-27-0042) Rule M″, the project lead 01:09); open: the tail's length if content makes the rules infeasible ([§4a](docs/theory/88-puzzle-budget-and-monument-sizes.md#4a-the-project-leads-answer-2026-11-27-0031)); never typed as stand-ins. Every other coin value is computed from the reference path, which [note 90](docs/theory/90-reference-path-member.md) Rule R defines and the stage `game/reference-path` ([`game/pipeline.json`](game/pipeline.json)) writes |
| Puzzles and monuments | [`docs/vision/coins-in-the-project-leads-words.md`](docs/vision/coins-in-the-project-leads-words.md) first; [`docs/vision/interfaces-in-the-project-leads-words.md`](docs/vision/interfaces-in-the-project-leads-words.md) §8 (puzzles use the same components); notes [76](docs/theory/76-side-currency-gated-by-learning.md), [95](docs/theory/95-puzzle-set-objective.md), [116](docs/theory/116-puzzle-procedure-stress-test.md) | — |
| What the player sees, any player-facing text | [`docs/vision/gameplay-in-the-project-leads-words.md`](docs/vision/gameplay-in-the-project-leads-words.md), [`docs/vision/writing-style-references.md`](docs/vision/writing-style-references.md), [brainstorm 09](docs/brainstorm/09-the-screen.md), [`docs/principles.md`](docs/principles.md) | — |
| Game prototype code | [`game/README.md`](game/README.md) (its "choices made here" are labelled stopgaps, not derivations) plus the rows above | — |
| Write a research ask (an open problem for the researchers) | Rules 9 and 11 above; decisions [“Research asks are about procedure only”](docs/decisions.md#2026-11-24-research-asks-are-about-procedure-only) and [“Research questions go straight into the docs”](docs/decisions.md#2026-11-24-research-questions-go-straight-into-the-docs) | — |
| Change the workflow | [“Process has to earn its place”](#process-has-to-earn-its-place-read-first) and its decision | — |
| Read someone else's work (when asked) | The rows above for that work; [brainstorm 08 §5](docs/brainstorm/08-building-teaching-interfaces.md#5-independent-review-and-playtest) (reviewer brief) | — |

The full map of theory notes, with each one's status and what it governs,
is [`docs/theory/README.md`](docs/theory/README.md).

## How to settle an open question

1. Read the question's rows in [`docs/questions.md`](docs/questions.md), its
   current answer and every researched answer under "Research behind each
   question", and the notes they cite, before deriving anything. A
   construction that exists is applied or replaced with a reason, never
   missed (note 13's exponential prices were, on 12-01).
   Then search the governing documents (`docs/decisions.md`, P §7,
   the theory index). Many "open" questions are already answered in a
   later section or a resolution note.
2. If the texts conflict, settle it from the results themselves, not by
   recency, and record it where the conflict lives (as P §7.17 did),
   editing the earlier text to point at the resolution.
3. If nothing settles it, research it: create a theory note with
   `python3 procedure/note.py new <slug> --title ... --section ... --governs ...`
   (it takes the next free number and writes the index row), stating the question and working it out
   from the existing results and literature. If a well-defined question
   can clear it up, it goes to the outside researchers (rules 2, 9, 11). Do not settle by your own design what a
   researcher can settle by a well-defined question; if it rests on
   several decisions, open a program index note (note 92 is the pattern).
4. When the result settles a rule, update the note's index row and carry the rule into
   P §7 (`procedure/P.md`), `procedure/`, or `docs/decisions.md` (by hand:
   date, who decided, what, why). Add a check only under the rule at the
   top.

Do not stop to ask the project lead; do not pick a convention because it is
familiar. If the constraints leave a number free, characterize the knobs
and propose candidate constraints to him (top of this file); don't pick a
value.

## Order of work for a subject

From P §7.16. A run that skips or reorders these is not following P.
Each subject's `procedure/pipeline.json` declares these steps as stages,
and `python3 procedure/pipeline.py status <subject>` walks them (rule 13).

1. **Sample** the domain (note 39) into `content/<subject>/procedure/domain/`.
2. **Trace** every bank problem as a stored worked solution, step-checked.
   Read them yourself: would a careful teacher accept this?
3. **Split** and **anchor**: units are labels on trace steps.
4. **Translate** each family into hands-on items (P §7.18): publish
   the instrument conventions, choose one mode and template per step type
   by evidence, lay out the givens, pose a small pool of instances per
   family and compute its properties (P §7.18 rule 12 as amended), select
   the build jointly; record it in `procedure/translation.json`.
5. **Interfaces**, compiled from the traces and the translation
   (`interfaces/src/engine/compile.ts`, note 56 §4), never written by hand.
6. **Gates**, including P, G10 solvability and G11 presentation
   (`npm run gates` in `interfaces/`).
7. **DAG** by containment, built only by builders that take their
   units from `construct.split` and call `procedure/guard.py` first.

`python3 procedure/check.py content/<subject>` must pass before step 4,
and `python3 procedure/check.py content/<subject> --stage translate`
before step 5 (the pipeline's `check` and `check-translate` stages).
Both run in seconds.

## Status of the work

`python3 procedure/pipeline.py status` lists every pipeline's stages; git
log says what ran last. No status file is kept.

## What stays and why

Each piece of process that survived decision 2026-12-01, with the failure
it prevents. Anything not listed here has no standing; remove it if found.

- **`procedure/check.py`** (seconds): refuses a DAG built on traces whose
  steps don't run, or units that don't partition the traces. That failure
  would ship wrong lessons, and it has happened (a hand-written unit list
  was "certified" before procedure P; decision 2026-11-25).
- **`procedure/guard.py`**: the DAG builder runs check.py first. Same
  reason, one line.
- **The Python tests and the `game/` and `interfaces/` Vitest suites**:
  run by whoever changes the code they cover, before pushing. Not a gate.
  They catch regressions in code other threads rely on, at the cost of
  seconds to a minute or two.
- **`procedure/note.py`**: allocates theory-note numbers, because
  concurrent threads picking numbers by hand collided.
- **`procedure/pipeline.py`**: runs a stage's commands in order. A
  Makefile, nothing more.
- **Rule 11's three lines for research asks**: notes 48 and 49 got
  useless answers to questions asked before the quantities were worked
  out.
- **`game/tools/literals.py`** (the game's `literals` stage): refuses
  numbers typed into core modules instead of computed, which the project lead asked
  for ("Those should be calculated, not hard coded", 11-26).
- **`procedure/answers.py`** (the pre-commit hook, under a second):
  refuses removing an answer to a standing question without naming its
  replacement in `docs/questions.md`. The failure happened: on 2026-12-01
  the storehouse cap (note 11 Q1's answer), DAG pricing, forcing and the
  template-selection rules were removed in one afternoon with no check of
  the questions they answered. Fixing the cause (threads not knowing what
  an answer is for) is the registry itself; the hook is what makes a
  thread look at it at the moment of removal. Trial: removed if its first
  20 refusals catch no real removal (decision 2026-12-01 "Answers to
  standing questions are protected").
- **One live version of each rule**: two live versions of a rule have
  repeatedly sent threads in different directions. Old versions are
  deleted, not bannered ("No outdated information").

## Repo conventions

- Layout: [`README.md`](README.md). Decisions in `docs/decisions.md`;
  theory and research in `docs/theory/` (index in its README); exploration
  in `docs/brainstorm/` (nothing there is decided unless a decision or
  note 15 adopts it); the project lead's own words in `docs/vision/`; subject
  content under `content/<subject>/`; the procedure's checks in
  `procedure/`; interfaces in `interfaces/`; the game in `game/`.
- When a new rule supersedes old text, rewrite or delete the old text in
  the same commit. Never leave two live versions, and never keep the old
  one as a record.
- Record decisions by hand at the end of `docs/decisions.md`: date, who
  decided, what, why, and what it supersedes.
- Keep commit subjects short; detail goes in the body.
- `procedure/env-setup.sh` sets `pull.rebase`, removes the withdrawn hooks
  from older clones, and installs the game's and the interfaces' npm
  packages; `node_modules/` is never tracked.
- There is no CI and no push gate. Run the tests for what you changed,
  then `git pull --rebase && git push`.
- The project folder (`/mnt/project-files/`) holds snapshots of documents
  as sent to researchers. The repo is canonical; brief from the repo.
- Other threads work in this repo at the same time: pull before you
  start, pull before you commit, and don't move files someone is editing.
- When briefing a thread, name its governing documents. When a thread
  reports, check its result against them before calling it done.
