# 171. What a skill needs when it uses a result several methods produce

**Status:** applied (Claude, 2026-12-09). Its sentence is in P step 4 (accepted 2026-12-09), built in `procedure/dag.py` (`method_of`).

**The question.** P step 3 makes each method of a question its own skill. P step 4 says "Skill A comes before skill B when the solutions of B's problems, starting from what they give, use A." In grade 4, rect_area_lw has two kinds of problems. One problem's only solution multiplies 11 × 12 by partial products (product_partial), and others use the standard algorithm (product). Since a skill's problems must include every case, step 4 read literally puts both methods before rect_area_lw. What must actually come before B when B's solutions use a result that several methods produce?

## 1. The problem

Let the methods M_1, ..., M_k answer one question Q: each takes what Q takes and produces what Q produces. A step of a solution of B that is labelled M_i uses Q's result. Write N(B) for the set of skills that must be mastered before B. Two constraints come from P:

- (a) Every problem of B can be solved by a learner who has mastered N(B), B's own steps, and the base. This is P's goal that nothing is taught on top of what isn't mastered.
- (b) N(B) holds nothing that (a) doesn't need. P step 4: "Nothing else adds an edge."

The graph is AND-only: a node needs all of its prerequisites (P, "The graph").

## 2. The answer

A learner can do a step that uses Q with any one method of Q, since every method takes the same things and produces the same result. So (a) needs, for each question B uses, at least one of its methods, and (b) rules out requiring more than one. The graph can't say "one of", so B's prerequisite for Q is a single method. Every method of Q satisfies (a). The one with the fewest skills before it (its ancestors, counting itself) delays B least. Any other method puts B behind at least as many skills, so it is the method that (b) picks. Ties are broken by skill id, and either choice is equally correct.

The per-problem rule keeps its meaning at the level of questions. A problem needs Q when every one of its solutions uses some method of Q, whichever one. B needs Q when any of its problems needs Q.

**Computing it.** Map every use to its question, then take the intersection over each problem's solutions and the union over B's problems, as before. Then settle the skills in order of how many skills come before them:
- A skill is ready once every question it uses has a settled method.
- Of the ready skills, the one with the fewest skills before it (using the fewest-before settled method of each question) is settled next.
- Every skill settled later has at least as many before it, since each skill has more than any of its prerequisites. So each pick is the method with the fewest before it.
- A method that could only come after B, through B itself, is never settled before B and never picked for it.
The build is refused only where some question's every method waits on the skill using it.

**What labels must record.** `labels.json` gets `method_of: {skill: question}` for every skill that is one of several methods of a question. A skill with no entry is the only method of its question.
