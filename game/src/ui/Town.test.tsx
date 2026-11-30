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
});
