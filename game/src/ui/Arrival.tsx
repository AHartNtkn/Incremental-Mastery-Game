// How a new building arrives, and, more briefly, a new upgrade: out of a pop-up book. The view glides to the plot, a
// shut book is set down there, and as it opens the pages pull the building up out of flat folded paper (paper.ts). What
// it adds floats up, the page dissolves into the ground, and the view glides back. It comes only after the lesson's card
// has closed, and a tap anywhere ends it.

import { useEffect, useRef, useState, type ReactNode } from "react";
import type { Sprite } from "../content/schema";
import { stretch, useProgress } from "./motion";
import { LOOK, SIN, atItsOwnPixels, creasesOf, draw, dust, pieces, scene, sheetOf, speck, type Pixels } from "./paper";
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
export const GLIDE = 1500, BOOK = 5400, UPGRADE = 1300;
/** When, in the book's milliseconds, each part of it begins and ends. */
const SET_DOWN = [0, 480], OPEN = [650, 3350], SWAY = 700, FADE = [4000, 4800], SAYS = [3400, 5350];
/** Drawings a second: few enough to be seen one by one, as in hand-drawn pixel animation. */
const RATE = 15;
const START = GLIDE * 0.8;
export const lasts = (a: Arriving) => (a.upgrade ? UPGRADE : START + BOOK);
/** The sounds of it, each with the milliseconds after its start: the page as it opens, and as it lies down. */
export const soundsOf = (a: Arriving): [keyof typeof SOUNDS, number][] =>
  a.upgrade ? [["upgrade", 0]] : [["paper", START + OPEN[0] + 150], ["land", START + OPEN[1] - 60]];

/** Where a building's art meets the ground, in town units below its plot (tools/art/art.ts, "its base near y = 20"). */
const BASE = 20;

/** An image's pixels, once it has loaded, turned to `hue` if it is a placeholder. */
function usePixels(src?: string, hue?: number): Pixels | undefined {
  const [got, setGot] = useState<Pixels>();
  useEffect(() => {
    if (!src) return;
    let on = true;
    const img = new Image();
    img.onload = () => {
      const c = document.createElement("canvas"), g = c.getContext("2d", { willReadFrequently: true })!;
      c.width = img.naturalWidth; c.height = img.naturalHeight;
      if (hue !== undefined) g.filter = `hue-rotate(${hue}deg)`;
      g.drawImage(img, 0, 0);
      if (on) setGot(atItsOwnPixels(g.getImageData(0, 0, c.width, c.height)));
    };
    img.src = src;
    return () => { on = false; };
  }, [src, hue]);
  return got;
}

/** The book itself, drawn at the art's pixels: `t` is its milliseconds. `ground` is a picture of the ground around the
 *  plot, in the same pixels, and the town point at its corner: the page is printed with it. */
export function Book({ sprite, hue, t, ground }: { sprite: Sprite; hue?: number; t: number; ground?: Sprite & { x: number; y: number } }) {
  const land = usePixels(ground?.src);
  const pic = usePixels(sprite.src, hue), canvas = useRef<HTMLCanvasElement>(null);
  const [set, setSet] = useState<{ px: number; x: number; y: number; w: number; h: number; paint: (t: number) => void }>();
  useEffect(() => {
    const c = pic && creasesOf(pic);
    if (!pic || !c || (ground && !land)) return;
    const per = pic.width / sprite.width, px = Math.max(1, Math.round(per)), sheet = sheetOf(c, px), middle = (c.wallL + c.wallR) / 2;
    // the picture's pixel (0, 0) stands at (left, over) of the drawing
    const left = Math.ceil(sheet.half + 14 * px - Math.min(middle, sheet.half)), over = Math.ceil(Math.max(0, (sheet.deep - (c.bottom - c.top) * 0.8)) + 24 * px);
    const s = scene(Math.ceil(left + middle + sheet.half + 14 * px), Math.ceil(over + c.bottom + sheet.deep * SIN + 10 * px), { x: left + middle, y: over + c.bottom - Math.round(sheet.foot * SIN) });
    const drop = 26 * px;
    const under = ground && land && { width: land.width, height: land.height, data: land.data, x: (-sprite.width / 2 - ground.x) * per + middle, y: (-sprite.height / 2 - ground.y) * per + c.bottom - Math.round(sheet.foot * SIN) };
    const paint = (t: number) => {
      const g = canvas.current?.getContext("2d");
      if (!g) return;
      const down = stretch(t, SET_DOWN[0], SET_DOWN[1]), page = 180 * stretch(t, OPEN[0], OPEN[1]);
      const since = (t - OPEN[1]) / SWAY, sway = since > 0 && since < 1 ? 3 * Math.sin(since * 3 * Math.PI) * (1 - since) ** 2 : 0;
      const ps = pieces(pic, c, sheet, page, sway, under);
      draw(s, ps, Math.round((1 - down) * drop), stretch(t, FADE[0], FADE[1]), px);
      if (down < 0.5) for (let y = 0; y < s.height; y++) for (let x = 0; x < s.width; x++) if (speck(Math.floor(x / px), Math.floor(y / px)) > 2 * down) s.rgba[4 * (y * s.width + x) + 3] = 0;
      dust(s, ps, sheet, -1, (t - SET_DOWN[1]) / 500, 0.6);
      dust(s, ps, sheet, 1, (t - OPEN[1] + 60) / 900, 1);
      g.putImageData(new ImageData(s.rgba, s.width, s.height), 0, 0);
    };
    setSet({ px: per, x: -sprite.width / 2 - left / per, y: -sprite.height / 2 - over / per, w: s.width, h: s.height, paint });
  }, [pic, land, sprite.width, sprite.height, ground?.x, ground?.y]);
  useEffect(() => set?.paint(t), [set, t]);
  if (!set) return null;
  return (
    <foreignObject x={set.x} y={set.y} width={set.w / set.px} height={set.h / set.px} style={{ overflow: "visible" }}>
      <canvas ref={canvas} className="book" width={set.w} height={set.h} style={{ width: set.w / set.px, height: set.h / set.px }} />
    </foreignObject>
  );
}

/** A building arriving in its book. `scale` is the size it stands at. */
export function PopUp({ sprite, hue, scale, before, after, label }: {
  sprite?: Sprite; hue?: number; scale: number;
  /** What stood on the plot, and what the building will stand on. */
  before: ReactNode; after: ReactNode;
  label?: string;
}) {
  const ms = useProgress(START, BOOK) * BOOK, t = Math.floor((ms * RATE) / 1000) * (1000 / RATE);
  return (
    <g className="popup">
      <g opacity={1 - stretch(ms, 0, SET_DOWN[1])}>{before}</g>
      <g opacity={stretch(ms, FADE[0], FADE[1])}>{after}</g>
      {sprite && ms > 0 && <g transform={`scale(${scale})`}><Book sprite={sprite} hue={hue} t={t} /></g>}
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
