// The chalkboard. What is written on it turns into type, and is changed by writing on it: over a sign, between two, or
// through one to remove it. The board does no working out. It has two uses:
//
// - `pose` writes a problem on it and puts the answer box there, a component that hands in one number: one written inside
//   it, or one its clip is dragged onto. Where the problem has slots of its own, or numbers to ring, those are handed in
//   instead. A drawing may bring a second probe, for shapes (probe.ts), and a problem one for amounts
//   (bench.ts). Everything else on the board is the player's own, and is never judged.
// - `walk` lays out the squares of a problem's solution (problem.ts). The step in hand opens some of them, and the walk
//   goes on once each holds its right sign.
//
// It draws itself into one <svg> and says when anything changed; whatever is around it (Board.tsx) shows the rest.
import { ASKED, bh, both, box as boxOf, bw, cx, cy, digit, len, signs, straight, type Box, type Point, type Sign, type Stroke } from "./read";
import { ShapeProbe, type At, type Held, type Piece } from "./probe";
import * as bench from "./bench";
import type { Figure, Posed, Row, Walk } from "./problem";

/** One sign of type. The strokes it was read from are kept for a moment, since a late stroke may finish it. */
type Tok = { c: string; at?: number; ink?: Stroke[]; size?: [number, number] };
/** A row of signs in cells of one width, so that rows under each other keep their columns. */
type Line = { id: number; t: Tok[]; x: number; y: number; z: number; fixed?: boolean };
type Cell = { L: Line; i: number; q: Tok; c: string; z: number; B: Box };
type Num = { s: string; B: Box; l: number; k: number };
type Spot = { x: number; y: number };
/** Where the answer box's clip is: on the k-th number of line l, or lying somewhere. */
type Clip = { l: number; k: number } | Spot;
type Marks = { lines: Line[]; drawn: Stroke[]; ink: Stroke[]; box?: Spot; clip?: Clip; rings?: number[]; /** What the shape probe has laid on the drawing. */ pieces?: Piece[]; /** What is on the bench, and how far above the foot of the board it was put. */ bench?: bench.Groups; up?: number; next: number };
type Fraction = { top: Num; bottom: Num; whole?: Num };
type Square = { x: number; y: number; w: number; h: number; c: string; row: Row; mine?: boolean; miss: number };
type Walking = { walk: Walk; q: Record<string, Square>; at: number; mine?: string; x1: number; w: number; h: number; /** Where a bench beside the squares starts. */ side?: number };
type Drag = { kind: "ink"; s: Stroke } | { kind: "rub" } | { kind: "clip"; from: Point; lift: number; moved: boolean } | { kind: "box"; off: Point } | { kind: "answer" } | { kind: "piece"; held: Held }
  | { kind: "pull"; at: Spot; lift: number } | { kind: "bench"; from: number; up: number } | { kind: "bit"; s: bench.Shown; from: Point; by: Point };

export type Tool = "chalk" | "rubber";

/** Type size, and a cell's width in it. */
const Z = 44, CELL = 0.62;
/** How long the hand rests before ink is read, and how long a sign can still be finished by a late stroke. */
const REST = 1100, LATE = 4500;
const BOX = { w: 190, h: 132 }, WINDOW = { x: 12, y: 12, w: 166, h: 62 }, HOME = { x: 28, y: 103 }, PRESS = { x: 52, y: 82, w: 126, h: 42 };
/** The answer box of a problem with slots or rings: only its button. */
const PLATE = { w: 146, h: 62 };
const SLOT = "▢";
const SQUARE = 1.09, SMALL = 0.8;
/** Room for a letter of what is written beside the squares. */
const LETTER = 13;
const CHALK = "#f4f1e6", GIVEN = "#ffe9a8", PALE = "#a9c0b5", WRONG = "#ff8a7a";

const isDigit = (c: string) => c.length === 1 && c >= "0" && c <= "9";
const apart = (a: number, z: number) => Math.max(0, z - a);
const far = (B: Box, x: number, y: number) => Math.hypot(Math.max(B[0] - x, 0, x - B[2]), Math.max(B[1] - y, 0, y - B[3]));
const width = (L: Line) => L.t.length * L.z * CELL;
const cellsOf = (L: Line): Cell[] => L.t.map((q, i) => {
  const c = L.z * CELL, x = L.x + i * c;
  return { L, i, q, c: q.c, z: L.z, B: [x, L.y - L.z * 0.42, x + c, L.y + L.z * 0.42] };
});
/** The numbers of a line, in order. `point`: whether they can have a decimal point. */
function numbers(L: Line, point = false): Num[] {
  const out: Num[] = [];
  let run: Cell[] = [];
  const end = () => {
    if (run.length) out.push({ s: run.map((z) => z.c).join(""), B: both(run.map((z) => z.B)), l: L.id, k: out.length });
    run = [];
  };
  for (const z of cellsOf(L)) isDigit(z.c) || (point && z.c === ".") ? run.push(z) : end();
  end();
  return out;
}

const safe = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
const path = (s: Stroke) => "M" + s.map((p) => p.map((v) => v.toFixed(1)).join(" ")).join("L") + (s.length === 1 ? "h.1" : "");
const chalkOf = (s: Stroke, colour: string) => `<path d="${path(s)}" fill="none" stroke="${colour}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>`;
const rect = (x: number, y: number, w: number, h: number, fill: string, r = 6, more = "") => `<rect x="${x}" y="${y}" width="${Math.max(0, w)}" height="${Math.max(0, h)}" rx="${r}" fill="${fill}" ${more}/>`;
const label = (x: number, y: number, s: string, size = 15, fill = "#fff", anchor = "middle") => `<text class="board-label" x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="${anchor}">${safe(s)}</text>`;
const type = (x: number, y: number, s: string, size: number, fill: string, anchor = "middle", more = "") => `<text class="board-type${more}" x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="${anchor}">${safe(s)}</text>`;

export class Board {
  tool: Tool = "chalk";
  /** What was handed in, once Answer is pressed, and how it turned out. The board is still from then on. */
  result?: { text: string; ok: boolean };
  private w = 390;
  private h = 480;
  private m: Marks = { lines: [], drawn: [], ink: [], next: 1 };
  private past: string[] = [];
  private before = "";
  private going?: Walking;
  private posed: Posed = { board: [] };
  /** The slots of the problem, and the lines of its fractions, left to right and down. */
  private slots: Box[] = [];
  private bars: Box[] = [];
  private drag?: Drag;
  private timer?: ReturnType<typeof setTimeout>;
  private readonly seen: ResizeObserver;
  private readonly off = new AbortController();

  /** `onAnswer` hands over the number in the answer box when Answer is pressed; what it returns lights the lamp. */
  constructor(private readonly svg: SVGSVGElement, private readonly onChange: () => void, private readonly onAnswer: (text: string) => boolean) {
    const on = { signal: this.off.signal };
    svg.addEventListener("pointerdown", (e) => this.down(e), on);
    svg.addEventListener("pointermove", (e) => this.move(e), on);
    svg.addEventListener("pointerup", (e) => this.up(e), on);
    svg.addEventListener("pointercancel", () => this.cancel(), on);
    this.seen = new ResizeObserver(() => this.resize());
    this.seen.observe(svg);
  }
  close() { clearTimeout(this.timer); this.off.abort(); this.seen.disconnect(); }

  // ---- its two uses
  pose(posed: Posed) {
    this.size();
    this.posed = posed;
    this.going = undefined;
    this.result = undefined;
    this.past = [];
    this.svg.style.minHeight = "";
    this.m = { lines: [], drawn: [], ink: [], next: 1, box: this.boxPlace() };
    this.room();
    this.changed();
  }
  /** Writes the problem on a board that, where it has a bench, is high enough for three lanes on it to leave it in view. */
  private room() {
    let foot = this.writeProblem();
    for (let n = 0; this.posed.bench && n < 3 && foot + this.under > this.h; n++) {
      this.svg.style.minHeight = `${Math.ceil(foot + this.under) + 12}px`;
      this.size();
      if (this.m.box) this.m.box = this.boxPlace();
      this.m.lines = this.m.lines.filter((L) => !L.fixed);
      foot = this.writeProblem();
    }
  }
  walk(walk: Walk, mine?: string) {
    this.size();
    this.m = { lines: [], drawn: [], ink: [], next: 1 };
    this.past = [];
    this.posed = { board: [] };
    this.slots = [];
    this.bars = [];
    this.roomy(walk);
    this.going = { walk, ...this.layout(walk, mine), at: 0, mine };
    this.enter();
    this.changed();
  }

