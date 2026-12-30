// Four-sided shapes: the bolt jig. A slack frame of four telescopic rods takes its form only from the bolts shot into
// it, one for each thing the marks of the given shape say is true: a pair of parallel sides, two neighbouring sides
// equal, a right corner. The lever sets the frame and stamps its name. Nothing reads the given shape: the frame and its
// name follow from the bolts alone.
import { translate, type Svgx } from "dragology";
import { C, slot } from "../look";
import type { Drop, Kind, Ui } from "../table";

type Pt = [number, number];
/** A four-sided shape and its marks. Side i runs from corner i to the next one, so sides 0 and 2 are opposite, and so
 *  are 1 and 3. */
export type Figure = {
  /** The corners in order round the shape, in any unit, y downwards. It is drawn as large as fits, so its marks stay
   *  apart as long as no side is less than a third of the longest. */
  corners: Pt[];
  /** The pairs of opposite sides marked parallel: 0 is sides 0 and 2, 1 is sides 1 and 3. */
  parallel: number[];
  /** The ticks on each side, 0 for none: sides with the same number of ticks are equal. */
  ticks: number[];
  /** The corners marked right. */
  right: number[];
};
type Bolt = "a" | "b" | "s" | "c";
export type State = {
  figure?: Figure;
  /** The bolts shot home: a, top and bottom parallel; b, left and right parallel; c, left and bottom equal;
   *  s, the upper left corner right. */
  in: Record<Bolt, boolean>;
  /** The lever is down: the frame is set and the plate is stamped. */
  down: boolean;
};

const SKILL = "foursides.1";
const W = 776, H = 404;
const CARD = { x: 8, y: 8, w: 320, h: 388 }, RADIUS = 130;
const BOARD = { x: 340, y: 2, w: 434, h: 400 };
/** Where the frame's box is. */
const BOX = { x: 459, y: 130 };
const KNOB = 52;
/** Each bolt: where its knob is parked and where it is when shot home (top left corners), and which way it points. */
const BOLTS: Record<Bolt, { park: Pt; home: Pt; dir: Pt }> = {
  a: { park: [532, 6], home: [532, 54], dir: [0, 1] },
  b: { park: [718, 164], home: [670, 164], dir: [-1, 0] },
  s: { park: [348, 10], home: [396, 58], dir: [Math.SQRT1_2, Math.SQRT1_2] },
  c: { park: [348, 298], home: [396, 250], dir: [Math.SQRT1_2, -Math.SQRT1_2] },
};
const IDS: Bolt[] = ["a", "b", "s", "c"];
const LEVER = { x: 712, up: 256, down: 344, w: 56, h: 44 };
const PLATE = { x: 420, y: 342, w: 280, h: 48 };

/** The sixteen frames: the corners (upper left, upper right, lower right, lower left) in a 200 by 150 box, one for each
 *  set of bolts. What is bolted holds exactly; what is not bolted visibly slants, differs or is far from a right angle. */
const FRAMES: Record<string, Pt[]> = {
  "": [[0, 54], [200, 9], [133, 141], [58, 135]],
  s: [[0, 8], [200, 0], [173, 73], [6, 150]],
  c: [[0, 49], [200, 16], [130, 134], [45, 122]],
  sc: [[11, 0], [199, 12], [146, 108], [1, 150]],
  b: [[51, 40], [149, 0], [149, 150], [51, 110]],
  bs: [[63, 0], [137, 0], [137, 112], [63, 150]],
  bc: [[54, 31], [146, 0], [146, 73], [54, 150]],
  bsc: [[65, 0], [135, 0], [135, 150], [65, 91]],
  a: [[65, 13], [135, 13], [200, 137], [0, 137]],
  as: [[0, 26], [200, 26], [149, 124], [0, 124]],
  ac: [[0, 3], [79, 3], [200, 147], [48, 147]],
  asc: [[0, 21], [200, 21], [109, 129], [0, 129]],
  ab: [[0, 0], [122, 0], [200, 150], [78, 150]],
  abs: [[0, 1], [200, 1], [200, 149], [0, 149]],
  abc: [[0, 14], [137, 14], [200, 136], [63, 136]],
  absc: [[25, 0], [175, 0], [175, 150], [25, 150]],
};
const frameOf = (on: State["in"]): Pt[] => FRAMES[IDS.filter((i) => on[i]).join("")].map(([x, y]) => [BOX.x + x, BOX.y + y]);

