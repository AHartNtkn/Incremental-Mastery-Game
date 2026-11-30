# 100. Counting binding alternatives in grade 4's evidence

**Status:** research (Claude, grade 4 thread, 2026-11-30); round 2, after reviews 1 and 2 failed round 1. Governs: note 69 §4 rule 4 at grade 4's translate, certify, rank and record stages; grade 4's `ports` pick law (§7.18 rule 6); note 99 §4 step 1. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 69 §4 rule 4 says the m and a of G14, the guess rate and e (§7.18 rules
8, 9, 11) count the binding alternatives as well as the responses. Grade 4's evidence counts
responses only (note 99 §2). What is a binding under grade 4's `ports` law, what is the count at one
context, and how large is the change?

## 1. How large it is (bounds, measured at the trace step's arity on one trace)

The figures below are measured on every bank trace step whose selected template's law picks
`ports` (option-drop, number-board and every field), at record c4f4fbd5. The display at a step is
the givens, the earlier steps' results on that trace, and the components of either that some step
of the problem reads (§2 item 1). The binding's length is fixed at the trace step's own number of
inputs, and the accepted bindings are those of the same trace's enabled steps of the type. §§2–3
count every length the law allows and the enabled steps of every alive method, so the b below is a
lower bound on §3's, and the "a < b" rows can overstate where several methods are alive (reviews 1
F6, 2).

| | contexts |
|---|---|
| contexts of the 176 types with a `ports` law | 5,329 |
| a < b, a carrier allowed in several ports (ordered, or as multisets) | 4,945 |
| a < b, distinct carriers, ordered | 4,948 |
| a < b, distinct carriers, as sets | 4,736 |
| too many assignments to enumerate (more than 400,000) | 98 to 105 |

13 types have a = b at every bank context under these bounds. They include `ang.full_turn`,
`ang.straight`, `unit.area` and `unit.perimeter`.

Bank trace steps that bind one carrier to two ports (an input list naming one carrier twice):
183 over all traces, in six types. Two of them have `one` laws under their selected templates
(`card.put` on card-drop, `pv.all_zero` on tile-to-cell), where the pick binds one carrier and the
question does not arise. The other 147 are in four `ports` types: `add.fact` (number-board),
`frac.decide_same`, `frac.cmp_like` and `frac.via_numerators` (option-drop) (reviews 1 F3, 2 F2).

Of the 176 `ports` types, 45 have a signature with an unbounded `<sort>*` token (review 1 F7).

So rule 4 is not a correction at the margins. It changes e for most types that a field, a board
or an option set serves, and only for those.

## 2. What the texts settle

1. **The display.** Rule 1: offers are computed from the display, never from the traces. The
   carriers are what the compiler lays out: each given, each product, and each component a step
   reads (compile.ts, "a component a step reads is laid out on its own carrier"). At a context, the
   display holds the givens and the route's earlier products.
