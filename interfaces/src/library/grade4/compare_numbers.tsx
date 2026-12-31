// Compare: two numbers ride on two rails, and a key put through one column shoves each whole rail as far as the digit
// it meets there is big (an empty place shoves nothing). The sign is read from the two shoves alone. Sliding the lower
// strip along its rail lines the places up; choosing the column is choosing which digits decide.
import { translate, type Svgx } from "dragology";
import { C, DIGIT, digit, places, wanted } from "../look";
import type { Drop, Kind } from "../table";

export type State = {
  /** The two written numbers, as given or carried in. */
  a?: string;
  b?: string;
  /** The column of the lower strip's first digit, or null while it lies in the tray. */
  at: number | null;
  /** The column the key is in, or null while it rests in its holder. */
  key: number | null;
};

const PITCH = 48, LEFT = 30, H = 392;
/** Where the two rails rest, how tall they are, and how far one unit of a digit shoves them. */
const UPPER = 132, LOWER = 196, RAIL = 56, SHOVE = 8;
const TRAY = 334, HANDLE = 352, HOLSTER = 28;
/** The two gauges: their floor and the height of one unit. */
const FLOOR = 248, UNIT = 12;
const A = { fill: "#e0e7ff", line: "#4f46e5" }, B = { fill: "#ffedd5", line: "#ea580c" };
const GOLD = { fill: "#fbbf24", line: "#92400e" };

const long = (n?: string) => (n === undefined ? 3 : places(n).length);
/** The columns: enough for the lower strip to lie anywhere against the upper number, wherever that leaves a gap. */
function board(s: State) {
  const la = long(s.a), lb = long(s.b), raw = la + 2 * lb - 2, cols = Math.max(raw, 3);
  const first = lb - 1 + Math.floor((cols - raw) / 2);
  const right = LEFT + cols * PITCH;
  // the tray holds the strip between two columns, so that lifting it straight up settles nothing
  let tray = LEFT + ((cols - lb) * PITCH) / 2;
  if ((cols - lb) % 2 === 0) tray += PITCH / 2;
  return { la, lb, cols, first, right, tray, w: right + 112 };
}
const column = (c: number) => LEFT + c * PITCH;
/** The digit a number that starts in column `from` has in column `c`; an empty place is nothing. */
const meets = (n: string, from: number, c: number) => Number(places(n)[c - from]?.d ?? 0);
/** What each rail is shoved by, while the key is in. */
function shoves(s: State): [number, number] | null {
  if (s.key === null || s.a === undefined || s.b === undefined || s.at === null) return null;
  return [meets(s.a, board(s).first, s.key), meets(s.b, s.at, s.key)];
}
const sign = ([x, y]: [number, number]) => (x < y ? "<" : x > y ? ">" : "=");

/** A written number on the columns: its squares a pitch apart, its point in the gap between two of them. */
function onColumns(n: string): Svgx {
  const whole = n.split(".")[0].length;
  return (
    <g>
      {places(n).map(({ d }, k) => <g transform={translate(k * PITCH + (PITCH - DIGIT.w) / 2, 0)}>{digit(d)}</g>)}
      {n.includes(".") ? <circle transform={translate(whole * PITCH, DIGIT.h - 6)} r={3.5} fill={C.ink} /> : null}
    </g>);
}

/** The mark of a rail: round for the upper, square for the lower. */
const mark = (upper: boolean, r = 7): Svgx => (upper
  ? <circle r={r} fill={A.line} />
  : <rect transform={translate(-r, -r)} width={2 * r} height={2 * r} rx={2} fill={B.line} />);

function rail(s: State, upper: boolean): Svgx {
  const { cols, right } = board(s), c = upper ? A : B;
  return (
    <g>
      <rect transform={translate(3, 0)} width={right + 1} height={RAIL} rx={12} fill={c.fill} stroke={c.line} strokeWidth={2} />
      <g transform={translate(17, RAIL / 2)}>{mark(upper)}</g>
      {Array.from({ length: cols }, (_, i) => (
        <rect transform={translate(column(i) + (PITCH - DIGIT.w) / 2, 6)} width={DIGIT.w} height={DIGIT.h} rx={7} fill="#ffffff" fillOpacity={0.55} stroke={c.line} strokeOpacity={0.25} />))}
    </g>);
}

