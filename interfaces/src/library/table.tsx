// The table that components are put together on (interfaces/README.md, "One shared library", "Components are building
// blocks, not problems", "Built to be contained"). Subject-free.
//
// A component is a `Kind`: how one thing on the table looks and every drop its pieces can make. It has no goal and
// no answer. A table holds any number of components. A problem, a puzzle or a demonstration is a table with a
// starting state of its own.
//
// - A kind never writes drag code. It lists its drops as data (`drops`): the piece, the state the drop leaves, whose
//   step the drop is, and where the piece is let go. The table makes the drags from that list, so no move can be on
//   the screen without being recorded, and code can walk every move there is.
// - While a piece is carried, the screen stays as it was, and every place it could go is outlined alike. What the
//   drop leaves shows only once it is let go.
// - Components pass values to each other: a piece that is an `outlet` can be carried to any `inlet` of the same type
//   in another component. A component that is put away takes it on its card, whose line then shows it.
// - `scene` components stay in view at the top. The others are tools: one is open on the bench at a time, at full
//   size, and the rest are put away as cards that can be brought back. So what a component contains never shrinks.
// - A component can also hold another inside its own picture (`within`).

import { Children, cloneElement, isValidElement, type ReactElement, type ReactNode } from "react";
import { dots } from "./look";
import { renderStateReadOnly, translate, type Draggable, type DragSpecBuilder, type Svgx } from "dragology";

export type Value = unknown;
export type Givens = Record<string, Value>;
export type Rect = { x: number; y: number; w: number; h: number };
export type Size = { w: number; h: number };

/** Whose step a drop is: a skill's (`part`: one drag of a step that takes several), or nobody's ("move"), such as
 *  bringing earlier work back or carrying a value from one component to another. */
export type Step = { skill: string; part?: boolean } | "move";

/** One drop a piece can make. */
export type Drop<S> = {
  /** The piece dragged, by its id in the drawing. */
  piece: string;
  /** What the drop leaves. */
  to: S;
  step: Step;
  /** Where the piece is let go, in the component's own coordinates. The whole rectangle counts. A drop without a
   *  zone is a slide: the piece moves along the places it has in the drawings of its slides' `to` states, and those
   *  drawings show live while it is held. Use slides only where the live picture works nothing out for the player. */
  zone?: Rect;
  /** A slide between just two states, whose drawings blend into one another under the hand, rather than snap. */
  blend?: boolean;
};

/** A piece whose value can be carried into another component. It is one of the drawing's pieces. */
export type Outlet = { piece: string; type: string; value: Value; /** the skill that carrying it is a step of, if any */ skill?: string };
/** A place that takes a value carried from another component. */
export type Inlet<S> = { type: string; zone: Rect; put(v: Value): S; /** the skill that filling it is a step of, if any */ skill?: string };

/** What a drawing is given: `piece(id)` makes the props of a piece that can be dragged; spread them on its `<g>`. A
 *  piece with no drop in this state is drawn the same, only not draggable. `can(id)` says whether it can be dragged now: draw a grip, a frame or a
 *  handle for carrying a result off only when it can, since alone on the table a result has nowhere to go. */
export type Ui = { piece(id: string): Record<string, unknown>; can(id: string): boolean };