  /** The walk's step in hand; undefined once every one is made. */
  get step() { return this.going && this.going.walk.steps[this.going.at]; }
  get first() { return this.going?.at === 0; }
  get canUndo() { return !this.result && (this.past.length > 0 || this.m.ink.length > 0); }
  undo() {
    if (this.result) return;
    clearTimeout(this.timer);
    if (this.m.ink.length) this.m.ink.pop();
    else if (this.past.length) this.m = JSON.parse(this.past.pop()!) as Marks;
    if (this.m.ink.length) this.later();
    this.changed();
  }
  wipe() {
    if (this.result) return;
    clearTimeout(this.timer);
    this.before = this.snap();
    this.m.lines = this.m.lines.filter((L) => L.fixed);
    this.m.drawn = [];
    this.m.ink = [];
    this.m.clip = undefined;
    this.m.rings = undefined;
    this.m.pieces = undefined;
    this.m.bench = undefined;
    this.keep();
    this.changed();
  }
  take(tool: Tool) { this.settle(); this.tool = tool; this.changed(); }

  private changed() { this.draw(); this.onChange(); }
  private snap() { return JSON.stringify(this.m); }
  private keep() { if (this.snap() !== this.before) this.past.push(this.before); }

  // ---- its size
  private size() {
    if (this.svg.clientWidth) { this.w = this.svg.clientWidth; this.h = this.svg.clientHeight; }
    this.svg.setAttribute("viewBox", `0 0 ${this.w} ${this.h}`);
  }
  private resize() {
    const w = this.w, h = this.h;
    this.size();
    if (this.w === w && this.h === h) return;
    if (this.going) {
      const { walk, q: old, mine } = this.going;
      Object.assign(this.going, this.layout(walk, mine));
      for (const [k, z] of Object.entries(this.going.q)) if (old[k]) { z.c = old[k].c; z.miss = old[k].miss; }
    } else {
      if (this.m.box) this.m.box = this.boxPlace();
      const mine = this.m.lines.filter((L) => !L.fixed), slot = mine.map(this.slotOf);
      this.m.lines = mine;
      if (this.w !== w) this.svg.style.minHeight = "";
      this.room();
      mine.forEach((L, i) => (this.slots[slot[i]] ? this.seat(L, slot[i]) : this.fit(L, this.w - 8)));
    }
    this.draw();
  }
  /** Whether what is handed in stands in the problem itself. */
  private get own() { return !!this.posed.ring || this.posed.board.some((t) => t.includes(SLOT)); }
  private get plate() { return this.own ? PLATE : BOX; }
  private boxPlace = (): Spot => (this.posed.figure && !this.own ? { x: this.w - BOX.w - 8, y: this.h - BOX.h - 8 } : this.own ? { x: this.w - PLATE.w - 8, y: this.h - PLATE.h - 8 } : { x: this.w - BOX.w - 8, y: 8 });
  /** Returns how far down it goes. */
  private writeProblem(): number {
    const { figure } = this.posed, free = this.own || !!figure;
    let y = 34 + (figure ? ShapeProbe.room(figure).h * this.scaleOf(figure) : 0);
    this.slots = [];
    this.bars = [];
    for (const text of this.posed.board) {
      const parts = text.split(/(\{[^}]*\})/).filter(Boolean).map((t) => (t[0] === "{" ? t.slice(1, -1).split("/") : [t])), tall = parts.some((p) => p.length > 1);
      const wide = parts.reduce((a, p) => a + Math.max(...p.map((t) => t.length)) + (p.length > 1 ? 0.4 : 0), 0) * CELL * Z;
      // beside the answer box while it fits there at a readable size, and under it otherwise
      const beside = this.w - BOX.w - 24;
      if (!free && y < BOX.h + 20 && wide > (beside - 16) * 1.4) y = BOX.h + 44;
      const z = Z * Math.min(1, ((!free && y < BOX.h + 20 ? beside : this.w - 8) - 16) / wide), c = z * CELL;
      if (tall) y += z * 0.42;
      let x = 16;
      for (const p of parts) {
        if (p.length === 1) { this.given(p[0], x, y, z); x += p[0].length * c; continue; }
        const w = (Math.max(...p.map((t) => t.length)) + 0.4) * c;
        p.forEach((t, i) => this.given(t, x + (w - t.length * c) / 2, y + (i ? 0.52 : -0.52) * z, z));
        this.bars.push([x + c * 0.1, y - 1.5, x + w - c * 0.1, y + 1.5]);
        x += w;
      }
      y += z * (tall ? 2 : this.own ? 1.4 : 1.25);
    }
    return Math.max(0, ...this.m.lines.filter((L) => L.fixed).map((L) => L.y + L.z / 2));
  }
  /** A figure takes the board's width, and leaves nearly half its height for writing. */
  private readonly scaleOf = (f: Figure) => { const { w, h } = ShapeProbe.room(f); return Math.min((this.w - 20) / w, (this.h * 0.52) / h); };
  /** Where a place in a figure is on the board. */
  private readonly placed = (f: Figure, [x, y]: At): Point => { const k = this.scaleOf(f), room = ShapeProbe.room(f); return [10 + (x - room.x) * k, 8 + (y - room.y) * k]; };
  /** The shape probe, where the drawing on the board comes with it, and where a place on the board is in the drawing. */
  private get probing() {
    const f = this.posed.figure ?? this.going?.walk.figure;
    if (!f?.probe) return undefined;
    const k = this.scaleOf(f), [x0, y0] = this.placed(f, [0, 0]);
    return { probe: new ShapeProbe(f), k, x0, y0, to: ([x, y]: Point): At => [(x - x0) / k, (y - y0) / k] };
  }
  private drawProbe(): string {
    const p = this.probing;
    return p ? `<g transform="translate(${p.x0} ${p.y0}) scale(${p.k})">${p.probe.draw(this.m.pieces ?? [])}</g>` : "";
  }
  private drawFigure(f: Figure): string {
    const k = this.scaleOf(f), at = (p: At) => this.placed(f, p).map((v) => v.toFixed(1)).join(" ");
    return f.marks.map((m) => ("text" in m ? type(this.placed(f, m.at)[0], this.placed(f, m.at)[1] + m.size * k * 0.33, m.text, m.size * k, GIVEN)
      : `<path d="M${m.path.map(at).join("L")}${m.close ? "Z" : ""}" fill="none" stroke="${GIVEN}" stroke-width="${m.thin ? 1.2 : 3}" stroke-linecap="round" stroke-linejoin="round"${m.dash ? ' stroke-dasharray="7 7"' : ""}${m.thin ? ' opacity=".6"' : ""}/>`)).join("");
  }
  private given(text: string, x: number, y: number, z: number) {
    const L = this.addLine([...text].map((c) => ({ c: c === SLOT ? " " : c })), x, y, z), c = z * CELL;
    L.fixed = true;
    L.id = -this.m.lines.filter((M) => M.fixed).length; // the same each time the problem is written, for what is tied to it
    for (const m of text.matchAll(new RegExp(`${SLOT}+`, "g"))) this.slots.push([x + m.index * c, y - z * 0.48, x + (m.index + m[0].length) * c, y + z * 0.48]);
  }

  // ---- the bench
  /** The room that three lanes on the bench take, with the button under them. */
  private get under() { return bench.HEAD + 3 * bench.LANE + 24 + (this.own || this.posed.figure ? this.plate.h + 8 : 0); }
  private get benchOf() { return this.going ? this.going.walk.bench : this.posed.bench; }
  /** Beside the squares of a walk that is tall and narrow, and across the foot of the board otherwise. */
  private benchRoom(more = 0): bench.Rect {
    const g = this.going, { kind } = this.benchOf!, n = this.m.bench?.length ?? 0;
    if (g?.side) return { x: g.side, y: 44, w: this.w - g.side - 8, h: bench.high(kind, n, this.h * 0.5) };
    const h = bench.high(kind, n + more, this.h * 0.3), foot = this.h - 8 - (g ? 0 : this.m.up ?? (this.m.box && this.m.box.y > this.h / 2 && n ? this.plate.h + 8 : 0));
    return { x: 8, y: foot - h, w: this.w - 16, h };
  }
  /** The numbers under each other with a line between, and the whole number in front. */
  private fractions(): Fraction[] {
    const { m } = this, all = m.lines.flatMap(this.nums), signs = m.lines.flatMap(cellsOf).filter((z) => z.c !== " " && !isDigit(z.c));
    const free = this.benchOf?.kind === "glasses" ? [...m.drawn.map(boxOf).filter((B) => bw(B) > 12 && bh(B) < 14), ...m.lines.filter((L) => !L.fixed && L.t.every((q) => q.c === "−")).map((L): Box => [L.x, L.y - 2, L.x + width(L), L.y + 2])] : [];
    const drawn = [...this.bars, ...free].flatMap((B): Fraction[] => {
      const near = (up: boolean) => all.filter((n) => cx(n.B) > B[0] - 8 && cx(n.B) < B[2] + 8 && (up ? cy(n.B) < cy(B) : cy(n.B) > cy(B)) && Math.abs(cy(n.B) - cy(B)) < bh(n.B) * 1.1).sort((a, b) => Math.abs(cy(a.B) - cy(B)) - Math.abs(cy(b.B) - cy(B)))[0];
      const top = near(true), bottom = near(false);
      if (!top || !bottom) return [];
      const whole = all.filter((n) => n.B[2] <= B[0] + 4 && Math.abs(cy(n.B) - cy(B)) < bh(n.B) * 0.5 && B[0] - n.B[2] < bh(n.B) * 2
        && !signs.some((z) => cx(z.B) > n.B[2] - 2 && cx(z.B) < B[0] + 2 && Math.abs(cy(z.B) - cy(B)) < z.z * 0.5)).sort((a, b) => b.B[2] - a.B[2])[0];
      return [{ top, bottom, whole }];
    });
    const f = this.figureNumbers();
    return [...drawn, ...f.flatMap((top) => { const bottom = f.find((n) => Math.abs(cx(n.B) - cx(top.B)) < 1 && n.B[1] > top.B[1] && n.B[1] - top.B[1] < bh(top.B) * 1.6); return bottom ? [{ top, bottom }] : []; })];
  }
  private figureNumbers(): Num[] {
    const f = this.posed.figure, k = f ? this.scaleOf(f) : 1;
    return (f?.marks ?? []).flatMap((m, i) => {
      if (!("text" in m) || !/^\d+$/.test(m.text)) return [];
      const [x, y] = this.placed(f!, m.at), w = (m.text.length * m.size * k) / 3.6, h = (m.size * k) / 2;
      return [{ s: m.text, B: [x - w, y - h, x + w, y + h], l: 0, k: i }];
    });
  }
  /** Where on the board a strip or glass is tied, if that still holds a number, and the amount there. */
  private readonly amount = (i: bench.Item): bench.Amount | undefined => {
    const at = i.at;
    if (!at) return i.lay;
    const same = (n?: Num) => n?.l === at.l && n.k === at.k, L = this.m.lines.find((L) => L.id === at.l);
    const n = at.l ? L && this.nums(L)[at.k] : this.figureNumbers().find(same);
    if (!n) return undefined;
    const f = this.fractions().find((f) => same(f.top) || same(f.whole)), mine = !!L && !L.fixed;
    if (f) {
      if (!Number(f.bottom.s)) return undefined;
      const whole = same(f.whole) ? f.whole : undefined;
      return { v: Number(whole?.s ?? 0) + Number(f.top.s) / Number(f.bottom.s), s: `${whole ? `${whole.s} ` : ""}${f.top.s}/${f.bottom.s}`, bottom: Number(f.bottom.s), mine };
    }
    const units = this.posed.bench?.units;
    if (units) {
      const names = Object.keys(units), u = names[i.unit ?? names.indexOf(this.unitOf(n, L!))], [kind, size] = units[u];
      return { v: Number(n.s) * size, s: `${n.s} ${u}`, kind, mine };
    }
    const row = this.posed.bench?.rows && this.m.lines.filter((M) => M.fixed).sort((a, b) => Math.abs(a.y - L!.y) - Math.abs(b.y - L!.y))[0].id;
    return { v: Number(n.s), s: n.s, mine, kind: row || undefined, bottom: n.s.includes(".") ? 10 ** n.s.split(".")[1].length : undefined };
  };
  /** The unit a number is in: the word after it, or after its slot. Anywhere else, the smallest one asked about nearby. */
  private unitOf(n: Num, L: Line): string {
    const units = this.posed.bench!.units!, k = this.own ? this.slotOf(L) : -1, x = k >= 0 ? this.slots[k][2] : n.B[2];
    const after = (M: Line, x: number) => cellsOf(M).filter((z) => cx(z.B) > x).map((z) => z.c).join("").match(/^ *([A-Za-z]+)/)?.[1];
    const said = k >= 0 ? this.m.lines.filter((M) => M.fixed && Math.abs(M.y - cy(this.slots[k])) < 2).map((M) => after(M, x))[0] : L.fixed ? after(L, x) : undefined;
    if (said && units[said]) return said;
    const near = this.m.lines.filter((M) => M.fixed).sort((a, b) => Math.abs(a.y - L.y) - Math.abs(b.y - L.y)).flatMap((M) => cellsOf(M).map((z) => z.c).join("").match(/[A-Za-z]+/g) ?? []).find((u) => units[u])!;
    return Object.keys(units).filter((u) => units[u][0] === units[near][0]).sort((a, b) => units[a][1] - units[b][1])[0];
  }
  /** The number a clip lies on, and what of the board it takes in. A fraction's bottom stands for the fraction. */
  private clippedAt(x: number, y: number): { at: bench.Ref; B: Box } | undefined {
    const n = this.numberAt(x, y, this.figureNumbers());
    if (!n) return undefined;
    const same = (m?: Num) => m?.l === n.l && m.k === n.k, f = this.fractions().find((f) => same(f.top) || same(f.bottom) || same(f.whole));
    if (!f) return { at: { l: n.l, k: n.k }, B: n.B };
    const t = same(f.whole) ? f.whole! : f.top, B = both([...(same(f.whole) ? [f.whole!.B] : []), f.top.B, f.bottom.B]);
    return { at: { l: t.l, k: t.k }, B };
  }
  /** What was tied to a number that is gone goes too. */
  private tidy() {
    const gs = this.m.bench?.map((g) => g.filter((i) => this.amount(i))).filter((g) => g.length);
    this.m.bench = gs?.length ? gs : undefined;
  }
  private drawBench(): string {
    const b = this.benchOf;
    if (!b) return "";
    const d = this.drag, groups = this.m.bench ?? [], room = this.benchRoom(), lies = groups.length > 0, [first, then] = bench.HOW[b.kind];
    const held = d?.kind === "bit" ? { s: d.s, by: d.by as [number, number] } : undefined, on = bench.drawn(b.kind, groups, this.amount, room, held);
    if (this.going) return lies ? rect(room.x, room.y - 8, room.w, room.h + 8, "#182f29", 8) + on : "";
    const top = room.y - bench.HEAD, home = { x: room.x + 24, y: top + 20 }, hue = "#8ecbff", p = d?.kind === "pull" ? d.at : home, hit = d?.kind === "pull" ? this.clippedAt(p.x, p.y) : undefined;
    const say = !lies ? first : b.units ? "Tap a strip to change its unit" : then, wide = lies ? room.w : Math.min(room.w, this.w - 16 - (this.m.box && this.m.box.y > this.h / 2 ? this.plate.w + 8 : 0));
    const cut = say.length * 7.2 > wide - 50 ? say.indexOf(" ", say.length * 0.45) : -1, spare = d?.kind === "bit" && b.kind === "strips" ? bench.LANE : 0;
    return `<g data-k="bench">${rect(room.x, top, wide, bench.HEAD + room.h + spare, "#182f29", 10, 'stroke="#8d5a2b" stroke-width="3"')}${cut < 0 ? label(room.x + 46, top + 25, say, 13, "#e8dcc0", "start") : label(room.x + 46, top + 17, say.slice(0, cut), 13, "#e8dcc0", "start") + label(room.x + 46, top + 32, say.slice(cut + 1), 13, "#e8dcc0", "start")}</g>` + on
      + (hit ? rect(hit.B[0] - 3, hit.B[1] - 2, bw(hit.B) + 6, bh(hit.B) + 4, "none", 8, `stroke="${hue}" stroke-width="2.5" stroke-dasharray="5 4" pointer-events="none"`) : "")
      + (this.result ? "" : `<g data-k="pull"><circle cx="${p.x}" cy="${p.y}" r="22" fill="transparent"/><circle cx="${p.x}" cy="${p.y}" r="12" fill="${hue}" stroke="#fff" stroke-width="3"/><circle cx="${p.x}" cy="${p.y}" r="4" fill="#1c1c1c"/></g>`);
  }

  // ---- type
  private addLine(t: Tok[], x: number, y: number, z: number): Line {
    const L: Line = { id: this.m.next++, t, x, y, z };
    this.m.lines.push(L);
    return L;
  }
  /** A line too long for the board moves left, and then gets smaller. */
  private fit(L: Line, right: number) {
    if (L.x + width(L) > right) L.x = Math.max(10, right - width(L));
    if (L.x < 10) L.x = 10;
    if (L.x + width(L) > right) L.z *= (right - L.x) / width(L);
  }
  /** The windows that hold an answer: the slots, or else the answer box's own. */
  private windows(): Box[] {
    if (this.own || !this.m.box) return this.slots;
    const at = this.m.box;
    return [[at.x + WINDOW.x, at.y + WINDOW.y, at.x + WINDOW.x + WINDOW.w, at.y + WINDOW.y + WINDOW.h]];
  }
  /** Which window a place is in, or -1. */
  private readonly windowAt = (x: number, y: number) => this.windows().findIndex((W) => far(W, x, y) < 1);
  private readonly slotOf = (L: Line) => (L.fixed ? -1 : this.windowAt(L.x + width(L) / 2, L.y));
  private readonly inWindow = (L: Line) => this.slotOf(L) >= 0;
  /** The problem's numbers, which can be ringed. */
  private targets = (): Num[] => (this.posed.figure?.taps ? this.posed.figure.taps.map(({ id, box: B }, k): Num => {
    const f = this.posed.figure!;
    return { s: id, B: [...this.placed(f, [B[0], B[1]]), ...this.placed(f, [B[2], B[3]])], l: 0, k };
  }) : this.posed.ring ? this.m.lines.filter((L) => L.fixed).flatMap(this.nums) : []);
  /** What would be handed in now, if anything. */
  private answer(): string | undefined {
    if (this.posed.ring) { const n = this.targets(); return this.m.rings?.length ? this.m.rings.map((i) => n[i].s).join("|") : undefined; }
    if (!this.own) return this.held()?.s;
    const may = "0123456789" + (this.posed.signs ?? ""), lines = this.m.lines.map((L) => ({ L, k: this.slotOf(L) }));
    const in_ = this.slots.map((_, k) => lines.filter((l) => l.k === k).sort((a, b) => a.L.x - b.L.x).flatMap(({ L }) => L.t).map((q) => q.c).filter((c) => may.includes(c)).join(""));
    return (this.posed.spare ? in_.some(Boolean) : in_.every(Boolean)) ? in_.filter(Boolean).join("|") : undefined;
  }
  private readonly nums = (L: Line) => numbers(L, !!this.posed.signs?.includes("."));
  /** The number the answer box holds: the one its clip is on, or else the one written in it. */
  private held(): Num | undefined {
    const c = this.m.clip;
    if (c) {
      if ("l" in c) { const L = this.m.lines.find((L) => L.id === c.l); return L && this.nums(L)[c.k]; }
      return this.numberAt(c.x, c.y);
    }
    const inside = this.m.lines.filter(this.inWindow).flatMap(this.nums);
    return inside.length === 1 ? inside[0] : undefined;
  }
  private numberAt(x: number, y: number, more: Num[] = []): Num | undefined {
    let best: Num | undefined, least = 34;
    for (const n of [...this.m.lines.flatMap(this.nums), ...more]) { const d = far(n.B, x, y); if (d < least) { least = d; best = n; } }
    return best;
  }

  // ---- from ink to type
  private later() {
    clearTimeout(this.timer);
    this.timer = setTimeout(() => { if (this.drag) return this.later(); this.settle(); this.changed(); }, REST);
  }
  /** Turns the ink that has settled into type, or into a change of the type it was written on. */
  settle() {
    clearTimeout(this.timer);
    const { m } = this;
    if (!m.ink.length) return;
    if (this.going && this.settleWalk()) return;
    const was = this.snap(), now = Date.now(), gone = new Set<Tok>(), rest: Sign[] = [], rules: Sign[] = [];
    const tok = (q: Sign): Tok => ({
      c: q.c, at: now, size: [bw(q.B), bh(q.B)],
      ink: q.ss.map((s) => s.map(([x, y]): Point => [(x - q.B[0]) / bw(q.B), (y - q.B[1]) / bh(q.B)])),
    });
    const found = signs(m.ink, [...(this.posed.signs ?? "")].filter((c) => ASKED.includes(c)).join("")).sort((a, c) => a.B[0] - c.B[0]);
    m.ink = [];
    const typed = m.lines.filter((L) => !L.fixed).flatMap(cellsOf).filter((z) => z.c !== " ");
    for (const q of found) if (!this.onType(q, typed, gone, tok, now)) {
      // a long level stroke, or one right under type, is a line drawn under a sum
      const under = m.lines.flatMap(cellsOf).some((z) => z.c !== " " && cx(z.B) > q.B[0] - 8 && cx(z.B) < q.B[2] + 8 && q.B[1] - z.B[3] > -8 && q.B[1] - z.B[3] < 34);
      const level = [...typed.map((z) => z.B), ...found.filter((z) => z !== q && z.c).map((z) => z.B)].some((B) => Math.abs(cy(B) - cy(q.B)) < 16 && apart(B[2], q.B[0]) + apart(q.B[2], B[0]) < 60);
      if (q.c === "−" && (bw(q.B) > 62 || (under && !level))) { m.drawn.push(...q.ss); rules.push(q); }
      else if (q.c) rest.push(q);
      else m.drawn.push(...q.ss);
    }
    this.newLines(this.intoLines(rest, tok), tok);
    for (const L of m.lines) {
      L.t = L.t.filter((q) => !gone.has(q));
      while (L.t.length && L.t[L.t.length - 1].c === " ") L.t.pop();
      while (L.t[0]?.c === " ") { L.t.shift(); L.x += L.z * CELL; }
    }
    m.lines = m.lines.filter((L) => L.t.length);
    for (const L of [...m.lines]) if (!L.fixed && m.lines.includes(L)) {
      const k = this.slotOf(L);
      if (k >= 0) this.seat(L, k);
      else this.fit(L, this.w - 8);
    }
    // a line drawn under a row goes just under its type
    for (const q of rules) {
      const L = m.lines.filter((L) => L.y < cy(q.B) && cy(q.B) - L.y < Z * 0.9 && L.x < q.B[2] && L.x + width(L) > q.B[0]).sort((a, c) => c.y - a.y)[0];
      if (L) { const down = Math.max(0, L.y + L.z * 0.45 - cy(q.B)); for (const p of q.ss.flat()) p[1] += down; }
    }
    this.tidy();
    if (this.snap() !== was) this.past.push(was);
  }
  /** What is written in a window sits in the middle of it. */
  private seat(L: Line, k: number) {
    const W = this.windows()[k];
    if (this.own) { // one slot holds one line
      const more = this.m.lines.filter((M) => M !== L && this.slotOf(M) === k);
      L.t = [L, ...more].sort((a, b) => a.x - b.x).flatMap((M) => M.t).filter((q) => q.c !== " ");
      this.m.lines = this.m.lines.filter((M) => !more.includes(M));
    } else if (this.nums({ ...L, t: L.t.filter((q) => q.c !== " ") }).length === 1) L.t = L.t.filter((q) => q.c !== " "); // narrow 1s leave gaps, and it holds one number
    L.z = Math.min(this.own ? (W[3] - W[1]) / 0.96 : Z, (W[2] - W[0] - (this.own ? 2 : 12)) / (L.t.length * CELL));
    L.x = (W[0] + W[2] - width(L)) / 2;
    L.y = (W[1] + W[3]) / 2;
  }
  /** A sign written on type changes it: finishes it, strikes it out or takes its place. */
  private onType(q: Sign, typed: Cell[], gone: Set<Tok>, tok: (q: Sign) => Tok, now: number): boolean {
    const on = typed.filter((z) => !gone.has(z.q) && cx(z.B) > q.B[0] - 3 && cx(z.B) < q.B[2] + 3 && cy(z.B) > q.B[1] - z.z * 0.2 && cy(z.B) < q.B[3] + z.z * 0.2);
    if (!on.length) return false;
    const s = q.ss[0], one = q.ss.length === 1, line = one && straight(s);
    if (on.length === 1) {
      const a = on[0], fresh = !!a.q.at && now - a.q.at < LATE;
      if (a.c === "−" && q.flat && Math.abs(cy(q.B) - cy(a.B)) < a.z * 0.4) { a.q.c = "="; return true; }
      if ((a.c === "−" && line) || (a.c === "1" && q.flat && fresh)) { a.q.c = "+"; return true; }
      // a late second stroke finishes the digit it was written on
      if (one && fresh && a.q.ink && a.q.size && isDigit(a.c) && bw(q.B) < a.z && (line || q.c === "")) {
        const [w, h] = a.q.size, k = (a.z * 0.72) / h, X = cx(a.B) - (w * k) / 2, Y = cy(a.B) - (h * k) / 2;
        const d = digit([...a.q.ink.map((s) => s.map(([x, y]): Point => [X + x * w * k, Y + y * h * k])), s]);
        if (d.p > 0.7 && String(d.d) !== a.c && ["4", "5", "7"].includes(String(d.d))) { a.q.c = String(d.d); return true; }
      }
    }
    if ((one && len(s) > Math.hypot(bw(q.B), bh(q.B)) * 3.6) || (line && len(s) > on[0].z * 0.5 && q.c !== "1") || (line && on.length > 1)) {
      for (const z of on) gone.add(z.q);
      return true;
    }
    if (!q.c || q.c === ".") return false;
    const z = on.sort((u, v) => Math.abs(cx(u.B) - cx(q.B)) - Math.abs(cx(v.B) - cx(q.B)))[0];
    // something much larger than the sign, such as a ring around it, is not a sign in its place. Type is smaller than
    // most handwriting, so what isn't a ring is measured against how large the sign was written
    const large = Math.max(z.z * 1.6, q.c === "0" ? 0 : (z.q.size?.[1] ?? 0) * 1.6);
    if (Math.abs(cx(z.B) - cx(q.B)) >= z.z * 0.3 || bh(q.B) > large) return false;
    Object.assign(z.q, tok(q));
    return true;
  }
  /** Signs written before, between or after what a line already holds join it. Returns the others. */
  private intoLines(found: Sign[], tok: (q: Sign) => Tok): Sign[] {
    const plan: { q: Sign; L: Line }[] = [], fresh: Sign[] = [], at = (B: Box) => this.windowAt(cx(B), cy(B));
    for (const q of found) {
      let best: Line | undefined, least = 1e9;
      for (const L of this.m.lines) if (!L.fixed && this.slotOf(L) === at(q.B) && (bh(q.B) > (L.z > 30 ? 20 : 0) || "−=+×÷<>.".includes(q.c))) {
        const c = L.z * CELL, x0 = L.x, x1 = L.x + width(L), d = Math.max(x0 - q.B[2], q.B[0] - x1, 0);
        if (Math.abs(cy(q.B) - L.y) < L.z * 0.6 && q.B[2] > x0 - c * 1.6 && q.B[0] < x1 + c * 3.4 && d < least) { least = d; best = L; }
      }
      const p = plan[plan.length - 1];
      if (best) plan.push({ q, L: best });
      else if (p && this.slotOf(p.L) === at(q.B) && Math.abs(cy(q.B) - p.L.y) < p.L.z * 0.6 && q.B[0] - p.q.B[2] < 50) plan.push({ q, L: p.L });
      else fresh.push(q);
    }
    for (const L of new Set(plan.map((p) => p.L))) {
      const xs = cellsOf(L).map((z) => cx(z.B)), mine = plan.filter((p) => p.L === L), t: Tok[] = [];
      let k = 0, front = 0;
      L.t.forEach((q, i) => {
        while (k < mine.length && cx(mine[k].q.B) < xs[i]) { if (!i) front++; t.push(tok(mine[k++].q)); }
        t.push(q);
      });
      while (k < mine.length) t.push(tok(mine[k++].q));
      L.t = t;
      L.x -= front * L.z * CELL;
    }
    return fresh;
  }
  private newLines(fresh: Sign[], tok: (q: Sign) => Tok) {
    const { m } = this, rows: Sign[][] = [];
    for (const q of fresh) {
      const row = rows.find((w) => { const l = w[w.length - 1]; return this.windowAt(cx(l.B), cy(l.B)) === this.windowAt(cx(q.B), cy(q.B)) && Math.abs(cy(l.B) - cy(q.B)) < Math.max(bh(l.B), bh(q.B), 26) * (l.c === "." || q.c === "." ? 0.8 : 0.55) && q.B[0] - l.B[2] < Math.max(bh(l.B), 30) * 1.7; });
      row ? row.push(q) : rows.push([q]);
    }
    const middle = (a: number[]) => a.sort((x, y) => x - y)[a.length >> 1];
    for (const w of rows) {
      const h = middle(w.filter((q) => isDigit(q.c)).map((q) => bh(q.B))) ?? 34, y0 = cy(both(w.map((q) => q.B)));
      const gap = middle(w.slice(1).map((q, i) => cx(q.B) - cx(w[i].B))), own = Math.max(30, Math.min(58, gap === undefined ? h * 1.4 : gap / CELL));
      const near = m.lines.filter((L) => Math.abs(L.y - y0) < Z * 2.1 && L.z > 28).sort((a, b) => Math.abs(a.y - y0) - Math.abs(b.y - y0))[0];
      const z = h < 21 ? 24 : near && Math.abs(near.z - own) < near.z * 0.35 ? near.z : own, c = z * CELL, f = Math.min(1.1, (z * 0.72) / h), t: Tok[] = [];
      let off = 0;
      w.forEach((q, i) => {
        if (i) for (let j = Math.round(((q.B[0] - w[i - 1].B[2]) * f) / c - 0.75); j > 0; j--) t.push({ c: " " });
        off += cx(q.B) - (t.length + 0.5) * c;
        t.push(tok(q));
      });
      let x = w[0].B[0], y = y0;
      // under or over another line, signs fall into its columns
      const mean = off / w.length, beside = m.lines.filter((L) => !this.inWindow(L) && Math.abs(L.y - y) < Z * 2.1 && mean < L.x + width(L) + c * 1.5 && mean + t.length * c > L.x - c * 1.5).sort((a, b) => Math.abs(a.y - y) - Math.abs(b.y - y))[0];
      if (beside && this.windowAt(cx(both(w.map((q) => q.B))), y0) < 0) {
        const C = beside.z * CELL, least = ((z + beside.z) / 2) * 0.92;
        x = z === beside.z ? beside.x + Math.round((mean - beside.x) / C) * C : beside.x + (Math.round((mean + c / 2 - beside.x) / C - 0.5) + 0.5) * C - c / 2;
        if (Math.abs(y - beside.y) < least) y = beside.y + Math.sign(y - beside.y || 1) * least;
      }
      this.addLine(t, x, y, z);
    }
  }

  // ---- the walk
  private layout(walk: Walk, mine?: string): Pick<Walking, "q" | "x1" | "w" | "h" | "side"> {
    const under = mine !== undefined && walk.answer ? { id: "mine", gap: 0.15, label: "yours" } : undefined;
    const rows: Row[] = walk.rows.flatMap((r) => (r.id === walk.answer && under ? [r, under] : [r])), cols = Math.max(walk.cols, under ? mine!.length : 0);
    const high = walk.figure ? ShapeProbe.room(walk.figure).h * this.scaleOf(walk.figure) : 0, tall = rows.reduce((a, r) => a + (r.gap ?? 0) + (r.small ? SMALL : 1), 0), words = [...walk.rows.map((r) => r.label ?? ""), ...walk.steps.flatMap((s) => Object.values(s.show ?? {}))];
    const side = Math.max(0, ...words.map((s) => s.length)) * LETTER + 14, right = under ? 52 : 16;
    const lanes = new Set(walk.bench?.lay.map((l) => l.in)).size, beside = !!walk.bench && tall > 5 && cols <= 3, foot = walk.bench && !beside ? bench.high(walk.bench.kind, lanes, this.h * 0.3) + 8 : 0;
    const w = Math.min(this.w > 720 ? 60 : 44, (this.w - right - side - (beside ? 150 : 0)) / cols, (this.h - 96 - (walk.heads ? 14 : 0) - high - foot) / (tall * SQUARE)), h = w * SQUARE;
    const x1 = beside ? side + cols * w : Math.min(this.w - right, Math.max(side + cols * w, Math.min(this.w / 2, 200) + (cols * w) / 2)), q: Record<string, Square> = {};
    let y = (walk.heads ? 36 : 22) + high;
    for (const row of rows) {
      y += (row.gap ?? 0) * h;
      const tall = row.small ? h * SMALL : h;
      for (let i = 0; i < cols; i++) if (!row.only || row.only.includes(i)) {
        const k = row.id + i;
        q[k] = { x: x1 - (i + 1) * w, y, w, h: tall, c: (row === under ? [...mine!].reverse()[i] : walk.given[k]) ?? "", row, mine: row === under, miss: 0 };
      }
      y += tall;
    }
    return { q, x1, w, h, side: beside ? x1 + right + 6 : undefined };
  }
  /** With a bench under or beside its squares, a walk is as high as it takes for them to stay easy to write in. */
  private roomy(walk: Walk) {
    const f = walk.figure, room = f && ShapeProbe.room(f), tall = walk.rows.reduce((a, r) => a + (r.gap ?? 0) + (r.small ? SMALL : 1), 0), lanes = new Set(walk.bench?.lay.map((l) => l.in)).size;
    this.svg.style.minHeight = "";
    if (!walk.bench) return;
    const under = tall > 5 && walk.cols <= 3 ? 0 : bench.high(walk.bench.kind, lanes, lanes * bench.LANE) + 8;
    this.svg.style.minHeight = `${Math.ceil(96 + (walk.heads ? 14 : 0) + (room ? ((this.w - 20) * room.h) / room.w : 0) + under + tall * SQUARE * 32)}px`;
    this.size();
  }
  /** What a step empties and gives, before it is begun. */
  private enter() {
    const { q } = this.going!, st = this.step;
    for (const [k, z] of Object.entries(q)) if (st?.clear?.some((r) => z.row.id === r)) { z.c = st.set?.[k] ?? ""; z.miss = 0; }
    for (const [k, c] of Object.entries(st?.set ?? {})) if (q[k]) q[k].c = c;
    const { walk, at } = this.going!;
    for (const { after, in: to, ...lay } of walk.bench?.lay ?? []) if (after === at) {
      const all = (this.m.bench ??= []), g = all.find((o) => o.some((i) => i.in === to)), next = all.findIndex((o) => o[0].in! > to);
      g ? g.push({ lay, in: to }) : all.splice(next < 0 ? all.length : next, 0, [{ lay, in: to }]);
    }
  }
  private bottom() {
    const { q } = this.going!, st = this.step;
    return Math.max(...Object.values(q).filter((z) => this.visible(z.row, st)).map((z) => z.y + z.h));
  }
  private readonly visible = (r: Row, st = this.step) => !this.going!.walk.steps.some((s) => s.show?.[r.id] !== undefined) || st?.show?.[r.id] !== undefined;
  /** Whether everything written went into the squares. Rough work beside them is left for the board. */
  private settleWalk(): boolean {
    const { x1, w, walk, q } = this.going!, cols = Object.values(q).reduce((a, z) => Math.max(a, (x1 - z.x) / w), walk.cols), low = this.bottom() + this.going!.h * 0.4;
    const on = (z: Sign) => cx(z.B) > x1 - cols * w - w * 0.6 && cx(z.B) < x1 + w * 0.6 && cy(z.B) < low, found = signs(this.m.ink, [...new Set(walk.steps.flatMap((s) => s.open.map(([, v]) => v)))].filter((c) => ASKED.includes(c)).join(""));
    this.m.ink = found.filter((z) => !on(z)).flatMap((z) => z.ss);
    this.fill(found.filter(on));
    return !this.m.ink.length;
  }
  /** Puts signs into the open squares nearest to them. The walk goes on once every open square holds its right sign. A
   *  wrong one stays, in type, so the player sees what was read and can write over it. It counts for nothing else. */
  private fill(found: Sign[]) {
    const g = this.going!, st = this.step;
    if (!st) return;
    const open = new Map(st.open), done = Object.entries(g.q).filter(([k, z]) => z.c && !(open.has(k) && z.c !== open.get(k))).map(([, z]) => z);
    for (const s of found) {
      const X = cx(s.B), Y = cy(s.B);
      if (done.some((z) => X > z.x && X < z.x + z.w && Y > z.y && Y < z.y + z.h)) continue;
      let best: { z: Square; v: string } | undefined, least = g.w * 1.1;
      for (const [k, v] of open) { const z = g.q[k], d = Math.hypot(X - z.x - z.w / 2, Y - z.y - z.h / 2); if (z.c !== v && d <= least) { least = d; best = { z, v }; } }
      if (!best) continue;
      const { z, v } = best;
      if (!isDigit(v)) {
        // a sign of two strokes may come one stroke at a time, and after a few tries what isn't another sign is taken as it
        if (s.c === v || (z.c && "=×+".includes(v) && s.ss.length === 1 && straight(s.ss[0])) || (z.miss > 1 && !"<>=✓×".includes(s.c || " "))) z.c = v;
        else { z.c = s.c || "?"; z.miss++; }
        continue;
      }
      const d = digit(s.ss);
      // a digit that could well be the right one is taken as it, more readily after a few tries
      if (d.all[+v] > (z.miss > 1 ? 0.02 : 0.12)) z.c = v;
      else if (d.no <= 0.8) { z.c = String(d.d); z.miss++; }
    }
    while (this.step?.open.every(([k, v]) => g.q[k].c === v)) { g.at++; this.enter(); }
  }

  // ---- drawing
  private draw() {
    const { m } = this, now = Date.now(), live = this.drag?.kind === "ink" ? this.drag.s : undefined;
    const signsOf = (L: Line) => cellsOf(L).filter((z) => z.c !== " ").map((z) => type(cx(z.B), cy(z.B) + z.z * 0.33, z.c, z.z, L.fixed ? GIVEN : CHALK, "middle", z.q.at && now - z.q.at < 250 ? " new" : "")).join("");
    const inside = new Set(m.lines.filter(this.inWindow));
    this.svg.innerHTML = this.slots.map((B, k) => rect(B[0] + 1, B[1], B[2] - B[0] - 2, B[3] - B[1], "#10201b", 6, `data-k="slot" stroke="${this.result ? (this.result.ok ? "#38d27a" : "#ff5a4d") : "#d9b45a"}" stroke-width="2"`)).join("")
      + (this.posed.figure ? this.drawFigure(this.posed.figure) : "") + this.bars.map((B) => rect(B[0], B[1], B[2] - B[0], B[3] - B[1], GIVEN, 1)).join("") + this.drawRings() + m.drawn.map((s) => chalkOf(s, CHALK)).join("") + m.lines.filter((L) => !inside.has(L)).map(signsOf).join("")
      + (this.going ? this.drawWalk() : "") + this.drawProbe() + this.drawBench() + (m.box ? this.drawBox() : "") + [...inside].map(signsOf).join("") + (m.box && !this.own ? this.drawClip() : "")
      + m.ink.map((s) => chalkOf(s, "#bfe3ff")).join("") + `<g data-live="">${live ? chalkOf(live, CHALK) : ""}</g>`;
  }
  private drawRings(): string {
    const n = this.targets();
    return (this.m.rings ?? []).map((i) => {
      const B = n[i].B;
      if (this.posed.figure?.taps?.[i].x) return type(cx(B), cy(B) + bh(B) * 0.33, "×", bh(B), this.result ? (this.result.ok ? "#38d27a" : "#ff5a4d") : "#7fe0a7");
      return `<ellipse cx="${cx(B)}" cy="${cy(B)}" rx="${bw(B) / 2 + 9}" ry="${bh(B) / 2 + 3}" fill="none" stroke="${this.result ? (this.result.ok ? "#38d27a" : "#ff5a4d") : "#7fe0a7"}" stroke-width="4"/>`; }).join("");
  }
  private drawPlate(): string {
    const at = this.m.box!, r = this.result;
    return `<g data-k="box" transform="translate(${at.x} ${at.y})">` + rect(0, 0, PLATE.w, PLATE.h, "#8d5a2b", 12, 'stroke="#d9b45a" stroke-width="4"')
      + `<g data-k="answer">${rect(10, 10, PLATE.w - 20, PLATE.h - 20, r ? "#2f7df6" : this.answer() ? "#d63a2f" : "#7b6a5b", 10, 'stroke="#fff" stroke-width="2"')}${label(PLATE.w / 2, PLATE.h / 2 + 5, r ? (r.ok ? "Next" : "See how") : "Answer", 16)}</g></g>`;
  }
  private drawBox(): string {
    if (this.own) return this.drawPlate();
    const at = this.m.box!, held = this.held(), r = this.result, shown = held && this.m.clip ? held.s : "";
    return `<g data-k="box" transform="translate(${at.x} ${at.y})">`
      + rect(0, 0, BOX.w, BOX.h, "#8d5a2b", 12, 'stroke="#d9b45a" stroke-width="4"')
      + rect(WINDOW.x, WINDOW.y, WINDOW.w, WINDOW.h, "#10201b", 6, `data-k="window" stroke="${r ? (r.ok ? "#38d27a" : "#ff5a4d") : "#d9b45a"}" stroke-width="${r ? 5 : 2}"`)
      // a stroke that starts on these words is writing in the window, like one beside them
      + `<g pointer-events="none">` + (shown ? type(WINDOW.x + WINDOW.w / 2, WINDOW.y + 45, shown, Math.min(Z, (WINDOW.w - 12) / (shown.length * 0.5)), GIVEN) : held ? "" : label(WINDOW.x + WINDOW.w / 2, WINDOW.y + 36, "write it here", 14, "#6f8a7e")) + "</g>"
      + `<g data-k="answer">${rect(PRESS.x, PRESS.y, PRESS.w, PRESS.h, r ? "#2f7df6" : held ? "#d63a2f" : "#7b6a5b", 10, 'stroke="#fff" stroke-width="2"')}${label(PRESS.x + PRESS.w / 2, PRESS.y + 27, r ? (r.ok ? "Next" : "See how") : "Answer", 16)}</g></g>`;
  }
  private drawClip(): string {
    const at = this.m.box!, home = { x: at.x + HOME.x, y: at.y + HOME.y }, c = this.m.clip, on = c && this.held(), hue = "#7fe0a7";
    const p = !c ? home : on && "l" in c ? { x: on.B[2] + 4, y: on.B[1] + 2 } : "x" in c ? c : home;
    return (c ? `<g pointer-events="none"><circle cx="${home.x}" cy="${home.y}" r="6" fill="#1c1c1c" stroke="${hue}" stroke-width="3"/><path d="M${home.x} ${home.y}C${home.x} ${home.y + (p.y > home.y ? -20 : 20)} ${p.x + 14} ${p.y + 60} ${p.x} ${p.y}" fill="none" stroke="${hue}" stroke-width="4" stroke-linecap="round" opacity=".85"/>${on ? rect(on.B[0] - 3, on.B[1] - 2, on.B[2] - on.B[0] + 6, on.B[3] - on.B[1] + 4, "none", 8, `stroke="${hue}" stroke-width="2.5" stroke-dasharray="5 4"`) : ""}</g>` : "")
      + `<g data-k="clip"><circle cx="${p.x}" cy="${p.y}" r="22" fill="transparent"/><circle cx="${p.x}" cy="${p.y}" r="${on ? 9 : 13}" fill="${hue}" stroke="#fff" stroke-width="3"/><circle cx="${p.x}" cy="${p.y}" r="4" fill="#1c1c1c"/></g>`;
  }
  private drawWalk(): string {
    const { q, x1, w, h, walk } = this.going!, st = this.step, open = new Map(st?.open), look = new Set(st?.look);
    const shown = Object.entries(q).filter(([, z]) => this.visible(z.row)), low = this.bottom(), left = Math.min(...Object.values(q).map((z) => z.x));
    let o = walk.figure ? this.drawFigure(walk.figure) : "";
    if (st?.col !== undefined) {
      const col = shown.filter(([k, z]) => k === z.row.id + st.col && !z.mine && !walk.steps.some((s) => s.show?.[z.row.id] !== undefined)).map(([, z]) => z);
      const top = Math.min(...col.map((z) => z.y)), end = Math.max(...col.map((z) => z.y + z.h));
      o += rect(x1 - (st.col + 1) * w - 3, top - 3, w + 6, end - top + 6, "#ffd166", 10, 'opacity=".13"');
    }
    for (const [k, z] of shown) {
      const v = open.get(k), want = v !== undefined && z.c !== v, no = want && !!z.c;
      o += rect(z.x + 1.5, z.y + 1.5, z.w - 3, z.h - 3, want ? "#ffffff1f" : look.has(k) && z.c ? "#ffd16633" : "none", 5,
        no ? `stroke="${WRONG}" stroke-width="3"` : want ? 'stroke="#ffd166" stroke-width="2.5"' : `stroke="#cfe3d8" stroke-width="1" opacity="${z.mine ? 0.18 : 0.32}"`);
      if (z.c) o += type(z.x + z.w / 2, z.y + z.h * (z.row.small ? 0.8 : 0.83), z.c, (z.h * (z.row.small ? 0.83 : 0.96)) / Math.max(1, z.c.length * 0.62), no ? WRONG : z.mine ? PALE : z.row.given || walk.given[k] ? GIVEN : CHALK);
    }
    const rows = [...new Set(shown.map(([, z]) => z.row))];
    for (const r of rows) {
      const mine = shown.filter(([, z]) => z.row === r).map(([, z]) => z), a = mine[0], text = st?.show?.[r.id] ?? r.label, edge = Math.min(...mine.map((z) => z.x));
      if (r.line) o += `<path d="M${left - 6} ${a.y - 4}H${x1 + 6}" stroke="${CHALK}" stroke-width="4" stroke-linecap="round"/>`;
      if (text && a.mine) o += label(x1 + 8, a.y + a.h / 2 + 5, text, 14, PALE, "start");
      else if (text) o += type(edge - 8, a.y + a.h * 0.78, text, Math.min(28, h * 0.62), PALE, "end");
    }
    for (const [i, text] of walk.heads ?? []) o += label(x1 - (i + 0.5) * w, 26 + (walk.figure ? ShapeProbe.room(walk.figure).h * this.scaleOf(walk.figure) : 0), text, 14, PALE);
    const bad = st?.open.map(([k, v]) => ({ z: q[k], v })).find(({ z, v }) => z.c && z.c !== v);
    if (bad) o += label(left, low + 30, `I read ${bad.z.c}. That is not it.`, 17, "#ffb3a7", "start") + label(left, low + 54, bad.z.miss > 2 ? `Write ${bad.v} over it.` : "Write over it.", 17, "#ffb3a7", "start");
    return o;
  }

  // ---- hands
  private at(e: PointerEvent): Point {
    const m = this.svg.getScreenCTM()!;
    return [(e.clientX - m.e) / m.a, (e.clientY - m.f) / m.d];
  }
  private down(e: PointerEvent) {
    if (this.drag) return;
    const [x, y] = this.at(e), k = (e.target as Element).closest?.("[data-k]")?.getAttribute("data-k");
    if (this.result || (this.going && !this.step)) { if (this.result && k === "answer") this.onNext?.(); return; }
    e.preventDefault();
    this.svg.setPointerCapture(e.pointerId);
    clearTimeout(this.timer);
    const writes = !k || k === "window" || k === "slot";
    if ((!writes || this.tool === "rubber") && this.m.ink.length) { this.settle(); this.changed(); }
    this.before = this.snap();
    const probing = this.tool === "chalk" ? this.probing : undefined, held = probing?.probe.grab(this.m.pieces ?? [], probing.to([x, y]));
    // on a touch screen the clip is held above the finger, so that the finger doesn't hide what it is on
    if (k === "clip") this.drag = { kind: "clip", from: [x, y], lift: e.pointerType === "touch" ? 30 : 0, moved: false };
    else if (k === "answer") this.drag = { kind: "answer" };
    else if (k === "box") this.drag = { kind: "box", off: [x - this.m.box!.x, y - this.m.box!.y] };
    else if (k === "pull") this.drag = { kind: "pull", at: { x, y }, lift: e.pointerType === "touch" ? 30 : 0 };
    else if (k === "bench") this.drag = { kind: "bench", from: y, up: this.h - 8 - this.benchRoom().y - this.benchRoom().h };
    else if (k?.startsWith("bit:")) {
      const [g, i] = k.split(":").slice(1).map(Number), b = this.m.bench!;
      if (this.tool === "rubber" && !this.going) { this.m.bench = b.map((o, n) => (n === g ? o.filter((_, j) => j !== i && this.benchOf!.kind === "strips") : o)); this.tidy(); this.keep(); this.changed(); return; }
      this.drag = { kind: "bit", s: bench.places(this.benchOf!.kind, b, this.amount, this.benchRoom()).find((s) => s.g === g && s.i === i)!, from: [x, y], by: [0, 0] };
    }
    else if (!k && held) this.drag = { kind: "piece", held };
    else if (this.tool === "rubber" && !this.going) this.drag = { kind: "rub" };
    else { this.drag = { kind: "ink", s: [[x, y]] }; this.live(this.drag.s); }
  }
  /** Called when the button is pressed again after an answer. */
  onNext?: () => void;
  private live(s: Stroke) { const g = this.svg.querySelector("[data-live]"); if (g) g.innerHTML = chalkOf(s, CHALK); }
  private move(e: PointerEvent) {
    const d = this.drag, { m } = this;
    if (!d) return;
    const [x, y] = this.at(e);
    if (d.kind === "piece") { const p = this.probing!; m.pieces = p.probe.drag(m.pieces ?? [], d.held, p.to([x, y])); this.draw(); return; }
    if (d.kind === "ink") {
      const all = e.getCoalescedEvents?.() ?? [];
      for (const q of all.length ? all : [e]) { const p = this.at(q), l = d.s[d.s.length - 1]; if (Math.hypot(p[0] - l[0], p[1] - l[1]) > 1.8) d.s.push(p); }
      this.live(d.s);
    } else if (d.kind === "rub") { if (this.rub(x, y)) this.draw(); }
    else if (d.kind === "clip") {
      if (d.moved || Math.hypot(x - d.from[0], y - d.from[1]) > 5) { d.moved = true; m.clip = { x, y: y - d.lift }; this.draw(); }
    } else if (d.kind === "pull") { d.at = { x, y: y - d.lift }; this.draw(); }
    else if (d.kind === "bit") { d.by = [x - d.from[0], y - d.from[1]]; this.draw(); }
    else if (d.kind === "bench") {
      if (Math.abs(y - d.from) > 4 && !this.going) { m.up = Math.max(0, Math.min(this.h - 16 - bench.HEAD - this.benchRoom().h, d.up + d.from - y)); this.draw(); }
    } else if (d.kind === "box") {
      const to = { x: Math.max(0, Math.min(this.w - this.plate.w, x - d.off[0])), y: Math.max(0, Math.min(this.h - this.plate.h, y - d.off[1])) }, from = m.box!;
      if (!this.own) for (const L of m.lines.filter(this.inWindow)) { L.x += to.x - from.x; L.y += to.y - from.y; }
      m.box = to;
      this.draw();
    }
  }
  /** A tap on one of the problem's numbers, or a loop around it, rings it or takes its ring away. */
  private ring(s: Stroke): boolean {
    const B = boxOf(s), a = s[0], z = s[s.length - 1], size = Math.max(B[2] - B[0], B[3] - B[1]), tap = size < 12;
    if (!tap && Math.hypot(z[0] - a[0], z[1] - a[1]) > size * 0.45) return false;
    const on = this.targets().flatMap((n, i) => ((tap ? far(n.B, cx(B), cy(B)) < 8 : cx(n.B) > B[0] && cx(n.B) < B[2] && cy(n.B) > B[1] && cy(n.B) < B[3] && size > bw(n.B) * 0.7) ? [i] : []));
    if (tap && on.length > 1) { const all = this.targets(), d = (i: number) => Math.hypot(cx(all[i].B) - cx(B), cy(all[i].B) - cy(B)); on.sort((i, j) => d(i) - d(j)).length = 1; }
    if (on.length !== 1) return false;
    const had = this.m.rings ?? [], taps = this.posed.figure?.taps, col = taps?.[on[0]].col;
    if (taps && col !== undefined) {
      const up = taps.flatMap((t, i) => (t.col === col && t.box[1] >= taps[on[0]].box[1] ? [i] : [])), same = had.filter((i) => taps[i].col === col).length === up.length;
      this.m.rings = [...had.filter((i) => taps[i].col !== col), ...(same ? up.filter((i) => i !== on[0]) : up)].sort((x, y) => x - y);
      return true;
    }
    this.m.rings = had.includes(on[0]) ? had.filter((i) => i !== on[0]) : [...had, on[0]].sort((x, y) => x - y);
    return true;
  }
  private rub(x: number, y: number): boolean {
    const { m } = this, n = m.drawn.length;
    m.drawn = m.drawn.filter((s) => !s.some((p) => Math.hypot(p[0] - x, p[1] - y) < 15));
    let hit = m.drawn.length !== n;
    const p = this.probing, left = p && m.pieces ? p.probe.without(m.pieces, p.to([x, y])) : undefined;
    if (left && left.length < m.pieces!.length) { m.pieces = left; hit = true; }
    const ring = this.targets().findIndex((t) => far(t.B, x, y) < 1);
    if (m.rings?.includes(ring)) { m.rings = m.rings.filter((i) => i !== ring); hit = true; }
    for (const L of m.lines) if (!L.fixed) {
      const z = cellsOf(L).find((z) => z.c !== " " && far(z.B, x, y) < 1);
      if (!z) continue;
      hit = true;
      if (!z.i) { L.t.shift(); L.x += L.z * CELL; } else L.t.splice(z.i, 1, ...(z.i < L.t.length - 1 ? [{ c: " " }] : []));
    }
    if (hit) m.lines = m.lines.filter((L) => L.t.some((q) => q.c !== " "));
    return hit;
  }
  private up(e: PointerEvent) {
    const d = this.drag, { m } = this;
    this.drag = undefined;
    if (!d) return;
    if (d.kind === "ink" && this.ring(d.s)) { this.keep(); this.changed(); if (m.ink.length) this.later(); return; }
    if (d.kind === "ink") { m.ink.push(d.s); this.changed(); this.later(); return; }
    if (d.kind === "piece") { const p = this.probing!, left = p.probe.drop(m.pieces ?? [], d.held, p.to(this.at(e))); m.pieces = left.length ? left : undefined; }
    if (d.kind === "pull") { const on = this.clippedAt(d.at.x, d.at.y); if (on) m.bench = bench.laid(this.benchOf!.kind, m.bench ?? [], this.amount, on.at); }
    if (d.kind === "bit") {
      const units = Object.values(this.posed.bench?.units ?? {});
      if (Math.hypot(...d.by) < 6) { // a tap gives the strip, and those of the same number, the next unit
        const at = m.bench![d.s.g][d.s.i].at, was = units.findIndex(([kind, size]) => kind === d.s.a.kind && Math.abs(size * parseFloat(d.s.a.s) - d.s.a.v) < 1e-6 * d.s.a.v);
        if (at && units.length) for (const i of m.bench!.flat()) if (i.at?.l === at.l && i.at.k === at.k) { i.unit = (was + 1) % units.length; i.less = undefined; }
      } else m.bench = bench.dropped(this.benchOf!.kind, m.bench!, this.amount, this.benchRoom(), d.s, d.by as [number, number], this.at(e), !!this.going);
    }
    this.tidy();
    if (d.kind === "clip" && d.moved) {
      const [x, y] = this.at(e), on = this.held(), home = m.box!;
      m.clip = !on || (x > home.x && x < home.x + BOX.w && y > home.y && y < home.y + BOX.h) ? undefined : { l: on.l, k: on.k };
    }
    if (d.kind === "answer") {
      const text = this.answer(), k = document.elementFromPoint(e.clientX, e.clientY)?.closest("[data-k]")?.getAttribute("data-k");
      if (text && k === "answer") this.result = { text, ok: this.onAnswer(text) };
    }
    if (m.clip && !this.held()) m.clip = undefined;
    this.keep();
    this.changed();
  }
  private cancel() {
    if (!this.drag) return;
    this.drag = undefined;
    this.m = JSON.parse(this.before) as Marks;
    this.changed();
  }
}
