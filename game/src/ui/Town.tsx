// The town fills the screen. Plots sit on a fixed spiral around the town hall
// (earlier skills nearer the centre), the same for every player. Only built
// buildings and plots with work on them are drawn, so the town grows outward
// as the player learns. No roads or graph: those are later polish.
// Bubbles float above whatever has something to do; tapping one is the only
// way into a task. Every bar carries its countdown and the mark of what
// appears when it fills (the bubble's own icon), so the player can always
// tell that it is moving and what comes next.

import type { Node } from "../content/schema";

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
  /** Icons of its coin levels' flourishes, in order (note 85; README choice 14). */
  flourishes?: string[];
  /** Its next coin level is open and affordable now (principle 13: a returning player sees what coins buy). */
  buyable?: boolean;
};

/** Where each flourish sits around a house. */
const FLOURISH_AT = [
  { x: -34, y: 16 }, { x: 34, y: 16 }, { x: -40, y: -4 }, { x: 40, y: -4 }, { x: -22, y: 36 }, { x: 22, y: 36 },
  { x: -46, y: 30 }, { x: 46, y: 30 }, { x: -30, y: -24 }, { x: 30, y: -24 }, { x: -54, y: 8 }, { x: 54, y: 8 },
];

const SPACING = 74;
const spiral = (i: number) => {
  const r = SPACING * Math.sqrt(i + 3.2), a = i * 2.39996;
  return { x: r * Math.cos(a), y: r * Math.sin(a) * 0.72 };
};
export const HALL = { x: 0, y: 0 };

export function plotPositions(nodes: Node[]): Record<string, { x: number; y: number }> {
  const byId = new Map(nodes.map((n) => [n.id, n]));
  const depth = new Map<string, number>();
  const d = (id: string): number => {
    if (!depth.has(id)) depth.set(id, byId.get(id)!.prereqs.length ? 1 + Math.max(...byId.get(id)!.prereqs.map(d)) : 0);
    return depth.get(id)!;
  };
  const order = nodes.map((n, i) => ({ n, i })).sort((a, b) => d(a.n.id) - d(b.n.id) || a.i - b.i);
  return Object.fromEntries(order.map(({ n }, k) => [n.id, spiral(k + 1)]));
}
export const wonderPosition = (count: number) => spiral(count + 4);

const hue = (topic: string) => [...topic].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 360, 17);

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

function House({ topic, growth }: { topic: string; growth: number }) {
  const h = hue(topic), wall = `hsl(${h} 42% 74%)`, roof = `hsl(${h} 38% 42%)`;
  const shape = hue(topic + "s") % 3;
  return (
    <g transform={`scale(${0.92 + 0.06 * growth})`}>
      {shape === 0 && <><rect x={-22} y={-10} width={44} height={30} fill={wall} rx={2} /><path d="M-27 -8 L0 -30 L27 -8 Z" fill={roof} /><rect x={-5} y={6} width={10} height={14} fill={roof} /></>}
      {shape === 1 && <><rect x={-16} y={-26} width={32} height={46} fill={wall} rx={2} /><path d="M-20 -24 L0 -40 L20 -24 Z" fill={roof} /><rect x={-5} y={6} width={10} height={14} fill={roof} /></>}
      {shape === 2 && <><rect x={-26} y={-4} width={52} height={24} fill={wall} rx={2} /><path d="M-26 -4 Q0 -34 26 -4 Z" fill={roof} /><rect x={-5} y={6} width={10} height={14} fill={roof} /></>}
    </g>
  );
}

