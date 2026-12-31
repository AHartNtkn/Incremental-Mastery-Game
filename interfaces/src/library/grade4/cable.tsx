// "Cable": a cable has to reach across m spans, all of one length. It winds round a dial, ten links of one size to a turn.
// The player pulls its end straight to as many as they reckon, and the cable follows round. Squeezing the full turns
// closes each into one link of the next size, which waits beside that size's dial. A pull there takes the waiting links
// first, so it has to be reckoned with them. Links that fill no turn stay behind and are what hangs at that size; coils
// left on a dial do not hang. The lens on the cable below says which size lies on the dial. The screen works nothing out:
// how far to pull is the player's, and coils go nowhere by themselves.
// The spans' digits may be given, or be sockets: for one of the loose digits beside the dial, or for the number of links
// that hang at one size of the cable itself, so that what is made becomes what has to be reckoned with next. The number
// of spans may be a socket too. The cable may be finished, in part or whole: at a finished size the dial has a line out
// to where a pull must end to leave as many links as hang there, so a digit can be tried by pulling out what it makes.
// Beside the dial stands something of the world as big as the links on it, true to size; a squeeze takes the view ten
// times farther off, and what stood there is a speck beside the next.
// Once handed in, the cable is hung over the spans and the picture dives to its end, ten times closer each time, until
// the end is seen to meet the last pylon or not.
import { translate, type Svgx } from "dragology";
import { C, WOOD, digit, dots, slot, tile, wanted } from "../look";
import { thing } from "./ten_times";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

type S = {
  /** The length of a span as written: digits, "?" for a loose digit, "A" to "F" for what hangs at size 0 to 5. */
  a?: string;
  /** The number of spans, or that it is a socket for a loose digit. */
  m?: number | "?";
  /** The loose digits, and the sockets some lie in: a place of the span as written, or "m". */
  tiles: string[];
  laid: Record<string, number>;
  /** The links of each size that are finished and stay as they are. */
  done: (number | null)[];
  /** The links pulled out on each size's dial, ones first; null where nothing has been pulled. */
  n: (number | null)[];
  /** The links each size got from the coils of the size below, and how many of them a pull has taken. */
  came: number[];
  took: number[];
  /** The size on the dial. */
  at: number;
  /** Once handed in: how many ticks have played. */
  ran?: number;
};
const sizes = (a?: string) => Math.max(5, (a?.length ?? 0) + 1);
const loose = (n: number) => n % 10, coils = (n: number) => Math.floor(n / 10);
const lies = (s: S, k: number) => s.done[k] ?? s.n[k] ?? 0;
/** What hangs: the loose links of every size. What waits does not hang until it is pulled out. */
const hangs = (s: S) => s.n.reduce<number>((t, _, k) => t + loose(lies(s, k)) * 10 ** k, 0);
const touched = (s: S, k: number) => s.done[k] !== null || s.n[k] !== null;
const spans = (s: S): number | undefined => (s.m === "?" ? (s.laid.m === undefined ? undefined : Number(s.tiles[s.laid.m]) || undefined) : s.m);
/** The size of the cable that a place of the span repeats. */
const echo = (c: string) => (c >= "A" && c <= "F" ? c.charCodeAt(0) - 65 : undefined);
/** The digits of a span as they stand; undefined where a socket is empty. */
const digitsOf = (s: S): (string | undefined)[] => [...(s.a ?? "")].map((c, i) => {
  const k = echo(c);
  if (k !== undefined) return s.done[k] !== null || s.n[k] !== null ? String(loose(lies(s, k))) : undefined;
  return c === "?" ? (s.laid[i] === undefined ? undefined : s.tiles[s.laid[i]]) : c;
});
const span = (s: S) => Number(digitsOf(s).map((d) => d ?? "0").join("") || "0");

