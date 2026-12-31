// How a new building arrives, and, more briefly, a new upgrade: like a page of a pop-up book. The view glides to the
// plot, a folded sheet of paper opens there, and the building stands up out of its fold, pale as paper until it is up.
// It sets down in a little chalk dust, what it adds floats up, and the view glides back. It comes only after the
// lesson's card has closed, and a tap anywhere ends it.

import type { ReactNode } from "react";
import type { Sprite } from "../content/schema";
import type { SOUNDS } from "./sound";
import { stretch, useProgress } from "./motion";

export type Arriving = {
  /** The skill whose building it is. */
  id: string;
  /** The upgrade that arrives, when it isn't the building itself. */
  upgrade?: string;
  /** What it adds, floated up once it stands. */
  label?: string;
  k: number;
};

/** Milliseconds: the view's glide, the unfolding, and the quiet look at the finished building. */
export const GLIDE = 1500, UNFOLD = 2600, LOOK = 1900, UPGRADE = 1500;
export const lasts = (a: Arriving) => (a.upgrade ? UPGRADE : GLIDE + UNFOLD + LOOK);

/** The sounds of it, each with the milliseconds after its start: the paper as it opens, and the building as it sets down. */
export const soundsOf = (a: Arriving): [keyof typeof SOUNDS, number][] =>
  a.upgrade ? [["upgrade", 0]] : [["paper", GLIDE * 0.8 + UNFOLD * 0.18], ["land", GLIDE * 0.8 + UNFOLD * 0.9]];

/** Where a building's art meets the ground, in town units below its plot (tools/art/art.ts, "its base near y = 20"). */
const BASE = 20;
/** The opened sheet: half its width at the front and at the back, and how deep it lies on the ground. */
const PAGE = { front: 47, back: 38, deep: 24 };

/** Chalk dust: soft puffs that drift out along the ground and thin away. */
function Dust({ t, size = 1 }: { t: number; size?: number }) {
  if (t <= 0 || t >= 1) return null;
  const out = 1 - (1 - t) ** 3;
  return (
    <g className="dust" opacity={0.75 * (1 - t) * Math.min(1, t * 8)}>
      {[-1, -0.68, -0.34, 0.3, 0.66, 1].map((x, i) => (
        <circle key={x} cx={x * size * (24 + 20 * out)} cy={BASE + 2 - (1.5 + 2.5 * (i % 3)) * out * size} r={size * (4 + (i % 3) + 6 * out)} fill="url(#chalk)" />
      ))}
    </g>
  );
}

/** The building coming up out of a sheet of paper. `scale` is the size it will stand at. */
export function PopUp({ sprite, hue, scale, before, after, label }: {
  sprite?: Sprite; hue?: number; scale: number;
  /** What stood on the plot, and what the building will stand on. */
  before: ReactNode; after: ReactNode;
  label?: string;
}) {
  const t = useProgress(GLIDE * 0.8, UNFOLD + LOOK) * (UNFOLD + LOOK) / UNFOLD; // 1 when it stands; the rest is the look
  const lie = stretch(t, 0, 0.18), open = stretch(t, 0.15, 0.6), up = stretch(t, 0.25, 0.92), ink = stretch(t, 0.6, 1), gone = stretch(t, 0.88, 1.25);
  const w = sprite?.width ?? 0, h = sprite?.height ?? 0;
  // Each half of the building is a panel hinged on the fold: edge-on while the sheet is shut, square to us once open.
  const panel = (side: -1 | 1) => (
    <g key={side} transform={`translate(0,${BASE}) skewY(${side * 24 * (1 - up)}) scale(${Math.max(0.001, open * (0.35 + 0.65 * up))},${Math.max(0.001, up)}) translate(0,${-BASE})`}>
      {sprite && <svg x={side < 0 ? -w / 2 : 0} y={-h / 2} width={w / 2} height={h} viewBox={`${side < 0 ? 0 : w / 2} 0 ${w / 2} ${h}`}>
        <image href={sprite.src} width={w} height={h}
          style={{ filter: `${hue === undefined ? "" : `hue-rotate(${hue}deg) `}saturate(${0.15 + 0.85 * ink}) brightness(${1 + (side < 0 ? 0.3 : 0.14) * (1 - ink)})` }} />
      </svg>}
    </g>
  );
  const { front, back, deep } = PAGE;
  const leaf = (side: -1 | 1, x: number, lift: number) => `M0 ${BASE - deep / 2} L${side * back * x} ${BASE - deep / 2 - lift - 1} L${side * front * x} ${BASE + deep / 2 - lift - 1.5} L0 ${BASE + deep / 2} Z`;
  // The right leaf turns over from lying on the left one.
  const turn = 2 * open - 1;
  return (
    <g className="popup">
      <g opacity={1 - lie}>{before}</g>
      <g opacity={gone}>{after}</g>
      <g className="page" opacity={lie * (1 - gone)}>
        <ellipse cy={BASE + 2} rx={front * (0.6 + 0.4 * open)} ry={deep * 0.62} cx={-front * 0.4 * (1 - open)} className="shadow" />
        <path d={leaf(-1, 1, 0)} />
        <path d={leaf(turn < 0 ? -1 : 1, Math.abs(turn), 22 * (1 - Math.abs(turn)))} className="leaf" />
      </g>
      {t > 0.25 && (t < 1
        ? <g transform={`scale(${scale})`}>{panel(-1)}{panel(1)}</g>
        : <g transform={`scale(${scale})`}>{sprite && <image href={sprite.src} x={-w / 2} y={-h / 2} width={w} height={h} style={hue === undefined ? undefined : { filter: `hue-rotate(${hue}deg)` }} />}</g>)}
      <Dust t={(t - 0.86) / 0.75} />
      {label && <text className="adds" y={-46 - 10 * stretch(t, 1, 1.7)} textAnchor="middle" opacity={stretch(t, 1, 1.15) * (1 - stretch(t, 1.55, 1.73))}>{label}</text>}
    </g>
  );
}

/** An upgrade standing up in its place on the building. `children` is its art. */
export function PopUpgrade({ children, at = { x: 0, y: BASE } }: { children: ReactNode; at?: { x: number; y: number } }) {
  const t = useProgress(0, UPGRADE), up = stretch(t, 0, 0.7);
  return (
    <>
      <g opacity={stretch(t, 0, 0.3)} transform={`translate(${at.x},${at.y}) scale(1,${Math.max(0.001, up)}) translate(${-at.x},${-at.y})`}>{children}</g>
      <g transform={`translate(${at.x},${at.y - BASE})`}><Dust t={(t - 0.55) / 0.45} size={0.45} /></g>
    </>
  );
}
