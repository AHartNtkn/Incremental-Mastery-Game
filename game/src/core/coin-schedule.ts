// The shape of a course's coin numbers. Their calculation was built on a reference player, which accepted text
// no longer has; until coin prices are derived from design.md A8 and A9 alone (docs/theory/161), a course has
// no schedule and the game offers only each building's free opening, which shows no coin side at all.

export type Level = { price: number; gate: number };

/** Level ℓ costs theta·g^U·levels[ℓ − 1].price after U paid upgrades. */
export type Inflation = { theta: number; g: number; lambda: number; J: number };

export type CoinSchedule = {
  /** Level ℓ is levels[ℓ − 1]; levels.length is the levels each building has. */
  levels: Level[];
  /** The price factors; undefined while only the openings are offered (θ·g^U is then 1). */
  inflation?: Inflation;
  /** The level factor; undefined when only openings are offered. */
  k?: number;
  /** The puzzle budget. */
  budget?: number;
  /** Each puzzle's full-score step B̄_p. */
  bonuses: Record<string, number>;
  /** Each monument's price. */
  monuments: Record<string, number>;
  notes: string[];
  /** Why only the openings are offered. */
  missing: string[];
};

/** Level 1 alone, free and ungated: what is offered while no schedule is derived. */
export const openingsOnly = (missing: string[]): CoinSchedule => ({
  levels: [{ price: 0, gate: 0 }],
  bonuses: {},
  monuments: {},
  notes: [],
  missing,
});

/** What is offered for a course today: the openings, until docs/theory/161 settles the prices. */
export const noSchedule = () => openingsOnly(["coin prices from design.md A8 and A9 (docs/theory/161)"]);
