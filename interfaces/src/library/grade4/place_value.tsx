// "What digits are worth": a digit of a number is carried down to the ground, where it stands as that many small cubes.
// A 0, or two together, from the piles is then put behind it, and every cube becomes ten: a cube a rod, a rod a square, a square a block,
// a block a tower of ten blocks, all in their true proportions. The number on the ground is only what the player has
// laid there. A problem may ring digits (`mark`); the rings change nothing that can be done.
import { translate, type Svgx } from "dragology";
import { C, DIGIT, carryFrame, digit, dots, mark, number, tile, TILE, wanted } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

type S = {
  n?: string;
  /** The number was carried in, not given: until a digit is taken down, another may be carried in its stead. */
  carried?: boolean;
  mark?: number[];
  /** The whole number is to be taken apart, so that carrying down a further digit is a step of that skill. */
  apart?: boolean;
  /** The 0s laid behind each digit that has been taken down, by the digit's place in the writing. */
  z: Record<number, number>;
};

const NUMBER = /^(0|[1-9]\d{0,4})$/;
const read = (v: unknown) => (v !== undefined && NUMBER.test(String(v)) ? String(v) : undefined);
const marks = (v: unknown, n: string | undefined) => {
  const at = String(v ?? "").split(",").filter((x) => /^\d$/.test(x)).map(Number).filter((k) => k < (n?.length ?? 0));
  return at.length ? at : undefined;
};
const MOST = 5;
const part = (d: string, z: number) => d + "0".repeat(z);

// ---- where things are ----------------------------------------------------------------------------------------------
const W = 776, H = 404;
/** The ground the cubes stand on, the cards under it, and the pile of 0s. */
const GROUND = 320, CARD = { y: 325, w: 24, h: 30 }, PILE: Rect = { x: W / 2 - 66, y: 366, w: 132, h: 38 };
/** The two piles of 0s: single ones, and pairs that stay together. */
const PAIR = { w: 58, h: TILE.h };
/** The edge of one small cube: a tower of ten thousand is a hundred of them high. */
const U = 2.6;
const colW = (count: number) => W / Math.max(count, 3);
const centre = (k: number, count: number) => (W - count * colW(count)) / 2 + (k + 0.5) * colW(count);
const plot = (k: number, count: number): Rect => ({ x: centre(k, count) - colW(count) / 2 + 2, y: 52, w: colW(count) - 4, h: H - 52 });

// ---- the cubes -----------------------------------------------------------------------------------------------------
const CUBE = { face: "#f0b453", top: "#fbd998", side: "#b87a22", line: "#7c4f12" };
/** A box whose front is w by h with its bottom left corner at (0, 0), `d` deep, cut into ten along the given ways. */
function box(w: number, h: number, d: number, across = 0, up = 0): Svgx {
  const cut = [
    ...Array.from({ length: across ? across - 1 : 0 }, (_, i) => `M${((i + 1) * w) / across} 0v${-h}`),
    ...Array.from({ length: up ? up - 1 : 0 }, (_, i) => `M0 ${(-(i + 1) * h) / up}h${w}`),
  ].join("");
  return (
    <g>
      <path d={`M0 ${-h}l${d} ${-d}h${w}l${-d} ${d}z`} fill={CUBE.top} stroke={CUBE.line} strokeWidth={0.6} strokeLinejoin="round" />
      <path d={`M${w} 0l${d} ${-d}v${-h}l${-d} ${d}z`} fill={CUBE.side} stroke={CUBE.line} strokeWidth={0.6} strokeLinejoin="round" />
      <rect transform={translate(0, -h)} width={w} height={h} fill={CUBE.face} stroke={CUBE.line} strokeWidth={0.7} />
      {cut ? <path d={cut} stroke={CUBE.line} strokeWidth={0.35} strokeOpacity={0.8} fill="none" /> : null}
    </g>);
}
const TEN = 10 * U;
/** One thing worth 1 followed by `z` 0s, standing with its bottom left corner at (0, 0), and its width. */
const THINGS: { w: number; draw: () => Svgx }[] = [
  { w: 6, draw: () => box(6, 6, 2.4) },
  { w: 5, draw: () => box(5, TEN, 2, 0, 10) },
  { w: TEN, draw: () => box(TEN, TEN, 1.2, 10, 10) },
  { w: TEN, draw: () => box(TEN, TEN, 12, 10, 10) },
  { w: TEN, draw: () => <g>{Array.from({ length: 10 }, (_, i) => <g transform={translate(0, -i * TEN)}>{box(TEN, TEN, 7)}</g>)}</g> },
  // ten towers, one behind another
  { w: TEN, draw: () => <g>{Array.from({ length: 10 }, (_, j) => <g transform={translate((9 - j) * 4, -(9 - j) * 0.9)}>{Array.from({ length: 10 }, (_, i) => <g transform={translate(0, -i * TEN)}>{box(TEN, TEN, 4)}</g>)}</g>)}</g> },
];

