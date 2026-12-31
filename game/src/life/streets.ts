// Walking the city: the streets as points and the links between them (the town's layout.json, y down), and the shortest way along them from any
// spot to any other. A spot off the streets is reached straight from the nearest place on a street.

export type XY = { x: number; y: number };
export type Streets = { points: XY[]; links: [number, number][] };
/** A way to walk: its corners, and how far along it each corner is. */
export type Way = { at: XY[]; far: number[]; length: number };

const gap = (a: XY, b: XY) => Math.hypot(a.x - b.x, a.y - b.y);

/** The place on a street nearest to a spot: which join it is on, and where. */
function onto(s: Streets, p: XY): { join: number; at: XY } {
  let best = { join: -1, at: p }, least = Infinity;
  s.links.forEach(([i, j], join) => {
    const a = s.points[i], b = s.points[j], L = gap(a, b) ** 2;
    const k = L ? Math.max(0, Math.min(1, ((p.x - a.x) * (b.x - a.x) + (p.y - a.y) * (b.y - a.y)) / L)) : 0;
    const at = { x: a.x + (b.x - a.x) * k, y: a.y + (b.y - a.y) * k }, d = gap(at, p);
    if (d < least) { least = d; best = { join, at }; }
  });
  return best;
}

export function wayAlong(corners: XY[]): Way {
  const at = corners.filter((c, i) => i === 0 || gap(c, corners[i - 1]) > 1e-9);
  const far = [0];
  for (let i = 1; i < at.length; i++) far.push(far[i - 1] + gap(at[i], at[i - 1]));
  return { at, far, length: far[far.length - 1] };
}

/** Every point's neighbors and how far each is; the streets don't change, so it is worked out once. */
const joined = new WeakMap<Streets, [number, number][][]>();
function neighbors(s: Streets): [number, number][][] {
  let all = joined.get(s);
  if (!all) {
    joined.set(s, (all = s.points.map(() => [])));
    for (const [i, j] of s.links) { const d = gap(s.points[i], s.points[j]); all[i].push([j, d]); all[j].push([i, d]); }
  }
  return all;
}
/** How far every point of the streets is from a spot on one of their joins, and the point before it on the way there. */
function spread(s: Streets, from: { join: number; at: XY }): { dist: number[]; back: number[] } {
  const next = neighbors(s), dist = s.points.map(() => Infinity), back = s.points.map(() => -1);
  // a heap of points to go on from, the nearest first
  const heap: [number, number][] = [];
  const push = (d: number, i: number) => {
    let k = heap.push([d, i]) - 1;
    for (let up = (k - 1) >> 1; k > 0 && heap[up][0] > heap[k][0]; k = up, up = (k - 1) >> 1) [heap[k], heap[up]] = [heap[up], heap[k]];
  };
  const pop = () => {
    const top = heap[0], last = heap.pop()!;
    if (heap.length) {
      heap[0] = last;
      for (let k = 0; ;) {
        let c = 2 * k + 1;
        if (c + 1 < heap.length && heap[c + 1][0] < heap[c][0]) c++;
        if (c >= heap.length || heap[c][0] >= heap[k][0]) break;
        [heap[k], heap[c]] = [heap[c], heap[k]]; k = c;
      }
    }
    return top;
  };
  for (const i of s.links[from.join]) { dist[i] = gap(from.at, s.points[i]); push(dist[i], i); }
  while (heap.length) {
    const [d, u] = pop();
    if (d > dist[u]) continue;
    for (const [v, far] of next[u]) if (d + far < dist[v]) { dist[v] = d + far; back[v] = u; push(dist[v], v); }
  }
  return { dist, back };
}
/** The end of a join by which it is shorter to reach a spot on it. */
const nearer = (s: Streets, dist: number[], b: { join: number; at: XY }) => {
  const [i, j] = s.links[b.join];
  return dist[i] + gap(s.points[i], b.at) <= dist[j] + gap(s.points[j], b.at) ? i : j;
};

/** The shortest way from one spot to another along the streets; undefined when no street joins them. */
export function way(s: Streets, from: XY, to: XY): Way | undefined {
  if (gap(from, to) < 1e-9) return wayAlong([from]);
  const a = onto(s, from), b = onto(s, to);
  if (a.join < 0) return undefined;
  if (a.join === b.join) return wayAlong([from, a.at, b.at, to]);
  const { dist, back } = spread(s, a), end = nearer(s, dist, b);
  if (dist[end] === Infinity) return undefined;
  const mid: XY[] = [];
  for (let u = end; u >= 0; u = back[u]) mid.unshift(s.points[u]);
  return wayAlong([from, a.at, ...mid, b.at, to]);
}

/** Measures how far it is to walk from one spot to any other, Infinity when no street joins them. */
export function walks(s: Streets): (from: XY, to: XY) => number {
  const spots = new Map<string, { join: number; at: XY }>(), known = new Map<string, number[]>();
  const spot = (p: XY) => { const k = `${p.x},${p.y}`; let o = spots.get(k); if (!o) spots.set(k, (o = onto(s, p))); return o; };
  return (from, to) => {
    if (gap(from, to) < 1e-9) return 0;
    const a = spot(from), b = spot(to), ends = gap(from, a.at) + gap(b.at, to);
    if (a.join < 0) return Infinity;
    if (a.join === b.join) return ends + gap(a.at, b.at);
    const k = `${from.x},${from.y}`;
    let dist = known.get(k);
    if (!dist) known.set(k, (dist = spread(s, a).dist));
    const end = nearer(s, dist, b);
    return ends + dist[end] + gap(s.points[end], b.at);
  };
}

/** Where someone is after walking so far, and which way they face: 0 to us, 1 right, 2 away, 3 left. */
export function along(w: Way, far: number): XY & { face: number } {
  const n = w.at.length;
  if (n < 2) return { ...w.at[0], face: 0 };
  let i = 1;
  while (i < n - 1 && w.far[i] < far) i++;
  const a = w.at[i - 1], b = w.at[i], k = Math.min(1, Math.max(0, (far - w.far[i - 1]) / (w.far[i] - w.far[i - 1])));
  const dx = b.x - a.x, dy = b.y - a.y;
  return { x: a.x + dx * k, y: a.y + dy * k, face: Math.abs(dx) >= Math.abs(dy) ? (dx > 0 ? 1 : 3) : dy > 0 ? 0 : 2 };
}
