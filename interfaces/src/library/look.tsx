// How things look on every component, so that a number is recognizably a number wherever it turns up. Subject-free.
import { translate, type Svgx } from "dragology";
import type { Rect } from "./table";

export const C = {
  ink: "#0f172a", muted: "#64748b", line: "#cbd5e1", paper: "#ffffff", table: "#f8fafc", slot: "#f1f5f9",
  accent: "#2563eb", warm: "#b45309", warmFill: "#fef3c7",
};
/** A colour for each place, from the ones up; places after the point take the last ones, tenths first. A written number
 *  is never coloured by place, because then lining two numbers up would be matching colours instead of knowing places.
 *  A component may colour what the player has already put in a place. */
const PLACES = [
  { fill: "#dbeafe", line: "#2563eb" }, { fill: "#dcfce7", line: "#15803d" }, { fill: "#fef3c7", line: "#b45309" },
  { fill: "#fce7f3", line: "#be185d" }, { fill: "#ede9fe", line: "#6d28d9" }, { fill: "#cffafe", line: "#0e7490" },
];
const AFTER = [{ fill: "#e2e8f0", line: "#475569" }, { fill: "#f5f5f4", line: "#78716c" }];
/** The colour of place `i`: 0 is the ones, 1 the tens, -1 the tenths. */
export const place = (i: number) => (i < 0 ? AFTER[Math.min(-i - 1, 1)] : PLACES[i % PLACES.length]);

const PLAIN = { fill: "#fffbeb", line: "#a8a29e" };
/** One digit in its square, plain, or in the colour of place `i` once the player has settled its place. */
export const DIGIT = { w: 34, h: 44 };
export function digit(d: string | number, size = DIGIT, i?: number): Svgx {
  const c = i === undefined ? PLAIN : place(i);
  return (
    <g>
      <rect width={size.w} height={size.h} rx={7} fill={c.fill} stroke={c.line} strokeWidth={1.5} />
      <text transform={translate(size.w / 2, size.h / 2 + size.h * 0.2)} textAnchor="middle" fontSize={size.h * 0.6} fontWeight={600} fill={C.ink}>{String(d)}</text>
    </g>);
}
/** The digits of a written number ("407", "3.50"), each with its place: 0 is the ones, -1 the tenths. */
export function places(n: string): { d: string; i: number }[] {
  const [whole, after = ""] = n.split(".");
  return [...[...whole].map((d, k) => ({ d, i: whole.length - 1 - k })), ...[...after].map((d, k) => ({ d, i: -1 - k }))];
}
const POINT = 12;
/** The width of a written number drawn by `number`. */
export const numberWidth = (n: string, size = DIGIT) => places(n).length * size.w + (n.includes(".") ? POINT : 0);
/** A written number as one strip, its top-left corner at (0, 0). */
export function number(n: string, size = DIGIT): Svgx {
  return (
    <g>
      {places(n).map(({ d, i }, k) => <g transform={translate(k * size.w + (i < 0 ? POINT : 0), 0)}>{digit(d, size)}</g>)}
      {n.includes(".") ? <circle transform={translate(n.indexOf(".") * size.w + POINT / 2, size.h - 7)} r={3.5} fill={C.ink} /> : null}
    </g>);
}
/** An empty place that waits for something to be put in it. */
export const slot = (r: Rect): Svgx => <rect transform={translate(r.x, r.y)} width={r.w} height={r.h} rx={9} fill={C.slot} stroke={C.muted} strokeWidth={1.5} strokeDasharray="6 5" />;
