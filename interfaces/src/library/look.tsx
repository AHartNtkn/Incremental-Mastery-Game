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
/** An empty place that waits for something to be put in it. A place for a number that is missing is `wanted`. */
export const slot = (r: Rect): Svgx => <rect transform={translate(r.x, r.y)} width={r.w} height={r.h} rx={9} fill={C.slot} stroke={C.muted} strokeWidth={1.5} strokeDasharray="6 5" />;
/** The place of a number, or another value, that is missing and can be carried in. */
export function wanted(r: Rect): Svgx {
  const size = Math.min(28, r.h * 0.6);
  return <g>{slot(r)}<text transform={translate(r.x + r.w / 2, r.y + r.h / 2 + size * 0.36)} textAnchor="middle" fontSize={size} fontWeight={700} fill={C.muted}>?</text></g>;
}

// ---- what the hand can do ------------------------------------------------------------------------------------------
// The same signs everywhere. A blue tile is something to choose: a digit, a word (digits.tsx). Dots are where to take
// hold. Gold is a result that can be carried off, drawn only while there is somewhere to carry it to (`ui.can`). A thick blue ring marks what a problem asks about, and does nothing.
/** The wood of racks and trays. */
export const WOOD = { face: "#f6e7c8", edge: "#b08650", floor: "#fbf2de" };

/** A choice as a tile, its top-left corner at (0, 0): a digit from a rack, or a word. `up`: it can be taken up now. */
export const TILE = { w: 34, h: 38 };
export function tile(text: string | number, size = TILE, up = true, font = 24): Svgx {
  return (
    <g>
      <rect transform={translate(1, 3)} width={size.w} height={size.h} rx={7} fill={C.ink} opacity={up ? 0.22 : 0} />
      <rect width={size.w} height={size.h} rx={7} fill="#dbeafe" stroke={C.accent} strokeWidth={1.6} />
      <text transform={translate(size.w / 2, size.h / 2 + font * 0.36)} textAnchor="middle" fontSize={font} fontWeight={700} fill={C.ink}>{String(text)}</text>
    </g>);
}

/** Dots to take hold by, `across` by `down` of them, centred on (0, 0). */
export const dots = (across: number, down: number, fill: string): Svgx => (
  <g>
    {Array.from({ length: across * down }, (_, k) => (
      <circle transform={translate(((k % across) - (across - 1) / 2) * 8, (Math.floor(k / across) - (down - 1) / 2) * 8)} r={2.2} fill={fill} />))}
  </g>);

/** The gold frame round a result that is carried off as it lies; `on` is `ui.can` of its piece. */
export const carryFrame = (r: Rect, on: boolean): Svgx => (
  <rect transform={translate(r.x, r.y)} width={r.w} height={r.h} rx={10} fill={C.warmFill} stroke={C.warm} strokeWidth={1.6} opacity={on ? 1 : 0} pointerEvents={on ? undefined : "none"} />);
/** The size of a word on its tile. */
export const WORD = 18;
/** The gold grip of a result that can't be taken by its own pieces, because they are moved by themselves. Its top-left
 *  corner is at (0, 0); lying down it is as wide as it is otherwise high. */
export const GRIP = { w: 24, h: 40 };
export function carryGrip(lying = false): Svgx {
  const w = lying ? GRIP.h : GRIP.w, h = lying ? GRIP.w : GRIP.h;
  return (
    <g>
      <rect transform={translate(1, 3)} width={w} height={h} rx={8} fill={C.ink} opacity={0.18} />
      <rect width={w} height={h} rx={8} fill={C.warmFill} stroke={C.warm} strokeWidth={1.6} />
      <g transform={translate(w / 2, h / 2)}>{dots(lying ? 3 : 2, lying ? 2 : 3, C.warm)}</g>
    </g>);
}

/** The ring round what a problem asks about: `r` is the thing itself, the ring stands clear of it. */
export const mark = (r: Rect): Svgx => (
  <rect transform={translate(r.x - 6, r.y - 5)} width={r.w + 12} height={r.h + 10} rx={13} fill="none" stroke={C.accent} strokeWidth={3.5} pointerEvents="none" />);

/** "One more", because a ten was used before: a piece to be set on a column, centred on (0, 0). */
export const ONE_MORE = { w: 40, h: 24, fill: "#9a4f2c" };
export const oneMore = (): Svgx => (
  <g>
    <rect transform={translate(-19, -9)} width={ONE_MORE.w} height={ONE_MORE.h} rx={12} fill={C.ink} opacity={0.18} />
    <rect transform={translate(-20, -12)} width={ONE_MORE.w} height={ONE_MORE.h} rx={12} fill={ONE_MORE.fill} />
    <text transform={translate(0, 5.5)} textAnchor="middle" fontSize={16} fontWeight={700} fill={C.paper}>+1</text>
  </g>);

/** A bead that is counted, centred on (0, 0). */
export const bead = (fill: string): Svgx => (
  <g>
    <circle r={9} fill={fill} />
    <circle transform={translate(-3, -3.2)} r={2.6} fill={C.paper} opacity={0.55} />
  </g>);

/** A marble that fills a well of a picture, centred on (0, 0). */
export const marble = (r: number): Svgx => (
  <g>
    <circle transform={translate(r * 0.1, r * 0.18)} r={r} fill="#3f2a10" fillOpacity={0.25} />
    <circle r={r} fill="#134e4a" />
    <circle transform={translate(-r * 0.08, -r * 0.1)} r={r * 0.84} fill="#0f766e" />
    <circle transform={translate(-r * 0.18, -r * 0.22)} r={r * 0.56} fill="#14b8a6" />
    <circle transform={translate(-r * 0.36, -r * 0.4)} r={r * 0.2} fill="#f0fdfa" />
  </g>);
