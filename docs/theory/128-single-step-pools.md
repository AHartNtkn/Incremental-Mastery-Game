# 128. Single-step pools large enough for a lesson

**Status:** resolution (Claude, 2026-12-02; §4 2026-12-03), built; §3 is
settled by note 129 §3; §4 is built. The pool's target size is now
POOL_PROBLEMS (note 129), not one lesson's 7; §2's fill rule applies to
it unchanged. Governs: a written anchor's posed pool:
content/grade4/procedure/tools/instances.py (harvest). Update this line
and the index row when it becomes a rule (CLAUDE.md, "How to settle an
open question" step 4).

**The question.** Anthony, 2026-12-02 03:00: "I don't think a retry
should repeat the same problem." The game now poses an unseen problem
whenever the item's pool has one (decision 2026-12-02 "No problem is
posed twice while an unseen one is left"). One lesson poses up to
1 + LESSON_WRONG_ANSWERS + MAX_SCORED = 1 + 3 + 3 = 7 problems (the worked
example, the practice instances, the scored items). On 2026-12-02, 44 of
grade 4's 284 families had pools below that, every one a written anchor
(`step:<rule>`, one step posed alone). Can their pools be grown by the
governing procedure, and where they cannot, what follows?

## 1. Why the pools were small

`tools/instances.py` gives a written anchor the input tuples (of the
anchor's own arity) at which its step occurs in the stored worked
solutions: the bank's and the posed pools' (ten draws per family, P §7.3
"about ten stored problems per skill"), plus any Θ the anchor stores
(note 77's declared domain). It kept only tuples of the anchor's own
arity, the form of the step's first use; note 77 rule 3 takes every
input tuple the bank shows, and a production such as `pv.term_thousands`
occurs in several forms (a count of thousands, or a digit with its place),
so the pool now holds every form, each instance written in its own form
(grade 4 LOG item 88: 30 anchors' steps occur in more than one form). So
an anchor's pool was bounded by how often
the step happened to occur in about ten draws of each family that uses
it, not by the draws' support. Measured with 300 further draws per using
family: `fac.is_prime` takes 59 distinct tuples, `frac.meth_one` 10,
`pv.tens_count` 54, `mix.meth_convert` over a thousand, against pools of
3, 1, 4 and 3.

## 2. The rule (built)

Where an anchor's Θ holds fewer than SEEDS + 1 tuples, it is filled from
further draws of the families whose stored solutions use the step: the
same draws as the pool (`pool.draw`, seeds `harvest:<family>:<k>`), worked
by the same solvers, in round robin, until Θ holds SEEDS + 1 tuples, or
the draws' Good–Turing estimate of their unseen support (the share of
drawn occurrences whose tuple was drawn once) is zero, or `pool.TRIES`
rounds. A tuple counts once per drawn problem, and the Good–Turing stop
applies only after SEEDS + 1 drawn occurrences: a tuple every draw makes
(a decision with few cases) otherwise read as nothing unseen after two
draws. A choice step (one with no `run`) keeps the first result drawn for
a tuple. Each new tuple's result is checked against the production's `run`
and `check`, and its instance is written by `split_anchor.single_step`, as
before. Nothing is invented: every tuple is one the source-estimated
draws produce (P §7.2), and SEEDS is the existing per-skill count.

The stop rule is the standard estimator of the probability that the next
draw shows a tuple not yet seen; it needs no constant of its own, and it
stops at once on a support the draws have exhausted, which a fixed draw
count does not (a first version that drew `pool.TRIES` rounds on every
short anchor ran past ten minutes, against the 15-minute limit on a run).

Result on grade 4: the instances stage runs in about 13 seconds; 8
anchors reach a full lesson (among them `fac.is_prime`, `frac.meth_one`,
`mix.meth_convert`, `mix.meth_wholes`, `cnt.meth_choose`, `cnt.meth_next`,
`pv.tens_count`, `pv.term_hundred_thousands`); the gates report no new
failure (G4 one more pass; G10, G12, G14, G16 unchanged).

## 3. Pools that cannot grow: the domain is exhausted

For 24 of the short anchors the step's input is a finite symbolic set and
the pool already holds all of it: a relation sign (`test.is_less`,
`test.is_equal`, `test.is_greater`, `test.relation`, `cmp.*`, `card.*`,
`dist.decide_from_candidate`, `ins.decide_here`, `frac.via_gap`,
`rnd.decide_down_half`, `mix.decide_wholes_differ`), a truth value
(`logic.and`, `logic.and_not`, `fac.decide_go_on`), a side
(`ang.decide_inner`), a shape name (`geo.side_count`, `ang.full_turn`), a
unit pair (`unit.factor`). No draw can add a problem there, and none is needed: the pool holds the
step's whole domain, so a player who knows every problem in it holds the
skill, and a right answer on a seen problem is evidence of it. Such a
step is posed as its whole domain, and where even that is guessed above
the bound it is no unit ([note 137](137-finite-steps-are-not-units.md)).

## 4. Steps whose sampled inputs are few (resolved 2026-12-03)

Twelve numeric steps (`div.self`, `fac.recall_pair`, `geo.is_square`,
`rect.meth_divide`, `rect.meth_one`, `rect.meth_recall`, `dec.in_units`,
`ord.by_places`, `pv.all_zero`, `pv.half_unit`, `scale.one_interval`,
`test.zero`) took only 1 to 6 distinct inputs in the draws; with the pool
at POOL_PROBLEMS = 30 (note 129), 35 written anchors were short. Sampling
every administration under the current specifications (grade 4 LOG item
88, note 39 S2) added none of their inputs. So the question is the one
this section left: what a written anchor's pool is when its sampled inputs
are fewer than a pool.

**The problem.** A written anchor poses its step alone. Its pool must hold
min(POOL_PROBLEMS, |V|) distinct problems, V being the step's domain on D:
the inputs at which the step occurs in worked solutions of D's problems
(note 137 §2). A pool below that is short of D; a pool that holds all of V
is complete at any size (§3). The sampled problems and their families'
draws estimate V from below (§2 stops when the draws show nothing unseen).
Two things can make the estimate short of V, and each has its own answer.

1. **The input is a symbol of a finite carrier.** A digit, a pair of
   relation signs, a unit or a pair of units, a shape's name, a place's
   unit, a row of empty places, a square fact or a double recalled as a
   fact: V is the carrier's values that the production admits, whatever
   the draws show. It is declared as the step's `domain` (note 137 §3
   rule 3) and the pool is V, posed whole or the step made local by note
   137's test. Grade 4 declares 15 more: `pv.digit_up`, `pv.zero_out`,
   `test.even`, `rnd.decide_down`, `pv.add_ten` (a digit), `sub.lend` (a
   digit, or the 10 a place holds after lending), `pv.term_hundred_thousands`
   (the nonzero digit of that place), `mul.double` (0 to 12, LOG item 82),
   `mul.square_fact` (1 × 1 to 10 × 10), `frac.via_benchmark`,
   `unit.compare`, `unit.factor`, `geo.side_count`, `pv.half_unit` (10 to
   1,000,000) and `pv.all_zero` (two to six places, the widest chart D
   shows). Three of them give g* > MAX_GUESS and are local (`pv.zero_out`
   and `pv.all_zero` answer 0 on every input, g* = 1; `geo.side_count`,
   g* = 1/3); the other twelve are posed whole.
2. **The input is a number.** A step that computes on numbers has as many
   problems as its production admits: no source, standard or sampled size
   bounds them (Anthony 12-02 16:38: "Sources can inform what content a
   topic contains. That's it"; 16:39: "Why would we care about a skills
   range at all?"), and only a step whose inputs are a finite carrier's
   symbols, recalled as a table, has a finite problem set (case 1). So
   where the sampled problems and their draws leave the pool short, it is
   filled with authored problems and worked solutions (note 39 S6;
   Anthony 12-02 19:52), up to POOL_PROBLEMS. The candidates are every
   input the production admits (`in_bounds`), explored over the whole
   numbers to 100 and every one- or two-digit number times a power of ten
   to 9,900,000, decimals as tenths and hundredths of those, both truth
   values, and the symbols the sampled tuples show; a port the production
   ties to another (a number divided by itself) moves with it, and ports
   bound together (a rectangle's area and its sides) are explored jointly.
   The exploration bounds the run only, as a generator's settings do for a
   family's pool (P §7.3 step 1). Each candidate's result is the
   production's run, or for a choice its pick where the check accepts it.
   The pool takes them after every sampled and drawn input, farthest first
   by the pool's distance, which spreads them over every order of
   magnitude the production admits, with a new result before a repeated
   one. Appropriateness is judged by P's gates on the compiled items, as
   for every pool member (G10 solvability, G11 presentation, G14, G16).
   Their worked solutions are the production's own step, written by
   `split_anchor.single_step`; they are marked `authored`.

**A choice with several right picks.** `fac.recall_pair` recalls a factor
pair of a number from the times tables, and every pair its check accepts is
right; the item takes any of them (decision 2026-12-01 "Items are
playgrounds"). So the pick the written worked solution stores decides
nothing a player is judged on, and one fixed rule serves: the pair with the
least factor above 1, or 1 and the number where it has no other
(`productions.py` `pick`).

**Built.** `productions.py` declares the 15 domains and `fac.recall_pair`'s
pick; `tools/instances.py` `authored` writes the candidates and `chosen`
picks them; `tools/record.py` `anchor_results` adds the results of the
declared domains and of the first authored picks to R_T, so each is a
detent of its board (note 78 rule 5). `rect.meth_one`, `rect.meth_divide`
and `rect.meth_recall` state that the sides shown make the area, and
`cnt.level` that its figure has 1 to 20 intervals, as `cnt.intervals`
does: a figure the display draws.

**Result on grade 4** (2026-12-03). Note 137's test makes 26 steps local
(was 23) and the DAG has 273 skills (was 276); the 12 finite steps above
are posed whole; 308 authored problems fill 17 anchors, and every written
anchor now holds 30 problems or its whole finite domain.
