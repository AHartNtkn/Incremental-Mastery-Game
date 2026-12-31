// The town fills the screen. Everything in it, where it stands and what it looks like, comes from the town
// (src/content/town.ts, read from the subject's town folder, game/TOWN.md), the same for every player. This file draws the
// sprites it is given and decides no look.
//
// The whole place is there from the first day. A spot whose skill has no plot yet holds a bit of scenery, with nothing to
// say that a building will come; once the skill can be started, a shut pop-up book lies there instead. It is drawn in layers: the ground; what lies on it (doorsteps, shadows); everything that
// stands, the furthest first; and over it all the marks. Bubbles float above whatever has something to do; tapping one is
// the only way into a task, and what has one out of view is shown at the screen's edge. Every bar carries its countdown and
// the mark of what appears when it fills (the bubble's own icon), so the player can always tell that it is moving and what
// comes next.

import { memo, useEffect, useRef, useState, type ReactNode, type RefObject } from "react";
import type { Flourish, Node, Point, Sprite } from "../content/schema";
import type { Standing, Town as TownLayout } from "../content/town";
import { GLIDE, PopUp, PopUpgrade, ShutBook, type Arriving, type Under } from "./Arrival";
import { barAt, type Block } from "./bars";
import { inside, middle, useCamera } from "./camera";
import { useFolk } from "./folk";
import { useMoving } from "./moving";
import { useWildlife } from "./wildlife";
import { useGlide, type Frame } from "./motion";
import { play, type SOUNDS } from "./sound";

export type Bubble = { kind: "build" | "research" | "harvest" | "more"; label: string; dim?: boolean };

