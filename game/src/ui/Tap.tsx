// What of the town answers a tap: exactly what is drawn there now. A building answers over its own art and the upgrades it
// has, and a skill's shut book over the book, which lies lower than the building will stand. What is nearer to us answers
// first, as it is drawn in front.

import { useEffect, useMemo, useState } from "react";
import type { Sprite } from "../content/schema";
import { usePixels } from "./Arrival";
import { creasesOf, sheetOf, shutBook, type Pixels } from "./paper";

/** Gaps in a row of a picture no wider than this, in its pixels, are part of what is there, such as between a fence's posts. */
const GAP = 8;

/** The outline of a picture drawn `width` by `height` about (0, 0), as the path of its filled rows. */
export function outlineOf(p: Pixels, width: number, height: number): string {
  const sx = width / p.width, sy = height / p.height, out: string[] = [];
  const rowAt = (y: number) => {
    const runs: [number, number][] = [];
    for (let x = 0; x < p.width; x++) {
      if (p.data[4 * (y * p.width + x) + 3] <= 127) continue;
      const last = runs[runs.length - 1];
      if (last && x - last[1] <= GAP) last[1] = x + 1; else runs.push([x, x + 1]);
    }
    return runs;
  };
  // rows alike are one block
  let from = 0, runs = p.height ? rowAt(0) : [];
  for (let y = 1; y <= p.height; y++) {
    const next = y < p.height ? rowAt(y) : [];
    if (y < p.height && String(next) === String(runs)) continue;
    for (const [a, b] of runs) out.push(`M${a * sx - width / 2} ${from * sy - height / 2}h${(b - a) * sx}v${(y - from) * sy}h${(a - b) * sx}z`);
    from = y; runs = next;
  }
  return out.join("");
}

// each picture is read once
const outlines = new Map<string, Promise<string>>();
function outline({ src, width, height }: Sprite): Promise<string> {
  const had = outlines.get(src);
  if (had) return had;
  const made = new Promise<string>((done) => {
    const img = new Image();
    img.onload = () => {
      const c = document.createElement("canvas"), g = c.getContext("2d", { willReadFrequently: true })!;
      c.width = img.naturalWidth; c.height = img.naturalHeight;
      g.drawImage(img, 0, 0);
      done(outlineOf(g.getImageData(0, 0, c.width, c.height), width, height));
    };
    img.src = src;
  });
  outlines.set(src, made);
  return made;
}

/** The outline of all of these pictures laid over each other. */
function useOutline(sprites: Sprite[]): string {
  const [got, setGot] = useState(""), key = sprites.map((s) => s.src).join("|");
  useEffect(() => {
    let on = true;
    void Promise.all(sprites.map(outline)).then((all) => { if (on) setGot(all.join("")); });
    return () => { on = false; };
  }, [key]); // eslint-disable-line react-hooks/exhaustive-deps
  return got;
}

/** The outline of the shut book of a building. */
function useBookOutline(sprite?: Sprite): string {
  const pic = usePixels(sprite?.src);
  return useMemo(() => {
    const c = pic && creasesOf(pic);
    if (!pic || !c || !sprite) return "";
    const per = pic.width / sprite.width, b = shutBook(c, sheetOf(c, Math.max(1, Math.round(per))));
    const x = (b.left - pic.width / 2) / per, y = (b.top - pic.height / 2) / per;
    return `M${x} ${y}h${(b.right - b.left) / per}v${(b.bottom - b.top) / per}h${(b.left - b.right) / per}z`;
  }, [pic, sprite]);
}

/** Something that answers a tap: where it stands, and what is drawn there. */
export type Target = {
  key: string; x: number; y: number;
  /** The pictures there, or the building whose shut book lies there. */
  art: Sprite[]; book?: Sprite;
  /** What it does, for those who can't see it; only what has something to do says it. */
  label?: string;
  tap: () => void;
};

/** One target's outline; `wider` by so much on every side, it is the room around it that a finger may hit instead. */
export function Tap({ of, wider = 0 }: { of: Target; wider?: number }) {
  const art = useOutline(of.art), book = useBookOutline(of.book);
  const button = !wider && of.label !== undefined && { role: "button", tabIndex: 0, "aria-label": of.label.replace("\n", ", "), onKeyDown: (e: { key: string }) => { if (e.key === "Enter") of.tap(); } };
  return <path className="hit tap" d={art + book} transform={`translate(${of.x},${of.y})`} {...(wider > 0 && { stroke: "transparent", strokeWidth: 2 * wider, strokeLinejoin: "round" as const })}
    onClick={(e) => { e.stopPropagation(); of.tap(); }} {...button} />;
}
