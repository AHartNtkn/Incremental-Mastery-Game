// "Divide by a longer number": the written layout, worked by a press. The divisor stands left of the number; what is
// being worked on lies under it, ending under the last digit brought down. A numbered cog set on the axle over that
// digit is a try: it stamps each digit of the divisor times the cog, the ones as a figure and the tens as a loose
// marble the player adds where it belongs. Another cog stamps afresh. What is left is laid under the stamp from the
// same cogs, as the number that brings each stamped digit up to the one above, with a "+1" bead where a ten was used.
// The next digit brought down joins what was laid.
import { translate, type Svgx } from "dragology";
import { C, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Step, Ui } from "../table";

/** A figure that can lie in a place: its digit and its id as a piece. */
type Tile = { d: number; id: string };
/** A tens figure thrown by the press: the place it stands over (0 is under the last digit brought down). */
type Marble = { at: number; v: number; id: string };
type Stamp = { digits: Record<number, Tile>; marbles: Marble[] };
/** The work under the number since the last digit came down, each by place. */
type Round = {
  work: Record<number, Tile>;
  stamp?: Stamp;
  left: Record<number, Tile>;
  beads: Record<number, string>;
};
type S = Round & {
  /** The number divided, and the divisor. */
  n?: string;
  d?: string;
  /** The number was carried in, not given: until work starts, another may be carried in its stead. */
  carriedN?: boolean;
  carriedD?: boolean;
  /** The digits brought down, by their index in the number, in the order they came. */
  pulled: number[];
  /** The cogs on the axle, by the column they stand over. */
  quot: Record<number, Tile>;
  /** The round as it was before the last digit came down, so that the digit can be put back. */
  before?: Round;
  /** The id of the cog of each number now in the rack, and of the bead there. */
  rack: string[];
  spare: string;
  next: number;
};

const asNumber = (v: unknown) => (v !== undefined && /^\d{1,4}$/.test(String(v)) ? String(v) : undefined);
const asDivisor = (v: unknown) => (v !== undefined && /^[1-9]\d{1,2}$/.test(String(v)) ? String(v) : undefined);

// ---- the values ----------------------------------------------------------------------------------------------------
const keys = (r: Record<number, unknown>) => Object.keys(r).map(Number).sort((a, b) => a - b);
const top = (r: Record<number, unknown>) => Math.max(-1, ...keys(r));
/** What a row of figures reads, an empty place among them counting nothing. */
const value = (r: Record<number, Tile>) => keys(r).reduce((a, i) => a + r[i].d * 10 ** i, 0);
/** The column the work is in: that of the last digit brought down, -1 before the first. */
const current = (s: S) => s.pulled.length - 1;
const anyLaid = (s: S) => keys(s.left).length > 0;
const remainder = (s: S) => String(value(anyLaid(s) ? s.left : s.work));
const quotient = (s: S) => keys(s.quot).map((k) => s.quot[k].d).join("").replace(/^0+(?=\d)/, "");
const without = <T,>(r: Record<number, T>, i: number) => {
  const { [i]: _, ...rest } = r;
  return rest as Record<number, T>;
};

// ---- where things are ----------------------------------------------------------------------------------------------
const COL = 54, LEFT = 24, H = 334, GRIP = 24, RACK = 112;
const Y = { quot: 26, num: 84, work: 144, marble: 186, stamp: 226, bead: 264, line: 280, left: 308 };
const TILE = { w: 40, h: 44 }, COG = 24;

function layout(s: S) {
  /** Columns left of the number: as many as the divisor has digits; columns of the number itself. */
  const before = s.d?.length ?? 3, own = s.n?.length ?? 4;
  const cx = (k: number) => LEFT + (k + before) * COL + COL / 2;
  const edge = LEFT + (before + own) * COL;
  const rackX = edge + GRIP + 12;
  return {
    before, own, cx, edge, rackX,
    /** Where the number begins, at the bracket. */
    start: LEFT + before * COL,
    w: rackX + RACK,
    /** The places the grid has room for, from the column the work is in. */
    places: Array.from({ length: current(s) + before + 1 }, (_, i) => i),
    x: (place: number) => cx(current(s) - place),
  };
}
type Layout = ReturnType<typeof layout>;

