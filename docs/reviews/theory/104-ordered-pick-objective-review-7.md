# Theory review 7 of note 104: what ranks the readings of an ordered pick (round 4, reader A)

- **Reviewer:** thread "Review note 104 round 4 (reviewer A)", reader A of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading. Numbered 7: reader A takes the odd number of a round (rounds 1 to 3 were
  reviews 1–2, 3–4 and 5–6), so reader B of this round takes 8.
- **Not read:** reader B's review of this round. None was on main when I started (`origin/main` at
  `f53ead4e`), and I did not look for it before recording this.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at `46d937fb`
  (round 4, rederived) with the side fix `f707d342` (index row), merged at `f53ead4e`; that commit's
  drafts `docs/ask-drafts/pick-set-or-ordered.json`, `pick-fixed-ports.json`, `pick-star-ports.json`,
  `pick-star-size-bound.json` (and the unchanged `pick-reading.json`); the new
  `104-measurements/per_option.py` and `per_option.json`; its changes to
  [note 100](../../theory/100-binding-counts-grade4-resolution.md) (§2 close) and to
  `content/grade4/procedure/tools/bindings.py` (docstring); the theory index row.
- **Checked against:**
  - `docs/research-asks.md` A1 to A4 (A1's options and status quo, A2's rows and exit, A4's "one part
    per option", its quotation rule and its exits) and `procedure/ask.py`;
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus) and note 25 C3 (a)–(c),
    with note 23 C3, the question it answers;
  - note 38 §§1, 3; note 78 §§3, 4, 7.2, 7.3; note 80 §3.1 and rule 6 as `content/grade4/TRANSLATE.md`
    §1 publishes it; `procedure/durations.py`; `interfaces/src/engine/compile.ts`;
  - note 99 (status), note 100 (parked state and its §2 item 4 table of readings), note 102 res.
    §§9.2, 9.3, 10; note 69 §4; note 15 §7.18 rules 6–11; note 103 R2 (the label the status table cites);
  - `interfaces/src/render/ItemView.tsx` (the running pick) and `tools/bindings.py` (the counter);
  - CLAUDE.md rules 1–3, 9–13 and "Never leave two live versions"; decision 2026-11-26 "Review
    findings are measured defects, and behaviour-preserving changes need no review round";
  - every finding of reviews 1 to 6 of note 104.
- **Method:**
  - In a scratch tree of `f53ead4e` with both `104-measurements` patches applied I reran
    `100-measurements/pick_orders.py` and `fallback_s.py`, `104-measurements/per_option.py`,
    `readings_eval.py` with and without the declared symmetries (summarised as `readings_eval.json`
    is, against `H-`), `theta_repeats.py 3000`, and part 2 of review 6's check on the new
    `readings_eval` output.
  - I replayed all five drafts through `ask.py new` and `set` with review 5's check (byte-identical
    comparison) and ran the size-bound restart to its A2 refusal.
  - I measured the structure §1 states, the counter's (H) on signatures that mix the sorts, and the
    readings' words against the counter with
    [`104-ordered-pick-objective-review-7-check.py`](104-ordered-pick-objective-review-7-check.py)
    (same directory; run as its docstring says).
  - I checked every quotation in §2's rows against its source.

## Question

Does round 4 resolve every finding of reviews 1 to 6, follow `research-asks.md` exactly and apply
its exits correctly, and do its claims, figures and drafts hold? Round 4 claims:
- (H) is defined without the cross-reuse clause, which no grade 4 signature can use (§1);
- set or ordered: fidelity, ordered (§3); single-input and bounded ports: the menus rule, priced by
  the durations box and note 80, separates; every sort-respecting port function is legal (§4);
- `*` ports: a supremum no option attains; the size bound restarted at A1 has the interim (H) as its
  status quo and stops at A2's exit; (H) runs meanwhile as an undecided interim (§5);
- every draft gives each option its own evaluation from `per_option.py` and cites real sections;
  the price row quotes `extra_options` and note 23; note 100 and `bindings.py` say "proposes".

## Verdict

Not accepted (F1 and F2 on the question; S1 to S5 are minor). Neither finding changes the decisions
§§3–4 would enter on grade 4: every option, read either way, has a legal set inside (H)'s at every
bank context, and no grade 4 signature mixes the sorts.

## Findings on the question

**F1. The cross-reuse clause is still in (H): its words and the counter the note measures it with
both contain it, while §1 now says it "is in none of the readings above". Reviews 5 F2 and 6 F2 are
not resolved.**

- §1: "A reading could also let a multi-input port take a carrier bound at a single-input port … It is
  in none of the readings above, and nothing here decides it."
