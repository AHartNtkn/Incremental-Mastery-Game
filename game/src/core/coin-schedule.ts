// The shape of a course's coin numbers (coins.ts; docs/theory/161 §7). They are calculated from the course on
// lesson-tied income; until that calculation has every input it needs (161 §7 "What is not yet fixed"), a
// course has no schedule: no upgrades, no monument prices, and the game shows no coin side.

export type CoinSchedule = {
  /** k_ℓ: upgrade ℓ multiplies its building's production by k[ℓ − 1]; k.length is the upgrades per building. */
  k: number[];
  /** b(ℓ): a building's upgrade ℓ costs g^J · b[ℓ − 1]. */
  b: number[];
  /** Skills learned before any building's upgrade ℓ can be bought: gates[ℓ − 1]. */
  gates: number[];
  /** The price factor of each purchase. */
  g: number;
  /** Each puzzle's full-score step B̄_p. */
  bonuses: Record<string, number>;
  /** The leave-one-out wall (note 148 §6): each puzzle's minutes to a decent score, and the duration margin w_t. */
  wall?: { minutes: Record<string, number>; margin: number };
  /** Each monument's base price: it costs g^J times this. */
  monuments: Record<string, number>;
  /** Why the course has no schedule. */
  missing: string[];
};

/** What a course has until its coin numbers are calculated: nothing to buy. */
export const noSchedule = (): CoinSchedule => ({
  k: [], b: [], gates: [], g: 1, bonuses: {}, monuments: {},
  missing: ["the puzzle factor F_max, the leave-one-out wall and the upgrade price ladder (docs/theory/161 §7)"],
});
