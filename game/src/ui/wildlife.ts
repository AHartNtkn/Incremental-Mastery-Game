// The wildlife, on the screen: each animal of wildlife.json goes round its own loop (src/life/wild.ts) about its home,
// as figures for the moving layer (moving.ts).

import { useMemo } from "react";
import type { Town } from "../content/town";
import { chance } from "../life/life";
import { picture, type Animal } from "../life/wild";
import { RATE, type Figure, type Mover, type Strip } from "./moving";

/** Where something that stands sorts, above its foot, as a plot does its building. */
const FOOT = 40;

export function wildlife(town: Pick<Town, "wildlife" | "life">): Mover {
  // Those that show the same pictures share a sheet of them.
  const strips = new Map<string, { strip: Strip; at: Map<string, number> }>();
  const all = town.wildlife.map((home, i) => {
    const animal: Animal | undefined = town.life?.wild?.[home.kind];
    if (!animal) throw new Error(`town wildlife.json has a ${home.kind}, and life/wild/ has no ${home.kind}.ts`);
    const keys = [...new Set(Array.from({ length: animal.loop }, (_, k) => animal.step(k, home.n)?.key))].filter((k) => k !== undefined).sort();
    const key = `wild:${home.kind}:${keys.join()}`;
    let sheet = strips.get(key);
    if (!sheet) {
      const { w, h, foot } = animal.size;
      strips.set(key, (sheet = { strip: { key, w, h, foot, n: keys.length, draw: (k) => picture(animal, keys[k]) }, at: new Map(keys.map((k, n) => [k, n])) }));
    }
    // each starts somewhere else in its loop, so that no two move as one
    return { ...home, id: `wild:${i}`, animal, ...sheet, from: Math.floor(chance(`${home.x},${home.y}`) * animal.loop) };
  });
  let time = 0;
  return {
    pass(seconds) {
      time += seconds;
      const frame = Math.floor(time * RATE);
      return all.flatMap((a): Figure[] => {
        const s = a.animal.step((a.from + frame) % a.animal.loop, a.n);
        if (!s) return [];
        const x = a.x + (s.x ?? 0), y = a.y + (s.y ?? 0);
        return [{ id: a.id, x, y, depth: a.y - FOOT, strip: a.strip, k: a.at.get(s.key)! }];
      });
    },
  };
}

export function useWildlife(town: Town): Mover {
  return useMemo(() => wildlife(town), [town]);
}
