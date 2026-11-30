# Theory review 4 of note 106: certifying real parameter boxes (round 2, reader B)

- **Reviewer:** thread "Review note 106 round 2 (reviewer B)", reader B of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 4 as assigned; reader A of this round works in parallel and takes 3.
- **Not read:** reader A's review. It was not on main when I started (`6f65bd19`) or when I wrote this.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `6f65bd19`
  (round 2: §7 and its rule §7.5; §§1–6 bannered), and its draft
  [`docs/ask-drafts/real-box-certificates.json`](../../ask-drafts/real-box-certificates.json).
- **Checked against:**
  - note 15 §7.2 (the domain and D) and §7.18 rules 12 and 14; the resolution of problem 38 §6
    (obligations, "Restriction of Θ", "What the builder records");
  - note 39 S3 and S4; `content/euclid-book1/DOMAIN.md`; decision 2026-11-26 "Book I target weights
    (note 15 §7.9 item 7)";
  - `docs/research-asks.md` A2–A4 and A8 (brief 5), note 105 R1–R3, R5, R7 and R8, `procedure/ask.py`
    at `6f65bd19` and at `8a39309^`;
  - notes 103 (R2, R3) and 107 (R1); CLAUDE.md rules 2, 11, 12, 13 and 14;
  - round 1's reviews 1 and 2 in full, every finding.
- **Method:** [`106-real-box-certificates-review-4-check.py`](106-real-box-certificates-review-4-check.py)
  (run from the repository root; writes nothing) re-runs ask.py's parser on the committed draft with
  the tool as committed and with the tool before note 105's implementation, compares row `rule12`
  with the text it cites, and counts the bank's parameter values.

## Question

