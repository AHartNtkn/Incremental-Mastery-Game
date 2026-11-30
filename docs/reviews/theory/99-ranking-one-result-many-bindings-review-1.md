# Theory review 1 of note 99: ranking a one-result type with several legal bindings (round 1, reader B)

**Reviewer:** thread "Review note 99 round 1 (reviewer B)", one of the two
independent readers of round 1 (decision 2026-11-30 "Two independent
reviewers read each review round of a theory note (note 96, note 92 C2)").
Generalist reading (note 97: GG stands). I have not read the other
reader's review. While pulling to take a number I saw the commit subjects
of note 98's reviews 19 and 20 and its round 11 in `git log`. I did not open
those files. V4 below covers a point that review 19's subject raises about
note 98. I had marked the sentence from note 78 §7.2 while reading, and I
checked V4 on note 99's own text and grade 4's record.

**Reviewed:** [note 99](../../theory/99-ranking-one-result-many-bindings-resolution.md)
in full at `1913ab41`.

**Checked against:**
- note 78 §7.1, §7.2 (in full) and rules 4–5;
- note 98 at `1913ab41` (§§2, 4, 5, 6, 7);
- note 91 §§1–2 and §5 rules 1–5;
- note 69 §4 rules 1, 2 and 4, and §5;
- decisions "Productions declare their port sorts as data (note 69 §5)"
  and the grade 4 decision that declares `laws` and `law_grammar`
  (`docs/decisions.md` line 1962);
- grade 4's `translation.json` (`conventions.laws`,
  `candidates.types`), `productions.py` (`PORTS`, `SORTS`),
  `tools/rank.py` (`r_t`) and the 296 bank files, all at `1913ab41`.

## Question

Do the note's claims follow from its inputs, and does the text it cites
(notes 78, 98, 91, 69) give the rule it proposes?

## Verdict

Not accepted.

## Findings on the question

- **V1. |R_T| = 1 covers eleven types, not three. The note measures three
  and says the rule changes only those three.**
  - §1 names `sub.self`, `div.self` and `frac.as_whole`.
  - §4 says that once bindings are counted, "the rule would rank the
    templates of `sub.self`, `div.self` and `frac.as_whole` under rule 4".
  - R_T from the certificates (`rank.r_t()` at `1913ab41`) has eleven
    types with one value. Besides those three, they are `pv.all_zero`,
    `pv.zero_out`, `pv.unit_product`, `pv.units_in`, `dec.in_units`,
    `geo.side_count`, `ang.straight` and `ang.full_turn`. This is the
    same list as note 78's table.
  - Each of the eleven has a `number-field` candidate on the record. That
    template's law is `pick.binds: ports` (`conventions.laws`).
  - **Method.** For every bank occurrence of each type, I counted the
    unordered groups of distinct visible carriers that fit the
    production's ports (`construct.fits` with grade 4's
    `PORTS`/`SORTS`). The visible carriers are the givens and the earlier
    products, with each component of a list as one carrier.
  - **Check of the method.** It reproduces the note's own count:
    `sub.self` 88 of 88, `div.self` 4 of 4 and `frac.as_whole` 3 of 4
    occurrences have more than one legal binding, so 95 of 96.
  - **The other eight types,** occurrences with more than one legal
    binding:

    | Type | Occurrences with more than one binding |
    |---|---|
    | `pv.zero_out` | 97 of 97 |
    | `pv.all_zero` | 79 of 79 |
    | `geo.side_count` | 19 of 21 |
    | `pv.unit_product` | 10 of 10 |
    | `pv.units_in` | 2 of 2 |
    | `dec.in_units` | 1 of 1 |
    | `ang.straight` | 0 of 3 |
    | `ang.full_turn` | 0 of 3 |

  - So the question as the note poses it in its first paragraph
    ("Does a |R_T| = 1 type keep rule 8's law at those contexts?")
    reaches at least nine types. §1's measurement and §4's account of
    what changes leave out six of them.
  - **For a pass:** measure all eleven types, and restate §4's list of
    the types and templates that move to rule 4.

