// Mirror: half a picture of marbles on one side of a fold line, and bare wells on the other. The player lifts a copy
// of each marble, the original staying, and sets it down on the bare side. The trays, marbles and fold are those of
// Fold (fold_check.tsx). Nothing compares the sides: the wells only show where the marbles were put.
import { translate, type Svgx } from "dragology";
import { C, slot } from "../look";
import type { Drop, Givens, Kind, Rect, Ui } from "../table";

export type Mirror = {
  /** The given half, a string per row from left to right as it lies; 1 is a marble. */
  half?: string[];
  /** The side of the fold it lies on. */
  side: "left" | "right";
  /** The marbles set down on the bare side, by well (wells count along the whole rows): the well each is a copy of,
   *  and which copy of it this is, which only tells the marbles apart in the drawing. */
  placed: Record<number, [number, number]>;
};

const WELL = 76, ACROSS = 80, DOWN = 84, GUTTER = 12, EDGE = 10, OVER = 8, GRIP = 36;
/** The room it may take, whatever the values. */
const MOST = { w: 776, h: 404 };

/** A picture from a given or a carried value: rows with as many squares on one side of the fold as on the other, as
 *  "110|000". The given half is the side that has marbles on it, the left if both have. */
function read(v: unknown): Mirror | undefined {
  if (!Array.isArray(v) || !v.length || !v.every((r) => typeof r === "string" && /^[01]+\|[01]+$/.test(r))) return;
  const rows = v as string[], k = rows[0].indexOf("|");
  if (!rows.every((r) => r.length === 2 * k + 1 && r.indexOf("|") === k)) return;
  const left = rows.map((r) => r.slice(0, k)), right = rows.map((r) => r.slice(k + 1));
  const side = !left.join("").includes("1") && right.join("").includes("1") ? "right" : "left";
  // marbles already on the other side stay there, as marbles that were set down
  const placed: Mirror["placed"] = {};
  if (side === "left") right.forEach((r, y) => [...r].forEach((c, x) => { if (c === "1") placed[y * 2 * k + k + x] = [y * 2 * k + k + x, 0]; }));
  return { half: side === "left" ? left : right, side, placed };
}

/** Rows, and squares to each side. */
const shape = (s: Mirror) => ({ n: s.half?.length ?? 4, k: s.half?.[0].length ?? 3 });

function frame(s: Mirror) {
  const { n, k } = shape(s);
  const wide = 2 * EDGE + 2 * k * ACROSS - (ACROSS - WELL) + GUTTER, high = 2 * EDGE + n * DOWN - (DOWN - WELL);
  // a picture larger than the skills take is drawn smaller, so that it still fits
  const z = Math.min(1, MOST.w / wide, (MOST.h - GRIP - 2 * OVER) / high);
  const bw = wide * z, bh = high * z, by = OVER, h = bh + 2 * OVER;
  const well = (i: number): Rect => {
    const r = Math.floor(i / (2 * k)), c = i % (2 * k);
    return { x: (EDGE + c * ACROSS + (c >= k ? GUTTER : 0)) * z, y: by + (EDGE + r * DOWN) * z, w: WELL * z, h: WELL * z };
  };
  const fold = (EDGE + k * ACROSS + (GUTTER - (ACROSS - WELL)) / 2) * z;
  const given = (i: number) => (i % (2 * k) < k) === (s.side === "left");
  /** One side of the board, from its edge to the fold. */
  const halfAt = (side: Mirror["side"]): Rect => ({ x: side === "left" ? 0 : fold, y: by, w: side === "left" ? fold : bw - fold, h: bh });
  return { n, k, z, bw, bh, by, h, well, fold, given, halfAt, w: bw, total: h + GRIP };
}

const within = (r: Rect, by: number): Rect => ({ x: r.x + by, y: r.y + by, w: r.w - 2 * by, h: r.h - 2 * by });

