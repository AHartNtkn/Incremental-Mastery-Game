# Theory review 2 of note 99: ranking a one-result type with several bindings (round 1, reader A)

**Verdict: fail (V1, V2, V3; V4 is minor).** The note's core step holds:
at a context with more than one legal binding, knowing the one value of
R_T is not knowing the answer, and rule 4's e there is 1 − a/b > 0. But
the note says the pick and drop law is not yet data, which it is; it
measures three of grade 4's eleven |R_T| = 1 types and counts bindings
per occurrence rather than per template's law; and it evaluates option 2
against §7.2's reason without the consequence that §7.2's "So" follows.

- **Reviewer:** thread "Review note 99 round 1 (reviewer A)", one of the
  two independent readers of round 1 (decision 2026-11-30 "Two
  independent reviewers read each review round of a theory note"). The
  procedure followed is that decision with decision 2026-11-30 "Reviews
  run until clean" and note 97's GG (two generalist readers).
- **Not read:** the other reader's review of this round, and reviews 19
  and 20 of note 98. When I pulled to take a number, after V1 to V3 below
  were found and checked, I saw in `git log` that note 98 was revised to
  round 11 (`c734e5ec`) and the subject line of review 19. I have not
  opened either file. V3 was found from note 78 §7.2's text before that
  pull. Reader B's review was pushed while I pushed this one, so this one
  is review 2. I saw only its commit subject, after this review was
  written and committed, and have not opened the file.
- **Reviewed:** [note 99](../../theory/99-ranking-one-result-many-bindings-resolution.md)
  at `1913ab41`.
- **Declared question:** do the note's claims follow from its inputs, and
  does the text it cites (notes 78, 98, 91, 69) give the rule it
  proposes?
- **Method:**
  - I read note 78 §5 and §7 (rules 4 and 5, §7.1, §7.2), note 98 at
    `1913ab41` in full, note 91 §§1–5, and note 69 §§4–5.
  - I read decisions 2026-11-26 "Grade 4's productions declare their port
    sorts" and "Compiled items carry their instrument; one renderer draws
    every published template".
  - I read grade 4's published conventions (`tools/translate.py`
    `law_grammar` and `laws`; `translation.json` at `1913ab41`,
    `conventions` and `candidates.types`).
  - I took R_T from the 108 certificates' `results` (the union of their
    intervals).
  - I counted legal bindings on every bank trace step of each |R_T| = 1
    type. The visible carriers are the givens and earlier step results,
    with list results split into `#i`. I counted the input-sized sets of
    them that satisfy `construct.fits` under `productions.PORTS` (the
    `ports` law). Counted as unordered groups (the law says "picked as one
    group"), this reproduces the note's 95 of 96 for its three types.
    Counted as ordered port assignments, all 96 are multi-binding. Neither
    count changes a finding.

## Checked (holds)

- **The 96 occurrences.** `sub.self` 88, `div.self` 4 and `frac.as_whole` 4
  make 96. Under the `ports` law, 95 have more than one legal binding (the
  exception is `NYSTP-2026-37`, trace 1, s3).
- **Option 1's evaluation, as arithmetic.** At a context with b legal
  bindings, |R_T| = 1 and a correct bindings, the law that is uniform over
  (binding, value) gives g = a/b. So e_h = 1 − a/b, which is above 0 when
  a < b (note 69 §4 rules 2 and 4).
- **Option 2's step at a one-binding context.** Suppose a context has one
  legal binding (the trace's) and its commit is required under the
  template. Then the template's one act with the one value is accepted,
  e_h = 0 under rule 4, and the template's least is 0. This is note 98
  §4's argument, and it carries over.
- **§4's conclusion that grade 4's selection is unchanged.** Criterion 2
  (most drags) comes before e, and e* is pinned at 0 by card-drop (note
  98 §6). This holds under V1 to V3 too.

## Findings

**V1. The pick and drop law is recorded as data, so the note's stated
blocker and its interim reading of note 69 are wrong.**

- §1 says "the drag templates' pick law is still prose". It says note 69
  §5 lists the law "as an input the translate stage owes". §4 says
  counting bindings "needs the pick and drop law as data".
- Grade 4 has recorded the law as data since 2026-11-26. Decision
  2026-11-26 "Grade 4's productions declare their port sorts" says:
  "translate.py's published conventions state each template's pick and
  drop law as data (`laws`, read by `law_grammar`), as note 69 §5's third
  input requires".
- `translation.json` at `1913ab41` carries `conventions.laws` for every
  template. Decision 2026-11-26 "Compiled items carry their instrument"
  copies those laws into the items. The prose `drag_templates.*.pick`
  entries that the note quotes are still there beside them.
- Port sorts are recorded too (`productions.PORTS`). The item's verdict
  (note 69 §4 rule 2) needs only the traces, not a production evaluator.
  So m and a over bindings can be counted from the record now.
- What is true is narrower. Grade 4's rank and record stages do not count
  bindings (`tools/rank.py` and `tools/record.py` never read `laws` or
  `PORTS`). That is a gap against note 69 §4 rule 4 in the rank stage,
  not an input that is still owed.
- §1 also says "until it exists, every context counts as note 69 §4 rule
  4's last sentence says". That sentence ("a context whose only legal
  binding is the trace step's counts as it does now") covers contexts
  that do have one binding. It does not tell anyone to count a
  multi-binding context as one-binding while an input is missing. For
  that interim, note 69 §5 has the compiler refuse and the gates report
  a residual. So §4's "Until then every grade 4 context counts as one
  binding, and the rule gives §7.2's result unchanged" describes the
  stage's current behaviour. It is not a reading the cited text gives.
- **For a pass:**
  - Correct §1 and §4: the law and the sorts are recorded.
  - State the rank stage's not counting bindings as a gap against note 69
    §4 rule 4, handed to that stage's owner.
  - Drop the attribution of the interim to note 69 §4 rule 4's last
    sentence.

**V2. Grade 4 has eleven |R_T| = 1 types, not three. Legal bindings are
per template, so the note's account of what changes is incomplete.**

- §1 says "`sub.self`, `div.self` and `frac.as_whole` have |R_T| = 1".
  §4 says the rule "would rank the templates of `sub.self`, `div.self`
  and `frac.as_whole` under rule 4".
- The certificates' `results` give eleven types with one value. Besides
  those three, they are `pv.all_zero`, `pv.zero_out`, `pv.unit_product`,
  `pv.units_in`, `dec.in_units`, `ang.straight`, `ang.full_turn` and
  `geo.side_count`. These are note 78's eleven.
- Under the `ports` law, these types also have multi-binding contexts:
  - `pv.zero_out` 97 of 97;
  - `pv.all_zero` 79 of 79;
  - `geo.side_count` 19 of 21;
  - `pv.unit_product` 10 of 10;
  - `pv.units_in` 2 of 2;
  - `dec.in_units` 1 of 1.
  
  Over all eleven types, 303 of 312 occurrences are multi-binding.
  `ang.straight` and `ang.full_turn` have none.
- Legality is per template. Note 69 §4 rule 1 says a binding is legal
  when "the template's pick and drop law and the ports' declared sorts
  allow it". §1 counts per occurrence, by "another numeric carrier on the
  display". That count is the `ports` law's (number-field, number-board,
  option-drop). It is not the count for templates whose law binds `one`.
- The difference matters on grade 4's record. `pv.zero_out` and
  `pv.all_zero` each have an eligible `tile-to-cell` (law: pick `one`
  tray tile, drop on "the empty chart-cell of a product, which names the
  step"). Its binding of the step's inputs is fixed by the cell, so every
  context has one binding. Its tray offers 0 to 9, so its commit is
  required. The two templates then fall under different laws:
  - Under the proposed rule, `tile-to-cell` switches to rule 8's law (e
    0.9 on the record).
  - `number-field` keeps rule 4, with e = least of 1 − a/b over its
    multi-binding contexts.
  
  §4 reports neither type. It also does not report that the rule splits
  one type's templates between the two laws.
- **For a pass:** restate §1 and §4 over the eleven types, with bindings
  counted under each template's recorded law, and say what the rule does
  to each type's templates.

**V3. §7.2 is read for its reason only. The clause its "So" follows,
that the criterion would stop separating, is left out. Option 2's switch
of a single template is evaluated against the reason alone.**

- Note 78 §7.2 reads: "A blind responder who knew it would have the
  skill, and every template's ranking e would be 0. Under rule 11's
  'largest least e over required contexts', that would give every grade 4
  build a least ranking e of 0, and the criterion would stop separating
  anything. So for these types the ranking uses rule 8's declared law
  unchanged."
- The note's question quotes "knowing the range is knowing the answer …
  every template's ranking e would be 0". It drops the sentence about
  separation. Its options are then judged on whether "knowing R_T is
  knowing the answer" holds at a context. On that basis, option 2 is
  called "note 78's own reason applied to the cases it reaches".
- With bindings counted per template (V2), the two parts of §7.2 come
  apart within one type. Take `pv.zero_out`:
  - `tile-to-cell` is at 0 under rule 4 at every context.
  - `number-field` is above 0 at every context.
  - So "every template's ranking e would be 0" is false for the type, and
    a build that takes `number-field` is not pinned at 0 by it.
  - Option 2 still switches `tile-to-cell`. That switch keeps rule 4 from
    marking `tile-to-cell` below `number-field` on the functional foils
    rule 4 counts.
- §7.2's full text supports a switch where the whole type's templates go
  to 0 and the criterion stops separating. There is a further option:
  switch only when both the reason and the consequence hold (for
  example, a type whose every eligible template has a required
  one-binding context). The note does not evaluate it. So its claim that
  "the derivation decides … (research-asks.md A4)" is not shown.
- **For a pass:**
  - Quote §7.2 with the separation sentence.
  - Evaluate option 2 against the option that requires reason and
    consequence together, on a type whose templates split (V2).
  - Show that the derivation decides between them, or send the remaining
    unknown as an ask.

**V4 (minor). The rule's relation to note 98 §5 is not stated.**

- §3 rewrites rule 4 "for every type", with the law over (binding,
  response) pairs, "with note 98 §5". At `1913ab41`, note 98 §5 still says
  that the switched template is ranked "like a template of a type with
  |R_T| = 1", meaning §7.2 as written. That is the clause this note
  changes.
- If both notes are adopted, two live texts of rule 4 disagree on
  |R_T| = 1. CLAUDE.md says "never leave two live versions".
- Note 98 has also been revised since `1913ab41` (round 11, `c734e5ec`).
  "Note 98 §5's rule with '|R_T| ≥ 2' dropped" may no longer name the rule
  the note means. I have not read the revision, so this is not a finding
  on its content.
- **For a pass:** say which text governs, and cite note 98 §5 at a
  stated commit, or restate the rule in full.

## Handed on

- **Note 69 §5's third input.** Its text still lists the pick and drop law
  as owed. Only the first bullet carries a dated note that the
  declaration exists. This is for the owner of note 69 (item compiler,
  with the subject threads). It is not a finding on note 99's question.
