// The town fills the screen. Where every plot and the hall stand,
// every piece of art (ground, foundations, each building and each of its
// upgrades, sites, hall, monuments) and how a building grows come
// from the town (game/src/content/town.ts, read from the subject's town
// folder, game/TOWN.md), the same for every player. This file draws the
// sprites it is given and decides no look. Only built buildings and plots with work on them are drawn, so
// the town grows as the player learns. No roads or graph: those are later polish.
// Bubbles float above whatever has something to do; tapping one is the only
// way into a task. Every bar carries its countdown and the mark of what
// appears when it fills (the bubble's own icon), so the player can always
// tell that it is moving and what comes next.

import { useEffect, useRef } from "react";
import type { Flourish, Node, Sprite } from "../content/schema";
import type { Town as TownLayout } from "../content/town";
import { GLIDE, PopUp, PopUpgrade, type Arriving } from "./Arrival";
import { useGlide, type Frame } from "./motion";

export type Bubble = { kind: "build" | "research" | "harvest" | "more"; label: string; dim?: boolean };

export type PlotView = {
  node: Node;
  state: "built" | "laid" | "plot";
  bubble?: Bubble;
  /** Research bar, 0..1. */
  fill: number;
  /** Under the bar: the icon of what comes when it fills, and the countdown. */
  barLabel?: string;
  /** Size step from how far its research has gone. */
  growth: number;
  /** Its coin levels' flourishes, in order (note 85; open in docs/theory/161). */
  flourishes?: Flourish[];
  /** Its next coin level is open and affordable now (principle 13: a returning player sees what coins buy). */
  buyable?: boolean;
};

function BubbleMark({ b, onClick }: { b: Bubble; onClick: () => void }) {
  const w = Math.max(44, 14 + b.label.length * 8.5);
  return (
    <g className={`bubble ${b.kind}${b.dim ? " dim" : ""}`} onClick={(e) => { e.stopPropagation(); onClick(); }} role="button" tabIndex={0} aria-label={b.label}
      onKeyDown={(e) => e.key === "Enter" && onClick()}>
      <g className="bob">
        <path d={`M${-w / 2} -46 h${w} a14 14 0 0 1 0 28 h${-w / 2 + 7} l-7 8 l-7 -8 h${-w / 2 + 7} a14 14 0 0 1 0 -28 z`} />
        <text y={-27} textAnchor="middle">{b.label}</text>
      </g>
    </g>
  );
}

/** One image of the town's art, its centre at the current anchor (src/content/art.ts), or its corner there for a
 *  tile; a placeholder house is turned to its hue. */
function Art({ sprite, hue, tile }: { sprite?: Sprite; hue?: number; tile?: boolean }) {
  if (!sprite) return null;
  const { width, height } = sprite;
  return <image href={sprite.src} x={tile ? 0 : -width / 2} y={tile ? 0 : -height / 2} width={width} height={height}
    style={hue === undefined ? undefined : { filter: `hue-rotate(${hue}deg)` }} />;
}

