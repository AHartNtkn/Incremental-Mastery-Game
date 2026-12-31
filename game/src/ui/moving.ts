// What moves about the town: residents, animals and whatever they have with them. Each figure is a window onto a sheet
// of its drawings, put among the buildings at its depth, so that it passes behind what stands nearer. Nothing here
// knows what a figure is or why it moves.
//
// Drawing takes time, so a sheet is made a little at a time between frames, what is in view first, and is kept while
// it is in use. All of it stands outside React: the town's own elements never change because something walked past them.

import { useEffect, useRef, type RefObject } from "react";
import type { Picture } from "../life/draw";
import { lessMotion, type Frame } from "./motion";

/** Drawings a second. */
export const RATE = 12;
/** Something that puts figures in the town: lets so many seconds pass, and says what there is to see then. */
export type Mover = { pass: (seconds: number) => Figure[] };

/** Drawings that belong together, such as a loop's frames. The same key is always the same drawings. */
export type Strip = { key: string; w: number; h: number; foot: number; n: number; draw: (k: number) => Picture };
/** Something to show now: where its foot is in the town, and drawing `k` of its strip. `depth` is what it is sorted by,
 *  a plot's own y being its building's; one that lies on the ground is under everything that stands. */
export type Figure = {
  id: string; x: number; y: number; depth: number; ground?: boolean;
  strip: Strip; k: number;
  /** What to show while the strip is being drawn; without it, nothing. */
  until?: { strip: Strip; k: number };
  /** Out of sight, such as indoors: it fades. */
  gone?: boolean;
};

/** Pixels a sheet is wide at most, milliseconds of drawing between two frames, and pixels of sheets kept when not in use. */
const WIDE = 1024, SLICE = 6, KEEP = 12e6;
/** How far outside the view something still counts as in it. */
const MARGIN = 80;
const SVG = "http://www.w3.org/2000/svg";

type Sheet = { strip: Strip; across: number; w: number; h: number; cell: number[]; next: number; pictures: Picture[]; same: Map<number, number>; url?: string; image?: HTMLImageElement; used: number };

/** A number that two pictures share only when they are the same. */
function digest(p: Picture): number {
  let a = 2166136261, b = 5381;
  for (const v of new Uint32Array(p.data.buffer)) { a = Math.imul(a ^ v, 16777619); b = Math.imul(b, 33) ^ v ^ (v >>> 15); }
  return (a >>> 0) * 2097152 + ((b >>> 0) & 2097151);
}

/** The sheets, made as they are asked for. */
class Sheets {
  private all = new Map<string, Sheet>();
  private timer = 0;
  private turn = 0;
  private over = false;
  /** The strip's sheet once it is drawn; asking for it is what gets it drawn. */
  get(strip: Strip): Sheet | undefined {
    let s = this.all.get(strip.key);
    if (!s) this.all.set(strip.key, (s = { strip, across: 1, w: 0, h: 0, cell: [], next: 0, pictures: [], same: new Map(), used: 0 }));
    s.used = this.turn;
    if (!s.image && !this.timer) this.timer = window.setTimeout(this.work);
    return s.image ? s : undefined;
  }
  private work = () => {
    this.timer = 0;
    const until = performance.now() + SLICE;
    // what was asked for last is what is wanted now
    const s = [...this.all.values()].filter((x) => x.next < x.strip.n).sort((a, b) => b.used - a.used)[0];
    if (!s || this.over) return;
    while (s.next < s.strip.n && performance.now() < until) {
      const p = s.strip.draw(s.next++), key = digest(p);
      let at = s.same.get(key);
      if (at === undefined) { s.same.set(key, (at = s.pictures.length)); s.pictures.push(p); }
      s.cell.push(at);
    }
    if (s.next === s.strip.n) this.finish(s);
    this.timer = window.setTimeout(this.work, 4);
  };
  private finish(s: Sheet) {
    const { w, h } = s.strip, canvas = document.createElement("canvas");
    s.across = Math.min(s.pictures.length, Math.floor(WIDE / w));
    s.w = canvas.width = s.across * w;
    s.h = canvas.height = Math.ceil(s.pictures.length / s.across) * h;
    const c = canvas.getContext("2d")!;
    s.pictures.forEach((p, i) => { const d = c.createImageData(w, h); d.data.set(p.data); c.putImageData(d, (i % s.across) * w, Math.floor(i / s.across) * h); });
    s.pictures = []; s.same.clear();
    canvas.toBlob((blob) => {
      if (!blob || this.over) return;
      const image = new Image(), url = URL.createObjectURL(blob);
      s.url = image.src = url;
      const ready = () => { s.image = image; };
      image.decode().then(ready, ready);
    });
  }
  /** A frame has been shown: sheets nobody has used for longest go when there are too many. */
  tidy() {
    this.turn++;
    let kept = 0;
    for (const s of [...this.all.values()].filter((x) => x.used < this.turn - 1 && (x.image || !x.next)).sort((a, b) => b.used - a.used)) {
      kept += s.w * s.h;
      if (kept <= KEEP && s.image) continue;
      if (s.url) URL.revokeObjectURL(s.url);
      this.all.delete(s.strip.key);
    }
  }
  close() { this.over = true; clearTimeout(this.timer); for (const s of this.all.values()) if (s.url) URL.revokeObjectURL(s.url); }
}

