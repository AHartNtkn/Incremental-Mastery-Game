// The town fills the screen. Everything in it, where it stands and what it looks like, comes from the town
// (src/content/town.ts, read from the subject's town folder, game/TOWN.md), the same for every player. This file draws the
// sprites it is given and decides no look.
//
// The whole place is there from the first day. A spot whose skill has no plot yet holds a bit of scenery, with nothing to
// say that a building will come; once the skill can be started, a shut pop-up book lies there instead. It is drawn in layers: the ground; what lies on it (doorsteps, shadows); everything that
// stands, the furthest first; and over it all the marks. What has something to do shows it itself: a book lies there, or a
// building glows, its bar is full and gold, and something about it needs tending (Upkeep.tsx). What it costs and brings is written small beneath it, and tapping it does it.
// What can be done now and is out of view has an arrow at the screen's edge. Every other bar carries its countdown and the mark
// of what comes when it fills, so the player can always tell that it is moving and what comes next.

import { memo, useEffect, useRef, useState, type ReactNode, type RefObject } from "react";
import type { CardState, Flourish, Node, Point, Sprite } from "../content/schema";
import type { Standing, Town as TownLayout } from "../content/town";
import { GLIDE, PopUp, PopUpgrade, ShutBook, useBookEdge, type Arriving, type Under } from "./Arrival";
import { barAt, type Block } from "./bars";
import { inside, middle, useCamera } from "./camera";
import { arrowsTo, type Box } from "./edges";
import { Tap, type Target } from "./Tap";
import { Halo } from "./Halo";
import { useFolk } from "./folk";
import { useMoving } from "./moving";
import { Upkeep, useUpkeep } from "./Upkeep";
import { useWildlife } from "./wildlife";
import { useGlide, type Frame } from "./motion";
import { play, type SOUNDS } from "./sound";

/** What can be done at a place, and the words under it: what it costs and brings. `dim`, it can't be paid for yet. */
export type Offer = { kind: "build" | "research"; label: string; dim?: boolean };

export type PlotView = {
  node: Node;
  state: "built" | "laid" | "plot";
  offer?: Offer;
  /** Research bar, 0..1. */
  fill: number;
  /** Under the bar: the icon of what comes when it fills, and the countdown. */
  barLabel?: string;
  /** Its coin levels' flourishes, in order (note 85; open in docs/theory/161). */
  flourishes?: Flourish[];
  /** Its next coin level is open and affordable now (principle 13: a returning player sees what coins buy). */
  buyable?: boolean;
};

/** One of the places facts stand in, such as an orchard: how each fact that shows looks, by fact id, and what the place offers. */
export type CardsView = { id: string; states: Map<string, CardState>; offer?: Offer };

/** What a place offers, written small under it. */
const Words = ({ of, y }: { of: Offer; y: number }) => <text y={y} textAnchor="middle" className={`count offer${of.dim ? " dim" : ""}`}>{of.label}</text>;

