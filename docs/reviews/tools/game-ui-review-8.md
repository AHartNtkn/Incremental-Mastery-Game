# Tool review 8: game-ui

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** dfa5b08b, file at cc09ec9b: `game/src/ui/App.tsx`
**Verdict:** pass

Game-ui review 7 F1 is fixed. The can't-afford note now shows `price − woodlandForecast(purse, cap).end`, the shortfall after everything planted has grown, so review 7's example now reads "needs 50 🪵 more", which is correct. That branch is reached only when `untilRipe` is infinite, meaning end − store < price − store, so the amount shown is always positive. The cap is 1.92 × price (economy.ts `capacity`), so a cap below the price never hides a shortfall that more study couldn't close, and the "Research and building plant more" advice stays true (principle 13). F2 was closed in economy.ts by cc09ec9b and the constant rename 2116670d (game review 11, game-constants review 7). `tsc --noEmit` is clean, and 35 of 35 tests pass.
