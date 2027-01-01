// How a new building arrives, and, more briefly, a new upgrade: out of a pop-up book. The book lies shut on the plot from
// when the skill can be started (ShutBook). Once it is learned the view glides there and the book opens, and its pages
// pull the building up out of flat folded paper (paper.ts). What it adds floats up, the page dissolves into the ground,
// and the view glides back. It comes only after the lesson's card
// has closed, and a tap anywhere ends it; the view can be moved meanwhile.

import { useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import type { Sprite } from "../content/schema";
import { stretch, useProgress } from "./motion";
import { LOOK, SIN, atItsOwnPixels, clothOf, creasesOf, draw, dust, pieces, scene, sheetOf, speck, thick, type Pixels } from "./paper";
import type { SOUNDS } from "./sound";

export type Arriving = {
  /** The skill whose building it is. */
  id: string;
  /** The upgrade that arrives, when it isn't the building itself. */
  upgrade?: string;
  /** What it adds, floated up once it stands. */
  label?: string;
  k: number;
};

/** Milliseconds: the view's glide, the whole of the book, and an upgrade. */
export const GLIDE = 1500, BOOK = 4950, UPGRADE = 1300, SET_DOWN = 600;
/** When, in the book's milliseconds, each part of it begins and ends. */
const OPEN = [200, 2900], SWAY = 700, FADE = [3550, 4350], SAYS = [2950, 4900];
/** Drawings a second: few enough to be seen one by one, as in hand-drawn pixel animation. */
const RATE = 15;
const START = GLIDE * 0.8;
export const lasts = (a: Arriving) => (a.upgrade ? UPGRADE : START + BOOK);
/** The sounds of it, each with the milliseconds after its start: the page as it opens, and as it lies down. */
export const soundsOf = (a: Arriving): [keyof typeof SOUNDS, number][] =>
  a.upgrade ? [["upgrade", 0]] : [["paper", START + OPEN[0] + 150], ["land", START + OPEN[1] - 60]];

/** Where a building's art meets the ground, in town units below its plot (tools/art/draw.py FOOT). */
const BASE = 40;

/** The cover's cloth where the town gives it none. */
const COVER = "#d9655c";

/** The ground's image around a plot: where in it the plot's middle is, and whether the image repeats. */
export type Under = { src: string; x: number; y: number; tile: boolean };
/** How far around a plot the ground is read: past the largest page. */
const AROUND = 160;

/** An image's pixels, once it has loaded; of the ground's, only those around the plot. */
export function usePixels(src?: string, around?: Under): Pixels | undefined {
  const [got, setGot] = useState<Pixels>();
  const { x, y, tile } = around ?? {};
  useEffect(() => {
    if (!src) return;
    let on = true;
    const img = new Image();
    img.onload = () => {
      const c = document.createElement("canvas"), g = c.getContext("2d", { willReadFrequently: true })!;
      c.width = x === undefined ? img.naturalWidth : 2 * AROUND; c.height = x === undefined ? img.naturalHeight : 2 * AROUND;
      if (x !== undefined && y !== undefined) {
        g.translate(AROUND - x, AROUND - y);
        g.fillStyle = g.createPattern(img, tile ? "repeat" : "no-repeat")!;
        g.fillRect(x - AROUND, y - AROUND, 2 * AROUND, 2 * AROUND);
      } else g.drawImage(img, 0, 0);
      const all = g.getImageData(0, 0, c.width, c.height);
      if (on) setGot(x === undefined ? atItsOwnPixels(all) : all);
    };
    img.src = src;
    return () => { on = false; };
  }, [src, x, y, tile]);
  return got;
}

/** How far below its plot the near edge of a building's shut book lies, in town units. */
export function useBookEdge(sprite?: Sprite): number | undefined {
  const pic = usePixels(sprite?.src);
  return useMemo(() => {
    const c = pic && creasesOf(pic);
    if (!pic || !c || !sprite) return;
    const per = pic.width / sprite.width, px = Math.max(1, Math.round(per)), s = sheetOf(c, px);
    return (c.bottom - pic.height / 2 + (s.deep - s.foot) * SIN + 2 * thick(s)) / per;
  }, [pic, sprite]);
}

/** The book itself, drawn at the art's pixels: `t` is its milliseconds from when it starts to open, and `down` how far
 *  it has been set down (0 to 1). `cover` is its cloth's colour. The page is printed with the
 *  `ground` it lies on. */
export function Book({ sprite, t, down = 1, settle = 1, cover = COVER, ground }: { sprite: Sprite; t: number; down?: number; settle?: number; cover?: string; ground?: Under }) {
  const land = usePixels(ground?.src, ground);
  const pic = usePixels(sprite.src), canvas = useRef<HTMLCanvasElement>(null);
  const [set, setSet] = useState<{ px: number; x: number; y: number; w: number; h: number; paint: (t: number, down: number, settle: number) => void }>();
  useEffect(() => {
    const c = pic && creasesOf(pic);
    if (!pic || !c || (ground && !land)) return;
    const per = pic.width / sprite.width, px = Math.max(1, Math.round(per)), sheet = sheetOf(c, px), middle = (c.wallL + c.wallR) / 2;
    // the picture's pixel (0, 0) stands at (left, over) of the drawing
    const left = Math.ceil(sheet.half + 14 * px - Math.min(middle, sheet.half)), over = Math.ceil(Math.max(0, (sheet.deep - (c.bottom - c.top) * 0.8)) + 24 * px);
    const s = scene(Math.ceil(left + middle + sheet.half + 14 * px), Math.ceil(over + c.bottom + sheet.deep * SIN + 10 * px), { x: left + middle, y: over + c.bottom - Math.round(sheet.foot * SIN) });
    const drop = 26 * px;
    const under = ground && land && { width: land.width, height: land.height, data: land.data, x: AROUND - (sprite.width / 2) * per + middle, y: AROUND - (sprite.height / 2) * per + c.bottom - Math.round(sheet.foot * SIN) };
    const cloth = clothOf(cover);
    const paint = (t: number, down: number, settle: number) => {
      const g = canvas.current?.getContext("2d");
      if (!g) return;
      const page = 180 * stretch(t, OPEN[0], OPEN[1]);
      const since = (t - OPEN[1]) / SWAY, sway = since > 0 && since < 1 ? 3 * Math.sin(since * 3 * Math.PI) * (1 - since) ** 2 : 0;
      const ps = pieces(pic, c, sheet, page, sway, under, cloth), gone = stretch(t, FADE[0], FADE[1]);
      // as the page goes, what stood on it comes down the book's thickness to the ground
      draw(s, ps, Math.round((1 - down) * drop) + Math.round(((1 - gone) * thick(sheet)) / px) * px, gone, px);
      if (down < 0.5) for (let y = 0; y < s.height; y++) for (let x = 0; x < s.width; x++) if (speck(Math.floor(x / px), Math.floor(y / px)) > 2 * down) s.rgba[4 * (y * s.width + x) + 3] = 0;
      dust(s, ps, sheet, -1, settle, 0.6);
      dust(s, ps, sheet, 1, (t - OPEN[1] + 60) / 900, 1);
      g.putImageData(new ImageData(s.rgba, s.width, s.height), 0, 0);
    };
    setSet({ px: per, x: -sprite.width / 2 - left / per, y: -sprite.height / 2 - over / per, w: s.width, h: s.height, paint });
  }, [pic, land, sprite.width, sprite.height, cover]);
  useEffect(() => set?.paint(t, down, settle), [set, t, down, settle]);
  if (!set) return null;
  return (
    <foreignObject x={set.x} y={set.y} width={set.w / set.px} height={set.h / set.px} style={{ overflow: "visible" }}>
      <canvas ref={canvas} className="book" width={set.w} height={set.h} style={{ width: set.w / set.px, height: set.h / set.px }} />
    </foreignObject>
  );
}

const drawn = (ms: number) => Math.floor((ms * RATE) / 1000) * (1000 / RATE);

/** The shut book on the plot of a skill that can be started. `fresh`, it is only now set down there, and `before`, what
 *  was on the spot, gives way to it. */
export function ShutBook({ sprite, cover, fresh, before }: { sprite: Sprite; cover?: string; fresh?: boolean; before?: ReactNode }) {
  const [lands] = useState(fresh);
  const ms = drawn(useProgress(0, SET_DOWN + 1000) * (SET_DOWN + 1000)), t = ms - 500;
  if (!lands) return <Book sprite={sprite} cover={cover} t={0} />;
  return <>{ms < 500 && <g opacity={1 - stretch(ms, 0, 500)}>{before}</g>}{t > 0 && <Book sprite={sprite} cover={cover} t={0} down={stretch(t, 0, SET_DOWN)} settle={(t - SET_DOWN) / 500} />}</>;
}

/** A building arriving out of its book. */
export function PopUp({ sprite, cover, ground, after, label }: {
  sprite?: Sprite; cover?: string; ground?: Under;
  /** What the building will stand on. */
  after: ReactNode;
  label?: string;
}) {
  const ms = useProgress(START, BOOK) * BOOK;
  return (
    <g className="popup">
      <g opacity={stretch(ms, FADE[0], FADE[1])}>{after}</g>
      {sprite && <Book sprite={sprite} cover={cover} ground={ground} t={drawn(ms)} />}
      {label && <text className="adds" y={-46 - 10 * stretch(ms, SAYS[0], SAYS[1])} textAnchor="middle" opacity={stretch(ms, SAYS[0], SAYS[0] + 400) * (1 - stretch(ms, SAYS[1] - 500, SAYS[1]))}>{label}</text>}
    </g>
  );
}

/** An upgrade standing up in its place on the building: a flat piece hinged at its foot, turning up from lying toward
 *  us, at its full size throughout. `children` is its art. */
export function PopUpgrade({ children, at = { x: 0, y: BASE } }: { children: ReactNode; at?: { x: number; y: number } }) {
  const t = useProgress(0, UPGRADE), turn = LOOK + (Math.PI / 2 - LOOK) * stretch(t, 0, 0.75);
  // seen from where paper.ts looks: edge on at the start, square to us when it stands
  const tall = Math.sin(turn - LOOK) / Math.cos(LOOK);
  return <g opacity={t > 0 ? 1 : 0} transform={`translate(${at.x},${at.y}) scale(1,${Math.max(0.001, tall)}) translate(${-at.x},${-at.y})`}>{children}</g>;
}