type Shown = { el: SVGSVGElement; image: SVGImageElement; sheet?: string; now: string };

class Moving {
  private sheets = new Sheets();
  private shown = new Map<string, Shown>();
  /** `layer` holds what stands in the town, each with its depth in data-depth, in order. */
  constructor(private layer: SVGGElement) {}

  /** Shows these figures and no others. Only what is in view is drawn or moved. */
  show(figures: Figure[], view: Frame) {
    const seen = new Set<string>(), placed: { f: Figure; el: Element }[] = [];
    for (const f of figures) {
      const left = f.x - f.strip.w / 2, top = f.y - f.strip.foot;
      if (left > view.x + view.w + MARGIN || top > view.y + view.h + MARGIN || left + f.strip.w < view.x - MARGIN || top + f.strip.h < view.y - MARGIN) continue;
      const own = this.sheets.get(f.strip), sheet = own ?? (f.until && this.sheets.get(f.until.strip)), k = own ? f.k : f.until?.k ?? 0;
      let s = this.shown.get(f.id);
      if (!sheet && !s) continue;
      if (!s) {
        const el = document.createElementNS(SVG, "svg"), image = document.createElementNS(SVG, "image");
        el.setAttribute("class", "moving");
        if (f.gone) el.style.opacity = "0";
        el.append(image);
        this.shown.set(f.id, (s = { el, image, now: "" }));
      }
      seen.add(f.id);
      placed.push({ f, el: s.el });
      if (sheet) this.draw(s, f, sheet, k);
    }
    for (const [id, s] of this.shown) if (!seen.has(id)) { s.el.remove(); this.shown.delete(id); }
    this.sort(placed);
    this.sheets.tidy();
  }

  private draw(s: Shown, f: Figure, sheet: Sheet, k: number) {
    const { w, h, foot, key } = sheet.strip, x = Math.round(f.x - w / 2), y = Math.round(f.y) - foot, cell = sheet.cell[k];
    const now = `${x},${y},${cell},${key},${!!f.gone}`;
    if (s.now === now) return;
    s.now = now;
    const set = (el: Element, all: Record<string, string | number>) => { for (const [a, v] of Object.entries(all)) el.setAttribute(a, String(v)); };
    if (s.sheet !== key) { s.sheet = key; set(s.image, { href: sheet.url!, width: sheet.w, height: sheet.h }); set(s.el, { width: w, height: h }); }
    set(s.el, { x, y, viewBox: `${(cell % sheet.across) * w} ${Math.floor(cell / sheet.across) * h} ${w} ${h}` });
    s.el.style.opacity = f.gone ? "0" : "1";
  }

  /** Puts each figure just before the first thing that stands nearer, moving only those out of place. */
  private sort(placed: { f: Figure; el: Element }[]) {
    const stands = [...this.layer.querySelectorAll<SVGGElement>(":scope > [data-depth]")], depths = stands.map((s) => Number(s.dataset.depth));
    const rank = (f: Figure) => (f.ground ? -Infinity : f.depth);
    placed.sort((a, b) => rank(b.f) - rank(a.f) || (a.f.id < b.f.id ? 1 : -1));
    let next: Element | null = null, at = stands.length;
    for (const { f, el } of placed) {
      while (at > 0 && depths[at - 1] > rank(f)) next = stands[--at];
      if (el.nextSibling !== next || !el.parentNode) this.layer.insertBefore(el, next);
      next = el;
    }
  }

  close() { for (const s of this.shown.values()) s.el.remove(); this.shown.clear(); this.sheets.close(); }
}

/** Shows all that these put in the town, among what stands in `layer`. Time passes for them only while the town is watched
 *  and isn't still; for a player whose system asks for less motion it never does. */
export function useMoving(layer: RefObject<SVGGElement | null>, movers: (Mover | undefined)[], view: Frame, still: boolean) {
  const now = useRef({ movers, view, still });
  now.current = { movers, view, still };
  useEffect(() => {
    if (!layer.current) return;
    const moving = new Moving(layer.current), calm = lessMotion();
    let last = performance.now();
    const tick = () => {
      const at = performance.now(), gone = Math.min(.25, (at - last) / 1000), n = now.current;
      last = at;
      if (!n.still && !document.hidden) moving.show(n.movers.flatMap((m) => m?.pass(calm ? 0 : gone) ?? []), n.view);
    };
    tick();
    const h = setInterval(tick, 1000 / RATE);
    return () => { clearInterval(h); moving.close(); };
  }, []); // eslint-disable-line react-hooks/exhaustive-deps
}
