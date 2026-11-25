// The town: one building per DAG node on a fixed layout derived from the DAG
// (columns by depth, rows grouped by topic), so it is the same for every
// player. Roads are prerequisite edges, drawn as each prerequisite is built.
// A node shows as a construction site once a road reaches it; beyond that,
// fog. Placeholder art: shapes and colours by topic.

import type { Node } from "../content/schema";

export type NodeView = {
  node: Node;
  built: boolean;
  laid: boolean;
  visible: boolean;
  choosable: boolean;
  findings: boolean;
  fill: number;
};

const COL = 190, ROW = 112, PADX = 90, PADY = 70;

export function layout(nodes: Node[]): { pos: Record<string, { x: number; y: number }>; width: number; height: number; wonder: { x: number; y: number } } {
  const byId = new Map(nodes.map((n) => [n.id, n]));
  const depth = new Map<string, number>();
  const d = (id: string): number => {
    if (depth.has(id)) return depth.get(id)!;
    const n = byId.get(id)!;
    const v = n.prereqs.length ? 1 + Math.max(...n.prereqs.map(d)) : 0;
    depth.set(id, v);
    return v;
  };
  nodes.forEach((n) => d(n.id));
  const topics = [...new Set(nodes.map((n) => n.topic))];
  const cols: Node[][] = [];
  for (const n of nodes) (cols[depth.get(n.id)!] ??= []).push(n);
  const pos: Record<string, { x: number; y: number }> = {};
  let rows = 0;
  cols.forEach((col, c) => {
    col.sort((a, b) => topics.indexOf(a.topic) - topics.indexOf(b.topic) || a.id.localeCompare(b.id));
    col.forEach((n, r) => (pos[n.id] = { x: PADX + c * COL, y: PADY + r * ROW + (c % 2) * 28 }));
    rows = Math.max(rows, col.length);
  });
  const width = PADX * 2 + cols.length * COL + 60;
  const height = PADY * 2 + Math.max(rows, 2) * ROW;
  return { pos, width, height, wonder: { x: PADX + cols.length * COL + 20, y: height / 2 - 20 } };
}

export function topicHue(topic: string, topics: string[]): number {
  return Math.round((topics.indexOf(topic) * 360) / Math.max(topics.length, 1) + 25) % 360;
}

function Building({ v, hue, at, onClick, selected }: { v: NodeView; hue: number; at: { x: number; y: number }; onClick: () => void; selected: boolean }) {
  const { node } = v;
  const cls = ["bld", v.built ? "built" : v.laid ? "laid" : "site", v.choosable ? "choosable" : "", v.findings ? "findings" : "", selected ? "sel" : ""].join(" ");
  const fill = `hsl(${hue} 55% 62%)`, roof = `hsl(${hue} 45% 38%)`;
  const shape = Math.abs([...node.topic].reduce((a, c) => a * 31 + c.charCodeAt(0), 7)) % 3;
  return (
    <g className={cls} transform={`translate(${at.x},${at.y})`} onClick={onClick} role="button" aria-label={node.title} tabIndex={0} onKeyDown={(e) => e.key === "Enter" && onClick()}>
      <ellipse cx={0} cy={30} rx={48} ry={12} className="plot" />
      {v.built ? (
        <g>
          {shape === 0 && <><rect x={-28} y={-12} width={56} height={40} fill={fill} rx={3} /><path d="M-34 -10 L0 -36 L34 -10 Z" fill={roof} /></>}
          {shape === 1 && <><rect x={-22} y={-30} width={44} height={58} fill={fill} rx={3} /><rect x={-26} y={-36} width={52} height={10} fill={roof} rx={2} /><rect x={-6} y={8} width={12} height={20} fill={roof} /></>}
          {shape === 2 && <><rect x={-32} y={-4} width={64} height={32} fill={fill} rx={3} /><path d="M-32 -4 Q0 -40 32 -4 Z" fill={roof} /><circle cx={0} cy={-14} r={5} fill="var(--canvas)" /></>}
        </g>
      ) : (
        <g className="scaffold">
          <rect x={-28} y={-14} width={56} height={42} rx={3} fill="none" strokeDasharray="5 4" />
          {v.laid && <path d="M-28 28 L28 -14 M-28 -14 L28 28" strokeDasharray="3 4" />}
        </g>
      )}
      <text y={52} textAnchor="middle" className="label">{node.title.length > 28 ? node.title.slice(0, 26) + "…" : node.title}</text>
      {v.built && (
        <g transform="translate(-30,-52)" className="bar">
          <rect width={60} height={7} rx={3.5} className="bar-bg" />
          <rect width={60 * v.fill} height={7} rx={3.5} className="bar-fg" />
        </g>
      )}
      {v.findings && <g transform="translate(30,-46)" className="badge"><circle r={11} /><text y={4.5} textAnchor="middle">★</text></g>}
      {v.choosable && <g transform="translate(0,-34)" className="tag"><rect x={-26} y={-11} width={52} height={20} rx={10} /><text y={4} textAnchor="middle">{v.laid ? "retry" : "build"}</text></g>}
    </g>
  );
}

export function Town(props: { views: NodeView[]; selected?: string; onSelect: (id: string) => void; wonderOpen: boolean; onWonder: () => void }) {
  const nodes = props.views.map((v) => v.node);
  const { pos, width, height, wonder } = layout(nodes);
  const topics = [...new Set(nodes.map((n) => n.topic))];
  const byId = new Map(props.views.map((v) => [v.node.id, v]));
  return (
    <div className="townwrap">
      <svg className="town" viewBox={`0 0 ${width + 80} ${height}`} width={width + 80} height={height}>
        <rect width={width + 80} height={height} className="ground" />
        {props.views.filter((v) => v.visible).flatMap((v) =>
          v.node.prereqs.filter((p) => byId.get(p)?.built).map((p) => {
            const a = pos[p], b = pos[v.node.id];
            const mx = (a.x + b.x) / 2;
            return <path key={`${p}-${v.node.id}`} className="road" d={`M${a.x + 30} ${a.y + 22} C${mx} ${a.y + 22}, ${mx} ${b.y + 22}, ${b.x - 30} ${b.y + 22}`} />;
          }),
        )}
        {props.views.map((v) =>
          v.visible ? (
            <Building key={v.node.id} v={v} hue={topicHue(v.node.topic, topics)} at={pos[v.node.id]} selected={props.selected === v.node.id} onClick={() => props.onSelect(v.node.id)} />
          ) : (
            <g key={v.node.id} className="fog" transform={`translate(${pos[v.node.id].x},${pos[v.node.id].y})`}>
              <circle r={34} cx={-14} cy={6} /><circle r={30} cx={18} cy={0} /><circle r={24} cx={2} cy={-16} />
            </g>
          ),
        )}
        <g className={`wonder ${props.wonderOpen ? "open" : ""}`} transform={`translate(${wonder.x},${wonder.y})`} onClick={props.onWonder} role="button" aria-label="The wonder">
          <ellipse cx={0} cy={60} rx={70} ry={16} className="plot" />
          <path d="M-40 58 L-40 -10 L0 -70 L40 -10 L40 58 Z" className="wonder-shape" />
          <text y={86} textAnchor="middle" className="label">The wonder</text>
        </g>
      </svg>
    </div>
  );
}
