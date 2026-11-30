# Theory review 3 of note 106: certifying real parameter boxes (round 2, reader A)

- **Reviewer:** thread "Review note 106 round 2 (reviewer A)", reader A of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 3, the next free per-note number on main when I started; reader B works in
  parallel.
- **Not read:** reader B's review. None was on main when I started or when I recorded this.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `6f65bd19`
  (§7, round 2) and its draft `docs/ask-drafts/real-box-certificates.json`; both unchanged on
  main since.
- **Checked against:**
  - note 15 §7.2 (the domain as a target distribution) and §7.18 rules 11, 12 and 14;
  - the resolution of problem 38 §6, "Restriction of Θ" and its two paragraphs;
  - note 39 S4 (the stored domain: each family's declared ranges); `content/euclid-book1/DOMAIN.md`;
  - CLAUDE.md rules 3, 5, 11, 12, 13 and 14;
  - `docs/research-asks.md` A1–A4 and A8 (R8's brief, items 1–5), `procedure/ask.py` at main;
  - note 105 R1, R2, R3, R7 (its residual) and R8; decision 2026-11-30 "Research asks meet note
    105's usability rules (R1-R5, R7, R8)";
  - decisions 2026-11-26 "Book I target weights (note 15 §7.9 item 7)", 2026-11-30 "Book I record
    stage …", 2026-11-29 "A declared range is integers unless marked real …";
  - round 1's reviews 1 and 2, every finding;
  - the precedent of grade 4's sampled-family supports (`content/grade4/procedure/translation.json`).
- **Method:** I re-ran the draft's A1–A4 through `procedure/ask.py` as it stands on main, and
  through the ask.py of `77108be` (before note 105's implementation, `8a39309`). The figures below
  are reproduced by
  [`106-real-box-certificates-review-3-check.py`](106-real-box-certificates-review-3-check.py)
  (same directory; run from the repository root; writes nothing). I ran
  `check.py content/euclid-book1 --stage translate` (29 outstanding supports, as stated) and the
  item compiler on Book I (1 of 158 problems refused, `cop1889_2`'s suppose step, as stated).

## Verdict

**Fail.** Blocking B1–B4; editorial E1–E4.

## Blocking

**B1. O3 changes the target distribution by declaring the sampled instances to be Θ. The
sources exclude it; they do not make it dominant.**

The comparison turns on what "the declared parameter set Θ" is and what a restriction may do. A4
derives from the draft's paraphrase of rule 12, not from the sources' words (research-asks.md
A4: "The derivation reads the words of the input rows … quote what each constraint row that uses
the term says it is"). The words are these:

- Note 15 §7.18 rule 12 opens with "**Sampled seeds prove nothing about Θ.**" and allows one
  restriction: "If Θ is restricted **to the cases a template supports**, Θ′ is a different
  declared scope: record the lost cases and mass, **condition the law**, and recompute rule 4's
  checks on the retained domain." The draft's `rule12` row drops the first sentence, the
  qualifier and "condition the law".
- The resolution of problem 38 §6 defines that restriction: "Take Θ′={θ∈Θ | P(θ)}. This is the
  largest individually valid support for that template by inclusion." The law that goes with it
  is the conditioned one, "D′(A)=D(A∩Θ′)/D(Θ′) when the denominator is positive", and "An empty
  or zero-mass retained support cannot be sampled by that rule."
- Note 15 §7.18 rule 14: "A translation of sampled instances never authorizes a different target
  distribution."
- Note 15 §7.2, which CLAUDE.md rule 5 restates: D is "the problems someone with the skill must be
  able to solve, with their frequencies"; "Source material is used only to estimate D: its
  exercises … are samples, and a generator can extend them." Mastery is "solving draws from D".
  Note 39 S4 stores D as each family "with its parameters, their declared ranges and the
  constraints a generator must respect", and DOMAIN.md derives Book I's boxes from the items'
  wording ("points the item calls 'any' or 'given' are placed … with a range reaching one
  figure-width beyond every side").

Against that text, O3 is not a restriction rule 12 permits:
1. Its Θ′ is not {θ | P(θ)}. It drops every θ of the box where the template works (the sweep's
   113,394 kept grid draws are evidence that P holds widely), and keeps one θ that the trace
   writer typed (`tools/bank_params.json`: round values such as AB 0.3, AC 0.5, turn 20°). The
   retained set is chosen by sampling, which is what "Sampled seeds prove nothing about Θ"
   excludes as a basis.
2. Its law is not the conditioned one. Θ′ has mass 0 under D, so conditioning is undefined and
   "cannot be sampled by that rule". §7.4 says O3 "meets row `restriction`, because nothing
   samples the old law conditioned on Θ′. The new law is uniform over the stored instances."
   That new law is obtained by no rule: it is a different target distribution, fixed by the
   bank's sampled instances, which rule 14 forbids. Rule 4 of §7.5 makes this explicit: D's
   within-family law becomes whatever number of instances the bank stores ("How many instances
   the bank stores per family is its own decision").
3. It edits `domain/families.json`, the Sample stage's statement of D (note 39 S4), from the
   translate stage, to make the translate check pass. CLAUDE.md rule 12 says a failure "is fixed
   in the inputs", but an input is fixed by its own governing procedure; the family's declared
   ranges come from the item's wording (DOMAIN.md, S4), not from what the translate stage can certify.

So O3 is excluded by constraint rows the draft itself has (`restriction`, `no_new_law_from_samples`)
once they are read whole. The note's own reading also shows why that reading cannot be the
sources': if "declared Θ" is whatever the translate stage declares, rule 12's "certify the whole
declared parameter set" is met for every family by declaring any certified point, and the rule
says nothing. At the very least the term has two readings that give different verdicts, which
under note 105 R3 is A2's exit, not the "separated" exit.

The project's own precedent agrees with the sources. Grade 4's sampled families are certified
over their whole declared range, not over their bank problems: `add_missing` enumerates
8,100,000 instances against 1 bank problem, `angle_missing` 78,960 against 1, and 97 of the 98
grade-4 families with bank problems enumerate more θ than the bank stores. The anchor precedent
the note cites (`anchor_precedent`) is about anchors, whose Θ is their instance by construction;
it is not about sampled families. The draft has no row for the grade 4 precedent.

*For a pass:* quote rule 12, §6's restriction paragraphs, rule 14 and note 15 §7.2 whole (R2), and
evaluate O3 against them. On their text O3 is excluded, and A4 is left with O0, O1, O1′, O2 and O12.

**B2. Under brief 5's test, O3 does not dominate at every point and context.**

Brief 5 compares options context by context (here, family by family) at each point A4 leaves
open, on the objective row as it is stated. The objective row is "certify the whole declared
parameter set Θ". Read with Θ the domain's declaration (B1), O3 certifies 0 of the 29 declared
boxes at every point: on that row it equals O0. At every point where one of O2's or O1′'s family
certificates succeeds, which A4 does not exclude, that option is strictly better at that family's
context and no worse elsewhere. So O3 is dominated at those points, not dominant. The "weakly
dominates every other option … in every state" holds only under the reading in which the
option chooses the set the objective measures, and §7.4 reaches it by stating that the objective
"puts no price on a restriction beyond recording it" and that "no constraint makes the box
mandatory". The second claim is answered by B1: the box is D's declaration, and a restriction is
allowed only to {θ | P(θ)} with the conditioned law. With O3 excluded, A4's remaining comparisons
among O1′, O2 and O12 are unseparated (their values are "between 0 and 29", not evaluated), which
§7.4 itself shows. Whether that is one unseparated comparison or more decides between A5 and A5's
exit (note 105 R4); the note has to work that out, not decide.

**B3. A1–A4 were not built by ask.py as it stands; under it the draft is refused at A1.**

Note 105's implementation (`8a39309`, 20:05) is the parent of round 2's commit (`6f65bd19`,
20:08), and decision 2026-11-30 "Research asks meet note 105's usability rules (R1-R5, R7, R8)"
puts R1, R2 and R5 in force for the construction. Re-running the stored steps through ask.py on
main:
- A1 is refused: "name the rows of CLAUDE.md's table 'Find what governs your task' whose task the
  decision lands in (R1)". It has no `rows` and no `components` (R5).
- A2 has no `disposal` of the rows' units (R1). Eight rows need a quote and have none (`rule12`,
  `obligations`, `restriction`, `no_new_law_from_samples`, `computed`, `detection`, `real_ranges`,
  and the model row `scope`, which is sourced to DOMAIN.md, not code). Two summary rows are
  sourced to data or a review, not to the code that computes them (`families` to
  `translation.json`, `interval_cost` to review 2's Markdown).
- The draft parses through A4's exit only under the ask.py of `77108be`, which note 105 replaced.

This is not a form point. R2's quotes are what B1 turns on: a quoted `rule12` row carries "Sampled
seeds prove nothing about Θ" and "condition the law", and R1's disposal of the rows "Sample the
domain" and "Turn sampled problems into game tasks" would have put note 15 §7.2, note 39 S4 and
rule 14's sentence in front of A4. Note 105 R7's residual: "A note that runs the steps by hand
and never uses `ask.py`" fails; a draft built under a superseded parser is the same defect in
substance, since the construction that governs on the day did not produce it (CLAUDE.md rule 3).

*For a pass:* set A1–A4 again with ask.py on main (rows, components with scope, quotes,
disposal), and let the exit it reaches be the one the note states.

**B4. The constraint search reports no hit where there is one that bears.**

§7.2 says the terms "memoriz", "fresh", "instance" and "variet" were searched in
`docs/decisions.md` and `docs/principles.md`, and that "No hit makes the continuous box mandatory,
and none prices the variety of a family's figures. The hits on 'variety' (principles §10) concern
the world's visuals." The search on "memoriz" hits decision 2026-11-26 "Book I target weights
(note 15 §7.9 item 7)", decided by Anthony: "the Book I target is using the text's results and
solving new problems; the text's own proofs are practice material, not things to reproduce", and
its reasoning, "not something to memorize". That is the source of the very D that O3 replaces,
and it bears on whether serving one fixed figure per family forever keeps that target. A2 requires
every hit to be entered as a constraint row with its source (research-asks.md A2), and R8 brief 2
fails a governing text that bears and is neither a row nor disposed. Whether it decides by itself
is for A4 to derive from its words; that it is absent, and reported as absent, is the finding.

## Editorial

**E1. §5's banner overstates review 2 F5.** It says the replay "decides every comparison at a cell
width of about 1e-11". Review 2 F5 measured every comparison decided at 10⁻¹¹ "except one `min`
tie at line 287 that also occurs at a zero-width point". Say so, or say "every comparison that a
zero-width point decides".

**E2. O3's "28 of 29 now" rests on a `covers` list narrower than rule 12's per-instance
obligations.** §7.5 rule 2's `covers` is the trace stage, the types stage and the item compiler's
replay. Rule 12 asks for a bidirectional replay correspondence (round 1 review 1 F2, review 2 F2):
every admitted route a stored method. Grade 4's supports say where that is checked ("route
conformance is gates G10 and G16 (P step 6)"). O3's value "now" should state whether Book I's
G10/G16 have run on the 28. This shifts every option equally, so it does not change the
comparison, but the "now" is not shown.

**E3. The `served` row describes the current build, not a rule.** "No item is ever built at a θ the
bank does not store" is what `compile_items.ts` does today. It is a fine operating-point row, but
A4 uses it as if it bounded what rule 12 must certify; grade 4 serves only bank problems too and
certifies its whole declared range (B1).

**E4. Round 1's findings, checked.** Review 1 F1 / review 2 F1 (A4 by ask.py): addressed in intent,
not in fact (B3). F2 (bidirectional obligations): carried by E2 under O3. F3 (exact proofs against
float code) and F4 (the one cell's representative): moot under O3, live again once O3 is excluded.
F5 (proved e reaching the selection): O3 would resolve it, since e is computed on Θ. Review 1 F6:
moot under O3. F7 / review 2 F5: §5 bannered with the corrections (E1). Review 2 F6 (§§1–3 live):
fixed, every section bannered. S1–S4 of both: in bannered text, acceptable.

## R7's residual

The draft is committed with the note, and no draft was removed. But the committed draft carries no
`exit` record (ask.py on main writes one at every exit), and it does not parse at A1 under ask.py
on main (B3). So the exit the note states was not taken by the construction that governs; that is
R7's first residual case in substance, and it is folded into B3.

## What holds

- The counts: 29 outstanding supports at `check.py --stage translate`; 5 refused families; 124
  anchors enumerated; 1 of 158 Book I problems refused by the item compiler (the suppose step).
- O1's evaluation as cost, from review 2 F5's measurement, and O1′'s and O2's values left as
  "between 0 and 29".
- Every superseded section carries a banner pointing at §7.
