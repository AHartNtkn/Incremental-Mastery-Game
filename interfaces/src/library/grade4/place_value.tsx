// "What digits are worth": a whole number's digits, each with a pull tab hanging under it on its own track. The tab is
// pulled down a notch at a time. At the first notch it opens into as many beads as the digit says; at each further notch
// every bead becomes ten times bigger (bead, ten-stick, hundred-square, thousand-cube, bar of ten cubes) and the part
// written under them gains a 0. A problem may ring digits (`mark`); the rings change nothing that can be done.
import { translate, type Svgx } from "dragology";
import { C, DIGIT, digit, number, place, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

type S = {
  n?: string;
  /** The number was carried in, not given: until a cup is pulled, another may be carried in its stead. */
  carried?: boolean;
  /** The digits a problem rings, by their place in the writing. */
  mark?: number[];
  /** The notch each digit's tab stands at, by the digit's place in the writing; none while it hangs under its digit. */
  at: Record<number, number>;
};

const NUMBER = /^(0|[1-9]\d{0,4})$/;
const read = (v: unknown) => (v !== undefined && NUMBER.test(String(v)) ? String(v) : undefined);

const marks = (v: unknown, n: string | undefined) => {
  const at = String(v ?? "").split(",").filter((x) => /^\d$/.test(x)).map(Number).filter((k) => k < (n?.length ?? 0));
  return at.length ? at : undefined;
};

/** The part a cup at notch `m` has written: its digit, then a 0 for each notch passed. A 0 stays 0. */
const part = (d: string, m: number) => (d === "0" ? "0" : d + "0".repeat(m));

// ---- where things are ----------------------------------------------------------------------------------------------
const W = 776, H = 404, COL = 148, NOTCHES = 5;
/** A tray within its column, the top of the tabs, and the way from one notch to the next. */
const TRAY = { x: 11, w: 126, h: 124 }, TAB = { y: 70, w: 46, h: 36 }, STEP = 45;
const DIGIT_Y = 8;

const columns = (count: number) => (k: number) => (W - count * COL) / 2 + k * COL;
const middle = TRAY.x + TRAY.w / 2;
const top = (m: number | undefined) => (m === undefined ? TAB.y : TAB.y + STEP * m + 22);
/** Where on its track a notch is marked: the middle of the grip of a tray standing there. */
const notch = (m: number) => top(m) + 12;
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
const spot = (j: number) => ({ x: 15 + (j % 5) * 24, y: j < 5 ? 34 : 72 });

/** A digit's tab: shut while it hangs under its digit, the same for every digit; pulled to notch `m`, it opens into
 *  the digit's beads, as big as they are there, over the part they make. Shut and open are one body, so that it
 *  stretches from one into the other as it is pulled. */
function pull(k: number, d: string, m: number | undefined, ui: Ui): Svgx {
  const open = m !== undefined;
  const x = open ? 0 : (TRAY.w - TAB.w) / 2, w = open ? TRAY.w : TAB.w, h = open ? TRAY.h : TAB.h;
  const value = open ? part(d, m) : "";
  const size = { w: 23, h: 28 }, wide = value.length * size.w;
  return (
    <g>
      <rect transform={translate(x + 2, 3)} width={w} height={h} rx={11} fill={C.ink} opacity={0.12} />
      <rect transform={translate(x, 0)} width={w} height={h} rx={11} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={open ? 1.5 : 2} />
      <rect transform={translate(x + 3, 3)} width={w - 6} height={h - 6} rx={8} fill={open ? WOOD.floor : WOOD.face} />
      <path transform={translate(TRAY.w / 2, 8)} d="M-9 0h18M-9 5h18" stroke={WOOD.edge} strokeWidth={2} strokeLinecap="round" fill="none" />
      {open ? null : (
        <path id={`arrow${k}`} transform={translate(TRAY.w / 2, 21)} d="M-7 0l7 7l7 -7" stroke={WOOD.edge} strokeWidth={2.5} strokeLinecap="round" strokeLinejoin="round" fill="none" />)}
      {open ? Array.from({ length: Number(d) }, (_, j) => (
        <g id={`bead${k}-${j}`} pointerEvents="none" transform={translate(spot(j).x, spot(j).y)}>
          <g id={`as${k}-${j}-${m}`}>{token(m)}</g>
        </g>)) : null}
      {open ? (
        <g {...ui.piece(`part${k}`)} transform={translate((TRAY.w - wide) / 2, 93)}>
          <rect transform={translate(-4, -3)} width={wide + 8} height={size.h + 6} rx={9} fill={C.warmFill} stroke={C.warm} strokeWidth={1.5} opacity={ui.can(`part${k}`) ? 1 : 0} />
          <g id={`written${k}-${value}`}>{number(value, size)}</g>
        </g>) : null}
    </g>);
}

/** The cord a tab runs on: from its digit to the last of five notches, all alike. */
function track(x: number, k: number): Svgx {
  const from = DIGIT_Y + DIGIT.h, to = notch(NOTCHES - 1);
  return (
    <g id={`track${k}`} transform={translate(x + middle, 0)}>
      <rect transform={translate(-2, from)} width={4} height={to - from} rx={2} fill={C.line} />
      {Array.from({ length: NOTCHES }, (_, m) => <circle transform={translate(0, notch(m))} r={5.5} fill={C.paper} stroke={C.muted} strokeWidth={1.5} />)}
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
      {(s.mark ?? []).map((k) => <rect id={`ring${k}`} transform={translate(x(k) + middle - 23, DIGIT_Y - 2)} width={46} height={DIGIT.h + 4} rx={13} fill="none" stroke={C.accent} strokeWidth={3.5} />)}
      {digits.map((d, k) => {
        const m = s.at[k];
        return <g {...ui.piece(`cup${k}`)} transform={translate(x(k) + TRAY.x, top(m))}>{pull(k, d, m, ui)}</g>;
      })}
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
    "worth.1": "Pull a digit's tab down its cord to the notch where its beads are as big as the digit's place.",
    "apart.2": "With a part already out, pull the tab of a further digit down.",
  },
  start: (g) => {
    const n = read(g.n), mark = marks(g.mark, n);
    return { n, at: {}, ...(mark ? { mark } : {}) };
  },
  size: () => ({ w: W, h: H }),
  draw,
  drops,
  outlets: (s): Outlet[] => [...(s.n ?? "")].flatMap((d, k) => (k in s.at ? [{ piece: `part${k}`, type: "number", value: part(d, s.at[k]) }] : [])),
  inlets,
  card: (s) => s.n ?? "?",
  samples: [{ n: "37" }, { n: "10" }, { n: "99" }, { n: "407" }, { n: "3052" }, { n: "90407" }, { n: "99999" }, { n: "10000" }, { n: "7377", mark: "0,2" }, {}],
};