- §1's table, the draft `pick-fixed-ports.json` A1, §4's decision and §6 step 2 define and publish
  (H) as "every sort-respecting port function at single-input and bounded ports", with "distinct
  carriers, length ≤ n_s" at a `*` port. A function that binds carrier c to a single-input port and
  takes c again in a bounded or `*` port of the same sort is a sort-respecting port function, and
  neither column excludes it. Review 6 F2 said this in so many words ("'every sort-respecting port
  function' contains the cross reuse by its words"); round 4 kept the words and added the denial.
- The counter. `bindings.LAWS["H"]` is `(None, False, (False, True), "sort")`: its second field, "the
  run avoids carriers the single-input ports use", is False, where `H-` has True. On two made-up
  signatures that mix the sorts, with three carriers of the sort and no symmetries (check, part 2):
  `[number, number*]` has 45 groups under `H` and 12 when the run avoids the single-input carrier;
  `[word, word{1,2}]` has 36 against 18. So the (H) whose figures §§1, 4 and 5 report, and the law
  §6 step 4 would have the kept wiring pass to `bindings.count` as "the published reading", is round
  3's (H) with the clause.
- On grade 4 it changes nothing: no signature has a single-input and a multi-input port of one sort
  (check, part 1, reproduced). But the published rule 6 text and the note's account of it are two
  live versions (CLAUDE.md, "Never leave two live versions"), and a later grade 4 production that
  mixes the sorts (content growth needs no new decision) would get the undecided clause from the
  published convention and from the counter.
- **For a pass:** either put the exclusion into (H)'s words wherever (H) is defined or published
  (§1, the draft's A1 option, §4's decision, §6 step 2; for example "with no carrier shared between a
  single-input and a multi-input port") and say how the counter implements it (a law with the run
  avoiding single-input carriers, or a statement that `H` equals it on every grade 4 signature); or
  drop "It is in none of the readings above" and say the clause is published, inert on grade 4, on a
  stated ground. Rebuild the draft with the tool if its A1 changes.

**F2. The table's words for (H₂), (H₃) and (H⁻) define readings other than the ones measured and
evaluated: by the words, (H₂) is (H₂¹), and (H⁻) is below (H) at more than `cnt.decide_keep`.**

- §1: (H₂¹) "one carrier at most at two single-input ports; every other carrier once"; (H₂) "one
  carrier at most twice; otherwise each carrier once"; (H₃) "one carrier at most three times;
  otherwise once"; (H⁻) "one carrier at any number of single-input ports; within a bounded port, each
  carrier once". The draft's A1 options say the same ("(H2) one carrier at most twice at single-input
  ports, otherwise each carrier once", and so on).
- Read as written, each lets a single carrier repeat up to the cap and every other carrier appear
  once, which is (H₂¹)'s rule with the cap raised. The counter's readings cap every carrier
  (`bindings.LAWS["H2"]` cap 2 per block of `_partitions`; `per_option.py` gets (H₂¹) only by
  restricting to partitions with one repeated block). Note 100 §2 item 4's table, where these readings
  come from, says "a carrier at most twice" and "a carrier at any number".
- Measured at `frac.cmp_like`'s signature (four single-input number ports) with four number carriers,
  ordered groups (check, part 3): the counter gives (H₂) 204, (H₃) 252, (H⁻) 256 (= (H)); the words
  give 168 for both (H₂¹) and (H₂), 216 for (H₃), 220 for (H⁻).
- So, by the options as A1 states them, (H₂¹) and (H₂) are one option, while the A4 evaluations say
  (H₂¹) is below (H₂) at 8 types, 141 contexts; and (H⁻) is below (H) wherever two carriers can each
  repeat (four same-sort ports), while its evaluation and §4 step 5 say only at `cnt.decide_keep`, 4
  contexts. research-asks.md A4 asks for "Claude's derivation, one part per option" of the options A1
  records; these parts evaluate other options. §4's maximum is unaffected (each reading, either way,
  is inside (H)).
