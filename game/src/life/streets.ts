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

/** The shortest way from one spot to another along the streets; undefined when no street joins them. */
export function way(s: Streets, from: XY, to: XY): Way | undefined {
  if (gap(from, to) < 1e-9) return wayAlong([from]);
  const a = onto(s, from), b = onto(s, to);
  if (a.join < 0) return undefined;
  if (a.join === b.join) return wayAlong([from, a.at, b.at, to]);
  const dist = s.points.map(() => Infinity), back = s.points.map(() => -1), done = new Set<number>();
  for (const i of s.links[a.join]) dist[i] = gap(a.at, s.points[i]);
  for (;;) {
    let u = -1;
    s.points.forEach((_, i) => { if (!done.has(i) && dist[i] < Infinity && (u < 0 || dist[i] < dist[u])) u = i; });
    if (u < 0) break;
    done.add(u);
    for (const [i, j] of s.links) {
      const v = i === u ? j : j === u ? i : -1;
      if (v < 0) continue;
      const d = dist[u] + gap(s.points[u], s.points[v]);
      if (d < dist[v]) { dist[v] = d; back[v] = u; }
    }
  }
  const [i, j] = s.links[b.join];
  const end = dist[i] + gap(s.points[i], b.at) <= dist[j] + gap(s.points[j], b.at) ? i : j;
  if (dist[end] === Infinity) return undefined;
  const mid: XY[] = [];
  for (let u = end; u >= 0; u = back[u]) mid.unshift(s.points[u]);
  return wayAlong([from, a.at, ...mid, b.at, to]);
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
