// Calm movement for the town. Everything here eases in and out, does one thing at a time, and is skipped for a player
// whose system asks for less motion.

import { useEffect, useLayoutEffect, useRef, useState, type RefObject } from "react";

export const lessMotion = () => typeof matchMedia !== "undefined" && matchMedia("(prefers-reduced-motion: reduce)").matches;

/** 0..1 to 0..1, slow at both ends. */
export const ease = (t: number) => (1 - Math.cos(Math.PI * Math.min(1, Math.max(0, t)))) / 2;
/** How far a stretch from `a` to `b` of a movement has come, eased. */
export const stretch = (t: number, a: number, b: number) => ease((t - a) / (b - a));

/** Runs from 0 to 1 over `ms`, starting `delay` after it is mounted. */
export function useProgress(delay: number, ms: number): number {
  const [t, setT] = useState(0);
  useEffect(() => {
    if (lessMotion()) return setT(1);
    const from = performance.now() + delay;
    let h = requestAnimationFrame(function step(now) {
      const x = Math.min(1, Math.max(0, (now - from) / ms));
      setT(x);
      if (x < 1) h = requestAnimationFrame(step);
    });
    return () => cancelAnimationFrame(h);
  }, [delay, ms]);
  return t;
}

export type Frame = { x: number; y: number; w: number; h: number };

/** The frame a share `t` of the way from one to the other: its middle moves straight, its size by an even zoom. */
export function between(a: Frame, b: Frame, t: number): Frame {
  if (t >= 1) return b;
  const w = a.w * (b.w / a.w) ** t, h = a.h * (b.h / a.h) ** t;
  const cx = a.x + a.w / 2 + t * (b.x + b.w / 2 - a.x - a.w / 2), cy = a.y + a.h / 2 + t * (b.y + b.h / 2 - a.y - a.h / 2);
  return { x: cx - w / 2, y: cy - h / 2, w, h };
}
const box = (f: Frame) => `${f.x} ${f.y} ${f.w} ${f.h}`;

/** Glides an svg's view to `to` whenever `to` changes, from wherever it is, or goes there at once when `ms` is 0. Returns the viewBox to draw it with first. */
export function useGlide(svg: RefObject<SVGSVGElement | null>, to: Frame, ms: number): string {
  const [first] = useState(() => box(to));
  const at = useRef(to);
  useLayoutEffect(() => {
    const from = at.current;
    const show = (f: Frame) => { at.current = f; svg.current?.setAttribute("viewBox", box(f)); };
    if (box(from) === box(to)) return;
    if (lessMotion() || !ms) return show(to);
    let start: number | undefined;
    let h = requestAnimationFrame(function step(now) {
      start ??= now;
      const t = Math.min(1, (now - start) / ms);
      show(between(from, to, ease(t)));
      if (t < 1) h = requestAnimationFrame(step);
    });
    return () => cancelAnimationFrame(h);
  }, [to.x, to.y, to.w, to.h, ms]); // eslint-disable-line react-hooks/exhaustive-deps
  return first;
}
