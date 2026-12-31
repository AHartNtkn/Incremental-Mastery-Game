import { describe, expect, it } from "vitest";
import { Life, plan, type City, type Rules } from "./life";
import { way } from "./streets";

const rules: Rules = {
  day: ["morning", "recess"], part: 60, pace: 10, reach: 200, spread: 10, apart: 0,
  activities: {
    sweep: { when: ["morning"], least: 1, seats: [{ x: 0, y: 0, face: 0 }] },
    catch: { when: ["recess"], least: 2, seats: [{ x: -10, y: 0, face: 1 }, { x: 10, y: 0, face: 3 }] },
  },
};
const streets = { points: [{ x: 0, y: 0 }, { x: 100, y: 0 }, { x: 100, y: 100 }], links: [[0, 1], [1, 2]] as [number, number][] };
const who = (id: string, x: number, y: number) => ({ id, kind: "pencil", home: { x, y }, friends: [] });
const city: City = {
  streets, residents: [who("a", 0, 10), who("b", 100, 90), who("c", 50, 10)],
  places: [{ id: "a/step", does: "sweep", x: 20, y: 5, home: "a" }, { id: "b/step", does: "sweep", x: 90, y: 50, home: "b" }, { id: "field", does: "catch", x: 50, y: -10 }],
};

describe("streets", () => {
  it("goes the shortest way along the streets", () => {
    const w = way(streets, { x: 0, y: 10 }, { x: 110, y: 100 })!;
    expect(w.at).toEqual([{ x: 0, y: 10 }, { x: 0, y: 0 }, { x: 100, y: 0 }, { x: 100, y: 100 }, { x: 110, y: 100 }]);
    expect(w.length).toBeCloseTo(220);
  });
  it("finds no way where no street links the two", () => {
    const cut = { points: [...streets.points, { x: 500, y: 0 }, { x: 600, y: 0 }], links: [...streets.links, [3, 4]] as [number, number][] };
    expect(way(cut, { x: 0, y: 0 }, { x: 550, y: 0 })).toBeUndefined();
  });
});

