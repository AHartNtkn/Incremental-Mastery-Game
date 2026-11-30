# Theory review 1 of note 112: sources on undo and the practice item's encoding (round 1, reader A)

- **Reviewer:** thread "Review note 112 round 1 (reviewer A)", reader A of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 1: reader A of a round takes the first number of the pair.
- **Not read:** reader B's review of this round (review 2).
- **Reviewed:** [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `41310184`.
- **Checked against:** notes 103, 107 (R1: a round passes only when both readers report nothing),
  105 (adopted), 68 (§4, §5: the pattern of a range researched by Claude), 110 as it stands at
  `41310184` (4a to 4e, §5), 69 §4, 75 §2, 46 R3, 42 Q2 step 1; CLAUDE.md rules 1, 2 and 9.
- **Method.** Each source re-read: Kumar 2020 in full (NSF public-access copy,
  par.nsf.gov/servlets/purl/10155952); Otto 1992's abstract (Springer page); Große & Renkl 2006's
  abstract could not be reached (ScienceDirect refused, Crossref and Semantic Scholar elide it),
  so its two quotes are **not verified** by this review. Own search (2026-11-30): undo or
  revision permission in practice, learner control of error correction in step-based tutors,
  strategy freedom in tutors, solution-method switching. Two studies the note misses were read
  in full: Corbett & Anderson 2001 (pact.cs.cmu.edu) and Waalkens, Aleven & Taatgen 2013 (author
  copy, ai.rug.nl/~niels/publications/Waalkens2012.pdf). The structural claim of §3 was checked
  against 110 4d and 69 §4 item 2.

**Verdict: fail.** Three blocking findings, six editorial.

## Blocking

**B1. Kumar 2020 is misreported, and the misreport carries §2's direction.** The table says "no
posttest difference" and concludes "**More revision opportunities raised no measured learning**",
quoting "No such differences were found between treatments" for the for-loop tutor. The paper:
- For-loop tutor: "Significant between-subjects effect of treatment on score [F(1,2165) = 5.33,
  p = 0.02]: Students who were allowed 3 revisions scored a mean of 0.75 ± 0.009 whereas, those who
  were allowed 5 revisions scored 0.77 ± 0.01. The interaction between pre-post and treatment was
  also significant [F(1,2165) = 5.09, p = 0.02] … We discounted this result because of ceiling
  effect". A measured difference favouring more revisions exists; the author discounts it. The
  quoted sentence is about concepts learned and problems solved, not score.
- While-loop tutor: "concepts learned" is a post-test measure (pretest wrong, mastery in practice,
  "post-test problem on the concept with a normalized score of at least 0.8"). So "fewer concepts
  learned in practice (1.30 against 1.40)" and "no posttest difference" contradict each other as
  written. What showed no difference was the mixed ANOVA on pre/post score of learned concepts
  (F(1,2349) = 1.67, p = .20).
- The arms also differed in session length (30 against 32 minutes), which bears on "cost
  practice time".

§2's paragraph ("show no gain from more chances … and some cost") and §3's hypothetical range
"no study shows a gain" both lean on this row. Fix: report both tutors' results whole, including
the discounted score effect and the author's reason, and restate what the row supports.

**B2. A with/without comparison of revising entered steps is missed, against §2's headline.**
Corbett, A. T., & Anderson, J. R. (2001). Locus of feedback control in computer-based tutoring:
impact on learning rate, achievement and attitudes. *Proc. CHI 2001*, 245–252.
doi:10.1145/365024.365111. 40 students, ACT Programming Tutor (Lisp, recursion), random
assignment to four conditions. In immediate feedback the tutor interrupts on each error, deletes
it and requires a retry, with entry forced top-down, left to right; in error flagging and demand
feedback students control correction in a full structure editor and may edit later. Results: the
three tutor conditions "achieve equivalent accuracy levels in all tests" (paper-and-pencil,
on-line, and tutor post-tests); tutor time was inversely related to tutor control (F(3,36) = 11.69,
p < .01); on the on-line test immediate feedback made about 40% fewer errors, not reliably, at
more time (a speed-accuracy trade). This compares practice with and without the player's freedom
to revise what they have entered, with post-tests. It is confounded with feedback timing and its
edits are mostly of flagged errors, so it does not measure §1's quantity exactly, but it is nearer
than all three rows of §2 and contradicts the scope of "No study found compares practice with and
without permission to withdraw a right step" as a search result. It must be in the table, with
what it does and does not source.

