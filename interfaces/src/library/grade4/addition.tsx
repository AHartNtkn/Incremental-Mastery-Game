// "Add": two numbers added column by column. The first number lies as beads, one tray to a place. Each digit of the
// second is a bag that pours into whatever tray it is let go over. Poured beads lie loose. The player makes a ten by
// laying an empty ten frame on a heap: it takes ten beads, or all there are if fewer. A frame can be carried to any
// tray: a full one arrives as one bead, a part-filled one as the beads it holds. A ten already carried waits as a
// "+1" above its column until it is put in. The sum is how many each tray holds, read off in a row. Where only some
// columns are asked for, they are ringed, no figures are written under the trays: the beads alone show what is there, and each tray's
// count is what the problem reads. Asked columns of whole numbers are set out as a written sum, each bag in its own
// column under the digit it is added to: the column is what is asked about, so lining the numbers up is not.
import { translate, type Svgx } from "dragology";
import { bead, C, DIGIT, digit, mark, oneMore, ONE_MORE, place, places, slot, WOOD } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

/** A bead. A carried one stands for a ten: the one in `ten`, which came from place `from`, or, for one that was
 *  given (`given` is the place it waits above), a ten made before this work. `frame`: the ten frame that holds it. */
type Bead = { id: string; bag?: number; ten?: Bead[]; from?: number; given?: number; frame?: number };
type S = {
  a?: string;
  b?: string;
  /** The number was carried in, not given: until work starts, another may be carried in its stead. */
  carriedA?: boolean;
  carriedB?: boolean;
  /** The beads in each tray, by place: 0 the ones, -1 the tenths. */
  beads: Record<number, Bead[]>;
  /** Where each poured bag went: its index in the second number, then the place. */
  poured: Record<number, number>;
  /** The point stands after this place. */
  point?: number;
  /** The trays the player has put something in or taken something from. */
  touched: number[];
  /** How many clumps and beads have been carried, and frames laid. */
  carries: number;
  /** The columns that are asked for, if only some are. */
  ask: number[];
  /** The places above which a carried ten is given. */
  carried: number[];
};

const NUMBER = /^\d+(\.\d+)?$/;
const given = (v: unknown) => (v !== undefined && NUMBER.test(String(v)) ? String(v) : undefined);

// ---- the values ----------------------------------------------------------------------------------------------------
const bags = (s: S) => (s.b === undefined ? [] : places(s.b));
const count = (s: S, p: number) => s.beads[p]?.length ?? 0;
const needsPoint = (s: S) => [s.a, s.b].some((n) => n?.includes("."));
const lowest = (n?: string) => (n === undefined ? 0 : Math.min(...places(n).map((x) => x.i)));
const untouched = (s: S) => !s.carries && s.point === undefined && !Object.keys(s.poured).length;

/** The beads of a number, put into its trays. */
function lay(beads: S["beads"], n: string): S["beads"] {
  const out: S["beads"] = Object.fromEntries(Object.entries(beads).map(([p, l]) => [p, l.filter((x) => !x.id.startsWith("a"))]));
  for (const { d, i } of places(n)) out[i] = [...Array.from({ length: Number(d) }, (_, j) => ({ id: `a${i}.${j}` })), ...(out[i] ?? [])];
  return out;
}

// ---- where things are ----------------------------------------------------------------------------------------------
const GAP = 8, WIDE = 776;
const SHELF = 56, FIRST_Y = 62, TRAY_Y = 110, TRAY_H = 244, SUM_Y = 358, H = 404;
const PITCH = 41, FRAME = { w: 100, h: 40 };
const BAG = { w: 40, h: 56, pitch: 44 }, PLUS = 26, DOT = 34, ROW = 20;
/** Where the empty ten frames are kept, at the right end of the shelf. */
const stock = (t: Trays): Rect => ({ x: t.width - FRAME.w - 6, y: 4, w: FRAME.w + 6, h: FRAME.h + 6 });
/** Where a given carried ten waits above its column. */
const ledge = (s: S, t: Trays, p: number): Rect => ({ x: t.x(p) + t.w / 2 - 59, y: firstY(s) + 8, w: ONE_MORE.w, h: ONE_MORE.h });