describe("life", () => {
  it("gives everyone one outing, never two to a seat, and only what belongs to that part of the day", () => {
    for (let day = 0; day < 20; day++) for (const part of [0, 1]) {
      const p = plan(city, rules, day, part), seats = [...p.values()].filter((o) => o.place).map((o) => `${o.place!.id}/${o.seat}`);
      expect(p.size).toBe(3);
      expect(new Set(seats).size).toBe(seats.length);
      for (const o of p.values()) if (o.place) expect(rules.activities[o.place.does].when).toContain(rules.day[part]);
    }
  });
  it("uses every place within a few days", () => {
    const seen = new Set<string>();
    for (let day = 0; day < 4; day++) for (const part of [0, 1]) for (const o of plan(city, rules, day, part).values()) if (o.place) seen.add(o.place.id);
    expect(seen.size).toBe(3);
  });
  it("puts one thing at a time on a square", () => {
    const both = { ...city, places: ["one", "two"].map((id) => ({ id, does: "sweep", x: 40, y: 0, ground: "square" })) };
    for (let day = 0; day < 20; day++) expect([...plan(both, rules, day, 0).values()].filter((o) => o.place).length).toBe(1);
  });
  it("has those with nothing on call on each other, two at a door, the one at home first", () => {
    const quiet = { ...city, places: [] }, chat = { ...rules, chat: "chat", activities: { ...rules.activities, chat: { when: [], least: 2, seats: [{ x: -9, y: 0, face: 1 }, { x: 9, y: 0, face: 3 }] } } };
    let calls = 0;
    for (let day = 0; day < 10; day++) for (const [id, o] of plan(quiet, chat, day, 0)) if (o.place) { calls++; expect(o.place.home === id).toBe(o.seat === 0); }
    expect(calls).toBeGreaterThan(4);
  });
  it("has someone near a small moment go to it, do it once, and go back", () => {
    const small = { ...rules, small: { every: 10, chance: 1, reach: 80 }, activities: { ...rules.activities, peek: { when: [], least: 1, lasts: 5, seats: [{ x: 0, y: 0, face: 0 }] } } };
    const life = new Life({ ...city, places: [{ id: "wall", does: "peek", x: 20, y: 5, home: "a", small: true }] }, small);
    let spells = 0, was = false;
    for (let t = 0; t < 240; t += .25) {
      const at = life.at(t).filter((r) => r.there === "wall" && r.doing), is = at.length > 0;
      expect(at.length).toBeLessThan(2);
      if (is) expect(at[0].doing!.for).toBeLessThanOrEqual(5.25);
      if (is && !was) spells++;
      was = is;
    }
    expect(spells).toBeGreaterThan(3);
  });
  it("keeps a small moment out of the way: one or the other goes on, never both", () => {
    const small = { ...rules, small: { every: 10, chance: 1, reach: 200 }, activities: { ...rules.activities, peek: { when: [], least: 1, lasts: 8, seats: [{ x: 0, y: 0, face: 0 }] } } };
    const both = (crowds: string[]) => {
      const life = new Life({ ...city, places: [{ id: "step", does: "sweep", x: 20, y: 5, home: "a" }, { id: "wall", does: "peek", x: 22, y: 5, home: "a", small: true, crowds }] }, small);
      return Array.from({ length: 1200 }, (_, t) => life.at(t / 2).filter((r) => r.doing).map((r) => r.there)).filter((on) => on.includes("wall") && on.includes("step")).length;
    };
    expect(both([])).toBeGreaterThan(0);
    expect(both(["step"])).toBe(0);
  });
  it("tells what goes on at a building to its end, before the next thing there begins", () => {
    const long = { ...rules, activities: { ...rules.activities, march: { when: ["morning", "recess"], least: 1, lasts: 25, seats: [{ x: 0, y: 0, face: 0 }] } } };
    const life = new Life({ ...city, places: [{ id: "roof", does: "march", x: 0, y: 10, home: "a", ground: "a" }] }, long), told: number[] = [];
    let at = -1;
    for (let t = 0; t < 600; t += .25) {
      const on = life.at(t).filter((r) => r.doing);
      expect(on.length).toBeLessThan(2);
      const now = on[0]?.doing!.for ?? -1;
      if (at >= 0 && now < at) told.push(at);
      at = now;
    }
    expect(told.length).toBeGreaterThan(3);
    for (const x of told.slice(1)) expect(Math.abs(x / 25 - Math.round(x / 25))).toBeLessThan(.03);
  });
  it("never has the same thing going on twice within sight", () => {
    const two = { ...city, places: [{ id: "one", does: "sweep", x: 10, y: 0 }, { id: "two", does: "sweep", x: 90, y: 0 }] };
    const going = (apart: number) => [...plan(two, { ...rules, apart }, 0, 0).values()].filter((o) => o.place).length;
    expect(going(50)).toBe(2);
    expect(going(100)).toBe(1);
  });
  it("moves nobody faster than their pace, from one part of the day into the next", () => {
    const life = new Life(city, rules);
    let last = life.at(0);
    for (let t = 0.1; t < 600; t += 0.1) {
      const now = life.at(t);
      now.forEach((n, i) => expect(Math.hypot(n.x - last[i].x, n.y - last[i].y)).toBeLessThan(rules.pace * 0.1 + 1e-6));
      last = now;
    }
  });
  it("starts a game only once both players are there", () => {
    const life = new Life(city, rules);
    for (let t = 0; t < 600; t += 0.5) {
      const playing = life.at(t).filter((n) => n.doing?.what === "catch");
      expect([0, 2]).toContain(playing.length);
    }
  });
  it("sends the resident of a new upgrade to try it at once", () => {
    const life = new Life(city, rules);
    life.at(70);
    life.change({ ...city, places: [...city.places, { id: "a/new", does: "sweep", x: 10, y: 20, home: "a" }] });
    life.at(71);
    expect(life.at(100).find((n) => n.id === "a")!.doing).toMatchObject({ what: "sweep", at: "a/new" });
  });
  it("has a new resident step out to say hello until the next part of the day", () => {
    const life = new Life(city, rules);
    life.at(10);
    life.change({ ...city, residents: [...city.residents, who("d", 60, 10)] });
    expect(life.at(11).find((n) => n.id === "d")!.hello).toBe(true);
    expect(life.at(75).find((n) => n.id === "d")!.hello).toBeUndefined();
  });
});
