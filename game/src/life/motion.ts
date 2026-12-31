// Timing shared by the activities (content/<subject>/town/life/acts/): easing between poses, and counting round a loop.

const unit = (t: number) => Math.min(1, Math.max(0, t));
/** 0 to 1 as t goes 0 to 1, easing in and out along a cosine. */
export const swing = (t: number) => .5 - .5 * Math.cos(Math.PI * unit(t));
/** The same, a little brisker in the middle (smoothstep). */
export const smooth = (t: number) => { const u = unit(t); return u * u * (3 - 2 * u); };
/** How far frame k is from frame a to frame b, for `swing` and `smooth`. */
export const span = (k: number, a: number, b: number) => (k - a) / (b - a);
/** What is left of a after whole n's, never negative (% can be). */
export const mod = (a: number, n: number) => ((a % n) + n) % n;
