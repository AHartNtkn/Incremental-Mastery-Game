# 128. Single-step pools large enough for a lesson

**Status:** resolution in part (Claude, 2026-12-02), built for §2;
§3 is settled by note 129 §3; §4 is open. The pool's target size is now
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

## 4. Open: numeric steps whose sampled inputs are few

The other 12 (`div.self`, `fac.recall_pair`, `geo.is_square`,
`rect.meth_divide`, `rect.meth_one`, `rect.meth_recall`, `dec.in_units`,
`ord.by_places`, `pv.all_zero`, `pv.half_unit`, `scale.one_interval`,
`test.zero`) take numbers, so their production admits more inputs than
the draws show. The draws, estimated from the sampled exam problems, give
these steps only 1 to 6 distinct inputs (several occur on one sampled
problem whose family is refused, `other_rectangle`). Two routes are
governed, and neither is a choice to make here:

- sample more source problems (note 39, note 50) whose worked solutions
  use these steps, so their draws widen (pooling every MCAS and New York
  form under the current specifications, 2018–2026, added none: no new
  item is solved through `other_rectangle`, and `pv.all_zero`,
  `pv.half_unit`, `test.zero`, `div.self`, `dec.in_units` and
  `scale.one_interval` take inputs their meaning fixes, so they belong
  with §3 more than here; grade 4 LOG item 88); or
- decide, as a rule of procedure P, what a written anchor's Θ is when the
  sampled inputs are fewer than a lesson poses: whether such a step is
  posed alone at all, or only inside sampled rows (note 77 step 1).

The second is a procedure question for the research programme; it is
listed in design.md Part D. For the steps whose input their meaning fixes
(their answer is the same on every problem), [note 135](135-constant-answer-steps.md)
settles it: such a step is posed alone, and its one answer is the unit.