**B3. A source on the second quantity of §3 is missed.** §3 and §4 state that "§2 holds no
source" for how encoding depends on which taught method the kept record follows. Waalkens, M.,
Aleven, V., & Taatgen, N. (2013). Does supporting multiple student strategies lead to greater
learning and motivation? *Computers & Education* 60(1), 159–171.
doi:10.1016/j.compedu.2012.07.016. Three versions of one equation-solving tutor "that differed only
in the amount of freedom given to students. One condition required students to strictly adhere to
a standard strategy, the other two allowed minor and major variations"; 57 students in grades 7
and 8; "the amount of freedom offered by the system did not affect students' learning outcomes,
nor did if affect their intrinsic motivation. Students tended to use only the standard strategy
and its minor variations." Post-test conditions showed no significant differences on transfer and
flexibility items. This varies which methods the practice record may follow, with a post-test,
which is the comparison §3 says no source makes (the search line of §2 names "practice with more
than one solution method"). Whether it narrows the law's dependence on method (it varies
permission, and alternatives were rarely used) is for the note to derive; the note must read it.

## Editorial

**E1.** §3, "under U3 must finish the first": cite 69 §4 item 2. After a commit of method A, a
step of B is "on no alive method", so it is wrong, and in a lesson it is refused and counts at its
site (item 3, 68 §5). Checked: that is what makes the switch unreachable under U3.

**E2.** §3, the switch under an accepted cap. On the 172 items whose script is as long as the
budget (110 4d), a player who commits k steps of A, undoes them and starts B has budget − k
accepted commits left, so the kept record holds only a prefix of B and the run ends at the cap,
except on the 12 items where a shorter method fits. The law "encodes when the kept record follows
B" stays in note 42's class (any dependence on the record, no completion needed), so §3's claim
survives; say "a record following B" means a possibly unfinished one, and that the run then fails
the item.

**E3.** §3, "with free acts every pair of options ties at one node, whatever the law". At a law
constant in the record (always or never encode) the gains are equal and the regret is 0. True
statement: the largest regret over any range holding a law that depends on the record is one
node for every option.

**E4.** §3 opens "A range read from §2 in the manner of 68 §5 (iii)… would exclude L+". §2 has
just said no source measures the quantity, and by B1 the nearest row has a measured (discounted)
gain. Mark it as hypothetical ("even if a range of the form 'no gain' were sourced …").

**E5.** §2, Kumar row: "It revises wrong answers" — the tutor flags errors while the answer is
entered and caps revisions of the answer per problem; it does not restrict revision to wrong
entries. Say what the paper says.

**E6.** §2, Große & Renkl: the two quotes could not be checked by this review (abstract
unreachable). The note marks the row "Abstract only"; it should also say where the abstract was
read, so a reader can verify the quotes (as the Kumar row could be).

## The structural claim

Checked against 110 as it stands. 110 4d's L+/L− argument ranges over the player's acts, and its
U3 side is coupled to M's player ("M, with that player"); 4d does not state the coupling, as §3
says. With coupled acts and 69 §4 item 2 (E1), undo is what makes a switch of method reachable, so
a range excluding L+ alone leaves a method-dependent law that gives M the node and U3 none, and its
mirror (encodes on A) gives U3 the node and M none: the first level ties again at one node. §3's
claim holds, subject to E1 to E3, and §4's first two items follow. B3 bears on the second
quantity, not on the claim.
