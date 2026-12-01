# 69. Offers and wrong acts in compiled items

**Status:** resolution (Claude, 2026-11-26). The texts are settled below; the
compiler does not yet follow §4, and §5 names the inputs it waits on.
Governs: interfaces/src/engine/compile.ts (what a compiled item offers and what a wrong act does). Raised by
[item-compiler and gates review 1](../reviews/tools/item-compiler-and-gates-review-1.md) F3.

**The question.** A compiled item (note 56 §4, `compile.ts` at `f1c6a76`)
offers at each state only the steps of the stored methods still alive.
Each offer names one trace step, so its operands are fixed by the offer,
and it carries every response of the step's template. A wrong response
sets no product: a lesson refuses it, and a test records it in
`wrong` and shows nothing. Committing a step of one method also removes
the other methods' steps from the offers. Three texts bear on this:

- **T1**, resolution of problem 38 §3 test 2 and §7.18 rule 7(b): "Wrong
  acts must set the product they express and receive the registered error
  treatment. An offer that restricts required alternatives … fails."
- **T2**, §3 test 3 and §7.18 rule 7(c): "no guard leaving only the
  correct target". A guard "selecting the one correct target … discharges
  a decision even if every recorded success has the right commits."
- **T3**, §7.16 rule 11: "A route matching none [of the stored traces]
  fails until its method's trace is written and checked, or the interface
  refuses it."

Is the compiled item's offer set a restriction T1 and T2 forbid, or a
refusal T3 allows? And what must a wrong act do?

## 1. What the texts constrain

**The alternatives at a step.** §3 test 1 defines the act at a commit:
for a drag "the picked/dropped-on carriers must jointly carry the
operands", and for entry the field binds "the visible inputs". Test 2
tabulates "the player's alternatives … on each legal binding". So the
player's alternatives at a context are the pairs (binding, response). A
binding is a choice of visible carriers for the step type's input ports
that the template's pick and drop law allows. A response is a value of
the template's language. Choosing the operands is part of the act, not
something the interface supplies.

**When a restriction is a guard.** Test 3 places the line. "Private
checker evaluation may grade a response after it is made. Its value
cannot drive the offer or preview." An offer set is legitimate if it can
be computed from the public display and the instrument conventions
alone. It is a guard if computing it needs to know which act is correct.