// ---- where things are ----------------------------------------------------------------------------------------------
const W = 980, H = 656;
const SKY = { h: 148, ground: 104, ring: 18 };
const PITCH = 48;
/** The dial the cable winds round: ten links to a turn, from the top. */
const DIAL = { x: 456, y: 361, r: 204, out: 180 };
/** With m spans no size can take more than 10m - 1 links, so the dial has a turn for every span. */
const turns = (s: S) => (typeof s.m === "number" ? s.m : 9);
const most = (s: S) => 10 * turns(s) - 1;
const gap = (s: S) => Math.min(30, 136 / turns(s));
/** Where the cable is, from the middle of the dial, with `n` links out. */
function round(s: S, n: number) {
  const r = DIAL.out - gap(s) * (turns(s) - n / 10), t = (n / 5 - 0.5) * Math.PI;
  return { x: r * Math.cos(t), y: r * Math.sin(t) };
}
/** Where the links wait that came from the size below. */
const WAIT: Rect = { x: 712, y: 158, w: 260, h: 100 };
const VIEW: Rect = { x: 712, y: 270, w: 260, h: 282 };
const waiting = (i: number) => ({ x: WAIT.x + 37 + (i % 4) * 62, y: WAIT.y + 29 + Math.floor(i / 4) * 42 });
const AROUND: Rect = { x: DIAL.x - DIAL.r, y: DIAL.y - DIAL.r, w: 2 * DIAL.r, h: 2 * DIAL.r };
const LINE = { y: 572, h: 80 };
/** The cable below: nine links' room for each size, which grow to the left. */
const SMALL = [9, 12, 15.5, 19.5, 24];
function station(s: S, k: number): Rect {
  const all = s.n.map((_, i) => 9 * (SMALL[i] ?? 24) + 18), total = all.reduce((a, b) => a + b, 0), f = Math.min(1, W / total);
  return { x: (W + total * f) / 2 - all.slice(0, k + 1).reduce((a, b) => a + b, 0) * f, y: LINE.y, w: all[k] * f, h: LINE.h };
}
const post = (i: number, m: number) => 34 + (i * (W - 68)) / m;
/** The place `p` of the number on span `i`, its size following the room between two pylons. */
function plate(s: S, i: number, p: number): Rect {
  const m = spans(s) ?? 1, len = s.a?.length ?? 4, w = Math.min(34, ((W - 68) / m - 10) / len), h = 36;
  return { x: (post(i, m) + post(i + 1, m)) / 2 - (w * len) / 2 + p * w, y: 108, w: w - 1, h };
}
const SIGN: Rect = { x: 120, y: 166, w: 40, h: 50 };
const RACK: Rect = { x: 10, y: 262, w: 190, h: 276 };
const inRack = (i: number): Rect => ({ x: RACK.x + 14 + (i % 3) * 57, y: RACK.y + 14 + Math.floor(i / 3) * 64, w: 48, h: 54 });

// ---- links ---------------------------------------------------------------------------------------------------------
const METAL = ["#fb923c", "#60a5fa", "#34d399", "#fde047", "#c084fc", "#f472b6"];
const DARK = ["#9a3412", "#1d4ed8", "#047857", "#854d0e", "#6b21a8", "#9d174d"];
const PALE = ["#ffedd5", "#dbeafe", "#d1fae5", "#fef9c3", "#f3e8ff", "#fce7f3"];
const n2 = (x: number) => x.toFixed(2);
const RX = 0.56, RY = 0.27;
const ring = (cx: number, w: number) => `M${n2(cx - RX * w)} 0a${n2(RX * w)} ${n2(RY * w)} 0 1 0 ${n2(2 * RX * w)} 0a${n2(RX * w)} ${n2(RY * w)} 0 1 0 ${n2(-2 * RX * w)} 0`;
const ten = (cx: number, w: number) => Array.from({ length: 10 }, (_, j) => `M${n2(cx + RX * w * Math.cos((j / 5) * Math.PI))} ${n2(RY * w * Math.sin((j / 5) * Math.PI))}h.01`).join("");
/** Links of size `k`, `w` wide, at these places along a line. One of any size but the ones is made of ten smaller. */
function links(k: number, w: number, xs: number[]): Svgx {
  const d = xs.map((x) => ring(x, w)).join("");
  return (
    <g>
      <path d={d} fill="none" stroke={DARK[k % 6]} strokeWidth={w * 0.17} />
      <path d={d} fill="none" stroke={METAL[k % 6]} strokeWidth={w * 0.11} />
      <path d={k > 0 ? xs.map((x) => ten(x, w)).join("") : "M0 0"} fill="none" stroke={DARK[(k + 5) % 6]} strokeWidth={w * 0.085} strokeLinecap="round" />
    </g>);
}
/** Links `from` to `to` of size `k` as they lie on the dial: each a tenth of a turn long. */
function wound(s: S, k: number, from: number, to: number): Svgx {
  const g = gap(s), ry = Math.min(11, g * 0.34), d: string[] = [], beads: string[] = [];
  for (let i = from; i < to; i++) {
    const a = round(s, i), b = round(s, i + 1), mid = round(s, i + 0.5), len = Math.hypot(b.x - a.x, b.y - a.y), t = Math.atan2(b.y - a.y, b.x - a.x);
    const rx = len * 0.55, ux = Math.cos(t) * rx, uy = Math.sin(t) * rx, deg = n2((t * 180) / Math.PI), e = `a${n2(rx)} ${n2(ry)} ${deg} 1 0 `;
    d.push(`M${n2(mid.x - ux)} ${n2(mid.y - uy)}${e}${n2(2 * ux)} ${n2(2 * uy)}${e}${n2(-2 * ux)} ${n2(-2 * uy)}`);
    if (k > 0) for (let j = 0; j < 10; j++) {
      const p = rx * Math.cos((j / 5) * Math.PI), q = ry * Math.sin((j / 5) * Math.PI);
      beads.push(`M${n2(mid.x + p * Math.cos(t) - q * Math.sin(t))} ${n2(mid.y + p * Math.sin(t) + q * Math.cos(t))}h.01`);
    }
  }
  const w = Math.min(6.5, g * 0.22);
  return (
    <g fill="none">
      <path d={d.join("")} stroke={DARK[k % 6]} strokeWidth={w * 1.5} />
      <path d={d.join("")} stroke={METAL[k % 6]} strokeWidth={w} />
      <path d={beads.join("") || "M0 0"} stroke={DARK[(k + 5) % 6]} strokeWidth={w * 0.75} strokeLinecap="round" />
    </g>);
}
/** The track of the cable from `from` to `to` links. */
const track = (s: S, from: number, to: number) => `M${Array.from({ length: (to - from) * 4 + 1 }, (_, i) => { const p = round(s, from + i / 4); return `${n2(p.x)} ${n2(p.y)}`; }).join("L")}`;
/** The cable's end: what the player holds, and what has to meet the last pylon. */
const hook = (r: number, fill = C.accent, told?: number): Svgx => (
  <g>
    <path d={`M${-2 * r} 0H0`} stroke={fill} opacity={told === undefined ? 1 : 0} strokeWidth={r * 0.45} strokeLinecap="round" />
    <circle r={r} fill={fill} stroke="#fff" strokeWidth={r * 0.23} />
    <path d={`M${-r * 0.3} ${-r * 0.4}L${r * 0.15} 0L${-r * 0.3} ${r * 0.4}`} fill="none" stroke="#fff" strokeWidth={r * 0.24} strokeLinecap="round" strokeLinejoin="round" opacity={told ? 0 : 1} />
    <text transform={translate(0, r * 0.4)} textAnchor="middle" fontSize={14} fontWeight={700} fill="#fff">{told ? String(told) : ""}</text>
  </g>);