2. **The accepted acts.** Rule 2: an act is correct exactly when its binding and response equal an
   enabled step of a method still alive. So a counts, over the enabled steps of the type on every
   method whose steps so far agree with the route, the pairs of that step's binding with a response
   the step accepts: its result, or for a check type the responses its stated runs accept
   (`translate.accepted_in`; decision "Grade 4 counts a check type's accepted field responses over
   the whole field, from stated accepted runs") (review 1 F4). At a certified instance the methods
   are `solve_all`'s.
3. **A binding is an ordered assignment of carriers to the input occurrences.** The pick law is an
   instrument convention, published under §7.18 rule 6 (review 2 F5). Its recorded text, "one
   visible carrier per input port ... picked as one group", does not say whether the group carries
   order or may hold a carrier twice. §7.18 rule 7(a) does: a candidate commit passes only if "the
   picked and dropped carriers (or the field's bound objects) decode to the step's input
   occurrences". Weighing the readings against it:
   - (O) an ordered group, each carrier filling the next occurrence, a carrier allowed in several:
     every act decodes to one assignment of carriers to occurrences.
   - (M) a multiset, (S) a set of distinct carriers, and (S′) a set whose carriers cover the
     occurrences, each used at least once (review 1 F3): a group of two carriers of one sort at two
     ports of that sort decodes to two assignments, so it does not decode to the step's
     occurrences. At `MCAS-2024-12b` s3 (`div.fact`, inputs `[step:s1#0, step:s1#1]`) the two
     assignments are the two divisions, and only (O) tells them apart (review 2 F4). (S) further
     cannot decode `{d}` to the occurrences `[d, d]`, so rule 7(d) would refuse the four `ports`
     types above.
   So rule 7(a) admits (O) only. The law's text is to be amended to say it: the group is ordered,
   each carrier fills the next input occurrence, and a carrier may be picked again.
4. **How long a group is.** A signature token `<sort>*` takes one or more inputs (construct.py's
   grammar), and rule 1 makes legal every binding the law and the sorts allow. Under (O) a carrier
   may repeat, so without a limit the groups at a `*` port are infinite and m is not a count
   (reviews 1 F2, 2 F3). Two limits are possible:
   - the trace step's own number of inputs. Rule 1 excludes it: "No offer depends on the traces."
   - a published limit on the group's length. §7.18 rule 6 and the resolution of problem 38 have
     the conventions "publish ... any limits ε, N or d before generating candidates", shared across
     families and holding no list of types. Grade 4 already sources such a limit from the bank: a
     number field's `DIGITS` = 7 is the bank's longest numeral. The same source gives the group's
     limit: the longest input list of any `ports` step in the bank, 12 (`ans.state`,
     `GEN-factors_story-test.ends_0_or_5` s73).
   So the conventions publish `pick_limit` = 12, and a group holds 1 to 12 carriers.

Items 1, 2 and 4 are the rules' and grammar's text; item 3 is rule 7(a)'s. None is left to choose,
so no research ask is needed for them. A review that finds rule 7(a) admits a second reading
reopens item 3 as a decision for research-asks.md A1.

## 3. The count

At one context, with B the legal bindings (ordered groups of 1 to `pick_limit` display carriers
whose values `construct.fits` accepts) and L the template's language:

- m = |B| · |L| (every binding comes with every response, rule 1; L does not depend on the
  binding for option-drop, number-board or a field);
- a = item 2's count;
- rule 8's e = 1 − a/m under the blind law.

The ranking e is note 78 rule 4's where |R_T| ≥ 2 and note 98's switch does not apply: L is
restricted to the responses in R_T, so e = 1 − a_W/(|B|·|W|), with a_W the accepted pairs whose
response is in W. Where |R_T| = 1, the ranking is note 99's question, evaluated on this count
(review 1 F5).

A context whose only legal binding is the trace step's counts as now (rule 4's last sentence).

Grade 4's sorts are disjoint, so |B| is counted by sort without enumerating groups: with n_s
display carriers of each sort, the number of sequences of length 1 to `pick_limit` that fit some
signature is a sum over the signatures' sort patterns, computed by dynamic programming over the
signatures as automata on sorts.

## 4. The status quo, from the code (reviews 1 F1, 2 F1)

- **The record** counts responses only, no bindings (`tools/translate.py` `candidates`).
- **The renderer** picks grade 4's operand group as a set: `ItemView.tsx` orders the pick only
  where a law drops among `operands` (Book I's), and grade 4 has none, so the selection toggles and
  a commit is matched by `sameSet`. That is (S): grade 4's items cannot commit the 147 `ports` steps
  that bind one carrier twice today.
- **Book I's** operand group is ordered, (O).

## 5. Where it lands

- `tools/translate.py`: the conventions publish (O) in the law's text and `pick_limit`; the contexts
  carry the display and the alive methods' enabled steps; `candidates` multiplies m by |B| and
  counts a over the accepted bindings for every `ports` template.
- `tools/certify.py`, `tools/rank.py` (the copy proof is slot-fill's, a `one` law, so unchanged),
  `tools/record.py`: read the counts through `candidates`; certify is rerun.
- `procedure/check.py` reproduces m and a; procedure-p changes it to count bindings the same way.
- The item compiler: grade 4's pick becomes ordered with repetition (ItemView), so the 147 steps can
  be committed.

Then note 99 §4 step 2: evaluate its options 1 to 3 on that record.