/** The wells of the given half that hold a marble. */
function marked(s: Mirror): number[] {
  const { k } = shape(s);
  return (s.half ?? []).flatMap((r, y) => [...r].flatMap((c, x) => (c === "1" ? [y * 2 * k + (s.side === "left" ? 0 : k) + x] : [])));
}

/** The copy that lies on a given marble: the first of its copies that is not set down somewhere. */
function spare(s: Mirror, home: number): number {
  const used = new Set(Object.values(s.placed).filter(([h]) => h === home).map(([, c]) => c));
  let c = 0;
  while (used.has(c)) c++;
  return c;
}

/** The whole picture as it lies, in the form other components take. */
function picture(s: Mirror): string[] {
  const { n, k } = shape(s);
  const on = new Set([...marked(s), ...Object.keys(s.placed).map(Number)]);
  return Array.from({ length: n }, (_, y) => {
    const row = Array.from({ length: 2 * k }, (_, x) => (on.has(y * 2 * k + x) ? "1" : "0")).join("");
    return `${row.slice(0, k)}|${row.slice(k)}`;
  });
}

const marble = (r: number): Svgx => (
  <g>
    <circle transform={translate(r * 0.1, r * 0.18)} r={r} fill="#3f2a10" fillOpacity={0.25} />
    <circle r={r} fill="#134e4a" />
    <circle transform={translate(-r * 0.08, -r * 0.1)} r={r * 0.84} fill="#0f766e" />
    <circle transform={translate(-r * 0.18, -r * 0.22)} r={r * 0.56} fill="#14b8a6" />
    <circle transform={translate(-r * 0.36, -r * 0.4)} r={r * 0.2} fill="#f0fdfa" />
  </g>);

const WOOD = { board: "#e9cc9b", rim: "#a97c45", well: "#d4ae74", shade: "#b98f55", mark: "#6b4a22", fold: "#4a2f14" };
/** Where a marble sits in its well, and how large it is, as in Fold. */
const SEAT = { x: 38, y: 44, r: 18 };

function draw(s: Mirror, ui: Ui): Svgx {
  const f = frame(s), z = f.z;
  const cells = Array.from({ length: f.n * 2 * f.k }, (_, i) => i);
  const seat = (i: number) => { const w = f.well(i); return translate(w.x + SEAT.x * z, w.y + SEAT.y * z); };
  // by name, so that each marble is the same one from drawing to drawing
  const pieces = [
    ...marked(s).map((i) => ({ id: `c${i}-${spare(s, i)}`, at: i })),
    ...Object.entries(s.placed).map(([i, [home, c]]) => ({ id: `c${home}-${c}`, at: Number(i) })),
  ].sort((a, b) => a.id.localeCompare(b.id));
  const panel = f.halfAt(s.side);
  return (
    <g>
      <rect id="board" transform={translate(1, f.by)} width={f.bw - 2} height={f.bh} rx={16 * z} fill={WOOD.board} stroke={WOOD.rim} strokeWidth={2} />
      {s.half ? (
        // the side that was given is inlaid a shade darker: its marbles stay, and only copies leave it
        <rect id="given" transform={translate(panel.x + (s.side === "left" ? 4 : 5), panel.y + 4)} width={panel.w - 9} height={panel.h - 8} rx={13 * z} fill="#dab87f" />
      ) : null}
      {s.half ? cells.map((i) => {
        const w = f.well(i);
        return (
          <g id={`well-${i}`} transform={translate(w.x, w.y)}>
            <rect width={w.w} height={w.h} rx={18 * z} fill={WOOD.shade} />
            <rect transform={translate(1.5 * z, 4 * z)} width={w.w - 3 * z} height={w.h - 5.5 * z} rx={16 * z} fill={WOOD.well} />
          </g>);
      }) : (
        // no picture yet: the whole tray is one empty place that takes it
        <g id="missing" transform={translate(0, f.by)}>
          {slot({ x: EDGE, y: EDGE, w: f.bw - 2 * EDGE, h: f.bh - 2 * EDGE })}
          <text transform={translate(f.bw / 2, f.bh / 2 + 7)} textAnchor="middle" fontSize={20} fill={C.muted}>half a picture</text>
        </g>)}
      {s.half ? <line id="fold" x1={f.fold} x2={f.fold} y1={f.by - OVER + 3} y2={f.by + f.bh + OVER - 3} stroke={WOOD.fold} strokeWidth={7} strokeLinecap="round" /> : null}
      {/* the given marbles themselves, which stay when the copy on each is lifted */}
      {marked(s).map((i) => <g id={`stays-${i}`} transform={seat(i)}>{marble(SEAT.r * z)}</g>)}
      {pieces.map((p) => <g {...ui.piece(p.id)} transform={seat(p.at)}>{marble(SEAT.r * z)}</g>)}
      {s.half && ui.can("grip") ? (
        <g {...ui.piece("grip")} transform={translate(f.fold - 48, f.h + 3)}>
          <rect width={96} height={30} rx={15} fill={WOOD.board} stroke={WOOD.rim} strokeWidth={2} />
          {[-16, -8, 0, 8, 16].flatMap((x) => [11, 19].map((y) => <circle transform={translate(48 + x, y)} r={2.5} fill={WOOD.mark} />))}
        </g>) : null}
    </g>);
}