/** The name of the shape the bolts describe. */
function nameOf({ a, b, c, s }: State["in"]): string {
  if (a && b) return c ? (s ? "square" : "rhombus") : s ? "rectangle" : "parallelogram";
  return a || b ? "trapezoid" : "other";
}

// ---- the marks, one style for the given shape, the bolts' pictures and the frame ------------------------------------
const along = (p: Pt, q: Pt, d: number): Pt => { const l = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1; return [p[0] + ((q[0] - p[0]) * d) / l, p[1] + ((q[1] - p[1]) * d) / l]; };
const mid = (p: Pt, q: Pt): Pt => [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2];
const angle = (p: Pt, q: Pt) => (Math.atan2(q[1] - p[1], q[0] - p[0]) * 180) / Math.PI;
const stroke = { fill: "none", stroke: C.ink, strokeWidth: 2.8, strokeLinecap: "round" as const, strokeLinejoin: "round" as const };

/** `n` arrowheads, or ticks, centred on a side that runs along x. */
const arrows = (n: number): Svgx => <path d={Array.from({ length: n }, (_, i) => { const x = (i - (n - 1) / 2) * 7; return `M ${x - 4} -7 L ${x + 4} 0 L ${x - 4} 7`; }).join(" ")} {...stroke} />;
const ticks = (n: number): Svgx => <path d={Array.from({ length: n }, (_, i) => { const x = (i - (n - 1) / 2) * 6; return `M ${x} -7 L ${x} 7`; }).join(" ")} {...stroke} />;
/** The small square in the corner at `p`, between the sides to `q` and to `r`. */
function corner(p: Pt, q: Pt, r: Pt): Svgx {
  const u = along(p, q, 16), v = along(p, r, 16);
  return <path d={`M ${u[0]} ${u[1]} L ${u[0] + v[0] - p[0]} ${u[1] + v[1] - p[1]} L ${v[0]} ${v[1]}`} {...stroke} />;
}

/** All the marks of a shape with these corners, each with an id of its own so that it can come, go and move. */
function marks(at: Pt[], f: Omit<Figure, "corners">, pre: string, arrowsOf: (pair: number) => number): Svgx[] {
  const out: Svgx[] = [];
  for (let i = 0; i < 4; i++) {
    const p = at[i], q = at[(i + 1) % 4];
    // opposite sides point their arrows the same way, so the third and fourth sides are read backwards
    const [from, to] = i < 2 ? [p, q] : [q, p];
    const m = mid(from, to), len = Math.hypot(q[0] - p[0], q[1] - p[1]);
    const arrowed = f.parallel.includes(i % 2), ticked = f.ticks[i] > 0;
    const apart = arrowed && ticked ? Math.min(14, len * 0.22) : 0;
    const put = (d: number) => { const c = along(m, to, Math.abs(d)); const k = d < 0 ? [2 * m[0] - c[0], 2 * m[1] - c[1]] : c; return `${translate(k[0], k[1])} rotate(${angle(from, to)})`; };
    if (arrowed) out.push(<g id={`${pre}arrow-${i}`} transform={put(apart)}>{arrows(arrowsOf(i % 2))}</g>);
    if (ticked) out.push(<g id={`${pre}tick-${i}`} transform={put(-apart)}>{ticks(f.ticks[i])}</g>);
  }
  for (const i of f.right) out.push(<g id={`${pre}right-${i}`}>{corner(at[i], at[(i + 1) % 4], at[(i + 3) % 4])}</g>);
  return out;
}

