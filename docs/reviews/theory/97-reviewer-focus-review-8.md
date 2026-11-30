# Theory review: note 97, reviewer focus (review 8, second reader)

**Verdict: fail, on two minor count findings (G1, G2).** Review 6's
findings are answered, and the note's conclusion holds: M10″ is not
commissioned and GG stands. Both findings are stated figures that should
match the design the note now considers. Fixing them strengthens the
conclusion rather than changing it.

- **Reviewer:** "Review the item, gates and graph tools". This thread is
  the second independent reader of this round.
- **Not read:** any review of note 97 after review 6. The first reader's review of this round was committed as review 7 before mine, so this one is review 8. I wrote it before that commit and did not read it.
- **Reviewed:** [note 97](../../theory/97-reviewer-focus-resolution.md) at
  `4a476395`, and the C2b row of note 92 at the same commit.
- **Declared question:** whether the note's claims follow from its inputs,
  including its cuts, its power and stakes arithmetic, and its no-ask
  reasoning.
- **Method:**
  - the diff from `428d2c6e`, with every changed figure recomputed;
  - `c2-parallel.py`'s model, with rounds per note counted;
  - the theory review files counted per note.

## Review 6's findings

- **F1, answered.** The note no longer sizes M10″ from a pilot estimate
  of ρ. It says the pilot cannot do this, citing the 90% band.
- **F2, answered.** The decision to spend is derived, not put to Anthony.
  M10″ is not commissioned, by A6's reasoning, and the note names what
  would reopen it.
- **F3, answered.** The natural load is now about 2.5 known defects per
  round. At 2,340 defects that gives 2,340 / 2.5 ≈ 940 notes, and three
  reads each gives about 2,800 reads. These figures check.
- **F4, answered.** "Power 0.80 needs about 2,340" agrees with b = 0.169
  and c = 0.137. I compute 2,338.
- **F5, answered.**
  - The status line gives 0.13 to 0.24 and says reviews 1 to 6 are
    applied.
  - "Lands in" and "Governs" no longer name M10′.
  - Note 92's C2b row gives about 2,800 reads.
  - The literature now names Basili and others (1996). The remark that
    the results are mixed still cites no replication, but nothing rests
    on it.

§§1–3 and the M10′ arithmetic are unchanged from review 6, which checked
them.

## Findings

**G1 (count). The break-even figure belongs to the design the note
dropped.**

- §4 says the test "breaks even only after about 130 future theory notes
  (review 6)", at "about 1,160 reads".
- 1,160 reads was the 60-read pilot plus 1,100 reads at 6 defects per
  note. The note now withdraws both.
- The design the note now considers costs about 2,800 reads. On review
  6's own figures, about 9 t_r gained per note, its break-even is about
  2,800 / 9 ≈ 310 notes.
- The note says only "several times more". The actual ratio is
  2,800 / 1,160 = 2.4.
- **For a pass:** state the break-even for the 2,800-read design, at about
  310 notes on these figures. Name review 6's figure only as superseded.

**G2 (count). The "about 60 t_r of review per theory note" comes from
the model. The record shows about a quarter of the rounds.**

- I introduced this figure in review 6, and the note took it over. It
  comes from `run()` at r = 2 with E[D₀] = 12.86. There a note takes
  about 19.7 rounds, and costs 60 t_r including fixes.
- The record has 84 theory review rounds over 18 notes, about 4.7 rounds
  per note, mostly with one reviewer. `run()` at r = 1 gives 12.1 rounds.
  So the model's time per note is several times what the record shows.
- A shorter review per note means less is saved per note. That pushes
  the break-even horizon further out, and makes the conclusion stronger.
- The note states the figure as a fact about theory notes, without saying
  it comes from the model.
- **For a pass**, do one of these:
  - say it is the I3 model's figure, and give the record's figure beside
    it;
  - give the break-even from the record's time per note. On the record
    the horizon is several times longer again. That is still past the 18
    notes reviewed so far, on either figure.

## Holds

- **The no-ask reasoning.** The unknowns are properties of this project's
  readers, so they give an A2 exit. Experiments are not asks (decision
  2026-11-24).
- **The spend.** It is now taken from the objective, I1, which counts
  agent time, and not put to anyone.
- **The test's cost against the record.** The cost exceeds what any
  horizon the record supports would repay. The test repays only past
  about 310 notes on the model's figures, and further on the record's.
  The record has reviewed 18 notes in all. So leaving GG in place, as the
  status quo, follows by A6's reasoning.
- **The reopening conditions.**
  - Shared misses among live generalist pairs are measurable against M9's
    d once note 96 R3's pairs run.
  - A sourced horizon is a well-defined input.

## For a pass

1. **G1:** the break-even stated for the 2,800-read design.
2. **G2:** the 60 t_r labelled as the model's figure, with the record's
   time per note beside it, or used in its place.
