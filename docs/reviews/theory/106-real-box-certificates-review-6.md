# Theory review 6 of note 106: certifying real parameter boxes (round 3, reader B)

- **Reviewer:** thread "Review note 106 round 3 (reviewer B)", reader B of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 6 as assigned; reader A of this round works in parallel.
- **Not read:** reader A's review of round 3. None was on main when I started or when I recorded this.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) at `b25ca42e` (§8,
  round 3, and its rule §8.5; §§1–7 bannered) and its draft
  [`docs/ask-drafts/real-box-certificates-3.json`](../../ask-drafts/real-box-certificates-3.json),
  with its exit record.
- **Checked against:**
  - `docs/research-asks.md` A1–A4 and A8 (the reader's brief, items 2 and 5), `procedure/ask.py` on
    main; note 105 R1–R5, R7, R8 (brief 5's test); notes 103 (R2, R3), 107 and 96;
  - note 15 §7.2 and §7.18 rules 12 and 14; the resolution of problem 38 §6 (obligations,
    "Restriction of Θ") and "What the builder records"; note 39 S3/S4; `content/euclid-book1/DOMAIN.md`;
    decision 2026-11-26 "Book I target weights (note 15 §7.9 item 7)";
  - CLAUDE.md rules 1, 5, 12 and 14;
  - decisions 2026-11-30 "Two independent reviewers …", 2026-11-26 "Grade 4 certificates: what the
    checks implement", 2026-11-29 "A declared range is integers unless marked real …", 2026-11-30
    "Book I record stage …"; `content/grade4/proofs/README.md`, `content/grade4/procedure/tools/certify.py`;
    `procedure/README.md` "What every subject must store";
  - reviews 3 (`5efc65c`) and 4 (`909c378`) in full, every finding, and round 1's reviews 1 and 2.
- **Method:** [`106-real-box-certificates-review-6-check.py`](106-real-box-certificates-review-6-check.py)
  (run from the repository root; writes nothing) re-runs the draft's A1–A4 through ask.py on main with
  save and stage replaced in memory, and reproduces every count below. I also ran
  `ask.py next real-box-certificates-3` and `check.py content/euclid-book1 --stage translate`
  (29 families named as outstanding, as row `families` says).

## Verdict

**Fail.** Blocking B1–B3; editorial E1–E5.

The construction itself now holds: ask.py on main accepts A1, A2 and A3 as committed and takes A4's
"separated" exit, writing exactly the committed steps and exit record; `next` reports that exit.
Every quote lies in its source (ask.py's `enclosing`), the 27 units are all disposed (7 cited, 20
"does not bear"), `families.json` is unchanged in `b25ca42e`, and O3 is an excluded value with a
source. Among the five options listed, O12 does weakly dominate under brief 5, strictly at the
points where only one of s₁, s₂ holds. The findings are about the option set and the rule's
written-proof half, which no listed option tests.

## Blocking

**B1. An option is missing, and row `computed`'s own item limits O12's written proof more than
§8.5 says (brief 5, "no option is missing"; CLAUDE.md rule 12).**

- Row `computed` quotes "Construct, don't check"; what ask.py renders is the whole of CLAUDE.md rule
  12, which says a check stays only as "a reproduction of a construction, an independent oracle (a
  family's ✓), or judgment and proof that no function can decide" (check item 4). The derivation
  uses the row only to order O12's two parts. It does not apply the row's limit: a written proof is
  admissible only for what *no function can decide*, not for "what the replay leaves undecided"
  (§8.5 rule 1).
- The two sets differ on the simplest instance itself. §5 measured, on that family, 18 comparisons
  of angles "equal by the figure's symmetry" and 4 of equal lengths (check item 5). §8.5 rule 2
  decides symbolically only relations "a point on a line it was constructed on, an equality the
  construction makes". Relations that hold by symmetry are not made by a construction step, so
  O1′'s replay leaves them, and O12 sends them to a hand proof. A function does decide them: each
  is an identity in the parameters, decidable by exact algebra over the reals (an identity of
  polynomials in the coordinates, with the rotation as a point on the unit circle; in general the
  first-order theory of the reals is decidable, Tarski 1951). The derivation's own premise, "No
  input row bounds the build's compute", which it uses to value O1 as certified at width 1e-11,
  applies to such a decision procedure in the same way.
- So the value "symbolic and interval cells, exact algebraic decision of what they leave, written
  proof only for what no function decides" is missing from A1's component. At every point it is at
  least O12 (it keeps O12's methods and adds one before the proof), and strictly better at a point
  where the replay leaves such an identity and its hand proof fails review. O12 is therefore not
  "at least every option", and on row `computed`'s text O12 as stated is excluded for those
  obligations, not merely dominated. The same text excludes O2 (a hand proof of the obligations O1′
  decides by function), which round 2's derivation said and round 3 dropped.
- *For a pass:* read row `computed` whole, add the missing value (or show from a source that no
  function decides what O1′ leaves), and evaluate again. The likely result keeps O12's first build
  step and narrows its written proof to what no function decides; the rule should say that.

**B2. §8.5 rule 1's "read by two reviewers" has no source, and the decision the note prices it by
says one (review 4 E3, unresolved; CLAUDE.md rule 1).**

- Decision 2026-11-30 "Two independent reviewers …" gives two readers to "each round of review of a
  theory note" and says "Content reviews keep one reviewer until content's detection is narrowed".
  A family's cell proof is a content artefact: grade 4 keeps its proofs in `content/grade4/proofs/`,
  and the record points each cell at its proof file. Row `detection` quotes the decision's *Why*
  paragraph, so the rendered row carries theory's detection (0.199 to 0.507) and not the *What*
  sentence on content (check item 3).
- So s₂(f) ("passes its two reviewers") and rule 1 set a review count the governing decision does
  not give, and price O2 by theory's detection where the decision says content's is not narrowed.
  Review 4 E3 asked the row to state which applies; §8.4 now prints both rates and rule 1 picks two
  without a source.
- This does not change O12's dominance among the listed options (O2 and O12's proof half are
  checked alike), but it lands an unsourced procedure rule. *For a pass:* quote the decision's
  *What* sentence, state which count applies to a certificate proof and from what source, or
  record that as a pending input.

**B3. Row `grade4_precedent` misstates its own source, and the decision on how grade 4 checks a
written certificate is neither a row nor reported as a hit (brief 2).**

- The row says grade 4's sampled families are certified "by enumeration (certify.py), not over
  their bank problems". `certify.py` line 21 says families too large to enumerate "are certified by
  the symbolic proofs in content/grade4/proofs/ instead", and grade 4's record holds 10 families
  with `method: "cells"`, each cell pointing at a proof file (`proofs/add_multi.md` and nine more),
  beside 176 enumerated (check item 2).
- Those 10 are the project's only precedent for the form O2 and O12's proof half take: cells over a
  declared range, each discharged by a written proof. Decision 2026-11-26 "Grade 4 certificates:
  what the checks implement" says how such a proof is checked: `prove.py` "checks the step types
  the proof names, per-cell constancy, bounds …, attained least values with a witness, and the
  proof's Θ′" ("a replay refutes, never sets, a value"), and decision 2026-11-30 "Grade 4's rank
  stage …" records a review refuting a proved value. The search terms "certif" and "proof" hit both
  entries; the note reports only `target`, `real_ranges` and `detection` as hits that bear.
- This bears on what "a checked mathematical proof" (row `obligations`) is in this project, which
  is what s₂ and rule 1 turn on (B2), and on what the record's proof file for a cell must be. *For
  a pass:* correct the row from its source and enter the grade 4 decision as a row, or dispose of
  it with a reason.

## Editorial

- **E1.** The disposal of `procedure/README.md#what-every-subject-must-store` ("lists the stored
  artefacts") is inaccurate: the unit fixes the record's cell format, `{id, box, representative,
  proof}` with `upper_open` for real axes, and `check.py` refuses a cell with no proof file. That is
  where O12 lands. It is a constraint on rule 2, which should say what the proof file of a cell
  decided by the replay is (the replay's own output, generated, not typed: CLAUDE.md rule 12).
- **E2.** The options are valued under two compute assumptions. O1 is "certified if run to that
  width" because "no input row bounds the build's compute", while s₁ is "within the build". The
  claim O1′ ≥ O1 holds only under one assumption for both. State one.
- **E3.** The draft and §8.4 differ on O2's escape rate: the draft gives one reader's (0.493 to
  0.801), §8.4 adds two readers' (0.24 to 0.64) and one's. The note says the draft governs. Align
  them once B2 settles the count.
- **E4.** Two values are absent without comment: "interval cells where they decide, written proof
  elsewhere" (dominated by O12, so harmless, but brief 5 asks that no option be missing), and
  round 1's similarity reduction, which is still in the note's title. Say that the reduction is a
  choice of cells inside O1/O1′ (row `code` says the axis-aligned frame makes m depend on rotation,
  so it needs that change first), or retitle.
- **E5.** s₂ is "passes its reviewers", not "is correct". Say that a passed but wrong proof scores
  as uncertified (as O1′'s outstanding), so it ties rather than reverses the comparison, and that
  no input row prices cost (build effort, review time), so cost is not a coordinate. Both are true
  and both keep the dominance; the derivation should say them, since row `detection` is entered as
  a constraint and constrains nothing as written.

## Reviews 3 and 4, every finding

| Finding | Status at round 3 |
|---|---|
| R3 B1, R4 B1 (O3 changes the target law) | Resolved: O3 is an excluded value of the component, sourced to note 15 §7.18; rows `no_new_law`, `scope_first`, `stored_domain`, `conditioning` quote the texts |
| R3 B2, R4 B2 (O3 does not dominate under brief 5) | Resolved with O3's exclusion; the remaining comparison is family by family at each point |
| R3 B3, R4 B3 (not built by ask.py on main; no exit record) | Resolved: ask.py on main parses A1–A3 and writes the committed exit (check item 1) |
| R3 B4, R4 B5 (target weights decision, §7.2, note 39 S3/S4 missing) | Resolved: rows `target`, `book1_weights`, `domain_D`, `scope_first`, `stored_domain` |
| R4 B4 (row `rule12` cut short) | Resolved: the rendered row is rule 12's whole item |
| R3 E1 (§5 banner) | Resolved: the banner names the `min` tie |
| R3 E2 (covers vs G10/G16) | Moot with O3; rule 1 now names obligations 1–4 |
| R3 E3 (`served` row) | Resolved: the row is gone |
| R3 E4, round 1 F3/F4 (proofs against float code; representative) | F3 resolved in O2's row (the proof covers row `code`); F4 is left to the proof format (§8.6) |
| R4 E1 (families.json from the bank) | Moot with O3; rule 4 keeps the boxes |
| R4 E2 (simplest sourced to a review) | Resolved: sourced to `families.json` |
| R4 E3 (one or two readers) | Not resolved: B2 |
| R4 E4 (no stated question) | Resolved: the status line says the question is §8.1's A1 |
| Round 1 F2, F5 (bidirectional correspondence; e to the selection) | Resolved in rule 1 (obligations 1–4) and rule 2's third item |

## What holds

- ask.py on main: A1–A3 parse, A4 takes the "separated" exit, the written steps and exit equal the
  committed ones; `next` reports the exit.
- All quotes lie in their sources; 27 units, 7 cited and 20 disposed; the search terms include
  "memoriz" and the target decision is a row.
- 29 kept families outstanding at `check.py --stage translate`; `families.json` unchanged in round 3.
- Among O0, O1, O1′, O2 and O12, O12 weakly dominates at every point and family, strictly where only
  one of s₁, s₂ holds; no row sources an aggregate over families. O0 is dominated.
- Notes 103 R3 and 107: round 3 is one commit with the draft, the note and the index row.
