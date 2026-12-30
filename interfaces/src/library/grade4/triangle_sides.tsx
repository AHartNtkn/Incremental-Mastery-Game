// Triangle by its sides: a triangle of three cords, each with its length on a tag, three pegs and three names. The
// player lifts the lengths off the sides and piles equal ones on one peg and different ones on different pegs, then
// sets the name in the triangle. Nothing compares two lengths: a pile is only where the player put the tags, the
// triangle is the same shape for every value, and the wavy cords say it isn't drawn to scale.
import { translate, type Svgx } from "dragology";
import { C, DIGIT, number, numberWidth, slot } from "../look";
import type { Drop, Givens, Inlet, Kind, Outlet, Rect, Ui } from "../table";

const SIDES = ["a", "b", "c"] as const;
type Side = (typeof SIDES)[number];
const WORDS = ["equilateral", "isosceles", "scalene"] as const;
type Word = (typeof WORDS)[number];

export type TriangleSides = {
  lengths: Partial<Record<Side, string>>;
  /** The lengths that were carried in: until one leaves its side, another may be carried there in its stead. */
  carried: Side[];
  /** The tags on each peg, from the bottom up. A tag on no peg is on its side. */
  pegs: Side[][];
  name?: Word;
};

const SKILL = "trianglebysides.1";
const LENGTH = /^[1-9]\d?$/;
const read = (v: unknown) => (v !== undefined && LENGTH.test(String(v)) ? String(v) : undefined);

// ---- where things are ----------------------------------------------------------------------------------------------
const W = 776, H = 404;
const TAB = 13;
const tagWidth = (n: string) => TAB + numberWidth(n);

const APEX = { x: 172, y: 14 }, LEFT = { x: 22, y: 300 }, RIGHT = { x: 322, y: 300 };
/** Each side: its two ends, the colour of its cord and tag, and where its tag hangs (the middle of the cord). */
const SIDE: Record<Side, { from: typeof APEX; to: typeof APEX; line: string }> = {
  a: { from: LEFT, to: APEX, line: "#be185d" },
  b: { from: APEX, to: RIGHT, line: "#0f766e" },
  c: { from: RIGHT, to: LEFT, line: "#6d28d9" },
};
const middle = (k: Side) => ({ x: (SIDE[k].from.x + SIDE[k].to.x) / 2, y: (SIDE[k].from.y + SIDE[k].to.y) / 2 });

const NAME = { w: 108, h: 48 };
const HOLE: Rect = { x: APEX.x - 59, y: 201, w: 118, h: 58 };
const home = (w: Word): Rect => ({ x: 2 + WORDS.indexOf(w) * (NAME.w + 8), y: 348, ...NAME });

/** The three pegs: the whole of each one's strip of the table counts, well above and below the post. */
const PEG = { x: 368, w: 128, gap: 8, top: 108, base: 292, up: 52 };
const peg = (i: number): Rect => ({ x: PEG.x + i * (PEG.w + PEG.gap), y: 76, w: PEG.w, h: 264 });

/** The room a tag takes on its side. */
function spot(s: TriangleSides, k: Side): Rect {
  const w = tagWidth(s.lengths[k] ?? "00"), m = middle(k);
  return { x: m.x - w / 2, y: m.y - DIGIT.h / 2, w, h: DIGIT.h };
}
/** The peg a tag is on, or -1 while it is on its side. */
const on = (s: TriangleSides, k: Side) => s.pegs.findIndex((p) => p.includes(k));
/** Where a tag is: on its side, or in its peg's pile. Tags on pegs end flush on the right, so that ones stand under
 *  ones and tens under tens. */
function where(s: TriangleSides, k: Side): { x: number; y: number } {
  const i = on(s, k);
  if (i < 0) return spot(s, k);
  const column = Math.max(...SIDES.map((j) => tagWidth(s.lengths[j] ?? "0")));
  return { x: peg(i).x + PEG.w / 2 + column / 2 - tagWidth(s.lengths[k]!), y: PEG.base - 50 - PEG.up * s.pegs[i].indexOf(k) };
}

/** The word the triangle carries once every length is on a peg and a name is in it. */
const made = (s: TriangleSides) => (s.name && SIDES.every((k) => on(s, k) >= 0) ? s.name : undefined);

