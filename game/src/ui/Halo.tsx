// The glow around a building with something to do: rings of light around its outline, at the art's own pixels.

import { useMemo } from "react";
import type { Sprite } from "../content/schema";
import { usePixels } from "./Arrival";
import type { Pixels } from "./paper";

/** Each ring's colour and strength, from the outline outward, one pixel of art each. */
const RINGS = [[255, 246, 196, 255], [255, 214, 82, 255], [255, 201, 51, 190], [255, 201, 51, 120], [255, 201, 51, 60]];
const PAD = RINGS.length;

/** The rings around a picture, on a canvas PAD pixels larger on every side. */
export function ringsOf(p: Pixels): { width: number; height: number; data: Uint8ClampedArray<ArrayBuffer> } {
  const width = p.width + 2 * PAD, height = p.height + 2 * PAD, data = new Uint8ClampedArray(4 * width * height), ring = new Uint8Array(width * height);
  let last: number[] = [];
  for (let y = 0; y < p.height; y++) for (let x = 0; x < p.width; x++) if (p.data[4 * (y * p.width + x) + 3] > 127) { const i = (y + PAD) * width + x + PAD; ring[i] = 1; last.push(i); }
  RINGS.forEach((color, r) => {
    const next: number[] = [];
    for (const i of last) {
      const x = i % width;
      // rounded corners: every other ring also reaches diagonally
      const around = [x > 0 ? i - 1 : -1, x < width - 1 ? i + 1 : -1, i - width, i + width];
      if (r % 2) around.push(x > 0 ? i - width - 1 : -1, x < width - 1 ? i - width + 1 : -1, x > 0 ? i + width - 1 : -1, x < width - 1 ? i + width + 1 : -1);
      for (const j of around) if (j >= 0 && j < ring.length && !ring[j]) { ring[j] = 1; next.push(j); data.set(color, 4 * j); }
    }
    last = next;
  });
  return { width, height, data };
}

export function Halo({ sprite, x, y }: { sprite: Sprite; x: number; y: number }) {
  const pic = usePixels(sprite.src);
  const made = useMemo(() => {
    if (!pic) return;
    const r = ringsOf(pic), c = document.createElement("canvas");
    c.width = r.width; c.height = r.height;
    c.getContext("2d")!.putImageData(new ImageData(r.data, r.width, r.height), 0, 0);
    return c.toDataURL();
  }, [pic]);
  if (!pic || !made) return null;
  const w = sprite.width * (1 + (2 * PAD) / pic.width), h = sprite.height * (1 + (2 * PAD) / pic.height);
  return <image className="halo" href={made} x={x - w / 2} y={y - h / 2} width={w} height={h} />;
}
