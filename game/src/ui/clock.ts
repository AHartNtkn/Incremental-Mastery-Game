// Countdowns and forecasts for the screen. Every bar on the screen shows how
// long until it fills and what happens then (docs/brainstorm/09-the-screen.md,
// "Every bar counts down"). These read the core state; they change nothing.

import { DAY_MS, nowMs, type GameState } from "../core/game";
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
 * A building's research bar. Research is planned only when a day starts, so
 * the earliest it can appear is the first midnight at or after the building's
 * due time (its interval at the recall target, core/game.ts researchDue). The
 * bar fills from the last practice to that moment.
 */
export function researchBar(g: GameState, last: number, dueDays: number): { fill: number; left: number } {
  const now = nowMs(g), lastMs = last * DAY_MS, dueMs = now + dueDays * DAY_MS;
  const end = nextMidnight(Math.max(dueMs, now) - 1);
  return { fill: Math.min(1, Math.max(0, (now - lastMs) / Math.max(1, end - lastMs))), left: end - now };
}

/**
 * Where the harvest is going: each field ripens at total / ripenDays until it
 * is used up, and everything stops when store + ripe reaches the cap
 * (core/economy.ts ripen). Exact for the fields planted so far.
 */
export function harvestForecast(p: Purse, cap: number): { left: number; end: number; full: boolean } {
  let held = p.store + (p.ripe ?? 0);
  if (held >= cap - 1e-6) return { left: 0, end: held, full: true };
  const fields = p.fields.filter((b) => b.left > 1e-9).map((b) => ({ rate: b.total / TUNING.ripenDays, left: b.left }));
  let t = 0;
  while (fields.length) {
    const flow = fields.reduce((a, b) => a + b.rate, 0);
    const next = Math.min(...fields.map((b) => b.left / b.rate));
    const room = cap - held;
    if (flow * next >= room) return { left: (t + room / flow) * DAY_MS, end: cap, full: true };
    held += flow * next;
    t += next;
    for (const b of fields) b.left -= b.rate * next;
    for (let i = fields.length - 1; i >= 0; i--) if (fields[i].left <= 1e-9) fields.splice(i, 1);
  }
  return { left: t * DAY_MS, end: held, full: false };
}

/** Milliseconds until the ripe pile alone covers `need` more coins (Infinity if the fields won't). */
export function untilRipe(p: Purse, cap: number, need: number): number {
  const ripe = p.ripe ?? 0;
  if (ripe >= need) return 0;
  const f = harvestForecast(p, cap);
  if (f.end - p.store < need - 1e-6) return Infinity;
  // bisection on the exact forecast: the ripe pile grows monotonically
  let lo = 0, hi = f.left;
  for (let k = 0; k < 40; k++) {
    const mid = (lo + hi) / 2;
    const held = ripeAfter(p, cap, mid);
    if (held - p.store >= need) hi = mid; else lo = mid;
  }
  return hi;
}

function ripeAfter(p: Purse, cap: number, ms: number): number {
  let held = p.store + (p.ripe ?? 0), t = ms / DAY_MS;
  const fields = p.fields.filter((b) => b.left > 1e-9).map((b) => ({ rate: b.total / TUNING.ripenDays, left: b.left }));
  while (fields.length && t > 0 && held < cap) {
    const flow = fields.reduce((a, b) => a + b.rate, 0);
    const step = Math.min(t, ...fields.map((b) => b.left / b.rate));
    held = Math.min(cap, held + flow * step);
    t -= step;
    for (const b of fields) b.left -= b.rate * step;
    for (let i = fields.length - 1; i >= 0; i--) if (fields[i].left <= 1e-9) fields.splice(i, 1);
  }
  return held;
}