// ---- drops ---------------------------------------------------------------------------------------------------------
const step = { skill: "along.1" };
const at = <T,>(xs: T[], k: number, v: T) => xs.map((x, i) => (i === k ? v : x));
const sockets = (s: S) => [...[...(s.a ?? "")].flatMap((c, p) => (c === "?" ? [String(p)] : [])), ...(s.m === "?" ? ["m"] : [])];
/** The places a socket is seen at: on every span. */
const seen = (s: S, name: string): Rect[] => (name === "m" ? [SIGN] : Array.from({ length: spans(s) ?? 1 }, (_, i) => plate(s, i, Number(name))));
const lay = (s: S, t: number, name?: string): S => {
  const from = Object.keys(s.laid).find((k) => s.laid[k] === t), laid = { ...s.laid };
  if (from !== undefined) delete laid[from];
  if (name !== undefined) { if (laid[name] !== undefined && from !== undefined) laid[from] = laid[name]; laid[name] = t; }
  return { ...s, laid };
};
function drops(s: S): Drop<S>[] {
  if (s.ran !== undefined || s.a === undefined || s.m === undefined) return [];
  const out: Drop<S>[] = [], k = s.at, here = s.n[k] ?? 0;
  const c = coils(here), up = k + 1;
  /** With every full turn squeezed. What was pulled at the next size stays until it is pulled anew. */
  const squeezed: S | undefined = c && up < s.n.length
    ? { ...s, at: up, n: at(s.n, k, loose(here)), took: at(at(s.took, k, Math.min(s.took[k], loose(here))), up, 0), came: at(s.came, up, c) } : undefined;
  s.n.forEach((_, i) => {
    if (i === k) return;
    if (i === up && squeezed) return void out.push({ piece: "lens", step, to: squeezed }, { piece: `hung${i}`, step, zone: AROUND, to: squeezed });
    out.push({ piece: "lens", step: "move", to: { ...s, at: i } });
    out.push({ piece: `hung${i}`, step: "move", zone: AROUND, to: { ...s, at: i } });
  });
  s.tiles.forEach((_, t) => {
    const from = Object.keys(s.laid).find((x) => s.laid[x] === t);
    const copies = from === undefined || from === "m" ? 1 : spans(s) ?? 1;
    for (let i = 0; i < copies; i++) {
      for (const name of sockets(s)) if (name !== from) for (const zone of seen(s, name)) out.push({ piece: `loose${t}.${i}`, step, zone, to: lay(s, t, name) });
      if (from !== undefined) out.push({ piece: `loose${t}.${i}`, step: "move", zone: RACK, to: lay(s, t) });
    }
  });
  for (let v = 0; v <= most(s); v++) if (v !== here) out.push({ piece: "end", step, to: { ...s, n: at(s.n, k, v), took: at(s.took, k, Math.min(v, s.came[k])) } });
  if (squeezed) for (let r = 0; r < c; r++) out.push({ piece: `coil${k}.${r}`, step, blend: true, to: squeezed });
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const NIGHT = "#1e2a4a", IRON = "#8fa3c8", LAMP = "#fde68a";
const pylon = (): Svgx => <path d="M-9 86L-3 0h6L9 86M-7 60L5 34M7 60L-5 34" fill="none" stroke={IRON} strokeWidth={3} strokeLinejoin="round" />;
/** Once the picture has shown that the cable misses: the first size, from the ones up, that hangs wrong. */
function wrong(s: S): number {
  if (s.ran === undefined) return -1;
  const t = timing(s), need = String(span(s) * (spans(s) ?? 1));
  return !t.meets && s.ran >= t.fly + t.dive ? s.n.findIndex((_, k) => loose(lies(s, k)) !== Number(need[need.length - 1 - k] ?? 0)) : -1;
}
/** Whether the player put a digit in the place of the span that made size `k` hang wrong: then the mark goes there. */
const mine = (s: S, k: number) => s.done[k] !== null && s.a?.[s.a.length - 1 - k] === "?";
/** The hung cable's line, up to `q` spans: always the same number of points, so that it grows smoothly. */
function sag(m: number, q: number): string {
  const f = (W - 68) / m, out: string[] = [];
  for (let i = 0; i <= m * 8; i++) {
    const t = Math.min(i / 8, q), u = t - Math.floor(t);
    out.push(`${n2(34 + t * f)} ${n2(SKY.ring + 26 * 4 * u * (1 - u))}`);
  }
  return `M${out.join("L")}${q > m ? `L${n2(Math.min(W - 4, 34 + q * f))} ${SKY.ring + 14}` : `L${out[out.length - 1]}`}`;
}
/** A place of the span that repeats what hangs at size `k`: a socket ringed in that size's colour until it does. */
const echoed = (r: Rect, k: number, d?: string): Svgx => (
  <g>
    <rect width={r.w} height={r.h} rx={7} fill={d === undefined ? "#33436b" : PALE[k % 6]} stroke={METAL[k % 6]} strokeWidth={3} />
    <ellipse transform={translate(r.w / 2, r.h / 2)} rx={r.w * 0.3} ry={r.w * 0.16} fill="none" stroke={METAL[k % 6]} strokeWidth={3} opacity={d === undefined ? 1 : 0} />
    <text transform={translate(r.w / 2, r.h * 0.72)} textAnchor="middle" fontSize={Math.min(22, r.w * 0.95)} fontWeight={700} fill={C.ink}>{d ?? ""}</text>
  </g>);
const big = (d: string, r: Rect, up: boolean): Svgx => tile(d, { w: r.w, h: r.h }, up, Math.min(30, r.h * 0.6, r.w * 0.95));

function sky(s: S): Svgx {
  const m = spans(s) ?? 1, t = s.ran === undefined ? undefined : timing(s), ds = digitsOf(s);
  const q = t ? (Math.min(1, s.ran! / t.fly) * hangs(s)) / Math.max(1, span(s) * m) : 0;
  const lit = t && t.meets ? Math.max(0, s.ran! - t.fly - t.dive) : 0;
  return (
    <g id="sky">
      <rect width={W} height={SKY.h} rx={14} fill={NIGHT} />
      <path d={`M0 ${SKY.ground}h${W}v${SKY.h - SKY.ground - 14}a14 14 0 0 1 -14 14h${28 - W}a14 14 0 0 1 -14 -14z`} fill="#0f172a" />
      <g>
        {Array.from({ length: m + 1 }, (_, i) => (
          <g transform={translate(post(i, m), SKY.ring)}>{pylon()}<circle r={5} fill={NIGHT} stroke="#e2e8f0" strokeWidth={2.5} /></g>))}
      </g>
      <g id={`cable${m}`}><path d={sag(m, Math.min(q * m, m + 0.4))} fill="none" stroke="#e2e8f0" strokeWidth={3} strokeLinejoin="round" opacity={t ? 1 : 0} /></g>
      <g>
        {Array.from({ length: m * 5 }, (_, i) => {
          const u = ((i % 5) + 1) / 6, on = lit > Math.floor(i / 5);
          return (
            <g transform={translate(post(Math.floor(i / 5) + u, m), SKY.ring + 104 * u * (1 - u) + 5)} opacity={on ? 1 : 0}>
              <circle r={11} fill={LAMP} opacity={0.3} /><circle r={4.5} fill={LAMP} />
            </g>);
        })}
      </g>
      <g>
        {Array.from({ length: m }, (_, i) => (
          <g id={`span${i}`}>
            {s.a === undefined ? wanted(plate(s, i, 0)) : [...s.a].map((c, p) => {
              const r = plate(s, i, p), k = echo(c);
              return <g id={`plate${i}.${p}`} transform={translate(r.x, r.y)}>{k !== undefined ? echoed(r, k, ds[p]) : c === "?" ? slot({ x: 0, y: 0, w: r.w, h: r.h }) : digit(c, { w: r.w, h: r.h })}</g>;
            })}
          </g>))}
      </g>
    </g>);
}

/** The number of spans, and the loose digits. */
function beside(s: S, ui: Ui): Svgx[] {
  const lost = s.tiles.length > 0, off = wrong(s), bad = off >= 0 && mine(s, off) ? String(s.a!.length - 1 - off) : undefined;
  return [
    <g id="sign" opacity={s.ran === undefined ? 1 : 0}>
      <rect transform={translate(10, SKY.h + 10)} width={190} height={66} rx={12} fill="#f1f5f9" stroke={C.line} strokeWidth={1.5} />
      <path d="M30 210L35 176L40 210M84 210L89 176L94 210M35 176Q62 204 89 176" fill="none" stroke="#475569" strokeWidth={3} strokeLinecap="round" strokeLinejoin="round" />
      <g transform={translate(SIGN.x, SIGN.y)}>{s.m === "?" || s.m === undefined ? slot({ x: 0, y: 0, w: SIGN.w, h: SIGN.h }) : digit(s.m, SIGN)}</g>
    </g>,
    <g id="rack" opacity={lost && s.ran === undefined ? 1 : 0}>
      <rect transform={translate(RACK.x, RACK.y)} width={RACK.w} height={RACK.h} rx={12} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
      <g>{s.tiles.map((_, i) => { const r = inRack(i); return <rect transform={translate(r.x - 2, r.y - 2)} width={r.w + 4} height={r.h + 4} rx={9} fill={WOOD.floor} />; })}</g>
    </g>,
    ...s.tiles.flatMap((d, t) => {
      const from = Object.keys(s.laid).find((x) => s.laid[x] === t), places = from === undefined ? [inRack(t)] : seen(s, from);
      const on = s.ran === undefined || (from !== undefined && from !== "m");
      return places.map((r, i) => <g {...ui.piece(`loose${t}.${i}`)} opacity={on ? 1 : 0} transform={translate(r.x, r.y)}>{big(d, r, true)}
        <rect transform={translate(-1, -1)} width={r.w + 2} height={r.h + 2} rx={8} fill="none" stroke="#dc2626" strokeWidth={4} strokeDasharray="7 4" opacity={bad !== undefined && from === bad ? 1 : 0} /></g>);
    })];
}

/** Which of the things of the world a table shows: it goes by the numbers, so that others turn up with others. */
const which = (s: S) => [...(s.a ?? ""), ...s.tiles, String(s.m ?? 0)].reduce((t, c) => t + c.charCodeAt(0), 0);
/** Something as big as the links on the dial, and at its foot what stood there before, ten times smaller. */
function view(s: S): Svgx {
  return (
    <g id="view" transform={translate(VIEW.x, VIEW.y)} opacity={s.ran === undefined ? 1 : 0}>
      <defs><clipPath id="porthole"><rect width={VIEW.w} height={VIEW.h} rx={16} /></clipPath></defs>
      <g clipPath="url(#porthole)">
        <rect width={VIEW.w} height={VIEW.h} fill={NIGHT} />
        <g>{Array.from({ length: 9 }, (_, i) => <circle transform={translate((i * 67 + 13) % VIEW.w, (i * 41 + 9) % 170)} r={1.2} fill="#cbd5e1" opacity={0.6} />)}</g>
        <rect transform={translate(0, 232)} width={VIEW.w} height={VIEW.h - 232} fill="#0f172a" />
        <g>{s.n.map((_, k) => {
          const f = 10 ** Math.max(-2, Math.min(1, k - s.at));
          return <g transform={`translate(${k < s.at ? 34 : 130}, 232)scale(${f * 1.35})`} opacity={k === s.at || k === s.at - 1 ? 1 : 0}>{thing(k, which(s) + k)}</g>;
        })}</g>
        <g transform={`translate(130, 257)scale(1.3)`}>{links(s.at, PITCH, [0])}</g>
      </g>
    </g>);
}

function reel(s: S, ui: Ui): Svgx[] {
  const k = s.at, fixed = s.done[k] !== null, n = s.n[k] ?? 0, full = coils(n), rest = loose(n), e = round(s, n), l = station(s, k), g = gap(s), all = turns(s);
  /** One full turn, at its place or squeezed into the link it closes into. */
  const turn = (id: string, t: number, size: number, on: boolean, props: Record<string, unknown>) => {
    const p = on ? DIAL : waiting(t), r = DIAL.out - g * (all - t - 0.5);
    return (
      <g {...props} id={id} transform={`translate(${p.x}, ${p.y})scale(${on ? 1 : n2((RX * PITCH) / r)}, ${on ? 1 : n2((RY * PITCH) / r)})`} opacity={on ? 1 : 0} pointerEvents={on ? undefined : "none"}>
        <circle r={t ? 0 : r} fill="transparent" />
        <path d={track(s, 10 * t, 10 * t + 10)} fill="none" stroke={DARK[(size + 1) % 6]} strokeWidth={g - 1} />
        <path d={track(s, 10 * t, 10 * t + 10)} fill="none" stroke={PALE[(size + 1) % 6]} strokeWidth={g - 4} />
        {wound(s, size, 10 * t, 10 * t + 10)}
      </g>);
  };
  const end = ui.piece("end"), grip = { ...end, dragologyZIndex: (end.dragologyZIndex as string | false) || 1 }; // over the last turn, which it may end
  return [
    <g id="beam"><path d={`M${n2(l.x + 6)} ${LINE.y}L${DIAL.x - 150} ${DIAL.y + 130}H${DIAL.x + 150}L${n2(l.x + l.w - 6)} ${LINE.y}z`} fill="#dbeafe" /></g>,
    <g id="reel" transform={translate(DIAL.x, DIAL.y)}>
      <circle r={DIAL.r} fill="#eef2f7" stroke={C.accent} strokeWidth={3} />
      <path d={track(s, 0, 10 * all)} fill="none" stroke="#dbe3ed" strokeWidth={g - 3} />
      <g>{Array.from({ length: 10 }, (_, d) => {
        const x = Math.cos((d / 5 - 0.5) * Math.PI), y = Math.sin((d / 5 - 0.5) * Math.PI);
        return (
          <g>
            <path d={`M${n2(x * 34)} ${n2(y * 34)}L${n2(x * 184)} ${n2(y * 184)}`} stroke="#fff" strokeWidth={2.5} />
            <text transform={translate(x * 193, y * 193 + 6)} textAnchor="middle" fontSize={17} fontWeight={700} fill={C.muted}>{String(d)}</text>
          </g>);
      })}</g>
      <g opacity={fixed ? 1 : 0} transform={`rotate(${loose(s.done[k] ?? 0) * 36})`}>
        <path d="M0 -40V-186" stroke={METAL[k % 6]} strokeWidth={30} strokeLinecap="round" opacity={0.5} />
        <path d="M0 -40V-186" stroke={DARK[k % 6]} strokeWidth={2.5} strokeDasharray="2 7" strokeLinecap="round" />
      </g>
    </g>,
    <g id="wait" opacity={k > 0 ? 1 : 0}>
      <rect transform={translate(WAIT.x, WAIT.y)} width={WAIT.w} height={WAIT.h} rx={16} fill="#eef2f7" stroke={C.line} strokeWidth={2} strokeDasharray="7 6" />
    </g>,
    // the coils a squeeze has closed lie, squeezed, where the links wait that they closed into
    <g id="squeezed">{Array.from({ length: k > 0 ? s.came[k] : 0 }, (_, r) => turn(`coil${k - 1}.${r}`, r, k - 1, false, {}))}</g>,
    // one that a pull has taken leaves its place empty
    <g id="waits">{Array.from({ length: s.came[k] }, (_, r) => (
      <g id={`wait${k}.${r}`} transform={translate(waiting(r).x, waiting(r).y)}>
        <g opacity={r < s.took[k] ? 0 : 1}>{links(k, PITCH, [0])}</g>
        <path d={ring(0, PITCH)} fill="none" stroke={METAL[k % 6]} strokeWidth={2} strokeDasharray="4 5" opacity={r < s.took[k] ? 1 : 0} />
      </g>))}</g>,
    view(s),
    <g id="coils">{Array.from({ length: full }, (_, r) => turn(`coil${k}.${r}`, r, k, true, ui.piece(`coil${k}.${r}`)))}</g>,
    <g id="rests">{rest ? <g id={`rest${k}.${rest}`} transform={translate(DIAL.x, DIAL.y)}>{wound(s, k, 10 * full, n)}</g> : null}</g>,
    <g id="told" transform={translate(DIAL.x, DIAL.y + 11)} pointerEvents="none"><text textAnchor="middle" fontSize={32} fontWeight={700} fill={C.ink}>{n ? String(n) : ""}</text></g>,
    <g id="tens" dragologyZIndex={1} transform={translate(DIAL.x, DIAL.y)} pointerEvents="none">{Array.from({ length: all - 1 }, (_, t) => (
      <g transform={translate(0, round(s, 10 * t + 10).y)}>
        <rect transform={translate(-11, -7)} width={22} height={14} rx={7} fill={t < full ? C.ink : "#fff"} opacity={t < full ? 1 : 0.8} />
        <text transform={translate(0, 4.5)} textAnchor="middle" fontSize={12} fontWeight={700} fill={t < full ? "#fff" : C.muted}>{String(10 * t + 10)}</text>
      </g>))}</g>,
    <g {...grip} transform={translate(DIAL.x + e.x, DIAL.y + e.y)}>
      <circle r={22} fill="transparent" />
      {hook(13, C.accent, n)}
    </g>];
}

function hung(s: S, ui: Ui): Svgx[] {
  const l = station(s, s.at), playing = s.ran !== undefined;
  const off = wrong(s);
  return [
    <g id="line">
      {s.n.map((_, k) => {
        const r = station(s, k), w = (r.w - 18) / 9, x = lies(s, k), n = loose(x), told = [...(s.a ?? "")].some((c) => echo(c) === k);
        return (
          <g {...ui.piece(`hung${k}`)} transform={translate(r.x, r.y)}>
            <rect transform={translate(2, 0)} width={r.w - 4} height={r.h} rx={12} fill={s.done[k] !== null ? "#dde3ea" : "#f1f5f9"} stroke={told ? METAL[k % 6] : C.line} strokeWidth={told ? 4 : 1.5} />
            <g>{n ? <g id={`hang${k}.${n}`} pointerEvents="none" transform={translate(r.w - 9 - w * (n - 0.5), 24)}>{links(k, w, Array.from({ length: n }, (_, i) => i * w))}</g> : null}</g>
            <text transform={translate(r.w / 2, 66)} textAnchor="middle" fontSize={26} fontWeight={700} fill={C.ink}>{touched(s, k) ? String(n) : ""}</text>
            <g>{Array.from({ length: 9 }, (_, i) => <rect transform={translate(10 + (i % 3) * 8, 42 + Math.floor(i / 3) * 11)} width={6} height={9} rx={3} fill={METAL[(k + 1) % 6]} stroke={DARK[(k + 1) % 6]} opacity={i < coils(s.n[k] ?? 0) ? 1 : 0} />)}</g>
            <rect transform={translate(4, 2)} width={r.w - 8} height={r.h - 4} rx={11} fill="none" stroke="#dc2626" strokeWidth={5} strokeDasharray="10 6" opacity={k === off && !mine(s, k) ? 1 : 0} />
          </g>);
      })}
    </g>,
    <g {...ui.piece("lens")} transform={translate(l.x, l.y)} opacity={playing ? 0 : 1}>
      <rect width={l.w} height={l.h} rx={13} fill={C.accent} fillOpacity={0.08} stroke={C.accent} strokeWidth={4} />
      <g transform={translate(l.w / 2, 0)}><rect transform={translate(-30, -13)} width={60} height={22} rx={11} fill={C.accent} /><g transform={translate(0, -2)}>{dots(5, 1, "#fff")}</g></g>
    </g>];
}

// ---- hung ----------------------------------------------------------------------------------------------------------
const FLY = 8, CLOSER = 0.25, NEAR = 46, END = { x: 640, y: 150 };
/** How long each part plays: the cable flies over the spans, then the picture closes in on its end, up to where its
 *  end is seen to miss the last pylon, or to the smallest links. */
function timing(s: S) {
  const gap = hangs(s) - span(s) * (spans(s) ?? 1), far = String(Math.max(hangs(s), span(s) * (spans(s) ?? 1), 1)).length - 0.5;
  const seen = gap ? Math.max(0, Math.min(far, Math.log10((Math.abs(gap) * NEAR) / 70))) : 0;
  return { gap, meets: gap === 0, fly: FLY, dive: Math.ceil((far - seen) / CLOSER), far };
}
const submitted = (s: S): S[] => {
  if (s.a === undefined || spans(s) === undefined) return [];
  const t = timing(s);
  return Array.from({ length: t.fly + t.dive + (t.meets ? spans(s)! : 0) + 2 }, (_, i) => ({ ...s, ran: i }));
};
function dive(s: S): Svgx {
  const t = timing(s), z = t.far - Math.min(t.dive, Math.max(0, s.ran! - t.fly)) * CLOSER, w = (k: number) => NEAR * 10 ** (k - z);
  const on = s.ran! >= t.fly, over = s.ran! >= t.fly + t.dive, ex = Math.max(-300, Math.min(W + 200, t.gap * w(0)));
  // every size keeps its place in the drawing, with ids nowhere: what has an id is lifted out of the window that cuts it off
  let x = ex;
  const groups = s.n.map((_, k) => {
    const each = w(k), n = loose(lies(s, k)), xs: number[] = [], right = x;
    for (let i = 0; i < n; i++) { x -= each; if (each > 1.6 && x > -END.x - each && x < W) xs.push(x + each / 2); }
    const shown = xs.length > 0;
    while (xs.length < 9) xs.push(-W - 2 * each); // always nine, so that one drawing turns into the next
    const far = each <= 1.6 && n > 0;
    return (
      <g>
        <path d={`M${n2(far ? x : 0)} 0H${n2(far ? right : 0)}`} stroke={METAL[k % 6]} strokeWidth={3} fill="none" opacity={far ? 1 : 0} />
        <g opacity={shown ? 1 : 0}>{links(k, each, xs)}</g>
      </g>);
  });
  const p = 0.45 + 1.1 * (1 - z / t.far), h = 404;
  return (
    <g id="dive" transform={translate(0, SKY.h + 6)} opacity={on ? 1 : 0}>
      <defs><clipPath id="window"><rect width={W} height={h} rx={14} /></clipPath></defs>
      <g clipPath="url(#window)">
        <rect width={W} height={h} fill={over && t.meets ? "#26375f" : NIGHT} />
        <rect transform={translate(0, END.y + 254)} width={W} height={60} fill="#0f172a" />
        <g>{Array.from({ length: 26 }, (_, i) => <circle transform={translate((i * 377) % W, (i * 211) % h)} r={1 + (i % 3) * 0.6} fill="#cbd5e1" opacity={0.5} />)}</g>
        <g transform={translate(END.x, END.y)}>
          <circle r={over && t.meets ? 120 : 1} fill={LAMP} opacity={over && t.meets ? 0.22 : 0} />
          <g>{s.n.map((_, k) => { const f = Math.min(12, 10 ** (k - z)); return <g transform={`translate(${n2(40 + 80 * f)}, 254)scale(${n2(f * 1.1)})`} opacity={f > 6 ? 0 : 1}>{thing(k, which(s) + k)}</g>; })}</g>
          <g transform={`scale(${n2(p * 2)})`}><path d="M-14 160L-4 0h8L14 160M-10 100L7 60M10 100L-7 60" fill="none" stroke={IRON} strokeWidth={4} strokeLinejoin="round" /></g>
          <g>{groups}</g>
          <path d={`M${n2(ex)} 0H0`} stroke="#fff" strokeWidth={2.5} strokeDasharray="3 8" opacity={over && !t.meets ? 1 : 0} />
          <g transform={translate(0, 0)}><circle r={16 * p} fill="none" stroke="#e2e8f0" strokeWidth={5 * p} /></g>
          <g transform={translate(ex, 0)}>{hook(12, over && t.meets ? "#f59e0b" : C.accent)}</g>
        </g>
      </g>
    </g>);
}

const draw = (s: S, ui: Ui): Svgx => (
  <g>
    {sky(s)}
    <g id="work" opacity={s.ran === undefined || s.ran < FLY ? 1 : 0}>{reel(s, ui)}</g>
    <g id="beside" dragologyZIndex={1}>{beside(s, ui)}</g>
    <g id="below">{hung(s, ui)}</g>
    <g id="play">{s.ran === undefined ? null : dive(s)}</g>
  </g>);

const given = (v: unknown, form = /^\d+$/) => (v !== undefined && form.test(String(v)) ? String(v) : undefined);
/** Digits from the ones up, one for each size; null where there is none or it is left open ("_"). */
const read = (v: string | undefined, len: number) => Array.from({ length: len }, (_, k) => { const c = v?.[v.length - 1 - k]; return c === undefined || c === "_" ? null : Number(c); });

export const cable: Kind<S> = {
  kind: "cable",
  name: "Cable",
  scene: true,
  skills: { "along.1": "Pull the cable's end out to the links one digit makes with those that came over, squeeze the full coils into links of the next size, or put a loose digit in a socket." },
  /** `a`: a span's digits, with "?" for a loose one and "A".. for what hangs at a size; `b`: how many spans, or "?";
   *  `tiles`: the loose digits; `cable`: links that hang already and stay, "_" for a size left open; `made`: links that
   *  have been pulled out already and can be pulled anew. */
  start(g) {
    const a = given(g.a, /^[\dA-F?]+$/), b = given(g.b, /^[1-9?]$/), len = sizes(a), zero = Array.from({ length: len }, () => 0);
    return {
      ...(a === undefined ? {} : { a }), ...(b === undefined ? {} : { m: b === "?" ? "?" as const : Number(b) }),
      tiles: [...(given(g.tiles) ?? "")], laid: {}, done: read(given(g.cable, /^[\d_]+$/), len), n: read(given(g.made), len), came: zero, took: zero, at: 0,
    };
  },
  size: () => ({ w: W, h: H }),
  draw, drops, submitted,
  outlets: (s): Outlet[] => [
    ...(hangs(s) && spans(s) && digitsOf(s).every((d) => d !== undefined) ? [{ piece: "line", type: "number", value: String(hangs(s)) }] : []),
    ...(s.tiles.length && s.a?.includes("?") && digitsOf(s).every((d) => d !== undefined) ? [{ piece: "sky", type: "number", value: String(span(s)) }] : []),
    ...(s.m === "?" && spans(s) ? [{ piece: "sign", type: "number", value: String(spans(s)) }] : []),
  ],
  inlets: (s): Inlet<S>[] => (s.a === undefined ? [{ type: "number", zone: { x: 0, y: 0, w: W, h: SKY.h }, put: (v) => (given(v) ? cable.start({ a: v, b: s.m }) : s) }] : []),
  card: (s) => `${s.a ?? "?"} × ${s.m ?? "?"}`,
  samples: [{ a: "23", b: "4" }, { a: "1", b: "1" }, { a: "9999", b: "9" }, { a: "4738", b: "6" }, { a: "305", b: "7" }, { b: "5" }, { a: "12" },
    { a: "47", b: "6", made: "242" }, { a: "????", b: "?", tiles: "13478", cable: "6952" }, { a: "CBA3", b: "7" }, { a: "?3?", b: "4", tiles: "25781", cable: "_3_2" }],
};
