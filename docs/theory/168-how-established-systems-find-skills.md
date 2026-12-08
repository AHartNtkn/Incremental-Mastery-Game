# 168. How established systems find skills, their prerequisites and their size

**Status:** reference (Claude, 2026-12-08). A literature review, not a rule. It reports what precedent
says on each of P's rules, for P's redraft.
Governs nothing by itself; input to P (`procedure/P.md`) and so to grade 4's and Book I's rebuilds.

**The question.** P's rules for breaking a subject into skills were written from first principles and
revised each time a build went wrong: an earlier version gave step-sized nodes such as "carry or not",
and the current one gives grade 4 598 skills where Math Academy's 4th grade course has 140 topics.
Splitting a subject into units of learning and ordering them is a field with decades of research and
several large products behind it. What do those say about (a) whether a case splits a skill when its
numbers make a step appear or disappear, (b) whether different questions about the same objects are
separate skills, (c) how prerequisite edges are established, (d) how the base is set, and (e) what
grain is typical and how it is validated? And for each of P's rules, what supports or contradicts it?

Earlier research this note builds on: note 15 §1 (KST, Q-matrices, LFA, already surveyed) and §7.1
(Math Academy's grain, corrected in §6 below); the archived answers 17 and 18 (atoms, lesson size,
what a proposer can recover); note 143 (mastery in other systems); notes 164 and 167 (P's current
size rules).

## 1. Two different units, and which one a node is

The literature has two units, and most of the confusion in P's history comes from mixing them.

- **The knowledge component (KC).** The Knowledge-Learning-Instruction framework defines a KC as "an
  acquired unit of cognitive function or structure that can be inferred from performance on a set of
  related tasks" (Koedinger, Corbett and Perfetti 2012, p. 13). "Many KCs describe mental processes at
  about the unit task level", about ten seconds, "the leaf nodes or smallest steps in the decomposition
  of a reasoning task" (pp. 13–14). A KC is usually written as a condition and an action, such as "if
  you need to find the area of a circle with radius R, then compute 3.14·R²" (p. 25). Cognitive Tutors
  track learning at this grain, step by step.
- **The instructional unit.** What a learner is taught in one lesson and passes before going on: a Math
  Academy topic, an ALEKS item, a Khan Academy skill, a Bloom or Keller unit. Each holds several KCs.

A node of our graph is an instructional unit: design.md makes each skill one lesson, one building and
one review card ("Each lesson adds exactly one new skill"), and the project lead named Math Academy's
topic lists as the target (note 167). The closest precedent is Math Academy's topic, because it is
the one system whose unit is also a single lesson in a mastery-gated graph.

**How a Math Academy topic is built.** "Each topic involves a lesson that is broken down into several
key pieces of learning called knowledge points. Each knowledge point contains a worked example and asks
questions similar to the worked example. ... the first knowledge point covers the most basic idea or
skill of the lesson, and later knowledge points gently introduce more advanced cases" (*The Math
Academy Way*, pp. 74–75). A topic has "typically three to four knowledge points ... In extreme cases,
you have two or five" (Math Academy Podcast #4, part 2). So a topic is one kind of problem done one way,
with its harder cases as stages inside the one lesson. A knowledge point is roughly one new KC on top
of the previous ones.

**P's rules define a skill at neither level.** "Find skills by solving problems" makes every distinct
*set* of skills used by problems of one form a skill of its own. In KC terms that set is a row of the
Q-matrix (which KCs one problem uses), not a KC (a column). In the Q-matrix literature (Tatsuoka 1983;
the DINA and Additive Factors models; note 15 §1.3–1.4) a problem that needs a new combination of
existing KCs is a new row and adds no column. It adds a column only when the combination is harder than
its parts predict, the composition effect (Heffernan and Koedinger 1997), which is evidence of an
integrative KC such as nesting one expression inside another (Koedinger and McLaughlin 2016). Counting
rows as skills is what produced the 598: in `content/grade4/skills.json` the 598 skills have 219
distinct produced quantities, with 35 variants of `expr_equal_test`, 34 of `amount_difference` and 18 of
`quotient_ab`, each variant a different combination of steps the numbers happened to call for.

## 2. The five questions

### (a) A case where the numbers make a step appear or disappear

**Precedent splits a case off only where it adds a procedure that is taught in its own right, and
never where a step drops out.**

