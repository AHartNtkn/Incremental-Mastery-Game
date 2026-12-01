// The town fills the screen. Where every plot, the hall and the wonder stand,
// every piece of art (ground, foundations, buildings at each coin level,
// sites, hall, wonder, monuments, flourishes), how a building grows and where
// its flourishes sit come from the town (game/src/content/town.ts, read from
// the subject's town file over game/content/town-defaults.json), the same for
// every player. This file draws sprites by id and decides no look. Only built buildings and plots with work on them are drawn, so
// the town grows as the player learns. No roads or graph: those are later polish.
// Bubbles float above whatever has something to do; tapping one is the only
// way into a task. Every bar carries its countdown and the mark of what
// appears when it fills (the bubble's own icon), so the player can always
// tell that it is moving and what comes next.

import type { Flourish, Node, Sprite } from "../content/schema";
import type { Town as TownLayout } from "../content/town";

export type Bubble = { kind: "build" | "research" | "more"; label: string; dim?: boolean };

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
  /** Its coin level (0 before the workshop opens): picks its sprite when the town file gives one per level. */
  level?: number;
  /** Its coin levels' flourishes, in order (note 85; README choice 14). */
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

/** One sprite of the town's art, its origin at the current anchor. */
function Art({ sprite, style }: { sprite?: Sprite; style?: Record<string, string> }) {
  if (!sprite) return null;
  return (
    <g style={style as React.CSSProperties}>
      {sprite.image && <image href={sprite.image} x={sprite.x ?? 0} y={sprite.y ?? 0} width={sprite.width} height={sprite.height} />}
      {sprite.svg && <g dangerouslySetInnerHTML={{ __html: sprite.svg }} />}
    </g>
  );
}

export function Town(props: {
  plots: PlotView[];
  town: TownLayout;
  /** Each monument of the town file and whether it is open (its puzzle's units learned); only open ones show. */
  monuments: { id: string; open: boolean }[];
  wonder: { open: boolean; show: boolean; label?: string };
  hall?: Bubble;
  onBubble: (id: string | "hall" | "wonder") => void;
  onBuilding: (id: string, at: { x: number; y: number }) => void;
  onGround: () => void;
}) {
  const { hall, wonder, plots, flourishSpots: spots, art, scenery, growth } = props.town;
  const sprite = (id?: string) => (id === undefined ? undefined : art[id]);
  const ground = sprite(scenery.ground);
  const placeOf = new Map(props.town.monuments.map((m) => [m.id, m]));
  const shown = props.monuments.filter((m) => m.open && placeOf.has(m.id)).map((m) => placeOf.get(m.id)!);
  const pts = [hall, ...props.plots.map((p) => plots[p.node.id]), ...shown, ...(props.wonder.show ? [wonder] : [])];
  const xs = pts.map((p) => p.x), ys = pts.map((p) => p.y);
  let x0 = Math.min(...xs) - 110, x1 = Math.max(...xs) + 110, y0 = Math.min(...ys) - 120, y1 = Math.max(...ys) + 80;
  // A phone held upright gets a narrower frame, so the town isn't drawn tiny.
  const portrait = typeof window !== "undefined" && window.innerHeight > window.innerWidth;
  const minW = portrait ? 340 : 640, minH = portrait ? 540 : 440;
  if (x1 - x0 < minW) { const c = (x0 + x1) / 2; x0 = c - minW / 2; x1 = c + minW / 2; }
  if (y1 - y0 < minH) { const c = (y0 + y1) / 2; y0 = c - minH / 2; y1 = c + minH / 2; }
  return (
    <svg className="town" viewBox={`${x0} ${y0} ${x1 - x0} ${y1 - y0}`} preserveAspectRatio="xMidYMid meet" onClick={props.onGround}>
      {ground?.tile && (
        <defs><pattern id="town-ground" patternUnits="userSpaceOnUse" width={ground.tile[0]} height={ground.tile[1]}><Art sprite={ground} /></pattern></defs>
      )}
      <rect x={x0 - 2000} y={y0 - 2000} width={x1 - x0 + 4000} height={y1 - y0 + 4000} className="ground" fill={ground?.tile ? "url(#town-ground)" : undefined} />
      {ground && !ground.tile && <Art sprite={ground} />}
      <g className="hall" transform={`translate(${hall.x},${hall.y})`} onClick={(e) => { e.stopPropagation(); props.onBubble("hall"); }}>
        <Art sprite={sprite(scenery.hall)} />
        {props.hall && <g transform="translate(0,-36)"><BubbleMark b={props.hall} onClick={() => props.onBubble("hall")} /></g>}
      </g>
      {props.plots.map((p) => {
        const at = plots[p.node.id];
        return (
          <g key={p.node.id} className={`plot ${p.state}`} transform={`translate(${at.x},${at.y})`}
            onClick={(e) => { e.stopPropagation(); p.bubble ? props.onBubble(p.node.id) : props.onBuilding(p.node.id, at); }}>
            {p.state === "built" ? <>
              <Art sprite={sprite(scenery.foundation)} />
              <g transform={`scale(${growth.base + growth.step * p.growth})`}>
                <Art sprite={sprite(at.building[Math.min(p.level ?? 0, at.building.length - 1)])} style={at.paint} />
              </g>
            </> : <Art sprite={sprite(p.state === "laid" ? scenery.siteLaid : scenery.site)} />}
            {p.state === "built" && (
              <g transform="translate(-18,28)" className="bar"><rect width={36} height={4} rx={2} className="bar-bg" /><rect width={36 * p.fill} height={4} rx={2} className="bar-fg" /></g>
            )}
            {p.state === "built" && spots.length > 0 && p.flourishes?.map((f, k) => {
              const spot = spots[k % spots.length];
              return f.sprite
                ? <g key={k} transform={`translate(${spot.x},${spot.y})`} className="flourish"><Art sprite={sprite(f.sprite)} style={at.paint} /></g>
                : <text key={k} x={spot.x} y={spot.y} textAnchor="middle" className="flourish">{f.icon}</text>;
            })}
            {p.state === "built" && p.buyable && !p.bubble && <text x={24} y={-14 - 3 * p.growth} textAnchor="middle" className="buyable">🪙</text>}
            {p.state === "built" && p.barLabel && <text y={44} textAnchor="middle" className="count">{p.barLabel}</text>}
            {p.bubble && <g transform={p.state === "built" ? `translate(0,${-26 - 3 * p.growth})` : undefined}><BubbleMark b={p.bubble} onClick={() => props.onBubble(p.node.id)} /></g>}
          </g>
        );
      })}
      {shown.map((m) => (
        <g key={m.id} className="monument" transform={`translate(${m.x},${m.y})`} role="button" aria-label="A monument"
          onClick={(e) => { e.stopPropagation(); props.onBubble(`monument:${m.id}`); }}>
          <Art sprite={sprite(scenery.monument)} />
        </g>
      ))}
      {props.wonder.show && (
        <g className={`wonder ${props.wonder.open ? "open" : ""}`} transform={`translate(${wonder.x},${wonder.y})`} onClick={(e) => { e.stopPropagation(); props.onBubble("wonder"); }}>
          <Art sprite={sprite(props.wonder.open ? scenery.wonderOpen ?? scenery.wonder : scenery.wonder)} />
          {props.wonder.label && <text y={48} textAnchor="middle" className="count">{props.wonder.label}</text>}
        </g>
      )}
    </svg>
  );
}