- **For a pass:** state the readings as the counter implements them ("each carrier at most twice at
  single-input ports", "at most three times", "any number of times"), in §1 and in the drafts'
  A1 options, and replay the drafts.

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Reviews 1–2 (all findings and the process note) | Yes, as reviews 3 to 6 found; not reopened by round 4 |
| Review 3 F1, review 4 F2, review 5 F2, review 6 F2 (cross-reuse clause in the published (H)) | **No** (F1). The coincidences on grade 4 are stated correctly, and (H⁻ₓ), (H⁻_b) are gone from the table, but (H)'s words and its counter keep the clause the note now says no reading has |
| Review 3 F2, review 4 F1 (search price row) | Yes |
| Review 3 F3 (§6 and the renderer) | Yes: read against `ItemView.tsx` lines 52, 112, 159 |
| Review 3 F4, review 4 F4, review 5 S3, review 6 S4 (note 100 and `bindings.py` wording) | Yes: note 100's status, §2 close and index row, and the `bindings.py` docstring say "proposes" and "undecided interim" |
| Review 3 F5, review 4 S5 (restart draft) | Yes: `pick-star-size-bound` stores A1; A2's refusal reproduces exactly as §5 quotes it |
| Review 4 F3 (`*` status quo; (H) as if decided) | Yes |
| Review 5 F1, review 6 F1 (the restart's status quo) | Yes: "No bound: the interim (H) keeps running at '*' ports (status quo)", and the false premise is gone. See S3 for its label |
| Review 6 F3 (shared A4 evaluations, phantom sections, step 1 wording, C3(a) misquote) | Yes: each option of `pick-fixed-ports` and `pick-star-ports` has its own evaluation with its comparison, and every figure it cites reproduces (`per_option.json` byte for byte); the derivations cite §4 and §5; the fixed-ports derivation's step 1 is §4's; the C3(a) quotation is correct in every draft; no doubled comma. The evaluations are of the measured readings, not the ones A1's words state (F2) |
| Review 5 S1 (which drafts hold which rows) | In part: `player-commits` is listed and the three built drafts hold exactly §2's rows; the sentence "Every draft except round 1's holds these rows" also covers `pick-star-size-bound`, which holds A1 only (S1) |
| Review 5 S4 (the interim's least-extension reason) | Yes: "The only thing said for it … carries no weight against the objective" |
| Review 5 S5 (A4's exits and an unattained supremum) | Handed on, as the note says (note 105); not a finding on this note |
| Review 6 S1 (`extra_options` in the price row) | Yes, with `compile.ts`'s "their options the responses" and note 78 §3's "only search term", both quoted correctly |
| Review 6 S2 (note 23's framing) | Yes: "search cost growing with \|M\|", quoted correctly |
| Review 6 S3 ("method (a)" undefined) | Yes: the status table cites note 103 R2's "rederiving the affected step", which is its text |
| Reviews 1–4 minor items | Yes, as reviews 5 and 6 found |

## Minor (side)

- **S1.** §2: "Every draft except round 1's holds these rows. `pick-star-size-bound` adds one unsourced
  row". The committed `pick-star-size-bound.json` holds A1 only (the tool refused A2, as §5 says).
  Say the three built drafts hold them.
- **S2.** §1: "The largest count of same-sort single-input ports in grade 4 is 4". `card.put` has a
  signature with five number ports (check, part 1); its selected template picks `one`, so among `ports`
  types the largest is 4. Say "in a `ports` type".
- **S3.** The restart's status quo is labelled "No bound", but what it runs, (H)'s clause, is a
  repetition limit of 1 at length n_s, a member of the table's "A length limit" and "A repetition
  limit" options. Label it as what it is (for example, "no bound chosen: the interim (H) keeps
  running"), so that A1's options do not overlap under different names.
- **S4.** `pick-star-ports`' (H) evaluation cites "1,040 of the 1,086 bank contexts with a populated
  '*' port (per_option.py)". `per_option.py` declares `star_ctx` and never counts or prints it, so
  1,086 has no source there. The figure is right (check, part 1: 1,086). Count it in the script or
  cite review 4's check.
- **S5.** A4 asks for each option's value "on the simplest instance and at the operating point". The
  evaluations give the operating point only. At the simplest instance (`add.fact`, two single-input
  ports) every ordered option of §4 has the same legal set; say so, since it does not change the exit
  (A4's exits are taken at the operating point).

## Checked (holds)

- **Figures reproduce.** `pick_orders.py`: 5,329 steps; 1,142 `inv_fixed`, 435 `inv_variadic`, 679
  `inv_fixed_changes`, 147 `repeat_fixed` (four types), 125 mixed. `fallback_s.py`: (S) refuses 119
  families net, 142.833 of 154, beyond 1.917. `per_option.py` reproduces `per_option.json` exactly
  (every pair of §1's table; no pair above). `readings_eval.py` with and without symmetries gives the
  committed summary (least e 0.5 under all eight readings; 0 types select another template; 14, 7, 0,
  0, 1, 1, 27, 35 with another e than (H⁻)); 35 types at 0.5 under (H), (H*), (H_D), six with a `*`
  port; no selected e falls along them. `theta_repeats.py 3000` reproduces `theta_repeats.json`
  exactly. Structure: one bounded multi-input port (`cnt.decide_keep`'s `word{1,2}`); no signature
  mixes the sorts; the largest display count of a `*` port's sort is 77, so r runs to 76.
- **The drafts are the tool's.** All five replay through `ask.py` byte for byte. A4's exits are as
  §§3–5 state; the size-bound draft holds A1 and A2 is refused at `size-bound` with the quoted message.
- **Quotations.** Every quoted phrase in §2's rows is in its source (the menus rule, C3(a) and (c),
  note 23 C3, `durations.py`, note 78 §3, `compile.ts`, `TRANSLATE.md` §1, note 38 §§1, 3, note 102
  res. §§9.2, 9.3, 10, brainstorm 08 §5, rule 9, note 78 §7.2, the vision file).
- **§3, §4's maximum and §5's exit.** §3 is A4's second exit, correctly applied. With the price row
  as sourced, the price is the same under every reading, and (H) contains every option's legal set,
  so it is the menus rule's maximum at these ports whichever way F1 and F2 are fixed. At `*` ports no
  option attains the supremum; reading the first exit as covering that is handed on (note 105).
- **What runs.** §6 matches `ItemView.tsx`; no decision mentioning note 104 is in `decisions.md`,
  `TRANSLATE.md` or CLAUDE.md.
- **Rules 9 and 10.** No ask is sent; nothing in the note is subject content.

## Handed on

- None beyond note 104 §6's own hand-on to the translate stage and review 5 S5's to the research-asks
  construction (note 105).