- *Learning Factors Analysis.* LFA searches for splits of an expert KC model by problem features and
  keeps a split only when it improves the model's prediction of learners' errors (Cen, Koedinger and
  Junker 2006). Its best-known split: one KC for circle area became two, forward (area from radius) and
  backward (radius from area), because the backward case needs a square root; the same split for
  rectangles, triangles and parallelograms was not kept, because their backward case adds no new
  operation. A tutor redesigned on the split taught the square-root items better (d = 0.47) in no more
  time (Liu and Koedinger 2017, "Closing the loop"). The case that matters is the one that adds an
  operation; a different combination of known operations is not split.
- *ALEKS* items are narrow problem types whose instances are "designed to be equal in difficulty"
  (McGraw Hill, "ALEKS: a practical perspective on knowledge space theory"). Its Math Intervention course splits "Addition or
  subtraction of mixed numbers with the same denominator" from "Mixed number subtraction with the same
  denominator and renaming", "Subtraction of 2-digit numbers without regrouping" from "... with
  regrouping", and adds "Subtraction with multiple regrouping steps" and "Subtraction and regrouping
  with zeros". It does not split a case where something drops out.
- *Khan Academy's* older 4th grade mission (an undated fan archive; 103 skills) has "Adding and
  subtracting mixed numbers with like denominators 1" and "... 2", the second the regrouping case.
- *Math Academy's* 4th grade course splits "Rounding Up Whole Numbers" from "Rounding Up the Digit 9",
  "Subtracting Mixed Numbers With Like Denominators" from "... Using Improper Fractions", and has
  "Equivalent Place Value Representations and Borrowing" as a topic of its own. Smaller cases are
  knowledge points inside a topic ("later knowledge points gently introduce more advanced cases").

**The established answer to the mixed-number example.** Subtraction where a whole must be renamed as
fractions adds an operation that every source teaches and sets exercises for separately, so all three
products make it its own unit. Subtraction that leaves no whole (the whole-number part comes out zero)
drops a step; no product makes it a unit, and it belongs to the plain skill as one of its cases, which
its problem set must contain because it is a known place for errors. Carrying in some columns and not
others is the same: no product has a unit for "carry or not"; regrouping is either a case inside the
addition topic or, in ALEKS, a "with regrouping" item beside a "without regrouping" one.

### (b) Different questions about the same objects

**Precedent splits by method, not by which question is asked about the objects.**

- Math Academy's 4th grade course has "Comparing Whole Numbers" and "Comparing Whole Numbers Using
  Place Value", and for fractions "Comparing Fractions Using Unit Benchmarks", "... Using One-Half
  Benchmarks" and "... Using Common Denominators": the splits follow the method. It has no separate
  "order a list" or "find the greatest" topics at this level.
- ALEKS uses ordering as its unit ("Ordering large numbers", "Ordering fractions with the same
  denominator", "... with the same numerator"), split again by method (same denominator or same
  numerator), with no separate comparing or greatest item.
- Khan's older mission has both "Comparing fractions ..." skills and "Ordering fractions".

No product has three units for compare two, order a list and find the greatest. At most ordering is a
second unit, which matches the KC test: ordering a list is repeated comparison plus a way of
organising the comparisons, so it is its own unit only if that organising is something learners fail at
when they can compare (an integrative KC, §1). P's "When a combination is its own skill" already
states this test. So the established answer: one skill per method of comparing, with "which is
greater", "order these" and "which is greatest" as cases of its problems, unless the material teaches
ordering in its own right.

### (c) How prerequisite edges are established

**Everywhere at the instructional-unit level, by an expert answering a fixed question, then checked
and corrected against learners.**

- *Gagné's learning hierarchies* (Gagné 1962, 1968): for each task ask "What prerequisite behavior must
  a student be able to perform ... [to] learn the new behavior when he is only given instructions?",
  and repeat for each answer until the assumed entering behaviors are reached. If testing shows a
  subordinate capability "does not generate positive transfer to the higher-order capabilities", the
  hierarchy is rearranged (summarised in the DTIC review AD0745717).
- *Knowledge space theory* builds the structure by querying an expert: "Suppose that a student ... has
  just provided wrong responses to all the problems in a subset A of Q. Is it practically certain that
  this student will then also fail problem q?", starting from single pairs, "Does failing q1 entail
  failing q2?" (Koppen and Doignon 1990; Falmagne et al. 1990). In one algebra application an expert
  answered 196 questions about 24 problems in about 7 hours. A problem can have several alternative
  prerequisite sets ("clauses"), which a single prerequisite relation cannot express. The structure is
  then fitted to learner data.
