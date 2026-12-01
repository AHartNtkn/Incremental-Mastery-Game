# What a composed skill test measures

A completed attempt determines which units the player exercised when its log identifies who committed each move. A whole problem has one requirement set only when its admissible routes agree. Even then, multiplying the units’ recalls requires an additional condition on how those routes produce a pass.

This note answers [the seven interface-composition questions](23-open-problem-interface-composition.md). The first section gives an exact test for the product law. The remaining sections derive decisions about observation, menus, correction, timing, and per-unit scheduling from the records the interface can actually produce. All examples use abstract units. The probabilities below are inputs to design calculations and make no empirical claim about learners.

| Design question | Result the builder can use |
| --- | --- |
| C1 · Components | Decode ownership at the call site. Check constancy across routes separately from the product law. |
| C2 · Observation grain | Minimize future decision error plus time from the current posterior. A hole-only policy can cost twice the optimum even for two uncertain units. |
| C3 · Menus | Retain the detectors or confusable pairs the row must exercise. Compare the remaining menus using the response law on each actual menu. |
| C4 · Errors and previews | Follow the value the player supplied. Censor an uncovered branch by summing over its possible records. Test forcing against the cheapest successful preview route that avoids the unit. |
| C5 · Correction | Find prefixes compatible with any method after commuting independent moves. The longest match and the shortest repair can select different solutions. |
| C6 · Timed guides | Use the race between commit and reveal, including failures to commit. Calibrated evidence can advance a gate. Certification still needs a qualifying scored row. |
| C7 · Scheduler updates | Infer the units jointly from the tree. Depth and compact share alone allow losses ranging from zero to nearly the planner’s entire reward span. |

## C1. The tree of an attempt and the response law of an item

### (a) Recovering ownership

Fix the input, interface version, and what counts as the observation. Formally, let $O(e)$ be the recorded part of execution $e$, and $T(e)$ the requested labelled tree, including its order within a frame. There is an exact decoder **if and only if** $O(e)=O(e')$ implies $T(e)=T(e')$. Necessity follows by applying the decoder to both records. For sufficiency return the common tree of the executions compatible with the record. This criterion applies separately to move labels, to the finer tree including inputs and values, and to the coarser set of unit labels. A checker bit alone cannot reconstruct which of two accepted outputs the player entered.

Here is one sufficient, locally checkable format for arbitrarily deep **finite attempts**.

1. Resolve each unit reference to one home interface. Give every committing transition an observable move identifier unique in its active state, one owner, and one step label (or an explicitly declared ordered bundle for joint gestures). Dispatch a foreign unit through its hole. The same gesture or output type may occur in many homes. A typed call identifies the callee and input even when two units return the same value type.
2. Record the root and the move occurrence creating each hole. Distinguish sibling slots, frame instances, and compact versus expanded fills. Well-bracketed calls with a fixed slot order can use a stack instead of explicit frame identifiers. Permit a return only to its own pending slot, once, with a value of its declared type. Close every required slot before the enclosing return. Typecheck the substitution, including the wrong-value case.
3. Record enough to replay each change affecting the requested labels, or record those labels and their attachments directly. In particular, a compact checker bit can be the only *scored* observation even when the runtime uses the actual value. If values are private, branches must be distinguishable in the later record to the extent that their trees differ. A hidden random transition needs the same treatment.

Check symbol tables, dispatch, event types and return signatures on the interface declarations. On a run, allocate a frame or leaf at its recorded slot and attach each commit to its active frame. Reject dangling frames, duplicate returns, or illegal transitions. Induction on record length gives a unique partial tree and set of open slots at each step, hence a unique completed tree. The checks accept repeated labels in different contexts. A second valid method creates a second possible attempt and need cause no ambiguity in either log.

For finite enumerated executions one can also group by observation and compare trees directly, even for an untagged format. When the full execution graph is finite but has cycles, a separate useful check for **constant requirements** is reachability on pairs (configuration, accumulated subset of $U$), adding labels by union at each edge. Compare the subsets at the designated ends. For accepting routes their intersection gives the forced units and their union gives possible coverage. Compare *all* ends if asserting constancy for erroneous attempts too. A family of unequal sets cannot be represented exactly by its intersection or union. Reading the intended script gives only its own set. Compact unit $v$ contributes the declared label $v$ to the record. Interpreting that leaf as exercising an unobserved expansion requires a model of equivalence (C2c), or an explicit fixed requirement annotation with that interpretation.

Without ownership, the most that always exists is the **set** of compatible trees. For example, two symmetric, unlogged choices of callee can accept the same input, perform the same visible gesture, and return the same bit. Interchanging their names fixes the declarations as a family and the observation, but exchanges the two candidate trees. A relabelling-equivariant selector would have to choose a tree fixed by the exchange. Neither is fixed. Enumeration order cannot resolve this. In general a single equivariant choice on an orbit of observations exists exactly when the symmetries fixing a representative (including its interface data) fix some candidate tree. Transport that candidate along relabellings to prove sufficiency. Such a choice still need not recover the actual attempt.

### (b) Exactly when a union of requirements gives a product of recalls

Draw one availability bit $Z_u$ per unit for the entire attempt, independently given $R$, with $P(Z_u=1\mid R)=R_u$. All method choices, correct values, errors, repetitions and later branches have a specified joint law given $Z$ and the input, independent of $R$ once $Z$ is known. Write $a(z)=P(\mathrm{pass}\mid Z=z)$, integrating over all those choices. For a proposed nonempty union $K$, the composite has the component law for **every** recall vector if and only if, for some $0\le g\le 1-s\le1$ (using nonnegative discrimination),

$$
a(z)=g+(1-s-g)\,\mathbf 1\{z_u=1\text{ for every }u\in K\}.
$$

**Proof.** Average the indicator over the independent bits to obtain $g+(1-s-g)\prod_{u\in K}R_u$. Conversely put $R=z$ at each binary vertex. The bits are then deterministic, so the proposed product law specifies every entry of the pass table. For $K=\varnothing$ there is only the constant pass probability $1-s$. If the model permits negative discrimination, the same proof permits either ordering of the two probabilities in $[0,1]$. If discrimination is zero, pass alone identifies no requirement. The vertex test is finite for finite $U$ whenever the conditional pass table can be computed. Outside the shared-bit model the vertex test alone is insufficient.

A compositional sufficient contract is that the noiseless local verdict at each child is the conjunction of its required availability bits, and that the parent takes the conjunction of all required verdicts and its own bits. Every correct value must lead to the same residual acceptance rule, or to continuations with the same conditional pass probability. For example, disjoint noiseless children needing sets $K_j$ all succeed with probability $\prod_j\prod_{u\in K_j}R_u$. With shared bits the same proof takes the product over the union even when the $K_j$ overlap. Give the root one observation channel with false-pass probability $g$ and false-fail probability $s$. Substitution and idempotence of conjunction prove the contract at every depth, including overlaps and compact calls. Independent execution slips that can only destroy an otherwise correct pass on a fixed route may be absorbed into the all-available success rate. More general local noise or value dependence is allowed precisely when the resulting pass table passes the test above.

Three failures separate the assumptions.

