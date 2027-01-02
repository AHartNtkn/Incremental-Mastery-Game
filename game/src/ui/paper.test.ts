import { describe, expect, it } from "vitest";
import { SIN, atItsOwnPixels, creasesOf, draw, pieces, scene, sheetOf, shutBook, type Pixels } from "./paper";

// A small house: a roof 20 wide over a wall 12 wide, every pixel its own colour.
const house: Pixels = (() => {
  const width = 24, height = 24, data = new Uint8ClampedArray(width * height * 4);
  for (let y = 2; y < 22; y++) for (let x = 0; x < width; x++) {
    const reach = y < 10 ? y + 1 : 6;
    if (x >= 12 - reach && x < 12 + reach) data.set([x * 9, y * 9, 120, 255], 4 * (y * width + x));
  }
  return { width, height, data };
})();
const c = creasesOf(house)!, sheet = sheetOf(c, 1);
const length = (v: number[]) => Math.hypot(v[0], v[1], v[2]);

describe("the pop-up page", () => {
  it("creases a house under its eave and at the quarters of its wall", () => {
    expect(c).toMatchObject({ left: 2, right: 22, top: 2, bottom: 22, eave: 10, crest: 6, wallL: 9, wallR: 15 });
  });
  it("is made of stiff pieces: none ever changes its size or its square corners", () => {
    const open = pieces(house, c, sheet, 180);
    for (let page = 0; page <= 180; page += 5) pieces(house, c, sheet, page).forEach((p, i) => {
      expect([p.w, p.h]).toEqual([open[i].w, open[i].h]);
      expect(length(p.u)).toBeCloseTo(length(open[i].u));
      expect(length(p.v)).toBeCloseTo(length(open[i].v));
      expect(p.u[0] * p.v[0] + p.u[1] * p.v[1] + p.u[2] * p.v[2]).toBeCloseTo(0);
    });
  });
  it("holds together: the strips always reach from the wall's side of the page to the far foot", () => {
    for (let page = 0; page <= 180; page += 15) {
      const ps = pieces(house, c, sheet, page), far = ps.find((p) => p.name === "far foot")!, strip = ps.filter((p) => p.name === "strip")[1];
      for (const k of [0, 1, 2]) expect(far.o[k] + far.h * far.v[k]).toBeCloseTo(strip.o[k] + strip.h * strip.v[k]);
    }
  });
  it("shut, lies just where shutBook says", () => {
    const s = scene(80, 80, { x: 40, y: 30 }), px = sheet.px;
    draw(s, pieces(house, c, sheet, 0), 3 * px, 0, px);
    const xs: number[] = [], ys: number[] = [];
    s.id.forEach((id, i) => { if (id >= 0) { xs.push(i % 80); ys.push(Math.floor(i / 80)); } });
    // the picture's own pixels, from the fold's place in it
    const b = shutBook(c, sheet), x = 40 - (c.wallL + c.wallR) / 2, y = 30 - (c.bottom - Math.round(sheet.foot * SIN));
    for (const [seen, said] of [[Math.min(...xs), b.left + x], [Math.max(...xs) + 1, b.right + x], [Math.min(...ys), b.top + y], [Math.max(...ys) + 1, b.bottom + y]]) expect(Math.abs(seen - said)).toBeLessThanOrEqual(1);
  });
  it("shut, keeps every piece of the building between its leaves", () => {
    for (const p of pieces(house, c, sheet, 0)) for (const [a, b] of [[0, 0], [p.w, 0], [0, p.h], [p.w, p.h]]) {
      const y = p.o[1] + a * p.u[1] + b * p.v[1], x = p.o[0] + a * p.u[0];
      expect(y).toBeGreaterThanOrEqual(-sheet.deep - 1e-6);
      expect(Math.abs(x)).toBeLessThanOrEqual(sheet.half + 1e-6);
    }
  });
  it("shut, shows its cover and the edges of its leaves, and nothing of what is inside", () => {
    const s = scene(120, 120, { x: 60, y: 60 }), ps = pieces(house, c, sheet, 0);
    draw(s, ps, 3, 0, 1);
    const seen = new Set([...s.id].filter((k) => k >= 0).map((k) => ps[k].name));
    expect(seen).toContain("cover");
    expect(seen).toContain("front edge");
    for (const name of ["wall", "roof", "roof top", "left side", "right side"]) expect(seen).not.toContain(name);
  });
  it("open, is exactly the building's picture once the page has gone", () => {
    const s = scene(120, 120, { x: 48 + 12, y: 60 + c.bottom - Math.round(sheet.foot * SIN) });
    draw(s, pieces(house, c, sheet, 180), 0, 1, 1);
    for (let y = 0; y < 24; y++) for (let x = 0; x < 24; x++)
      expect([...s.rgba.subarray(4 * ((y + 60) * 120 + x + 48), 4 * ((y + 60) * 120 + x + 48) + 4)], `${x},${y}`).toEqual([...house.data.subarray(4 * (y * 24 + x), 4 * (y * 24 + x) + 4)]);
  });
  it("takes pixel art saved large back to its own pixels", () => {
    const big: Pixels = { width: 96, height: 96, data: new Uint8ClampedArray(96 * 96 * 4) };
    for (let y = 0; y < 96; y++) for (let x = 0; x < 96; x++) { const j = 4 * ((y >> 2) * 24 + (x >> 2)); big.data.set(house.data.subarray(j, j + 4), 4 * (y * 96 + x)); }
    expect(atItsOwnPixels(big)).toEqual(house);
  });
});