/** The `count` things of digit `k`, standing on the ground, closer together where there is little room. Small things
 *  stand five to a row, a second row behind the first; the tall ones all in one. */
export function heap(k: number, count: number, z: number, x: number, room: number): Svgx {
  const t = THINGS[z];
  const per = z < 4 ? 5 : 9;
  const inRow = Math.min(count, per);
  const pitch = inRow > 1 ? Math.min(t.w + (z === 3 ? 13 : 6), Math.max(3, (room - t.w) / (inRow - 1))) : 0;
  const wide = t.w + pitch * (inRow - 1);
  const rise = [16, 40, 40, 46][z] ?? 0;
  return (
    <g pointerEvents="none">
      {Array.from({ length: count }, (_, i) => (count > per ? (i < count - per ? i + per : i - (count - per)) : i)).map((j) => (
        <g id={`thing${k}-${j}`} transform={translate(x - wide / 2 + (j % per) * pitch, GROUND - Math.floor(j / per) * rise)}>
          <g id={`as${k}-${j}-${z}`}>{t.draw()}</g>
        </g>))}
    </g>);
}

// ---- drops ---------------------------------------------------------------------------------------------------------
function drops(s: S): Drop<S>[] {
  const out: Drop<S>[] = [];
  const digits = [...(s.n ?? "")];
  digits.forEach((d, k) => {
    const z = s.z[k], to = (v: number | undefined): S => {
      const { [k]: _gone, ...others } = s.z;
      return { ...s, z: v === undefined ? others : { ...others, [k]: v } };
    };
    const home = { x: centre(k, digits.length) - 30, y: 0, w: 60, h: 48 };
    if (z === undefined) {
      // where the whole number is being taken apart, taking a further digit down is going on to the next part
      out.push({ piece: `digit${k}`, step: { skill: s.apart && Object.keys(s.z).length ? "apart.2" : "worth.1" }, to: to(0), zone: plot(k, digits.length) });
      return;
    }
    if (z < MOST) out.push({ piece: "coin", step: { skill: "worth.1" }, to: to(z + 1), zone: plot(k, digits.length) });
    if (z + 1 < MOST) out.push({ piece: "coin2", step: { skill: "worth.1" }, to: to(z + 2), zone: plot(k, digits.length) });
    if (z > 0) out.push({ piece: `zero${k}`, step: { skill: "worth.1" }, to: to(z - 1), zone: PILE });
    else out.push({ piece: `lead${k}`, step: "move", to: to(undefined), zone: home });
  });
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const lifted = (d: string, size: { w: number; h: number }): Svgx => (
  <g>
    <rect transform={translate(2, 4)} width={size.w} height={size.h} rx={7} fill={C.ink} opacity={0.22} />
    {digit(d, size)}
  </g>);

function draw(s: S, ui: Ui): Svgx {
  const digits = [...(s.n ?? "")], L = digits.length;
  return (
    <g>
      {s.n === undefined ? <g id="inlet">{wanted({ x: W / 2 - 100, y: 0, w: 200, h: DIGIT.h })}</g> : null}
      <rect id="ground" transform={translate(8, GROUND)} width={W - 16} height={3} rx={1.5} fill={C.muted} />
      {digits.map((d, k) => (
        <g id={`top${k}`} transform={translate(centre(k, L) - DIGIT.w / 2, 2)}>
          {digit(d)}
          {s.mark?.includes(k) ? mark({ x: 0, y: 3, w: DIGIT.w, h: DIGIT.h - 6 }) : null}
        </g>))}
      {digits.map((d, k) => (s.z[k] === undefined && ui.can(`digit${k}`)
        ? <g {...ui.piece(`digit${k}`)} transform={translate(centre(k, L) - DIGIT.w / 2, 2)}>{lifted(d, DIGIT)}<g transform={translate(DIGIT.w / 2, DIGIT.h - 6)}>{dots(3, 1, C.muted)}</g></g> : null))}
      {digits.map((d, k) => (s.z[k] === undefined ? null : heap(k, Number(d), s.z[k], centre(k, L), colW(L) - 16)))}
      {digits.map((d, k) => {
        const z = s.z[k];
        if (z === undefined) return null;
        const value = part(d, z), x = centre(k, L) - (value.length * CARD.w) / 2;
        return (
          <g id={`card${k}`}>
            <g {...ui.piece(`part${k}`)} transform={translate(x, CARD.y)}>
              {carryFrame({ x: -3, y: -3, w: value.length * CARD.w + 6, h: CARD.h + 6 }, ui.can(`part${k}`))}
              {number(value, CARD)}
            </g>
            {/* the digit is taken back while nothing is behind it, and the last 0 whenever there is one */}
            {z === 0
              ? <g {...ui.piece(`lead${k}`)} transform={translate(x, CARD.y)}>{digit(d, CARD)}</g>
              : <g {...ui.piece(`zero${k}`)} transform={translate(x + z * CARD.w, CARD.y)}>{digit("0", CARD)}</g>}
          </g>);
      })}
      {s.n === undefined ? null : (
        <g id="pile" transform={translate(W / 2 - 44, PILE.y)}>
          {[6, 3].map((y) => <g transform={translate(0, y)}>{tile("0", TILE, false)}</g>)}
          <g {...ui.piece("coin")}>{tile("0")}</g>
          <g transform={translate(48, 0)}>
            {[6, 3].map((y) => <g transform={translate(0, y)}>{tile("00", PAIR, false)}</g>)}
            <g {...ui.piece("coin2")}>{tile("00", PAIR)}</g>
          </g>
        </g>)}
    </g>);
}

function inlets(s: S): Inlet<S>[] {
  if (s.n !== undefined && !(s.carried && !Object.keys(s.z).length)) return [];
  return [{
    type: "number",
    zone: { x: W / 2 - 100, y: 0, w: 200, h: DIGIT.h },
    put: (v) => { const n = read(v); return n === undefined ? s : { n, carried: true, z: {} }; },
  }];
}

export const placeValue: Kind<S> = {
  kind: "place-value",
  name: "What digits are worth",
  skills: {
    "worth.1": "Carry a digit to the ground and lay 0s behind it, one for each step its cubes must grow.",
    "apart.2": "Taking the whole number apart, with one digit on the ground, carry down a further one.",
  },
  start: (g) => {
    const n = read(g.n), mark = marks(g.mark, n);
    return { n, z: {}, ...(mark ? { mark } : {}), ...(g.apart ? { apart: true } : {}) };
  },
  size: () => ({ w: W, h: H }),
  draw,
  drops,
  outlets: (s): Outlet[] => [...(s.n ?? "")].flatMap((d, k) => (k in s.z ? [{ piece: `part${k}`, type: "number", value: part(d, s.z[k]) }] : [])),
  inlets,
  card: (s) => s.n ?? "?",
  samples: [{ n: "37" }, { n: "407", apart: "yes" }, { n: "10" }, { n: "99" }, { n: "407" }, { n: "3052" }, { n: "90407" }, { n: "99999" }, { n: "10000" }, { n: "7377", mark: "0,2" }, {}],
};