- *Math Academy* sets edges by hand: "Each linkage between topics indicates a relationship between them,
  such as one topic being a prerequisite for another" (*The Math Academy Way*, p. 69). Its authors start
  to feel "uncomfortable" beyond three or four direct prerequisites (Podcast #4, part 2). Each knowledge
  point is also linked to "key prerequisite topics that represent the prerequisite knowledge that is
  most directly being used in that knowledge point" (p. 75), for targeted remediation.
- *Two relations, not one.* Math Academy keeps prerequisites apart from **encompassings**: "Advanced
  mathematical problems implicitly practice or 'encompass' many simpler skills ... (Encompassed topics
  are usually prerequisites, but prerequisites are often not fully encompassed.)" (pp. 77–78). Its own
  example: "Adding Fractions With Unlike Denominators" has the prerequisites "Adding Fractions With
  Unlike Denominators Using Models" and "Adding Fractions and Whole Numbers" (p. 70). The model version
  is never used when doing the abstract one; it is a prerequisite for *learning* it, not a component.
  Encompassing weights are set by an expert as "what fraction of the prerequisite topic is encompassed,
  on average, by solving a problem in the post-requisite topic" (Skycak, "How Math Academy Creates its
  Knowledge Graph").

P's edge rule ("A comes before B when doing B always involves doing A") is the component half: it
gives the encompassing relation with weight 1, and by design leaves out every prerequisite that is
needed to learn B but not used in doing it. Gagné's question and Math Academy's graph both include
those.

### (d) How the base is set

- *Instructional design* draws an entry-skills line under the hierarchy: a subordinate skill is an
  entry skill when learners "would not need to be included in any instruction for the intended
  learners" (Dick, Carey and Carey, *The Systematic Design of Instruction*, ch. 4), judged from an
  analysis of who the learners are. Gagné's recursion stops at the "assumed entering behaviors".
- *Math Academy and ALEKS* do not leave the base unchecked. The course's foundations, the lower-grade
  topics its topics need, are nodes of the same graph; the diagnostic assesses "knowledge of
  lower-grade foundations that students need to know in order to succeed in the course (i.e. they are
  prerequisites for the course)" and fills gaps (*The Math Academy Way*, pp. 80–81). ALEKS's initial
  assessment likewise allows that students "may have mastered the prerequisite material for the
  course".

P's base (what every outside source treats as already known, by saying so or by setting it only as
review) agrees with the entry-skills line. It differs from Math Academy and ALEKS in never checking the
base; in those systems the base of one course is the top of the previous one, and a player who lacks it
is sent there.

### (e) What grain is typical, and how it is validated

| System | Unit | Count | Source |
|---|---|---|---|
| Cognitive Tutors (KLI) | KC, a unit task of about 10 s | e.g. 58 KCs in the geometry-area model | Koedinger et al. 2012; Liu and Koedinger 2017 |
| Math Academy | topic: one lesson of 3–4 knowledge points | 140 for 4th grade; ~300 for calculus; over 2,500 in all (Oct 2023) | course page; *Math Academy Way* pp. 165, 217 |
| ALEKS | item: a narrow problem type, instances of equal difficulty | 300–600 per course | ALEKS practical perspective |
| Khan Academy | skill: one exercise with a pool of items | 103 in the older 4th grade mission | Khan Academy wiki (archive) |
| Bloom, Learning for Mastery | unit with a formative test | a week or two of instruction each | Bloom 1968, via the mastery learning literature |
| Keller, PSI | unit with a test covering every objective | about a week's textbook work each | Keller 1968; Athabasca PSI pages |

Math Academy's calculus has ~300 topics where a textbook has ~100 sections, so its node is about a
third of a textbook section: finer than a section, and far coarser than a step. Its 4th grade has 140
topics; our grade 4 build has 598 skills.

**How grain is validated.**

- *Learning curves and model fit* (DataShop, LFA): a KC model is right where error rates fall smoothly
  with each opportunity to use a KC and where the model predicts held-out learners and held-out items
  best (AIC, BIC, cross-validation). A flat or bumpy curve signals a KC that is two KCs, or a missing
  one. Component models beat broad "faculty" models across eight datasets (Koedinger, Yudelson and
  Pavlik 2016). The archived answer 18 (Q7(b)) adds a limit: a curve pooled over items can have zero
  power to see a hidden split; a labelled transfer experiment is needed.
