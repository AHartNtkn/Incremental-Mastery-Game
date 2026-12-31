// Where the player looks at the town from. The art is pixel art, so one pixel of it is always a whole number of the screen's
// own pixels, and the picture is laid on them exactly. The city is larger than the screen: the player drags it about, and a
// wheel or a pinch steps the zoom.

import { useEffect, useRef, useState, type PointerEvent, type RefObject } from "react";
import type { Point } from "../content/schema";
import type { Frame } from "./motion";

export type Screen = { w: number; h: number; dpr: number };
/** The middle of the view in town units, and how many of the screen's own pixels one pixel of art takes. */
export type Look = Point & { zoom: number };

/** The town units a screen should show at least, so that a building has its street and neighbors around it. */
const WIDE = 640, TALL = 440;
/** The least size a unit may be drawn at to begin with, in CSS pixels, for a finger to hit and an eye to read. */
const LEAST = 1.3;
/** How large a mark's unit is drawn, in CSS pixels, at any zoom: words are as large as a finger or an eye needs. */
const MARK = 1.35;

/** The zoom the town opens at. */
export const openingZoom = (s: Screen) => Math.max(1, Math.round(Math.max(LEAST, Math.min(s.w / WIDE, s.h / TALL)) * s.dpr));
/** The furthest out: the whole city, or one pixel for one. */
export const leastZoom = (s: Screen, city: Frame) => Math.max(1, Math.min(openingZoom(s), Math.floor(Math.min(s.w / city.w, s.h / city.h) * s.dpr)));

/** The part of the town in view. Its corner is on a pixel of the screen, and it keeps to the city where it can. */
export function frameOf(look: Look, s: Screen, city: Frame): Frame {
  const css = look.zoom / s.dpr, w = s.w / css, h = s.h / css;
  const keep = (at: number, size: number, from: number, whole: number) =>
    size >= whole ? from + (whole - size) / 2 : Math.min(from + whole - size, Math.max(from, at - size / 2));
  const snap = (v: number) => Math.round(v * look.zoom) / look.zoom;
  return { x: snap(keep(look.x, w, city.x, city.w)), y: snap(keep(look.y, h, city.y, city.h)), w, h };
}
export const middle = (f: Frame): Point => ({ x: f.x + f.w / 2, y: f.y + f.h / 2 });
export const inside = (f: Frame, p: Point, margin = 0) => p.x >= f.x + margin && p.x <= f.x + f.w - margin && p.y >= f.y + margin && p.y <= f.y + f.h - margin;

function screenNow(): Screen {
  return typeof window === "undefined" ? { w: 1280, h: 800, dpr: 1 } : { w: window.innerWidth, h: window.innerHeight, dpr: window.devicePixelRatio || 1 };
}

/** Where to look first: at `home`, moved toward the nearest thing there is to do just until that is in view. */
export function opening(home: Point, offers: Point[], s: Screen): Point {
  const near = [...offers].sort((a, b) => Math.hypot(a.x - home.x, a.y - home.y) - Math.hypot(b.x - home.x, b.y - home.y))[0];
  if (!near) return home;
  const css = openingZoom(s) / s.dpr;
  const along = (to: number, half: number, room: number) => Math.sign(to) * Math.max(0, Math.abs(to) - (half - room));
  return { x: home.x + along(near.x - home.x, s.w / 2 / css, 120), y: home.y + along(near.y - home.y, s.h / 2 / css, 90) };
}