function gauge(upper: boolean, n: number | null): Svgx {
  const c = upper ? A : B, id = upper ? "a" : "b";
  return (
    <g>
      <rect transform={translate(0, FLOOR - 9 * UNIT - 14)} width={32} height={9 * UNIT + 14} rx={7} fill={C.paper} stroke={c.line} strokeWidth={1.5} />
      {Array.from({ length: 9 }, (_, i) => <rect transform={translate(3, FLOOR - 6 - (i + 1) * UNIT + 1)} width={26} height={UNIT - 2} rx={2.5} fill={c.fill} />)}
      {Array.from({ length: n ?? 0 }, (_, i) => <rect id={`block-${id}-${i}`} transform={translate(3, FLOOR - 6 - (i + 1) * UNIT + 1)} width={26} height={UNIT - 2} rx={2.5} fill={c.line} />)}
      <g transform={translate(16, FLOOR + 14)}>{mark(upper)}</g>
    </g>);
}

const SIGNS: Record<string, string> = { "<": "M 8 -11 L -9 0 L 8 11", ">": "M -8 -11 L 9 0 L -8 11", "=": "M -10 -5.5 L 10 -5.5 M -10 5.5 L 10 5.5" };

const KNOB = 20;
/** The round seat the key's disc drops into: one under every column, and one in its holder. */
const seat: Svgx = <circle r={KNOB + 2} fill={C.paper} stroke={C.muted} strokeWidth={1.5} strokeDasharray="4 4" />;

/** The key's disc. In a column it carries that column's sign; in its holder, its grip; locked, it is grey. */
function knob(shown: string | null, locked: boolean): Svgx {
  return (
    <g>
      <circle r={KNOB} fill={locked ? C.line : shown ? C.warmFill : GOLD.fill} stroke={locked ? C.muted : GOLD.line} strokeWidth={shown ? 3.5 : 2.5} />
      {/* both are always drawn, and without ids of their own, so that a press on either takes hold of the disc */}
      <rect transform={translate(-5, -14)} width={10} height={28} rx={5} fill={locked ? C.slot : "#fde68a"} stroke={locked ? C.muted : GOLD.line} strokeWidth={2} opacity={shown ? 0 : 1} />
      <path d={SIGNS[shown ?? "="]} fill="none" stroke={C.ink} strokeWidth={4.5} strokeLinecap="round" strokeLinejoin="round" opacity={shown ? 1 : 0} />
    </g>);
}

/** The key's holder: a lamp for each rail, lit while that rail holds its number. */
function holder(upper: boolean, lower: boolean): Svgx {
  return (
    <g>
      <rect transform={translate(-58, -26)} width={116} height={50} rx={16} fill={C.slot} stroke={C.muted} strokeWidth={1.5} />
      {seat}
      {[upper, lower].map((lit, i) => (
        <g transform={translate(i ? 40 : -40, 0)}>
          {lit ? mark(i === 0) : i === 0
            ? <circle r={6} fill={C.paper} stroke={A.line} strokeWidth={2} />
            : <rect transform={translate(-6, -6)} width={12} height={12} rx={2} fill={C.paper} stroke={B.line} strokeWidth={2} />}
        </g>))}
    </g>);
}

/** The lower strip: with a ridged grip at each end while it can slide, and flat on its rail while it is pinned. */
function strip(n: string, lb: number, free: boolean): Svgx {
  const w = lb * PITCH;
  return (
    <g>
      <rect transform={translate(-4, -3)} width={w + 8} height={DIGIT.h + 6} rx={9} fill="#fdba74" fillOpacity={free ? 1 : 0} stroke={B.line} strokeWidth={1.5} strokeOpacity={free ? 1 : 0} />
      {[-1, 3, w - 3, w + 1].map((x) => <path d={`M ${x} 11 L ${x} 33`} fill="none" stroke={B.line} strokeWidth={2} strokeLinecap="round" strokeOpacity={free ? 1 : 0} />)}
      {onColumns(n)}
    </g>);
}

