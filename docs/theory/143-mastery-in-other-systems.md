# 143. How other systems define mastery, mapped onto our FSRS model

**Status:** reference (Claude, 2026-12-06). A survey, not a rule. No system surveyed ends a skill at a long memory horizon: mastery is shown when the skill is learned, sometimes confirmed once after a delay, and kept by reviews that never stop. The reading our constraints favour (§6) is that a skill is mastered once its lesson passes and stays mastered while reviews keep it at the target; the single state "everything mastered" names is then every unit just shown, at the post-lesson stability S₀, and no long stability threshold enters the price scale. Governs: what "mastered" means for the end harvest (I9) and the stability cap's role (K5). The decision itself belongs to the price rework (Q-PACING), which replaces its answer in `docs/questions.md`.

**The question.** The skill price scale (design.md Part R, "Skill prices"; constraints I9) is fixed by the harvest on "the day after everything is mastered", which the code reads as every unit at the stability cap S_max = 3650 days (`game/src/core/economy.ts`, `skillEconomy`). The project lead, 12-06 23:30: "10 years is an INSANE requirement for mastery." He accepted FSRS's published defaults as the memory model (12-06 23:28). What do other systems and the research take mastery to be, how would each criterion read in our model, and which reading do our constraints favour?

## 1. The systems

| System | What counts as mastered | Its rationale and evidence | In our model |
|---|---|---|---|
| Math Academy | A topic enters the student's knowledge profile when its lesson is passed; course progress is the share of the course's topics completed. Reviews of a topic never stop: each success raises its repetition count and lengthens the next interval. No retirement rule is published. | Mastery learning (prerequisites shown before moving on) plus spaced repetition "so that memory is not only restored, but also further consolidated" (*The Math Academy Way*, ch. 2). With continued review one can "eventually be able to go many years between repetitions" (Skycak, citing Bahrick et al. 1993). The implementation is proprietary. | Lesson passed: S = S₀ = 3.71 d (Good). Kept: reviews at the target forever. |
| Bloom, Learning for Mastery | A score on a unit's formative test above a criterion fixed in advance, typically 80–90%; failures get correctives and a parallel retest. | The criterion is a standard fixed for everyone; time varies. Meta-analyses (Guskey and Pigott 1988; Kulik et al. 1990) report gains in achievement and retention, with few long-term studies. | Lesson passed. |
| Keller, Personalized System of Instruction | Unit perfection: a unit test passed before the next unit, retakes allowed. | As Bloom. | Lesson passed. |
| Bayesian Knowledge Tracing (Corbett and Anderson 1995, Cognitive Tutors) | P(known) ≥ 0.95, estimated from the practice sequence within the unit. | Chosen "primarily to avoid over-practice". Simulation finds the best threshold varies by skill, 0.90–0.97 (Pelánek and Řihák 2017); field data suggest 0.98 helps later learning (Baker et al. 2025). No forgetting is modelled; retention is not measured. | The lesson's pass rule (our K3: derived from the scheduler's objective), not a memory state. |
| Khan Academy | Exercise at 100% gives Proficient (70–99% Familiar). Mastered needs a further correct showing on a later mixed-skill assessment (quiz, unit test, course challenge, mastery challenge) while Proficient. A later miss demotes a level. | Mastery shown twice, the second time mixed with other skills and later in time. | Lesson passed and the first delayed review passed: S ≈ 14.4 d after a Good review on day ≈ 4. |
| ALEKS | "Learned": a topic practised to five points in the learning path. "Mastered": the topic then answered correctly in a Knowledge Check, given after about 20 topics or 5–10 hours of learning or 60 days. A topic failed in a later check returns to the learning path. | As Khan: confirmation after a delay, with demotion on loss. | As Khan. |
| Duolingo | A lesson continues until its words are mastered by a short-term learning-curve model. Long-term memory is half-life regression, p = 2^(−Δ/h); the strength meter shows mean recall, "golden" at four bars. Legendary is a per-unit challenge passed under a mistake limit. The half-life is clipped to [15 min, 9 months] (Settles and Meeder 2016). | Practice is due "on the verge of forgetting"; nothing is ever retired. | Lesson passed; kept by reviews. FSRS's half-life (recall 0.5) is 3S/FACT ≈ 12.8 S, so Duolingo's 9-month ceiling is S ≈ 21 d. |
| Anki | "Mature": current interval ≥ 21 days. A display category only; scheduling ignores it. Default maximum interval 36,500 days (100 years). | The developer: "there's nothing special about 21 days in particular"; such cards "tend not to be forgotten as frequently as younger cards". Not from SuperMemo. A proposal to lower the maximum to 10 years was declined because it raises workload (forum, 2023). | At our target ρ = 0.9 the interval equals S, so mature is S ≥ 21 d: 2 Good reviews, day 18. |
| SuperMemo | No mastery or retirement. Items return for life; the forgetting index (recommended 6–14%) sets each interval. Per-item daily cost falls over the years, and items with intervals over 1000 days were 63% of items but 7% of the workload in one 10-year collection. | Wozniak's two-component model: stability grows with each successful review, retrievability decays between them. | Our model is of the same kind; ρ = 0.9 sits in that range. |
| FSRS community | No mastery notion. Stability is "the interval at which recall falls to 90%"; the desired retention and the maximum interval are user settings (default 100 years in Anki). | — | Our S is that stability. |

