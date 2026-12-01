import { describe, expect, it } from "vitest";
import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { Town } from "./Town";
import { normalize } from "../content/schema";
import { townOf, TOWN_SCHEMA } from "../content/town";
import { STUB } from "../content/stub-package";

const nodes = normalize(STUB);
const town = townOf(nodes, { ...STUB.town!, schema: TOWN_SCHEMA, monuments: [{ id: "w", x: 300, y: -200, puzzle: { id: "p", moves: ["answer.add"] } }] });
const draw = (open: boolean) => renderToStaticMarkup(createElement(Town, {
  plots: [], town, monuments: [{ id: "w", open }], wonder: { open: false, show: false },
  onBubble: () => {}, onBuilding: () => {}, onGround: () => {},
}));

describe("the town draws the town file's monuments", () => {
  it("draws an open monument where the town file places it", () => {
    expect(draw(true)).toContain('class="monument" transform="translate(300,-200)"');
  });
  it("hides a monument until its puzzle's units are learned", () => {
    expect(draw(false)).not.toContain('class="monument"');
  });
  it("draws a built building with its coin level's sprite and its flourishes' sprites", () => {
    const id = nodes[0].id;
    const t = townOf(nodes, { schema: TOWN_SCHEMA, subject: "stub", plots: { [id]: { x: 0, y: 0, building: ["house-0", "house-2"] } },
      art: { star: { svg: "<circle r='3' class='star'/>" } }, flourishes: [{ icon: "🏭", name: "Open", sprite: "star" }] });
    const plot = (level: number) => renderToStaticMarkup(createElement(Town, {
      plots: [{ node: nodes[0], state: "built", fill: 0, growth: 0, level, flourishes: level ? t.flourishes : [] }], town: t, monuments: [], wonder: { open: false, show: false },
      onBubble: () => {}, onBuilding: () => {}, onGround: () => {},
    }));
    expect(plot(0)).toContain(t.art["house-0"].svg);
    expect(plot(1)).toContain(t.art["house-2"].svg);
    expect(plot(1)).toContain(t.art.star.svg);
  });
});