/** What a book offers, just below it: its price over what it brings. */
function BookWords({ of, book, own, blocks, k }: { of: Offer; book?: Sprite; own: Block; blocks: Block[]; k: number }) {
  const edge = useBookEdge(book), lines = of.label.split("\n");
  if (edge === undefined) return null;
  const at = barAt(own, blocks, k, { across: 6 * Math.max(...lines.map((l) => l.length)), tall: 12 * lines.length, under: edge + 2 });
  return <g transform={`translate(${at.x},${at.y}) scale(${k})`}>{lines.map((l, i) => <Words key={i} of={{ ...of, label: l }} y={10 + 12 * i} />)}</g>;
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
type Stands = Point & Standing & { key: string; over?: Sprite[]; upkeep?: Sprite; /** Its upkeep is being put right. */ tended?: boolean; fresh?: boolean; glows?: boolean; moving?: ReactNode };

/** The town without its marks. It changes only when something in it does, so a passing second redraws none of it. */
const City = memo(function City({ stands, ground, city, layer, glow }: { /** How many pixels of art wide each ring of a glow is. */ glow: number;  layer: RefObject<SVGGElement | null>; stands: Stands[]; ground: TownLayout["ground"]; city: Frame }) {
  const sorted = [...stands].sort((a, b) => a.y - b.y || a.x - b.x), g = ground?.sprite, at = ground?.at;
  return (
    <g className="city" ref={layer}>
      {g && !at && <defs><pattern id="town-ground" patternUnits="userSpaceOnUse" width={g.width} height={g.height}><image href={g.src} width={g.width} height={g.height} /></pattern></defs>}
      <rect x={city.x - 4000} y={city.y - 4000} width={city.w + 8000} height={city.h + 8000} className="ground" fill={g && !at ? "url(#town-ground)" : undefined} />
      {g && at && <image href={g.src} x={at.x} y={at.y} width={g.width} height={g.height} />}
      {sorted.map((s) => s.ground && <g key={s.key} className={s.fresh ? "fresh" : undefined}><Art sprite={s.ground} x={s.x} y={s.y} /></g>)}
      {sorted.map((s) => <g key={s.key} data-depth={s.y} className={s.fresh ? "fresh" : undefined}>{s.glows && s.art && <Halo sprite={s.art} x={s.x} y={s.y} wide={glow} />}<Art sprite={s.art} x={s.x} y={s.y} />{s.over?.map((u) => <Art key={u.src} sprite={u} x={s.x} y={s.y} />)}{s.upkeep && <Upkeep sprite={s.upkeep} x={s.x} y={s.y} tended={s.tended} />}{s.moving && <g transform={`translate(${s.x},${s.y})`}>{s.moving}</g>}</g>)}
    </g>
  );
}, (a, b) => a.ground === b.ground && a.city === b.city && a.glow === b.glow && signature(a.stands) === signature(b.stands));
const signature = (all: Stands[]) => all.map((s) => `${s.key}${s.glows ? "*" : ""}${s.upkeep ? (s.tended ? "-" : "+") : ""}@${s.x},${s.y}:${s.art?.src ?? ""}+${s.over?.map((u) => u.src).join("+") ?? ""}`).join("|");

/** How far below its place something small meets the ground (game/tools/art/LOOK.md). */
const FOOT = 40;

/** How many of the art's pixels wide a ring of a glow is, for each time the marks are drawn larger than the town (camera.ts). */
const GLOW = 1.5;

/** What a finger needs across, in CSS pixels, about how wide the smallest buildings are, and half the gap between two lots, in town units. */
const FINGER = 44, SMALL = 44, BETWEEN = 10;

/** How far past the edge a building's place can be while enough of it is still in view to be seen, in town units. */
const SEEN = 30;

export function Town(props: {
  plots: PlotView[];
  town: TownLayout;
  /** Each monument of the town file and whether it is open (its puzzle's units learned); only open ones show,
   *  with what they offer (its price, or what its puzzle adds) when there is something. */
  monuments: { id: string; open: boolean; offer?: Offer }[];
  /** The places facts stand in. */
  cards?: CardsView[];
  /** Somewhere to look now; `k` tells one time from the next. */
  look?: Point & { k: number };
  /** The thing a fact has in the town was tapped. */
  onCard?: (place: string, card: string) => void;
  /** What is arriving now (Arrival.tsx). While a building arrives, the plots it opened and everything on offer wait. */
  arriving?: Arriving;
  /** What the residents' day is kept under between visits; without it, it starts over. */
  keep?: string;
  /** Whether a card is open over the town: nothing in the town moves then. */
  still?: boolean;
  /** Does what a place offers: a building's or a book's task, a monument's, or the town center's note. */
  onOffer: (id: string | "hall") => void;
  onBuilding: (id: string, at: { x: number; y: number }) => void;
  onGround: () => void;
  /** Something hidden was tapped and does its turn. */
  onFound?: (name: string) => void;
  /** Any tap on the town, whatever is there; moving the view is none. */
  onTap?: () => void;
}) {
  const { hall, plots, scenery, city } = props.town;
  const placeOf = new Map(props.town.monuments.map((m) => [m.id, m]));
  const offerOf = new Map(props.monuments.map((m) => [m.id, m.offer]));
  const shown = props.monuments.filter((m) => m.open && placeOf.has(m.id)).map((m) => placeOf.get(m.id)!);
  // A building arrives alone: the plots it opened come once it stands.
  const coming = props.arriving && !props.arriving.upgrade ? props.arriving : undefined;
  const drawn = useRef(new Set<string>());
  const views = coming ? props.plots.filter((p) => p.node.id === coming.id || drawn.current.has(p.node.id)) : props.plots;
  useEffect(() => { if (!coming) drawn.current = new Set(props.plots.map((p) => p.node.id)); });

  // Each place of facts, with the first of its things that its offer is about.
  const beds = (props.cards ?? []).map((v) => {
    const place = props.town.cards[v.id], all = Object.entries(place.at).flatMap(([id, at]) => { const state = v.states.get(id); return state ? [{ id, at, state }] : []; });
    const first = (...states: CardState[]) => all.find((c) => states.includes(c.state));
    return { ...v, place, all, first: v.offer && (v.offer.kind === "research" ? first("due") : first("new") ?? first("open")) };
  });
  const looked = useRef(new Map<string, CardState>());
  const before = looked.current;
  useEffect(() => { looked.current = new Map(beds.flatMap((b) => b.all.map((c) => [c.id, c.state] as const))); });

  const svg = useRef<SVGSVGElement>(null);
  const camera = useCamera(svg, city, hall, [...views.filter((p) => p.offer).map((p) => plots[p.node.id]), ...beds.flatMap((b) => b.first?.at ?? [])], () => props.onTap?.());
  useEffect(() => { if (props.look) camera.goTo({ x: props.look.x, y: props.look.y }); }, [props.look?.k]); // eslint-disable-line react-hooks/exhaustive-deps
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

  const upkeep = useUpkeep(props.plots.filter((p) => p.state === "built" && p.offer?.kind === "research").map((p) => p.node.id), !!props.still);

  const land = props.town.ground;
  const under = (p: Point): Under | undefined => land && { src: land.sprite.src, x: p.x - (land.at?.x ?? 0), y: p.y - (land.at?.y ?? 0), tile: !land.at };

  // What stands where: a plot takes the place of the scenery on its spot.
  const taken = new Set([...views.map((p) => plots[p.node.id]), ...shown].map((p) => `${p.x},${p.y}`));
  const stands: Stands[] = [
    { key: "hall", ...hall, ...scenery.hall },
    ...props.town.props.map((p, i) => ({ key: `prop${i}`, ...p })),
    ...props.town.until.filter((s) => !taken.has(`${s.x},${s.y}`)).map((s) => ({ key: `until${s.x},${s.y}`, ...s })),
    ...shown.map((m) => ({ key: `monument:${m.id}`, x: m.x, y: m.y, ...props.town.monumentArt[m.id], fresh: true, glows: !coming && offerOf.get(m.id)?.kind === "build" && !offerOf.get(m.id)!.dim })),
    ...beds.flatMap((b) => b.all.map((c): Stands => ({
      key: `card:${c.id}:${c.state}`, x: c.at.x, y: c.at.y, ...b.place.looks[c.state], glows: !coming && c.state === "due", fresh: before.size > 0 && before.get(c.id) !== c.state,
    }))),
    ...views.map((p): Stands => {
      const id = p.node.id, at = plots[id], cover = props.town.neighborhoodOf[id]?.colour, base = { x: at.x, y: at.y };
      if (id === coming?.id) return { ...base, key: `${id}:arriving${coming.k}`, moving: <PopUp sprite={at.arriving} cover={cover} ground={under(at)} label={coming.label} after={<Art sprite={at.ground} />} /> };
      if (p.state !== "built") {
        const was = props.town.until.find((s) => s.x === at.x && s.y === at.y);
        return { ...base, key: `${id}:book`, moving: at.arriving && <ShutBook sprite={at.arriving} cover={cover} fresh={drawn.current.size > 0 && !drawn.current.has(id)} before={<><Art sprite={was?.ground} /><Art sprite={was?.art} /></>} /> };
      }
      // an upgrade that is arriving is drawn by itself, over the rest
      return { ...base, key: `${id}:built`, glows: !coming && !!p.offer, upkeep: upkeep.has(id) ? at.upkeep : undefined, tended: upkeep.get(id) === "tended", art: at.building, ground: at.ground, over: p.flourishes?.flatMap((f) => (at.upgrades[f.id] && !(props.arriving?.id === p.node.id && props.arriving.upgrade === f.id) ? [at.upgrades[f.id]] : [])) };
    }),
  ];

  // What is hidden does its turn when tapped, one at a time, and never while something else has the player's eye.
  const [found, setFound] = useState<TownLayout["hidden"][number]>();
  const turning = !props.still && !coming ? found : undefined;
  useEffect(() => { if (props.still || coming) setFound(undefined); }, [props.still, coming]);
  if (turning) stands.push({ key: `hidden:${turning.name}`, x: turning.at.x, y: turning.at.y + 0.01, moving: <Turn of={turning} done={() => setFound(undefined)} /> });

  const f = camera.frame, k = camera.marks;
  // What can be done now and is out of view: an arrow on each side of the screen that has any, clear of what lies over the town.
  const offers = [
    ...views.flatMap((p) => (p.offer && !p.offer.dim ? [{ ...plots[p.node.id], kind: p.offer.kind }] : [])),
    ...beds.flatMap((b) => (b.first && !b.offer!.dim ? [{ ...b.first.at, kind: b.offer!.kind }] : [])),
    ...shown.flatMap((m) => { const o = offerOf.get(m.id); return o && !o.dim ? [{ x: m.x, y: m.y, kind: o.kind }] : []; }),
  ];
  const [over, setOver] = useState<Box[]>([]);
  useEffect(() => {
    const all = [...(svg.current?.parentElement?.querySelectorAll(".hud, .corner") ?? [])];
    const read = () => setOver(all.map((e) => { const r = e.getBoundingClientRect(); return { left: r.left, top: r.top, right: r.right, bottom: r.bottom }; }));
    const watch = new ResizeObserver(read);
    all.forEach((e) => watch.observe(e));
    return () => watch.disconnect();
  }, [camera.screen]);
  const arrows = coming || props.still ? [] : arrowsTo(offers.filter((o) => !inside(f, o, -SEEN)), middle(f), camera.screen, over);
  // the buildings, and the far edge of each orchard, that a bar must keep clear of
  const blocks: Block[] = [{ ...hall, width: 14 }, ...beds.flatMap((b) => {
    if (!b.place.label) return [];
    const all = Object.values(b.place.at), xs = all.map((p) => p.x), left = Math.min(...xs), right = Math.max(...xs);
    return [{ x: (left + right) / 2, y: Math.min(...all.map((p) => p.y)), width: (right - left + b.place.room) / 10 }];
  }), ...shown.map((m) => ({ x: m.x, y: m.y, width: 10 })), ...views.filter((p) => p.state === "built").map((p) => plots[p.node.id])];

  // What answers a tap is what is drawn there now (Tap.tsx).
  const sprites = (...all: (Sprite | undefined)[]) => all.filter((a) => a !== undefined);
  const buildings: Target[] = [
    { key: "hall", x: hall.x, y: hall.y, art: sprites(scenery.hall.art), tap: () => props.onOffer("hall") },
    ...shown.map((m): Target => ({ key: `monument:${m.id}`, x: m.x, y: m.y, art: sprites(props.town.monumentArt[m.id]?.art), label: "A monument", tap: () => props.onOffer(`monument:${m.id}`) })),
    ...views.map((p): Target => {
      const id = p.node.id, at = plots[id], built = p.state === "built";
      return {
        key: id, x: at.x, y: at.y, label: p.offer?.label, tap: () => (p.offer ? props.onOffer(id) : props.onBuilding(id, at)), book: built ? undefined : at.arriving,
        art: built ? sprites(at.building, ...(p.flourishes ?? []).map((f) => at.upgrades[f.id]), upkeep.has(id) ? at.upkeep : undefined) : [],
      };
    }),
  ];
  const facts = beds.flatMap((b) => b.all.map((c): Target => ({
    key: `card:${c.id}`, x: c.at.x, y: c.at.y, art: sprites(b.place.looks[c.state].art), tap: () => props.onCard?.(b.id, c.id),
    label: c.state === "due" || c.state === "new" || c.state === "open" ? `${b.place.name}: ${{ due: "recall", new: "learn", open: "buy" }[c.state]}` : undefined,
  })));
  // seen from far off, a building is smaller than a finger, and the room around it answers too
  const wider = Math.min(BETWEEN, Math.max(0, (FINGER / camera.css - SMALL) / 2));
  const tappable = [
    ...[...buildings, ...facts].map((t) => ({ y: t.y, el: <Tap key={t.key} of={t} /> })),
    ...props.town.hidden.map((h) => ({ y: h.at.y + 0.01, el: (
      <rect key={`hidden:${h.name}`} className="hit" x={h.at.x + h.x - h.wide / 2 + h.tap.x} y={h.at.y + h.y - h.art.height / 2 + h.tap.y} width={h.tap.w} height={h.tap.h}
        onClick={(e) => { e.stopPropagation(); if (!found && !coming) { play(h.sound as keyof typeof SOUNDS); setFound(h); props.onFound?.(h.name); } }} />
    ) })),
  ].sort((a, b) => a.y - b.y);

  return (
    <>
      <svg ref={svg} className={`town${coming ? " arriving" : ""}${props.still ? " still" : ""}`} viewBox={viewBox} preserveAspectRatio="xMinYMin meet" onClick={props.onGround} {...camera.hands}>
        <City layer={layer} stands={stands} ground={props.town.ground} city={city} glow={Math.max(1, Math.round(k * GLOW))} />
        {wider > 0 && buildings.map((t) => <Tap key={t.key} of={t} wider={wider} />)}
        {beds.flatMap((b) => b.all.map((c) => (
          <rect key={c.id} className="hit tap" x={c.at.x - b.place.room / 2} y={c.at.y + FOOT + 4 - b.place.room} width={b.place.room} height={b.place.room} onClick={(e) => { e.stopPropagation(); props.onCard?.(b.id, c.id); }} />
        )))}
        {tappable.map((t) => t.el)}
        {views.map((p) => {
          const at = plots[p.node.id];
          const here = props.arriving?.id === p.node.id ? props.arriving : undefined;
          const rising = here && !here.upgrade, mark = !rising && p.state === "built" ? barAt(at, blocks, k) : undefined;
          const tap = () => (p.offer ? props.onOffer(p.node.id) : props.onBuilding(p.node.id, at));
          return (
            <g key={p.node.id} className={`plot ${p.state}`} transform={`translate(${at.x},${at.y})`}
              onClick={(e) => { e.stopPropagation(); tap(); }}>
              {here?.upgrade && at.upgrades[here.upgrade] && <PopUpgrade key={`${here.upgrade}/${here.k}`}><Art sprite={at.upgrades[here.upgrade]} /></PopUpgrade>}
              {p.state === "built" && !rising && at.spots.length > 0 && p.flourishes?.filter((f) => !at.upgrades[f.id]).map((f, i) => {
                const s = at.spots[i % at.spots.length], icon = <text key={f.id} x={s.x} y={s.y} textAnchor="middle" className="flourish">{f.icon}</text>;
                return here?.upgrade === f.id ? <PopUpgrade key={`${f.id}/${here.k}`} at={s}>{icon}</PopUpgrade> : icon;
              })}
              {mark && (
                <g transform={`translate(${mark.x},${mark.y}) scale(${k})`}>
                  <g className={`bar${p.offer ? " full" : ""}`}><rect x={-18} width={36} height={4} rx={2} className="bar-bg" /><rect x={-18} width={36 * p.fill} height={4} rx={2} className="bar-fg" /></g>
                  {p.offer ? <Words of={p.offer} y={15} /> : p.barLabel && <text y={15} textAnchor="middle" className="count">{p.barLabel}</text>}
                </g>
              )}
              {p.state !== "built" && !rising && p.offer && <BookWords of={p.offer} book={at.arriving} own={at} blocks={blocks} k={k} />}
              {p.state === "built" && !rising && p.buyable && !p.offer && <g transform={`translate(30,-26) scale(${k})`}><text textAnchor="middle" className="buyable">🪙</text></g>}
            </g>
          );
        })}
        {beds.map((b) => {
          const at = b.place.label ?? b.first?.at;
          return (
            <g key={b.id} className="cards">
              {b.offer && b.first && at && !coming && (
                <g transform={`translate(${at.x},${at.y + FOOT + 2}) scale(${k})`} onClick={(e) => { e.stopPropagation(); props.onCard?.(b.id, b.first!.id); }}>{b.offer.label.split("\n").map((l, i) => <Words key={i} of={{ ...b.offer!, label: l }} y={10 + 12 * i} />)}</g>
              )}
            </g>
          );
        })}
        {shown.map((m) => (
          <g key={m.id} className="monument" transform={`translate(${m.x},${m.y})`}
            onClick={(e) => { e.stopPropagation(); props.onOffer(`monument:${m.id}`); }}>
            {offerOf.get(m.id) && <g transform={`translate(0,52) scale(${k})`}><Words of={offerOf.get(m.id)!} y={6} /></g>}
          </g>
        ))}
      </svg>
      {arrows.map((e) => (
        <button key={e.side} className={`edge ${e.kind}`} style={{ left: e.x, top: e.y }} aria-label={`Go to ${e.n === 1 ? "what is waiting" : `the nearest of ${e.n} things waiting`} this way`} onClick={() => camera.goTo(e.to)}>
          <svg viewBox="-8 -8 16 16" style={{ transform: `rotate(${e.turn}rad)` }}><path d="M-5 -6 L6 0 L-5 6 L-2 0z" /></svg>
        </button>
      ))}
    </>
  );
}