/** The trays: always six for whole numbers, or three places before the point and two after, so that their number does
 *  not say whether a digit in front will come; more only for longer numbers. */
function trays(s: S) {
  const all = [s.a, s.b].flatMap((n) => (n === undefined ? [] : places(n).map((x) => x.i)));
  const used = [...Object.keys(s.beads).map(Number).filter((p) => count(s, p)), ...s.carried, ...s.ask];
  const dec = needsPoint(s);
  const hi = Math.max(dec ? 2 : 5, ...all, ...used), lo = Math.min(dec ? -2 : 0, ...all, ...used);
  const n = hi - lo + 1;
  const w = Math.min(120, Math.floor((WIDE - GAP * (n - 1)) / n));
  const x = (p: number) => (hi - p) * (w + GAP);
  return { hi, lo, w, x, width: n * w + GAP * (n - 1), list: Array.from({ length: n }, (_, k) => hi - k) };
}
type Trays = ReturnType<typeof trays>;
const trayRect = (t: Trays, p: number): Rect => ({ x: t.x(p), y: TRAY_Y, w: t.w, h: TRAY_H });
/** The gap in the row of the sum between the figure of place g and that of the next one down. */
const gapRect = (t: Trays, g: number): Rect => ({ x: t.x(g) + t.w / 2 + 18, y: SUM_Y, w: t.w + GAP - 36, h: H - SUM_Y });

/** Whether the two numbers stand in columns, as a written sum. */
const stacked = (s: S) => s.ask.length > 0 && !needsPoint(s);
const firstY = (s: S) => (stacked(s) ? 6 : FIRST_Y);
/** The empty ten frames on offer: a stock at the shelf's right end; where columns are asked for, one waiting under
 *  each of them instead, a short way from its beads. */
const stocks = (s: S, t: Trays): { piece: string; at: Rect }[] => (stacked(s)
  ? s.ask.map((p) => ({ piece: `stock${p}`, at: { x: t.x(p) + (t.w - FRAME.w - 6) / 2, y: H - FRAME.h - 6, w: FRAME.w + 6, h: FRAME.h + 6 } }))
  : [{ piece: "stock", at: stock(t) }]);
/** A bag's place before it is poured. */
function bagAt(s: S, k: number): Rect {
  const t = trays(s), b = bags(s)[k];
  return stacked(s) ? { x: t.x(b.i) + (t.w - BAG.w) / 2, y: 52, w: BAG.w, h: BAG.h } : { x: shelf(s).at[k], y: 0, w: BAG.w, h: BAG.h };
}

/** The second number as it stands on the shelf: its bags, and the point between them where it is written. */
function shelf(s: S) {
  let x = PLUS;
  const at: number[] = [];
  let dot: number | undefined;
  for (const [k, b] of bags(s).entries()) {
    if (b.i === -1) { dot = x; x += DOT; }
    at[k] = x;
    x += BAG.pitch;
  }
  if (s.b === undefined) x += 150;
  if (dot === undefined && needsPoint(s)) { dot = x; x += DOT; }
  return { at, dot, zone: { x: 0, y: 0, w: Math.max(x, 180), h: SHELF } };
}

// ---- the sum -------------------------------------------------------------------------------------------------------
/** The places whose square has a figure. Until the sum is complete: the trays that hold beads, and those the player has
 *  emptied. Once it is, every place of the number, so that the zeros inside it stand: from the highest tray holding a
 *  bead down to the ones, and past the point as far as the player has had anything to do. */