// ---- the given shape -------------------------------------------------------------------------------------------------
/** A figure from a given or a carried value. */
function figure(v: unknown): Figure | undefined {
  const f = v as Partial<Figure> | undefined;
  if (!f || !Array.isArray(f.corners) || f.corners.length !== 4 || !f.corners.every((p) => Array.isArray(p) && p.length === 2 && p.every(Number.isFinite))) return;
  return {
    corners: f.corners.map(([x, y]): Pt => [x, y]),
    parallel: [0, 1].filter((i) => f.parallel?.includes(i)),
    ticks: [0, 1, 2, 3].map((i) => f.ticks?.[i] ?? 0),
    right: [0, 1, 2, 3].filter((i) => f.right?.includes(i)),
  };
}

/** The shape on its sheet, as large as a circle of the sheet's room lets it be at any turn. */
function specimen(f: Figure | undefined): Svgx {
  const cx = CARD.x + CARD.w / 2, cy = CARD.y + CARD.h / 2;
  if (!f) {
    return (
      <g id="missing">
        {slot({ x: cx - RADIUS, y: cy - RADIUS, w: 2 * RADIUS, h: 2 * RADIUS })}
        <path d={`M ${cx - 62} ${cy - 34} L ${cx + 40} ${cy - 56} L ${cx + 66} ${cy + 14} L ${cx - 44} ${cy + 30} Z`} fill="none" stroke={C.muted} strokeWidth={3} strokeLinejoin="round" strokeDasharray="8 7" />
        <text transform={translate(cx, cy + 76)} textAnchor="middle" fontSize={22} fill={C.muted}>shape</text>
      </g>);
  }
  const xs = f.corners.map((p) => p[0]), ys = f.corners.map((p) => p[1]);
  const ox = (Math.min(...xs) + Math.max(...xs)) / 2, oy = (Math.min(...ys) + Math.max(...ys)) / 2;
  const k = RADIUS / (Math.max(...f.corners.map((p) => Math.hypot(p[0] - ox, p[1] - oy))) || 1);
  const at = f.corners.map(([x, y]): Pt => [cx + (x - ox) * k, cy + (y - oy) * k]);
  // the first marked pair has one arrowhead and the second two
  return (
    <g id="specimen">
      <path d={`M ${at.map((p) => p.join(" ")).join(" L ")} Z`} fill="#e0e7ff" stroke={C.ink} strokeWidth={3} strokeLinejoin="round" />
      {marks(at, f, "spec-", (pair) => f.parallel.indexOf(pair) + 1)}
    </g>);
}

// ---- the jig -----------------------------------------------------------------------------------------------------------
const BRASS = { fill: "#f2c464", light: "#fde9b6", line: "#8a5a12" };
const STEEL = { fill: "#e2e8f0", sleeve: "#c3cfdd", line: "#55657c" };
const JIG = { board: "#d8e1ec", rim: "#7d8da5", hole: "#b4c1d3", groove: "#a9b7ca" };

/** One telescopic rod: the sleeve from one end, and the thinner rod that slides out of it to the other. */
function rod(p: Pt, q: Pt): Svgx {
  const s = mid(p, q), e: Pt = [s[0] + (q[0] - p[0]) * 0.14, s[1] + (q[1] - p[1]) * 0.14];
  const line = (a: Pt, b: Pt, color: string, width: number) => <path d={`M ${a[0]} ${a[1]} L ${b[0]} ${b[1]}`} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" />;
  return (
    <g>
      {line(p, q, STEEL.line, 10)}
      {line(p, q, STEEL.fill, 6.5)}
      {line(p, e, STEEL.line, 15)}
      {line(p, e, STEEL.sleeve, 11.5)}
    </g>);
}

