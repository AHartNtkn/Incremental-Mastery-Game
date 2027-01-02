// What a building needs tending while its review is due: tall grass, leaves, graffiti and so on, a layer over the building
// (game/tools/art/upkeep.py). Nothing of the building itself changes. Once the review is done and its card is closed, the
// layer is wiped away where the player can see it.

import { useEffect, useRef, useState } from "react";
import type { Sprite } from "../content/schema";

/** Milliseconds: how long the wiping takes, sparkles included (style.css, .tended). */
export const TENDING = 1700;

export type Tending = "due" | "tended";

/** What shows upkeep now: every building that is due, and those just done until they have been wiped. While a card is `still`
 *  open over the town, what was due goes on showing it. */
export function useUpkeep(due: string[], still: boolean): Map<string, Tending> {
  const shown = useRef(due), [tended, setTended] = useState<string[]>([]), key = due.join();
  useEffect(() => {
    if (still) return;
    const done = shown.current.filter((id) => !due.includes(id));
    shown.current = due;
    if (done.length) setTended(done);
  }, [key, still]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => {
    if (!tended.length) return;
    const h = setTimeout(() => setTended([]), matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : TENDING);
    return () => clearTimeout(h);
  }, [tended]);
  // done but not yet seen to be: the card is still open, or has closed just now
  const waiting = shown.current.filter((id) => !due.includes(id));
  return new Map<string, Tending>([...tended.map((id) => [id, "tended"] as const), ...[...waiting, ...due].map((id) => [id, "due"] as const)]);
}

/** Where the sparkles come, from the plot, in the order the wiping passes them. */
const SPARKLES = [[-38, 30], [-24, -6], [-8, 36], [6, 4], [20, 32], [36, -2], [44, 34]];

export function Upkeep({ sprite, x, y, tended }: { sprite: Sprite; x: number; y: number; tended?: boolean }) {
  return (
    <g className={`upkeep${tended ? " tended" : ""}`}>
      <image href={sprite.src} x={x - sprite.width / 2} y={y - sprite.height / 2} width={sprite.width} height={sprite.height} />
      {tended && SPARKLES.map(([a, b], i) => <path key={i} className="sparkle" style={{ animationDelay: `${0.45 + i * 0.1}s` }} d={`M${x + a} ${y + b - 6}l1.6 4.4 4.4 1.6-4.4 1.6-1.6 4.4-1.6-4.4-4.4-1.6 4.4-1.6z`} />)}
    </g>
  );
}