- *Pass rates* (Math Academy): a lesson whose pass rate falls below the benchmark of "94, 95%" is
  examined at the knowledge point where learners fail, and fixed by adding or elaborating a knowledge
  point, inserting a topic, or "splitting it into two topics" (Podcast #4, part 2). One author
  estimates using the split tool about 500 times.
- *Model fit* (KST, ALEKS): the knowledge structure's predictions of extra problems are scored (AUROC,
  accuracy by fringe).
- *Hierarchy validation* (Gagné): a learner who passes a higher task but fails its supposed subordinate
  is evidence against the edge.

Every one of these uses learner data. None of the systems claims its first graph is right; each
corrects it from learners. Building the first graph is described as judgment: cognitive task analysis
is "as much an art as a science" (Koedinger et al. 2012, p. 13), and Math Academy's authors "get a
'feeling' for what the right chunk size is" (Skycak, knowledge graph post). Experts asked to describe
their own procedure omit a large share of its decisions (Clark, Feldon, van Merriënboer, Yates and
Early 2008), which is why task analysis is done from worked performance rather than from description.

## 3. P's rules against precedent

"Supports" means the precedent does the same thing for the same reason; "contradicts" means the
precedent does otherwise and says why. "Published isn't proof": each row says why the precedent bears
on our game, not only that it exists.

| P rule | Precedent | Verdict and the established answer |
|---|---|---|
| What the search must produce (completeness) | CTA: experts omit decisions, so analyse worked performance (Clark et al. 2008); Math Academy's commonest fix is "we're missing a knowledge point". | **Supports.** A missing unit makes later lessons fail for an untaught reason, in our game as in theirs. |
| Find skills by solving problems: work from full solutions | Gagné's task analysis; CTA; KLI infers KCs from performance on tasks. | **Supports** the method. |
| ...a step no source asks for as a whole answer is not its own skill | ALEKS items, Khan skills and Keller units are all things exercises are set for. | **Supports.** |
| ...problems of one form solved with different sets of skills: each set is a skill | Q-matrix and KC models: a new combination is a new row, not a new skill; LFA splits only on a feature that adds an operation (circle area backward); ALEKS, Khan and Math Academy split a case only where it adds a taught procedure (renaming, rounding up a 9). | **Contradicts.** This is the rule that gives 598. Established answer: a skill is one kind of problem solved by one method; its cases are inside it; a case is its own skill only where it adds a procedure the material teaches in its own right. A case where a step drops out is never one. |
| Sources are evidence: never read skills off headings | All three products start from the standards and the textbook's structure, then refine. Note 15 §7.1 and archived answer 18 Q7(d) show names alone under-split. | **Partly contradicts.** Established answer: the sources' exercise types are the starting inventory of units; task analysis of their solutions adds what they hide. Excluding headings throws away the one signal every product uses for unit size. |
| A source's story is presentation; no skill reads a sentence | Math Academy, ALEKS and Khan all have word-problem units; KLI found errors in fraction word problems "sometimes not about the math, but about vocabulary" and treats translation as KCs (Koedinger and Nathan 2004; Heffernan and Koedinger 1997). | **Contradicts** as a claim about what learners must learn. It may still be a design choice for the game (pieces on screen, not text), but then the graph does not cover the word problems its sources set, and that should be stated as a choice. |
| Every skill can be done with pieces | No precedent; specific to our interface. | Neutral. |
| One step, however it is written | KCs are condition–action pairs: "if ... then compute ...". A decision and its action are one production. | **Supports.** |
| A skill isn't one problem's quirk | KLI: a KC is inferred from "a set of related tasks"; ALEKS items are problem types with many instances. | **Supports.** |
| Edges come from the same solutions: A before B when doing B always involves A; nothing else adds an edge | Math Academy separates prerequisites from encompassings and includes learning prerequisites not used in doing B (the models version before the abstract one); Gagné asks what is needed to *learn* B; KST asks whether failing A predicts failing B. | **Partly contradicts.** The rule gives the component (encompassing) relation correctly. Established answer: an edge also goes from A to B when B is learned from A though not done with it, e.g. a method learned with a model before without; precedent sets these by expert judgment and checks them with learners. |
| Reproducible | Precedent achieves agreement through data, not through the first analysis, which it calls judgment. | **Unsupported** as stated. Reproducibility of the first build is our own goal; no precedent shows it is reachable without a validation loop. |
| Where the graph starts (base from what sources assume) | Dick and Carey's entry-skills line; Gagné's entering behaviors. | **Supports** the definition. Math Academy and ALEKS also test the base and send a learner back to earlier topics; P never checks it. |
| The graph: a choice is a skill only where problems of that form can be solved with just one option | Math Academy has topics for choosing among strategies only where the strategies are separately taught (comparing fractions by benchmark or common denominator). | **Supports.** |
| The graph is fixed for everyone; player data never changes it | Every system refines its graph from learners: LFA and DataShop, Math Academy's pass-rate splits, ALEKS's fitted structure, Gagné's validation. | **Contradicts.** Fixed for everyone at any moment is shared by all; never corrected from data is shared by none. This is a constraint of the game and goes to the project lead with what it does: graph errors cannot be found after release except by rebuilding from sources. |
| A skill's problems: finite, seen, made for the skill, must take the skill to pass, cover every case | Keller: a unit test should "assess the student on every major unit objective instead of merely sampling"; ALEKS instances of equal difficulty; Math Academy knowledge points stage the cases. | **Supports.** Covering every case is how precedent handles the cases that (a) keeps inside one skill. |
| What a DAG covers | Every product scopes a course by standards and grade. | **Supports.** |
| When a combination is its own skill | The composition effect and integrative KCs (Heffernan and Koedinger 1997; Koedinger and McLaughlin 2016). | **Supports**, and it is the right test for (b). |
| Step 1: collect every form of exercise in the sources | Difficulty factors assessment varies problem features systematically to find hidden KCs (Koedinger and Nathan 2004; Koedinger 2016, quantitative CTA). | **Supports.** |
| Step 2: full solutions with every step and choice | CTA. | **Supports** at the KC level. The steps are KCs; the skills are groups of them (§1), so step 3 must group, not promote each distinct set. |
| Naming rule 2: a fact with several situations is one skill per situation | KLI's variable-condition KCs; LFA splits a KC by situation only when learners differ on it. | **Partly supports.** A situation is its own KC where learners can know one and not the other; whether it is its own *skill* (lesson) follows (a): a case inside the skill unless the material teaches it separately. |
| Step 4: transitive reduction of edges | Math Academy keeps direct prerequisites (3–4 per topic) and key prerequisites per knowledge point. | **Supports.** |