/** The picture on a bolt: what it makes true, drawn as on the given shape: its sides and its marks. */
function emblem(b: Bolt): Svgx {
  const side = (d: string) => <path d={d} {...stroke} strokeWidth={3} />;
  const put = (x: number, y: number, m: Svgx, turn = 0) => <g transform={`${translate(x, y)} rotate(${turn})`}>{m}</g>;
  const face = (x: number, y: number, w: number, h: number) => <rect transform={translate(x, y)} width={w} height={h} fill="#e0e7ff" />;
  if (b === "a") return <g>{face(6, 14, 40, 24)}{side("M 6 14 L 46 14")}{side("M 6 38 L 46 38")}{put(28, 14, arrows(1))}{put(28, 38, arrows(1))}</g>;
  if (b === "b") return <g>{face(14, 6, 24, 40)}{side("M 14 6 L 14 46")}{side("M 38 6 L 38 46")}{put(14, 28, arrows(2), 90)}{put(38, 28, arrows(2), 90)}</g>;
  if (b === "c") return <g>{face(13, 7, 32, 32)}{side("M 13 7 L 13 39 L 45 39")}{put(13, 22, ticks(1), 90)}{put(30, 39, ticks(1))}</g>;
  return <g>{face(10, 10, 34, 34)}{side("M 45 10 L 10 10 L 10 45")}{corner([10, 10], [45, 10], [10, 45])}</g>;
}

/** A bolt's knob, with the pin it shoots. Every knob is the same but for its picture. */
function knob(b: Bolt, home: boolean): Svgx {
  const [dx, dy] = BOLTS[b].dir, c = KNOB / 2;
  // from the middle to just past the edge of the knob, further where the way out is through a corner
  const reach = c * (dx && dy ? 1.3 : 1) + 11;
  const pin = `M ${c} ${c} L ${c + dx * reach} ${c + dy * reach}`;
  return (
    <g>
      {/* shot home, the pin is inside the keeper and what shows is the shaft that holds the frame */}
      <g opacity={home ? 0 : 1}>
        <path d={pin} fill="none" stroke={STEEL.line} strokeWidth={14} strokeLinecap="round" />
        <path d={pin} fill="none" stroke={STEEL.fill} strokeWidth={8} strokeLinecap="round" />
      </g>
      <rect transform={translate(1, 4)} width={KNOB} height={KNOB} rx={11} fill="#1e293b" fillOpacity={0.25} />
      <rect width={KNOB} height={KNOB} rx={11} fill={BRASS.fill} stroke={BRASS.line} strokeWidth={2} />
      <rect transform={translate(3, 3)} width={KNOB - 6} height={KNOB - 6} rx={8} fill="#fffdf6" />
      {emblem(b)}
    </g>);
}

/** The lever's grip. */
const handle: Svgx = (
  <g>
    <rect transform={translate(1, 5)} width={LEVER.w} height={LEVER.h} rx={16} fill="#1e293b" fillOpacity={0.25} />
    <rect width={LEVER.w} height={LEVER.h} rx={16} fill="#2f6fdd" stroke="#173a7a" strokeWidth={2.5} />
    <rect transform={translate(8, 5)} width={LEVER.w - 16} height={7} rx={3.5} fill="#ffffff" fillOpacity={0.35} />
    {[18, 26, 34].map((y) => <path d={`M 14 ${y} L ${LEVER.w - 14} ${y}`} fill="none" stroke="#173a7a" strokeWidth={3} strokeLinecap="round" />)}
  </g>);

const screw = (x: number, y: number, r = 6): Svgx => (
  <g transform={translate(x, y)}>
    <circle r={r} fill={STEEL.sleeve} stroke={STEEL.line} strokeWidth={1.5} />
    <path d={`M ${-r * 0.55} ${r * 0.55} L ${r * 0.55} ${-r * 0.55}`} fill="none" stroke={STEEL.line} strokeWidth={1.8} strokeLinecap="round" />
  </g>);

/** The name plate: blank until the lever stamps it, and with a grip when the name can be carried off. */
function plate(name: string | null, grip: boolean): Svgx {
  return (
    <g>
      <rect width={PLATE.w} height={PLATE.h} rx={10} fill={name ? BRASS.light : "#c9d4e3"} stroke={name ? BRASS.line : JIG.rim} strokeWidth={2} />
      {screw(16, PLATE.h / 2, 5)}
      {screw(PLATE.w - 16, PLATE.h / 2, 5)}
      <text transform={translate(PLATE.w / 2, PLATE.h / 2 + 8)} textAnchor="middle" fontSize={23} fontWeight={800} letterSpacing={1} fill={C.ink}>{name ?? ""}</text>
      {grip ? [0, 1, 2].flatMap((i) => [0, 1].map((j) => <circle transform={translate(34 + j * 8, 16 + i * 8)} r={2.2} fill={BRASS.line} />)) : null}
    </g>);
}