// ---- drops ---------------------------------------------------------------------------------------------------------
function drops(s: TriangleSides): Drop<TriangleSides>[] {
  const out: Drop<TriangleSides>[] = [];
  for (const k of SIDES) {
    if (s.lengths[k] === undefined) continue;
    const now = on(s, k), piece = `tag-${k}`;
    const without = s.pegs.map((p) => p.filter((j) => j !== k));
    for (let i = 0; i < 3; i++) if (i !== now) {
      out.push({ piece, step: { skill: SKILL, part: true }, zone: peg(i), to: { ...s, pegs: without.map((p, j) => (j === i ? [...p, k] : p)) } });
    }
    if (now >= 0) out.push({ piece, step: "move", zone: spot(s, k), to: { ...s, pegs: without } });
  }
  for (const w of WORDS) {
    if (s.name === w) out.push({ piece: `name-${w}`, step: "move", zone: home(w), to: { ...s, name: undefined } });
    else out.push({ piece: `name-${w}`, step: { skill: SKILL, part: true }, zone: HOLE, to: { ...s, name: w } });
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const WOOD = { face: "#e9cc9b", edge: "#a97c45", post: "#c99a5b", light: "#f6e2bd" };
const SHADOW = "#3f2a10";

/** A cord from one corner to another, in small even waves. */
function cord(k: Side): string {
  const { from, to } = SIDE[k], dx = to.x - from.x, dy = to.y - from.y, len = Math.hypot(dx, dy);
  const n = 2 * Math.round(len / 36), nx = (-dy / len) * 9, ny = (dx / len) * 9;
  return `M ${from.x} ${from.y}` + Array.from({ length: n }, (_, i) => {
    const t = (i + 0.5) / n, end = (i + 1) / n, sign = i % 2 ? -1 : 1;
    return ` Q ${from.x + dx * t + nx * sign} ${from.y + dy * t + ny * sign} ${from.x + dx * end} ${from.y + dy * end}`;
  }).join("");
}

/** A length on its tag: the digit strip, held in a card of its side's colour with an eye at the left. */
function tag(n: string, k: Side): Svgx {
  const w = tagWidth(n);
  return (
    <g>
      <rect transform={translate(-1, 2)} width={w + 4} height={DIGIT.h + 4} rx={10} fill={SHADOW} opacity={0.2} />
      <rect transform={translate(-2, -2)} width={w + 4} height={DIGIT.h + 4} rx={9} fill={SIDE[k].line} />
      <circle transform={translate(TAB / 2 - 0.5, DIGIT.h / 2)} r={3.2} fill={C.paper} />
      <g transform={translate(TAB, 0)}>{number(n)}</g>
    </g>);
}

const word = (w: Word): Svgx => (
  <g>
    <rect transform={translate(0, 4)} width={NAME.w} height={NAME.h} rx={12} fill="#92590c" />
    <rect width={NAME.w} height={NAME.h} rx={12} fill={C.warmFill} stroke={C.warm} strokeWidth={2} />
    <text transform={translate(NAME.w / 2, NAME.h / 2 + 6)} textAnchor="middle" fontSize={18} fontWeight={800} fill={C.ink}>{w}</text>
  </g>);

/** Six dots: the triangle can be taken up and carried off. */
const grip: Svgx = (
  <g>
    <rect transform={translate(-22, -13)} width={44} height={26} rx={13} fill={C.paper} stroke={C.muted} strokeWidth={1.5} />
    {[-9, 0, 9].flatMap((x) => [-4.5, 4.5].map((y) => <circle transform={translate(x, y)} r={2.6} fill={C.muted} />))}
  </g>);

const post = (i: number): Svgx => {
  const x = peg(i).x + PEG.w / 2;
  return (
    <g id={`peg-${i}`} transform={translate(x, 0)}>
      <rect transform={translate(-6, PEG.top)} width={12} height={PEG.base - PEG.top + 6} rx={6} fill={WOOD.post} stroke={WOOD.edge} strokeWidth={1.5} />
      <rect transform={translate(-3, PEG.top + 5)} width={3} height={PEG.base - PEG.top - 8} rx={1.5} fill={WOOD.light} />
      <rect transform={translate(-56, PEG.base + 4)} width={112} height={20} rx={9} fill={WOOD.edge} />
      <rect transform={translate(-56, PEG.base)} width={112} height={18} rx={9} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
    </g>);
};

function draw(s: TriangleSides, ui: Ui): Svgx {
  return (
    <g>
      <g {...ui.piece("tri")} transform={translate(0, 0)}>
        <path d={`M ${APEX.x} ${APEX.y} L ${RIGHT.x} ${RIGHT.y} L ${LEFT.x} ${LEFT.y} Z`} fill="#fdf0d5" />
        {SIDES.map((k) => <path d={cord(k)} fill="none" stroke={SIDE[k].line} strokeWidth={5} strokeLinecap="round" />)}
        {/* what is left on a side whose tag is away, or that waits for a length */}
        {SIDES.map((k) => {
          const r = spot(s, k);
          if (s.lengths[k] === undefined) return (
            <g id={`empty-${k}`} transform={translate(r.x, r.y)}>
              <rect width={r.w} height={r.h} rx={9} fill={C.paper} stroke={SIDE[k].line} strokeWidth={2} strokeDasharray="6 5" />
              <text transform={translate(r.w / 2, r.h / 2 + 5)} textAnchor="middle" fontSize={15} fill={C.muted}>length</text>
            </g>);
          return on(s, k) < 0 ? null : (
            <g id={`left-${k}`} transform={translate(r.x, r.y)}>
              <rect width={r.w} height={r.h} rx={9} fill="#fdf0d5" stroke={SIDE[k].line} strokeWidth={1.5} strokeDasharray="6 5" />
              <circle transform={translate(TAB / 2 + 2, r.h / 2)} r={3.2} fill={SIDE[k].line} />
            </g>);
        })}
        {slot(HOLE)}
        {s.name ? null : <text id="hole-word" transform={translate(APEX.x, HOLE.y + HOLE.h / 2 + 6)} textAnchor="middle" fontSize={17} fill={C.muted}>name</text>}
        {s.name ? <g {...ui.piece(`name-${s.name}`)} transform={translate(HOLE.x + 5, HOLE.y + 3)}>{word(s.name)}</g> : null}
        {/* no id: dragology would take it out of the triangle, and a hand on it would then take hold of nothing */}
        {ui.can("tri") ? <g transform={translate(APEX.x, 82)}>{grip}</g> : null}
      </g>
      {[0, 1, 2].map(post)}
      {SIDES.map((k) => {
        const n = s.lengths[k], at = where(s, k);
        return n === undefined ? null : <g {...ui.piece(`tag-${k}`)} transform={translate(at.x, at.y)}>{tag(n, k)}</g>;
      })}
      {WORDS.map((w) => {
        const r = home(w);
        return (
          <g id={`home-${w}`} transform={translate(r.x, r.y)}>
            <rect width={r.w} height={r.h} rx={12} fill={C.slot} stroke={C.line} strokeWidth={1.5} />
          </g>);
      })}
      {WORDS.map((w) => (s.name === w ? null : <g {...ui.piece(`name-${w}`)} transform={translate(home(w).x, home(w).y)}>{word(w)}</g>))}
    </g>);
}

const sample = (a: string, b: string, c: string): Givens => ({ a, b, c });

export const triangleSides: Kind<TriangleSides> = {
  kind: "triangle-sides",
  name: "Triangle by its sides",
  skills: {
    [SKILL]: "carry each side's length to a peg, equal lengths onto one peg and different ones onto different pegs, and put the name in the triangle",
  },
  start(givens) {
    const lengths: TriangleSides["lengths"] = {};
    for (const k of SIDES) { const n = read(givens[k]); if (n !== undefined) lengths[k] = n; }
    return { lengths, carried: [], pegs: [[], [], []] };
  },
  size: () => ({ w: W, h: H }),
  draw,
  drops,
  outlets: (s): Outlet[] => { const v = made(s); return v ? [{ piece: "tri", type: "triangle", value: v }] : []; },
  inlets: (s): Inlet<TriangleSides>[] => SIDES
    .filter((k) => s.lengths[k] === undefined || (s.carried.includes(k) && on(s, k) < 0))
    .map((k) => ({
      type: "number", zone: spot(s, k),
      put: (v) => {
        const n = read(v);
        return n === undefined ? s : { ...s, lengths: { ...s.lengths, [k]: n }, carried: [...s.carried.filter((j) => j !== k), k] };
      },
    })),
  card: (s) => `sides ${SIDES.map((k) => s.lengths[k] ?? "?").join(", ")}`,
  samples: [
    sample("3", "4", "5"), sample("1", "1", "1"), sample("99", "98", "99"), sample("48", "49", "48"),
    sample("38", "48", "45"), sample("99", "99", "99"), sample("10", "10", "1"), sample("12", "7", "12"),
    { a: "25", b: "25" },
  ],
};