function read(s: S): number[] {
  if (s.ask.length) return [];
  const t = trays(s);
  const here = t.list.filter((p) => count(s, p) || s.touched.includes(p));
  if (!done(s)) return here;
  const used = t.list.filter((p) => count(s, p));
  const top = Math.max(used.length ? used[0] : 0, 0, s.point ?? 0);
  const bottom = Math.min(0, ...here, s.point ?? 0);
  return t.list.filter((p) => p <= top && p >= bottom);
}
/** The sum as a written number: what the squares read, one after another. */
function total(s: S): string {
  return read(s).map((p) => String(count(s, p)) + (p === s.point ? "." : "")).join("").replace(/\.$/, "");
}
const done = (s: S) =>
  s.a !== undefined && s.b !== undefined && bags(s).every((b, k) => b.d === "0" || k in s.poured) && (!needsPoint(s) || s.point !== undefined);

// ---- drops ---------------------------------------------------------------------------------------------------------
const without = (s: S, p: number, gone: Bead[]) => (s.beads[p] ?? []).filter((x) => !gone.includes(x));
const put = (s: S, p: number, more: Bead[], beads = s.beads): S["beads"] => ({ ...beads, [p]: [...(beads[p] ?? []), ...more] });
const touch = (s: S, ...ps: number[]) => [...new Set([...s.touched, ...ps])];

const loose = (s: S, p: number) => (s.beads[p] ?? []).filter((x) => x.frame === undefined);
const frames = (s: S, p: number) => [...new Set((s.beads[p] ?? []).flatMap((x) => (x.frame === undefined ? [] : [x.frame])))];
const bare = ({ frame: _, ...x }: Bead): Bead => x;
/** Whether the given ten above place p is still waiting there. */
const waits = (s: S, p: number) => !Object.values(s.beads).some((l) => l.some(function has(x): boolean { return x.given === p || !!x.ten?.some(has); }));

/** A poured bag's beads, while every one of them still lies loose in the tray it went to. */
function still(s: S, k: number): Bead[] | undefined {
  const mine = loose(s, s.poured[k]).filter((x) => x.bag === k);
  return mine.length === Number(bags(s)[k].d) ? mine : undefined;
}