- **V2. The inputs §§1 and 4 say are missing are on the record. The
  stopgap they describe is not what note 69 §4 rule 4 says.**
  - §1 says the drag templates' pick law "is still prose" and is owed
    under note 69 §5. §4 says counting bindings "needs the pick and drop
    law as data and the legal bindings from the productions' port sorts
    (note 69 §5)".
  - At `1913ab41`, `translation.json` has `conventions.laws`, a pick and
    drop law per template (for example `number-field`: `binds: ports`,
    `state: any`; `card-drop`: `binds: one`, `state: unplaced`). It also
    has `conventions.law_grammar`, which defines them.
  - The decision at `docs/decisions.md` line 1962 says these state "each
    template's pick and drop law as data … as note 69 §5's third input
    requires". Port sorts exist too, under decision "Productions declare
    their port sorts as data".
  - The prose `pick` strings the note quotes are the older
    `drag_templates` field, which still sits beside the laws.
  - So the inputs exist. What is missing is a rank or record stage that
    counts bindings: `tools/rank.py` and `tools/record.py` count
    responses only.
  - §1 also says that until then "every context counts as note 69 §4
    rule 4's last sentence says". That sentence covers only "a context
    whose only legal binding is the trace step's". It does not let a
    context with several legal bindings count as one binding while a
    tool is pending.
  - Read correctly, the record as it stands departs from note 69 §4
    rule 4 at the 95 occurrences (and, per V1, at the others). Note 69
    §5 handles such a gap by stating a residual, not by reading it as the
    rule.
  - §4's sentence that, until bindings are counted, "the rule gives
    §7.2's result unchanged" describes the tool's gap. It is not the
    rule's result.
  - **For a pass:** say what is actually owed (the rank and record
    stages counting bindings over the existing `laws` and `PORTS`), and
    state the interim as a residual, not as note 69's rule.