// eslint-disable-next-line @typescript-eslint/no-explicit-any
export type AnyKind = Kind<any>;
export interface Kind<S extends object = object> {
  kind: string;
  /** The skills it does, by id, each with the drag that is its step, in plain words. */
  skills: Record<string, string>;
  /** A few words for its card and its place on the tool rail. */
  name: string;
  /** Stays in view above the bench. */
  scene?: boolean;
  /** The kinds a player normally needs beside it, on the tool rail. */
  tools?: string[];
  /** The state it starts in. Every given may be missing: then its place is an empty inlet. Nothing the player has to
   *  work out is worked out. */
  start(givens: Givens): S;
  /** The room its drawing takes. It may depend on the values, not on how far the work has come. */
  size(s: S): Size;
  /** The drawing, from (0, 0) to its size. A pure function of the state. */
  draw(s: S, ui: Ui): Svgx;
  drops(s: S): Drop<S>[];
  outlets?(s: S): Outlet[];
  /** What plays out once the table has been submitted, as states shown one after another, the last one kept. None of
   *  them has a drop, so what it shows can't be used on the work it was made from. */
  submitted?(s: S): S[];
  inlets?(s: S): Inlet<S>[];
  /** The line on its card when it is put away. It repeats what was put in, never what came out. */
  card(s: S): string;
  /** Givens it must work on: usual ones, awkward ones, the smallest and the largest its skills take. */
  samples: Givens[];
}

export type Part = { id: string; kind: string; s: object; /** the outlets already carried off */ taken?: string[] };
/** One drop made: in which component, whose step, and which piece. */
export type Record_ = { part: string; kind: string; piece: string; step: Step };
export type Table = {
  parts: Part[];
  /** The tool open on the bench, by part id. */
  open?: string;
  /** The kinds on the tool rail. */
  tools: string[];
  log: Record_[];
  next: number;
  /** Only while a piece is carried. */
  held?: { zones: Rect[]; over: number };
};
export type Kinds = Record<string, AnyKind>;

/** A table with these components on it. A lone tool starts open. */
export function table(kinds: Kinds, parts: { kind: string; givens?: Givens }[], tools?: string[]): Table {
  const made = parts.map((p, i): Part => {
    const k = kinds[p.kind];
    if (!k) throw new Error(`no component ${p.kind}`);
    return { id: `p${i}`, kind: p.kind, s: k.start(p.givens ?? {}) };
  });
  const open = made.find((p) => !kinds[p.kind].scene)?.id;
  return {
    parts: made, tools: tools ?? [...new Set(parts.flatMap((p) => kinds[p.kind].tools ?? []))], log: [], next: made.length,
    ...(open ? { open } : {}),
  };
}

// ---- layout -----------------------------------------------------------------------------------------------------
/** The canvas, and what is left of it for the components. A kind fits in ROOM alone, a scene with tools in SCENE,
 *  and a tool in BENCH, so that everything is drawn at full size. */
export const CANVAS: Size = { w: 1040, h: 700 };
const RAIL = 104, SIDE = 136, GAP = 12;
export const ROOM: Size = { w: CANVAS.w - 2 * GAP, h: CANVAS.h - 2 * GAP };
export const SCENE: Size = { w: CANVAS.w - RAIL - SIDE - 2 * GAP, h: 260 };
export const BENCH: Size = { w: CANVAS.w - RAIL - SIDE - 2 * GAP, h: CANVAS.h - SCENE.h - 3 * GAP };

type Frame = { x: number; y: number };
type Layout = { frames: Record<string, Frame>; cards: { id: string; x: number; y: number }[]; rail: { kind: string; x: number; y: number }[]; bench?: Rect };
/** The strip at the left of a card or a tool that has the dots to take it by. */
const HOLD = 20;
const CARD = { w: SIDE - GAP }, ICON = { w: RAIL - GAP, h: 58 };

