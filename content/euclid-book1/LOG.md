# Build log: judgment calls in batch 1

Each entry records what came up while writing `traces.py` and running
`build.py`, then the general procedure question it raises. The questions are
stated without Euclid and need no learner data; they are collected,
subject-free, in [theory note 23](../../docs/theory/23-open-problem-procedure-inputs.md).

## 1. The format choice decides whether there is a DAG at all

`report.md` shows the three format families side by side on the same traces.
With whole problems only, 22 atoms and 28 requirement edges, but 4 of the
atom merges (for instance a construction tool merged with the decision to use
it) only reflect that batch 1 has few problems. With prefix supply, 27 atoms
and 26 edges, oriented from later steps to earlier ones. With free supply,
which the declarations admit, 27 atoms and **no edges**.

So under the declared formats, the requirement order is empty and every edge
of the shipped DAG has to come from §7.9 item 2: anchor contexts and a gate
prior. Item 2 says how to choose given a prior, not where the prior comes
from. Writing one, I found myself reaching for "you need to know what SAS
says before you choose between SAS and SSS", which is a gate claim about
learning, not a requirement. Nothing in the procedure checks it.
→ note 23, Q1 (pre-data gate prior), Q2 (the flat-DAG optimum).

## 2. A decision step has no natural "conclusion"

The typing key needs a typed conclusion. Infer and execute steps have one
(seg_eq, circle). A choose step outputs a selection among rules, and a
recognize step outputs a located configuration. I wrote `ang_eq|seg_eq` and
`tri_pair`, which are ad hoc: a different writer would get different keys.
→ note 23, Q3.

## 3. The schema field is free text

Keys differ on the rule/schema field ("SAS: remaining angles equal" against
"SSS: corresponding angles equal"). That is right, but equality of keys now
depends on how the schema is worded, which brings naming back in. Two
wordings of one rule would give two types; one wording for two rules would
merge them. → note 23, Q3.

## 4. Which route a stage teaches, and when tools unlock

`copy-segment-to-point` has a route that uses the equilateral-triangle tool
and one that does the construction inline. §7.9 item 6 says to plan on the
state graph with each tool's unlock rule, but who sets the unlock rule? An
early unlock makes later traces short and removes inline practice; a late
one makes them long. Nothing prices this choice. → note 23, Q4.

## 5. "New riders" has no distribution yet

D now includes riders nobody has written. Batch 1 has three hand-picked
riders, which is not a sample from anything. §7.9 item 7 says a finite
skill set covers new problems only with a generator whose signature space
is provably finite. No rider generator for this subject exists. Writing one
means choosing which configurations and goals are in scope, and that choice
is D. → note 23, Q5.

## 6. Search steps need a search model before any data

The second route for `isosceles-base-angles` starts with a proof idea
("extend the equal sides and build congruent pairs") chosen because no
congruent pair is visible. That is a search heuristic. §7.9 item 7 gives the
response law with a search-success term K_b, but K_b depends on a learner
search policy that is not specified, so the pass ceiling and budget for
rider items can't be computed. → note 23, Q6.

## 7. Recognition in a crowded figure

`sas-in-clutter` and `perp-bisector-equidistant` use the same recognize type
as an uncluttered figure would. Item 10 says asymmetric transfer needs a
practice/probe split, but before data the question is simpler: one type, or
one per clutter level? → note 23, Q7.

## 8. Repeated uses are invisible to the script

`build.py` counts each type once per route (sets), but item 8 needs the
number of uses for the pass ceiling. The extension route uses SAS three
times. Fixed in the next batch: rows will carry counts.
