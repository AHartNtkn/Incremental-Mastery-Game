// Countdowns and forecasts for the screen. Every bar on the screen shows how
// long until it fills and what happens then (a brainstorm note (removed 2026-12-07; see git history),
// "Every bar counts down"). These read the core state; they change nothing.

import { DAY_MS, latticeMs, nowMs, type GameState } from "../core/game";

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
