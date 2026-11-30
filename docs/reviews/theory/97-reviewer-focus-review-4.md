# Theory review 4 of note 97: reviewer focus

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 97 at 65e85950
**Declared question:** are review 3's findings resolved, and do the new claims (the near-natural design and the pilot) follow?
**Verdict:** fail (one claim about the pilot)

## Resolved

- **F1.** M10′ is bannered as withdrawn and its plan is struck. §5 cites
  the pilot and M10″.
- **F2.** The stakes hold E[D₀] at 12.86 and give +18% and +36%, "a sixth
  to a third", conditional on the 0.55/0.25 effect.
- **F3.** The ρ power figures (0.77, 0.49 and 0.36) are stated, along with
  the 3.5× load caveat. The near-natural size checks: 2,200 / 6 ≈ 367
  notes, which is about 1,100 reads.

## F1. The pilot cannot show that the effect is too small

The note says the 20-note pilot (6 planted defects per note, so 120)
"estimate[s] the focus effect and ρ. From those, M10″'s size is derived,
or the pilot shows the effect is too small to be worth measuring."

At the assumed effect, the paired difference per defect is b − c =
0.169 − 0.137 = 0.032. With 120 defects, its standard error is
√((b + c − 0.032²)/120) = 0.050. So:
- the pilot's 95% interval for the effect is about ±0.10, three times
  the effect itself;
- if the assumed effect is real, the pilot's estimate is 0 or below with
  probability Φ(−0.032/0.050) = 0.26. A rule that stops when the pilot
  "shows the effect is too small" drops a real effect about one time in
  four;
- if there is no effect, the pilot shows twice the assumed effect with
  probability 0.10, and M10″ would then be sized to an effect that does
  not exist.

This assumes independent defects. ρ > 0 makes it worse.

A pilot this size can estimate the nuisance parameters:
- the discordance rate;
- roughly, ρ;
- whether planted defects are caught like natural ones.

It cannot estimate the effect. The standard design sizes the main study
for the smallest effect worth its cost, which the stakes paragraph
already gives, using the pilot's nuisance estimates, and never stops on
the pilot's effect estimate.

**To pass:** say the pilot estimates ρ, the discordance rate and how
planted defects compare with natural ones. Size M10″ for a stated
smallest effect worth the reads, for example the 0.55/0.25 effect or the
+18% step, and drop "the pilot shows the effect is too small".
Everything else holds.