export function Town(props: {
  plots: PlotView[];
  town: TownLayout;
  /** Each monument of the town file and whether it is open (its puzzle's units learned); only open ones show,
   *  with their bubble (its price, or what its puzzle adds) when there is one. */
  monuments: { id: string; open: boolean; bubble?: Bubble }[];
  hall?: Bubble;
  /** What is arriving now (Arrival.tsx). While a building arrives, the plots it opened and every bubble wait. */
  arriving?: Arriving;
  /** Whether a card is open over the town: nothing in the town moves then. */
  still?: boolean;
  onBubble: (id: string | "hall") => void;
  onBuilding: (id: string, at: { x: number; y: number }) => void;
  onGround: () => void;
}) {
  const { hall, plots, scenery, growth } = props.town;
  const ground = scenery.ground;
  const placeOf = new Map(props.town.monuments.map((m) => [m.id, m]));
  const bubbleOf = new Map(props.monuments.map((m) => [m.id, m.bubble]));
  const shown = props.monuments.filter((m) => m.open && placeOf.has(m.id)).map((m) => placeOf.get(m.id)!);
  // A building arrives alone: the plots it opened come once it stands.
  const coming = props.arriving && !props.arriving.upgrade ? props.arriving : undefined;
  const drawn = useRef(new Set<string>());
  const views = coming ? props.plots.filter((p) => p.node.id === coming.id || drawn.current.has(p.node.id)) : props.plots;
  useEffect(() => { if (!coming) drawn.current = new Set(props.plots.map((p) => p.node.id)); });
  const pts = [hall, ...views.map((p) => plots[p.node.id]), ...shown];
  const xs = pts.map((p) => p.x), ys = pts.map((p) => p.y);
  let x0 = Math.min(...xs) - 110, x1 = Math.max(...xs) + 110, y0 = Math.min(...ys) - 120, y1 = Math.max(...ys) + 80;
  // A phone held upright gets a narrower frame, so the town isn't drawn tiny.
  const portrait = typeof window !== "undefined" && window.innerHeight > window.innerWidth;
  const minW = portrait ? 340 : 640, minH = portrait ? 540 : 440;
  if (x1 - x0 < minW) { const c = (x0 + x1) / 2; x0 = c - minW / 2; x1 = c + minW / 2; }
  if (y1 - y0 < minH) { const c = (y0 + y1) / 2; y0 = c - minH / 2; y1 = c + minH / 2; }
  const whole: Frame = { x: x0, y: y0, w: x1 - x0, h: y1 - y0 };
  const spot = coming && plots[coming.id];
  // Close enough to watch it, never further out than the town already is.
  const near = Math.min(1, (portrait ? 230 : 400) / whole.w);
  const frame = spot ? { x: spot.x - (whole.w * near) / 2, y: spot.y - 10 - (whole.h * near) / 2, w: whole.w * near, h: whole.h * near } : whole;
  const svg = useRef<SVGSVGElement>(null);
  const viewBox = useGlide(svg, frame, GLIDE);
  return (
    <svg ref={svg} className={`town${coming ? " arriving" : ""}${props.still ? " still" : ""}`} viewBox={viewBox} preserveAspectRatio="xMidYMid meet" onClick={props.onGround}>
      <defs><radialGradient id="chalk"><stop offset="0" stopColor="#fffef8" /><stop offset=".55" stopColor="#fffef8" stopOpacity=".7" /><stop offset="1" stopColor="#fffef8" stopOpacity="0" /></radialGradient></defs>
      {ground && (
        <defs><pattern id="town-ground" patternUnits="userSpaceOnUse" width={ground.width} height={ground.height}><Art sprite={ground} tile /></pattern></defs>
      )}
      <rect x={x0 - 2000} y={y0 - 2000} width={x1 - x0 + 4000} height={y1 - y0 + 4000} className="ground" fill={ground ? "url(#town-ground)" : undefined} />
      <g className="hall" transform={`translate(${hall.x},${hall.y})`} onClick={(e) => { e.stopPropagation(); props.onBubble("hall"); }}>
        <Art sprite={scenery.hall} />
        {props.hall && <g transform="translate(0,-36)"><BubbleMark b={props.hall} onClick={() => props.onBubble("hall")} /></g>}
      </g>
      {views.map((p) => {
        const at = plots[p.node.id];
        const scale = growth.base + growth.step * p.growth;
        const here = props.arriving?.id === p.node.id ? props.arriving : undefined;
        const rising = here && !here.upgrade;
        return (
          <g key={p.node.id} className={`plot ${p.state}`} transform={`translate(${at.x},${at.y})`}
            onClick={(e) => { e.stopPropagation(); p.bubble ? props.onBubble(p.node.id) : props.onBuilding(p.node.id, at); }}>
            {rising ? <PopUp key={here.k} sprite={at.building} hue={at.hue} scale={scale} label={here.label} before={<Art sprite={scenery["site-laid"]} />} after={<Art sprite={scenery.foundation} />} />
            : p.state === "built" ? <>
              <Art sprite={scenery.foundation} />
              <g transform={`scale(${scale})`}>
                <Art sprite={at.building} hue={at.hue} />
                {p.flourishes?.map((f) => at.upgrades[f.id] && (here?.upgrade === f.id
                  ? <PopUpgrade key={`${f.id}/${here.k}`}><Art sprite={at.upgrades[f.id]} /></PopUpgrade>
                  : <Art key={f.id} sprite={at.upgrades[f.id]} />))}
              </g>
            </> : <Art sprite={p.state === "laid" ? scenery["site-laid"] : scenery.site} />}
            {p.state === "built" && !rising && (
              <g transform="translate(-18,28)" className="bar"><rect width={36} height={4} rx={2} className="bar-bg" /><rect width={36 * p.fill} height={4} rx={2} className="bar-fg" /></g>
            )}
            {p.state === "built" && !rising && at.spots.length > 0 && p.flourishes?.filter((f) => !at.upgrades[f.id]).map((f, k) => {
              const s = at.spots[k % at.spots.length], icon = <text key={f.id} x={s.x} y={s.y} textAnchor="middle" className="flourish">{f.icon}</text>;
              return here?.upgrade === f.id ? <PopUpgrade key={`${f.id}/${here.k}`} at={s}>{icon}</PopUpgrade> : icon;
            })}
            {p.state === "built" && !rising && p.buyable && !p.bubble && <text x={24} y={-14 - 3 * p.growth} textAnchor="middle" className="buyable">🪙</text>}
            {p.state === "built" && !rising && p.barLabel && <text y={44} textAnchor="middle" className="count">{p.barLabel}</text>}
            {p.bubble && <g transform={p.state === "built" ? `translate(0,${-26 - 3 * p.growth})` : undefined}><BubbleMark b={p.bubble} onClick={() => props.onBubble(p.node.id)} /></g>}
          </g>
        );
      })}
      {shown.map((m) => (
        <g key={m.id} className="monument" transform={`translate(${m.x},${m.y})`} role="button" aria-label="A monument"
          onClick={(e) => { e.stopPropagation(); props.onBubble(`monument:${m.id}`); }}>
          <Art sprite={props.town.monumentArt[m.id]} />
          {bubbleOf.get(m.id) && <g transform="translate(0,-30)"><BubbleMark b={bubbleOf.get(m.id)!} onClick={() => props.onBubble(`monument:${m.id}`)} /></g>}
        </g>
      ))}
    </svg>
  );
}