export const compareNumbers: Kind<State> = {
  kind: "compare-numbers",
  name: "Compare",
  skills: {
    "compare.1": "Slide the lower number from the tray, or along its rail, to where it is to stand.",
    "climb.2": "Carry the key from its holder to the column to start at.",
    "decide.4": "Move the key from the column it is in to another one.",
  },

  start: (g) => ({
    ...(g.a === undefined ? {} : { a: String(g.a) }),
    ...(g.b === undefined ? {} : { b: String(g.b) }),
    at: null, key: null,
  }),

  size: (s) => ({ w: board(s).w, h: H }),

  draw(s, ui) {
    const { la, lb, cols, first, right, tray } = board(s);
    const push = shoves(s), up = push?.[0] ?? 0, down = push?.[1] ?? 0;
    const ya = UPPER - up * SHOVE, yb = LOWER + down * SHOVE;
    const free = ui.can("b"), locked = s.key === null && !ui.can("key");
    const home = column(cols / 2), keyX = s.key === null ? home : column(s.key) + PITCH / 2;
    const gx = right + 16;
    return (
      <g>
        <rect id="case" transform={translate(0, 0)} width={right + 112} height={H} rx={18} fill={C.table} stroke={C.line} strokeWidth={1.5} />
        <rect id="rest-a" transform={translate(3, UPPER)} width={right + 1} height={RAIL} rx={12} fill="none" stroke={A.line} strokeOpacity={0.45} strokeDasharray="5 5" />
        <rect id="rest-b" transform={translate(3, LOWER)} width={right + 1} height={RAIL} rx={12} fill="none" stroke={B.line} strokeOpacity={0.45} strokeDasharray="5 5" />
        {s.key === null ? null : (
          <g id="shaft" transform={translate(keyX, 0)}>
            <rect transform={translate(-6, ya - 7)} width={12} height={HANDLE - ya + 7} rx={6} fill={GOLD.fill} stroke={GOLD.line} strokeWidth={1.5} />
          </g>)}
        <g id="holster" transform={translate(home, HOLSTER)}>{holder(s.a !== undefined, s.b !== undefined && s.at !== null)}</g>

        <g id="rail-a" transform={translate(0, ya)}>{rail(s, true)}</g>
        <g id="rail-b" transform={translate(0, yb)}>{rail(s, false)}</g>
        {s.a === undefined
          ? <g id="a-empty">{wanted({ x: column(first), y: UPPER + 4, w: la * PITCH, h: RAIL - 8 })}</g>
          : <g id="a" transform={translate(column(first), ya + 6)}>{onColumns(s.a)}</g>}

        {/* once both numbers are on, the tray gives way to a seat for the key under every column, all alike */}
        {locked ? (
          <g id="tray" transform={translate(3, TRAY - 2)}>
            <rect width={right + 1} height={56} rx={12} fill={C.slot} stroke={C.line} strokeWidth={1.5} />
          </g>) : null}
        {locked ? null : Array.from({ length: cols }, (_, i) => <g id={`seat-${i}`} transform={translate(column(i) + PITCH / 2, HANDLE)}>{seat}</g>)}
        {s.b === undefined
          ? <g id="b-empty">{wanted({ x: tray, y: TRAY + 2, w: lb * PITCH, h: RAIL - 8 })}</g>
          : (
            <g {...ui.piece("b")} transform={s.at === null ? translate(tray, TRAY + 4) : translate(column(s.at), yb + 6)}>
              {strip(s.b, lb, free)}
            </g>)}

        {/* the two places the key has reached through */}
        {s.key === null ? null : (
          <g id="ring-a" transform={translate(keyX, ya + 6)}>
            <rect transform={translate(-DIGIT.w / 2 - 2, -2)} width={DIGIT.w + 4} height={DIGIT.h + 4} rx={9} fill="none" stroke={GOLD.line} strokeWidth={3} />
          </g>)}
        {s.key === null ? null : (
          <g id="ring-b" transform={translate(keyX, yb + 6)}>
            <rect transform={translate(-DIGIT.w / 2 - 2, -2)} width={DIGIT.w + 4} height={DIGIT.h + 4} rx={9} fill="none" stroke={GOLD.line} strokeWidth={3} />
          </g>)}

        <g {...ui.piece("key")} transform={s.key === null ? translate(home, HOLSTER) : translate(keyX, HANDLE)}>{knob(push ? sign(push) : null, locked)}</g>
        {locked ? <path id="latch" d={`M ${home - 27} ${HOLSTER} L ${home + 27} ${HOLSTER}`} fill="none" stroke={C.muted} strokeWidth={7} strokeLinecap="round" /> : null}

        <g id="gauge-a" transform={translate(gx, 0)}>{gauge(true, push ? up : null)}</g>
        <g id="gauge-b" transform={translate(gx + 48, 0)}>{gauge(false, push ? down : null)}</g>
        {push ? <path id="level" d={`M ${gx + 16} ${FLOOR - 6 - up * UNIT} L ${gx + 64} ${FLOOR - 6 - down * UNIT}`} fill="none" stroke={C.ink} strokeWidth={3.5} strokeLinecap="round" /> : null}
        {push ? [up, down].map((n, i) => <circle id={`end-${i}`} transform={translate(gx + 16 + 48 * i, FLOOR - 6 - n * UNIT)} r={5} fill={C.ink} />) : null}
      </g>);
  },

  drops(s) {
    const { lb, cols } = board(s), out: Drop<State>[] = [];
    // While the key is through the rails it pins the strip: it comes out before the strip can slide again.
    if (s.b !== undefined && s.key === null) {
      for (let at = 0; at <= cols - lb; at++) if (at !== s.at) out.push({ piece: "b", to: { ...s, at }, step: { skill: "compare.1" } });
      if (s.at !== null) out.push({ piece: "b", to: { ...s, at: null }, step: "move" });
    }
    if (s.a === undefined || s.b === undefined || s.at === null) return out;
    for (let key = 0; key < cols; key++) {
      const step = key === s.key ? "move" : { skill: s.key === null ? "climb.2" : "decide.4" };
      out.push({ piece: "key", to: { ...s, key }, step, zone: { x: column(key), y: 58, w: PITCH, h: H - 62 } });
    }
    if (s.key !== null) out.push({ piece: "key", to: { ...s, key: null }, step: "move", zone: { x: column(cols / 2) - 58, y: 2, w: 116, h: 52 } });
    return out;
  },

  outlets(s) {
    const push = shoves(s);
    return push ? [{ piece: "key", type: "sign", value: sign(push) }] : [];
  },

  inlets(s) {
    const { cols } = board(s), span = { x: LEFT, w: cols * PITCH };
    return [
      { type: "number", zone: { ...span, y: UPPER, h: RAIL }, put: (v) => ({ ...s, a: String(v), at: null, key: null }) },
      { type: "number", zone: { ...span, y: TRAY - 2, h: RAIL }, put: (v) => ({ ...s, b: String(v), at: null, key: null }) },
    ];
  },

  card: (s) => `${s.a ?? "…"} and ${s.b ?? "…"}`,

  samples: [
    { a: "7", b: "12" }, { a: "40876", b: "40879" }, { a: "12.30", b: "12.3" }, { a: "0.45", b: "0.5" },
    { a: "5", b: "5" }, { a: "9999", b: "10000" }, { a: "77771", b: "77779" }, { a: "99.99", b: "9.9" }, { a: "3.5" }, { b: "208" },
  ],
};
