# Theory review 4 of note 104: what ranks the readings of an ordered pick (round 2, reader B)

- **Reviewer:** thread "Review note 104 round 2 (reviewer B)", reader B of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading (note 97). Numbered 4: reader A of a round takes the odd number and
  reader B the even one (round 1 was reviews 1 and 2), so reader A of this round takes 3.
- **Not read:** reader A's review of this round. None was on main when I started (`origin/main` at
  `a65a04ef`), and I did not look for it before recording this.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at `60ed8eef`
  (round 2, rederived) and `4a26cae1` (the index row), with the same commits' changes to
  [note 100](../../theory/100-binding-counts-grade4-resolution.md), `content/grade4/procedure/tools/bindings.py`
  and the drafts `docs/ask-drafts/pick-set-or-ordered.json`, `pick-fixed-ports.json`,
  `pick-star-ports.json` and `pick-reading.json`.
- **Checked against:**
  - `docs/research-asks.md` A1 to A4 (A1's status quo, A2's rows and exit, A4's reading of the
    rows' words and its three exits) and `procedure/ask.py`;
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus) and note 25 C3 (a)–(c),
    with the question it answers (note 23 C3);
  - the resolution of problem 38 §3; brainstorm 08 §5 rubric item 3;
  - note 15 §7.18 rules 6 to 11 (rule 11 as amended by note 78); note 78 §§4, 7.3 (locate time);
    note 99 (status); note 69 §4 rules 1 to 5; note 102's answer §§9.2, 10;
  - `content/grade4/TRANSLATE.md` §1 (laws, error model, ε and N);
  - CLAUDE.md rules 2, 11 and 12, "How to settle an open question", and "Never leave two live
    versions";
  - reviews 1 and 2 of note 104 (round 1), whose findings this round answers.
- **Method.**
  - In a scratch tree of `4a26cae1` with note 104's two patches applied I reran:
    `100-measurements/pick_orders.py` and `fallback_s.py` (5,329 steps; 147 repeats in 4 types;
    1,142 + 435 undecodable, 679 changing the result; 119 families, 142.833 of 154 weight net of
    1.917); `104-measurements/readings_eval.py` with and without the declared symmetries (its
    summary in `readings_eval.json` reproduces exactly: least e 0.5 under all eight readings, the
    same counts of types with another selected e); `104-measurements/theta_repeats.py 3000`
    (result below).
  - I replayed every step of the four drafts through `procedure/ask.py new` and `set` in the
    scratch tree. Each is accepted, each replay is byte-identical to the committed draft, and A4
    exits as the note says: `pick-set-or-ordered` and `pick-fixed-ports` "the derivation decides",
    `pick-star-ports` and `pick-reading` the first exit.
  - I measured three more things with
    [`104-ordered-pick-objective-review-4-check.py`](104-ordered-pick-objective-review-4-check.py)
    (same directory; run as its docstring says): |B| at every bank context under each option of §4
    against (H); which grade 4 signatures share a sort between a single-input and a multi-input
    port; and at how many populated `*`-port contexts (H*) gives more bindings than (H).
  - `theta_repeats.py 3000` reproduces `theta_repeats.json` exactly (301,698 instances, 7,531,996
    steps, 22,302 draws with no instance, `fixed_max` 2 at 253,576 steps in four types).

## Question