function draw(s: State, ui: Ui): Svgx {
  const at = frameOf(s.in);
  const centre = (p: Pt): Pt => [p[0] + KNOB / 2, p[1] + KNOB / 2];
  /** Where a bolt that is home takes hold of the frame. */
  const grips: Record<Bolt, Pt> = { a: mid(at[0], at[1]), b: mid(at[1], at[2]), s: at[0], c: at[3] };
  const bolted = {
    parallel: [...(s.in.a ? [0] : []), ...(s.in.b ? [1] : [])],
    ticks: [0, 0, s.in.c ? 1 : 0, s.in.c ? 1 : 0],
    right: s.in.s ? [0] : [],
  };
  const holes: Svgx[] = [];
  for (let x = BOX.x - 24; x <= BOX.x + 224; x += 31) for (let y = BOX.y - 2; y <= BOX.y + 186; y += 31) holes.push(<circle transform={translate(x, y)} r={2.8} fill={JIG.hole} />);
  return (
    <g>
      <rect id="sheet" transform={translate(CARD.x, CARD.y)} width={CARD.w} height={CARD.h} rx={14} fill={C.paper} stroke={C.line} strokeWidth={2} />
      {specimen(s.figure)}
      <g id="board">
        <rect transform={translate(BOARD.x, BOARD.y)} width={BOARD.w} height={BOARD.h} rx={18} fill={JIG.board} stroke={JIG.rim} strokeWidth={2.5} />
        {holes}
        {screw(BOARD.x + BOARD.w - 17, BOARD.y + 17)}
        {screw(BOARD.x + 17, BOARD.y + BOARD.h - 17)}
      </g>

      {/* each bolt's groove, and the keeper it is shot into */}
      {IDS.map((b) => {
        const { park, home } = BOLTS[b], p = centre(park), h = centre(home);
        return (
          <g id={`track-${b}`}>
            <path d={`M ${p[0]} ${p[1]} L ${h[0]} ${h[1]}`} fill="none" stroke={JIG.groove} strokeWidth={24} strokeLinecap="round" />
            <rect transform={translate(home[0] - 3, home[1] - 3)} width={KNOB + 6} height={KNOB + 6} rx={13} fill={JIG.groove} fillOpacity={0.55} stroke={JIG.rim} strokeWidth={1.5} />
          </g>);
      })}
      {IDS.filter((b) => s.in[b]).map((b) => {
        const from = centre(BOLTS[b].home), to = grips[b];
        return (
          <g id={`shaft-${b}`} pointerEvents="none">
            <path d={`M ${from[0]} ${from[1]} L ${to[0]} ${to[1]}`} fill="none" stroke={STEEL.line} strokeWidth={10} strokeLinecap="round" />
            <path d={`M ${from[0]} ${from[1]} L ${to[0]} ${to[1]}`} fill="none" stroke={BRASS.fill} strokeWidth={5.5} strokeLinecap="round" />
          </g>);
      })}

      {/* the frame: four rods on pivots; set, it is filled */}
      <path id="pane" d={`M ${at.map((p) => p.join(" ")).join(" L ")} Z`} fill={s.down ? "#e0e7ff" : "#ffffff"} fillOpacity={s.down ? 1 : 0.55} />
      {at.map((p, i) => <g id={`rod-${i}`}>{rod(p, at[(i + 1) % 4])}</g>)}
      {at.map((p, i) => (
        <g id={`pivot-${i}`} transform={translate(p[0], p[1])}>
          <circle r={8} fill={s.down ? BRASS.fill : STEEL.fill} stroke={s.down ? BRASS.line : STEEL.line} strokeWidth={2} />
          <circle r={2.5} fill={s.down ? BRASS.line : STEEL.line} />
        </g>))}
      {marks(at, bolted, "frame-", (pair) => pair + 1)}

      {IDS.map((b) => {
        const [x, y] = s.in[b] ? BOLTS[b].home : BOLTS[b].park;
        return <g {...ui.piece(b)} transform={translate(x, y)}>{knob(b, s.in[b])}</g>;
      })}

      <g id="channel" transform={translate(LEVER.x + LEVER.w / 2, 0)}>
        <rect transform={translate(-10, LEVER.up + 8)} width={20} height={LEVER.down - LEVER.up + 28} rx={10} fill="#61728c" />
      </g>
      <g {...ui.piece("lever")} transform={translate(LEVER.x, s.down ? LEVER.down : LEVER.up)}>{handle}</g>
      <g {...ui.piece("plate")} transform={translate(PLATE.x, PLATE.y)}>{plate(s.down ? nameOf(s.in) : null, ui.can("plate"))}</g>
    </g>);
}

