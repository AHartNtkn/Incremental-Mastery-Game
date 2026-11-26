# Tool review 3: game-ui

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** the change to `game/src/ui/clock.ts` in 8dec0ae
**Verdict:** pass

`researchBar` now reads a unit's last practice as `latticeMs(last)`, the local midnight that starts that lattice day. That matches the stamp convention game review 4 checked: a stamp is a whole lattice day number. The bar's end is still the local midnight on which the forecast research comes, so the countdown and the fill share one clock. No other UI file changed.