/** The view of a city, starting at `home`, with `offers` what there is to do then and `onTap` told of every tap on it, before what was tapped: what it shows, whether it should glide there, and the hands that move it. */
export function useCamera(svg: RefObject<SVGSVGElement | null>, city: Frame, home: Point, offers: Point[], onTap: () => void) {
  const [screen, setScreen] = useState(screenNow);
  const [look, setLook] = useState<Look>(() => ({ ...opening(home, offers, screenNow()), zoom: openingZoom(screenNow()) }));
  const [glides, setGlides] = useState(false);
  const frame = frameOf(look, screen, city), css = look.zoom / screen.dpr;
  const now = useRef({ look, screen, frame, css });
  now.current = { look, screen, frame, css };
  /** What is on the screen now: partway through a glide, not yet the frame it is going to. */
  const seen = (): Frame => {
    const v = svg.current?.viewBox.baseVal;
    return v ? { x: v.x, y: v.y, w: v.width, h: v.height } : now.current.frame;
  };

  useEffect(() => {
    const on = () => { const s = screenNow(); setGlides(false); setScreen(s); setLook((l) => (s.dpr === now.current.screen.dpr ? l : { ...l, zoom: openingZoom(s) })); };
    window.addEventListener("resize", on);
    return () => window.removeEventListener("resize", on);
  }, []);

  /** Steps the zoom, the town staying put under the screen's point (px, py). */
  const zoomTo = (zoom: number, px: number, py: number) => {
    const { look, screen, css } = now.current, frame = seen();
    const z = Math.min(2 * openingZoom(screen), Math.max(leastZoom(screen, city), zoom));
    if (z === look.zoom) return;
    const next = z / screen.dpr, at = { x: frame.x + px / css, y: frame.y + py / css };
    setGlides(false);
    setLook({ x: at.x + (screen.w / 2 - px) / next, y: at.y + (screen.h / 2 - py) / next, zoom: z });
  };
  // React's own wheel listeners can't keep the page from scrolling
  useEffect(() => {
    const el = svg.current;
    if (!el) return;
    let turned = 0;
    const on = (e: WheelEvent) => {
      e.preventDefault();
      turned += e.deltaY * (e.deltaMode ? 30 : e.ctrlKey ? 8 : 1);
      if (Math.abs(turned) < 80) return;
      zoomTo(now.current.look.zoom - Math.sign(turned), e.clientX, e.clientY);
      turned = 0;
    };
    el.addEventListener("wheel", on, { passive: false });
    return () => el.removeEventListener("wheel", on);
  }, []); // eslint-disable-line react-hooks/exhaustive-deps

  // Fingers and the mouse. A press that never moves is a tap, and stays one.
  const down = useRef(new Map<number, Point>()), moved = useRef(false), pinch = useRef<{ gap: number; zoom: number }>(undefined);
  const hands = {
    onPointerDown: (e: PointerEvent) => {
      if (!down.current.size) moved.current = false;
      down.current.set(e.pointerId, { x: e.clientX, y: e.clientY });
      const two = [...down.current.values()];
      pinch.current = two.length === 2 ? { gap: Math.hypot(two[0].x - two[1].x, two[0].y - two[1].y), zoom: now.current.look.zoom } : undefined;
    },
    onPointerMove: (e: PointerEvent) => {
      const was = down.current.get(e.pointerId);
      if (!was) return;
      const at = { x: e.clientX, y: e.clientY };
      if (!moved.current) {
        if (Math.hypot(at.x - was.x, at.y - was.y) < 6) return;
        moved.current = true;
      }
      if (!svg.current?.hasPointerCapture(e.pointerId)) svg.current?.setPointerCapture(e.pointerId);
      down.current.set(e.pointerId, at);
      const two = [...down.current.values()];
      if (pinch.current && two.length === 2)
        return zoomTo(Math.round((pinch.current.zoom * Math.hypot(two[0].x - two[1].x, two[0].y - two[1].y)) / Math.max(1, pinch.current.gap)), (two[0].x + two[1].x) / 2, (two[0].y + two[1].y) / 2);
      const { css } = now.current, c = middle(seen());
      setGlides(false);
      setLook((l) => ({ ...l, x: c.x - (at.x - was.x) / css, y: c.y - (at.y - was.y) / css }));
    },
    onPointerUp: (e: PointerEvent) => { down.current.delete(e.pointerId); pinch.current = undefined; },
    onPointerCancel: (e: PointerEvent) => { down.current.delete(e.pointerId); pinch.current = undefined; },
    /** The click that ends a drag is no tap. */
    onClickCapture: (e: { stopPropagation: () => void }) => { if (moved.current) { moved.current = false; e.stopPropagation(); } else onTap(); },
  };
  return {
    screen, frame, css, glides,
    /** The scale marks are drawn at over the art, so that they read the same at any zoom. */
    marks: MARK / css,
    goTo: (p: Point) => { setGlides(true); setLook((l) => ({ ...l, ...p })); },
    hands,
  };
}