## 2. Research on retention after spaced practice

- **Bahrick 1984 (permastore).** Spanish learned in school declines for the first 3–6 years, then stays roughly constant for up to 50 years. How much survives depends on the level of original training (courses taken, grades), not on rehearsal since.
- **Bahrick, Bahrick, Bahrick and Bahrick 1993.** Nine years, 300 word pairs: wider spacing between relearning sessions (up to 56 days) slowed learning slightly but gave far better retention five years later; more sessions helped independently of spacing; 13 sessions at 56 days retained about as well as 26 at 14 days.
- **Cepeda et al. 2008.** 1,350+ learners, gaps up to 3.5 months, tests up to a year later: the best gap grows with the retention interval but shrinks as a share of it, from 20–40% at one week to 5–10% at one year.

Permastore cannot be represented in FSRS: its power-law curve R(S, t) = (1 + (19/81)·t/S)^(−0.5) never flattens, so a memory without reviews keeps fading at every S. Long-run retention in our model comes only from S, which is why any "kept for years" criterion becomes a stability threshold.

## 3. The criteria in our model

At the game's target ρ = 0.9, FACT = 19/81 is exactly 0.9^(−2) − 1, so **recall after H days without review is at least 0.9 if and only if S ≥ H.** Every interval or horizon criterion is a stability threshold with the same number. The current cap is therefore the criterion "recalled at 90% after ten years without any review".

