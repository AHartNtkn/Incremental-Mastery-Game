// Countdowns and forecasts for the screen. Every bar on the screen shows how
// long until it fills and what happens then (docs/brainstorm/09-the-screen.md,
// "Every bar counts down"). These read the core state; they change nothing.

import { DAY_MS, latticeMs, nowMs, type GameState } from "../core/game";
import { TUNING, type Purse } from "../core/economy";

/** A countdown that visibly ticks: "2d 4:07:09", "4:07:09", "7:09". */
export function countdown(ms: number): string {
  const s = Math.max(0, Math.ceil(ms / 1000));
  const d = Math.floor(s / 86400), h = Math.floor((s % 86400) / 3600), m = Math.floor((s % 3600) / 60), sec = s % 60;
  const p2 = (x: number) => String(x).padStart(2, "0");
  if (d) return `${d}d ${h}:${p2(m)}:${p2(sec)}`;
  if (h) return `${h}:${p2(m)}:${p2(sec)}`;
  return `${m}:${p2(sec)}`;
}

/** The first local midnight strictly after `ms` (the game's day changes there: core/game.ts dayKey). */
export function nextMidnight(ms: number): number {
  const d = new Date(ms);
  d.setHours(24, 0, 0, 0);
  return d.getTime();
}

/** The current day as a bar: when it started, when the next one starts. */
export function dayBar(g: GameState): { fill: number; left: number } {
  const now = nowMs(g), end = nextMidnight(now), start = end - DAY_MS;
  return { fill: (now - start) / (end - start), left: end - now };
}

/**
 * A building's research bar. Research comes only when a day starts; `day` is
 * the day start on which the planner's continuation next researches the
 * building (core/game.ts researchDays; 1 = the next midnight). The bar fills
 * from the last practice to that moment.
 */
export function researchBar(g: GameState, last: number, day: number): { fill: number; left: number } {
  const now = nowMs(g), lastMs = latticeMs(last);
  const end = nextMidnight(now) + (day - 1) * DAY_MS;
  return { fill: Math.min(1, Math.max(0, (now - lastMs) / Math.max(1, end - lastMs))), left: end - now };
}

/**
 * Where the inspiration coming in is going: each task's share comes in at total / ripenDays until it
 * is used up (core/economy.ts ripen). Exact for the tasks credited so far. `left` is when the last
 * of it is in, `end` what the town then holds.
 */
export function inflowForecast(p: Purse): { left: number; end: number } {
  const fields = p.fields.filter((b) => b.left > 1e-9);
  const left = fields.reduce((a, b) => Math.max(a, (b.left / b.total) * TUNING.ripenDays), 0);
  return { left: left * DAY_MS, end: p.store + p.ripe + fields.reduce((a, b) => a + b.left, 0) };
}

/** Milliseconds until the inspiration that has come in covers `need` more (Infinity if what is coming in won't). */
export function untilRipe(p: Purse, need: number): number {
  if (p.ripe >= need) return 0;
  const f = inflowForecast(p);
  if (f.end - p.store < need - 1e-6) return Infinity;
  // bisection on the exact forecast: the ripe pile grows monotonically
  let lo = 0, hi = f.left;
  for (let k = 0; k < 40; k++) {
    const mid = (lo + hi) / 2;
    if (ripeAfter(p, mid) >= need) hi = mid; else lo = mid;
  }
  return hi;
}

/** The ripe pile `ms` from now: each field still coming in adds total / ripenDays a day until used up. */
const ripeAfter = (p: Purse, ms: number) =>
  p.ripe + p.fields.reduce((a, b) => a + Math.min(b.left, (b.total / TUNING.ripenDays) * (ms / DAY_MS)), 0);