function drops(s: State): Drop<State>[] {
  const zone = (p: Pt) => ({ x: p[0], y: p[1], w: KNOB, h: KNOB });
  // a changed bolt slackens the frame: the lever comes up and the plate is blank again
  const out: Drop<State>[] = IDS.map((b) => ({
    piece: b, to: { ...s, in: { ...s.in, [b]: !s.in[b] }, down: false }, step: { skill: SKILL, part: true },
    zone: zone(s.in[b] ? BOLTS[b].park : BOLTS[b].home),
  }));
  out.push({
    piece: "lever", to: { ...s, down: !s.down }, step: s.down ? "move" : { skill: SKILL },
    zone: { x: LEVER.x, y: s.down ? LEVER.up : LEVER.down, w: LEVER.w, h: LEVER.h },
  });
  return out;
}

const none = (): State["in"] => ({ a: false, b: false, s: false, c: false });

const sample = (corners: Pt[], parallel: number[] = [], t: number[] = [0, 0, 0, 0], right: number[] = []) => ({ figure: { corners, parallel, ticks: t, right } });

export const fourSides: Kind<State> = {
  kind: "four-sides",
  name: "Four-sided shapes",
  skills: { [SKILL]: "shoot home a bolt for each thing the marks say is true, then pull the lever down to stamp the name" },
  start: (g) => {
    const f = figure(g.figure);
    return { ...(f ? { figure: f } : {}), in: none(), down: false };
  },
  size: () => ({ w: W, h: H }),
  draw,
  drops,
  outlets: (s) => (s.down ? [{ piece: "plate", type: "shape", value: nameOf(s.in) }] : []),
  inlets: (s) => [{ type: "figure", zone: CARD, put: (v) => { const f = figure(v); return f ? { figure: f, in: none(), down: false } : s; } }],
  card: (s) => (s.figure ? "a marked shape" : "no shape yet"),
  samples: [
    // a square standing on a corner
    sample([[50, 0], [100, 50], [50, 100], [0, 50]], [0, 1], [1, 1, 1, 1], [0, 1, 2, 3]),
    // a rectangle turned
    sample([[0, 75], [141, 0], [183, 80], [42, 155]], [0, 1], [1, 2, 1, 2], [0]),
    // a rhombus
    sample([[0, 60], [95, 0], [190, 60], [95, 120]], [0, 1], [1, 1, 1, 1]),
    // a parallelogram
    sample([[0, 0], [150, 30], [190, 110], [40, 80]], [0, 1]),
    // a trapezoid with two right corners
    sample([[20, 0], [110, 0], [170, 100], [20, 100]], [0], [0, 0, 0, 0], [0, 3]),
    // a kite
    sample([[60, 0], [120, 50], [60, 170], [0, 50]], [], [1, 2, 2, 1]),
    // one right corner and nothing else, though it looks almost square
    sample([[0, 0], [100, 0], [93, 92], [0, 106]], [], [0, 0, 0, 0], [0]),
    // long and thin
    sample([[0, 0], [240, 72], [216, 152], [-24, 80]], [0, 1], [1, 2, 1, 2], [0]),
    {},
  ],
};