- With disjoint singleton children, each correct with probability $(1+R_i)/2$, and independent child noise, requiring both correct gives $(1+R_1)(1+R_2)/4$. The three missing-unit vertices have values $1/4,1/2,1/2$, precluding any common $g$. Even perfect independence of the children does not make their marginal models compose.
- Two perfect, freshly sampled retrievals of the same unit that must both succeed give $R_u^2$. Reusing one availability bit would give $R_u$. A list of marginal laws does not say which coupling holds.
- Let a child requiring $u$ fail when $Z_u=0$. When it succeeds, it returns either of two equally likely correct values. Only the second requires an additional perfect call to $v$. Then $P(\mathrm{pass})=R_u(1+R_v)/2$. The first successful route can bypass $v$. For such an item sum the probabilities of accepting paths given the *actual* value, then integrate the latent states. Conditioning retrospectively on the realized label set can select on the player's performance. It does not turn that set into an exogenously assigned item.

### (c) Checking the floor

Use an audited vocabulary of primitive step effects. Check that every automatic effect belongs to $F$, and that every unit effect has exactly one player commit as its source. Check guards, menu construction, previews, checkers, and call/return glue as well as the move bodies. Scoring a committed answer may observe its correctness. Making the decision or supplying its result for a still-open move is a separate effect. For a decision unit also verify that the offered choice has a genuine unsound alternative and has not already disclosed the decision. Check the same pre-commit rules in lesson and test. These checks require faithful effect declarations or verified primitive implementations.

**Proof of closure.** Every automatic step in a finite composite run belongs to a local transition or to the glue that creates a slot, substitutes a return, or schedules a continuation. Each has only floor effects by the checks. A player commit in a child retains its owner when attached to the parent. Induction over transitions proves the floor rule on all branches. Recheck the primitive types and their callers when $U$ or $F$ changes. For a finite explicit system check all reachable automatic transitions, or conservatively check all declarations. Arbitrary code admits no total exact semantic checker under the ask's mere finite-branching assumption. Simulate one machine step per transition and perform a forbidden unit effect upon halting. An exact reachability check for that effect would decide halting. The same construction can introduce a second indistinguishable route only upon halting, precluding an unrestricted exact uniqueness checker as well.

## C2. Choosing the grain while the item is in progress

### (a) A policy for both gate and diagnosis

Fix the units about which the decision is to be made before choosing the format. Otherwise a policy can make its own gate easier by choosing a form that exercises fewer units. For an intentionally route-dependent decision, specify its terminal truth on each route instead. The designer must supply the law of each available observation, including what a slip produces, what a compact answer reveals, how an error changes the remaining item, and whether availability is shared. A prior, a slip probability, and minutes per commit alone do not determine that law. Price a minute at $\lambda$ units of decision loss (or measure decision loss in minutes).

Let $h$ contain the observable state, open calls, remaining budget and history. Let $b$ be the posterior on recall and any hidden quantities needed for prediction. For each legal choice $a$ (compact/expanded, joint/split, or a mandatory move), let $p(do\mid h,b,a)$ be its predictive law, $c(h,a,o)$ its time, and $(h',b')$ the resulting history and Bayes update. An action may open a child and leave its subsequent choices to the policy. A slip is part of the response kernel for **each actual commit**, so changed success rates and changed observation counts enter the same expectation. Define terminal loss $B$ under unit error loss by

$$
 B_{\rm gate}=\min\{P(G\mid h),1-P(G\mid h)\},\qquad
 B_{\rm diag}=1-\max_i P(J=i\mid h),
$$

where $G$ means all target recalls exceed the threshold and $J$ is the weakest unit with a declared tie convention. If naming any tied minimum is correct, replace $J=i$ by $i\in\arg\min_j R_j$. The optimal choice takes the minimum in

$$
 V(h,b)=\min_{a}\int [\lambda c(h,a,o)+V(h',b')]\,p(do\mid h,b,a),\qquad V_{\rm end}=B.
$$

Include immediate reporting at cost $B$ only where ending the item is permitted. **Proof.** At the end the most probable answer minimizes error. Conditional on the first action and its observation, every continuation has loss at least the optimal remaining loss. Choosing a minimizing continuation for each observation attains the bound. Backward induction gives the policy for a bounded item. For unlimited nesting impose a terminating design or use the infimum over admissible terminating policies. For example, if all admissible runs terminate almost surely with a common integrable bound on total costs, bounded-depth truncations with bounded terminal loss converge uniformly when the bound also controls the worst-policy tail. Finite branching alone promises neither termination nor an attained optimum.

### (b) An exact loss for a hole-only index

Use a gate on two independent fair availability states $A,B$, with recalls themselves either zero or one. The previous compulsory move reveals $A$ exactly. There is one compulsory hole for $B$ with a second, always-mastered substep. Its compact bit is always correct for $B=1$ and a fair guess for $B=0$. Splitting it into two observed commits reveals $B$ exactly (and a correct trivial substep). Per-commit slip is zero. The extra commit costs $1/8$ in error units. Subtract the common cost of completing the item in compact form.

If $A=0$, the gate is already false and expansion saves zero error. If $A=1$, the best compact decision incurs error $1/4$ (the event $B=0$ and the guess passes), while expansion costs $1/8$ and eliminates the error. Expand exactly after $A=1$, for expected excess loss $1/16$. The hole has the same local prior, laws, time and slip in both histories. Every rule using only those local inputs expands with the same probability in both. Always compact costs $1/8$ on average, as does always expanded. Every mixture has that same loss, so the **best hole-only rule loses exactly $1/16$** relative to the adaptive optimum. Encoding the rest of the gate in the statistic would give it the missing nonlocal input.

### (c) Uncertain meaning of a compact answer

Put a shared model indicator $M$ in the posterior. In one model compact observations use the expansion's units, in the other they use the compiled unit's recall. Supply a joint prior including the compiled recall and its relation to the target. Update $M$ and recall together after each observation using that model's kernel. The same recursion solves the mixture problem. An expanded observation can change the predicted compact law through either posterior dependence or learning which model holds.

There is an exact prior-sensitivity test for finite policies. At a fixed decision state, hold each model's conditional prior fixed and vary $w=P(M=1\mid h)$. For every complete contingent plan $d$, **including its terminal reports**, compute its two conditional expected losses $L_0(d),L_1(d)$. For each first action $a$ take the lower envelope of $(1-w)L_0(d)+wL_1(d)$ over plans starting with $a$. An action works for every prior weight exactly when its envelope is on the overall lower envelope throughout $[0,1]$. This follows by total expectation before future observations. Check endpoints and all segment intersections. Equivalent predictive laws and target losses across models guarantee invariance. A single full plan optimal at both endpoints also suffices by linearity. For a **fixed full plan** endpoint optimality is necessary as well. For a common *first action* the optimal continuation can change with the weight, which is why the envelope test uses complete plans. The same infimum criterion applies to general kernels, without a finite intersection algorithm.

## C3. Which wrong answers to offer

### (a) Optimizing the actual menu experiment

A distribution on unrestricted answers does not specify what a player does when their preferred answer is unavailable. For instance, someone who would always choose $z$ can switch to either $c$ or $e$ on $\{c,e\}$ without changing their unrestricted distribution. Specify the menu-dependent response channel $W_M(y\mid d,e)$ for decision state $d$ (e.g. recalled or unavailable) and error type $e$, with a joint prior. One permissible model conditions each type's positive base masses on $M$. It needs a separately specified rule for zero surviving mass. A blind guesser has $W_M(y)=1/|M|$. Include positions, search failures and timeout as outcomes or covariates if they affect the channel. Specify the competent player's law as well.

For a target $T$ (decision state, error type among erroneous strategies, or their joint state), take the corresponding prior and marginal channel $p_M(y\mid t)$. With natural logs the expected information is