export function layout(kinds: Kinds, t: Table): Layout {
  const scenes = t.parts.filter((p) => kinds[p.kind].scene), rest = t.parts.filter((p) => !kinds[p.kind].scene);
  const busy = t.tools.length > 0 || rest.length > 1 || (rest.length > 0 && scenes.length > 0);
  const room: Rect = busy ? { x: RAIL + GAP, y: GAP, w: SCENE.w, h: ROOM.h } : { x: GAP, y: GAP, ...ROOM };
  const frames: Layout["frames"] = {};
  const sizes = scenes.map((p) => kinds[p.kind].size(p.s));
  const total = sizes.reduce((a, z) => a + z.w, 0) + GAP * Math.max(0, sizes.length - 1);
  const top = Math.max(0, ...sizes.map((z) => z.h));
  let x = room.x + (room.w - total) / 2;
  scenes.forEach((p, i) => { frames[p.id] = { x, y: busy ? room.y : room.y + (room.h - sizes[i].h) / 2 }; x += sizes[i].w + GAP; });
  const y0 = scenes.length ? room.y + top + GAP : room.y;
  const bench = { x: room.x, y: y0, w: room.w, h: CANVAS.h - GAP - y0 };
  const open = rest.find((p) => p.id === t.open);
  if (open) {
    const z = kinds[open.kind].size(open.s);
    frames[open.id] = { x: bench.x + (bench.w - z.w) / 2, y: bench.y + Math.max(0, (bench.h - z.h) / 2) };
  }
  const away = rest.filter((p) => p.id !== t.open);
  // each card is as tall as what it still gives; when they don't all fit, they lie over one another evenly
  const tall = away.map((p) => cardChips(kinds[p.kind], p).h + 8);
  const over = away.slice(0, -1).reduce((a, _, i) => a + tall[i], 0), last = tall.length ? tall[tall.length - 1] - 8 : 0;
  const squeeze = Math.min(1, (CANVAS.h - 2 * GAP - last) / Math.max(1, over));
  const cardY = away.map((_, i) => GAP + squeeze * tall.slice(0, i).reduce((a, h) => a + h, 0));
  return {
    frames, rail: t.tools.map((kind, i) => ({ kind, x: GAP, y: GAP + 24 + i * (ICON.h + 8) })),
    cards: away.map((p, i) => ({ id: p.id, x: CANVAS.w - SIDE, y: cardY[i] })),
    ...(busy ? { bench } : {}),
  };
}

// ---- every drop on the table --------------------------------------------------------------------------------------
/** A drop on the table: the piece's full id, what it leaves, and where it is let go, in canvas coordinates. */
export type TableDrop = { piece: string; to: Table; zone?: Rect; blend?: boolean };
const at = (r: Rect, f: Frame): Rect => ({ x: r.x + f.x, y: r.y + f.y, w: r.w, h: r.h });
const swap = (t: Table, id: string, s: object, more: Partial<Part> = {}): Part[] => t.parts.map((p) => (p.id === id ? { ...p, ...more, s } : p));

/** What a put-away component still offers: the pieces it can give, until one is carried off. */
const cardOutlets = (k: AnyKind, p: Part): Outlet[] => (k.outlets?.(p.s) ?? []).filter((o) => !p.taken?.includes(o.piece));

/** The written values on a put-away card, in rows, and the height of the card that holds them. */
function cardChips(k: AnyKind, p: Part) {
  const chips: { o: Outlet; x: number; y: number; w: number }[] = [];
  let x = HOLD, y = 26;
  for (const o of cardOutlets(k, p)) {
    if (typeof o.value !== "string") continue;
    const w = Math.max(26, 12 + o.value.length * 10);
    if (x > HOLD && x + w > CARD.w - 4) { x = HOLD; y += 30; }
    chips.push({ o, x, y, w });
    x += w + 4;
  }
  return { chips, h: y + 34 };
}

/** Where on a put-away card a value is let go for the `i`th of the `n` places it can go to there: the card is shared out
 *  among them in the order they are read, so its line says which is which. The card stays put away. */
function cardPlace(c: { x: number; y: number }, h: number, i: number, n: number): Rect {
  const across = Math.min(3, n), w = CARD.w / across, tall = h / Math.ceil(n / across);
  return { x: c.x + (i % across) * w, y: c.y + Math.floor(i / across) * tall, w, h: tall };
}