Is O3 (a sampled family's Θ is its stored instances, certified by enumeration) allowed under note 15
§7.18 rules 12 and 14, or does it change the target distribution? Does O3 dominate at every point and
context under brief 5's test? Was A1–A4 built by ask.py, and are round 1's findings resolved?

## Verdict

**Fail.** Blocking B1–B5; editorial E1–E4.

## Blocking

**B1. O3 changes the target distribution on the strength of the sampled instances, which rule 14
forbids, and it is not the restriction rule 12 allows.**

- Note 15 §7.2: D is "the problems someone with the skill must be able to solve, with their
  frequencies"; "Source material is used only to estimate D: its exercises ... are samples, and a
  generator can extend them." Note 39 S4 stores each family as "a template ... with its parameters,
  their declared ranges and the constraints a generator must respect". The family's real box is
  therefore part of D, fixed at the *Sample* stage.
- Note 39 S3: "A scope is a decision about which target to serve, made before P runs", and a scope
  is filtered by the publisher's tags. O3 narrows the scope after P has run (after *Trace*), to the
  values the bank happened to store. That is the order S3 forbids.
- Rule 14 / resolution 38 "What the builder records": "a successful translation of sampled
  instances cannot authorize a different target distribution". O3's new law ("uniform over the
  stored instances", §7.5 rule 3) is a different target distribution, and its only warrant is that
  those instances were traced and translated. §7.4 answers that O3 "claims nothing about the box".
  The sentence does not forbid a claim about the old law; it forbids the translated instances
  authorizing a new one, which is what O3 does.
- Rule 12's own restriction is not this. Its text: "If Θ is restricted **to the cases a template
  supports**, Θ′ is a different declared scope: record the lost cases and mass, **condition the
  law**, and recompute rule 4's checks on the retained domain (§6)." Resolution 38 defines that Θ′
  as {θ ∈ Θ | P(θ)}, "the largest individually valid support ... by inclusion". O3's Θ′ is not
  that set: by the sweep (0 failures on 113,394 kept grid draws) P holds almost everywhere, and
  O3 drops those θ anyway. And the law cannot be conditioned: O3's Θ′ has mass 0, and "an empty or
  zero-mass retained support cannot be sampled by that rule". Replacing conditioning by a newly
  declared law is the step the rule-14 sentence refuses.
- The stored instances are not samples of D either. All 154 numeric parameters of the 34 bank
  problems lie on a 0.01 grid (`tools/bank_params.json`; check item 5), while row `scope` says the
  generator draws "each range uniformly". So O3's Θ is the tracer's hand-chosen figures, and the law
  it serves is not even a draw from D.
- The Book I target makes the box material, not a free parameter: decision 2026-11-26 "Book I target
  weights" ("the Book I target is using the text's results and solving new problems; the text's own
  proofs are practice material, not things to reproduce"), restated at the head of DOMAIN.md. A
  family served at one fixed figure is, on every review, the same problem again, which is the
  reproducing the target excludes. And "P any point" (`rectangle_point_squares`) is the item's own
  quantifier: whether its Θ is "mandatory" in resolution 38's sense ("If Θ is mandatory, any omitted
  parameter is a coverage failure") is decided by the domain, not by step 4.
- **For a pass:** O3 is excluded by constraint rows (rule 14's sentence; note 39 S3; rule 12's
  conditioning), not a member of the comparison. If the author holds that a redeclared scope is
  permitted, the term "declared parameter set" then has two readings (the Sample stage's declaration,
  or one step 4 may rewrite), and A4's 2026-11-30 sentence sends that to A2's exit, not to a decision.

**B2. O3's dominance does not hold under brief 5's test.**

- Brief 5 compares "at each point ... A row stated per context is compared context by context unless
  an input row sources its aggregate over contexts". Row `rule12` is stated over "the whole declared
  parameter set Θ", per family and per θ. "Families certified" is the author's aggregate; no row
  sources it.
- Take the point (a value A4 leaves open) where O2's proofs pass for every family. On each family's
  declared box, O2 certifies every θ that Θ keeps; O3 certifies one θ and records the rest as lost.
  O2 is strictly better at every context but the stored θ and equal there. O3 does not dominate O2 at
  that point, so it does not dominate.
- At the points where O2 or O1′ fail a family, O3 is better on that family. So the options are
  unseparated over A4's open values, not separated.
- The count only ties at 29 because O3 sets its own Θ. An option that chooses the argument of the
  objective it is scored by is not comparable on that objective: on the same reading "declare Θ to be
  one trace-checked point" weakly dominates every cell certificate for every subject, so rule 12's
  cells (and grade 4's ten cell-certified sampled families, `translation.json`) could never be
  selected. The note's closing paragraph concedes the one quantity on which O2 wins (the lost mass)
  and sets it aside because "the objective records lost mass but does not rank by it"; rule 12 records
  it *and* requires the law to be conditioned on what remains (B1), which a mass-1 loss cannot meet.

**B3. A1–A4 were not built by the ask.py in force, and the A4 exit is not recorded (R7).**

- Round 2's commit `6f65bd19` sits on `8a39309` ("Implement note 105"), whose ask.py requires A1
  rows of CLAUDE.md's task table, components with values and scopes, and options as settings
  (R1, R5), and quoted objective and constraint rows (R2). Re-run on the committed draft, that ask.py
  refuses A1: "name the rows of CLAUDE.md's table 'Find what governs your task' whose task the
  decision lands in (R1)" (check item 2).
- The draft parses through A3 only with ask.py as it stood before `8a39309`, whose A4 exit wrote no
  `exit` record (check item 3). The committed draft has no `exit` key, so `ask.py next` on it reports
  A5 as the next step, not the A4 exit the note states. R7: the draft is committed "with every step
  it reached and the step that stopped it". So this is R7's residual case: a construction exit whose
  committed draft does not carry it. No draft was removed in `6f65bd19` (one file added), so the
  removal half of R7's residual is clean.
- R1's disposal is exactly where B1's texts would have had to be accounted for: the rows "Sample the
  domain" and "Turn sampled problems into game tasks" link note 39, §7.2 and DOMAIN.md, and each unit
  must be cited or disposed with a reason.
- **For a pass:** rebuild A1–A4 with the current ask.py (rows, components, settings, disposal,
  quotes), so the exit, if any, is the tool's and is saved.

**B4. Row `rule12` cuts its source short at the clause the decision turns on (R2; brief 2).**
Its value ends "a restricted Θ′ is a different declared scope, with its lost cases and mass
recorded". The source continues "If Θ is restricted to the cases a template supports" and "condition
the law, and recompute rule 4's checks on the retained domain" (check item 4). Both omitted clauses
are what exclude O3 (B1). Row `restriction` likewise omits "If Θ is mandatory, any omitted parameter
is a coverage failure" and "A zero-mass omitted point still violates an all-parameters promise", from
the same paragraph it quotes. Under R2 an objective or constraint row quotes its source, and ask.py
now renders the whole paragraph.

**B5. Missing governing texts (brief 2).** None of these has an A2 row or a disposal, and each bears
on whether O3 is admissible: note 15 §7.2 (D and "a generator can extend them"); note 39 S3 and S4;
decision 2026-11-26 "Book I target weights" (the target "solving new problems", not reproducing);
DOMAIN.md's opening statement of that target (row `scope` quotes only the box paragraph). The
constraint search lists "memoriz" and "instance" among its terms but reports no hit that bears;
`docs/decisions.md` line 701 ("something to memorize", in the target-weights entry) is a hit.

## Editorial

- **E1.** §7.5 rule 1 has `families.json` (the *Sample* stage's artefact) take its values from the
  bank (the *Trace* stage's output, which is generated from `families.json` and `bank_params.json`):
  the declaration would be typed from a downstream output, a value the procedure determines written
  by hand (CLAUDE.md rule 12), and the pipeline's order of work reversed. Moot if B1 stands; it
  would need a tool and a stage otherwise.
- **E2.** §7.3's simplest instance is sourced to a review file; its source is the record or the
  family declaration, with the review as the measurement.
- **E3.** O2's row prices its proofs with two reviewers and note 96's detection. Round 1 review 1 F6
  noted that the decision on two readers keeps one for content reviews; the row should state which
  applies, since it sets O2's escape probability (0.24–0.64 versus 0.49–0.80 with one).
- **E4.** The status line declares the opening question paragraph and Inputs not live, which leaves
  §7 with no stated question beyond A1. Say that A1 is the question, or keep the question live.
  Round 1's S1–S4 sit in that non-live text and need no further change.

## Round 1's findings

| Finding | Status at round 2 |
|---|---|
| Review 1 F1, review 2 F1 (A4 not built by ask.py; tie adopted by declaration) | Tie exit gone; tool construction not met (B3), and the separation that replaced the tie does not hold (B2) |
| Review 1 F2–F6, review 2 F2–F4 (O2's rule: obligations, tolerances, representative, e to the selection, proof review) | Superseded with O2's rule; they return if O2 or O12 is taken |
| Review 1 F7, review 2 F5 (§5's ε and "however small the cell") | Resolved: §5's banner gives EPS = 1e-7 and the 1e-11 width as a cost; row `interval_cost` carries it |
| Review 2 F6 (§§1–3 live) | Resolved: §§1–6 bannered |
| S1–S4 of both | In bannered text (E4) |

## What holds

- The committed draft exists, and no draft was removed in round 2.
- O1's evaluation on its measured cost (row `interval_cost`) is the correction review 2 F5 asked for.
- O1′, O2 and O12 lie in [0, 29] families with no evaluation narrower than that, as §7.4 says.
- 34 sampled families have one bank problem each and all 34 supports are outstanding in the record
  (5 refused under rule 7(d), 29 reported by check.py), matching rows `families` and `served`.
- Notes 103 R3 and 107 R1: round 2 made no side fixes, so one commit is in order; the round fails on
  the blocking items above.