- **V3. "It does not change grade 4's selection" (§4) does not follow
  once bindings are counted.**
  - The sentence rests on note 98 §6's pin: card-drop's least ranking e
    is 0, so e* = 0. That pin was computed with responses only.
  - Card-drop's law is `binds: one, state: unplaced`, one visible
    unplaced carrier of the first port's sort (`number*` for
    `card.largest_left`).
  - With bindings counted, any such carrier whose value is in R_T ([1, 9] for
    `card.largest_left`, [0, 8] for `card.smallest_left`) is an act in W_h.
    Picking any carrier other than the right card is a
    wrong act.
  - **Measured on the bank** (taking every visible number carrier as
    unplaced, which may overcount):
    - `card.largest_left` has 1 context of 9 with a zero when responses
      alone are counted, and `card.smallest_left` has 2 of 8;
    - every one of those contexts has another carrier with a value in
      R_T on the display. Products alone are enough to show it, since
      cards may already be placed:
      - `GEN-round_cards-card.decide_places_free`, s32 (result 5), with
        products 1 (s2#4) and 9 (s11) visible;
      - `MCAS-2026-12c`, s31 (result 5), with product 3 (s2#3) visible;
      - `GEN-round_cards-card.decide_too_small`, s21 (result 7), with
        product 1 (s2#2) visible.
  - So in the regime that §4's sentence is about, the card types' zero
    is not established by note 98 §6. Whether e* stays at 0 is not
    determined by the inputs the note cites.
  - **For a pass:** either limit the claim to the record as it is (no
    bindings counted), or recompute card-drop's least with bindings
    counted, over Θ.

- **V4. §7.2 is quoted without the sentence its "So" rests on. The option
  that §7.2's full text gives is not evaluated, and on grade 4 it differs
  from option 2.**
  - **What §7.2 says.** Its reason runs: knowing the range is knowing the
    answer, so "every template's ranking e would be 0. Under rule 11's
    'largest least e over required contexts', that would give every
    grade 4 build a least ranking e of 0, and the criterion would stop
    separating anything. So for these types the ranking uses rule 8's
    declared law unchanged."
  - **What the note quotes.** It quotes only up to "would be 0" (its
    question paragraph and §2). It treats a single template's zero at one
    context as enough for §7.2's consequence.
  - **What follows from the full text.** The switch rests on every
    template of the type ranking 0, because only then does the criterion
    stop separating. That gives a type-level option: switch where every
    template of the type has a required context at which its rule 4
    least is 0. The note's options 1–3 do not include it.
  - **Where it differs from option 2 on grade 4's record.** This depends
    on V1's types:
    - `pv.all_zero` and `pv.zero_out` each have a `tile-to-cell`
      candidate (`binds: one`, `state: tray`). That candidate picks a
      tile, and the drop on the product's cell names the step, so its
      operands have one binding. With R_T = {0}, its rule 4 least is 0.
    - Their `number-field` candidates bind ports, and 79 of 79 and 97 of
      97 occurrences have more than one legal binding. So the
      number-field's rule 4 e is 1 − a/b > 0 wherever there is a wrong
      binding.
    - **Option 2** switches `tile-to-cell` to rule 8 (0.9) and leaves the
      number field under rule 4.
    - **The type-level reading** switches neither. Rule 4's 0 on the tile
      then stands, with the field positive. That is the case §7.2's full
      text leaves to rule 4, because the criterion still separates.
  - **Consequence.** The derivation does not decide between these
    options as written, so §2's "the derivation decides … (research-asks.md
    A4)" is not shown.
  - **For a pass:** quote §7.2 in full, evaluate the type-level option
    against option 2, and settle it from the text or send it as an ask.

- **V5. The rule's gloss and option 1's premise say "one binding", but
  the condition is "every legal binding is correct".**
  - **The gloss.** §3 says a |R_T| = 1 type's "templates fall under the
    exception exactly when they have a required one-binding context".
    §3's rule sentence itself, "accepts every value of R_T on every
    legal binding", is right. For |R_T| = 1 it holds at a context
    exactly when a = b: every legal binding is an enabled step of an
    alive method (note 69 §4 rule 2). That includes contexts with
    b ≥ 2 where alive methods cover every legal binding. So
    "exactly when … one-binding" is not equivalent to it.
  - **Option 1's premise.** §2 states it as "the item accepts the value
    only on the trace's binding" (a = 1), then uses 1 − a/b with general
    a in the next clause.
  - §2 option 2 ("At a required one-binding context …") and §4 ("every
    template of a |R_T| = 1 type has a required one-binding context")
    inherit the same narrowing.
  - **For a pass:** state the exception for |R_T| = 1 as "a required
    context at which every legal binding is correct (one binding is the
    usual case)", and make option 1's premise a < b.

## Checked (holds)

- **Rule 4's e at a context with |R_T| = 1.** It is 1 − a/b under the law
  uniform over (binding, response in R_T) pairs. With one response, the
  acts are the b bindings and a of them are accepted (note 69 §4 rules 2
  and 4; note 98 §2's act definition).
- **A required one-binding context ranks 0 under rule 4.** Its one legal
  binding is the trace step's (stored steps fit their ports), so the one
  act is accepted. The commit is required under a `number-field`, since
  its language holds values outside R_T (note 91 §2, §5 rule 4).
- **Option 3 is set aside for the mixing of laws inside one template's
  minimum.** That is one of note 98 §4's two reasons, and it carries over
  unchanged.
- **The rule's main sentence (§3) reduces to note 98 §5 for |R_T| ≥ 2.**
  The free-commit carve-out ("required under it", note 91 §2) is
  inherited intact.

## Handed on

- `rank` (grade 4): `tools/rank.py` and `tools/record.py` do not count
  bindings, although `conventions.laws` and `PORTS` are on the record
  (V2). Note 69 §4 rule 4 applies to them now. This is the grade 4
  thread's owed work, not a finding on note 99's question.