function drops(s: Mirror): Drop<Mirror>[] {
  if (!s.half) return [];
  const f = frame(s), out: Drop<Mirror>[] = [];
  const bare = Array.from({ length: f.n * 2 * f.k }, (_, i) => i).filter((i) => !f.given(i));
  const step = { skill: "flip.2", part: true } as const;
  // a square holds one marble: what is set down on a filled one takes its place
  for (const home of marked(s)) {
    const c = spare(s, home);
    for (const i of bare) out.push({ piece: `c${home}-${c}`, to: { ...s, placed: { ...s.placed, [i]: [home, c] } }, step, zone: f.well(i) });
  }
  for (const [key, m] of Object.entries(s.placed)) {
    const now = Number(key), piece = `c${m[0]}-${m[1]}`;
    const rest = { ...s.placed };
    delete rest[now];
    for (const i of bare) if (i !== now) out.push({ piece, to: { ...s, placed: { ...rest, [i]: m } }, step, zone: f.well(i) });
    out.push({ piece, to: { ...s, placed: rest }, step: "move", zone: within(f.halfAt(s.side), 4) });
  }
  return out;
}

const PICTURES: Givens[] = [
  { rows: ["11|00", "01|00", "10|00", "11|00"] },
  { rows: ["110|000", "011|000", "101|000", "010|000"] },
  { rows: ["1111|0000", "1101|0000", "1110|0000", "1011|0000"] },
  { rows: ["1111|0000", "1111|0000", "1111|0000", "1111|0000"] },
  { rows: ["000|100", "000|010", "000|001", "000|011"] },
  { rows: ["00|00", "10|00", "00|00", "00|00"] },
  { rows: ["101|000"] },
];

export const mirrorPicture: Kind<Mirror> = {
  kind: "mirror-picture",
  name: "Mirror",
  skills: {
    "flip.2": "lift a copy of each marble of a row and set it in a well on the other side of the fold",
    "mirror.1": "do that for every row of the half picture; it has no drag of its own",
  },
  start: (givens) => read(givens.rows) ?? { side: "left", placed: {} },
  size: (s) => { const f = frame(s); return { w: f.w, h: f.total }; },
  draw,
  drops,
  outlets: (s) => (s.half ? [{ piece: "grip", type: "picture", value: picture(s) }] : []),
  inlets: (s) => {
    if (s.half) return [];
    const f = frame(s);
    return [{ type: "picture", zone: { x: 0, y: f.by, w: f.bw, h: f.bh }, put: (v) => read(v) ?? s }];
  },
  card: (s) => { const { n, k } = shape(s); return s.half ? `half picture ${n} × ${k}` : "no picture"; },
  samples: PICTURES,
};
