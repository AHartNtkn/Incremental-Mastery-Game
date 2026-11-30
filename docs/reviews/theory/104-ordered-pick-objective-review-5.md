# Theory review 5 of note 104: what ranks the readings of an ordered pick (round 3, reader A)

- **Reviewer:** thread "Review note 104 round 3 (reviewer A)", reader A of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading (note 97). Numbered 5: reader A takes the odd number of a round (reviews
  1 and 2 were round 1, 3 and 4 round 2), so reader B of this round takes 6.
- **Not read:** reader B's review of this round. None was on main when I started (`origin/main` at
  `b5c1445e`), and I did not look for it before recording this.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at `39e78822`
  (round 3) with the side fix `fbd6eacb` (index rows of notes 100 and 104), merged at `b5c1445e`;
  that commit's drafts `docs/ask-drafts/pick-fixed-ports.json`, `pick-star-ports.json` and the new
  `pick-star-size-bound.json`, with the unchanged `pick-set-or-ordered.json` and `pick-reading.json`;
  its change to [note 100](../../theory/100-binding-counts-grade4-resolution.md).
- **Checked against:**
  - `docs/research-asks.md` A1 to A4 (A1's status quo, A2's rows and exit, A4's reading of the rows'
    words and its three exits) and `procedure/ask.py`;
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" and note 25 C3 (a) to (c);
  - the resolution of problem 38 §3; brainstorm 08 §5 rubric item 3;
  - note 78 §§4, 7.2, 7.3; note 80 §3.1 and rule 6 as published in `TRANSLATE.md` §1 ("Drag against
    drag"); note 99 (status); note 100 (parked state); note 102 res. §§9.2, 10; note 69 §4;
    note 15 §7.18 rules 6 to 11;
  - `interfaces/src/render/ItemView.tsx` (the running pick, its `sameSet` and its ordered strip);
  - CLAUDE.md rules 1, 2, 11, 12, 13 and "Repo conventions" (no two live versions);
  - decision 2026-11-26 "Review findings are measured defects, and behaviour-preserving changes need
    no review round";
  - reviews 1 to 4 of note 104, finding by finding.
- **Method:**
  - In a scratch tree of `b5c1445e` with note 104's two patches applied I reran
    `100-measurements/pick_orders.py` and `fallback_s.py`, `104-measurements/readings_eval.py` with and
    without the declared symmetries (compared with `readings_eval.json`), `theta_repeats.py 3000`, and
    the check scripts of reviews 3 and 4 (legal-binding counts per reading, signatures mixing single-
    and multi-input ports of one sort, populated `*` contexts).
  - I replayed all five drafts through `ask.py` and ran §5's restart to its A2 refusal with
    [`104-ordered-pick-objective-review-5-check.py`](104-ordered-pick-objective-review-5-check.py)
    (same directory; run as its docstring says).
  - I read the new price row against note 80 §3.1 and note 78 §§4, 7.3, and C3's search price, and
    read §§1, 3, 4, 5 and 6 and the drafts against each other for what is published.

## Question

Does round 3 resolve every finding of reviews 1 to 4, follow the research-asks construction exactly
and apply its exits correctly, and do its claims and figures hold? Round 3 claims:
- set or ordered: separated by fidelity, ordered (§3);
- single-input and bounded ports: the menus rule, with search price now an A2 row from note 80
  rule 6 / note 78, separates; (H⁻ₓ) = (H⁻) and (H⁻_b) = (H) on grade 4; the cross-reuse clause is
  dropped (§4);
- `*` ports: only a supremum (A4's first exit); status quo (S); (H) runs as an undecided interim with
  its cost; the size-bound restart is built by `ask.py` to its A2 refusal (§5);
- §6 describes the renderer as it runs; note 100 says "proposes".

## Verdict

Not accepted (F1 and F2 on the question; S1 to S5 are minor).

## Findings on the question

**F1. The size-bound restart's status quo says (S) keeps running at `*` ports because "the ordered
law cannot run at `*` ports" without a bound. That is false, and it contradicts §3's decision and §5's
interim, which the same note enters.**

- §5's restart, and the A1 the tool stored in `pick-star-size-bound.json` (check 3): "No bound: none
  is published, the ordered law cannot run at '*' ports, and (S) keeps running there (status quo)".
- The same section, a paragraph later: "§§3–4 cannot take effect without some `*` clause … The
  interim is (H): distinct carriers, length at most n_s". §3: "The published law is then (H), with its
  `*` clause marked undecided." §6 step 2 hands on "Publish (H) as the `ports` law … its `*` clause
  marked as §5's undecided interim".
- So with no bound published, what runs at `*` ports is (H), not (S). (H), (H*), (H*_r) and (H_D)
  are all finite (lengths at most n_s or the display's carriers) and need no declared N to run; only
  (O_L) needs an L. And §3 excludes (S) at `*` ports by fidelity: 435 `inv_variadic` steps that a set
  cannot decode (reproduced).
- A1: the status quo is "the option that runs now and keeps running if nothing is learned". If
  nothing is learned about the bound, the interim keeps running. The record the tool holds is what a
  later ask would be built from, and A6 maps the "not determined" row to A1's status quo, so a later
  ask built from this draft would send its no-decision row to a set pick that §3 has ruled out.
- **For a pass:** correct the restart's status quo in §5 and in the draft (rebuild its A1 with
  `ask.py` and rerun A2 to the refusal) so that "no bound" says what then runs, the interim (H), and
  drop "the ordered law cannot run at `*` ports" without one.

**F2. §4 drops the cross-reuse clause, but the reading the note publishes, (H), is defined in §1 and
in the draft with that clause still in it.**

- §4's decision: "Round 2's clause on a multi-input port taking a carrier bound at a single-input
  port is dropped: no grade 4 signature allows it (§1), so the derivation does not decide it".
- §1 still defines (H) as "(H⁻ₓ) and (H⁻_b)", and (H⁻ₓ) is exactly that clause. The draft
  `pick-fixed-ports.json` A1 option reads "(H) every sort-respecting port function at single-input and
  bounded ports, a multi-input port may reuse a single-input port's carrier" (check 3).
- §3 and §6 then publish "(H)", and §6 step 2 hands the grade 4 thread "Publish (H) as the `ports`
  law in `TRANSLATE.md` §1 and `translate.py`". Taken by §1's definition, that publishes the clause
  the note just said is not derived, in a rule 6 convention, which is the outcome review 3 F1 and
  review 4 F2 asked to avoid ("a published convention states a rule as derived when it is not").
  Taken by §4's decision, (H) means something §1 does not define. Either way there are two live
  versions of the published reading (CLAUDE.md, "Never leave two live versions").
- The legal sets on grade 4 are the same either way (check 2 of reviews 3 and 4, rerun: no signature
  mixes the two kinds of port in one sort), so nothing changes in what grade 4 offers. The defect is
  in what is handed on as the published text.
- **For a pass:** define the published reading without the clause (for example, (H⁻_b) at
  single-input and bounded ports, which §4 shows has the same legal set on grade 4, plus the `*`
  interim) and name that reading in §§3, 5, 6 and the hand-on; or restate (H) in §1 and the draft
  without the clause.

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Review 1 F1–F5, review 2 F1–F5 and process note | Yes, as reviews 3 and 4 found; not reopened by round 3 |
| Review 3 F1 / review 4 F2 ((H⁻ₓ) = (H⁻), (H⁻_b) = (H); clause not derived) | Yes in §1, §4 step 5 and the draft's evaluations; the clause is dropped from §4's decision but stays in (H)'s definition (F2) |
| Review 3 F2 / review 4 F1 (search price has no A2 row) | Yes. The `price` row quotes note 80 rule 6 as `TRANSLATE.md` §1 publishes it, note 80 §3.1 (locate term, serial slope, P one operator per pointing) and note 78 §§4, 7.3, all accurately; step 2 derives equal price from that text, and says why C3(c)'s per-option example does not apply (the added options are not displayed). §5's "Next research" now states the price as the project models it |
| Review 3 F3 (§6 misdescribes the renderer) | Yes. `ItemView.tsx` toggles a set and commits by `sameSet` (grade 4 has no law dropping among operands, so `ordered` is false); 147 steps cannot be committed; any order is credited at 1,142 + 435, another result at 679 |
| Review 3 F4 / review 4 F4 (note 100's status and index say round 1) | Yes for the status line, §2 item 4's banner and the index row ("proposes"). §2's close still says "is" (S3) |
| Review 3 F5 / review 4 S5 (restart has no draft) | Yes: A1 stored, and A2's refusal reproduces exactly as quoted (check 2). Its status quo is F1 |
| Review 4 F3 (`*` status quo not A1's; (H) entered as if decided) | Yes: §5's status quo is (S), and (H) is labelled an undecided interim with its cost (1,040 contexts in 44 types, reproduced). The restart's status quo now contradicts the interim (F1); the interim's reasons, S4 |
| Review 3 S1 (C3(a) misquoted) | Yes: "may have only a supremum without a size or price constraint" |
| Review 3 S2 / review 4 S2 (29 of 35; "wherever the menu grows") | Yes |
| Review 3 S3 (kept wiring calls `count` with no reading) | Handed on in §6 step 2, as asked |
| Review 4 S1 (nesting sentence) | Yes: (H⁻ₓ) and (H⁻_b) are the non-nested pair |
| Review 4 S3 (content-sized limit set aside on note 69 rule 1) | Yes: set aside on "no source fixes it" only |
| Review 4 S4 (feasibility from (H) containing every function) | Yes (§4 step 1) |
| Review 4 S5 ((S) in §4's record) | Answered: kept because A1 names what runs, and separated by §3 |

## Checked (holds)

- **The figures reproduce.** `pick_orders.py`: 5,329 steps; `inv_fixed` 1,142, `inv_variadic` 435,
  `inv_fixed_changes` 679, `repeat_fixed` 147 in four types. `fallback_s.py`: (S) refuses 119
  families net, 142.833 of 154, beyond 1.917. `readings_eval.py` with and without symmetries matches
  `readings_eval.json` in every summary figure (least e 0.5 under all eight readings; 0 types select
  another template; 14, 7, 0, 0, 1, 1, 27, 35 with another e); 35 types at 0.5. Binding counts:
  (H₂)/(H⁻) 17 types; (H⁻)/(H) 1 type, 4 contexts (`cnt.decide_keep`); (H⁻)/(H⁻ₓ) and (H⁻_b)/(H) 0;
  (H)/(H*) 44 types, 1,040 of 1,086 populated `*` contexts; no signature mixing the two kinds of port
  in one sort. `theta_repeats.py 3000` reproduces `theta_repeats.json` exactly (301,698 instances,
  7,531,996 steps, 22,302 draws with no instance, `fixed_max` 2 at 253,576 steps in four types).
- **The drafts are the tool's.** All five replay through `ask.py` byte for byte (check 1); A4 exits
  as §§3–5 state (second exit for set-or-ordered and fixed ports, first for `*` ports and round 1's
  single draft); the size-bound draft holds A1 only, and A2 is refused at `size-bound` with the message
  the note quotes (check 2).
- **The price row's derivation.** Note 80 §3.1 prices a commit by its worst-case inspected items on the
  display and one operator per pointing; note 78 §7.3 adds locate time per displayed destination.
  No reading changes the display (the ordered strip `ItemView.tsx` shows for an ordered law is the
  same under every ordered reading), and the correct act's pointings are the same under every reading
  that admits it. So C3(a)'s λC(M) is the same across readings, and information alone ranks them
  (C3(c), declared laws). This is a derivation from the rows' text, as A4 asks.
- **§3** (fidelity) and **§4's ranking** at single-input and bounded ports hold on the bank and the Θ
  sample; the free guarantees hold.
- **§6** describes what runs as it runs (read against `ItemView.tsx` lines 52, 112, 159).

## Minor (side)

- **S1.** §2: "Each draft's A2 holds these rows." `pick-set-or-ordered.json` has no `price` row
  (it needs none: fidelity decides it), and every draft holds a `player-commits` row the note's table
  does not list. Say which drafts hold which rows, or list `player-commits`.
- **S2.** The drafts' derivations cite "note 104 §4.2" and "§4.3"; the note has no such sections (the
  `*` part is §5), and `pick-star-ports`' derivation has ",,". Review 4 F2 asked for each option's own
  evaluation: in `pick-fixed-ports` the evaluations of (H₂), (H₃) and (H⁻) repeat (H₂¹)'s text, citing
  "(H2-1)/(H2) 7 types" as their own evidence (the claims hold: (H₃) is below (H) at 9 types, (H⁻) at
  1); in `pick-star-ports` (H*_r), (H*) and (H_D) repeat (H)'s "the 44 types where (H) and (H*)
  differ".
- **S3.** Note 100 §2's close still reads "the ordered reading is note 104's §§3–5 … and (H) at `*`
  lists pending a size bound". Say "proposes", and "an undecided interim", as the status line does.
- **S4.** §5 gives as a reason for the interim that (H) "adds nothing the steps do not need". That is
  the least-extension argument note 100's reviews rejected, and under the note's own objective (H) is
  dominated by (H*) and (H_D) (same price, same free guarantee, more information at 1,040 contexts; C3(c)
  "A subset dominates"). The note says the interim is not derived and states its cost, so this does
  not fail the round; drop the reason or say it carries no weight.
- **S5.** A4's first exit is worded for an objective that "is infinite, or ties, for every option".
  At `*` ports every option's information is finite (I_m < log 2) and the options are strictly
  ordered; what fails is that the supremum is not attained. The note's reading (no option attains the
  objective, so the pending decision is the bound) is the one C3(a) gives, and the tool accepts the
  verdict, but `research-asks.md` does not name this case. Handed on to the research-asks
  construction (workflow-correction.md), not a finding on this note.

## Handed on

- `research-asks.md` A4: an unattained supremum is not among the exits' words (S5).
- `translate` (grade 4): with §6's fix, publish the reading without the cross-reuse clause (F2), once
  the note passes.
