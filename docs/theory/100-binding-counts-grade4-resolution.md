# 100. Counting binding alternatives in grade 4's evidence

**Status:** research (Claude, grade 4 thread, 2026-11-30); in progress. Governs: note 69 §4 rule 4 at grade 4's translate, certify, rank and record stages; note 99 §4 step 1. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 69 §4 rule 4 says the m and a of G14, the guess rate and e (§7.18 rules
8, 9, 11) count the binding alternatives as well as the responses. Grade 4's evidence counts
responses only (note 99 §2). What, exactly, is the count at one context, and how large is the change?

## 1. How large it is

Measured on every bank trace step whose selected template's law picks `ports` (option-drop,
number-board and every field), at record c4f4fbd5. The visible carriers at a step are the givens,
the earlier steps' results, and the components of either that some step of the problem reads (the
item compiler lays a read component on its own carrier, `interfaces/src/engine/compile.ts`). A
binding fills each of the step's own number of input ports with one carrier, and is legal when
`construct.fits` accepts its values under `productions.PORTS`. The accepted bindings counted are
those of steps of the same type in the same trace that are enabled at that point (inputs shown, not
yet taken).

| | contexts |
|---|---|
| contexts of the 176 types with a `ports` law | 5,329 |
| more than one legal binding beyond the accepted ones (ordered, or as multisets) | 4,945 |
| the same, when one carrier may not fill two ports, ordered | 4,948 |
| the same, when one carrier may not fill two ports, as sets | 4,736 |
| trace steps that bind one carrier to two ports (6 types) | 138 |
| too many carriers to enumerate at the step's arity (more than 400,000 assignments) | 98 to 105 |

13 types have a = b at every bank context (multisets). They include `ang.full_turn`,
`ang.straight`, `unit.area` and `unit.perimeter`. Every other type's e rises at most of its contexts.
The `one` laws (slot-fill, card-drop, gap-drop, place-drop, tile-to-cell) pick the carrier that is
the response, or have it fixed by the cell, so for them the count is the response count already.

So rule 4 is not a correction at the margins. It changes e for nearly every type that a field,
a board or an option set serves, and only for those, which moves rule 11's ranking between the
`ports` templates and the `one` templates. Note 99's options cannot be evaluated until it is counted.

## 2. What the texts settle

1. **The display.** Rule 1: offers are computed from the display, never from the traces. The
   carriers are what the compiler lays out: each given, each product, and each component a step
   reads (compile.ts, "a component a step reads is laid out on its own carrier"). At a context in a
   trace, the display holds the givens and that route's earlier products.
2. **The accepted acts.** Rule 2: an act is correct exactly when its binding and response equal an
   enabled step of a method still alive. So a counts the bindings of every enabled step of the type
   on every method whose steps so far agree with the route, not only the trace's next step. At a
   certified instance the methods are `solve_all`'s.
3. **One carrier per port, as one group.** The recorded law (`law_grammar`, `pick.binds.ports`):
   "one visible carrier per input port ... picked as one group". This does not settle what a
   binding is. The bank has 138 trace steps of 6 types (`frac.decide_same`, `add.fact`,
   `frac.cmp_like`, `card.put`, `frac.via_numerators`, `pv.all_zero`) that bind one carrier to two
   ports (inputs `[given:d, given:d]`), so a binding cannot be a set of distinct carriers without
   refusing those steps. Three readings remain:
   - (O) an ordered assignment, a carrier per port, a carrier allowed in several ports;
   - (M) a multiset: a group in which a carrier may be picked more than once, with no order;
   - (S) a set of distinct carriers, under which those 138 steps have no legal binding (note 69
     §5's obstruction, so rule 7(d) refuses their types).
   (O) and (M) give the same contexts with a < b on the bank, and different b. Which reading the
   law means is a decision about the instrument, and the law is the translate stage's published
   convention (§7.18 rule 7). Its options are evaluated in §5 before anything is asked.
4. **How many ports.** A signature token `<sort>*` or `<sort>{lo,hi}` takes several inputs
   (construct.py's grammar). Rule 1 makes legal every binding the law and the declared sorts allow,
   so a variadic port admits every number of carriers its token allows, not only the trace step's.
   51 selected types have a variadic signature. Their b is counted by sort: with n_s visible
   carriers of sort s, the sets that fit a signature are counted without enumerating them.

Items 1, 2 and 4 are the rules' and the grammar's text. Item 3 is open.

## 3. The count

At one context, with B the legal bindings (under item 3's reading) and, for each, the template's language L:

- m = Σ over B of |L| (every binding comes with every response, rule 1);
- a = the number of (binding, response) pairs equal to an enabled step of an alive method;
- rule 8's e = 1 − a/m under the blind law; rule 4's ranking e keeps note 78 rule 4's restriction
  of L to the responses in R_T, so e = 1 − a/(|B|·|W|) where every binding shares W.

A context whose only legal binding is the trace step's counts as now (rule 4's last sentence).

## 4. Where it lands

- `tools/translate.py`: the contexts carry the display's carriers; `evidence` counts B for the
  `ports` laws and a over the alive methods' enabled steps.
- `tools/certify.py`, `tools/rank.py` (STATED and the proof for copy are `one`-law slot-fill, so
  unchanged), `tools/record.py`: read the counts through `evidence`.
- `procedure/check.py` reproduces m and a; procedure-p changes it to count bindings the same way,
  with a decision naming note 69 §4 rule 4.
- The certify run is redone (translate.py is its input).

Then note 99 §4 step 2: evaluate its options 1 to 3 on that record.

## 5. Item 3's options, evaluated (research-asks.md A4)

The counting is built with the reading as a parameter. Each of (O), (M) and (S) is run through
certify, rank and record, and the selections compared. The item as built today behaves as (O):
the operand group in ItemView is ordered, each click appends a carrier, a carrier can go in twice,
and compile.ts decodes the group in that order against the trace's ports (the item compiler's owner,
2026-11-30). That is how the code behaves, not a ruling on the law. If they select the same build, the reading
decides nothing that matters here and (O), which is how the compiler already names a step's
operands (`CompiledStep.inputs`, in input order), is recorded. If they differ, the decision goes to
the researchers as an ask built by `procedure/ask.py`, with the measured selections as its domain.
