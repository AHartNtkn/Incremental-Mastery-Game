# Theory review 27 of note 98: ranking evidence where every in-range response is correct (round 15, reviewer T)

**Reviewer:** thread "Review note 98 round 15 (reviewer T)", one of the two
independent readers of round 15 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note (note 96, note 92 C2)").
Generalist reading (note 97: GG stands). I did not open reviews 9–26 of
this note or the other reader's review. I saw review subjects in
`git log` and the review labels the note's own status line cites, and I
read the diff from the previous revision (`10733a8`) to `ebf024e3` to
find what round 15 changed. I reviewed the whole note, not only that diff.

**Reviewed:** [note 98](../../theory/98-ranking-degenerate-contexts-resolution.md)
in full at `ebf024e3`.

**Checked against:**
- note 78 §2, §5 (rules 1–3), §6, §7.1, §7.2 in full, and rules 4–5;
- note 91 §§1–5 in full;
- note 69 §4 rules 1–5 and §5;
- note 80 §3 and §3.1 (rule 6), and note 15 §7.18 rule 11 with its
  amendments (i)–(vi);
- note 99's index row; decision 2026-11-30 "Grade 4's record refuses a
  type with no feasible template and its families, and selects over the
  rest";
- grade 4 at `ebf024e3`: `tools/catalog.py` (`OtherRectangle.solve`,
  `solve_all`; the four `choose_checked` callers), `tools/teacher.py`
  (`choose_checked`), `tools/record.py` (`_route_bound`), `tools/rank.py`
  (`r_t`), and `translation.json` at `53b6114d` and `ebf024e3`.

## Question

Do the note's claims follow from its inputs, and does the text it cites
(notably notes 78, 91, 69, 99) give the rule it proposes?

## Verdict

Not accepted.

## Findings on the question

- **TT1. A line of §1 opens with ">", so the rendered note turns "ranking
  e > 0" into "ranking e", followed by a block quote that starts "0, no
  zero)".**
  - Source line 55 at `ebf024e3` is `> 0, no zero) or item and production
    disagree, an obstruction (note 69`. It continues the sentence "rule
    8's e about 1 − 10⁻⁷, ranking e" on line 54.
  - In CommonMark and GFM a block quote may interrupt a paragraph (spec
    §5.1), so the ">" is read as a quote marker and dropped. The note then
    reads "… ranking e" and a separate quoted block "0, no zero) or item
    and production disagree, … the record's witness …", which runs to the
    end of that paragraph.
  - The claim is that `cnt.choose`'s ranking e is positive by the item's
    verdict. The rendered text reads as ranking e 0, the opposite.
    The quoted block also looks like quoted source text, which it is not;
    §3 uses the same markup for its verbatim note 78 quotation.
  - The line has been there since `591880f`, so it is not new in round
    15, but it is in the text under review. I did not render the page: this
    session has no Markdown renderer, and installing one was refused. The
    reading rests on the spec rule.
  - Fix: rewrap so that no line of prose starts with ">" (for example,
    "ranking e > 0, no zero" on one line).
- **TT2. §5 cites "note 80 rule (iv)". Note 80 has no rule (iv). The rule
  meant is note 80's Rule 6, which note 15 §7.18 rule 11 carries as
  amendment (iv).**
  - The (b) clause added in round 15 says "eligibility read, where note 80
    rule (iv) compares ranking e, under rule 4's law before any switch".
  - Note 80 labels the rule "Rule 6" (§3.1, twice). The string "(iv)" does
    not occur in note 80. The label (iv) is the one note 15 gives that
    amendment under §7.18 rule 11 ("*Amended by note 80 … (iv) a drag
    template is infeasible where another drag with the same drag count
    and ranking e no worse …*").
  - `tools/record.py` and `docs/decisions.md` both say "note 80 rule 6".
  - Someone who follows the citation into note 80 does not find the label.
    The substance holds: Rule 6 is the one eligibility rule in notes 78 and
    80 that compares ranking e. (Note 78 rule 2 compares "e" as a
    feasibility criterion, and rule 4 changes only rule 11's "largest least
    e", so rule 2's e is rule 8's.) The clause's reasoning is sound: (b)
    asks whether rule 4's law pins every build, so eligibility is read
    under that law.
  - Fix: "note 80 rule 6 (§7.18 rule 11, amendment (iv))", or either label
    with its source named.

Both findings are about how the note's text renders and cites. Neither
changes the argument, the rule of §5, or what it changes on grade 4.

## What I checked and found sound (not findings)

- **Round 15's new claim in §1 holds.** In `OtherRectangle.solve` every
  `fac.pick_side` step is followed by `test.divides` [A, K] or by
  `divide(t, A, K, …)`. `fac.pick_side` is written nowhere else.
  `choose_checked` always calls `compare(n)`. Its four callers (catalog
  lines 1563, 1580, 1596, 1689) each build comparisons whose inputs
  include n (`frac.cmp_like` or `compare_big`). `cnt.choose` is written
  nowhere else.
- **The quotation from the record decision is exact**: "where its check
  accepts more than one value at a commit whose product a later step
  reads". The decision names both types on the current bank.
- **record.py's witnesses.** I ran `_route_bound(contexts())` on the bank
  at `ebf024e3`. It returns both types: `cnt.choose` (9,999,999 values
  accepted at MCAS-2024-28b s5) and `fac.pick_side` (8 values at
  MCAS-2024-12c s4). `translation.json` at `ebf024e3` has no `refused`
  key, as the note says of `07e35cc1`. "Both types are recorded so" is
  true of what `record.py` computes, but not yet of a stored record. The
  next sentence says so, though a reader can stumble on the tense. This is
  a wording remark, not a finding.
- **The table**, at `53b6114d`: card-drop has e 0 and e_declared 0.5, and
  the number field 0.888888 and 0.999999, for both card types.
  `fac.pick_side`'s board is ineligible ("e = 0 under rule 8's declared
  law"), and its field has e 0 and e_declared 0.999999. `cnt.choose` has
  e 0 and e_declared 0.999956.
- **"1 − 1/3".** `rank.r_t()` gives R_T(`fac.pick_side`) = {2, 3, 4}.
- **"No type with |R_T| ≥ 2 has a template meeting the range condition"
  (§§1, 2, 4).** A template meeting the condition at a required context
  has least ranking e 0. At both `53b6114d` and `ebf024e3`, the only
  eligible candidates with ranking e 0 are the two card-drops,
  `cnt.choose`'s field and `fac.pick_side`'s field. §§1–2 dispose of each
  of them, so the claim covers the whole record.
- **§3's quotation of note 78 §7.2 is verbatim**, whitespace aside. The
  three links and the "So" read as the note says.
- **Note 91 §2 and §5 rules 4–5** give §2's definition of a free commit
  (every legal act correct by the item's verdict, the route going on,
  one legal binding, certified over Θ). Note 91 §2 is where "obstruction
  (note 69 §5)" comes from. Note 69 §5 lists the missing evaluator but
  does not use the word, and the note attributes it correctly.
- **Note 69 §4 rules 1, 2 and 4** say what §2 uses them for: bindings
  offered from the display under the template's law, the verdict from
  alive methods, and counts including binding alternatives.
- **§§5–6 on grade 4.** Condition (a) fails for every |R_T| ≥ 2 type.
  For the card types (b) fails too: the field is selectable at 0.888888.
  The rule changes nothing on the record.

## Handed on

None.