function drops(s: S): Drop<S>[] {
  const t = trays(s), home = shelf(s).zone, out: Drop<S>[] = [];
  const work = { skill: "group40.1" };
  bags(s).forEach((b, k) => {
    if (b.d === "0") return;
    const piece = `bag${k}`, from = s.poured[k];
    if (from === undefined) {
      const fresh = Array.from({ length: Number(b.d) }, (_, j) => ({ id: `b${k}.${j}`, bag: k }));
      for (const p of t.list) out.push({ piece, step: work, zone: trayRect(t, p), to: { ...s, beads: put(s, p, fresh), poured: { ...s.poured, [k]: p }, touched: touch(s, p) } });
      return;
    }
    const mine = still(s, k);
    if (!mine) return;
    const left = { ...s.beads, [from]: without(s, from, mine) };
    for (const p of t.list) if (p !== from) out.push({ piece, step: work, zone: trayRect(t, p), to: { ...s, beads: put(s, p, mine, left), poured: { ...s.poured, [k]: p }, touched: touch(s, from, p) } });
    const { [k]: _, ...rest } = s.poured;
    out.push({ piece, step: "move", zone: stacked(s) ? bagAt(s, k) : home, to: { ...s, beads: left, poured: rest } });
  });
  for (const p of s.carried) {
    if (!waits(s, p)) continue;
    const ten: Bead = { id: `t${p}`, ten: [], given: p };
    for (const q of t.list) out.push({ piece: `g${p}`, step: work, zone: trayRect(t, q), to: { ...s, beads: put(s, q, [ten]), touched: touch(s, q) } });
  }
  for (const p of t.list) {
    const here = s.beads[p] ?? [], free = loose(s, p);
    // an empty frame laid on a heap takes ten of its beads, or all of them
    if (free.length) {
      const taken = free.slice(0, 10);
      const beads = { ...s.beads, [p]: here.map((x) => (taken.includes(x) ? { ...x, frame: s.carries } : x)) };
      for (const { piece } of stocks(s, t)) out.push({ piece, step: work, zone: trayRect(t, p), to: { ...s, beads, touched: touch(s, p), carries: s.carries + 1 } });
    }
    /** Take `gone` out of this tray and set them down in another: `whole`, as the one bead that stands for them. */
    const move = (piece: string, gone: Bead[], whole: boolean) => {
      const left = { ...s.beads, [p]: without(s, p, gone) };
      for (const q of t.list) {
        if (q === p) continue;
        // a bead set back where it came from is its ten again
        const there = whole ? [{ id: `c${s.carries}`, ten: gone.map(bare), from: p }] : gone.map(bare).flatMap((x) => (x.ten && x.from === q ? x.ten : [x]));
        out.push({ piece, step: work, zone: trayRect(t, q), to: { ...s, beads: put(s, q, there, left), touched: touch(s, p, q), carries: s.carries + 1 } });
      }
    };
    for (const f of frames(s, p)) {
      const held = here.filter((x) => x.frame === f);
      move(`f${f}`, held, held.length === 10);
      for (const { at } of stocks(s, t)) out.push({ piece: `f${f}`, step: "move", zone: at, to: { ...s, beads: { ...s.beads, [p]: here.map((x) => (x.frame === f ? bare(x) : x)) } } });
    }
    if (free.length > 1 || (free.length === 1 && !free[0].ten)) move(`l${p}`, free, false);
    // a carried bead can also be taken up by itself
    for (const x of free) if (x.ten) {
      move(x.id, [x], false);
      if (x.given !== undefined) out.push({ piece: x.id, step: "move", zone: ledge(s, t, x.given), to: { ...s, beads: { ...s.beads, [p]: without(s, p, [x]) } } });
    }
  }
  if (needsPoint(s)) {
    for (const g of t.list.slice(0, -1)) if (g !== s.point) out.push({ piece: "point", step: { skill: "sum.2" }, zone: gapRect(t, g), to: { ...s, point: g } });
    if (s.point !== undefined) out.push({ piece: "point", step: "move", zone: home, to: { ...s, point: undefined } });
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const CLOTH = { face: "#e3c38b", edge: "#8a6530" };

/** A bead; a carried ten has a ring. */
const pearl = (x: Bead, p: number): Svgx => (
  <g>
    {bead(place(p).line)}
    <g opacity={x.ten ? 1 : 0}>
      <circle r={15} fill={C.paper} opacity={0.01} />
      <circle r={6} fill="none" stroke={C.paper} strokeWidth={2.2} />
      <circle r={9.5} fill="none" stroke={C.ink} strokeWidth={1.5} />
    </g>
  </g>);
const hole = (j: number, stroke: string): Svgx => <circle transform={translate((j % 5) * 20 + 10, j < 5 ? 30 : 10)} r={6.5} fill="none" stroke={stroke} strokeWidth={1.2} />;
/** A ten frame, with the beads it holds, from its top left. */
function frame(held: Bead[], p: number, ui: Ui): Svgx {
  return (
    <g>
      <rect transform={translate(1.5, 2.5)} width={FRAME.w} height={FRAME.h} rx={8} fill={C.ink} opacity={0.12} />
      <rect width={FRAME.w} height={FRAME.h} rx={8} fill={C.paper} stroke={WOOD.edge} strokeWidth={held.length === 10 ? 2.5 : 1.5} />
      <g>{Array.from({ length: 10 - held.length }, (_, n) => hole(held.length + n, C.line))}</g>
      {held.map((x, j) => (
        <g id={x.id} {...(ui.can(x.id) ? ui.piece(x.id) : { pointerEvents: "none" })} transform={translate((j % 5) * 20 + 10, j < 5 ? 30 : 10)}>{pearl(x, p)}</g>))}
    </g>);
}

function tray(s: S, t: Trays, p: number, ui: Ui): Svgx {
  const k = Math.min(1, (t.w - 4) / FRAME.w), left = t.x(p) + (t.w - FRAME.w * k) / 2, floor = TRAY_Y + TRAY_H - 4;
  const held = frames(s, p).map((f) => ({ f, beads: (s.beads[p] ?? []).filter((x) => x.frame === f) }));
  const free = loose(s, p), rows = Math.ceil(free.length / 5);
  const room = TRAY_H - 8 - held.length * PITCH, pitch = Math.min(ROW, room / Math.max(1, rows));
  const above = floor - held.length * PITCH;
  return (
    <g id={`tray${p}`}>
      <g transform={translate(t.x(p), TRAY_Y)}>
        <rect width={t.w} height={TRAY_H} rx={12} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
        <rect transform={translate(3, 3)} width={t.w - 6} height={TRAY_H - 6} rx={9} fill={WOOD.floor} />
      </g>
      {held.map(({ f, beads }, n) => <g {...ui.piece(`f${f}`)} transform={`${translate(left, floor - (n + 1) * PITCH + 1)} scale(${k})`}>{frame(beads, p, ui)}</g>)}
      {free.length ? (
        <g {...ui.piece(`l${p}`)} transform={`${translate(left, above - rows * pitch)} scale(${k})`}>
          <rect width={FRAME.w} height={rows * pitch} rx={9} fill={C.paper} opacity={0.01} />
          {free.map((x, j) => (
            <g id={x.id} {...(x.ten && ui.can(x.id) ? ui.piece(x.id) : {})}
              transform={translate((j % 5) * 20 + 10, rows * pitch - (Math.floor(j / 5) + 0.5) * pitch)}>{pearl(x, p)}</g>))}
        </g>) : null}
    </g>);
}

/** A digit of the second number in its bag; once poured, the emptied bag, which still shows what it held. */
function bag(d: string, poured: boolean): Svgx {
  const sack = "M13 11 C5 17 0 27 0 40 C0 52 6 56 20 56 C34 56 40 52 40 40 C40 27 35 17 27 11 L31 2 Q25 5 20 1 Q15 5 9 2 Z";
  return (
    <g>
      <path d={sack} fill={poured ? C.paper : CLOTH.face} stroke={CLOTH.edge} strokeWidth={1.5} strokeDasharray={poured ? "4 4" : undefined} strokeOpacity={poured ? 0.7 : 1} />
      <rect transform={translate(11, 9)} width={18} height={4} rx={2} fill={CLOTH.edge} opacity={poured ? 0 : 1} />
      <g transform={translate(8, 20)} opacity={poured ? 0.45 : 1}>{digit(d, { w: 24, h: 31 })}</g>
    </g>);
}

const point = (r: number): Svgx => <circle r={r} fill={C.ink} />;
/** Where the point sits on its tile, from the top left of its bag. */
const DOT_AT = { x: 15, y: 43 };
/** The point in a narrow bag of its own, like the digits beside it; once set down, the emptied bag. */
function dotBag(poured: boolean): Svgx {
  const sack = "M9 11 C4 17 0 27 0 40 C0 52 4 56 15 56 C26 56 30 52 30 40 C30 27 26 17 21 11 L24 2 Q19 5 15 1 Q11 5 6 2 Z";
  return (
    <g>
      <path d={sack} fill={poured ? C.paper : CLOTH.face} stroke={CLOTH.edge} strokeWidth={1.5} strokeDasharray={poured ? "4 4" : undefined} strokeOpacity={poured ? 0.7 : 1} />
      <rect transform={translate(8, 9)} width={14} height={4} rx={2} fill={CLOTH.edge} opacity={poured ? 0 : 1} />
      <g transform={translate(5, 20)} opacity={poured ? 0.45 : 1}>{digit("", { w: 20, h: 31 })}</g>
    </g>);
}
/** The point as a piece: in its bag while it is loose, only the dot once it is down. The same elements both ways, so
 *  that it can glide from one to the other. Its origin is the dot. */
function movable(down: boolean): Svgx {
  return (
    <g>
      <circle r={14} fill={C.paper} opacity={0} />
      <g transform={translate(-DOT_AT.x, -DOT_AT.y)} opacity={down ? 0 : 1} pointerEvents={down ? "none" : undefined}>{dotBag(false)}</g>
      {point(5)}
    </g>);
}

/** The plus stands before the second number. */
const plusAt = (s: S) => (stacked(s) ? bagAt(s, 0).x - 24 : 11);

function draw(s: S, ui: Ui): Svgx {
  const t = trays(s), sh = shelf(s), shown = read(s);
  const middle = (p: number) => t.x(p) + t.w / 2;
  const figures = (p: number) => (shown.includes(p) ? String(count(s, p)) : "");
  const wide = (p: number) => (figures(p).length > 1 ? 24 + figures(p).length * 12 : DIGIT.w);
  const sumBox = shown.length ? { x: middle(shown[0]) - 30, w: middle(shown[shown.length - 1]) - middle(shown[0]) + 60 } : { x: 0, w: 0 };
  const aSlot = slotA(t);
  return (
    <g>
      {s.ask.map((p) => <g id={`ask${p}`}>{mark({ x: t.x(p) + 2, y: firstY(s), w: t.w - 4, h: TRAY_Y + TRAY_H - firstY(s) })}</g>)}
      {stocks(s, t).map(({ piece, at }) => (
        <g {...ui.piece(piece)} transform={translate(at.x + 3, at.y + 3)}>
          <g transform={translate(3, -3)}>{frame([], 0, ui)}</g>
          <g>{frame([], 0, ui)}</g>
        </g>))}
      {s.carried.map((p) => {
        const l = ledge(s, t, p);
        return (
          <g id={`ledge${p}`} transform={translate(l.x + l.w / 2, l.y + l.h / 2)}>
            <rect transform={translate(-l.w / 2, -l.h / 2)} width={l.w} height={l.h} rx={l.h / 2} fill="none" stroke={C.line} strokeDasharray="4 4" />
            {waits(s, p) ? <g {...ui.piece(`g${p}`)}>{oneMore()}</g> : null}
          </g>);
      })}
      {stacked(s) ? null : <rect id="plank" transform={translate(0, SHELF - 2)} width={sh.zone.w} height={3} rx={1.5} fill={WOOD.edge} />}
      <g id="plus" transform={translate(plusAt(s), stacked(s) ? 82 : 32)}>
        <path d="M-8 0H8M0 -8V8" stroke={C.ink} strokeWidth={3.5} strokeLinecap="round" />
      </g>
      {s.b === undefined ? <g id="slotB">{slot({ x: PLUS, y: 2, w: 140, h: 46 })}</g> : null}
      {bags(s).map((b, k) => {
        const at = bagAt(s, k);
        if (b.d === "0") return <g id={`bag${k}`} transform={translate(at.x + 8, at.y + 20)}>{digit("0", { w: 24, h: 31 })}</g>;
        return <g {...ui.piece(`bag${k}`)} transform={translate(at.x, at.y)}>{bag(b.d, k in s.poured)}</g>;
      })}
      {s.a === undefined
        ? <g id="slotA">{slot(aSlot)}</g>
        : places(s.a).map(({ d, i }) => <g id={`a${i}`} transform={translate(middle(i) - DIGIT.w / 2, firstY(s))}>{digit(d)}</g>)}
      {s.a?.includes(".") ? <g id="apoint" transform={translate(middle(0) + DIGIT.w / 2 + 6, FIRST_Y + DIGIT.h - 7)}>{point(5)}</g> : null}
      {t.list.map((p) => tray(s, t, p, ui))}
      {t.list.map((p) => (shown.includes(p) || s.ask.length ? null : (
        <g id={`blank${p}`} transform={translate(middle(p) - DIGIT.w / 2, SUM_Y)}>
          <rect width={DIGIT.w} height={DIGIT.h} rx={7} fill={C.slot} stroke={C.line} strokeWidth={1.5} />
        </g>)))}
      <g {...ui.piece("sum")}>
        <rect transform={translate(sumBox.x, SUM_Y - 2)} width={sumBox.w} height={DIGIT.h + 4} rx={11} fill={C.warmFill} stroke={C.warm} strokeWidth={1.5} opacity={ui.can("sum") ? 1 : 0} />
        {shown.map((p) => {
          const w = wide(p);
          return <g id={`s${p}`} pointerEvents="none" transform={translate(middle(p) - w / 2, SUM_Y)}>{digit(figures(p), { w, h: DIGIT.h })}</g>;
        })}
        {s.point !== undefined ? (
          <g {...ui.piece("point")} transform={translate(middle(s.point) + wide(s.point) / 2 + 6, SUM_Y + DIGIT.h - 7)}>
            {movable(true)}
          </g>) : null}
      </g>
      {s.point !== undefined ? (
        <g id="dotWas" transform={translate(sh.dot!, 0)}>
          {dotBag(true)}
          <circle transform={translate(DOT_AT.x, DOT_AT.y)} r={5} fill={C.ink} opacity={0.3} />
        </g>) : null}
      {needsPoint(s) && s.point === undefined ? <g {...ui.piece("point")} transform={translate(sh.dot! + DOT_AT.x, DOT_AT.y)}>{movable(false)}</g> : null}
    </g>);
}

const slotA = (t: Trays): Rect => {
  const w = Math.min(t.width, 3 * t.w + 2 * GAP);
  return { x: t.width - w, y: FIRST_Y, w, h: DIGIT.h };
};

function inlets(s: S): Inlet<S>[] {
  const t = trays(s), out: Inlet<S>[] = [];
  if (s.a === undefined || (s.carriedA && untouched(s))) {
    out.push({
      type: "number", zone: slotA(t),
      put: (v) => { const n = given(v); return n === undefined ? s : { ...s, a: n, carriedA: true, beads: lay(s.beads, n) }; },
    });
  }
  if (s.b === undefined || (s.carriedB && untouched(s))) {
    out.push({
      type: "number", zone: shelf(s).zone,
      put: (v) => { const n = given(v); return n === undefined ? s : { ...s, b: n, carriedB: true }; },
    });
  }
  return out;
}

export const addition: Kind<S> = {
  kind: "addition",
  name: "Add",
  skills: {
    "group40.1": "Pour a digit's bag or put a carried bead into a tray; lay a ten frame on a heap; carry a frame or beads to another tray.",
    "sum.1": "No drag of its own: the column work, column after column.",
    "sum.2": "Set the point down in a gap between the figures of the sum.",
  },
  start(g) {
    const a = given(g.a), b = given(g.b);
    const list = (v: unknown) => (Array.isArray(v) ? v.map(Number) : []);
    return { a, b, beads: a === undefined ? {} : lay({}, a), poured: {}, touched: [], carries: 0, ask: list(g.ask), carried: list(g.carried) };
  },
  size: (s) => ({ w: Math.max(trays(s).width, shelf(s).zone.w), h: H }),
  draw,
  drops,
  outlets: (s): Outlet[] => {
    if (s.ask.length) return trays(s).list.map((p) => ({ piece: `tray${p}`, type: "count", value: String(count(s, p)) }));
    return done(s) ? [{ piece: "sum", type: "number", value: total(s) }] : [];
  },
  inlets,
  card: (s) => `${s.a ?? "?"} + ${s.b ?? "?"}`.slice(0, 22),
  samples: [
    { a: "7", b: "8" }, { a: "99999", b: "99999" }, { a: "748", b: "395" }, { a: "58", b: "67" }, { a: "40007", b: "0" },
    { a: "748", b: "395", ask: [0, 2], carried: [2] }, { a: "99999", b: "99999", ask: [4], carried: [4, 0] },
    { a: "3.5", b: "12.75" }, { a: "99.99", b: "99.99" }, { a: "0.5", b: "0.5" }, { a: "12", b: "3.4" }, { a: "5" }, { b: "5" },
  ],
};
