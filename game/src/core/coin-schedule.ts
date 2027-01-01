// The shape of a course's monument prices and puzzle bonuses (coins.ts; docs/theory/161). Until they are calculated, a
// course has none: its monuments are not for sale.

export type CoinSchedule = {
  /** Each puzzle's full-score step B̄_p. */
  bonuses: Record<string, number>;
  /** Each monument's base price: it costs g^J times this, J the purchases so far. */
  monuments: Record<string, number>;
  /** Why the course has no schedule. */
  missing: string[];
};

export const noSchedule = (): CoinSchedule => ({ bonuses: {}, monuments: {}, missing: ["the monument prices (docs/theory/161)"] });