export function Town(props: {
  plots: PlotView[];
  positions: Record<string, { x: number; y: number }>;
  wonder: { x: number; y: number; open: boolean; show: boolean; label?: string };
  hall?: Bubble;
  onBubble: (id: string | "hall" | "wonder") => void;
  onBuilding: (id: string, at: { x: number; y: number }) => void;
  onGround: () => void;
}) {
  const pts = [HALL, ...props.plots.map((p) => props.positions[p.node.id]), ...(props.wonder.show ? [props.wonder] : [])];
  const xs = pts.map((p) => p.x), ys = pts.map((p) => p.y);
  let x0 = Math.min(...xs) - 110, x1 = Math.max(...xs) + 110, y0 = Math.min(...ys) - 120, y1 = Math.max(...ys) + 80;
  // A phone held upright gets a narrower frame, so the town isn't drawn tiny.
  const portrait = typeof window !== "undefined" && window.innerHeight > window.innerWidth;
  const minW = portrait ? 340 : 640, minH = portrait ? 540 : 440;
  if (x1 - x0 < minW) { const c = (x0 + x1) / 2; x0 = c - minW / 2; x1 = c + minW / 2; }
  if (y1 - y0 < minH) { const c = (y0 + y1) / 2; y0 = c - minH / 2; y1 = c + minH / 2; }
  return (
    <svg className="town" viewBox={`${x0} ${y0} ${x1 - x0} ${y1 - y0}`} preserveAspectRatio="xMidYMid meet" onClick={props.onGround}>
      <rect x={x0 - 2000} y={y0 - 2000} width={x1 - x0 + 4000} height={y1 - y0 + 4000} className="ground" />
      <g className="hall" transform={`translate(${HALL.x},${HALL.y})`} onClick={(e) => { e.stopPropagation(); props.onBubble("hall"); }}>
        <ellipse cy={22} rx={44} ry={11} className="shadow" />
        <rect x={-30} y={-16} width={60} height={38} rx={2} className="hall-wall" />
        <path d="M-36 -14 L0 -44 L36 -14 Z" className="hall-roof" />
        <rect x={-4} y={-62} width={2} height={20} className="hall-roof" /><path d="M-2 -62 l14 5 l-14 5 z" className="flag" />
        <rect x={-7} y={4} width={14} height={18} className="hall-roof" />
        {props.hall && <g transform="translate(0,-36)"><BubbleMark b={props.hall} onClick={() => props.onBubble("hall")} /></g>}
      </g>
      {props.plots.map((p) => {
        const at = props.positions[p.node.id];
        return (
          <g key={p.node.id} className={`plot ${p.state}`} transform={`translate(${at.x},${at.y})`}
            onClick={(e) => { e.stopPropagation(); p.bubble ? props.onBubble(p.node.id) : props.onBuilding(p.node.id, at); }}>
            <ellipse cy={20} rx={36} ry={9} className={p.state === "built" ? "shadow" : "dirt"} />
            {p.state === "built" ? <House topic={p.node.topic} growth={p.growth} /> : (
              <g className="stakes">
                <path d="M-22 18 L-22 -4 M22 18 L22 -4 M-22 -4 L22 -4" />
                {p.state === "laid" && <path d="M-22 18 L22 -4 M-22 -4 L22 18" />}
              </g>
            )}
            {p.state === "built" && (
              <g transform="translate(-18,28)" className="bar"><rect width={36} height={4} rx={2} className="bar-bg" /><rect width={36 * p.fill} height={4} rx={2} className="bar-fg" /></g>
            )}
            {p.state === "built" && p.flourishes?.map((icon, k) => (
              <text key={k} x={FLOURISH_AT[k % FLOURISH_AT.length].x} y={FLOURISH_AT[k % FLOURISH_AT.length].y} textAnchor="middle" className="flourish">{icon}</text>
            ))}
            {p.state === "built" && p.buyable && !p.bubble && <text x={24} y={-14 - 3 * p.growth} textAnchor="middle" className="buyable">🪙</text>}
            {p.state === "built" && p.barLabel && <text y={44} textAnchor="middle" className="count">{p.barLabel}</text>}
            {p.bubble && <g transform={p.state === "built" ? `translate(0,${-26 - 3 * p.growth})` : undefined}><BubbleMark b={p.bubble} onClick={() => props.onBubble(p.node.id)} /></g>}
          </g>
        );
      })}
      {props.wonder.show && (
        <g className={`wonder ${props.wonder.open ? "open" : ""}`} transform={`translate(${props.wonder.x},${props.wonder.y})`} onClick={(e) => { e.stopPropagation(); props.onBubble("wonder"); }}>
          <ellipse cy={24} rx={50} ry={12} className="dirt" />
          <path d="M-30 22 L-30 -20 L0 -64 L30 -20 L30 22 Z" className="wonder-shape" />
          {props.wonder.label && <text y={48} textAnchor="middle" className="count">{props.wonder.label}</text>}
        </g>
      )}
    </svg>
  );
}