const box = (x: number, y: number, w: number, h: number): Rect => ({ x: x - w / 2, y: y - h / 2, w, h });
const socket = (l: Layout, k: number): Rect => box(l.cx(k), Y.quot, COL, 52);
const home = (l: Layout, i: number): Rect => box(l.cx(i), Y.num, COL, 48);
const workRow = (l: Layout): Rect => ({ x: LEFT, y: Y.work - 24, w: l.edge - LEFT, h: 48 });
const rackRect = (l: Layout): Rect => ({ x: l.rackX, y: 0, w: RACK, h: H });
const marbleCol = (l: Layout, j: number): Rect => ({ x: l.x(j) - COL / 2, y: Y.marble - 18, w: COL, h: Y.stamp + 24 - (Y.marble - 18) });
const beadCol = (l: Layout, j: number): Rect => ({ x: l.x(j) - COL / 2, y: Y.stamp - 24, w: COL, h: Y.line - (Y.stamp - 24) });
const leftCol = (l: Layout, j: number): Rect => box(l.x(j), Y.left, COL, 50);

// ---- drops ---------------------------------------------------------------------------------------------------------
/** The press: the divisor, digit by digit, times the cog. */
function press(s: S, q: number): { stamp: Stamp; next: number } {
  const digits: Stamp["digits"] = {}, marbles: Marble[] = [];
  let next = s.next;
  [...s.d!].reverse().forEach((c, i) => {
    const p = q * Number(c);
    digits[i] = { d: p % 10, id: `s${next++}` };
    if (p >= 10) marbles.push({ at: i, v: Math.floor(p / 10), id: `m${next++}` });
  });
  return { stamp: { digits, marbles }, next };
}

/** A marble added to the figure in a place; ten or more throws another, over the same place. */
function add(s: S, m: Marble, j: number): S {
  const stamp = s.stamp!, sum = (stamp.digits[j]?.d ?? 0) + m.v;
  const marbles = stamp.marbles.filter((x) => x.id !== m.id);
  let next = s.next;
  const digits = { ...stamp.digits, [j]: { d: sum % 10, id: stamp.digits[j]?.id ?? `s${next++}` } };
  if (sum >= 10) marbles.push({ at: j, v: Math.floor(sum / 10), id: `m${next++}` });
  return { ...s, next, stamp: { digits, marbles } };
}

const cleared = { stamp: undefined, left: {}, beads: {} };

/** A cog set on the axle over column k: whose step it is depends on what is there to divide. */
function tryStep(s: S, q: number): Step {
  const old = s.quot[current(s)];
  if (old) return old.d === q ? "move" : { skill: "judged.2" };
  const there = value(s.work), divisor = Number(s.d);
  if (there <= divisor) return { skill: "group39.1" };
  const a = String(there);
  return { skill: a.length > s.d!.length && a[0] >= s.d![0] ? "estimate.2" : "estimate.1" };
}