$$
 I_T(M)=\sum_{t,y}p(t)p_M(y\mid t)\log\frac{p_M(y\mid t)}{\sum_{t'}p(t')p_M(y\mid t')}.
$$

It is the expected log change from prior to posterior, by Bayes' formula. If the specification calls for directional evidence between two states as in §1.1 of the ask, substitute $D_{\rm KL}(W_{M,1}\Vert W_{M,0})$, using the full response or just the checker bit as actually logged. These objectives can rank menus differently. To distinguish mastery and then distinguish the errors conditional on nonmastery, give the latter its own conditional prior and weight. The chain rule gives the joint-information weights when error type is a fixed dummy under mastery.

Enumerate subsets of the finite grammar containing the correct move and the required coverage from (b), including real unsound alternatives for a decision. Reject those exceeding the size or search budget. Evaluate the displayed sum for each, or subtract $\lambda C(M)$ for priced search cost, and return all maximizers. Exhaustion proves global optimality. For two objectives with no stated exchange rate return the nondominated pairs, including any simultaneous maximizers. For a continuous recall target replace the sum over $t$ by a prior integral. If $\Omega$ itself is infinite, enumeration needs a finite effective candidate grammar or a separate optimization assumption. For example a blind guesser versus a perfect player has increasingly distinguishable responses on arbitrarily large finite menus and may have only a supremum without a size or price constraint.

### (b) Preserving the units

Specify what decisions the player must make to use a menu. Under the per-move model, write $D(M)$ for the set of distinct trained applicability detectors actually required by the decision protocol in that context. Coverage is unchanged exactly when $D(M)=D(\Omega)$. In the model that tests each displayed candidate's detector, label its targets by detector and take the image of $M$ under that labelling (provided the choice is genuine). Keep at least one active representative per required detector. If only recognizing the correct move is trained, a live wrong alternative and the same required recognition can suffice. A sole legal answer or a cue that solves the choice can bypass recognition. Mere presence of a target cannot prove its detector is needed by every valid method. For that stronger sense intersect over successful methods as in C1.

Under the model that tests each jointly competing confusable pair, form the graph of live discriminations in the current decision. With no other change, restricting alternatives induces the edges with **both endpoints in $M$**. Preserving each unrestricted edge requires its two endpoints. This suffices if each surviving pair still competes under the same protocol. When only pairs incident to the current correct move compete, use that star, not every pair of wrong options. With a sequential comparison policy check which edges the policy actually visits, and with several targets realizing one move check that the two distinct move alternatives still compete. Necessity follows because an unavailable alternative cannot be chosen over its rival. Sufficiency follows from the comparison rule. Neither equality of menu sizes nor equal blind-guess rates guarantees these set equalities.

### (c) The value and cost of grammar closure

Let $F$ be the full grammar, $J$ the chosen scalar information objective, and $C$ search cost. When $F$ is feasible its exact regret is

$$
 \max_{M\ {\rm feasible}}\{J(M)-J(F)+\lambda[C(F)-C(M)]\}.
$$

The maximum includes zero. Closure is optimal exactly when every competitor's information gain plus cost saving is nonpositive. A subset dominates for the two separate criteria if it has at least the information and at most the cost, with at least one strict inequality. If the response to each subset is obtainable by a state-independent randomized transformation of the full response, conditioning on the full response screens the target off from the transformed response. The information chain rule then gives $I_T(F)\ge I_T(M)$. This suffices for full-menu optimality with equal costs or a hard feasible cap and no cost penalty. Menu restriction via renormalizing choices does not in general have that property.

For a computed example, let competent and blind be equally likely, with the competent always correct. On an $m$-option menu, an incorrect response identifies blind. A correct response has probability $(m+1)/(2m)$ and posterior competent probability $m/(m+1)$. Thus $I_m=\log 2-[(m+1)/(2m)]H_2(1/(m+1))$, where $H_2$ is binary entropy in nats. Increasing $m$ strictly increases this information for $m\ge2$ (the smaller checker experiment is obtained by randomly turning some wrong answers into correct ones, strictly mixing the posteriors). With three grammar options and at least two required, a linear price $k$ per option makes the best pair strictly preferable exactly when $k>I_3-I_2$. Its advantage is $k-(I_3-I_2)$. This assumes either distractor covers the required decision. A coverage constraint requiring both distractors changes the feasible set.

Even unpriced full menus can lose information about *which error holds*. Give two equally likely error types unrestricted masses $0.9$ each on a common response $z$, and the remaining $0.1$ on $c$ for the first and $e$ for the second. On $\{c,e,z\}$ their mutual information is $0.1\log 2$. Conditioning on $\{c,e\}$ makes their answers disjoint, yielding $\log 2$. Here an erroneous strategy can sometimes answer correctly. Adding a sufficiently small positive prior on a third blind type preserves strict dominance by continuity on finite alphabets. Neither example requires search-time measurements.

### (d) Comparing items

Compare evidence by updating a **common** latent decision state with each item's own menu-conditioned likelihood, conditional also on the observed history that assigned the menu. For simple hypotheses the increment is $\log [p_M(y\mid1)/p_M(y\mid0)]$. For a persistent error type update its posterior jointly across items. Apply (b) first if the claim is coverage of the same units. For checker-only scoring with calibrated $p_M(\mathrm{pass}\mid R)=g_M+(1-s_M-g_M)R$, the score $(\mathbf 1_{\rm pass}-g_M)/(1-s_M-g_M)$ has expectation $R$ when the denominator is nonzero. Its variance and its likelihood still depend on the menu. Raw pass probabilities are identical for all $R$ exactly when the intercepts and slopes match, by evaluation at zero and one. A perfect-versus-blind item already has false-pass rate $1/m$. Unknown false-pass rates confound low recall with guessing. Without calibration hold the response channel fixed, including the alternatives, choice protocol and search conditions insofar as they affect it. Equal difficulty, equal expected information and equal realized evidence are three different comparability claims.

## C4. Later moves, uncovered units and previews

### (a) Likelihood on the state the player reached

Linearize a tree in its recorded execution order, retaining call and return attachments. If the record hides the order of interleaved events, sum over compatible orders under the execution model. Let $x$ include the current interface state and call stack, $z$ the latent learner state, and $k_i$ the move/menu/feedback protocol selected at observed history $h_i$. Specify a kernel $Q_{R,k_i}(o_i,x',z'\mid x,z,h_i)$ for the observation and next state. It includes the player's move or value, any local correctness mark, and the actual state update. Deterministic consequences enter as indicators. Place endogenous method, hover, retry and stop choices in the kernel. A randomized design choice whose probabilities depend only on observed history contributes a known factor if its joint probability is wanted.

With initial distribution $\alpha_0(x,z\mid R)$, propagate **unnormalized** weights

$$
 \alpha_{i+1}(x',z')=\sum_{x,z}\alpha_i(x,z)Q_{R,k_i}(o_i,x',z'\mid x,z,h_i),\qquad
 L(R)=\sum_{x,z}\alpha_n(x,z).
$$

Use integrals for continuous states and include the observed end/timeout if it is informative. This is repeated marginalization of the joint path law, hence exact at any nesting depth. A wrong value is substituted like any other. When it opens a new hole its entire kernel belongs on that branch. There is no factor for a hole never reached. If the value was hidden, sum over all values consistent with the checker and later observations. A derived checker mark or final pass recorded along with the moves that determine it contributes no independent evidence.

Local correctness is the correct *label*. Multiplying unconditional item scores for those labels is generally an incorrect likelihood. The exact factors are the conditional predictive probabilities given the entire retained past. Independent local Bernoulli factors suffice when the presented states are known, the model makes those bits conditionally independent given $R$ and the presentations in the sequential sense, and any other recorded choices or values have parameter-free conditional law given the retained record. More generally the bits are sufficient precisely when the conditional distribution of all finer recorded data given the bits (and known design) is parameter-free. This follows by likelihood factorization. Two repeated perfect uses of one shared bit have probability $R$ of two correct labels, even on a fixed route. Multiplying two marginal scores gives $R^2$. Two locally wrong options can also lead to distinct later menus and have different likelihood ratios. The forward recursion handles both effects.

For instance, draw a fair availability bit for $u$. Its first move is sound with probabilities $3/4$ when available and $1/4$ otherwise. A wrong value opens a new hole for an independent $v$ with recall $r_v$. That hole reports its bit perfectly. The next parent move, scored on the erroneous state, reports the original $u$ bit perfectly. The probability of the tree “wrong, hole correct, parent locally correct” is $(1/2)(1/4)r_v=r_v/8$. The wrong first move makes the posterior probability of available $u$ equal to $1/4$, so the conditional product $(1/2)r_v(1/4)$ agrees. Using the unconditional parent success rate $1/2$ would double the likelihood.

### (b) Censoring a branch without attributing its errors to earlier units

Let $D$ be a full record and $S=f(D)$ the retained record, including branch entry, retained history, and the censor marker. For covered parameters $\theta$ and any uncovered nuisance $\eta$, the observed-data likelihood is

$$
 p_{\theta,\eta}(s)=\sum_{d:f(d)=s}p_{\theta,\eta}(d).
$$

For random retention replace the indicator by the retention kernel. Keeping the whole branch and fitting its joint model is valid. Censoring at the observed instant an uncovered hole appears and ending **scoring** there is particularly simple. If the trigger is a deterministic function of retained observations and protocol, the normalized conditional law of the unscored future sums to one. The prefix likelihood includes the probability of reaching the trigger. If entry reveals a hidden choice, include its probability too. If scoring later resumes, integrate the hidden subtree's effects on the return value, learner state and resumed observations. Treating the two retained pieces as if they were adjacent moves needs a proof that this integration gives exactly that transition. Ignoring a random missingness mechanism in likelihood inference needs an appropriate ignorability condition, such as dependence only on observed data with distinct parameters. [Rubin, *Inference and missing data*](https://doi.org/10.1093/biomet/63.3.581)

Consistency requires identifiable covered parameters from the retained distribution, plus sampling conditions. For a concrete sufficient regime take independent replicate attempts, a finite parameter grid, and positive probabilities on the true support. The expected log likelihood advantage of truth over each alternative is the KL divergence of their retained laws. If each alternative with a different covered parameter has positive divergence, the law of large numbers and finiteness give consistent estimation of the covered parameter even if the nuisance itself is unidentified. The continuous analogue needs separation outside each neighborhood and uniform convergence (or another consistency argument). For adaptive repeated designs one needs adequate exposure to informative items. With two covered parameter values inducing the same retained law no estimator can be consistent at both. Integrating nuisance with a prior requires the specified shared or per-attempt nuisance model. Simply setting the uncovered recall to one has no such guarantee.

For example, let a first correct bit have probability $r$ and let only a wrong bit create the uncovered hole. Keeping completed attempts that avoided the hole and fitting the unconditional Bernoulli law gives an apparent success rate of one for every $0<r<1$. Retaining the branch indicator recovers the first bit in every attempt. Statistically retaining a branch does not certify course coverage. If a gate can require an uncovered unit on that branch, censoring its score cannot make the item satisfy coverage. For a coverage guarantee, design the gate to end the branch before the uncovered demand, with the consequential earlier score retained, or use a different eligible row. An off-gate practice log can still inform the covered units.

The exact information lost for hypotheses $P,Q$ with finite full-record KL is

$$
 D(P_D\Vert Q_D)-D(P_S\Vert Q_S)=\mathbb E_{P_S}D(P_{D\mid S}\Vert Q_{D\mid S}).
$$

Factor each full likelihood into retained and conditional parts to prove it. The Bayesian loss for the covered target alone is $I(\theta;D\mid S)$, by the same chain rule with nuisance integrated jointly. Either loss vanishes precisely when the discarded conditional law carries no further distinction in question (almost surely). It can be positive even if the subtree's named unit is uncovered.

### (c) Previews change affordable routes

Augment the state by the current tentative target, elapsed time, and all preview information the player retains after undo. A hover reveals its specified preview, undo restores the committed state, and only the drop commits. Charge inspection, switching and dwell time if the protocol does, even if undo has zero cost. Compare successful **legal executions** in the two systems, including exploratory strategies. A route credited with a unit must require that unit by the declared task semantics. If lucky blind drops count as successful unit-free routes, literal forcing can fail even without previews.

For each system $j$ and unit $u$, let $d^j$ and $d^j_{-u}$ be the cheapest success and cheapest success avoiding $u$, with infinity for an empty set. In a finite weighted graph with nonnegative costs and attained minima, the forced set at budget $b$ is

$$
 \{u:d^j\le b<d^j_{-u}\}.
$$

Indeed, feasibility and absence of an affordable avoiding path are necessary and sufficient. Compute both distances by shortest path, suppressing uses of $u$ for the second. Equivalently use the cheapest *using* path for the left inequality when testing one unit. With unattained infima use existence of a path of cost at most $b$ directly. For two feasible systems allowing every original execution under preview, the preview system has the same forced units **iff** every previously forced unit still has no affordable avoiding path. A preview cannot make a previously optional unit compulsory in this extension. Stochastic budgets require a success criterion. Under positive-probability semantics require positive attainable success and zero probability for every avoiding strategy to succeed by the deadline. For a guarantee on hidden inputs use policies that succeed across those inputs and price their worst case. A shortest omniscient path does not establish such a guarantee.

One explicit likelihood for hover data is a finite-horizon search process. At entry choose target $j$ with probability $q_z(j\mid h)$. At a visited $j$ draw a dwell with density $f_z(t\mid j,h)$ and then an action (switch to $k$, undo, or drop) with probability $p_z(a\mid j,t,h)$. A switch names the next target, an undo returns to an entry state, and a drop can have a separate correctness channel if correctness is stochastic. For a completed search multiply the entry probabilities, all dwell densities and event probabilities along the visited path, and the final response channel. A timeout during a dwell of elapsed duration $t$ contributes its conditional survival $1-F_z(t\mid j,h)$. Normalize the allowed transitions, exclude explosive paths, and marginalize $z$ and any hidden visits by (a). For decision target $T$, drop record $Y$, and hover history $H$, the extra information is $I(T;H\mid Y)$, positive exactly when the conditional hover law varies with $T$ given the drop on a set of positive probability. This follows by factoring $p(H,Y\mid T)$. Motor speed or curiosity can explain dwell differences, so use the conditional law after accounting for the specified nuisance distribution.

## C5. Where correction starts and which moves to explain

### (a) The first divergence can be a set

Use an independence relation on **occurrences** that permits adjacent swaps only when both orders are enabled and preserve labels, local verdicts, outputs, frame attachments, and the state relevant to every continuation. Equality of the final visible picture alone does not suffice if, for example, a return supplied the input to the other move. Represent call, fill and return boundaries explicitly where needed. Preserve causal links from a creating move to its hole and from the return to any use of its value. For ordinary trace equivalence use a fixed symmetric, irreflexive independence relation on action labels, with occurrences distinguished within each run. Its dependence order is generated by earlier/later pairs that may not swap. Its linear extensions are precisely the words reachable by adjacent independent swaps. To obtain a desired extension, bubble its first occurrence past its incomparable predecessors, then induct. For state-dependent swap rules use the finite graph of actually permitted swaps instead of assuming one partial order describes the class.

A **prefix** is any initial segment of any equivalent ordering. In the partial-order case it is a downward-closed set of occurrences (an ideal), with the inherited labels and tree structure. An attempt ideal $I$ is *compatible* if it is a prefix of at least one valid solution, up to the same swaps and a label-, attachment- and input-preserving matching. Include local verdicts and value distinctions needed for valid continuation. The family of compatible ideals is downward closed. Indeed, a prefix of a common prefix is still a prefix of both. A full failed attempt with an unsound event is outside this family.

Report the **minimal incompatible ideals** as the earliest evidence of divergence, and the **maximal compatible ideals** as possible places to resume. For one chronological ordering the first incompatible prefix recovers the ordinary first divergence. In a trace, the boundary crossings are compatible $I$ followed by one enabled occurrence $e$ with $I\cup\{e\}$ incompatible. For a minimal incompatible ideal any maximal event could have been last at that crossing. Two independent unsound moves can each be a singleton obstruction. Even individually sound moves may together be inconsistent with every single method. Choosing the first timestamp would attribute an order to this evidence that the problem itself does not require.

**Algorithm and proof.** Enumerate ideals of the finite attempt by extending with an enabled occurrence, and enumerate prefix ideals for each valid solution. Compare canonical isomorphism classes of the labelled prefixes, or exhaust the finite matchings when labels repeat. Retain the matching solutions and mark inclusion-minimal failures and inclusion-maximal successes. For state-dependent swaps enumerate equivalent full words on both sides, collect their initial segments with occurrence identities, and compare prefix classes by the allowed swaps. Use reachable prefix extension as the order. The enumeration is exponential or worse but finite. It enumerates exactly the definition, which depends only on the equivalence classes. A topological ordering, traversal order or renaming cannot change the reported family. To resume at one ideal the interface must be able to restore its state from the matched prefix, or the player must replay the necessary moves from an available checkpoint.

### (b) Choosing the reference depends on the cost of repair

Let $k_s$ be the greatest number of retained attempt commits in a compatible prefix of solution $s$ (count player commits, not bookkeeping events). Enumerate the matches above to find it. If preserving the most already-correct work is the objective, choose any $s$ maximizing $k_s$ and keep an attaining match. A declared secondary preference, such as shortest remaining guide, can select among ties. If the objective is least guide effort, optimize the specified edit or replay cost instead. The finite solution list makes both selections computable. Isomorphic ties admit a set-valued answer.

For instance, suppose legal repairs restore a common prefix, undo its complement at $d>0$ per attempt commit, and replay the remaining solution at $i>0$ per commit. For an attempt of length $n$ and solution length $n_s$ the exact repair cost is

$$
 E_s=d n+i n_s-(d+i)k_s.
$$

For fixed $s$ this is minimized by its longest match. A particular longest-match winner $s$ also minimizes cost **iff** $i(n_s-n_t)\le(d+i)(k_s-k_t)$ for every $t$, by subtraction. Equal solution lengths suffice for identical sets of winners. For equality of the sets in general require this inequality for every longest-match winner and strict inequality against each nonwinner. With unit costs, consider chains, attempted `a b x` with unsound `x`, valid `a b c d e f` and `a k`. The prefix lengths are two and one, but costs are five and three. The shorter reference wins on repair effort.

If the guide can retain matching work *after* a mismatch, specify the permitted tree edits. For example, with unit insertion/deletion costs, one can minimize over order-, label- and ancestry-preserving matched occurrences for which the unmatched nodes may legally be edited. A matching retaining $m$ commits costs $n+n_s-2m$ under these operations. Enumerate feasible matchings modulo allowed swaps, then maximize $m$ for each $s$. This gives the same agreement test by comparing these new costs at and outside the longest-prefix winners. Equal lengths alone need not suffice for this distance because a common embedded fragment need not be a common prefix. A syntactic match that depends on a value unavailable after repair cannot be reused in the guide. The intended script is a valid reference only insofar as the chosen objective admits it.

### (c) The least costly explanation that covers the error

Specify the diagnosed unit $u$ and a particular reference and restoration point. Mark every reference step whose declared scope contains $u$. If scope means the whole subtree, propagate the mark from **every** occurrence of $u$ to its containing steps. If annotations explain only their own commit, mark every such commit and open the enclosing holes needed to reach it. The annotation semantics must say what the player actually hears. An explanation at a parent counts for a child only if it explains that child's step. If an earlier required step precedes the proposed restart, include its explanation and player action in the guide, or choose an earlier restart if the script must be contiguous. A wrong final value may have several possible causal units. Use the supplied diagnosis, or cover the union of candidates when a guarantee for all of them is required. A reference omitting $u$ satisfies the literal step constraint vacuously. If remediation must actually teach $u$, restrict references to ones that exhibit it or add an explicit practice opportunity.

Here is a model with a closed-form optimum. Each required reference action is performed by the player. On a mandatory mark it is explained in advance at expected length $D_j$ (use words, moves or minutes consistently). Else the guide may use that same explanation, or name just the goal for expected initial length $A_j$. The latter incurs expected additional length $F_j$ conditional on failure, including any retry and direction. Let $p_j$ be the predicted probability of unaided success from the unit estimates and local context. Suppose steps then advance to the same next state and their costs add, with no learning or scheduling effects on later costs. Direct every mandatory mark. Direct any optional step exactly when

$$
 D_j < A_j+(1-p_j)F_j
$$

(with either action optimal at equality). The two sides are the expected lengths by conditioning on the first attempt. Additivity proves global optimality by replacing each optional action with the cheaper one. If both modes always consume one commit and length means only that count, both modes can have equal expected length for every recall.

The proposed stage-and-error rule is optimal in this model exactly when it covers every mandatory mark and its optional choices all achieve those minima. A unit occurring in two sibling holes needs explanation in both under the all-occurrences constraint. For an optional stage step take $D=3,A=1,F=4,p=1$. Directing it wastes two units of length. With the same costs and $p=0$ an optional earlier step saves two if directed. With coupled learning, shared explanations or informative retries, use the C2 recursion on the remaining script, posterior and set of still-required explanations, disallowing terminal states with outstanding marks. Include the actual transition and cost of direction, retry and restoration. Minimizing over reference matches too gives the shortest constrained guide when that is the primary objective.

## C6. What a fast guide can establish

### (a) Likelihood, calibration and identification

Define unaided by **commit before the reveal**. Start the clock when the goal becomes available. If the reveal wins the race, cancel the pending unaided response and start the directed clock. If the UI instead lets an initiated movement finish across the reveal, model that third case explicitly. An observed post-reveal drop alone cannot identify which case occurred. Timestamp ties need a fixed convention.

Here is one generative model. For player $p$, let $\eta_p$ contain motor and reading parameters. For example, take independent normal priors on the player's mean log motor time and mean log reading time (mean zero and variance one in fixed time units suffice), with independent lognormal event times of known log variances conditional on those means. Use pure motor calibration events with density $f_M$ and directed calibration events with density $f_{L+M}=f_L*f_M$ to update their **joint** posterior. Task-matched retrieval latencies or their identifiable parameters must also be specified. Per-player priors express uncertainty and are shared across that player's steps.

Let $z\in\{0,1\}$ indicate availability of the decision at a step. Conditional on $z,\eta_p,h$, let $a_{zb}(t)$ be the subdensity of the time to an unaided commit of correctness $b\in\{0,1\}$ if never interrupted. For example, convolve a retrieval/guess subdensity of verdict $b$ with $f_M$. The total mass can be less than one if some players would wait indefinitely. Write $S_z(t)=1-\sum_b\int_0^t a_{zb}(v)\,dv$. For the directed response let $d_{zb}(v\mid\delta,h,\eta_p)$ be the subdensity of verdict and time from reveal, conditional on having waited. One simple choice is $q_b(f_L*f_M)(v)$ with directed correctness probabilities $q_b$ summing to one. With continuous times the likelihood contribution given $z$ is

$$
 \begin{aligned}
 k_z(U,b,t)&=a_{zb}(t)\,\mathbf1_{0\le t<\delta},\\
 k_z(D,b,t)&=S_z(\delta)\,d_{zb}(t-\delta\mid\delta,h,\eta_p)\,\mathbf1_{t\ge\delta}.
 \end{aligned}
$$

Integrating the unaided line gives $1-S_z(\delta)$ and the completed directed line gives $S_z(\delta)$ when response is certain. At a timeout before reveal use $S_z(t)$. After reveal multiply $S_z(\delta)$ by directed survival. For discrete times allocate point masses according to the chosen tie convention. Include wrong commits and retries as separate observed events with the actual feedback and next-state kernel. The correctness of a prompted response can describe execution. In the simple common-$q_b$ model it supplies no further evidence about the unaided choice conditional on reaching reveal and the nuisance parameters. Reaching the reveal itself is evidence.

For fresh retrieval on each step use $P(z=1\mid R,h)=R_u(h)$ and mix the two lines over $z$ at that step. Multiply sequential conditional factors. For availability shared across uses, or changing through practice, sum over the latent path with its initial law and transitions as in C4. Integrate the **whole player's** likelihood over $p(\eta_p\mid\text{calibration})$ once, conditional also on $R$ if the prior couples them. Include each calibration or directed move only once. A delay set from observed history is a known design condition. A hint requested on an unrecorded cue requires a request model. To estimate pre-guide rather than current recall one must also specify how the failure selecting this guide, exposure to the script and earlier directions affect the starting and subsequent states.

**Identification.** With known nuisance and a fresh single-unit opportunity, the record law is $(1-R_u)k_0+R_u k_1$. Two recall values induce a difference of measures $(R_u-R'_u)(k_1-k_0)$. Thus distinct recalls are distinguishable exactly when the calibrated measures differ on an accessible event. For example, writing $A_z=P_z(U,\mathrm{correct}\mid\delta)$, the unaided-correct frequency has expectation $A_0+(A_1-A_0)R_u$. When $A_1\ne A_0$ this equation identifies $R_u$ in repeated comparable opportunities. A single timed observation updates uncertainty and generally does not determine an individual's parameter. Reobserving the *same* frozen availability bit indefinitely only reveals that draw. Consistent estimation of its Bernoulli probability requires fresh opportunities or an appropriate population/transition model.

With nuisance parameters or several units, recall is identifiable exactly when equality of the joint calibration and guide laws under the actual designs implies equality of the target recalls. On a finite candidate grid group identical distributions and inspect each group. Calibrations identifying $\eta_p$, known conditional latency laws, and informative single-unit opportunities for each $u$ suffice. In the lognormal example pure motor times identify the motor mean, and the mean directed time minus the mean motor time identifies the mean reading time under matched independent additions and known shape. Directed totals alone need not separate the components. A proper prior on an unobserved nuisance can select among observationally equivalent explanations without identifying them from data.

For an explicit obstruction let only available players respond unaided, always correctly, with total-time CDF $F$. Observe delays only up to $D$, and let post-reveal times and correctness have a common law. The timed unaided subdistribution up to $D$ is $R_uF(t)$. For any $R'_u>R_u>0$ replace $F$ on this interval by $(R_u/R'_u)F$ and put the remaining mass after $D$. The *entire* observed law, including reveal and directed times, agrees. This example admits a known constant motor time, so motor calibration alone cannot solve retrieval censoring. If the two unaided rates $A_0,A_1$ are unknown but shared with $A_1>A_0$ at a common delay and context, population unaided-correct rates still order recalls. With unrestricted player-specific latency the order can reverse because $0.9\cdot0.2<0.4\cdot0.9$ when guessing is absent. Identical known delays by themselves do not equalize the opportunity to respond.

### (b) The best time to reveal

Choose an information target $T$ (the recall vector or a prespecified mastery event), a time price $\lambda$, legal delays, and which waiting time to charge. For instance, charge the full delay only on steps that reach direction, giving expected minutes $w(\delta)=\delta P(D\mid h,\delta)$ for a step without early timeouts. If only intrinsically nonretrieving players incur the cost, use $\delta P(\text{would never retrieve}\mid h)$ under that model. Charging everyone's time before reveal instead gives $\mathbb E[\min(T_{\rm commit},\delta)\mid h]$. These specifications can produce different optimal delays.

Compute the Bayesian predictive record measure $K_{t,\delta}$ conditional on $T=t,h$ by (a), integrating nuisance with its conditional posterior. Let $\bar K_\delta$ be its prior-predictive mixture at $h$. A one-step optimum maximizes

$$
 \mathcal I(h,\delta)-\lambda w(\delta),\qquad
 \mathcal I(h,\delta)=\mathbb E_{T\mid h} D(K_{T,\delta}\Vert\bar K_\delta).
$$

Enumerate the allowed delays, or globally optimize this function on the allowed interval including its boundaries and any atoms. A finite set or compact interval with upper semicontinuous payoff attains its maximum. Otherwise use the supremum and an arbitrarily near-optimal admissible delay when the supremum is finite. For a remaining guide, add $\mathbb E_o V(h,\delta,o)$ before taking the maximum, with zero continuation at the end. Keep the joint posterior on target, nuisance and any learning state. By the chain rule the sum of conditional information gains is information about the **same target** in the full guide. By iterated expectation the waiting costs add. This proves the adaptive recursion. If the target is final mastery changed by teaching, specify that terminal utility and the learning kernel instead of summing gains about different successive recalls.

For a simple exact optimum let $T$ be a fair binary recall state. An available player commits at time $\tau>0$ and an unavailable one always waits. Use a discrete clock, give the commit priority at a tie, and let directed times and verdicts have a common conditional law. Below $\tau$ the record has zero information and everyone waits. At or above $\tau$ it reveals $T$ perfectly and half reach direction. Among delays including $0$ and $\tau$ the optimum is $\tau$ if $\log 2>\lambda\tau/2$, zero if the inequality reverses, and either at equality (for positive price). This dependence on retrieval time, prior and price precludes a universal number of seconds.

### (c) When the evidence changes the schedule

Evaluate each action at the time for which it claims readiness. For shortening, let $G_s$ mean the omitted lesson segment is unnecessary under the shortened path. For advancing a gate, let $G_a$ mean readiness **now** for that gate (or predicted passage if that is the declared criterion). For skipping a review, let $G_r$ mean adequate retention through the specified next checkpoint **without that review**. For each use the joint model of recall, learning, forgetting and the action's consequences to compute $p_j=P(G_j\mid h)$ from the guide, calibration and earlier observations. Timing alone specifies neither the future retention curve nor the benefit of a lesson segment. Two models agreeing on the whole guide can assign different recall after an omitted review, so a numerical skip threshold in seconds cannot be deduced from the guide record.

For action $j$ let $C_{+,j}$ be its incremental loss when unsafe and $C_{-,j}$ the cost of retaining the normal schedule when the change would have been safe. With zero loss for the other two cases, act exactly when

$$
 C_{+,j}(1-p_j)\le C_{-,j}p_j.
$$

This compares the two conditional expected losses, and gives a separate threshold $C_{+,j}/(C_{+,j}+C_{-,j})$ for each action with positive denominator. An advanced gate can still reject an unready player, so its false-advance loss can simply be the cost of the premature test. A gate's pass/fail rule then applies at the earlier time. If actions interact, evaluate their feasible combinations or continuation policies by expected loss. For a required conditional unsafe-action bound $\alpha_j$, also require $1-p_j\le\alpha_j$.

The error rates can be computed **before** adopting any of the three rules. Write $b_j(h)$ for the probability of taking the action under the policy and average over the guide histories of the eligible population, including how it entered the guide. Then

$$
 \begin{aligned}
 P(\text{unsafe action})&=\mathbb E[b_j(1-p_j)], &
 P(\text{missed safe action})&=\mathbb E[(1-b_j)p_j],\\
 \mathrm{FPR}_j&=\mathbb E[b_j(1-p_j)]/\mathbb E[1-p_j], &
 \mathrm{FNR}_j&=\mathbb E[(1-b_j)p_j]/\mathbb E[p_j].
 \end{aligned}
$$

Among acted-on histories the unsafe fraction is $\mathbb E[b_j(1-p_j)]/\mathbb E[b_j]$. Each formula follows by conditioning on $h$ and is defined when its denominator is positive. Use $G_s,G_a,G_r$ respectively to obtain the shortening, advancement and skip rates. These are model-based rates. A posterior cutoff bounds the average unsafe fraction among actions under calibration. It need not bound the FPR among all unsafe learners. Calculate the latter with its own denominator when that is the promised guarantee.

For example, suppose readiness is a fair binary state and an unaided correct commit before a fixed reveal has probability $4/5$ if ready and $1/5$ otherwise. Assume no other informative signal. Acting only on this event advances half the players. For an early gate this yields false-advance and missed-ready rates of $1/5$ in their respective classes, and an unsafe fraction of $1/5$ among advances. A skipped review can use these same numbers only if its *future retention* event has this joint law with the signal.

**Gate evidence is a structural constraint.** Under the project's current rule an ordinary guided redo can shorten teaching, bring a test forward, or change a later review. Certification still requires a scored gate row for each newly introduced unit, with only earlier co-requirements, and gate passage must actually depend on that row. Perfect posterior confidence from another record cannot make a pass depend on a missing score. A guide opportunity can itself *serve as* the row only under the gate protocol. Its unaided first decision must be a covered, discriminating test opportunity for the target. Fix the score, including errors or failure to respond, before direction. That score must be able to change the gate result. Any preceding cues, script memory or selection into the guide must preserve the claimed requirement and scoring law. Every certifying path must satisfy the evidence rule, including for players who never enter the correction. A prompted imitation of the move supplies no such decision opportunity. Thus the format can contain a qualifying row, while a fast completion of the usual guide has scheduling value on its own. [Project decisions on fast guides](../../decisions.md) · [Coverage and evidence conditions, §7.9](../15-skill-structure-formulation.md)

## C7. Updating each unit from correctness and time

### (a) A joint model with time spent on other units

Measure **exclusive** wall time between successive recorded events, suspending the parent's clock while a child owns the interaction. Inclusive parent duration is a sum of intervals and must not be scored again as an independent time. Planning a child during a parent pause can still change the parent's exclusive interval. Give each opportunity $i$ a requirement row $A_i$ and a row $L_i$ of nonnegative, known timing weights on the units the player could be working on in that context. An off-owner weight represents leakage. Use the state *before* the interval to select the rows, including pending or anticipated work. If the player's plan is unobserved, give it a transition law and integrate it. Using a future branch to choose the row retrospectively generally selects on performance.

One tractable model uses positive recalls $r_u$ and weaknesses $m_u=-\log r_u$. Conditional on the current $m$, draw a fresh retrieval bit $X_{iu}$ with probability $r_u$ for each required unit, independently in this example. The ideal verdict is their conjunction (take $A_i$ as a zero-one row). Pass the verdict through calibrated guess/slip probabilities $g_i,s_i$. For a locally scored bit $Y_i$ and exclusive time $T_i>0$ this gives

$$
 \begin{aligned}
 p_i&=P(Y_i=1\mid m,h)=g_i+(1-s_i-g_i)e^{-A_i m},\\
 \log T_i\mid Y_i=y,m,h,\eta_p&\sim N(\mu_i(h)+\eta_p+L_i m+\gamma_i y,\sigma_i^2).
 \end{aligned}
$$

The intercept $\eta_p$ represents player speed and can be measured on calibration moves. The parameters $\mu_i,\gamma_i,\sigma_i$ specify the task and correctness effect. Reading and motor clocks from C6 can be used for prompted steps. This model lets two equally correct moves have different times depending on the owner's memory and time spent planning other units. Conditional on $m$ the local density is a Bernoulli mass times the displayed lognormal density (including its $1/T_i$ factor). A compact conjunction observes one bit and time for the whole call. If compact means a distinct compiled recall, switch its requirement and timing rows as in C2c. For an expanded call score the exclusive observations it really emits. If several wrong values share a bit, specify their conditional distribution for branching.

For the whole tree, use the C4 forward recursion with this local joint density, the response-value and branch kernels, and the scheduler's memory transition conditional on the *latent retrievals* and practice. Sum the joint bit/response/transition product over $X_i$ **after** applying the corresponding transition. The marginal expression $p_i$ alone discards this coupling. Integrate a shared speed once. Time censoring contributes integrated tail mass, and an informative time limit also affects which moves are reached. This constructs a normalized path law by successive conditioning.

There is a sharp rank test in the fixed-memory, calibrated version. Consider repeatable or reachable contexts with known rows and positive exposure, with no additional memory-dependent signals from assignment, values or stopping beyond the recorded channels. Invert each informative success probability to obtain $A_i m=-\log[(p_i-g_i)/(1-s_i-g_i)]$. Each conditional mean of log time gives $L_i m$ after subtracting the known offsets. Thus two memories are indistinguishable exactly when their difference lies in the nullspace of the matrix stacking the informative $A_i$ and timing rows $L_i$. This follows in both directions because those projections determine the entire local distributions and hence, by induction, every tree probability. On a constrained parameter space require that the nullspace contain no nonzero *feasible difference*. Full column rank is necessary and sufficient on an open parameter domain. If speed is unknown, append a speed column (zero for correctness, one for timing) and any calibration rows. Identification of memory alone permits null directions only in nuisance coordinates. With changing memories the exact condition is injectivity of the resulting trajectory laws in the memory parameter of interest, as in C6a. A single noisy tree gives a posterior, not exact recovery of every instantaneous memory state.

For two units, a sole compact conjunction yields the correctness projection $(1,1)$. A timing row $(1/2,1/2)$ supplies the same direction, so swapping strengths is invisible. A calibrated timing row $(3/4,1/4)$ separates them by giving an independent second equation. Unknown leakage can instead confound the weights and the strengths. For example, swapping both strengths and both unknown weights preserves the conjunction and the time distribution. Identification then needs constraints or additional contexts that break that symmetry. Near-proportional rows can identify in principle while conveying little precision in finite data.

### (b) What the scheduler should update

For each performed occurrence compute the posterior of its retrieval and post-practice memory conditional on the record. A forward pass gives the filtered memory at each step. To attribute an earlier outcome using later evidence, multiply each candidate transition weight by the likelihood of the remaining observed suffix from its resulting state, computed backwards by summing the same kernels. Normalize and marginalize to obtain $P(X_{iu}=1\mid D)$ and the joint posterior of the new scheduler state. This is Bayes' formula on the full path. An exact observed retrieval is a point mass. An ambiguous compact failure yields soft, usually **correlated** outcomes. For example, with two independent fair retrievals and a noiseless compact AND, given failure each unit succeeded with probability $1/3$ and both succeeding has probability zero. Advancing two independent scheduler states using only their means would put mass on an impossible joint outcome. Carry the joint belief for decisions whose value depends on it.

Distinguish a censored response to a performed opportunity from an unexecuted step. For the former integrate over its possible outcomes and practice transitions. The latter supplies neither a retrieval observation nor practice. A wrong return changes the local state for every later update. If the uncovered branch is censored, apply C4b, including its entry and any information in the resumed parent. The same interval can inform two units through $L_i$ while remaining one observation. Giving each a separate copy of its likelihood would count it twice.

“Slow but right” has an exact interpretation after the player-speed and branch adjustments. For a chosen pair of target states, strong $S$ and weak $W$, the Bayes factor is

$$
 \frac{P(Y=1\mid S,h)}{P(Y=1\mid W,h)}
 \frac{f(t\mid Y=1,S,h)}{f(t\mid Y=1,W,h)}.
$$

Integrate other units and nuisance under their respective conditional posteriors. If the second ratio is below one, time weakens the evidence conveyed by correctness alone. If the product remains above one it is still positive evidence for strength. Below one the joint observation favors weakness. A ratio of one for time warrants the ordinary correctness update. This also works with a slow-time tail event in place of a density. A truly observed successful retrieval remains a success in a scheduler transition conditioned on that bit. It is the inference about memory that can be weak. A different physical practice gain for slow successes requires a transition law with that dependence. Under substantial leakage an interval that was slow for the parent may give evidence about the child instead.

### (c) Planner loss under the three observation schemes

Hold practice actions, underlying transitions, time costs and rewards **fixed** when comparing observations. Expanding an actual hole may change all four (C2). Let $F$ denote full observations, $C$ the call-tree record, and $B$ the item bit. For an information-only comparison, make $B$ a recorded function of $C$, and let $F$ include $C$ and all component outcomes. More generally require sequential, state-independent simulations of each coarser record from the finer history for the same actions. Then the optimal expected return satisfies $V_F\ge V_C\ge V_B$ because the finer planner can simulate the coarser planner. The original scheduler's **bits alone** need not dominate a timed tree. For example a deterministic correct bit in two memory states gives identical bit records, while a discriminating timing row distinguishes them. To transfer an upper bound from a bits-only oracle one must supply a simulation, e.g. extra timing and path data are conditionally independent of memory and future transitions given the component bits and observed protocol. Conversely, a checker-only compact failure may hide which component failed. Without a nesting assumption there is no general ordering between these two actual experiments.

Here are explicit bounds for the nested comparison. For a single observation followed by a scheduling decision suppose the payoff lies in an interval of width $W$. For fine record $Y$ and coarse $S=f(Y)$, simulate a fine policy by guessing the most probable missing fine record given $S$ and copying its action. On a match the actions coincide, and elsewhere their payoffs differ by at most $W$. Hence for discrete missing data

$$
 0\le V_Y-V_S\le W\,\mathbb E[1-\max_y P(Y=y\mid S)].
$$

This counts only missing component outcomes when the common part contains continuous times. For general data or a small action set one can instead guess the fine planner's *action* given $S$, with the same proof. An exact value for a specified terminal decision is $\mathbb E[\max_a\mathbb E(U_a\mid Y)]-\mathbb E[\max_a\mathbb E(U_a\mid S)]$. These formulas allow either gap to vanish even when different records remain possible.

For a structural bound, fix a known tree of $n$ binary component **instances**, with observable outcomes on all expanded instances and $k$ disjoint compact groups of sizes $m_j$ hiding $h=\sum_j m_j=\rho n$ individual bits. Assume a noiseless conjunction per group, a final conjunction, and common or uninformative side channels. For nested compact calls count each hidden instance once under its outermost observed compact call. After seeing $C$, a passing group has one possible outcome vector, a failing group has $2^{m_j}-1$. The largest conditional mass among $N$ compatible vectors is at least $1/N$. Consequently

$$
 V_F-V_C\le W\,\mathbb E\!\left[1-\frac{1}{\prod_{j:\,\mathrm{fail}}(2^{m_j}-1)}\right]\le W(1-2^{-h}).
$$

The empty product is one. A singleton noiseless compact bit loses nothing. Conversely $C$ contains $r=n-h+k$ bits. When $B$ passes they are all one. After failure at most $2^r-1$ patterns remain. For $r\ge1$,

$$
 V_C-V_B\le W\,P(B=0)\left(1-\frac1{2^r-1}\right).
$$

The fiber-size bounds are sharp for unrestricted bounded terminal payoffs. Put a uniform prior on the compatible vectors of the largest fiber, and pay $W$ for taking the review action indexed by the true vector. Fine data earn $W$, coarse data earn $W/N$. For the second bound put the prior on one component vector for each failing tree pattern. If compact answers are noisy, count all compatible patterns under the actual channel or use posterior masses directly. If methods or hidden identities vary, include their uncertainty among the missing observations.

Depth enters only through additional structure. For example, with root at depth zero, outdegree at most $b$, depth at most $d$ in the fully expanded tree, and at most $l$ component instances owned by any one node, $n\le l\sum_{j=0}^d b^j$. Substituting this in $W(1-2^{-\rho n})$ gives a bound in terms of depth and hidden share. For $r$ use the actual number of observed bits or its upper bound $n$. A share of **distinct units** needs an occurrence bound before it can be used for $\rho$. With unbounded width or unbounded commits per node, depth and share alone cannot give a nontrivial worst-case guarantee. Even at depth one a compact child can hide which one of $m$ units failed, each equally likely, with the same compact fail bit and times. Reviewing that particular unit pays $W$, giving loss is $W(1-1/m)$. Pad with known expanded successes to make the hidden share arbitrarily small or keep it at a prescribed positive rational fraction as $m$ grows. At the same shape and share the loss is zero when only the conjunction matters. Expanded instances can similarly reveal which of many units failed while the whole-item bit is constant, giving a tree-over-bit gain arbitrarily close to $W$. Thus a percentage alone also gives no guaranteed positive gain.

For a multistep scheduler, compute exact values with the C2 belief recursion using each observation kernel and the scheduler's reward/transition law. A finite-horizon bound follows by the same copying argument. Run the fine optimal policy virtually from successively reconstructed records. On the true fine-policy trajectory let $\epsilon_i$ bound the probability of a wrong reconstruction at decision $i$ given access to its correct past and the current coarse record (or use its average error over that trajectory). Couple the two policies until the first such error. By the union bound the gap is at most $W_{\rm total}\min(1,\sum_i\epsilon_i)$, where $W_{\rm total}$ bounds the span of total return. The fiber or posterior bounds above give admissible $\epsilon_i$ when their assumptions hold at every visited item. With discounted rewards of per-period span $w$, the cost of the first mismatch at period $i$ is at most $w\beta^i/(1-\beta)$ from period zero. Sum these terms times their mismatch probability bounds for a discounted bound. Compactness, depth and timing can affect that bound only through the missing decision-relevant information, the transition law and the value at stake. A proof for an optimal fully observed schedule transfers exactly if a tree-based policy attains the same value, for instance when the tree determines an optimal fine action at every reachable decision. Otherwise planning must use the posterior, and a full-information guarantee needs a loss term.
