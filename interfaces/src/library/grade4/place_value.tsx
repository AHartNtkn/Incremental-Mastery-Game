// "What digits are worth": a whole number taken apart. Under each digit hangs a cup with that many beads. A cup slides
// down its track, and at each notch every bead becomes ten times bigger (bead, ten-stick, hundred-square, thousand-cube,
// bar of ten cubes) and the part written under them gains a 0. The parts are what other components take from it.
import { translate, type Svgx } from "dragology";
import { C, DIGIT, digit, number, place, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

type S = {
  n?: string;
  /** The number was carried in, not given: until a cup is pulled, another may be carried in its stead. */
  carried?: boolean;
  /** The notch each digit's cup stands at, by the digit's place in the writing; none while it hangs under its digit. */
  at: Record<number, number>;
};

const NUMBER = /^(0|[1-9]\d{0,4})$/;
const read = (v: unknown) => (v !== undefined && NUMBER.test(String(v)) ? String(v) : undefined);

/** The part a cup at notch `m` has written: its digit, then a 0 for each notch passed. A 0 stays 0. */
const part = (d: string, m: number) => (d === "0" ? "0" : d + "0".repeat(m));

// ---- where things are ----------------------------------------------------------------------------------------------
const W = 776, H = 404, COL = 148, NOTCHES = 5;
/** A tray within its column, the top of the cups, and the way from one notch to the next. */
const TRAY = { x: 18, w: 126, h: 114 }, CUP = { y: 64, h: 46 }, STEP = 45;
/** How far below a tray's top its peg is, hanging as a cup and standing at a notch. */
const PEG = { cup: CUP.h / 2, tray: 41 }, RAIL_X = 8;
const DIGIT_Y = 6;

const columns = (count: number) => (k: number) => (W - count * COL) / 2 + k * COL;
const middle = TRAY.x + TRAY.w / 2;
const top = (m: number | undefined) => (m === undefined ? CUP.y : CUP.y + STEP * (m + 1));
const SLOT: Rect = { x: W / 2 - 100, y: DIGIT_Y, w: 200, h: DIGIT.h };

// ---- drops ---------------------------------------------------------------------------------------------------------
function drops(s: S): Drop<S>[] {
  const out: Drop<S>[] = [];
  [...(s.n ?? "")].forEach((_, k) => {
    const now = s.at[k], piece = `cup${k}`;
    const { [k]: _gone, ...others } = s.at;
    // pulling a further cup, with one already out, is going on to the next part; choosing how deep is what it is worth
    const skill = now === undefined && Object.keys(others).length ? "apart.2" : "worth.1";
    if (now !== undefined) out.push({ piece, step: "move", to: { ...s, at: others } });
    for (let m = 0; m < NOTCHES; m++) if (m !== now) out.push({ piece, step: { skill }, to: { ...s, at: { ...s.at, [k]: m } } });
  });
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const WOOD = { face: "#f6e7c8", edge: "#b08650", floor: "#fbf2de" };
const PLAIN_BEAD = "#8b5e34";

const gloss = (r: number): Svgx => <circle transform={translate(-r * 0.32, -r * 0.36)} r={r * 0.28} fill={C.paper} opacity={0.55} />;

/** Lines across a piece that show the ten it is made of. */
const cuts = (x: number, y: number, w: number, h: number, across: boolean, width: number): Svgx => (
  <path d={Array.from({ length: 9 }, (_, i) => (across ? `M${x} ${y + ((i + 1) * h) / 10}h${w}` : `M${x + ((i + 1) * w) / 10} ${y}v${h}`)).join("")}
    stroke={C.paper} strokeWidth={width} strokeOpacity={0.85} fill="none" />);

/** A block seen from above and the right: its front from (x, y), and `d` deep. */
const block = (x: number, y: number, w: number, h: number, d: number, fill: string, light: string): Svgx => (
  <g>
    <path d={`M${x} ${y}l${d} ${-d}h${w}l${-d} ${d}z`} fill={light} stroke={fill} strokeWidth={1} strokeLinejoin="round" />
    <path d={`M${x + w} ${y}l${d} ${-d}v${h}l${-d} ${d}z`} fill={fill} />
    <path d={`M${x + w} ${y}l${d} ${-d}v${h}l${-d} ${d}z`} fill={C.ink} opacity={0.35} />
    <rect transform={translate(x, y)} width={w} height={h} fill={fill} />
  </g>);

/** One bead as it is at notch `m`, centred on (0, 0): each is ten of the one before. */
function token(m: number): Svgx {
  const { line, fill } = place(m);
  if (m === 0) return <g><circle r={10} fill={line} />{gloss(10)}</g>;
  if (m === 1) return <g><rect transform={translate(-4.5, -17)} width={9} height={34} rx={2} fill={line} />{cuts(-4.5, -17, 9, 34, true, 0.9)}</g>;
  if (m === 2) return (
    <g>
      <rect transform={translate(-11, -11)} width={22} height={22} rx={1.5} fill={line} />
      {cuts(-11, -11, 22, 22, true, 0.6)}
      {cuts(-11, -11, 22, 22, false, 0.6)}
    </g>);
  if (m === 3) return (
    <g>
      {block(-10.5, -5.5, 16, 16, 5.5, line, fill)}
      {cuts(-10.5, -5.5, 16, 16, true, 0.45)}
      {cuts(-10.5, -5.5, 16, 16, false, 0.45)}
    </g>);
  return (
    <g>
      {block(-10, -13, 14, 31, 6, line, fill)}
      {cuts(-10, -13, 14, 31, true, 1)}
    </g>);
}

/** Where bead `j` of nine lies: five and four, as in a ten-frame. */
const spot = (j: number, out: boolean) => ({ x: 15 + (j % 5) * 24, y: out ? (j < 5 ? 22 : 61) : j < 5 ? 13 : 33 });

/** A cup of beads, hanging under its digit or standing at a notch of its track. */
function cup(k: number, d: string, m: number | undefined, ui: Ui): Svgx {
  const out = m !== undefined, h = out ? TRAY.h : CUP.h;
  const n = Number(d);
  const value = out ? part(d, m) : "";
  const size = { w: 23, h: 28 }, wide = value.length * size.w;
  return (
    <g>
      <rect transform={translate(-10, (out ? PEG.tray : PEG.cup) - 4)} width={14} height={8} rx={4} fill={WOOD.edge} />
      <circle transform={translate(RAIL_X - TRAY.x, out ? PEG.tray : PEG.cup)} r={6} fill={WOOD.edge} stroke={C.paper} strokeWidth={1.5} />
      <rect transform={translate(2, 3)} width={TRAY.w} height={h - 3} rx={out ? 11 : 21} fill={C.ink} opacity={0.12} />
      <rect width={TRAY.w} height={h} rx={out ? 11 : 21} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
      <rect transform={translate(3, 3)} width={TRAY.w - 6} height={h - 6} rx={out ? 8 : 18} fill={WOOD.floor} />
      {Array.from({ length: 10 }, (_, j) => (j < n ? null : (
        <circle id={`hole${k}-${j}`} transform={translate(spot(j, out).x, spot(j, out).y)} r={6} fill="none" stroke={C.line} strokeWidth={1.2} />)))}
      {Array.from({ length: n }, (_, j) => (
        <g id={`bead${k}-${j}`} transform={translate(spot(j, out).x, spot(j, out).y)}>
          {out
            ? <g id={`as${k}-${j}-${m}`}>{token(m)}</g>
            : <g id={`as${k}-${j}-cup`}><circle r={8} fill={PLAIN_BEAD} />{gloss(8)}</g>}
        </g>))}
      {out ? (
        <g {...ui.piece(`part${k}`)} transform={translate((TRAY.w - wide) / 2, 82)}>
          <rect transform={translate(-4, -3)} width={wide + 8} height={size.h + 6} rx={9} fill={C.warmFill} stroke={C.warm} strokeWidth={1.5} opacity={ui.can(`part${k}`) ? 1 : 0} />
          <g id={`written${k}-${value}`}>{number(value, size)}</g>
        </g>) : null}
    </g>);
}

/** The groove a cup slides in: from where it hangs to the last of five notches, all alike. */
function track(x: number, k: number): Svgx {
  const from = CUP.y + PEG.cup, to = top(NOTCHES - 1) + PEG.tray;
  return (
    <g id={`track${k}`} transform={translate(x + RAIL_X, 0)}>
      <rect transform={translate(-2, from)} width={4} height={to - from} rx={2} fill={C.line} />
      {Array.from({ length: NOTCHES }, (_, m) => <circle transform={translate(0, top(m) + PEG.tray)} r={5.5} fill={C.paper} stroke={C.muted} strokeWidth={1.5} />)}
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  const digits = [...(s.n ?? "")];
  const x = columns(digits.length || NOTCHES);
  return (
    <g>
      {s.n === undefined ? (
        <g id="inlet">
          {slot(SLOT)}
          {[0, 1, 2, 3, 4].map((i) => <rect transform={translate(W / 2 - 85 + i * 35, DIGIT_Y + 8)} width={30} height={28} rx={6} fill="none" stroke={C.line} strokeWidth={1.5} />)}
        </g>
      ) : (
        // one band under all the digits: they are one written number, each digit over its own cup
        <rect id="band" transform={translate(x(0) + middle - 27, DIGIT_Y - 4)} width={(digits.length - 1) * COL + 54} height={DIGIT.h + 8} rx={12}
          fill={C.paper} stroke={C.line} strokeWidth={1.5} />
      )}
      {(digits.length ? digits : ["", "", "", "", ""]).map((_, k) => track(x(k), k))}
      {digits.map((d, k) => <g id={`digit${k}`} transform={translate(x(k) + middle - DIGIT.w / 2, DIGIT_Y)}>{digit(d)}</g>)}
      {digits.map((d, k) => <g {...ui.piece(`cup${k}`)} transform={translate(x(k) + TRAY.x, top(s.at[k]))}>{cup(k, d, s.at[k], ui)}</g>)}
    </g>);
}

function inlets(s: S): Inlet<S>[] {
  if (s.n !== undefined && !(s.carried && !Object.keys(s.at).length)) return [];
  return [{
    type: "number",
    zone: SLOT,
    put: (v) => { const n = read(v); return n === undefined ? s : { n, carried: true, at: {} }; },
  }];
}

export const placeValue: Kind<S> = {
  kind: "place-value",
  name: "What digits are worth",
  skills: {
    "worth.1": "Slide a digit's cup of beads down its track to the notch where its beads are as big as the digit's place.",
    "apart.2": "With a part already out, pull the cup of a further digit down.",
  },
  start: (g) => ({ n: read(g.n), at: {} }),
  size: () => ({ w: W, h: H }),
  draw,
  drops,
  outlets: (s): Outlet[] => [...(s.n ?? "")].flatMap((d, k) => (k in s.at ? [{ piece: `part${k}`, type: "number", value: part(d, s.at[k]) }] : [])),
  inlets,
  card: (s) => s.n ?? "?",
  samples: [{ n: "37" }, { n: "10" }, { n: "99" }, { n: "407" }, { n: "3052" }, { n: "90407" }, { n: "99999" }, { n: "10000" }, {}],
};