## 4. What a redraft would take from precedent

1. **A skill is an instructional unit, not a KC and not a set of KCs.** One kind of problem, solved by
   one method, as the sources set it for practice; its cases are inside it.
2. **Cases.** A case is its own skill only where it adds a procedure that the material teaches and sets
   exercises for in its own right (regrouping, renaming, rounding up a 9). A case where a step drops out
   is never its own skill. Every other case is part of the skill and must be in its problem set.
3. **Different questions about the same objects** are one skill when one method answers them all, and
   separate skills when they need different methods; ordering is its own skill only under "When a
   combination is its own skill".
4. **Edges** are of two kinds: A is used in doing B (what P has now), and A is what B is learned from
   though not used in it (models before the abstract method). Both are prerequisites; only the first
   is an encompassing.
5. **Size.** At the target grain a subject has a node for roughly each lesson-sized kind of exercise in
   its sources: grade 4 should come out near Math Academy's 140 and ALEKS's few hundred, not near 600.
   A node whose problems need more than a handful of distinct new cases is two lessons; Math Academy's
   own bound is 3–4 knowledge points and 3–4 direct prerequisites. Those numbers are its authors'
   working-memory heuristics, not derived for our game; our own bound would come from our lesson format
   (one worked example, then scored problems drawn from the whole skill, note 133).

Two constraints need the project lead, with their consequences: word problems (P strips the story; every
precedent teaches translating it), and correcting the graph from players (P forbids it; every precedent
does it).

## 5. Sources

