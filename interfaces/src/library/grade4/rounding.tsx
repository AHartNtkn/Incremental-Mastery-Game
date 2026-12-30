// "Round": a counter that has lost its carrying gears. A peg marked 1 dropped on a wheel rolls it one notch; a wheel
// that rolls from 9 to 0 throws the peg out into the cup above it, and carrying it on is left to the player. A squeegee
// pulled from the right spins every wheel it passes to 0. Which digit to look at, and whether to go up, is read off the
// wheels and decided by the player.
import { translate, type Svgx } from "dragology";
import { C, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

type S = {
  /** The number put in, and the unit asked for ("100"). */
  x?: string;
  to?: string;
  /** The problem asks in its own way: no plate at all. */
  bare?: boolean;
  /** It was carried in, not given: until work starts, another may be carried in its stead. */
  carriedX?: boolean;
  carriedTo?: boolean;
  /** How many notches each wheel stands at, from the ones up; the last is the spare. The digit is the last figure. */
  r: number[];
  /** The thrown-out pegs in each wheel's cup. */
  cups: string[][];
  /** How many pegs have left the box. */
  pegs: number;
  /** How many wheels the squeegee stands left of, counted from the right. */
  at: number;
};

const NUMBER = /^\d+$/, UNIT = /^10+$/;
const whole = (v: unknown) => (v !== undefined && NUMBER.test(String(v)) ? String(v).replace(/^0+(?=\d)/, "") : undefined);
const unit = (v: unknown) => (v !== undefined && UNIT.test(String(v)) ? String(v) : undefined);

/** The wheels for a number: one to a digit, and a blank one in front. Without a number, those of the largest. */
function wheels(x?: string): Pick<S, "r" | "cups"> {
  const r = x === undefined ? [0, 0, 0, 0, 0, 0] : [...[...x].reverse().map(Number), 0];
  return { r, cups: r.map(() => []) };
}

const digitOf = (r: number) => r % 10;
/** The cells a wheel is drawn with run this far; a wheel turned further is set back whole turns. */
const TURNS = 30;
const wrap = (r: number) => (r >= TURNS ? r - 20 : r);
const spare = (s: S, k: number) => k === s.r.length - 1;

/** The number the windows show. */
function total(s: S): string {
  return [...s.r].reverse().map(digitOf).join("").replace(/^0+(?=\d)/, "");
}
const untouched = (s: S) => !s.pegs && !s.at;

// ---- where things are ----------------------------------------------------------------------------------------------
const H = 376, LEFT = 82, RIGHT = 30, MIN_W = 440, MAX_W = 776;
const CUP_Y = 72, WHEEL_Y = 140, WHEEL_H = 152, CELL = 64, RAIL_Y = 330, PEG = 23;
const BOX = { w: 112, h: 64 };

function frame(s: S) {
  const n = s.r.length;
  const pitch = Math.min(96, Math.floor((MAX_W - LEFT - RIGHT) / n));
  const w = Math.max(MIN_W, LEFT + n * pitch + RIGHT);
  const x0 = LEFT + (w - LEFT - RIGHT - n * pitch) / 2;
  const wide = Math.min(74, pitch - 16);
  /** The middle of the wheel of place k. */
  const mid = (k: number) => x0 + (n - 1 - k) * pitch + pitch / 2;
  /** Where the squeegee stands when it is left of j wheels. */
  const edge = (j: number) => x0 + (n - j) * pitch;
  return { n, pitch, w, x0, wide, mid, edge };
}
type Frame = ReturnType<typeof frame>;
const column = (f: Frame, k: number): Rect => ({ x: f.mid(k) - f.pitch / 2, y: CUP_Y - 6, w: f.pitch, h: WHEEL_Y + WHEEL_H - CUP_Y + 12 });
const boxRect = (f: Frame): Rect => ({ x: f.w - BOX.w, y: 0, w: BOX.w, h: BOX.h });
const boxPeg = (f: Frame) => ({ x: f.w - BOX.w / 2, y: 29 });
const plateRect: Rect = { x: 0, y: 6, w: 236, h: 52 };
const windows = (f: Frame): Rect => ({ x: f.x0, y: WHEEL_Y, w: f.n * f.pitch, h: WHEEL_H });

// ---- drops ---------------------------------------------------------------------------------------------------------
/** A peg dropped on the wheel of place k: one notch on, and from 9 the peg is thrown into that wheel's cup. */
function roll(s: S, k: number, peg: string, cups: string[][]): Pick<S, "r" | "cups"> {
  const thrown = digitOf(s.r[k]) === 9;
  return {
    r: s.r.map((r, i) => (i === k ? wrap(r + 1) : r)),
    cups: thrown ? cups.map((c, i) => (i === k ? [...c, peg] : c)) : cups,
  };
}

function drops(s: S): Drop<S>[] {
  if (s.x === undefined) return [];
  const f = frame(s), out: Drop<S>[] = [];
  const peg = `peg${s.pegs}`;
  for (let k = 0; k < f.n; k++) out.push({ piece: peg, step: { skill: "up.2" }, zone: column(f, k), to: { ...s, ...roll(s, k, peg, s.cups), pegs: s.pegs + 1 } });
  s.cups.forEach((cup) => cup.forEach((p) => {
    const rest = s.cups.map((c) => c.filter((q) => q !== p));
    for (let k = 0; k < f.n; k++) out.push({ piece: p, step: { skill: "group40.1" }, zone: column(f, k), to: { ...s, ...roll(s, k, p, rest) } });
    out.push({ piece: p, step: "move", zone: boxRect(f), to: { ...s, cups: rest } });
  }));
  for (let j = 0; j <= f.n; j++) {
    if (j === s.at) continue;
    // pulled leftwards it spins what it passes on to 0; pushed back it restores nothing
    const r = s.r.map((r, k) => (k >= s.at && k < j ? wrap(r + ((10 - digitOf(r)) % 10)) : r));
    out.push({ piece: "squeegee", step: j > s.at ? { skill: "round.1" } : "move", to: { ...s, at: j, r } });
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const STEEL = { face: "#334155", edge: "#1e293b", light: "#64748b", shine: "#94a3b8" };
const BRASS = { face: "#fbbf24", edge: "#92400e", light: "#fde68a" };
const DRUM = "#fffbeb";
const RUBBER = { face: "#0d9488", edge: "#115e59", light: "#5eead4" };

/** A peg marked 1, seen from its head, centred on (0, 0). */
function pegShape(): Svgx {
  return (
    <g>
      <circle transform={translate(1.5, 3.5)} r={PEG} fill={C.ink} opacity={0.2} />
      <circle r={PEG} fill={BRASS.face} stroke={BRASS.edge} strokeWidth={2} />
      <circle r={PEG - 6} fill={BRASS.light} stroke={BRASS.edge} strokeOpacity={0.35} strokeWidth={1} />
      <text transform={translate(0, 10)} textAnchor="middle" fontSize={28} fontWeight={800} fill={C.ink}>1</text>
    </g>);
}

function cup(f: Frame, k: number): Svgx {
  const w = f.wide / 2;
  return (
    <g id={`cup${k}`} transform={translate(f.mid(k), CUP_Y)}>
      <path d={`M${-w} 22 H${w} L${w - 8} 54 Q${w - 9} 59 ${w - 15} 59 H${15 - w} Q${9 - w} 59 ${8 - w} 54 Z`} fill="#94a3b8" stroke={STEEL.light} strokeWidth={2} strokeLinejoin="round" />
    </g>);
}
/** The near side of a cup, drawn over the pegs that lie in it. */
function cupFront(f: Frame, k: number): Svgx {
  const w = f.wide / 2;
  return (
    <g id={`lip${k}`} transform={translate(f.mid(k), CUP_Y)} pointerEvents="none">
      <path d={`M${3 - w} 35 Q0 45 ${w - 3} 35 L${w - 8} 54 Q${w - 9} 59 ${w - 15} 59 H${15 - w} Q${9 - w} 59 ${8 - w} 54 Z`} fill="#e2e8f0" stroke={STEEL.light} strokeWidth={2} strokeLinejoin="round" />
    </g>);
}

/** A wheel: its drum of digits behind a window, the neighbours of the one that reads partly in sight. */
function wheel(s: S, f: Frame, k: number): Svgx {
  const w = f.wide, mid = WHEEL_H / 2;
  const cells = Array.from({ length: TURNS + 12 }, (_, i) => i - 1);
  return (
    <g id={`wheel${k}`} transform={translate(f.mid(k) - w / 2, WHEEL_Y)}>
      <rect transform={translate(-4, -5)} width={w + 8} height={WHEEL_H + 10} rx={13} fill={STEEL.face} stroke={STEEL.edge} strokeWidth={1.5} />
      <rect transform={translate(2, 2)} width={w - 4} height={WHEEL_H - 4} rx={8} fill={DRUM} />
      <g clipPath="url(#drum)">
        <g transform={translate(0, mid - s.r[k] * CELL)}>
          {cells.map((p) => (
            <g transform={translate(w / 2, p * CELL)}>
              <path d={`M${-w / 2 + 14} ${CELL / 2}H${w / 2 - 14}`} stroke="#d6d3d1" strokeWidth={1.5} />
              <text transform={translate(0, 19)} textAnchor="middle" fontSize={54} fontWeight={800} fill={C.ink}>
                {spare(s, k) && p <= 0 ? "" : String(((p % 10) + 10) % 10)}
              </text>
            </g>))}
        </g>
      </g>
      <rect transform={translate(2, 2)} width={w - 4} height={WHEEL_H - 4} rx={8} fill="url(#curve)" />
    </g>);
}

/** The squeegee: a rubber blade standing across the wheels, on a grip that runs along the rail. */
function squeegee(back: boolean): Svgx {
  const top = WHEEL_Y - 9;
  return (
    <g>
      <rect transform={translate(-9, top)} width={18} height={RAIL_Y - top} fill={C.paper} opacity={0} />
      <rect transform={translate(-4, top)} width={8} height={RAIL_Y - top} rx={4} fill={RUBBER.face} stroke={RUBBER.edge} strokeWidth={1.5} />
      <g transform={translate(0, RAIL_Y)}>
        <rect transform={translate(-23, -15)} width={50} height={50} rx={14} fill={C.ink} opacity={0.18} />
        <rect transform={translate(-25, -19)} width={50} height={50} rx={14} fill={RUBBER.face} stroke={RUBBER.edge} strokeWidth={2} />
        <text transform={translate(0, 16)} textAnchor="middle" fontSize={30} fontWeight={800} fill={C.paper}>0</text>
        <path d="M-13 -2L-19 6L-13 14" fill="none" stroke={RUBBER.light} strokeWidth={2.5} strokeLinecap="round" strokeLinejoin="round" />
        <path d="M13 -2L19 6L13 14" fill="none" stroke={RUBBER.light} strokeWidth={2.5} strokeLinecap="round" strokeLinejoin="round" opacity={back ? 1 : 0} />
      </g>
    </g>);
}

function plate(s: S): Svgx {
  if (s.bare) return <g id="plate" />;
  const { x, y, w, h } = plateRect;
  return (
    <g id="plate" transform={translate(x, y)}>
      <rect width={w} height={h} rx={10} fill={BRASS.light} stroke={BRASS.edge} strokeWidth={2} />
      <circle transform={translate(11, h / 2)} r={3} fill={BRASS.edge} />
      <circle transform={translate(w - 11, h / 2)} r={3} fill={BRASS.edge} />
      <text transform={translate(22, h / 2 + 8)} fontSize={23} fontWeight={600} fill={C.ink}>nearest</text>
      {s.to === undefined
        ? slot({ x: 112, y: 7, w: 106, h: h - 14 })
        : <text transform={translate(165, h / 2 + 11)} textAnchor="middle" fontSize={s.to.length > 5 ? 23 : 31} fontWeight={800} fill={C.ink}>{s.to}</text>}
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  const f = frame(s), box = boxRect(f), at = boxPeg(f), mid = WHEEL_Y + WHEEL_H / 2;
  return (
    <g>
      <defs>
        <clipPath id="drum"><rect x={2} y={2} width={f.wide - 4} height={WHEEL_H - 4} rx={8} /></clipPath>
        <linearGradient id="curve" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#475569" stopOpacity={0.92} />
          <stop offset="0.26" stopColor="#cbd5e1" stopOpacity={0.66} />
          <stop offset="0.3" stopColor="#ffffff" stopOpacity={0} />
          <stop offset="0.7" stopColor="#ffffff" stopOpacity={0} />
          <stop offset="0.74" stopColor="#cbd5e1" stopOpacity={0.66} />
          <stop offset="1" stopColor="#475569" stopOpacity={0.92} />
        </linearGradient>
      </defs>
      {plate(s)}
      <g id="box" transform={translate(box.x, box.y)}>
        <rect width={box.w} height={box.h} rx={14} fill="#a16207" stroke="#713f12" strokeWidth={2} />
        <rect transform={translate(5, 5)} width={box.w - 10} height={box.h - 10} rx={10} fill="#713f12" />
        {[[22, 40], [27, 20], [88, 22], [91, 42]].map(([x, y]) => (
          <g transform={translate(x, y)}><circle r={12} fill="#d97706" stroke={BRASS.edge} strokeWidth={1.5} /><circle r={5} fill="#b45309" /></g>))}
      </g>
      {s.x === undefined ? null : <rect id="axle" transform={translate(f.x0 - 26, mid - 6)} width={f.n * f.pitch + 26} height={12} rx={4} fill={STEEL.shine} stroke={STEEL.light} strokeWidth={1.5} />}
      {s.r.map((_, k) => cup(f, k))}
      {s.x === undefined ? null : s.r.map((_, k) => wheel(s, f, k))}
      {s.x === undefined ? <g id="inlet">{slot(windows(f))}</g> : null}
      <g id="rail" transform={translate(f.x0 - 8, RAIL_Y + 2)}>
        <rect width={f.n * f.pitch + 16} height={8} rx={4} fill={STEEL.shine} stroke={STEEL.light} strokeWidth={1.5} />
      </g>
      <g {...ui.piece("out")} transform={translate(f.x0 - 48, mid)}>
        {ui.can("out") ? (
          <g>
            <circle transform={translate(2, 4)} r={26} fill={C.ink} opacity={0.18} />
            <circle r={26} fill={C.warmFill} stroke={C.warm} strokeWidth={2.5} />
            <circle r={21} fill="none" stroke={C.warm} strokeWidth={6} strokeDasharray="3 5.25" />
            <circle r={11} fill={C.warm} />
          </g>) : null}
      </g>
      {s.x === undefined ? null : <g {...ui.piece("squeegee")} transform={translate(f.edge(s.at), 0)}>{squeegee(s.at > 0)}</g>}
      {s.cups.flatMap((c, k) => c.map((p, i) => {
        const shown = Math.min(c.length, 3), j = Math.min(i, 2);
        return <g {...ui.piece(p)} transform={translate(f.mid(k) + (j - (shown - 1) / 2) * 11, CUP_Y + 24 - j * 4)}>{pegShape()}</g>;
      }))}
      {s.r.map((_, k) => cupFront(f, k))}
      {s.x === undefined ? null : <g {...ui.piece(`peg${s.pegs}`)} transform={translate(at.x, at.y)}>{pegShape()}</g>}
    </g>);
}

function inlets(s: S): Inlet<S>[] {
  const f = frame(s), out: Inlet<S>[] = [];
  if (s.x === undefined || (s.carriedX && untouched(s))) {
    out.push({
      type: "number", zone: windows(f),
      put: (v) => { const x = whole(v); return x === undefined ? s : { ...s, x, carriedX: true, ...wheels(x) }; },
    });
  }
  if (!s.bare && (s.to === undefined || (s.carriedTo && untouched(s)))) {
    out.push({
      type: "number", zone: plateRect,
      put: (v) => { const to = unit(v); return to === undefined ? s : { ...s, to, carriedTo: true }; },
    });
  }
  return out;
}

export const rounding: Kind<S> = {
  kind: "rounding",
  name: "Round",
  skills: {
    "up.2": "Drop a peg marked 1 from the box on the wheel of the place asked for.",
    "round.1": "Pull the squeegee left over the wheels after the place asked for, spinning them to 0.",
  },
  start(g) {
    const x = whole(g.x);
    return { x, to: unit(g.to), ...(g.to === "" ? { bare: true } : {}), ...wheels(x), pegs: 0, at: 0 };
  },
  size: (s) => ({ w: frame(s).w, h: H }),
  draw,
  drops,
  outlets: (s): Outlet[] => (s.x === undefined ? [] : [{ piece: "out", type: "number", value: total(s) }]),
  inlets,
  card: (s) => `${s.x ?? "?"}${s.bare ? "" : ` to ${s.to ?? "?"}`}`.slice(0, 22),
  samples: [
    { x: "47", to: "10" }, { x: "43", to: "10" }, { x: "99950", to: "100" }, { x: "99995", to: "10" }, { x: "9950", to: "100" },
    { x: "10", to: "10" }, { x: "99999", to: "10000" }, { x: "4999", to: "1000" }, { x: "50000", to: "10000" },
    { x: "805", to: "" }, { x: "62" }, { to: "100" },
  ],
};
