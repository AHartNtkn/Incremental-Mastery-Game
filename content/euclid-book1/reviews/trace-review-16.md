# Trace review 16: Book I worked solutions

Reviewed: euclid-book1 stages trace, at 56888dc. Governing: note 15 §7.16 rule 2; brainstorm 08 §5 (reviewer brief).

## Question

Would a careful teacher accept this as showing every step a learner takes?

## Verdict

Accepted. Every one of the 44 traces shows each step a learner takes, with its inputs, rule, result and reason. Each inference is valid in Book I with the right correspondence, each case decision names its deciding feature, and each trace ends in its item's goal. No reason, decision feature, method feature or free-choice class states anything false for its own figure and case. Review 15's F1 is fixed, and the same kind of defect was not found anywhere else.

## Findings on the question

- None.

**How it was read.** Each trace was printed step by step, including the expansions of all five suppositions, and checked against its figure:

- **Correspondences.** In every I.4, I.8 and I.26, the triangles were matched vertex to vertex, and each result was checked against the sides and angles that correspond.
- **Sides of lines.** For every I.27, I.28 and I.29, the sides of the transversal were checked on the coordinates.
- **Angles in reasons and features.** A script read the stored coordinates. Every three-letter angle named in any result, reason, feature or free-choice text was measured: none of the 1,230 angles in results is within 2° of a straight or zero angle. In the texts, the only three-letter name within 3° is "the straight lines ABC and ABD", which names a straight line, not an angle. The script also tested the 25 claims of the form "XY lies inside the angle …", and all are true.
- **Unused steps.** No inference step goes unused by a later step, apart from each trace's last step.
- **Method features.** Every method-choice feature was checked against each method it names.

**Review 15's F1 is fixed.** In `ont1875_7` `produce_CB`:

- s5 now reads "D is on the other side of the straight line CE from A". It names no angle, and it is true: D is above CE and A below.
- The shared s1 feature now reads "either way the triangle EBD is compared with the triangle on BD and the other equal side". That holds for both methods: `produce_AB` compares EBD with CBD (s13), and `produce_CB` compares EBD with ABD (s16).
- The solver's `same` branch was also checked. Its reason, "BD lies inside the angle EB{Y}", names a proper angle that contains BD for both values of X. No bank trace takes that branch for `produce_CB`.

| Problem | Method (case) | Steps | Verdict on the question |
|---|---|---|---|
| cop1888_10b | angle_sums | 9 | accept: BC inside ABD is true (ABD 126°); I.32 twice, cancel to BAD + BDA = BCA |
| cop1888_3b_about | produce_one_line (between two lines) | 12 | accept: AB produced falls in FBG; I.13 twice, three angle sums, add to 4R |
| cop1888_3b_bisectors | halves_of_two_right | 10 | accept |
| cop1888_3b_common_segment | whole_and_part | 4 + 6 in supposition | accept. The free class "any point E off AC" is true here: the "inside" reading is made only in the supposition's own figure (note 51; review 9 S5), and the real figure reads only I.13 on AC |
| cop1888_3b_half_difference | perpendicular_splits | 5 | accept: BE inside CBA and BA inside EBD both hold; goal in the declared form |
| cop1888_3b_intersecting | adjacent_angles | 3 | accept |
| cop1888_3b_one_side | adjacent_angles | 5 | accept: the angles in turn from BC to BD |
| cop1888_3b_reentrant | produce_the_bisector | 7 | accept |
| cop1888_3b_supplemental | one_proposition | 1 | accept |
| cop1888_6ii | joining_line (C outside) | 10 | accept: C at 231° is outside BAP and its vertical angle; P and Q on one side of AC for I.28 |
| cop1889_2 | after_I6 | 7 + 4 × 9 in suppositions | accept: each I.4 correspondence (D↔A, B↔C and the rest) gives the stated third side, angles and areas |
| cop1889_3b | sss_then_sas | 2 | accept |
| cop1889_5b | I.17 / I.16 / I.32 (R on QC) | 9 / 8 / 10 | accept all three; I.16's feature (RQ produced beyond Q) is true in this case |
| cop1889_6b | interior_angles / exterior_angle / diagonal | 9 / 19 / 11 | accept all three; in I.4 on ABC and CDA, A↔C, B↔D |
| cop1889_7b | same_base_same_parallels | 19 | accept: E is on DK and on AF; I.4 gives EB = EC, I.37 gives the area |
| cop1889_8 | alternate_angles | 15 | accept: B and D on opposite sides of AC for both I.27s |
| cop1889_9 | four_squares / inner_square | 107 / 160 | accept both: I.33 joins towards the same parts, the four I.36s and the area splits; the inner square's I.4s and the I.34 halves |
| csc1873aug_5b | diagonals | 11 | accept |
| csc1873aug_6 | angles (F on DC produced) | 12 | accept: I.16, I.17, I.19 |
| csc1873may_5 | I.1_and_I.8 / I.11 | 83 / 80 | accept both: B lies between O and F; the three I.4s, four I.5s and halves |
| csc1873may_6 | triangles | 10 | accept |
| csc1874jan_4 | angle_sums (meet between A, K and B, L) | 26 | accept: I.32 Cor. 1 and I.32 in AOB; goal 2·AOB = C + D |
| csc1874jan_6 | right_angled_triangles (P off the side lines) | 51 | accept |
| csc1874jan_6_oblong | right_angled_triangles (P off the side lines) | 50 | accept |
| ont1873a_6 | isosceles / squares | 10 / 8 | accept both |
| ont1873a_7 | equal_triangles | 12 | accept |
| ont1873a_8 | equal_triangles / equal_and_parallel | 11 / 14 | accept both: D and F on opposite sides of AC for I.27; I.33 joins B→C and D→F towards the same parts |
| ont1873b_6 | parallel_through_foot (foot between B and C) | 36 | accept: D and B on one side of AG for I.29; in I.26, AD is opposite the right angles |
| ont1873b_7 | through_the_centre (E off the diagonals) | 31 | accept: OE falls in COD; X and Y on opposite sides of AC |
| ont1874_6 | equal_angles (D nearer AB) | 12 | accept: AD at 45° lies inside BAC (67°) |
| ont1874_7 | angle_sum | 12 | accept |
| ont1875_5 | interior_and_exterior | 36 | accept |
| ont1875_6 | parallel_through_E / parallel_through_C | 20 / 25 | accept both: in I.26 the sides AD, EF (and AD, CF) lie between the equal angles |
| ont1875_7 | produce_AB / produce_CB | 18 / 21 | accept both; review 15 F1 fixed |

That is 34 problems and 44 traces: 1,073 steps, counting the steps inside the five supposition expansions. `python3 procedure/check.py content/euclid-book1` passes, and `tools/test_menus.py` runs 35 tests, all passing. The `anchor.*` files were not reviewed.

## Handed on