- Koedinger, K. R., Corbett, A. T. and Perfetti, C. (2012). The Knowledge-Learning-Instruction
  framework. *Cognitive Science* 36(5). [Preprint](https://home.cs.colorado.edu/~mozer/Teaching/syllabi/TopicsInCognitiveScienceFall2011/KLI-paper-v5.00.pdf)
- Cen, H., Koedinger, K. R. and Junker, B. (2006). Learning Factors Analysis. *ITS 2006*.
- Liu, R. and Koedinger, K. R. (2017). Closing the loop: automated data-driven cognitive model
  discoveries lead to improved instruction and learning gains. *JEDM* 9(1).
  [PDF](https://jedm.educationaldatamining.org/index.php/JEDM/article/download/212/pdf_29)
- Koedinger, K. R., Yudelson, M. V. and Pavlik, P. I. (2016). Testing theories of transfer using error
  rate learning curves. *Topics in Cognitive Science* 8(3). [Record](https://digitalcommons.memphis.edu/facpubs/8666)
- Koedinger, K. R. and McLaughlin, E. A. (2016). Closing the loop with quantitative cognitive task
  analysis. *EDM 2016*. [PDF](https://www.cais.usc.edu/wp-content/uploads/2018/02/Koedinger-2016-Quantitative-CTA.pdf)
- Heffernan, N. T. and Koedinger, K. R. (1997). The composition effect in symbolizing. *CogSci 1997*.
- Koedinger, K. R. and Nathan, M. J. (2004). The real story behind story problems. *Journal of the
  Learning Sciences* 13(2).
- Clark, R. E., Feldon, D., van Merriënboer, J., Yates, K. and Early, S. (2008). Cognitive task
  analysis. *Handbook of Research on Educational Communications and Technology*, 3rd ed.
- Falmagne, J.-C., Koppen, M., Villano, M., Doignon, J.-P. and Johannesen, L. (1990). Introduction to
  knowledge spaces: how to build, test, and search them. *Psychological Review* 97(2).
  [PDF](https://stat.cmu.edu/~brian/nynke/726-2021/project%20HCI%20Prereqs%20(Elaine,%20Smeet%20&%20Zhou)/2021-02-23/Falmagne90.pdf)
- Koppen, M. and Doignon, J.-P. (1990). How to build a knowledge space by querying an expert.
  *Journal of Mathematical Psychology* 34(3).
- McGraw Hill research. A practical perspective on knowledge space theory: ALEKS and its data.
  [PDF](https://www.mheducation.com/content/dam/mhe/research/prek-12/essa-tier-4/aleks-practical-perspective-knowledge-space-theory.pdf)
- ALEKS Math Intervention scope and sequence (McGraw Hill, 2021).
  [PDF](https://info.mheducation.com/rs/128-SJW-347/images/ALEKS%20Maths%20Intervention%20Scope%20and%20Sequence%20Chart.pdf)
- Skycak, J. *The Math Academy Way* (working draft). [PDF](https://justinmath.com/files/the-math-academy-way.pdf)
- Skycak, J. How Math Academy creates its knowledge graph. [Post](https://justinmath.com/how-math-academy-creates-its-knowledge-graph/)
- Math Academy Podcast #4, part 2: Knowledge graph engineering. [Transcript](https://justinmath.com/math-academy-podcast-4-part-2/)
- Math Academy, 4th Grade Math course page (140 topics, read 2026-12-08). [Page](https://mathacademy.com/courses/4th-grade-math)
- Khan Academy 4th grade mission skill list (fan archive, undated). [Page](https://khanacademy.fandom.com/wiki/4th_grade_(U.S.)_Math_Mission)
- Gagné, R. M. (1962). The acquisition of knowledge. *Psychological Review* 69; (1968). Learning
  hierarchies. *Educational Psychologist* 6. Procedure as summarised in [DTIC AD0745717](https://apps.dtic.mil/sti/tr/pdf/AD0745717.pdf).
- Dick, W., Carey, L. and Carey, J. O. *The Systematic Design of Instruction*, ch. 4 (subordinate and
  entry skills). [Course notes](https://www.itma.vt.edu/courses/d4l2/lesson_6.php)
- Bloom, B. S. (1968). Learning for mastery; Keller, F. S. (1968). "Good-bye, teacher ...". Unit sizes
  as summarised in [Mastery learning](https://en.wikipedia.org/wiki/Mastery_learning) and the
  [Athabasca PSI pages](https://psyc.athabascau.ca/open/keller/concept.php).

## 6. Correction to note 15 §7.1

Note 15 §7.1 read Math Academy's "about 10x more finely scaffolded" as "the right nodes are about ten
times finer" than a textbook's sections. The book's own count is "~300 topics × 3-4 knowledge points
or stages of increasing difficulty per topic" against "100 steps (10 chapters × 10 sections)" (*The
Math Academy Way*, p. 217). Its graph nodes are the ~300 topics, three times a textbook's sections; the
factor of ten counts knowledge points, which are stages inside one lesson. Read as a statement about
nodes, it pushed P toward step-sized skills. §7.1 is corrected in the same commit.
