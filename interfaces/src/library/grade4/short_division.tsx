// "Divide by one digit": a blind under every digit of the number. Each row of a blind is as many beads as the divisor,
// and pulling its bar down unrolls them: the roller counts the rows, the bar says how many beads are out. What is left
// is a tile set under the blind, then taken up in front of the next digit, where the two read as one number.
import { translate, type Svgx } from "dragology";
import { C, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

/** A tile: its digit, and which one of that digit's tiles it is. */
type Tile = { d: number; k: number };
type S = {
  /** The number divided, and the divisor. */
  n?: string;
  d?: string;
  /** The number was carried in, not given: until work starts, another may be carried in its stead. */
  carriedN?: boolean;
  carriedD?: boolean;
  /** How many rows each blind is pulled, one blind to a digit. */
  rows: number[];
  /** The tiles set down: "p2" is in front of the third digit, "l2" under its blind. */
  tiles: Record<string, Tile>;
  /** How many tiles of each digit have left the tray. */
  made: number[];
};

const asNumber = (v: unknown) => (v !== undefined && /^\d+$/.test(String(v)) ? String(v) : undefined);
const asDivisor = (v: unknown) => (v !== undefined && /^[1-9]$/.test(String(v)) ? String(v) : undefined);

// ---- where things are ----------------------------------------------------------------------------------------------
const TILE = { w: 32, h: 38 }, TRAY = { pitch: 34, h: 42 }, TRAY_W = 9 * TRAY.pitch + TILE.w + 8;
const LEAD = 50, PITCH = 86, WIDEST = 500;
const NUM_Y = 48, ROLL_Y = 88, ROLL_H = 28, CLOTH_Y = ROLL_Y + ROLL_H, ROW = 12, BAR_H = 30, LEFT_Y = 259, H = 300;
const BEAD = 8;

function layout(s: S) {
  const count = s.n?.length ?? 0;
  const pitch = Math.min(PITCH, Math.floor((WIDEST - LEAD) / Math.max(1, count)));
  const body = LEAD + (count ? count * pitch : 190);
  const w = Math.max(TRAY_W, body), x0 = Math.round((w - body) / 2);
  const mid = (k: number) => x0 + LEAD + k * pitch + pitch / 2;
  return {
    w, x0, pitch, mid,
    /** The place in front of digit k, and the digit itself. */
    pocket: (k: number): Rect => ({ x: mid(k) - TILE.w - 0.5, y: NUM_Y, ...TILE }),
    digitX: (k: number) => mid(k) + 0.5,
    left: (k: number): Rect => ({ x: mid(k) - TILE.w / 2, y: LEFT_Y, ...TILE }),
    tray: { x: (w - TRAY_W) / 2, y: 0, w: TRAY_W, h: TRAY.h },
    supply: (d: number) => ({ x: (w - TRAY_W) / 2 + 4 + d * TRAY.pitch, y: 2 }),
    divisor: { x: x0, y: NUM_Y, ...TILE },
    number: { x: x0 + LEAD, y: NUM_Y, w: body - LEAD, h: TILE.h },
  };
}
type Layout = ReturnType<typeof layout>;
/** Where a place is, "p2" or "l2". */
const placeRect = (l: Layout, at: string) => (at[0] === "p" ? l.pocket : l.left)(Number(at.slice(1)));
const zoneOf = (l: Layout, at: string): Rect => {
  const r = placeRect(l, at);
  return at[0] === "p" ? { x: r.x - 3, y: r.y - 4, w: r.w + 4, h: r.h + 8 } : { x: r.x - 20, y: r.y - 2, w: r.w + 40, h: r.h + 2 };
};

// ---- the values ----------------------------------------------------------------------------------------------------
const columns = (s: S) => [...(s.n ?? "")].map((_, k) => k);
const places = (s: S) => columns(s).flatMap((k) => [`p${k}`, `l${k}`]);
const untouched = (s: S) => !Object.keys(s.tiles).length && s.rows.every((r) => !r);
const quotient = (s: S) => s.rows.join("").replace(/^0+(?=\d)/, "");
const tileId = (t: Tile) => `n${t.d}.${t.k}`;
const ready = (s: S) => s.n !== undefined && s.d !== undefined;

// ---- drops ---------------------------------------------------------------------------------------------------------
function drops(s: S): Drop<S>[] {
  const l = layout(s), out: Drop<S>[] = [];
  if (s.d !== undefined) {
    for (const k of columns(s)) {
      for (let r = 0; r <= 9; r++) {
        if (r !== s.rows[k]) out.push({ piece: `bar${k}`, step: { skill: "fits:abc" }, to: { ...s, rows: s.rows.map((x, i) => (i === k ? r : x)) } });
      }
    }
  }
  // a tile from the tray is set under a blind: what is left there
  for (let d = 0; d <= 9; d++) {
    const t = { d, k: s.made[d] };
    for (const k of columns(s)) {
      out.push({
        piece: tileId(t), step: { skill: "bring.1" }, zone: zoneOf(l, `l${k}`),
        to: { ...s, tiles: { ...s.tiles, [`l${k}`]: t }, made: s.made.map((m, i) => (i === d ? m + 1 : m)) },
      });
    }
  }
  // a tile set down goes on in front of a digit, under another blind, or back to the tray
  for (const [from, t] of Object.entries(s.tiles)) {
    const { [from]: _, ...rest } = s.tiles;
    for (const at of places(s)) {
      if (at === from) continue;
      // back under the blind it was taken up from, or from one blind to another, is putting it right
      const back = from[0] === "p" && at === `l${Number(from.slice(1)) - 1}`;
      out.push({
        piece: tileId(t), step: at[0] === "p" ? { skill: "bring.2" } : back ? "move" : { skill: "bring.1" },
        zone: zoneOf(l, at), to: { ...s, tiles: { ...rest, [at]: t } },
      });
    }
    out.push({ piece: tileId(t), step: "move", zone: l.tray, to: { ...s, tiles: rest } });
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const WOOD = { face: "#e8c48a", edge: "#8a5a24", deep: "#c99a5b", floor: "#f8ead0" };
const CLOTH = { face: "#e0f2fe", edge: "#38a3d1" };
const BEADS = "#0e6e8c";

/** A square with a figure in it: a digit of the number as it was given, or a tile the player has set down. */
function square(d: string | number, tile: boolean): Svgx {
  return (
    <g>
      <rect transform={translate(1, 2.5)} width={TILE.w} height={TILE.h} rx={7} fill={C.ink} fillOpacity={tile ? 0.2 : 0} />
      <rect width={TILE.w} height={TILE.h} rx={7} fill={tile ? "#dbeafe" : "#fffbeb"} stroke={tile ? C.accent : "#8f877f"} strokeWidth={1.6} />
      <text transform={translate(TILE.w / 2, TILE.h / 2 + 8.5)} textAnchor="middle" fontSize={24} fontWeight={700} fill={C.ink}>{String(d)}</text>
    </g>);
}

const figure = (text: string, x: number, y: number, size: number): Svgx =>
  <text transform={translate(x, y + size * 0.36)} textAnchor="middle" fontSize={size} fontWeight={700} fill={C.ink}>{text}</text>;

/** The blind of column k: the cords it hangs on, the cloth unrolled so far, and the roller above. */
function blind(s: S, l: Layout, k: number): Svgx {
  const d = Number(s.d ?? 0), rows = s.rows[k], wide = 9 * BEAD + 6, x = l.mid(k) - wide / 2;
  const cloth = d * BEAD + 8;
  return (
    <g id={`blind${k}`}>
      <path transform={translate(l.mid(k), CLOTH_Y)} d={`M-28 0V${9 * ROW + BAR_H - 4}M28 0V${9 * ROW + BAR_H - 4}`} stroke="#d6c4a3" strokeWidth={1.5} strokeLinecap="round" />
      <g transform={translate(l.mid(k) - cloth / 2, CLOTH_Y)}>
        {Array.from({ length: rows }, (_, j) => (
          <g id={`row${k}.${j}`} transform={translate(0, j * ROW)}>
            <rect width={cloth} height={ROW} fill={CLOTH.face} />
            <path d={`M0.5 0V${ROW}M${cloth - 0.5} 0V${ROW}`} stroke={CLOTH.edge} strokeWidth={1.2} />
            <path d={`M2 ${ROW - 0.5}H${cloth - 2}`} stroke={CLOTH.edge} strokeWidth={0.6} strokeOpacity={0.45} />
            {Array.from({ length: d }, (_, i) => <circle transform={translate(4 + i * BEAD + BEAD / 2, ROW / 2)} r={3.5} fill={BEADS} />)}
          </g>))}
      </g>
      <g transform={translate(x, ROLL_Y)}>
        <rect width={wide} height={ROLL_H} rx={9} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
        <path d={`M9 3V${ROLL_H - 3}M${wide - 9} 3V${ROLL_H - 3}`} stroke={WOOD.deep} strokeWidth={3} />
      </g>
    </g>);
}

/** The pull bar, with how many beads are out. */
function bar(s: S, l: Layout, k: number, ui: Ui): Svgx {
  const rows = s.rows[k], w = 68;
  const grip = (x: number) => <path d={`M${x} 10V20M${x + 4} 10V20`} stroke={WOOD.edge} strokeWidth={1.6} strokeLinecap="round" />;
  return (
    <g {...ui.piece(`bar${k}`)} transform={translate(l.mid(k) - w / 2, CLOTH_Y + rows * ROW)}>
      <rect transform={translate(1, 2.5)} width={w} height={BAR_H} rx={10} fill={C.ink} fillOpacity={0.2} />
      <rect width={w} height={BAR_H} rx={10} fill={WOOD.deep} stroke={WOOD.edge} strokeWidth={1.6} />
      <rect transform={translate(16, 3)} width={w - 32} height={BAR_H - 6} rx={6} fill="#fffaf0" />
      {grip(6)}
      {grip(w - 10)}
      <g opacity={rows ? 1 : 0}>{figure(String(rows * Number(s.d)), w / 2, BAR_H / 2, 20)}</g>
      <path d={`M${w / 2 - 6} 12L${w / 2} 19L${w / 2 + 6} 12`} fill="none" stroke={WOOD.edge} strokeWidth={2.5} strokeLinecap="round" strokeLinejoin="round" opacity={rows ? 0 : 1} />
    </g>);
}

function draw(s: S, ui: Ui): Svgx {
  const l = layout(s), cols = columns(s), last = cols.length - 1;
  const remTile = s.tiles[`l${last}`];
  return (
    <g>
      <g id="tray">
        <rect transform={translate(l.tray.x, l.tray.y)} width={l.tray.w} height={l.tray.h} rx={10} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
        {Array.from({ length: 10 }, (_, d) => <rect transform={translate(l.supply(d).x, l.supply(d).y)} width={TILE.w} height={TILE.h} rx={7} fill={WOOD.deep} />)}
      </g>
      {Array.from({ length: 10 }, (_, d) => {
        const id = tileId({ d, k: s.made[d] });
        return <g {...ui.piece(id)} transform={translate(l.supply(d).x, l.supply(d).y)}>{square(d, true)}</g>;
      })}
      {s.d === undefined
        ? <g id="slotD">{slot(l.divisor)}{figure("?", l.divisor.x + TILE.w / 2, NUM_Y + TILE.h / 2, 20)}</g>
        : <g id="divisor" transform={translate(l.divisor.x, NUM_Y)}>{square(s.d, false)}</g>}
      <path id="bracket" transform={translate(l.x0 + 37, NUM_Y - 1)} d={`M0 0Q14 ${TILE.h / 2 + 1} 0 ${TILE.h + 2}`} fill="none" stroke={C.ink} strokeWidth={2.5} strokeLinecap="round" />
      {s.n === undefined
        ? <g id="slotN">{slot(l.number)}{figure("?", l.number.x + l.number.w / 2, NUM_Y + TILE.h / 2, 20)}</g>
        : null}
      {cols.map((k) => {
        const p = l.pocket(k), u = l.left(k);
        return (
          <g id={`col${k}`}>
            <rect transform={translate(p.x + 1, p.y + 1)} width={p.w - 2} height={p.h - 2} rx={7} fill={C.slot} stroke="#94a3b8" strokeWidth={1.3} strokeDasharray="4 4" />
            <g transform={translate(l.digitX(k), NUM_Y)}>{square(s.n![k], false)}</g>
            {k === last ? null : (
              <rect transform={translate(u.x, u.y)} width={u.w} height={u.h} rx={7} fill={C.slot} stroke="#94a3b8" strokeWidth={1.3} strokeDasharray="4 4" />)}
          </g>);
      })}
      {cols.length ? (
        <g {...ui.piece("rem")} transform={translate(l.left(last).x, LEFT_Y)}>
          <rect transform={translate(-3, -3)} width={TILE.w + 6} height={TILE.h + 6} rx={9} fill={C.warmFill} stroke={C.warm} strokeWidth={1.6} strokeDasharray={remTile ? undefined : "4 4"} />
        </g>) : null}
      {cols.length ? <rect id="beam" transform={translate(l.mid(0) - 46, ROLL_Y + ROLL_H / 2 - 3)} width={l.mid(last) - l.mid(0) + 92} height={6} rx={3} fill={WOOD.edge} /> : null}
      {cols.map((k) => blind(s, l, k))}
      <g {...ui.piece("quot")}>
        {cols.map((k) => (
          <g id={`q${k}`} transform={translate(l.mid(k) - 17, ROLL_Y + 2)}>
            <rect width={34} height={ROLL_H - 4} rx={6} fill={C.warmFill} stroke={C.warm} strokeWidth={1.6} />
            {figure(String(s.rows[k]), 17, (ROLL_H - 4) / 2, 21)}
          </g>))}
      </g>
      {s.d === undefined ? null : cols.map((k) => bar(s, l, k, ui))}
      {Object.entries(s.tiles).map(([at, t]) => {
        const r = placeRect(l, at);
        return <g {...ui.piece(tileId(t))} transform={translate(r.x, r.y)}>{square(t.d, true)}</g>;
      })}
    </g>);
}

function inlets(s: S): Inlet<S>[] {
  const l = layout(s), out: Inlet<S>[] = [];
  if (s.n === undefined || (s.carriedN && untouched(s))) {
    out.push({
      type: "number", zone: l.number,
      put: (v) => { const n = asNumber(v); return n === undefined ? s : { ...s, n, carriedN: true, rows: [...n].map(() => 0) }; },
    });
  }
  if (s.d === undefined || (s.carriedD && untouched(s))) {
    out.push({
      type: "number", zone: l.divisor,
      put: (v) => { const d = asDivisor(v); return d === undefined ? s : { ...s, d, carriedD: true }; },
    });
  }
  return out;
}

export const shortDivision: Kind<S> = {
  kind: "short-division",
  name: "Divide by one digit",
  skills: {
    "fits:abc": "Pull a blind's bar down to the number of rows of the divisor that go into the number above it.",
    "bring.1": "Set a tile under a blind: what is left there.",
    "bring.2": "Take what is left up in front of a digit, so that the two read as the next number.",
  },
  start(g) {
    const n = asNumber(g.n), d = asDivisor(g.d);
    return { n, d, rows: [...(n ?? "")].map(() => 0), tiles: {}, made: Array<number>(10).fill(0) };
  },
  size: (s) => ({ w: layout(s).w, h: H }),
  draw,
  drops,
  outlets: (s): Outlet[] => {
    if (!ready(s)) return [];
    const rem = s.tiles[`l${s.n!.length - 1}`];
    return [
      { piece: "quot", type: "number", value: quotient(s) },
      { piece: rem ? tileId(rem) : "rem", type: "number", value: String(rem?.d ?? 0) },
    ];
  },
  inlets,
  card: (s) => `${s.n ?? "?"} ÷ ${s.d ?? "?"}`.slice(0, 22),
  samples: [
    { n: "52", d: "4" }, { n: "99999", d: "7" }, { n: "8", d: "9" }, { n: "1", d: "1" }, { n: "08", d: "3" },
    { n: "100", d: "9" }, { n: "90009", d: "9" }, { d: "3" }, { n: "63" },
  ],
};