**What T3 allows.** "The interface refuses it" sits in a rule about
routes, that is, about sequences of acts that succeed. A refusal is a
verdict on an act already made, the registered error treatment of T1.
T3 therefore allows an untraced method's acts to be offered and then
refused. It does not allow them to be withheld from the offers. Read the
other way, T3 would license any guard ("the interface refuses what no
trace does"), and T2's sentence on guards would be empty for every
compiled item. Two readings of one corpus in which one empties the other
are settled for the one that keeps both (CLAUDE.md, "How to settle", step
2): T3 permits refusal at the verdict, and T1 and T2 govern the offer.

## 2. The compiled item against these

1. **The operand binding is a guard.** The offer "commit step c3" fixes
   its operands to the trace step's inputs. Computing that set needs the
   traces, which are the checker's private knowledge, not the display.
   Wherever more than one binding is legal at a context, the item has
   done the binding for the player. This fails T2. It also fails T1,
   because the restricted alternatives are required ones.
2. **Withholding other methods' steps after a commit is a guard of the
   same kind.** Which steps remain is computed from which method the
   committed step belongs to.
3. **The response set is not a guard.** Every response of the template's
   language is offered at the bound step, and the language is the
   template's, published before candidates (§7.18 rule 6). This part
   conforms.
4. **A wrong response that sets no product fails T1.** In a test the act
   is kept but leaves nothing visible, so a later step cannot bind it.
   The player's next contexts are then not "contexts reached with an
   erroneous child return" (§3, first paragraph). In a lesson the
   refusal is the registered treatment, but T1 requires that the product
   be set first. The player sees what their act expressed, and then it is
   refused.
5. **Why the gates did not see it.** G10, G12 and G14 run on the item's
   own move space, so for a compiled item they reproduce the construction.
   The route search expands the oracle's moves, which are exactly the
   trace steps. "Certified" in `routes.json` means the traces' linear
   extensions, as the reviewer measured.

## 3. Is the binding ever not a skill?

At a context where exactly one binding is legal, offering only it
restricts nothing: test 2 has a single alternative to tabulate. That is
the case where the layout itself fixes the operands, for example one
input port and one carrier of its sort on the display. Elsewhere the
binding is an alternative the player must have. The rule below therefore
needs, at each context, the set of legal bindings computed from the
display. That set is a fact about the display and the template, so it
needs no judgment.

## 4. The rule

For every compiled item, in every session mode:

1. **Offers are computed from the display.** At each state, for each step
   type on the item's palette, the item offers every legal binding of
   visible carriers to the type's input ports. A binding is legal when the
   template's pick and drop law and the ports' declared sorts allow it.
   Each binding comes with every response of the template's language. No
   offer depends on the traces or on which method is alive. ([Note 110](110-undo-and-test-tries-resolution.md)
   3c, in review, derives what an item's stopping rule does to these
   offers at its cap.)
2. ~~**The verdict uses the traces.**~~ *(Superseded 2026-12-01 by decision "Items are playgrounds, not replays of one stored method": an act is correct when its response is its production's result on its actual inputs, run in the game; a production-correct act on no stored method is correct, and its route is accepted. This also removes rule 1 and 2 above's guard by alive method from the verdict.)* An act is correct exactly when its
   binding and response equal an enabled step of a method still alive.
   Every other act is wrong. An act that is production-correct but on no
   alive method is wrong too: T3's refusal. The route search reports it
   as an untraced method (§7.16 rule 11).
3. **A wrong act sets the product it expresses.** The response sits on a
   product carrier bound to the act's operands, as a correct product
   would. In a test it stays: later acts may bind it, and the item is
   graded at submit. In a lesson or guided walk the product is shown,
   then the registered treatment applies. The act is refused, the product
   is removed, and the refusal counts at the commit site that the act's
   step type and binding name (theory 68 §5).
4. **Counts follow the offers.** The m and a of G14, the guess rate and
   e (§7.18 rules 8, 9, 11) count the binding alternatives as well as the
   responses. A context whose only legal binding is the trace step's
   counts as it does now.
5. **The gates search the offered space.** The route search expands the
   production-correct acts on every legal binding, not only the trace
   steps. G10 then tests the traces against the item, instead of
   reproducing them.

## 5. What the compiler needs before it can follow §4

Three inputs are not stored yet. The compiler refuses until each one
exists (note 56 §6: a refusal is fixed in the inputs).

- **Port sorts per production.** `productions.py` keys a production by
  the sorts of its inputs (its docstring), but stores no sorts as data,
  only `arity`. Legal bindings need, for each input port, the sort of
  carrier it takes. Owner: `procedure-p` with each subject's productions.
  *(2026-11-26: the declaration exists. It is `ports`, `SORTS` and `REFINE`,
  read by `construct.port_table` and checked by `check.py`; decision
  "Productions declare their port sorts as data (note 69 §5)". Each
  subject's productions still have to supply it.)*
- **A production evaluator the item can call.** Rule 2's untraced-method
  check and rule 5's search apply a production to arbitrary bound
  operands. The productions are Python, and the session is TypeScript.
  Either the record stores each production's table over its declared
  finite domain, or the compiler calls the subject's step builder.
  Owner: the item compiler, with the subject threads.
- **The template's pick and drop law as data.** The record's
  `drag_templates` state the law in prose ("the step's input carriers,
  as one group"). Rule 1 needs it as a predicate on carriers. Owner: the
  translate stage of each subject.

Until then, the gate report must say, on every compiled item, that G10,
G12 and G14 ran on the trace-restricted move space. A pass there is not
yet a pass of T1 and T2. That residual goes in the tools account and in
`report.md`.

## 6. What this rests on

The argument is textual. It uses §3 tests 1–3 of the resolution of
problem 38, as carried into §7.18 rule 7, and §7.16 rule 11. It adds no
fact about learners. A source that makes the operand binding part of the
instrument rather than the act would change §2 item 1. So would a
convention published before candidates that fixes operands by layout.
None is stored.
