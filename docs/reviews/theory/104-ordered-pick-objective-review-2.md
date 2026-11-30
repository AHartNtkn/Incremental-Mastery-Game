# Theory review 2 of note 104: what ranks the readings of an ordered pick (round 1, reader B)

- **Reviewer:** thread "Review note 104 round 1 (reviewer B)", reader B of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading (note 97). Numbered 2: reviews are numbered per note, and in rounds read
  by two readers reader A has taken the first number and reader B the second (note 100 reviews 11
  to 16), so reader A of this round, working in parallel, takes 1.
- **Not read:** reader A's review of this round. None was on main when I started or when I recorded
  this (`origin/main` at `df70db8d`).
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at `df70db8d`,
  with that commit's change to [note 100](../../theory/100-binding-counts-grade4-resolution.md)
  (parked on note 104) and to the theory index.
- **Checked against:**
  - `docs/research-asks.md` A1 to A4 (the three exits of A4, A2's exit) and `procedure/ask.py`;
  - note 15 §7.18 rules 6, 7, 8 and 11, with rule 11 as amended by note 78 (adopted 2026-11-26);
  - note 78 §7.2 and rule 4; note 99 (status); note 102's research note §§9.2, 9.3, 10;
  - note 69 §4 rules 1 to 5;
  - decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction";
  - CLAUDE.md rules 2, 11 and 12, "How to settle an open question", and the repo convention
    "Never leave two live versions";
  - note 80 review 3 II1 (an A4 exit keeps the tool's draft);
  - `content/grade4/procedure/translation.json`, `tools/record.py`, `tools/bindings.py`.
- **Method.**
  - I reran every figure note 104 states: `100-measurements/pick_orders.py` and `fallback_s.py`
    (5,329 steps, 147 repeats in 4 types, 1,142 + 435 undecodable under (S), 119 families and
    142.833 of 154 weight, 1.917 already refused); `104-measurements/readings_eval.py` with and
    without the declared symmetries (least e 0.5 under all eight; 14, 7, 0, 0, 1, 1, 27, 35 types
    with another selected e than (H⁻); 35 types at 0.5, 29 without a `*` port);
    `104-measurements/theta_repeats.py 3000` (301,698 instances, 7,531,996 steps, the same
    `fixed_max` and four types); review 16's check ((H₃)/(H⁻) 8 types, 141 contexts). All
    reproduce. 176 `ports` types, 45 with a `*` port, reproduce from `translation.json`.
  - I measured three more things with
    [`104-ordered-pick-objective-review-2-check.py`](104-ordered-pick-objective-review-2-check.py)
    (same directory; run as `readings_eval.py` is run):
    1. bank steps that repeat two different carriers at single-input ports, and the lengths of the
       `*` lists the bank uses against n_s;
    2. rule 8's e under a reading inside (H₂), one carrier at most at two single-input ports and
       every other carrier once (call it (H₂¹));
    3. whether the feasible templates and the templates with e ≥ 0.5 are the same under all eight
       readings, and whether a narrower reading ever gives a higher e.
  - I read `translation.json`'s `min_evidence` (rule 8's e) against its `ranking_evidence` (rule 11's
    e, note 78 rule 4), and `record.py`'s `_rows` and joint selection.

## Question

Does the note follow the research-asks construction exactly and apply its exits correctly; do its
claims and figures hold; and is note 100's parked state consistent with the governing documents?
The note claims:
- A4's first exit: neither sourced objective ranks the ordered readings at the operating point
  (fidelity ties; evidence ties at the build at least e 0.5 and has no maximum per type), so no ask;
- restarted at A1, the objective has no source, which is A2's exit, so the question is research;
- (S) stays the status quo, its cost reported; note 100's (H⁻) declaration is withdrawn and its
  set-against-ordered measurement stands as evidence.

## Verdict

Not accepted (F1 to F5 on the question; S1 to S3 minor).

## Findings on the question

**F1. The evidence tie is measured under rule 8's declared law, but rule 11 ranks builds by a
different e, and how that e counts binding alternatives is open (note 99). So "rule 11 ties" is not
shown, and the construction stops at A2 on an open input, not at A4.**

- The note's `evidence` row: "Rule 8: e_h = 1 − s_h − g_h … Rule 11 ranks builds by their least e."
  §4 measures the build's least e with `translate.evidence`, rule 8's declared law, and concludes
  "So rule 11 ties across every ordered option."
- Rule 11, as amended by note 78 (in note 15 §7.18 under rule 11, item (ii)): "'largest minimum of
  e_h' counts g under the blind law uniform over the template's responses in the type's recorded
  result set R_T, where |R_T| ≥ 2, and under rule 8's declared law where |R_T| = 1." Grade 4's record
  implements this: `record.py` `_rows`, '"e" ranks (note 78 rule 4 …); "e_declared" is rule 8's,
  which decides feasibility'. The two differ on the record now: 17 types have `ranking_evidence`
  ≠ `min_evidence`, and the build's least ranking e is **0.0** (`card.largest_left`,
  `card.smallest_left`, both `*` types, rule 8's e 0.5), not 0.5.
- How the ranking law counts binding alternatives is the subject of
  [note 99](../../theory/99-ranking-one-result-many-bindings-resolution.md) ("note 78 §7.2 at
  contexts with more than one legal binding; grade 4's rank stage and record"), status "open", and
  it waits on the rank stage counting bindings. Note 104's own §4 says nothing restricts binding
  alternatives in the ranking blind law, but does not carry that to rule 11's value.
- So the build's rule 11 value under each reading is not computed and is not computable until
  note 99 settles it. Whether it ties is open in a direction that matters: the two types at
  ranking e 0 have `*` ports, where wider readings add the most binding alternatives.
- research-asks.md A2: "No ask is built on an input that is still open, or on a note still being
  written." The outcome for this round (no ask sent) is the same, but the stated exit, the index
  row ("evidence ties at the build") and the §5 row "Largest evidence: … a tie at the build" rest
  on the wrong law. Fidelity's tie (§4) is unaffected.

**F2. A4's first exit is applied to an option set it does not fit: (S) is an A1 option, and the
note's own fidelity derivation separates it from every ordered reading.**

- A4's first exit: "The objective is infinite, or ties, **for every option** at the operating
  point." §1 lists (S) among the options and as the status quo. §4: rule 7(a) and note 38 §1
  "hold for every ordered reading at every step, and fail for (S)". The verdict then says
  "Neither objective ranks the decision at the operating point", which contradicts that.
- The comparison (S) against ordered is what A4's second exit covers ("The derivation separates the
  options. Decide, and record the derivation as Claude's research note"); `ask.py` takes one
  verdict per draft, so a draft with (S) among its options cannot honestly carry
  `infinite_or_tie`. The note neither splits the decision (set against ordered; which ordered
  reading) nor says which exit takes a mixed result.
- The consequence is live text that disagrees. Note 100 §2 item 4 still says, unstruck, "it is
  decided that way: **the pick is ordered**" and its closing line "Item 4 decides, by the measured
  cost, that the pick is ordered"; note 100's new status line and note 104 §6 call the same result
  "evidence" and say "No decision about ordered is entered". Either the separation is a decision
  (and §6 says what it waits on to take effect, as review 14 F2 asked), or it is not, and the note
  says why A4's second exit does not apply.

**F3. The status quo as stated is not what runs: the record does not refuse or report the families
(S) cannot serve.**

- §1: "Status quo: (S) … So the cost of leaving the decision open is stated, not hidden: 119 families
  and 142.833 of the bank's 154 weight refused". §6: "(S) stays the pick, and the cost in §1 stays
  reported (`refusal-reported`)."
- The `refusal-reported` decision is about the record: check.py reads `refused: {types, families,
  lost_mass}` in `translation.json` and prints refused families "as outstanding obligations after
  the pass, never as a pass of those families". The record's `refused` holds 5 families, 2 types,
  lost mass 1.917 (`translation.json`). The 119 families that (S) cannot decode under rule 7(a) are
  selected and passed, with no refusal and no reported obstruction; their cost exists only as the
  counterfactual figure of `fallback_s.py`.
- So under the status quo rule 7(a) is not applied to the set pick at all, and 679 bank steps
  (`inv_fixed_changes`, pick_orders.py) are served by an instrument that decodes them to another
  result. That may be the right interim state, but the note claims a reported obstruction the
  decision it cites does not produce. It should say what actually runs and what it costs where.

**F4. The option family is incomplete below (H₂), and the content-sized objective does not select
(H₂).**

- §1 lists the ordered readings from (H₂) upward, and §5's first row says the content-sized
  objective ("the fewest legal acts that decode every step over Θ") "Selects (H₂)".
- No bank step binds two different carriers each at two or more single-input ports (check 1: none
  of 5,329; `theta_repeats.py` does not measure it over Θ). So (H₂¹), one carrier at most at two
  single-input ports and every other carrier once, decodes every bank step, holds no list of types
  (rule 6), and is strictly inside (H₂): it gives another rule 8 e at 7 types (`frac.cmp_like`,
  `frac.meth_common`, `frac.meth_gap`, `frac.meth_half`, `frac.meth_numerators`, `frac.meth_one`,
  `frac.via_numerators`), with the build's least rule 8 e still 0.5 and no template crossing 0 or
  0.5 (check 2).
- Likewise at `*` ports (H₂) allows lists up to n_s, up to 77 carriers, while the longest list a bank
  step uses is 12 and 918 of 1,086 `*` uses are shorter than n_s (check 1). A content-sized reading
  would bound the length by the content, which the note elsewhere sets aside because "no limit has
  a source outside the traces"; under the content-sized objective the traces are the source.
- So the content-sized row's "Selects" is not derived, and §1's family has readings beneath its
  narrowest member, the same kind of gap as reviews 15 and 16 F2 found between (H₂) and (H⁻).

**F5. Note 100's parked state leaves the withdrawn declaration live in four places.**

- The withdrawal banner covers the paragraph headed "Which ordered reading". These still state the
  declaration as current, unstruck and unbannered:
  - note 100, closing paragraph of §2: "declares (H⁻) as grade 4's ordered reading, a convention that
    takes effect only if the five readings agree on the record";
  - note 100 §3: "B the legal bindings under §2 item 4's declared reading (H⁻)";
  - note 100's landing list: "`tools/translate.py`: the conventions publish (H⁻) in the law's text";
  - `content/grade4/procedure/tools/bindings.py`, docstring: "the pick law is (H-) (§2 item 4)", and
    `count`'s: '"H-" is the declared one'.
- CLAUDE.md: "When a new rule supersedes old text, strike or banner the old text with a pointer in
  the same commit. Never leave two live versions." The status line and the struck heading say one
  thing; these say the other.

**Process note (the A4 trail), recorded with the findings because it is the construction's.**
`ask.py`'s A4 step saves the partial draft to `docs/ask-drafts/<slug>.json` before it exits, and
the note quotes `procedure/ask.py set pick-reading A4`; no `docs/ask-drafts/pick-reading.json` is on
main. Note 80 review 3 II1 required that draft committed and cited for the same exit ("That file is
the only record that A1 to A4 were built by the tool and not described afterwards", CLAUDE.md
rule 11). Without it I cannot see which options and verdict the tool was given, which matters for
F2 (was (S) in the draft's A1, and what did its A4 evaluations say for it?). §5's restart has no
draft either. Commit the draft (rerun A1 to A4 if it is gone) and cite it.

## Side findings (minor)

**S1. "Unbounded" per type.** The index row says evidence is "unbounded per type" and §4 says e
"rises strictly with (O_L)'s L, without bound". e = 1 − a/m is at most 1; what holds is that it
rises with L and its supremum is not attained. Say "no attained maximum", as §4's next sentence and
§5 do.

**S2. The selection claim rests on an argument the note does not give.** `readings_eval.py` picks per
type "a drag if any, then the largest e", not rule 11's joint selection. The claim "the types stage
selects the same template at every one of the 176 `ports` types" still holds for the joint
selection under rule 8's law: under all eight readings the feasible templates and the templates
with e ≥ 0.5 are the same at every type (check 3), and rule 11's criteria read e only through
feasibility and the least e. State that argument, or run the joint selection (subject to F1).

**S3. The Θ sample's dropped draws.** `theta_repeats.json` reports 22,302 "unsolved"; they are draws
that returned no instance (each family's `draw` gives `None`; `certify.support` skips those), not
instances the solver failed on. The note's "301,698 solved instances" is right; a line saying what
the 22,302 are would stop a reader taking them for unsampled instances.

## What holds

- Every figure the note states reproduces (Method).
- Rule 8's e is never higher under a narrower reading at any template (check 3, 2,704 template
  comparisons along the nesting, with and without symmetries), and a is unchanged across readings by
  construction of the wiring.
- The fidelity derivation within the ordered family, the reading of note 102 §10's clauses, and the
  observation that note 38 §1's "all legal bindings" presupposes the domain being decided are sound.
- The restart's A2 exit is correctly read as research, not a question for Anthony (CLAUDE.md
  rule 2), once F1 is settled: the objective row for the restarted decision has no source.