Days and reviews to reach a threshold, reviewing at ρ = 0.9 from a lesson at S₀ (FSRS-4.5 defaults, difficulty 5; computed with `game/src/core/memory.ts`'s update):

| Threshold S* | Every review Good | Every review Hard | Every review Easy |
|---|---|---|---|
| 21 d (Anki mature) | 2 reviews, day 18 | 4 reviews, day 35 | 1 review, day 4 |
| 90 d | 3, day 67 | 8, day 225 | 2, day 38 |
| 1 year | 4, day 214 | 12, day 1006 | 3, day 282 |
| 3 years | 6, day 1629 | 16, day 3630 | 4, day 1663 |
| 10 years (current cap) | 7, day 3991 | 21, day 14530 | 4, day 1663 |

The Good path's stabilities: 3.7, 14.4, 48.7, 147, 403, 1012, 2363, 5170 days. Recall after a gap with no review, by S:

| S | 30 d | 1 year | 5 years | 10 years |
|---|---|---|---|---|
| 3.7 d (lesson passed) | 0.59 | 0.20 | 0.09 | 0.07 |
| 21 d | 0.87 | 0.44 | 0.22 | 0.16 |
| 90 d | 0.96 | 0.72 | 0.42 | 0.31 |
| 1 year | 0.99 | 0.90 | 0.68 | 0.55 |
| 10 years | 1.00 | 0.99 | 0.95 | 0.90 |

## 4. What every system shares

Two parts, separately defined:

1. **Passed**: a criterion met when the skill is learned, fixed in advance and the same for everyone (a unit test, perfection, BKT 0.95, a passed lesson). Khan and ALEKS add one confirmation after a delay and mixed with other material.
2. **Reviewed**: reviews scheduled from a memory model, never ending, with demotion when a later check fails. No system defines a stability or interval at which a skill is done. Where a long interval appears it is either a label (Anki's 21 days, admitted arbitrary) or a workload cap (Anki's 100 years, Duolingo's 9-month clip), never a mastery criterion.

This is our locked mastery philosophy almost word for word: "A skill is mastered when the learner can do all of it, correctly, without help, every time, to a standard fixed in advance and the same for everyone ... A skill is mastered when its lesson is passed, and stays mastered while the learner keeps passing its reviews."

## 5. The options

Each option names one state per unit for "the day after everything is mastered", the same for every player (he expects that day's harvest not to depend on the player, 12-02 00:56, and there is no reference player, 12-02 00:25):

- **A. Passed by the lesson, held by passing reviews.** A skill is mastered once its lesson passes and stays mastered while reviews hold it at the target. The state: every unit just shown, at S₀ = 3.71 d (the Good stability; lessons are planned at a careful correct run) and age 0. It is the least state that counts as mastered; a kept skill only gains stability from there. This is what Math Academy, Bloom, Keller, BKT and Duolingo do, and what our frontier already does (`frontier` in `game/src/core/planner.ts` opens a skill once its components' lessons are passed; readiness is then lowered by their recall).
- **B. Passed, then confirmed once.** As A, plus the skill's first delayed review passed (Khan, ALEKS). In our model the end day moves by about one first interval (≈ 4 days after the last lesson on the Good path) and every skill sits at S ≥ 14 d or so. The state: every unit at S ≈ 14.4 d (one Good review at the target after S₀), age 0. It would also give the frontier a second, stricter meaning unless the frontier changed with it.
- **C. A stability threshold S*.** Mastered when S ≥ S*. The state: every unit at S*, age 0. S* is free: Anki's 21 days, Duolingo's 9-month half-life (also ≈ 21 d), a one-year horizon, or the current 10 years. By §3, S* = H means "recalled at 90% after H days without review", so choosing S* means choosing H, and nothing in the project lead's goals names an H. Under C a skill learned last reaches S* well after the content ends: for S* = 21 d, after about 18 days of Good reviews; for one year, about 7 months; for 10 years, about 11 years.
- **D. No end state.** Prices scaled from something other than a mastered state. Ruled out: I9 is his own ("Assuming everything is mastered, what would you harvest the next day?").

## 6. What our constraints favour

**A**, for four reasons, each from text already agreed:

1. **One meaning for one word.** design.md's word list is "one word for each thing", and the locked text uses "mastered" for the frontier ("the skills whose parts they have all mastered"), which the game implements as lessons passed. The end harvest's S_max reading gives the word a second meaning. A and B keep one meaning only if the frontier follows; A needs no change.
2. **The scale is set at the end of the game.** I9's source is "What if we set a specific rate by the time the game ends? Like ~a billion inspiration per day?" (12-02 00:49), and the locked economy philosophy says "Prices are set so that a player who does everything finishes buying at about the time the content ends." The content ends when the last lesson passes, and under A that is when the last skill becomes mastered. Under C the last skill reaches S* weeks to years after that.
3. **Passed, then reviewed.** A puts mastery in the lesson's pass rule, which K3 derives from the scheduler's objective, and holding it in the reviews, which the planner schedules. C adds a third criterion that nothing else in the game uses.
4. **His reaction.** "10 years is an INSANE requirement for mastery" (12-06 23:30) rejects C at S* = 3650, and C at any other S* needs a horizon H that no goal supplies.

**What A changes.** The end harvest is computed with every unit at S₀ instead of S_max: in `skillEconomy`, M = ln(1 + S₀) = m, and the review load is each unit's review minutes once per its interval at S₀. S_max then leaves the price scale entirely, and whether a cap is needed becomes only a question of the planner's guarantees (note 09; constraints K5), the question the project lead asked on 12-06 23:28.

**What A leaves to his meaning.** If "everything mastered" in his 12-02 00:56 question meant a later state than "every lesson passed and every review since passed" (for instance "every skill confirmed after a delay", option B), each unit's state moves from S₀ to about 14.4 d. That is a question about what he meant, not a design question.

## Sources

- Math Academy: J. Skycak, *The Math Academy Way* (justinmath.com/files/the-math-academy-way.pdf), chs. 2, 13, 18, 22; "Optimized, Individualized Spaced Repetition in Hierarchical Knowledge Structures" (justinmath.com/individualized-spaced-repetition-in-hierarchical-knowledge-structures/); "Cognitive Science of Learning: Spaced Repetition" (justinmath.com/cognitive-science-of-learning-spaced-repetition/); F. Hecker, "Math Academy, part 5" and "part 7" (frankhecker.com, 2025).
- Bloom and Keller: "Mastery learning", Wikipedia (en.wikipedia.org/wiki/Mastery_learning), and the works it cites (Bloom 1968; Keller 1968; Guskey and Pigott 1988; Kulik, Kulik and Bangert-Drowns 1990).
- BKT: A. Corbett and J. Anderson, "Knowledge tracing", *User Modeling and User-Adapted Interaction* 4 (1995); R. Pelánek and J. Řihák, "Experimental analysis of mastery learning criteria", UMAP 2017; R. Baker et al., "How much mastery is enough mastery?", EDM 2025 short papers (learninganalytics.upenn.edu/ryanbaker/).
- Khan Academy: "How do Khan Academy's Mastery levels work?" (support.khanacademy.org/hc/articles/5548760867853).
- ALEKS: "What is the difference between mastered and learned topics?" and "Why must I review a topic I have already mastered?" (mheducation.com/support/aleks-support-center/knowledge/).
- Duolingo: B. Settles and B. Meeder, "A Trainable Spaced Repetition Model for Language Learning", ACL 2016 (aclanthology.org/P16-1174); "How we learn how you learn" (blog.duolingo.com); "New Duolingo home screen design" (blog.duolingo.com).
- Anki: "The idea behind mature cards" (forums.ankiweb.net/t/40450); "Decrease the default value of Maximum interval" (forums.ankiweb.net/t/36725); Anki manual, deck options.
- SuperMemo: P. Woźniak, articles on the forgetting index and long-term workload (supermemo.com; archived at gwern.net).
- H. Bahrick, "Semantic memory content in permastore", *J. Exp. Psych.: General* 113 (1984); H. Bahrick, L. Bahrick, A. Bahrick and P. Bahrick, "Maintenance of foreign language vocabulary and the spacing effect", *Psychological Science* 4 (1993); N. Cepeda, E. Vul, D. Rohrer, J. Wixted and H. Pashler, "Spacing effects in learning: a temporal ridgeline of optimal retention", *Psychological Science* 19 (2008).
