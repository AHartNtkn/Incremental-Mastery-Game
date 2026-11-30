# 102. Resolution: production equality does not determine step identity

**Date:** 2026-11-30.  
**Disposition:** The supplied excerpt does not establish which interpretation of step-input equality is authoritative, so it does not justify an unconditional selection between the stated policies. The exact obstruction and the conditional answers are proved below. On the ordinary exact fixed-port reading, the two assignments are already distinct. A declared symmetry quotient identifies them. Neither conclusion establishes the document's additional claim about method identity. These are different specifications; this report does not claim formal independence in a theory whose decoder and equality have already been fixed.

**Source:** [102-open-problem-pick-law-objective(1).md](https://chatgpt.com/library?file_id=libfile_fde3_f-bdadd5f1b5788191b2c5c03782b40fc4_0229381dbd588191a49f76569cbe5ff1&account_id=personal), abbreviated **[S]**. References to its Inputs, Domain, What Claude derived, Unknowns and cuts, and Outcomes sections identify the supplied premises. The referenced repository files and the bank were not supplied or recovered. Their exact definitions, executable behavior, and empirical counts have therefore not been independently verified. The theorems below use the quoted requirements; the arithmetic examples are constructed witnesses.

## 1. Answer to Q1

The question combines three assertions that must be separated:

1. Reversing a selection changes its assignment to named input ports.
2. Two different port assignments denote different step inputs.
3. Different step inputs must belong to different methods.

The first is a gesture convention. The second is a choice of equality. The third does not follow from either of the first two or from the quoted verdict rule.

Define U_bind to be 1 exactly when the reordered act has the same step input under the declared binding equality, and 0 otherwise. This isolates the binary identity question intended by U1. The source's phrase “must treat as another method” is an additional assertion, not the logical negation of “same step input.” If that assertion is part of U1's definition, the proposed two cases are not exhaustive. The conditional values below concern U_bind, and do not silently prove the added method or policy consequences.

The valid conditional answers are:

| Meaning fixed by the specification | Answer to the binding-identity part of U1 |
| --- | --- |
| Reversal swaps the named port assignments, and step inputs use literal equality of those assignments | **U_bind = 0 < 0.5** for distinct IDs, by Theorem 1 |
| Step inputs are equivalence classes under a declared swap symmetry | **U_bind = 1 > 0.5**, by Theorem 3 |
| Reversal means only a change in the chronological order of clicks | The decoder must be specified; Section 5 gives two exact decoders with different answers |
| Only equality of the production results is supplied | Neither step equality nor its negation follows from that equality |

In particular, the document's argument that rejecting a production-correct reversed multiplication must violate T1 is invalid: its own verdict constraint explicitly permits production-correct acts to be item-wrong. Conversely, accepting both orders need not identify them or create a separate method.

Thus **the excerpt does not justify the requested unique policy selection**. Exact fixed-port fidelity settles the identity component at zero if that is the authoritative requirement; production-result preservation alone does not choose that requirement. This is a specification obstruction, with explicit proofs, rather than an unresolved numerical estimate. The source's `not determined` outcome is the applicable outcome when the authoritative interpretation of step-input equality remains unspecified. Retaining S under that row is a prescribed fallback, not a proof that S is optimal or faithful.

## 2. Precise relations

Fix a display D. Let C_D be its set of visible token IDs. Each ID refers to one displayed datum and has a sort and a value. Distinct IDs can have equal values. The attachment calls these IDs “carriers”; all equalities below distinguish ID equality from value equality.

For a finite set P of named fixed ports, with required sort tau(p), an exact binding is a function

\[
b:P\longrightarrow C_D,
\qquad \operatorname{sort}(b(p))=\tau(p).
\]

Write B_D for the set of these functions. A repeated input means that two different ports have the same assigned ID. It does not mean that two copies of a displayed datum were created. Unless injectivity is separately required, such a binding is valid.

For two same-sort ports p1 and p2, write (a,b) for the assignment p1 maps to a and p2 maps to b. The notation is an ordered tuple, not a set or multiset. If a and b are distinct IDs, then

\[
(a,b)\ne(b,a).
\tag{1}
\]

Let G_D be the legal selection histories, and let

\[
\delta_D:G_D\to B_D
\]

be an exact decoder. Several histories can have the same decoded binding. Counting histories and counting distinct decoded alternatives are therefore different choices.

For generality, write the registered production as a relation

\[
\mathcal P_D\subseteq B_D\times R_D.
\]

For a deterministic arithmetic production F_D, this relation is the graph r = F_D(b). A check production can accept several responses for a given binding, so a relation is necessary there.

Let E_D(M) be the set of enabled binding-response pairs of the currently alive methods M. With literal binding equality, the quoted rules distinguish

\[
\operatorname{ProductionCorrect}(g,r)
\iff (\delta_D(g),r)\in\mathcal P_D
\tag{2}
\]

from

\[
\operatorname{ItemCorrect}(g,r)
\iff (\delta_D(g),r)\in E_D(M).
\tag{3}
\]

For correct method specifications, E_D(M) is a subset of the production relation. The source does not require these sets to be equal; its `verdict` constraint explicitly permits strict inclusion. Offers are determined from D and the declared instrument law, independently of E_D(M). This distinction implements the quoted rule 1 and rule 2 separately. [S, Inputs]

## 3. The literal fixed-port answer

### Theorem 1: an actual swap of distinct port assignments is not the same exact step input

Suppose the stored step binds (a,b), a and b are distinct IDs, reversal decodes to (b,a), and step-input equality is equality of functions P to C_D. Then U_bind = 0. This proves only the input-identity part of the source's zero outcome.

**Proof.** At p1 the first assignment has value a and the second has value b. Since a differs from b, the functions differ. Equality of their production results cannot change this inequality. Therefore the reversed assignment is not the stored step's exact input assignment. ∎

The result is local and holds at every state satisfying these assumptions, including states reached after wrong acts. No bank-wide count or fact about multiplication is needed. If the two ports reference the same ID a, reversal leaves (a,a) unchanged; there are not two distinct assignments in that case.

### A complete multiplication witness

Take two IDs a and b with displayed values 2 and 3. The exact production graph is:

| Ordered binding | Correct result |
| --- | ---: |
| (a,a) | 4 |
| (a,b) | 6 |
| (b,a) | 6 |
| (b,b) | 9 |

Let the offered response field be {4,6,9}, and let the only enabled pair be ((a,b),6). Offer all twelve binding-response pairs. The offer set depends only on the display and the declared response field. Evaluate every pair at its exact ordered production key.

The act ((b,a),6) is production-correct and item-wrong. A wrong-act update can still place the expressed product 6 on the display, as required by the quoted wrong-act rule. Every ordered production input is expressible, every production result is implemented, and the verdict is exactly (3).

This witness disproves the inference

\[
\text{same correct product}\quad\Longrightarrow\quad
\text{T1 requires the same item verdict}.
\tag{4}
\]

The equality E_D(M) = P_D, or a closure condition on E_D(M), would be an additional premise.

Theorem 1 does not establish that H is the uniquely admissible law for all productions, that H minimizes the number of acts, or that the reversed binding is a different method. Those conclusions need separate arguments.

## 4. Exactly what a quotient preserves

Let q:B_D to Q_D identify ordered assignments under an equivalence relation. For unordered binary multiplication, q(a,b) = q(b,a), and multiplicity is retained: q(a,a) is a size-two multiset supported on a.

### Theorem 2: exact recovery forbids a nontrivial quotient

There is a decoder j:Q_D to B_D satisfying

\[
j(q(b))=b\quad\text{for every }b\in B_D
\tag{5}
\]

if and only if q is injective, with the codomain restricted to its image when necessary.

**Proof.** If q(b) = q(b'), applying j gives b = b'. Thus q is injective. Conversely, an injective map has an inverse on its image. ∎

Consequently, a quotient that identifies (a,b) and (b,a) cannot recover both exact port assignments. Selecting a canonical ordering supplies j with q(j(u)) = u. That is the reverse equation from (5), and does not restore the lost assignment.

### Theorem 3: production evaluation descends exactly when it is constant on equivalence classes

For a deterministic production F_D, there is a function Fbar_D satisfying

\[
F_D=\overline F_D\circ q
\tag{6}
\]

if and only if

\[
q(b)=q(b')\quad\Longrightarrow\quad F_D(b)=F_D(b').
\tag{7}
\]

**Proof.** Equation (6) immediately implies (7). Conversely, define Fbar_D(q(b)) = F_D(b). Condition (7) makes the definition independent of the chosen b. ∎

For a partial or multi-response production, the corresponding condition is equality of complete response sets:

\[
q(b)=q(b')\quad\Longrightarrow\quad
\{r:(b,r)\in\mathcal P_D\}
=\{r:(b',r)\in\mathcal P_D\}.
\tag{8}
\]

Empty sets record undefined inputs, so definedness is preserved as well. Under (8), the exact relational statement is

\[
(b,r)\in\mathcal P_D
\iff(q(b),r)\in\overline{\mathcal P}_D.
\tag{9}
\]

Multiplication satisfies (7) for swapping its two arguments. Therefore it has a valid multiset-valued input specification. If the stored step input is defined to be q(a,b), the reversed assignment has that same semantic input, and U_bind = 1 under this specification.

Equations (5) and (9) are different fidelity requirements. The first preserves the exact input assignment; the second preserves the production relation through a quotient. Calling both “both directions” does not make them equivalent.

Retaining the original ordered gesture can preserve exact production execution while using q for acceptance. In that design, however, the acceptance condition changes from (3) to

\[
\operatorname{ItemCorrect}(g,r)
\iff(q(\delta_D(g)),r)\in q(E_D(M)),
\tag{10}
\]

where q acts only on the binding coordinate. This is an explicit change to what binding equality means for matching the step. It must not be presented as literal equality of the two original functions.

### Theorem 4: preserving the existing verdict requires saturation

The existing Boolean verdict can be evaluated solely from q(b) and r if and only if

\[
q(b)=q(b')\quad\Longrightarrow\quad
\big((b,r)\in E_D(M)\iff(b',r)\in E_D(M)\big).
\tag{10a}
\]

**Proof.** Necessity follows because one quotient input and response cannot have two verdicts. For sufficiency, define the verdict on (q(b),r) using any b with that class; (10a) makes it independent of this choice. ∎

The multiplication witness violates (10a): exactly one of the two distinct swapped bindings is enabled. Consequently, its existing verdict does not descend to the swap quotient. Equation (10) accepts the entire class of an enabled input; it replaces E_D(M) by its saturation under q. That can be a deliberate new convention, but it is not preservation of the old exact-binding verdict.

**Logical scope.** The ordered and quotient readings are distinct completions of the supplied prose. They are not both models of a theory that already requires (5). Under that stronger theory the quotient is excluded, and Theorem 1 applies. Under production factorization alone, Theorem 3 permits it. The missing choice cannot be resolved by testing more multiplication inputs.

There is also a domain issue: if T1 ranges over the full unrestricted sequence domain of a `sort*` production, H itself omits inputs with repeated IDs within that sequence. If T1 instead ranges over the law's legal input domain, that restriction can be admissible. The exact domain of T1 must be stated alongside its equality.

## 5. Chronological selection order is not automatically port order

This section addresses a different possible reading of “another order.” It enlarges the gesture language with a player-selected orientation bit to isolate that ambiguity. It is not a countermodel within the source's enumerated pure pick laws, and does not turn a pure multiset quotient into an exact decoder.

Let B = {a,b}^2 and let a precede b in a fixed ID order. Let a complete player gesture be (x,y,k), where k is a player-selected orientation bit. Compare

\[
\delta_O(x,y,k)=(x,y)
\]

with

\[
\delta_C(x,y,0)=\operatorname{sort}(x,y),\qquad
\delta_C(x,y,1)=\operatorname{reverseSort}(x,y).
\]

Both maps are onto all four ordered bindings. Both can implement exactly the same ordered production graph and use literal equality in (3). All offers can be computed from the display.

For the histories (a,b,0) and (b,a,0), the first decoder produces distinct assignments; the second produces the same assignment. The orientation selection retains the information needed to express the other assignment. Thus strict ordered input fidelity does not determine whether a permutation of click times changes the binding.

If Q1 intends a permutation of port assignments, it must say so. Equivalently, it can stipulate

\[
\delta(\operatorname{reversePick}(g))
=\operatorname{swapPorts}(\delta(g)).
\tag{11}
\]

With (11) and literal equality, Theorem 1 settles the intended binary example at zero. The extra orientation gesture in this witness is not claimed to exist in the current renderer or to minimize its acts.

## 6. Different bindings need not be different methods

A method can be specified as a transition relation. It may have two transitions from the same state to the same next state, labelled respectively ((a,b),6) and ((b,a),6). The labels are distinct exact inputs; both transitions belong to the same method. The quoted constraints do not forbid this specification.

Alternatively, a method may have only the first transition. Then the second act is wrong if no other alive method enables it, exactly as rule 2 states. If another alive method already enables it, it is correct under that same rule. Production equality alone decides none of these membership facts.

This gives a third policy beyond the document's proposed identity-versus-new-method dichotomy: retain exact ordered assignments and explicitly register symmetry-related transitions as alternatives of the same method. For a declared group G of input symmetries, such a policy can use

\[
E_D^G(M)=
\{(\pi b,r):(b,r)\in E_D(M),\ \pi\in G\}.
\tag{12}
\]

This is a policy amendment, not a derivation from the existing enabled-step set. The player still commits an act. Offers need not depend on E_D(M), so rule 1 is unchanged. Whether the project's method syntax permits (12) is not stated in the attachment.

Nor does a single production-correct off-trace step establish a complete untraced method. Reusing the old continuation requires compatible successor state, output references, preconditions, and method progress. Equal numerical outputs alone do not establish those properties.

## 7. Conditions for a sound symmetry convention

If quotient step identity is chosen, the following conditions make its mathematical obligations explicit.

For fixed ports P, let G_p be a declared group of permutations that preserve their sorts. Its action on a binding is

\[
(\pi\cdot b)(u)=b(\pi^{-1}u).
\]

Every declared permutation must preserve the legal binding domain and the complete registered production relation at every applicable display:

\[
(b,r)\in\mathcal P_{p,D}
\iff(\pi\cdot b,r)\in\mathcal P_{p,D}.
\tag{13}
\]

Equality of an isolated final number is insufficient if the production also exposes different typed output fields or different effects. If the full operational state is quotiented, its transition relation must descend as well: equivalent states and equivalent actions must yield equivalent successor states and the same observations. Method progression, output-ID allocation, and provenance used by later steps belong to that check when the project observes them.

The binding law can then be the orbit relation

\[
b\sim_p b'\iff \exists\pi\in G_p,\ b'=\pi\cdot b.
\tag{14}
\]

This preserves the multiplicity of each selected ID. It also permits partial symmetries. For example, F(x,y,z)=x+y+2z permits swapping its first two ports but does not permit arbitrary permutations of all three ports. A blanket choice between “one multiset of all fixed inputs” and “fully ordered” misses this case.

A uniform rule using declared, verified symmetries does not require a list of production names. Therefore the quoted no-type-list rule does not, by itself, prohibit a semantic symmetry convention. It also does not supply the missing declarations or prove them correct. [S, Inputs, conventions]

### Global symmetry and accidental equal results differ

Division satisfies 5/5 = 5/5 on two distinct IDs displaying 5, while 14/2 differs from 2/14. Equality at the first display is not a proof of a type-wide swap symmetry.

More generally, two reorderings of three inputs can agree while a third does not. For F(x,y,z)=x+2y+3z,

\[
F(1,3,2)=F(2,1,3)=13,\qquad F(3,2,1)=10.
\]

A local equality test can define a state-dependent equivalence by requiring both the same input-ID multiset and the same complete production behavior. Such classes need not be whole multiset classes. Choosing that relation is another policy; it is not equivalent to declaring the production globally unordered.

The source's 1,248 equal-result reorderings among 2,637 enumerated steps are observations about that enumeration. Even accepting those counts as supplied, they do not prove (13), behavior after arbitrary wrong acts, or absence of an already enabled reversed step. [S, Inputs, bank]

## 8. Finiteness and counts

### 8.1 Fixed ports

For k labelled same-sort ports and n eligible visible IDs, allowing repeated IDs gives

\[
|B_D|=n^k.
\tag{15}
\]

There are n independent choices at each of k ports. For distinct sorts, multiply the number of eligible IDs at each port instead.

For k fully interchangeable ports with repetition retained, the number of size-k multisets is

\[
\binom{n+k-1}{k}\quad(n\ge 1).
\tag{16}
\]

To prove (16), record the n nonnegative multiplicities summing to k. Placing n-1 separators among k+n-1 positions gives a bijection with those vectors. For n=0, the count is one at k=0 and zero at k>0.

For binary multiplication with n at least 2,

\[
\frac{n(n+1)}2<n^2.
\tag{17}
\]

Thus, **if** the quotient law is admissible under the same trace-commit and finiteness conditions as H, H cannot be justified as the law with the fewest distinct semantic binding alternatives. If exact ordered recovery is required, the quotient is inadmissible instead. The source cannot simultaneously admit the quotient and use its stated minimum-act argument to select H without another restriction.

This argument compares distinct semantic bindings. If the instrument offers several different concrete gestures for one binding and counts those gestures separately, its count requires that additional definition. “Fewest acts” over multiple states also needs a stated comparison rule; pointwise counts and a total over all histories are different quantities.

### 8.2 Variadic ports

For an ordered variadic port whose entries are distinct eligible IDs, with n such IDs visible, the number of legal lists is

\[
L_H(n)=\sum_{j=0}^{n}\frac{n!}{(n-j)!}.
\tag{18}
\]

There are n choices for the first entry, n-1 for the second, and so on. Summing over the permitted lengths proves (18). If empty lists are forbidden, remove the j=0 term. Restrictions on reuse between different ports must be handled separately; (18) concerns one port.

For an unbounded variadic port that permits repeated IDs, one eligible ID c already gives the pairwise distinct legal lists

\[
[c],\ [c,c],\ [c,c,c],\ldots.
\]

Hence its binding set is infinite. This proves the obstruction to unrestricted O whenever such a display is reachable and these lists are legal. A display with no eligible ID is an exception. A starred signature alone does not show that every reachable display has an infinite count.

No fixed bound on the length of an H list is needed: its length is at most the current number of eligible visible IDs. That is a display-dependent restriction, rather than a constant extracted from the trace bank.

### 8.3 Pointwise finiteness is not a uniform bound

Suppose the initial display is finite and every act creates only finitely many displayed IDs. By induction on finite history length, every reachable display is finite. Together with finitely many ports, (15) and (18) give finitely many bindings at each such display.

This proves pointwise finiteness. If wrong acts can keep adding new IDs, no single finite upper bound over all reachable displays follows. For example, a process adding one ID per act has n_t = n_0+t; two-port binding counts n_t^2 are finite for every t and unbounded over t.

Finite binding counts also do not ensure finite complete act counts when a response or drop field is infinite. If R_D(b) is the complete offered response set for binding b, then

\[
m_D=\sum_{b\in B_D}|R_D(b)|.
\tag{19}
\]

Finite B_D and finite R_D(b) for every b make m_D finite. Extra drop coordinates must satisfy the same condition. The quoted file does not supply every response field or the full transition definition, so it does not independently establish all of these hypotheses.

These counts presume that each selected ID is assigned to a particular fixed port or a particular position of a particular variadic list. A flat selection sequence with several variadic ports also needs an unambiguous way to recover the list boundaries. Finite cardinality alone does not establish such a decoder.

### 8.4 Accepted responses and evidence

With distinct semantic offers counted once,

\[
a_D=\sum_{b\in B_D}
|\{r\in R_D(b):(b,r)\in E_D(M)\}|.
\tag{20}
\]

Multiple alive methods accepting the same pair do not create additional offered alternatives. For a check type, its complete stated accepted response set must be used, including accepted responses elsewhere in the field. This implements the quoted `check-accepts` constraint. [S, Inputs]

Adding accepted bindings, collapsing equivalent bindings, and adding incorrect alternatives can change a guess rate differently. Under a uniform guess model g=a/m, the multiplication witness with three offered responses has:

| Declared counted alternatives | m | a | g |
| --- | ---: | ---: | ---: |
| Four ordered bindings; one enabled ordered pair | 12 | 1 | 1/12 |
| Three multiset bindings; one enabled multiset pair | 9 | 1 | 1/9 |
| Four ordered bindings; both symmetry-related pairs enabled | 12 | 2 | 1/6 |

These figures are constructed examples, not recomputed grade 4 metrics. They show why a verdict or coverage comparison cannot silently double as an evidence comparison. The actual project guess model and slip estimates must be used for its e values.

If there are infinitely many required contexts, e_h>0 for every h does not imply an attained positive least e. For instance, e_j=1/(j+2) is positive for every nonnegative integer j, has infimum zero, and has no minimum. A finite context set, an explicit uniform lower bound, or use of an infimum is needed for a precise build-level statement.

## 9. Corrections to the option elimination arguments

### 9.1 The S dominance claim is not established

For two distinct same-sort inputs, a set identifies (a,b) and (b,a). A noncommutative ordered production can distinguish them: division on values 14 and 2 gives 7 and 1/7. A plain set does not determine which assignment was intended. A deterministic set decoder can select one ordering, but cannot recover both from the same set. Allowing both outputs relationally changes the input specification.

Consequently, option 2's ordered treatment of noncommutative inputs is not automatically identical to S on all of S's accepted acts. A verdict-preserving comparison needs an explicit translation between their acts and a proof that it preserves decoding, products, acceptance, and relevant evidence. These were not supplied.

The repeated-input argument also depends on the actual decoder. For known arity two, size-two multisets are in bijection with nonempty sets of size at most two: {a} decodes to the repeated pair, and {a,b} to the unordered distinct pair. Thus set selection alone does not logically force refusal of every repeated binary input. At arity three, {a,b} cannot distinguish multiplicities (2,1) and (1,2), so this observation does not extend to arbitrary arity. The attachment reports refusal by the current S convention; that report is not a theorem about every set-based interface.

The quoted 147 repeated-input steps do not establish lost family weight. Refusing all four named types can also remove their other steps and families depending on them. Moreover, rule 7(d) refuses a type only after all available templates fail, not merely after this particular pick template fails. Treat the reported refusal as a supplied project conclusion; its full justification and weight are absent. [S, Inputs; What Claude derived]

### 9.2 The O obstruction is conditional but decisive where its hypotheses hold

Equation (18) and the infinite sequence argument establish the distinction between H and unrestricted O at a populated variadic port. The attachment reports 45 starred types among 176 ports-law types and no independently sourced constant length limit. Those numbers and that source audit are supplied facts, not independently verified results here. The correct conclusion is that unrestricted O fails any requirement for a finite count at a reachable populated, repetition-permitting variadic port.

There is no general theorem that a finite variadic law must be H. Other trace-independent restrictions could be stated. Whether they are appropriate or cover the bank is a separate question. Finiteness alone does not choose the restriction.

### 9.3 Evidence-first is not excluded by timing alone

Publishing a convention before evaluating candidates under that convention forbids adapting it during that evaluation. This chronological requirement does not by itself prohibit comparing prospective conventions at an earlier design stage, fixing one, and then evaluating candidates. A stronger rule prohibiting evidence-based convention selection can do so, but must be stated as such. If that stronger rule is part of the referenced full note, it is not reproduced in the supplied excerpt.

This does not select evidence-first. It identifies the missing premise in its exclusion. Evidence-first would also need defined feasible laws, defined contexts, defined response and guessing measures, and an actual optimum or a tie rule.

### 9.4 One local indicator cannot select an entire law

U_bind=0 for one multiplication step does not imply that every production keeps order. U_bind=1 for that step does not imply that every production may discard all input order, or that every same-result permutation is globally valid. Partial symmetries in Section 7 supply a concrete counterexample to that inference.

Even if one of the two main options is selected by an added objective, the claims “commits all 5,329 steps,” “has the same verdict on every other act,” and “passes every required reachable-state evidence test” need the actual bank and formal compiler/renderer semantics. The source's 2,637-step enumeration is not the same domain as its 5,329 stored steps or all states reached after wrong acts. [S, Inputs, bank; Domain]

## 10. Corrected decision record

**What has been determined.** Production-result equality does not determine equality of fixed-port assignments. Exact recovery and quotient preservation are different requirements. Literal port-assignment identity gives U_bind=0; declared symmetry identity gives U_bind=1. Neither value alone implies the proposed bank-wide law choice, method classification, or dominance claims. The source's extra method assertion prevents its two compound alternatives from serving as an exhaustive definition of one indicator.

**What the current text permits as a report.** Record `not determined from the supplied convention` rather than a numerical estimate such as 0.5. Across the two different semantic completions described above, U_bind takes the values {0,1}; this is not a probability distribution and not an independence claim about a theory that already fixes exact decoding.

**Operational consequence under the supplied Outcomes table.** The no-decision fallback remains S. Any actual rule-7(d) refusal must be reported with its lost weight. This conclusion applies the document's explicit fallback; it does not validate S or reproduce its obstruction report.

**The exact missing project statement.** The published convention must state both the legal binding domain and the equality of a decoded act with a step's input. Either of the following clauses resolves the intended distinction; they are alternative amendments, not conclusions inferred from multiplication.

### Exact-port clause

> A fixed-port binding is the sort-respecting function from named ports to selected visible IDs. Repeated IDs at different ports are permitted. The selection decoder records that function, and step matching uses its literal equality. Reversing the selected input sequence reverses its assignment to the correspondingly indexed ports. Equal production results do not identify bindings. An act is correct exactly when its decoded binding and response equal an enabled transition of an alive method. Any symmetry-related alternative that is to be correct must be explicitly enabled. Each variadic port, if assigned the H convention, is an ordered list with pairwise distinct IDs. Its input domain is this restricted list domain.

This clause makes the distinct-ID multiplication identity question U_bind=0. It does not imply a separate method or claim that H is uniquely optimal.

### Symmetry clause

> A fixed-port step input is the orbit of a sort-respecting assignment under a published group of verified production symmetries. The group must preserve the complete legal input domain and production response relation for every applicable display. The instrument rule uses these verified symmetries uniformly, with no list of production names. Multiplicities of selected IDs are retained. Offers, method matching, transition effects, and evidence counts use the same orbit convention; T1 asserts exact production preservation as in equation (9), rather than recovery of an arbitrary ordered representative. For two-port multiplication the group is generated by the swap. For division it is the identity group. Each variadic port, if assigned the H convention, is an ordered list with pairwise distinct IDs. No other production symmetry is asserted without verification.

This clause makes the multiplication identity question U_bind=1. Its implementation across the actual bank still requires the missing production definitions and their symmetry/transition checks.

The third policy in (12) is available if the intention is to accept both exact assignments while retaining their distinct input identities. It must likewise be published as a method convention.

**Completion boundary.** The proofs resolve what can be concluded from [S] and refute its unsupported deductions. They do not choose an unstated teaching objective or modify the absent repository. Selecting a project-wide convention requires an authoritative equality/domain clause; calculating bank coverage and refusal weight requires the project data. There is no further calculation on the supplied aggregate counts that can supply those missing definitions.

## Appendix. Executable verification of the finite witnesses

The following complete Python 3 program uses only the standard library. It checks the finite counterexamples, the finite quotient conditions, the count identities for enumerated small domains, the two exact gesture decoders, and the evidence fractions. The preceding proofs, rather than finite enumeration, establish the universally quantified theorems and the infinite-list obstruction.

Save the code as `verify_pick_law.py` and run `python3 verify_pick_law.py`.

<!-- BEGIN VERIFIER -->
```python
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import comb, factorial


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def image(function, domain):
    return {function(x) for x in domain}


def preserves_rows(domain, quotient, rows):
    return all(
        quotient(x) != quotient(y) or rows(x) == rows(y)
        for x in domain for y in domain
    )


def has_exact_recovery(domain, quotient):
    by_class = {}
    for binding in domain:
        by_class.setdefault(quotient(binding), set()).add(binding)
    return all(len(bindings) == 1 for bindings in by_class.values())


def main():
    ids = (0, 1)
    values = {0: 2, 1: 3}
    bindings = tuple(product(ids, repeat=2))
    responses = (4, 6, 9)
    multiply = lambda b: values[b[0]] * values[b[1]]
    quotient = lambda b: tuple(sorted(b))
    expected = (0, 1)
    reversed_binding = (1, 0)
    enabled = {(expected, 6)}
    offers = {(b, r) for b in bindings for r in responses}
    production = {(b, multiply(b)) for b in bindings}

    require(expected != reversed_binding, "Named port assignments differ")
    require(multiply(expected) == multiply(reversed_binding) == 6,
            "Different assignments have the same product")
    require((reversed_binding, 6) in production,
            "The reversed act is production-correct")
    require((reversed_binding, 6) not in enabled,
            "The reversed act is item-wrong under the stated enabled set")
    require(len(offers) == 12 and enabled <= production <= offers,
            "The ordered witness implements the complete production graph")

    classes = image(quotient, bindings)
    quotient_production = {(quotient(b), multiply(b)) for b in bindings}
    recovered_graph = {
        (b, r) for b in bindings for r in responses
        if (quotient(b), r) in quotient_production
    }
    require(preserves_rows(bindings, quotient, lambda b: {multiply(b)}),
            "Multiplication is constant on the proposed classes")
    require(recovered_graph == production,
            "Pulling back the quotient graph recovers exactly the production")
    require(not has_exact_recovery(bindings, quotient),
            "The quotient does not recover every exact assignment")
    require(has_exact_recovery(bindings, lambda b: b),
            "The identity quotient does recover every exact assignment")
    verdict_rows = lambda b: {r for r in responses if (b, r) in enabled}
    require(not preserves_rows(bindings, quotient, verdict_rows),
            "The original enabled verdict does not descend to the quotient")
    quotient_enabled = {(quotient(b), r) for b, r in enabled}
    saturated = {(b, r) for b, r in offers
                 if (quotient(b), r) in quotient_enabled}
    require(saturated == {(expected, 6), (reversed_binding, 6)},
            "Quotient matching changes the original verdict by saturation")
    require(preserves_rows(bindings, quotient,
                          lambda b: {r for r in responses if (b, r) in saturated}),
            "The saturated verdict does descend to the quotient")

    candidates = tuple(sorted(classes))
    inverse_exists = any(
        all(dict(zip(candidates, chosen))[quotient(b)] == b for b in bindings)
        for chosen in product(bindings, repeat=len(candidates))
    )
    require(not inverse_exists,
            "Exhaustive search finds no left inverse for the three-class quotient")

    gestures = tuple((x, y, k) for x in ids for y in ids for k in (0, 1))
    decode_order = lambda g: g[:2]

    def decode_orientation(g):
        ordered = tuple(sorted(g[:2]))
        return ordered if g[2] == 0 else ordered[::-1]

    for decoder in (decode_order, decode_orientation):
        require(image(decoder, gestures) == set(bindings),
                "Each gesture decoder is onto all ordered bindings")
        decoded_graph = {(decoder(g), multiply(decoder(g))) for g in gestures}
        require(decoded_graph == production,
                "Each gesture decoder implements the full ordered graph")
    g, h = (0, 1, 0), (1, 0, 0)
    require(decode_order(g) != decode_order(h),
            "Chronological reversal changes the ordered decoder")
    require(decode_orientation(g) == decode_orientation(h) == expected,
            "Chronological reversal need not change the exact assignment")

    one_method = {
        ("start", expected, 6, "finish"),
        ("start", reversed_binding, 6, "finish"),
    }
    one_method_enabled = {(b, r) for state, b, r, _ in one_method if state == "start"}
    require(one_method_enabled == {(expected, 6), (reversed_binding, 6)},
            "One method can enable two different ordered transitions")

    div_values = {0: 14, 1: 2}
    divide = lambda b: Fraction(div_values[b[0]], div_values[b[1]])
    require(divide(expected) == 7 and divide(reversed_binding) == Fraction(1, 7),
            "The division orders have different results")
    require(not preserves_rows(bindings, quotient, lambda b: {divide(b)}),
            "Division does not factor through the same multiset quotient")
    equal_values = {0: 5, 1: 5}
    equal_divide = lambda b: Fraction(equal_values[b[0]], equal_values[b[1]])
    require(equal_divide(expected) == equal_divide(reversed_binding) == 1,
            "Local equal division results do not establish global symmetry")

    partial_symmetry = lambda b: b[0] + b[1] + 2 * b[2]
    triples = tuple(product(range(4), repeat=3))
    require(all(partial_symmetry(b) == partial_symmetry((b[1], b[0], b[2]))
                for b in triples), "The first two ports are interchangeable")
    require(partial_symmetry((1, 2, 3)) != partial_symmetry((3, 2, 1)),
            "The third port is not freely interchangeable")
    local_collision = lambda b: b[0] + 2 * b[1] + 3 * b[2]
    require(local_collision((1, 3, 2)) == local_collision((2, 1, 3)) == 13,
            "Two local reorderings can agree")
    require(local_collision((3, 2, 1)) == 10,
            "The whole multiset does not determine this output")

    for n in range(1, 7):
        population = tuple(range(n))
        for k in range(5):
            ordered = tuple(product(population, repeat=k))
            multisets = image(lambda b: tuple(sorted(b)), ordered)
            require(len(ordered) == n ** k, "Ordered fixed-port count")
            require(len(multisets) == comb(n + k - 1, k), "Multiset count")
        binary = tuple(combinations_with_replacement(population, 2))
        supports = image(frozenset, binary)
        require(len(supports) == len(binary),
                "Support determines a binary multiset when arity is known")
        distinct_lists = {
            seq for k in range(n + 1) for seq in permutations(population, k)
        }
        expected_count = sum(factorial(n) // factorial(n - k)
                             for k in range(n + 1))
        require(len(distinct_lists) == expected_count,
                "Distinct-entry variadic count")
        if n >= 2:
            require(n * (n + 1) // 2 < n * n,
                    "The binary quotient has fewer semantic bindings")

    require(frozenset((0, 0, 1)) == frozenset((0, 1, 1)),
            "A support set can lose multiplicity at arity three")
    require(tuple(sorted((0, 0, 1))) != tuple(sorted((0, 1, 1))),
            "The two size-three multisets are distinct")
    repeated_sequences = {(0,) * length for length in range(1, 101)}
    require(len(repeated_sequences) == 100,
            "Finite witnesses for the length-injection proof")

    strict_guess = Fraction(1, len(bindings) * len(responses))
    quotient_guess = Fraction(1, len(classes) * len(responses))
    saturated_guess = Fraction(2, len(bindings) * len(responses))
    require((strict_guess, quotient_guess, saturated_guess)
            == (Fraction(1, 12), Fraction(1, 9), Fraction(1, 6)),
            "The stated uniform-guess fractions")

    print("PASS: production fidelity and method acceptance are distinct")
    print("PASS: production factorization, verdict saturation, and recovery obstruction")
    print("PASS: both exact gesture decoders and the same-method alternative")
    print("PASS: division, local-collision, and partial-symmetry counterexamples")
    print("PASS: fixed-port, multiset, and distinct-entry variadic counts")
    print("PASS: binary-set nuance, arity-three multiplicity, and guess fractions")


if __name__ == "__main__":
    main()
```
<!-- END VERIFIER -->