export function tableDrops(kinds: Kinds, t: Table): TableDrop[] {
  const lay = layout(kinds, t), out: TableDrop[] = [];
  const log = (part: Part, piece: string, step: Step) => [...t.log, { part: part.id, kind: part.kind, piece, step }];
  for (const p of t.parts) {
    const k = kinds[p.kind], f = lay.frames[p.id];
    if (f) for (const d of k.drops(p.s)) {
      out.push({ piece: `${p.id}.${d.piece}`, to: { ...t, parts: swap(t, p.id, d.to), log: log(p, d.piece, d.step) }, ...(d.zone ? { zone: at(d.zone, f) } : {}), ...(d.blend ? { blend: true } : {}) });
    }
    for (const o of f ? (k.outlets?.(p.s) ?? []) : cardOutlets(k, p)) for (const q of t.parts) {
      if (q.id === p.id) continue;
      const g = lay.frames[q.id], card = lay.cards.find((c) => c.id === q.id);
      const takes = (kinds[q.kind].inlets?.(q.s) ?? []).filter((n) => n.type === o.type);
      for (const [i, n] of takes.entries()) {
        const zone = g ? at(n.zone, g) : cardPlace(card!, cardChips(kinds[q.kind], q).h, i, takes.length);
        const skill = n.skill ?? o.skill;
        let parts = swap(t, q.id, n.put(o.value));
        // a tool whose result goes to a scene has done its work: it is put away by itself
        const done = !k.scene && kinds[q.kind].scene;
        if (!k.scene) parts = parts.map((r) => (r.id === p.id ? { ...r, taken: [...(r.taken ?? []), o.piece] } : r));
        out.push({ piece: f ? `${p.id}.${o.piece}` : `card-${p.id}.${o.piece}`, zone,
          to: { ...t, parts, open: done && t.open === p.id ? undefined : t.open, log: log(skill === o.skill && !n.skill ? p : q, o.piece, skill ? { skill } : "move") } });
      }
    }
  }
  if (lay.bench) {
    for (const r of lay.rail) {
      const id = `p${t.next}`, part: Part = { id, kind: r.kind, s: kinds[r.kind].start({}) };
      out.push({ piece: `tool-${r.kind}`, zone: lay.bench, to: { ...t, parts: [...t.parts, part], open: id, next: t.next + 1, log: log(part, "tool", "move") } });
    }
    for (const c of lay.cards) {
      const p = t.parts.find((q) => q.id === c.id)!;
      out.push({ piece: `card-${c.id}`, zone: lay.bench, to: { ...t, open: c.id, log: log(p, "card", "move") } });
    }
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const inside = (r: Rect, x: number, y: number, by = 0) => x >= r.x - by && x <= r.x + r.w + by && y >= r.y - by && y <= r.y + r.h + by;
/** The zone a point falls in: of those that hold it, the smallest; failing that, the nearest within a finger's width. */
export function zoneAt(zones: Rect[], x: number, y: number): number {
  let best = -1, size = Infinity;
  zones.forEach((z, i) => { if (inside(z, x, y) && z.w * z.h < size) { best = i; size = z.w * z.h; } });
  if (best >= 0) return best;
  let near = 24;
  zones.forEach((z, i) => {
    const d = Math.hypot(Math.max(z.x - x, 0, x - z.x - z.w), Math.max(z.y - y, 0, y - z.y - z.h));
    if (d < near) { best = i; near = d; }
  });
  return best;
}

/** The drag of a piece, from its drops. */
function drag(d: DragSpecBuilder<Table>, t: Table, drops: TableDrop[]) {
  const slides = drops.filter((x) => !x.zone);
  if (slides.length) { const all = [t, ...slides.map((x) => x.to)]; return slides.some((x) => x.blend) ? d.between(all) : d.closest(all); }
  const zones = drops.map((x) => x.zone!);
  return d.custom((ctx) => (frame) => {
    const over = zoneAt(zones, frame.pointer.x, frame.pointer.y);
    return {
      preview: () => renderStateReadOnly(ctx, { ...ctx.startState, held: { zones, over } }),
      dropState: over >= 0 ? drops[over].to : t, gap: 0, activePath: String(over),
    };
  }).withFloating();
}

const INK = "#0f172a", MUTED = "#64748b", LINE = "#cbd5e1";
/** The typeface of the table. Dragology lifts pieces out of their groups, so it is set on what holds the drawing. */
export const FONT = "Nunito, 'Segoe UI', Helvetica, Arial, sans-serif";

/** What a tool on the rail and a put-away component lie on, alike because both are carried to the bench: it stands
 *  proud of the table and has dots down its left edge, HOLD wide, to take it by. */
const plate = (w: number, h: number, fill = "#ffffff"): Svgx => (
  <g>
    <rect transform={translate(1, 3)} width={w} height={h} rx={10} fill={INK} opacity={0.18} />
    <rect width={w} height={h} rx={10} fill={fill} stroke={MUTED} strokeWidth={1.5} />
    <g transform={translate(10, h / 2)}>{dots(1, 4, MUTED)}</g>
  </g>);

/** The table as a dragology drawing. */
export function tableDraggable(kinds: Kinds): Draggable<Table> {
  return ({ state: t, d, draggedId }) => {
    const lay = layout(kinds, t);
    const by = new Map<string, TableDrop[]>();
    for (const x of tableDrops(kinds, t)) by.set(x.piece, [...(by.get(x.piece) ?? []), x]);
    const grab = (full: string, id = full): Record<string, unknown> => ({
      id,
      dragologyZIndex: draggedId === full ? "/2" : false,
      ...(by.has(full) && !t.held ? { dragologyOnDrag: () => drag(d, t, by.get(full)!), style: { cursor: "grab" } } : {}),
    });
    const els: ReactNode[] = [];
    if (lay.bench) els.push(<rect id="bench" transform={translate(lay.bench.x, lay.bench.y)} width={lay.bench.w} height={lay.bench.h} rx={14} fill="#f8fafc" stroke={LINE} strokeDasharray={t.open ? undefined : "7 6"} />);
    if (lay.bench && !t.open && (t.tools.length || lay.cards.length)) els.push(<text id="bench-hint" transform={translate(lay.bench.x + lay.bench.w / 2, lay.bench.y + lay.bench.h / 2)} textAnchor="middle" fontSize={16} fill={MUTED}>Drag a tool here.</text>);
    for (const p of t.parts) {
      const f = lay.frames[p.id];
      if (!f) continue;
      const body = kinds[p.kind].draw(p.s, { piece: (id) => grab(`${p.id}.${id}`, id), can: (id) => by.has(`${p.id}.${id}`) });
      els.push(<g id={p.id} transform={translate(f.x, f.y)}>{prefix(body, `${p.id}.`)}</g>);
    }
    for (const r of lay.rail) els.push(
      <g {...grab(`tool-${r.kind}`)} transform={translate(r.x, r.y)}>
        {plate(ICON.w, ICON.h)}
        {lines(kinds[r.kind].name, 11, (ICON.w + HOLD) / 2, ICON.h / 2, INK, 13)}
      </g>);
    for (const c of lay.cards) {
      const p = t.parts.find((q) => q.id === c.id)!, k = kinds[p.kind];
      const { chips, h } = cardChips(k, p);
      els.push(
        <g {...grab(`card-${c.id}`)} transform={translate(c.x, c.y)}>
          {plate(CARD.w, h, p.taken?.length && !chips.length ? "#f1f5f9" : undefined)}
          <text transform={translate(HOLD, 20)} fontSize={Math.min(16, (CARD.w - HOLD - 4) / (0.56 * Math.max(1, k.card(p.s).length)))} fontWeight={600} fill={INK}>{k.card(p.s)}</text>
          {chips.map(({ o, x, y, w }) => (
            <g {...grab(`card-${p.id}.${o.piece}`)} transform={translate(x, y)}>
              <rect width={w} height={26} rx={6} fill="#fef3c7" stroke="#b45309" />
              <text transform={translate(6, 19)} fontSize={16} fill={INK}>{String(o.value)}</text>
            </g>))}
        </g>);
    }
    if (t.held) els.push(
      <g id="zones" dragologyZIndex="/1" pointerEvents="none">
        {t.held.zones.map((z, i) => (
          <rect transform={translate(z.x, z.y)} width={z.w} height={z.h} rx={8} fill={i === t.held!.over ? "#2563eb" : "none"} fillOpacity={0.12}
            stroke="#2563eb" strokeOpacity={i === t.held!.over ? 0.9 : 0.35} strokeWidth={i === t.held!.over ? 2.5 : 1.5} strokeDasharray={i === t.held!.over ? undefined : "5 5"} />))}
      </g>);
    return <g style={{ userSelect: "none" }}>{els}</g>;
  };
}

/** A few words centred on (x, y), broken into lines of at most `per` letters. */
export function lines(text: string, per: number, x: number, y: number, fill = INK, size = 14): Svgx {
  const out: string[] = [];
  for (const w of text.split(" ")) {
    if (out.length && (out[out.length - 1] + " " + w).length <= per) out[out.length - 1] += " " + w;
    else out.push(w);
  }
  const lh = size * 1.2;
  return <g>{out.map((l, i) => <text transform={translate(x, y + (i - (out.length - 1) / 2) * lh + size * 0.35)} textAnchor="middle" fontSize={size} fill={fill}>{l}</text>)}</g>;
}

const REF = /url\(#([^)]+)\)/g;
/** The same drawing with every id, and every reference to one, starting with `pre`. */
export function prefix(node: ReactNode, pre: string): ReactNode {
  if (Array.isArray(node)) return node.map((n) => prefix(n, pre));
  if (!isValidElement(node)) return node;
  const props = node.props as Record<string, unknown>, next: Record<string, unknown> = {};
  for (const [k, v] of Object.entries(props)) {
    if (k === "children" || typeof v !== "string") continue;
    if (k === "id") next.id = pre + v;
    else if (k === "href" && v.startsWith("#")) next[k] = "#" + pre + v.slice(1);
    else if (v.includes("url(#")) next[k] = v.replace(REF, (_m, r) => `url(#${pre}${r})`);
  }
  const kids = props.children;
  const kid = kids === undefined ? undefined : !Array.isArray(kids) && Children.count(kids) === 1 ? prefix(kids as ReactNode, pre) : Children.map(kids as ReactNode, (c) => prefix(c, pre));
  return kid === undefined ? cloneElement(node as ReactElement, next) : cloneElement(node as ReactElement, next, kid);
}

// ---- one component inside another --------------------------------------------------------------------------------
/** A component held inside another's picture at (x, y), its state kept in the holder's: draw it with `draw`, and add
 *  `drops` to the holder's own. `key` names it within the holder; `put` makes the holder's state from its new one.
 *  Its outlets come back with the piece ids they have in the holder's drawing, so the holder can give them drops of
 *  its own; `zones` are where its inlets are in the holder's picture. */
export function within<S, I extends object>(k: Kind<I>, inner: I, key: string, where: { x: number; y: number }, put: (i: I) => S) {
  return {
    draw: (ui: Ui): Svgx => (
      <g id={key} transform={translate(where.x, where.y)}>
        {prefix(k.draw(inner, { piece: (id) => ({ ...ui.piece(`${key}.${id}`), id }), can: (id) => ui.can(`${key}.${id}`) }), `${key}.`)}
      </g>),
    drops: k.drops(inner).map((d): Drop<S> => ({ piece: `${key}.${d.piece}`, to: put(d.to), step: d.step, ...(d.zone ? { zone: at(d.zone, where) } : {}), ...(d.blend ? { blend: true } : {}) })),
    outlets: (k.outlets?.(inner) ?? []).map((o): Outlet => ({ ...o, piece: `${key}.${o.piece}` })),
    inlets: (k.inlets?.(inner) ?? []).map((n): Inlet<S> => ({ ...n, zone: at(n.zone, where), put: (v) => put(n.put(v)) })),
  };
}