function drops(s: S): Drop<S>[] {
  const l = layout(s), out: Drop<S>[] = [], c = current(s);
  // a digit of the number comes down to the end of what is being worked on
  [...(s.n ?? "")].forEach((ch, i) => {
    if (s.pulled.includes(i)) return;
    const from = anyLaid(s) ? s.left : s.work;
    const work: Record<number, Tile> = { 0: { d: Number(ch), id: `x${i}` } };
    for (const j of keys(from)) work[j + 1] = from[j];
    out.push({
      piece: `x${i}`, zone: workRow(l), step: { skill: keys(s.quot).length ? "more.1" : "divide.2" },
      to: { ...s, ...cleared, work, pulled: [...s.pulled, i], before: { work: s.work, stamp: s.stamp, left: s.left, beads: s.beads } },
    });
  });
  if (c < 0) return out;
  // the last one down can be put back, until a cog is tried on it
  if (s.before && !s.quot[c]) {
    const i = s.pulled[c];
    const { before, ...rest } = s;
    out.push({ piece: `x${i}`, step: "move", zone: home(l, i), to: { ...rest, ...before, pulled: s.pulled.slice(0, -1) } });
  }
  if (s.d !== undefined) {
    s.rack.forEach((id, q) => {
      const { stamp, next } = press(s, q);
      const rack = s.rack.map((r, k) => (k === q ? `r${q}.${next}` : r));
      const old = s.quot[c];
      if (old) rack[old.d] = old.id;
      out.push({ piece: id, step: tryStep(s, q), zone: socket(l, c), to: { ...s, ...cleared, stamp, rack, next: next + 1, quot: { ...s.quot, [c]: { d: q, id } } } });
    });
  }
  const cog = s.quot[c];
  if (cog) {
    out.push({ piece: cog.id, step: "move", zone: rackRect(l), to: { ...s, ...cleared, quot: without(s.quot, c), rack: s.rack.map((r, k) => (k === cog.d ? cog.id : r)) } });
  }
  if (!s.stamp) return out;
  for (const m of s.stamp.marbles) for (const j of l.places) out.push({ piece: m.id, step: { skill: "group22.1" }, zone: marbleCol(l, j), to: add(s, m, j) });
  // what is left has no more places than what was there
  const room = l.places.filter((j) => j <= top(s.work));
  // the first figure laid says the try is kept and taken away
  const lay: Step = { skill: anyLaid(s) ? "plus:ad" : "judged.1" };
  s.rack.forEach((id, d) => {
    for (const j of room) {
      const rack = s.rack.map((r, k) => (k === d ? `r${d}.${s.next}` : r));
      const old = s.left[j];
      if (old) rack[old.d] = old.id;
      out.push({ piece: id, step: lay, zone: leftCol(l, j), to: { ...s, rack, next: s.next + 1, left: { ...s.left, [j]: { d, id } } } });
    }
  });
  for (const j of keys(s.left)) {
    const t = s.left[j], rest = without(s.left, j);
    for (const i of room) {
      if (i === j) continue;
      const rack = [...s.rack], old = rest[i];
      if (old) rack[old.d] = old.id;
      out.push({ piece: t.id, step: { skill: "plus:ad" }, zone: leftCol(l, i), to: { ...s, rack, left: { ...rest, [i]: t } } });
    }
    out.push({ piece: t.id, step: "move", zone: rackRect(l), to: { ...s, left: rest, rack: s.rack.map((r, k) => (k === t.d ? t.id : r)) } });
  }
  const bead = (beads: Round["beads"], j: number, id: string, spare: string): S => ({ ...s, spare: beads[j] ?? spare, beads: { ...beads, [j]: id } });
  for (const j of l.places) {
    out.push({ piece: s.spare, step: { skill: "take.1" }, zone: beadCol(l, j), to: { ...bead(s.beads, j, s.spare, `one.${s.next}`), next: s.next + 1 } });
  }
  for (const j of keys(s.beads)) {
    const id = s.beads[j], rest = without(s.beads, j);
    for (const i of l.places) if (i !== j) out.push({ piece: id, step: { skill: "take.1" }, zone: beadCol(l, i), to: bead(rest, i, id, s.spare) });
    out.push({ piece: id, step: "move", zone: rackRect(l), to: { ...s, spare: id, beads: rest } });
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const WOOD = { face: "#f6e7c8", edge: "#b08650", floor: "#fbf2de" };
const BRASS = { fill: "#f6cf6b", line: "#8a5a12", hub: "#fdf0c4" };
const STEEL = { fill: "#dbe3ec", line: "#64748b" };

/** A toothed wheel about (0, 0). */
const GEAR = (() => {
  const teeth = 10, out: string[] = [];
  for (let t = 0; t < teeth; t++) {
    for (const [a, r] of [[-0.3, COG - 4], [-0.17, COG], [0.17, COG], [0.3, COG - 4]]) {
      const th = ((t + a) / teeth) * 2 * Math.PI - Math.PI / 2;
      out.push(`${(r * Math.cos(th)).toFixed(2)} ${(r * Math.sin(th)).toFixed(2)}`);
    }
  }
  return `M${out.join("L")}Z`;
})();

type Look = "cog" | "given" | "laid" | "stamped";
const FACE: Record<Look, { fill: string; line: string }> = {
  cog: { fill: BRASS.hub, line: BRASS.line },
  given: { fill: "#fffbeb", line: "#a8a29e" },
  laid: { fill: "#dbeafe", line: C.accent },
  stamped: { fill: STEEL.fill, line: STEEL.line },
};
/** A figure about (0, 0), with a shadow under one that can be taken up. The same elements whatever it looks like, so
 *  that a cog laid down turns into a tile. */
function figure(d: number | string, look: Look, loose = false): Svgx {
  const cog = look === "cog", f = FACE[look];
  return (
    <g>
      <path transform={translate(1.5, 3)} d={GEAR} fill={C.ink} opacity={loose && cog ? 0.22 : 0} />
      <rect transform={translate(-TILE.w / 2 + 1.5, -TILE.h / 2 + 3)} width={TILE.w} height={TILE.h} rx={7} fill={C.ink} opacity={loose && !cog ? 0.2 : 0} />
      <path d={GEAR} fill={BRASS.fill} stroke={BRASS.line} strokeWidth={1.6} strokeLinejoin="round" opacity={cog ? 1 : 0} />
      <rect transform={cog ? translate(-15, -15) : translate(-TILE.w / 2, -TILE.h / 2)} width={cog ? 30 : TILE.w} height={cog ? 30 : TILE.h}
        rx={cog ? 15 : 7} fill={f.fill} stroke={f.line} strokeWidth={1.6} />
      <text transform={translate(0, 8.5)} textAnchor="middle" fontSize={24} fontWeight={700} fill={C.ink}>{String(d)}</text>
    </g>);
}

function marble(v: number): Svgx {
  return (
    <g>
      <circle transform={translate(1, 2)} r={14} fill={C.ink} opacity={0.2} />
      <circle r={14} fill="#fbbf77" stroke="#9a3412" strokeWidth={1.8} />
      <circle transform={translate(-6, -7)} r={2.8} fill={C.paper} opacity={0.8} />
      <text transform={translate(0, 6.5)} textAnchor="middle" fontSize={18} fontWeight={700} fill={C.ink}>{String(v)}</text>
    </g>);
}

function plusOne(): Svgx {
  return (
    <g>
      <rect transform={translate(-19, -10)} width={40} height={24} rx={12} fill={C.ink} opacity={0.18} />
      <rect transform={translate(-20, -12)} width={40} height={24} rx={12} fill="#9a4f2c" />
      <text transform={translate(0, 5.5)} textAnchor="middle" fontSize={16} fontWeight={700} fill={C.paper}>+1</text>
    </g>);
}

/** The handle a result is carried off by. */
function grip(s: S, l: Layout, ui: Ui, id: "quot" | "rem", y: number): Svgx | null {
  if (!ui.can(id)) return null;
  return (
    <g {...ui.piece(id)} transform={translate(l.edge + 4, y - 20)}>
      <rect width={GRIP} height={40} rx={8} fill={C.warmFill} stroke={C.warm} strokeWidth={1.6} />
      {[-8, 0, 8].flatMap((dy) => [-4, 4].map((dx) => <circle transform={translate(GRIP / 2 + dx, 20 + dy)} r={2.2} fill={C.warm} />))}
    </g>);
}

/** The rows under the number: where they are being worked, what a minus sign and a line stand by. */
function rules(s: S, l: Layout): Svgx | null {
  if (!s.stamp) return null;
  const wide = Math.max(top(s.stamp.digits), top(s.work), top(s.left));
  const x0 = l.x(wide) - COL / 2, x1 = l.x(0) + COL / 2;
  const sign = Math.max(11, l.x(Math.max(top(s.stamp.digits), 0)) - COL / 2 - 4);
  return (
    <g id="rules" pointerEvents="none">
      <path id="minus" transform={translate(sign, Y.stamp)} d="M-7 0H7" stroke={C.ink} strokeWidth={3.5} strokeLinecap="round" />
      <path id="line" d={`M${x0 + 2} ${Y.line}H${x1 - 2}`} stroke={C.ink} strokeWidth={2.5} strokeLinecap="round" />
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  const l = layout(s), c = current(s);
  const cols = Array.from({ length: l.own }, (_, k) => k);
  // marbles over one place stand side by side
  const marbles = s.stamp?.marbles ?? [];
  const beside = (m: Marble) => {
    const same = marbles.filter((x) => x.at === m.at), k = same.indexOf(m);
    return (k - (same.length - 1) / 2) * Math.min(29, 44 / Math.max(1, same.length - 1));
  };
  const cog = s.quot[c];
  // what can be taken up, whether or not anything is in the hand
  const loose = new Set(drops(s).map((d) => d.piece));
  return (
    <g>
      {/* the sheet the work is done on */}
      <rect id="sheet" transform={translate(LEFT - 4, Y.work - 30)} width={l.edge - LEFT + 8} height={H - Y.work + 28} rx={12} fill={C.table} stroke="#e2e8f0" strokeWidth={1.5} />
      {c >= 0 ? <rect id="here" transform={translate(l.cx(c) - 25, Y.num - 26)} width={50} height={Y.work + 26 - (Y.num - 26)} rx={10} fill="#fde68a" opacity={0.45} /> : null}
      <path id="axle" d={`M${l.start + 6} ${Y.quot}H${l.edge - 6}`} stroke={STEEL.line} strokeWidth={7} strokeLinecap="round" />
      <path id="bracket" d={`M${l.start - 1} ${Y.num + 27}Q${l.start + 9} ${Y.num} ${l.start - 1} ${Y.num - 27}H${l.edge - 2}`}
        fill="none" stroke={C.ink} strokeWidth={3} strokeLinecap="round" strokeLinejoin="round" />
      {s.d === undefined
        ? <g id="slotD">{slot({ x: LEFT, y: Y.num - 23, w: l.start - LEFT - 8, h: 46 })}</g>
        : [...s.d].map((ch, i) => (
          <g id={`d${i}`} transform={translate(l.start - 28 - (s.d!.length - 1 - i) * 42, Y.num)}>{figure(ch, "given")}</g>))}
      {s.n === undefined
        ? <g id="slotN">{slot({ x: l.start + 8, y: Y.num - 23, w: l.edge - l.start - 12, h: 46 })}</g>
        : cols.map((i) => (s.pulled.includes(i)
          ? (
            <g id={`gone${i}`} transform={translate(l.cx(i), Y.num)}>
              <rect transform={translate(-TILE.w / 2, -TILE.h / 2)} width={TILE.w} height={TILE.h} rx={7} fill={C.slot} stroke={C.line} strokeWidth={1.5} />
              <text transform={translate(0, 8.5)} textAnchor="middle" fontSize={24} fontWeight={700} fill={C.muted}>{s.n![i]}</text>
            </g>)
          : <g {...ui.piece(`x${i}`)} transform={translate(l.cx(i), Y.num)}>{figure(s.n![i], "given", loose.has(`x${i}`))}</g>))}
      {c >= 0 && !cog
        ? <circle id={`socket${c}`} transform={translate(l.cx(c), Y.quot)} r={COG - 2} fill={C.paper} stroke={C.muted} strokeWidth={1.8} strokeDasharray="5 4" />
        : null}
      {keys(s.quot).map((k) => (
        <g {...ui.piece(s.quot[k].id)} transform={translate(l.cx(k), Y.quot)}>{figure(s.quot[k].d, "cog", loose.has(s.quot[k].id))}</g>))}
      {keys(s.work).map((j) => (
        <g {...ui.piece(s.work[j].id)} transform={translate(l.x(j), Y.work)}>{figure(s.work[j].d, "given", loose.has(s.work[j].id))}</g>))}
      {rules(s, l)}
      {s.stamp ? keys(s.stamp.digits).map((j) => (
        <g id={s.stamp!.digits[j].id} pointerEvents="none" transform={translate(l.x(j), Y.stamp)}>{figure(s.stamp!.digits[j].d, "stamped")}</g>)) : null}
      {s.stamp ? l.places.filter((j) => j <= top(s.work) && !s.left[j]).map((j) => (
        <rect id={`room${c}.${j}`} transform={translate(l.x(j) - TILE.w / 2, Y.left - TILE.h / 2)} width={TILE.w} height={TILE.h} rx={7}
          fill={C.paper} stroke={C.muted} strokeWidth={1.5} strokeDasharray="5 4" />)) : null}
      {keys(s.left).map((j) => (
        <g {...ui.piece(s.left[j].id)} transform={translate(l.x(j), Y.left)}>{figure(s.left[j].d, "laid", loose.has(s.left[j].id))}</g>))}
      {keys(s.beads).map((j) => (
        <g {...ui.piece(s.beads[j])} transform={translate(l.x(j), Y.bead)}>{plusOne()}</g>))}
      {marbles.map((m) => (
        <g {...ui.piece(m.id)} transform={translate(l.x(m.at) + beside(m), Y.marble)}>{marble(m.v)}</g>))}
      <g id="rack" transform={translate(l.rackX, 0)}>
        <rect width={RACK} height={H} rx={14} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
        <rect transform={translate(4, 4)} width={RACK - 8} height={H - 8} rx={11} fill={WOOD.floor} />
      </g>
      {s.rack.map((id, k) => (
        <g {...ui.piece(id)} transform={translate(l.rackX + 30 + (k % 2) * 52, 33 + Math.floor(k / 2) * 55)}>{figure(k, "cog", loose.has(id))}</g>))}
      <g {...ui.piece(s.spare)} transform={translate(l.rackX + RACK / 2, 308)}>{plusOne()}</g>
      {keys(s.quot).length ? grip(s, l, ui, "quot", Y.quot) : null}
      {keys(s.quot).length ? grip(s, l, ui, "rem", anyLaid(s) ? Y.left : Y.work) : null}
    </g>);
}

function inlets(s: S): Inlet<S>[] {
  const l = layout(s), out: Inlet<S>[] = [], untouched = !s.pulled.length;
  if (s.n === undefined || (s.carriedN && untouched)) {
    out.push({
      type: "number", zone: { x: l.start + 8, y: Y.num - 24, w: l.edge - l.start - 12, h: 48 },
      put: (v) => { const n = asNumber(v); return n === undefined ? s : { ...s, n, carriedN: true }; },
    });
  }
  if (s.d === undefined || (s.carriedD && untouched)) {
    out.push({
      type: "number", zone: { x: LEFT, y: Y.num - 24, w: l.start - LEFT - 8, h: 48 },
      put: (v) => { const d = asDivisor(v); return d === undefined ? s : { ...s, d, carriedD: true }; },
    });
  }
  return out;
}

export const longDivision: Kind<S> = {
  kind: "long-division",
  name: "Divide by a longer number",
  skills: {
    "divide.2": "Bring a digit of the number down, before any cog is set.",
    "more.1": "Bring the next digit down to what is left.",
    "group39.1": "Set the first cog over a digit when what is there is no larger than the divisor: 0 or 1.",
    "estimate.1": "Set the first cog over a digit: a guess from the first digits.",
    "estimate.2": "Set the first cog over a digit when the first digit of what is there is as large as the divisor's, one place higher: 9.",
    "group22.1": "Add a marble thrown by the press to a place.",
    "judged.1": "Lay the first figure of what is left under the stamp: the try is kept and taken away.",
    "judged.2": "Set another cog in place of the one tried.",
  },
  start: (g) => ({
    n: asNumber(g.n), d: asDivisor(g.d), pulled: [], quot: {}, work: {}, left: {}, beads: {},
    rack: Array.from({ length: 10 }, (_, k) => `r${k}.0`), spare: "one.0", next: 1,
  }),
  size: (s) => ({ w: layout(s).w, h: H }),
  draw,
  drops,
  outlets: (s): Outlet[] => (s.n !== undefined && s.d !== undefined && keys(s.quot).length
    ? [{ piece: "quot", type: "number", value: quotient(s) }, { piece: "rem", type: "number", value: remainder(s) }]
    : []),
  inlets,
  card: (s) => `${s.n ?? "?"} ÷ ${s.d ?? "?"}`,
  samples: [
    { n: "84", d: "21" }, { n: "9072", d: "28" }, { n: "10", d: "99" }, { n: "9999", d: "10" }, { n: "999", d: "999" },
    { n: "9876", d: "123" }, { n: "100", d: "999" }, { n: "2715", d: "905" }, { d: "28" }, { n: "84" },
  ],
};
