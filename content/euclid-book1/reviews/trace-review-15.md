# Trace review 15: Book I worked solutions

Reviewed: euclid-book1 stages trace, at 8bf56f5. Governing: note 15 §7.16 rule 2; brainstorm 08 §5 (reviewer brief).

## Question

Would a careful teacher accept this as showing every step a learner takes?

## Verdict

Not accepted. Every inference in the 44 traces is valid in Book I and reaches its item's goal. But one decision in `ont1875_7` gives a reason, and one method choice there gives a feature, that is false for the `produce_CB` figure. That reason is the guide's goal for that step (§7.16 rule 6), so a learner would be taught a false statement.

## Findings on the question

- F1. `ont1875_7` (`isosceles_least_perimeter`), method `produce_CB`.
  - **What is wrong.** Two texts are false for this figure:
    - **Step s5** (`rec.side`, result `opposite`) gives the reason "D is on the other side of CE from A: BD lies inside the angle CBE". But C, B and E are in one straight line: E is taken on CB produced, and the angle CBE measures 180.0° in the stored figure. So CBE is not an angle, and nothing lies inside it. BD is not inside the angle ABE either. The angles ABD and DBE are each 129.8°, and the angle ABE is 79.6° on the other side of B.
    - **Step s1** (`plan`) has the feature "either way BD stands between BE and the other equal side". This holds for `produce_AB`, where BD lies inside EBC and bisects it. It is false for `produce_CB`, where the other equal side is BA and BD does not lie between BE and BA. The same feature text is stored on s1 of both traces.
  - **What still holds.** The deduction after these steps is valid: I.13 on CE (s7), I.29 (s6, s8), I.4 (s16) and I.20 (s17).
  - **Where the text comes from.** `tools/solve.py` `least_perimeter` writes both texts. Its reason template for the `opposite` case is `"BD lies inside the angle {X}BE"`, which with X = C names the straight angle CBE.
  - **Governing rule.** Note 15 §7.16 rule 1 says each step records its reason, and a decision records the feature that settles it. Rule 6 makes the step's reason the guide's goal, so the reason must be true of the figure the learner sees.
  - **Fix, as a general rule.** A reason or a feature states only what holds in the configuration of the case it is written for:
    - name an angle only by three points that are not in one straight line;
    - say a line lies inside an angle only when that angle is less than two right angles and contains the line;
    - when methods differ in configuration, state the feature per method.

    Here that means:
    - s5's reason: "D is on the other side of CE from A, so DB stands on the straight line CE";
    - s1's feature: "produce_AB: BD lies inside the angle EBC; produce_CB: DB stands on CE on the side away from A".

Summary of what was read (each trace step by step, including every supposition's expansion; 34 problems, 44 traces, 1,073 steps counting expansion steps):

| Problem | Method (case) | Steps | Verdict on the question |
|---|---|---|---|
| cop1888_10b | angle_sums | 9 | accept: I.32 in ABD and ABC, square's right angle at B, cancel; reaches BAD + BDA = BCA |
| cop1888_3b_about | produce_one_line (between two lines) | 12 | accept: the decision names where AB produced falls; two I.13s and angle sums give the five angles = 4R |
| cop1888_3b_bisectors | halves_of_two_right | 10 | accept |
| cop1888_3b_common_segment | whole_and_part | 4 + 6 in supposition | accept: the I.13 pair gives EBC = EBD; the supposition's figure gives whole > part, absurd |
| cop1888_3b_half_difference | perpendicular_splits | 5 | accept: goal in the declared sum form CBA = ABD + 2·EBA |
| cop1888_3b_intersecting | adjacent_angles | 3 | accept |
| cop1888_3b_one_side | adjacent_angles | 5 | accept |
| cop1888_3b_reentrant | produce_the_bisector | 7 | accept |
| cop1888_3b_supplemental | one_proposition | 1 | accept: the corollary is I.13 applied once |
| cop1888_6ii | joining_line (C outside) | 10 | accept: both decisions name their feature; I.29 and I.28 with the right correspondence |
| cop1889_2 | after_I6 | 7 + 4 × 9 in suppositions | accept: I.6's construction and I.4 in each of four suppositions; correspondences checked |
| cop1889_3b | sss_then_sas | 2 | accept: I.8 gives the angle at A, then I.4 gives the other two angles and the area |
| cop1889_5b | I.17 / I.16 / I.32 (R on QC) | 9 / 8 / 10 | accept all three |
| cop1889_6b | interior_angles / exterior_angle / diagonal | 9 / 19 / 11 | accept all three |
| cop1889_7b | same_base_same_parallels | 19 | accept: I.4 gives EB = EC, I.37 gives the equal area |
| cop1889_8 | alternate_angles | 15 | accept |
| cop1889_9 | four_squares / inner_square | 107 / 160 | accept both: the grid of parallelograms, I.36, I.47 at each corner; the inner square and I.34 halves |
| csc1873aug_5b | diagonals | 11 | accept |
| csc1873aug_6 | angles (F on DC produced) | 12 | accept |
| csc1873may_5 | I.1_and_I.8 / I.11 | 83 / 80 | accept both: the four sides by I.4 and each angle right by I.5, I.32 and halves |
| csc1873may_6 | triangles | 10 | accept |
| csc1874jan_4 | angle_sums | 26 | accept: goal in the declared form 2·AOB = C + D |
| csc1874jan_6 | right_angled_triangles (P off the side lines) | 51 | accept |
| csc1874jan_6_oblong | right_angled_triangles (P off the side lines) | 50 | accept |
| ont1873a_6 | isosceles / squares | 10 / 8 | accept both |
| ont1873a_7 | equal_triangles | 12 | accept |
| ont1873a_8 | equal_triangles / equal_and_parallel | 11 / 14 | accept both: in I.33 the joins DF and BC go towards the same parts (checked) |
| ont1873b_6 | parallel_through_foot (foot between B and C) | 36 | accept: I.26 for DE = AH, I.34 for DF = HG |
| ont1873b_7 | through_the_centre | 31 | accept: I.26 then I.4 for the equal triangles, I.34 for the halves |
| ont1874_6 | equal_angles (D nearer AB) | 12 | accept |
| ont1874_7 | angle_sum | 12 | accept |
| ont1875_5 | interior_and_exterior | 36 | accept: I.32 only, with Cor. 1 masked as declared |
| ont1875_6 | parallel_through_E / parallel_through_C | 20 / 25 | accept both: I.26 with the side between the equal angles |
| ont1875_7 | produce_AB / produce_CB | 18 / 21 | produce_AB accept; produce_CB: F1 (also the shared s1 feature) |

`python3 procedure/check.py content/euclid-book1` passes, and `tools/test_menus.py` runs 35 tests, all passing. The 124 `anchor.*` files are the anchor stage's single-step problems, not the 34 sampled problems, and were not reviewed here.

## Handed on


## Response

- **F1.** Fixed by the rule the review states: a reason or a feature states only what holds in its own case. In the `opposite` case, the decision's reason now says only that D is on the other side of the straight line XE from Y, and names no angle. The method choice's shared feature now says only what holds for both methods: the triangle EBD is compared with the triangle on BD and the other equal side. The bank regenerated through the pipeline: 1 problem changed, and 3 anchor problems cut from it changed with it. Split-anchor and check pass.