Does round 2 resolve every finding of round 1 (reviews 1 and 2), follow `research-asks.md` exactly
and apply its exits correctly, and do its claims and figures hold? The note now claims:
- set or ordered is separated by fidelity (A4's second exit): ordered (§3);
- at single-input and bounded ports the adopted menus rule separates the options, with (H)'s
  "every sort-respecting port function" the maximum (A4's second exit) (§4);
- at `*` ports the menus rule has only a supremum (A4's first exit); restarted at A1, the size bound
  has no source (A2's exit), so it is research, and (H) is the status quo meanwhile (§5);
- the running state's cost is stated and its fix handed on (§6); note 100's (H⁻) declaration is
  withdrawn everywhere.

## Verdict

Not accepted (F1 to F4 on the question; S1 to S5 minor).

## Findings on the question

**F1. The menus rule separates the options only through the premise that search price does not
change with the reading. That premise has no A2 row and no source, and it reads "menu" in a
different sense from the information term beside it.**

- §4 step 2: "Search price is the same under every reading. A pick searches the display's carriers.
  No reading changes what is shown". Step 3: "At a commit, m is the legal bindings times the
  template's responses", and information strictly increases in m. §5 applies "the same argument".
- In C3 one object M carries both terms: "Evaluate the displayed sum for each, or subtract λC(M)
  for priced search cost". Step 3 takes M as B × L; step 2 takes the search over the display, which
  is not M. The question C3 answers framed the price as growing with the menu: "A menu that is too
  large costs search time … subject to a bound on |M| or on search cost growing with |M|" (note 23
  C3), and C3(c)'s computed example prices "a linear price k per option". Under that reading a wider
  legal set raises the price, and "information minus search price" separates nothing until λ and C
  have values, which is A2's exit, not A4's second.
- A4: "Where a comparison turns on what a term is … quote what each constraint row that uses the
  term says it is, and derive from that text first." The separation of §4 turns on what search price
  is, and no row defines it. The draft `pick-fixed-ports.json` has no search-price row among its 21
  inputs either; the premise sits only in its A4 derivation. A2: "a row with no source is itself a
  pending decision".
- A source may exist. Note 78 (§4, §7.3) models a player's search as locate time over the displayed
  targets ("every extra destination only adds locate time … every serial-search slope there is
  positive"), and on that model a reading that shows nothing new adds no locate time. But that is a
  derivation the note has to make from a row, including whether choosing to repeat a carrier, or a
  list's length, adds search the display does not show.
- **For a pass:** enter search price as an A2 row with its source, quote what C3 and the decision
  mean by it, and derive from that text whether it varies with B. If no source fixes it, the part
  takes A2's exit as §5's restart does. §5's "Next research" presupposes the same premise ("the
  search price does not depend on the menu") and needs the same row.

**F2. (H⁻_b) and (H) give the same legal bindings at every grade 4 context, so §4's separation of
them is false, and its decision's cross-reuse clause is not derived.**

- §4 step 5: "Every narrower reading is strictly below it at some bank context and above it
  nowhere." The draft's A4 gives every narrower option the same sentence: "Its legal-binding count
  is below (H)'s at some context of the bank".
- Measured (check 1, with and without symmetries): (H⁻_b)'s |B| equals (H)'s at all 5,329 bank
  contexts. (H⁻ₓ) and (H⁻) are below (H) only at `cnt.decide_keep` (4 contexts), and that gap is the
  bounded repetition (H⁻_b) adds (`word{1,2}`, the only bounded multi-input port in grade 4).
- It is not a sampling gap. No grade 4 signature has a single-input port and a multi-input port of
  one sort (check 2: none), so a carrier can never be at both, and (H⁻ₓ)'s cross reuse adds no
  binding at any context of any family. §4's supporting example, "A carrier … at a single-input port
  and in a list, is a legal act of the production", cannot occur in grade 4.
- So at the operating point, and on the whole domain, (H⁻_b) and (H) tie on the menus objective;
  C3(a) says "return all maximizers". §4's decision text, "A multi-input port may take a carrier bound
  at a single-input port", is a clause the derivation does not decide. Nothing changes in what grade 4
  offers, but the published convention states a rule as derived when it is not, and rule 6
  conventions outlive the present productions.
- **For a pass:** state that (H⁻_b) and (H) coincide on grade 4 and why, and either leave the cross
  clause out of the decision or derive it from a row's text (for example note 102's exact-port clause,
  "Repeated IDs at different ports are permitted", if its words cover a run port). Give each option
  its own A4 evaluation in the draft.

**F3. §5's status quo is not A1's, and §3's decision enters it as published: the `*` grammar is
chosen without a derivation, and it is the option the note's own objective ranks lowest.**

- A1: the status quo is "the option that runs now and keeps running if nothing is learned". What runs
  now at a `*` port is (S) (§6: "The renderer picks a set"). §5 instead names (H): "It is what runs
  once §§3–4 are entered", and §3 says the decision "is entered together with §4's and with §5's
  status quo for `*` lists. The three together publish (H)." So (H) runs because the note enters it,
  and it is called the status quo because it runs: circular.
- The other two reasons do not derive it. Note 102's clause is conditional ("if assigned the H
  convention"), and the note itself cites the answer's §9.2, "Finiteness alone does not choose the
  restriction". And §5 says of (H): "It is not the optimum: under the menus rule it is the bottom of
  this family", while (H*) and (H_D) are finite (bounded by the display) and strictly above it at
  1,040 contexts. The A2 row `choice-left-open` ("the sense in which it does matter should dictate
  the decision") is not applied to this choice or argued away.
- "The ordered reading closest to what runs" is the least-extension argument that reviews 7, 8 and 11
  to 14 of note 100 rejected; the note does not make it, but nothing else is given.
- The consequence is that publication (§6 step 2: "Publish (H) as the `ports` law") carries an
  undecided part as if decided. A4's first exit sends the `*` part to research; it does not decide
  what runs meanwhile.
- **For a pass:** derive what runs at `*` ports while §5 is research (from a row's text, or from the
  free guarantee with the reason the remaining difference, the player's wrong acts, does not bear on
  it), or state that the published law's `*` clause is an undecided interim with its cost, and do not
  call it A1's status quo.

**F4. Note 100 and the index still say round 1's result in live text, beside round 2's.**

- Note 100's status line now opens "note 104 round 2 decides the pick ordered and every port function
  at single-input and bounded ports", and in the same line, unstruck: "The research-asks construction
  for the ordered reading stops at A4's first exit, so the reading waits on the objective note 104
  researches".
- Note 100 §2 item 4's withdrawal banner: "The ordered reading waits on the objective note 104
  researches". The index row for note 100: "the ordered reading waits on note 104's objective".
- Round 2 says the objective is the adopted menus rule and separates every part but the `*` size
  bound. Also, note 104 takes its decisions "when this note passes review", while note 100's status
  says round 2 "decides".
- CLAUDE.md: "Never leave two live versions."
- **For a pass:** bring note 100's status line, its §2 item 4 banner and its index row into line with
  round 2, saying "proposes" until note 104 passes.

## Round 1's findings

| Finding | Resolved? |
|---|---|
| Review 1 F1 (menus rule, error model, rubric not in A2) | Entered and quoted (§2); the derivation from them is F1, F2 and F3 above |
| Review 1 F2 (evidence law and order misstated) | Yes: rule 11's ranking e is set aside as note 99's open input, and the declared-law argument is stated through `joint_best`'s order |
| Review 1 F3, review 2 F3 (status quo's cost not reported) | Yes (§6): the record's refusal shows only 1.917, the 119 families are a known defect, the fix is handed to the translate stage |
| Review 1 F4, review 2 F5 ((H⁻) declarations live) | Yes for (H⁻): struck in note 100 §2's close, §3, §5, and `bindings.count` has no default. New staleness is F4 |
| Review 1 F5 (status quo in the restart; free guarantee) | Free guarantees: yes, in §§3–5. Status quo: written, but §5's is not A1's (F3) |
| Review 2 F1 (rule 11 ranks by another e; note 99 open) | Yes: not used as the objective (§2) |
| Review 2 F2 ((S) among A4-tie options) | Yes: §3 separates it by its own draft. §4's draft still lists (S) as an option of a question posed "under an ordered pick" (S5) |
| Review 2 F4 (readings below (H₂); content-sized) | (H₂¹) added; the content-sized row removed; the reason given in §5 is S3 |
| Review 1 S1, review 2 process note (draft) | Yes: four drafts, each replayed identically |
| Review 1 S2, S3; review 2 S1, S2, S3 | Yes |

## Minor (side)

- **S1.** §1: "Each reading's legal set contains the one above it, except that (H₂¹) and (H₂) both
  sit inside (H₃)." (H₂) does contain (H₂¹). The pair that is not nested is (H⁻ₓ) and (H⁻_b): (H⁻_b)
  lacks the cross reuse (H⁻ₓ) allows (both sit inside (H)), and (S) is not a set of port functions.
- **S2.** §5: information rises strictly "at every context with a populated `*` port". (H*) exceeds
  (H) at 1,040 of the 1,086 such bank contexts, not all (check 3); and (H*_r) equals (H*) wherever r
  ≥ n_s. Say "wherever the menu grows", as the draft does.
- **S3.** §5 sets aside a content-sized length limit because "Note 69 §4 rule 1 forbids an offer that
  depends on [the traces]". Rule 1 is about offers at a state ("No offer depends on the traces or on
  which method is alive"); a published constant in the pick law is part of "the template's pick and
  drop law", and §3 itself chooses a convention from trace measurements. The A2 exit stands for the
  other reason the note gives (no source fixes a value); this one should go or be argued.
- **S4.** §4 step 1: "Every option keeps the trace step's binding and wrong alternatives at every
  context, so none drops a required option". The required detectors are not named (review 1 F1 said
  they would need a source). Only (H)'s feasibility is needed, and it follows from (H) containing
  every sort-respecting port function; say that instead.
- **S5.** §4's record and `pick-fixed-ports.json` decide a question posed "under an ordered pick" but
  list (S) as an option and as the status quo. After §3 that option is outside the question. §5's
  restart (the size bound) has no draft; `ask.py` would store its A1 before A2's exit, as review 2's
  process note asked for the restart.

## Checked (holds)

- Every figure the note states reproduces (Method), and the four drafts replay through `ask.py`
  byte for byte with the exits the note states.
- §3's separation of set from ordered by rule 7(a) and note 38 §1 holds on the measured steps, and
  fits A4's second exit; its draft has the two options and the free guarantee.
- (H) contains every other option of §4 and is above none at any bank context (check 1), so whatever
  F1 settles for the price, no narrower option has more information; and the decision's grade 4 legal
  set (every sort-respecting port function at single-input and bounded ports) is the same whichever
  of (H⁻_b) and (H) is named.
- The free guarantees of §§3–5 hold on the bank (rule 8's least e 0.5 under every reading, the same
  feasible templates, no refusal beyond 1.917).
- §6 describes what runs as it runs: `translation.json`'s `refused` holds the 1.917 only.
- `bindings.py`'s change removes the declared default and is outside the kernel and the pipeline's
  inputs.

## Handed on

- None beyond note 104 §6's own hand-on to the translate stage.
