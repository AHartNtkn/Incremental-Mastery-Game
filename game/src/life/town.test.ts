import { readdirSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";
import type { Flourish, Node } from "../content/schema";
import type { Town } from "../content/town";
import type { Act, Kind } from "./figure";
import { Life, plan } from "./life";
import { cityOf, FOOT, looksOf, rulesOf } from "./town";
import { walks } from "./streets";

const folder = resolve(import.meta.dirname, "../../content/grade4/town"), layout = JSON.parse(readFileSync(`${folder}/layout.json`, "utf8"));
const names = <T,>(files: Record<string, unknown>) => Object.fromEntries(Object.entries(files).map(([p, v]) => [p.split("/").at(-1)!.replace(".ts", ""), v])) as Record<string, T>;
const life = {
  kinds: names<Kind>(import.meta.glob("../../content/grade4/town/life/kinds/*.ts", { import: "default", eager: true })),
  acts: names<Act>(import.meta.glob("../../content/grade4/town/life/acts/*.ts", { import: "default", eager: true })),
};
const twelve: Flourish[] = Array.from({ length: 12 }, (_, i) => ({ id: `u${i}`, icon: "", name: "" }));
const ids = Object.keys(layout.plots);
const town = {
  life, streets: layout.streets, residents: {}, lives: {}, greens: layout.greens,
  plots: Object.fromEntries(ids.map((id) => [id, { ...layout.plots[id], levels: twelve }])),
  neighborhoodOf: Object.fromEntries(ids.map((id) => [id, layout.plots[id].neighborhood])),
} as unknown as Town;
const full = ids.map((id, i) => ({ node: { id, prereqs: i ? [ids[i - 1]] : [] } as unknown as Node, upgrades: twelve }));

describe("the whole of grade 4's city", () => {
  const { city } = cityOf(town, full), rules = rulesOf(life.acts);
  it("has every activity file's kinds and acts", () => {
    expect(Object.keys(life.acts).length).toBe(readdirSync(`${folder}/life/acts`).length);
    expect(city.residents.length).toBe(ids.length);
  });
  it("has people crossing every bridge", () => {
    const ends = layout.props.filter((p: { art: string }) => p.art.startsWith("bridge-")) as { art: string; x: number; y: number }[];
    const life = new Life(city, rules), left = new Set(ends.map((p) => p.art.split("-")[1]));
    expect(left.size).toBe(5);
    for (let t = 0; left.size && t < 15 * 300; t++) for (const r of life.at(t)) if (r.step) for (const name of left) {
      const [a, b] = ends.filter((p) => p.art.split("-")[1] === name), x = (a.x + b.x) / 2, y = (a.y + b.y) / 2 + FOOT - 14;
      if (Math.hypot(r.x - x, r.y - y) < 12) left.delete(name);
    }
    expect([...left]).toEqual([]);
  });
  it("gives every resident a look of their own", () => {
    expect(new Set(Object.values(looksOf(town)).map((l) => `${l.kind}/${l.colour}`)).size).toBe(ids.length);
  });
  it("never shows the same activity twice within sight, nor sends anyone further than they walk", () => {
    const far = walks(city.streets), home = new Map(city.residents.map((r) => [r.id, r.home]));
    for (let day = 0; day < 4; day++) for (let part = 0; part < rules.day.length; part++) {
      const p = plan(city, rules, day, part), on = new Map([...p.values()].flatMap((o) => (o.place ? [[o.place.id, o.place]] : [])));
      const all = [...on.values()].filter((x) => x.does !== rules.chat); // a chat at a door is small enough to go on at many
      for (const a of all) for (const b of all) if (a !== b && a.does === b.does) expect(Math.hypot(a.x - b.x, a.y - b.y)).toBeGreaterThanOrEqual(rules.apart);
      for (const [id, o] of p) if (o.place) expect(far(home.get(id)!, o.place)).toBeLessThanOrEqual(rules.reach);
      expect(all.length).toBeGreaterThan(4);
    }
  });
  it("starts the day in a moment", () => {
    const from = performance.now();
    new Life(city, rules).at(0);
    expect(performance.now() - from).toBeLessThan(1000);
  });
  it("brings something to do once all the upgrades it needs are bought, up on a building by its door", () => {
    const id = ids[0], plot = layout.plots[id], name = `water@${id.replaceAll(":", "-")}`, own = { ...town, life: { ...life, acts: { ...life.acts, [name]: life.acts.water } }, lives: { [id]: [{ does: "water", needs: ["u1", "u4"], at: [1, 2, 3], face: "back" }] } };
    const having = (...i: number[]) => cityOf(own, [{ node: full[0].node, upgrades: i.map((k) => twelve[k]) }]);
    expect(having(1).city.places.length).toBe(0);
    const c = having(4, 0, 1), seat = life.acts.water.seats[0];
    expect(c.city.places[0].y).toBeGreaterThan(plot.y + FOOT);
    expect(c.spots[`${id}/${name}`].at.y - seat.y * 10 * Math.SQRT1_2).toBeCloseTo(plot.y + FOOT - 5 * 10 * Math.SQRT1_2);
  });
  it("keeps what everybody has, which brings its own things, on open ground until a building's own is drawn", () => {
    const id = ids[0], own = { ...town, lives: { [id]: [{ does: "water", needs: [], at: [1, 2, 3], face: "back" }, { does: "water", small: true, needs: [], at: [1, 2, 3], face: "back" }] } };
    const { city, spots } = cityOf(own, [full[0]]);
    expect(city.places.map((p) => p.id)).toEqual([`${id}/water`]);
    expect(spots[`${id}/water`].on).toBeUndefined();
  });
});
