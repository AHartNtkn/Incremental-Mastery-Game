import { describe, expect, it } from "vitest";
import type { Animal } from "../life/wild";
import homes from "../../content/grade4/town/wildlife.json";
import { wildlife } from "./wildlife";

const files = import.meta.glob<Animal>("../../content/grade4/town/life/wild/*.ts", { eager: true, import: "default" });
const wild = Object.fromEntries(Object.entries(files).map(([p, a]) => [p.split("/").at(-1)!.replace(".ts", ""), a]));

describe("grade 4's wildlife", () => {
  it("has a picture for every home at every moment it shows itself", () => {
    const mover = wildlife({ wildlife: homes, life: { kinds: {}, acts: {}, wild } });
    for (let n = 0; n < 200; n++) for (const f of mover.pass(.37)) expect(f.k, f.id).toBeLessThan(f.strip.n);
    expect(mover.pass(0).length).toBeGreaterThan(homes.length / 2);
  });
});