export type PlotView = {
  node: Node;
  state: "built" | "laid" | "plot";
  bubble?: Bubble;
  /** Research bar, 0..1. */
  fill: number;
  /** Under the bar: the icon of what comes when it fills, and the countdown. */
  barLabel?: string;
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

/** One image of the town's art, its centre at (x, y). */
const Art = ({ sprite, x = 0, y = 0 }: { sprite?: Sprite; x?: number; y?: number }) =>
  sprite ? <image href={sprite.src} x={x - sprite.width / 2} y={y - sprite.height / 2} width={sprite.width} height={sprite.height} /> : null;

/** Something hidden doing its turn, once. */
function Turn({ of, done }: { of: TownLayout["hidden"][number]; done: () => void }) {
  const [i, setI] = useState(0), over = i >= of.play.length;
  useEffect(() => { const h = setInterval(() => setI((n) => n + 1), 100); return () => clearInterval(h); }, []);
  useEffect(() => { if (over) done(); }, [over]); // eslint-disable-line react-hooks/exhaustive-deps
  if (over) return null;
  const { width, height, src } = of.art;
  return <svg x={of.x - of.wide / 2} y={of.y - height / 2} width={of.wide} height={height} viewBox={`${of.play[i] * of.wide} 0 ${of.wide} ${height}`}><image href={src} width={width} height={height} /></svg>;
}

/** Something standing in the town: its art, the upgrades laid over it, and the layer under it; or a book, which draws itself. */
type Stands = Point & Standing & { key: string; over?: Sprite[]; fresh?: boolean; moving?: ReactNode };

/** The town without its marks. It changes only when something in it does, so a passing second redraws none of it. */
const City = memo(function City({ stands, ground, city, layer }: { layer: RefObject<SVGGElement | null>; stands: Stands[]; ground: TownLayout["ground"]; city: Frame }) {
  const sorted = [...stands].sort((a, b) => a.y - b.y || a.x - b.x), g = ground?.sprite, at = ground?.at;
  return (
    <g className="city" ref={layer}>
      {g && !at && <defs><pattern id="town-ground" patternUnits="userSpaceOnUse" width={g.width} height={g.height}><image href={g.src} width={g.width} height={g.height} /></pattern></defs>}
      <rect x={city.x - 4000} y={city.y - 4000} width={city.w + 8000} height={city.h + 8000} className="ground" fill={g && !at ? "url(#town-ground)" : undefined} />
      {g && at && <image href={g.src} x={at.x} y={at.y} width={g.width} height={g.height} />}
      {sorted.map((s) => s.ground && <g key={s.key} className={s.fresh ? "fresh" : undefined}><Art sprite={s.ground} x={s.x} y={s.y} /></g>)}
      {sorted.map((s) => <g key={s.key} data-depth={s.y} className={s.fresh ? "fresh" : undefined}><Art sprite={s.art} x={s.x} y={s.y} />{s.over?.map((u) => <Art key={u.src} sprite={u} x={s.x} y={s.y} />)}{s.moving && <g transform={`translate(${s.x},${s.y})`}>{s.moving}</g>}</g>)}
    </g>
  );
}, (a, b) => a.ground === b.ground && a.city === b.city && signature(a.stands) === signature(b.stands));
const signature = (all: Stands[]) => all.map((s) => `${s.key}@${s.x},${s.y}:${s.art?.src ?? ""}+${s.over?.map((u) => u.src).join("+") ?? ""}`).join("|");

/** How far in from the screen's edge the mark of something out of view sits, in CSS pixels. */
const EDGE = 34;

export function Town(props: {
  plots: PlotView[];
  town: TownLayout;
  /** Each monument of the town file and whether it is open (its puzzle's units learned); only open ones show,
   *  with their bubble (its price, or what its puzzle adds) when there is one. */
  monuments: { id: string; open: boolean; bubble?: Bubble }[];
  hall?: Bubble;
  /** What is arriving now (Arrival.tsx). While a building arrives, the plots it opened and every bubble wait. */
  arriving?: Arriving;
  /** What the residents' day is kept under between visits; without it, it starts over. */
  keep?: string;
  /** Whether a card is open over the town: nothing in the town moves then. */
  still?: boolean;
  onBubble: (id: string | "hall") => void;
  onBuilding: (id: string, at: { x: number; y: number }) => void;
  onGround: () => void;
  /** Any tap on the town, whatever is there; moving the view is none. */
  onTap?: () => void;
}) {
  const { hall, plots, scenery, city } = props.town;
  const placeOf = new Map(props.town.monuments.map((m) => [m.id, m]));
  const bubbleOf = new Map(props.monuments.map((m) => [m.id, m.bubble]));
  const shown = props.monuments.filter((m) => m.open && placeOf.has(m.id)).map((m) => placeOf.get(m.id)!);
  // A building arrives alone: the plots it opened come once it stands.
  const coming = props.arriving && !props.arriving.upgrade ? props.arriving : undefined;
  const drawn = useRef(new Set<string>());
  const views = coming ? props.plots.filter((p) => p.node.id === coming.id || drawn.current.has(p.node.id)) : props.plots;
  useEffect(() => { if (!coming) drawn.current = new Set(props.plots.map((p) => p.node.id)); });

  const svg = useRef<SVGSVGElement>(null);
  const camera = useCamera(svg, city, hall, views.filter((p) => p.bubble).map((p) => plots[p.node.id]), () => props.onTap?.());
  const spot = coming && plots[coming.id];
  // Where the building arrives is where the player looks from then on, unless it was in view already.
  useEffect(() => { if (spot && !inside(camera.frame, spot, 90)) camera.goTo(spot); }, [coming?.k]); // eslint-disable-line react-hooks/exhaustive-deps
  const viewBox = useGlide(svg, camera.frame, camera.glides ? GLIDE : 0);

  // The residents live among what stands, and hold still whenever something else has the player's eye.
  const layer = useRef<SVGGElement>(null);
  const folk = useFolk(props.town, views.filter((p) => p.state === "built" && p.node.id !== coming?.id)
    .map((p) => ({ node: p.node, upgrades: (p.flourishes ?? []).filter((f) => !(props.arriving?.id === p.node.id && props.arriving.upgrade === f.id)) })), props.keep);
  const wild = useWildlife(props.town);
  useMoving(layer, [folk, wild], camera.frame, !!props.still || !!props.arriving);

  const land = props.town.ground;
  const under = (p: Point): Under | undefined => land && { src: land.sprite.src, x: p.x - (land.at?.x ?? 0), y: p.y - (land.at?.y ?? 0), tile: !land.at };

  // What stands where: a plot takes the place of the scenery on its spot.
  const taken = new Set([...views.map((p) => plots[p.node.id]), ...shown].map((p) => `${p.x},${p.y}`));
  const stands: Stands[] = [
    { key: "hall", ...hall, ...scenery.hall },
    ...props.town.props.map((p, i) => ({ key: `prop${i}`, ...p })),
    ...props.town.until.filter((s) => !taken.has(`${s.x},${s.y}`)).map((s) => ({ key: `until${s.x},${s.y}`, ...s })),
    ...shown.map((m) => ({ key: `monument:${m.id}`, x: m.x, y: m.y, ...props.town.monumentArt[m.id], fresh: true })),
    ...views.map((p): Stands => {
      const id = p.node.id, at = plots[id], cover = props.town.neighborhoodOf[id]?.colour, base = { x: at.x, y: at.y };
      if (id === coming?.id) return { ...base, key: `${id}:arriving${coming.k}`, moving: <PopUp sprite={at.arriving} cover={cover} ground={under(at)} label={coming.label} after={<Art sprite={at.ground} />} /> };
      if (p.state !== "built") {
        const was = props.town.until.find((s) => s.x === at.x && s.y === at.y);
        return { ...base, key: `${id}:book`, moving: at.arriving && <ShutBook sprite={at.arriving} cover={cover} fresh={drawn.current.size > 0 && !drawn.current.has(id)} before={<><Art sprite={was?.ground} /><Art sprite={was?.art} /></>} /> };
      }
      // an upgrade that is arriving is drawn by itself, over the rest
      return { ...base, key: `${id}:built`, art: at.building, ground: at.ground, over: p.flourishes?.flatMap((f) => (at.upgrades[f.id] && !(props.arriving?.id === p.node.id && props.arriving.upgrade === f.id) ? [at.upgrades[f.id]] : [])) };
    }),
  ];

  // What is hidden does its turn when tapped, one at a time, and never while something else has the player's eye.
  const [found, setFound] = useState<TownLayout["hidden"][number]>();
  const turning = !props.still && !coming ? found : undefined;
  useEffect(() => { if (props.still || coming) setFound(undefined); }, [props.still, coming]);
  if (turning) stands.push({ key: `hidden:${turning.name}`, x: turning.at.x, y: turning.at.y + 0.01, moving: <Turn of={turning} done={() => setFound(undefined)} /> });

  // Everything with a bubble that is out of view, at the edge toward it; those that would overlap are one mark, which goes
  // to the nearest.
  const f = camera.frame, c = middle(f), k = camera.marks;
  const offers = [
    ...(props.hall ? [{ ...hall, bubble: props.hall }] : []),
    ...views.flatMap((p) => (p.bubble ? [{ x: plots[p.node.id].x, y: plots[p.node.id].y, bubble: p.bubble }] : [])),
    ...shown.flatMap((m) => (bubbleOf.get(m.id) ? [{ x: m.x, y: m.y, bubble: bubbleOf.get(m.id)! }] : [])),
  ];
  // the buildings a bar must keep clear of
  const blocks: Block[] = [{ ...hall, width: 14 }, ...shown.map((m) => ({ x: m.x, y: m.y, width: 10 })), ...views.filter((p) => p.state === "built").map((p) => plots[p.node.id])];
  const edges: { x: number; y: number; turn: number; to: Point; icon: string; kind: string; n: number }[] = [];
  if (!coming && !props.still)
    for (const o of offers.filter((o) => !inside(f, o)).sort((a, b) => Math.hypot(a.x - c.x, a.y - c.y) - Math.hypot(b.x - c.x, b.y - c.y))) {
      const dx = o.x - c.x, dy = o.y - c.y, reach = Math.min((camera.screen.w / 2 - EDGE) / Math.abs(dx), (camera.screen.h / 2 - EDGE) / Math.abs(dy));
      const at = { x: camera.screen.w / 2 + dx * reach, y: camera.screen.h / 2 + dy * reach };
      const near = edges.find((e) => Math.hypot(e.x - at.x, e.y - at.y) < 64);
      if (near) near.n++;
      else edges.push({ ...at, turn: Math.atan2(dy, dx), to: { x: o.x, y: o.y }, icon: o.bubble.label.split(" ")[0], kind: o.bubble.kind, n: 1 });
    }

  return (
    <>
      <svg ref={svg} className={`town${coming ? " arriving" : ""}${props.still ? " still" : ""}`} viewBox={viewBox} preserveAspectRatio="xMinYMin meet" onClick={props.onGround} {...camera.hands}>
        <City layer={layer} stands={stands} ground={props.town.ground} city={city} />
        <g className="hall" transform={`translate(${hall.x},${hall.y})`} onClick={(e) => { e.stopPropagation(); props.onBubble("hall"); }}>
          <rect className="hit" x={-68} y={-60} width={136} height={104} />
          {props.hall && <g transform={`translate(0,-44) scale(${k})`}><BubbleMark b={props.hall} onClick={() => props.onBubble("hall")} /></g>}
        </g>
        {props.town.hidden.map((h) => (
          <rect key={h.name} className="hit" x={h.at.x + h.x - h.wide / 2 + h.tap.x} y={h.at.y + h.y - h.art.height / 2 + h.tap.y} width={h.tap.w} height={h.tap.h}
            onClick={(e) => { e.stopPropagation(); if (!found && !coming) { play(h.sound as keyof typeof SOUNDS); setFound(h); } }} />
        ))}
        {views.map((p) => {
          const at = plots[p.node.id];
          const here = props.arriving?.id === p.node.id ? props.arriving : undefined;
          const rising = here && !here.upgrade, bar = p.state === "built" && !rising ? barAt(at, blocks, k) : undefined;
          return (
            <g key={p.node.id} className={`plot ${p.state}`} transform={`translate(${at.x},${at.y})`}
              onClick={(e) => { e.stopPropagation(); p.bubble ? props.onBubble(p.node.id) : props.onBuilding(p.node.id, at); }}>
              <rect className="hit" x={-44} y={-36} width={88} height={84} />
              {here?.upgrade && at.upgrades[here.upgrade] && <PopUpgrade key={`${here.upgrade}/${here.k}`}><Art sprite={at.upgrades[here.upgrade]} /></PopUpgrade>}
              {p.state === "built" && !rising && at.spots.length > 0 && p.flourishes?.filter((f) => !at.upgrades[f.id]).map((f, i) => {
                const s = at.spots[i % at.spots.length], icon = <text key={f.id} x={s.x} y={s.y} textAnchor="middle" className="flourish">{f.icon}</text>;
                return here?.upgrade === f.id ? <PopUpgrade key={`${f.id}/${here.k}`} at={s}>{icon}</PopUpgrade> : icon;
              })}
              {bar && (
                <g transform={`translate(${bar.x},${bar.y}) scale(${k})`}>
                  <g className="bar"><rect x={-18} width={36} height={4} rx={2} className="bar-bg" /><rect x={-18} width={36 * p.fill} height={4} rx={2} className="bar-fg" /></g>
                  {p.barLabel && <text y={15} textAnchor="middle" className="count">{p.barLabel}</text>}
                </g>
              )}
              {p.state === "built" && !rising && p.buyable && !p.bubble && <g transform={`translate(30,-26) scale(${k})`}><text textAnchor="middle" className="buyable">🪙</text></g>}
              {p.bubble && inside(f, at) && <g transform={`translate(0,${p.state === "built" ? -26 : 30}) scale(${k})`}><BubbleMark b={p.bubble} onClick={() => props.onBubble(p.node.id)} /></g>}
            </g>
          );
        })}
        {shown.map((m) => (
          <g key={m.id} className="monument" transform={`translate(${m.x},${m.y})`} role="button" aria-label="A monument"
            onClick={(e) => { e.stopPropagation(); props.onBubble(`monument:${m.id}`); }}>
            <rect className="hit" x={-44} y={-36} width={88} height={84} />
            {bubbleOf.get(m.id) && <g transform={`translate(0,-26) scale(${k})`}><BubbleMark b={bubbleOf.get(m.id)!} onClick={() => props.onBubble(`monument:${m.id}`)} /></g>}
          </g>
        ))}
      </svg>
      {edges.map((e) => (
        <button key={`${e.to.x},${e.to.y}`} className={`edge ${e.kind}`} style={{ left: e.x, top: e.y }} aria-label={`Go to ${e.n === 1 ? "what is waiting" : `${e.n} things waiting`} this way`} onClick={() => camera.goTo(e.to)}>
          <i style={{ transform: `rotate(${e.turn}rad)` }} />{e.icon}{e.n > 1 && <small>{e.n}</small>}
        </button>
      ))}
    </>
  );
}
