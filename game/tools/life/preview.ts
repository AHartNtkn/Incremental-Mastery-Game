// Shows residents and activities as they are drawn in the game, enlarged, for whoever makes them. From game/:
//     npx tsx tools/life/preview.ts <subject> act <name> <out.png> [kinds]    six moments of the activity, kinds in its seats
//         --frames 0,8,16    these moments instead, three to a row
//         --seats 1          only this many of its seats taken
//         --on perimeter.1   at that building with all its upgrades, where its building.json puts it, and with its creatures;
//                            and the finished neighbors that stand before it in the city; --bare leaves the upgrades out that it doesn't need
//         --thing            with a red box standing in for the building's own thing
//     npx tsx tools/life/preview.ts <subject> wild <name> <out.png>           eighteen moments of an animal (src/life/wild.ts), the
//         --frames 0,8,16    these moments instead, six to a row         cross marking its home
//         --ground "#3f8fc4" on this colour instead of meadow
//     npx tsx tools/life/preview.ts <subject> creatures <building> <folder>   for draw.py: each creature of a building at rest, as
//                            <name>.rgba, a layer of the building's canvas (280 by 136)
//     npx tsx tools/life/preview.ts <subject> kinds <out.png> [kinds]         each kind standing, walking, sitting, from every side
import { deflateSync, inflateSync } from "node:zlib";
import { existsSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { parseArgs } from "node:util";
import { draw, rgbOf, type Picture } from "../../src/life/draw";
import { figure, SIZE, THING, type Act, type Face, type Kind, type Pose, type Thing } from "../../src/life/figure";
import { picture, type Animal } from "../../src/life/wild";

const { positionals, values: option } = parseArgs({ allowPositionals: true, options: { frames: { type: "string" }, seats: { type: "string" }, thing: { type: "boolean" }, ground: { type: "string" }, on: { type: "string" }, bare: { type: "boolean" } } });
const [subject, what, ...rest] = positionals;
const folder = resolve(import.meta.dirname, "../../content", subject, "town/life");
const load = async <T>(part: string, name: string): Promise<T> => (await import(`${folder}/${part}/${name}.ts`)).default;
const names = readdirSync(`${folder}/kinds`).map((f) => f.replace(".ts", ""));

class Sheet {
  data: Uint8ClampedArray;
  constructor(readonly w: number, readonly h: number, ground: string) { this.data = new Uint8ClampedArray(w * h * 4); for (let i = 0; i < w * h; i++) this.data.set([...rgbOf(ground), 255], i * 4); }
  put(p: Picture, x: number, y: number) {
    for (let j = 0; j < p.h; j++) for (let i = 0; i < p.w; i++) {
      const X = x - p.left + i, Y = y - p.foot + j, a = p.data[(j * p.w + i) * 4 + 3] / 255;
      if (!a || X < 0 || Y < 0 || X >= this.w || Y >= this.h) continue;
      const at = (Y * this.w + X) * 4;
      for (let c = 0; c < 3; c++) this.data[at + c] = this.data[at + c] * (1 - a) + p.data[(j * p.w + i) * 4 + c] * a;
    }
  }
  sheet(s: Sheet, x: number, y: number) { for (let j = 0; j < s.h; j++) this.data.set(s.data.subarray(j * s.w * 4, (j + 1) * s.w * 4), ((y + j) * this.w + x) * 4); }
  save(path: string, zoom: number) {
    const w = this.w * zoom, h = this.h * zoom, raw = Buffer.alloc((w * 3 + 1) * h);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const from = (Math.floor(y / zoom) * this.w + Math.floor(x / zoom)) * 4; for (let c = 0; c < 3; c++) raw[y * (w * 3 + 1) + 1 + x * 3 + c] = this.data[from + c]; }
    const chunk = (type: string, body: Buffer) => { const b = Buffer.concat([Buffer.from(type), body]), n = Buffer.alloc(4), c = Buffer.alloc(4); n.writeUInt32BE(body.length); c.writeUInt32BE(crc(b)); return Buffer.concat([n, b, c]); };
    const head = Buffer.alloc(13); head.writeUInt32BE(w); head.writeUInt32BE(h, 4); head.set([8, 2, 0, 0, 0], 8);
    writeFileSync(path, Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk("IHDR", head), chunk("IDAT", deflateSync(raw)), chunk("IEND", Buffer.alloc(0))]));
  }
}
/** A building's layer, as draw.py saves it: eight bits each of red, green, blue and alpha. */
function layer(path: string): Picture {
  const b = readFileSync(path), w = b.readUInt32BE(16), h = b.readUInt32BE(20), parts: Buffer[] = [];
  if (b[24] !== 8 || b[25] !== 6) throw new Error(`${path} is not an 8-bit RGBA image`);
  for (let at = 8; at < b.length;) { const n = b.readUInt32BE(at); if (b.toString("latin1", at + 4, at + 8) === "IDAT") parts.push(b.subarray(at + 8, at + 8 + n)); at += n + 12; }
  const raw = inflateSync(Buffer.concat(parts)), data = new Uint8ClampedArray(w * h * 4), row = w * 4;
  for (let y = 0; y < h; y++) for (let x = 0; x < row; x++) {
    const kind = raw[y * (row + 1)], a = x < 4 ? 0 : data[y * row + x - 4], u = y ? data[(y - 1) * row + x] : 0, c = x < 4 || !y ? 0 : data[(y - 1) * row + x - 4], p = a + u - c;
    const near = Math.abs(p - a) <= Math.abs(p - u) && Math.abs(p - a) <= Math.abs(p - c) ? a : Math.abs(p - u) <= Math.abs(p - c) ? u : c;
    data[y * row + x] = (raw[y * (row + 1) + 1 + x] + [0, a, u, (a + u) >> 1, near][kind]) & 255;
  }
  return { w, h, left: w / 2, foot: h / 2 + 40, data };
}
function crc(b: Buffer) { let c = -1; for (const x of b) { c ^= x; for (let k = 0; k < 8; k++) c = (c >>> 1) ^ (c & 1 ? 0xedb88320 : 0); } return ~c >>> 0; }

if (what === "creatures") {
  const [home, to] = rest, { lives = [] } = JSON.parse(readFileSync(`${folder}/../buildings/${home.replaceAll(":", "-")}/building.json`, "utf8")) as { lives?: { does?: string; creature?: boolean; at: number[] }[] };
  for (const l of lives.filter((l) => l.creature)) {
    const name = l.does!.toLowerCase().trim().replace(/\s+/g, "-"), w = 280, h = 136, data = new Uint8ClampedArray(w * h * 4);
    if (!existsSync(`${folder}/acts/${name}@${home.replaceAll(":", "-")}.ts`)) continue;
    const act = await load<Act>("acts", `${name}@${home.replaceAll(":", "-")}`), num = (v: number | ((k: number) => number)) => (typeof v === "number" ? v : v(0));
    for (const t of [...(act.flat ?? []).map((draw) => ({ x: 0, y: 0, draw })), ...(act.stand ?? []).filter((t) => !t.needs)]) {
      const p = draw((s) => t.draw(s, 0), THING.w, THING.h, THING.foot), left = Math.round(w / 2 + (l.at[0] + num(t.x)) * 10) - p.left, top = Math.round(h / 2 + 40 - (l.at[1] + num(t.y) + l.at[2]) * 7.07) - p.foot;
      for (let y = 0; y < p.h; y++) for (let x = 0; x < p.w; x++) if (p.data[(y * p.w + x) * 4 + 3] && x + left >= 0 && x + left < w && y + top >= 0 && y + top < h) data.set(p.data.subarray((y * p.w + x) * 4, (y * p.w + x) * 4 + 4), ((y + top) * w + x + left) * 4);
    }
    writeFileSync(`${to}/${name}.rgba`, data);
  }
} else if (what === "act") {
  const [name, out, list] = rest, act = await load<Act>("acts", name), kinds = await Promise.all((list?.split(",") ?? ["pencil", "brick", "chalk", "pot", "milk", "crayon", "eraser"]).map((n) => load<Kind>("kinds", n)));
  const frames = option.frames?.split(",").map(Number) ?? [0, 1, 2, 3, 4, 5].map((n) => Math.floor((act.loop * n) / 6));
  const thing: Thing | undefined = option.thing ? (q, x, y, z) => void q.box("red", x, y - .3, z, .6, .6, .6) : undefined;
  // Where it happens: open ground, or a building, whose front's middle is then at (cx, cy) of each moment's picture.
  type Entry = { does?: string; creature?: boolean; needs?: string[]; at: number[] };
  const plan = option.on ? JSON.parse(readFileSync(`${folder}/../buildings/${option.on.replaceAll(":", "-")}/building.json`, "utf8")) as { upgrades: { id: string }[]; lives: Entry[] } : undefined;
  const slug = (t?: string) => (t ?? "").toLowerCase().trim().replace(/\s+/g, "-"), file = (l: Entry) => `${slug(l.does)}@${option.on?.replaceAll(":", "-")}`, here = plan?.lives.find((l) => slug(l.does) === name.split("@")[0]);
  if (plan && !here) throw new Error(`${option.on} has no life called ${name}`);
  const at = `${folder}/../buildings/${option.on?.replaceAll(":", "-")}`, layers = plan ? ["ground", "building", ...plan.upgrades.map((u) => u.id).filter((u) => !option.bare || here!.needs?.includes(u))].map((n) => `${at}/${n}.png`).filter(existsSync).map(layer) : [];
  // The finished buildings that stand nearer us in the city and cover part of this one, from the farthest to the nearest.
  type Plot = { x: number; y: number };
  const plots = plan ? (JSON.parse(readFileSync(`${folder}/../layout.json`, "utf8")) as { plots: Record<string, Plot> }).plots : {}, own = plots[option.on ?? ""];
  const before = Object.entries(plots).filter(([, p]) => p.y > own.y && p.y < own.y + 136 && Math.abs(p.x - own.x) < 200).sort(([, a], [, b]) => a.y - b.y).flatMap(([id, p]) => {
    const dir = `${folder}/../buildings/${id.replaceAll(":", "-")}`;
    if (!existsSync(`${dir}/building.json`)) return [];
    const { upgrades = [] } = JSON.parse(readFileSync(`${dir}/building.json`, "utf8")) as { upgrades?: { id: string }[] };
    return ["building", ...upgrades.map((u) => u.id)].map((n) => `${dir}/${n}.png`).filter(existsSync).map((f) => ({ picture: layer(f), x: p.x - own.x, y: p.y - own.y }));
  });
  const creatures = await Promise.all((plan?.lives ?? []).filter((l) => l.creature && l !== here && file(l) !== act.instead && existsSync(`${folder}/acts/${file(l)}.ts`)).map(async (l) => ({ act: await load<Act>("acts", file(l)), at: l.at })));
  const w = plan ? 190 : 130, h = plan ? 146 : 100, cx = plan ? 90 : 65, cy = plan ? 120 : 62, rows = Math.ceil(frames.length / 3);
  const all = new Sheet(w * 3 + 4, (h + 2) * rows - 2, "#ffffff"), num = (v: number | ((k: number) => number), k: number) => (typeof v === "number" ? v : v(k));
  for (const [n, k] of frames.entries()) {
    const s = new Sheet(w, h, n % 2 || plan ? "#98ca6c" : "#d8b27c");
    for (const l of layers) s.put(l, cx, cy);
    const up: { y: number; z: number; x: number; p: () => Picture }[] = [];
    const show = (a: Act, [X, Y, Z]: number[], who: Kind[], q = k % a.loop) => {
      const mx = X - (a.seats[0]?.x ?? 0), my = Y - (a.seats[0]?.y ?? 0);
      for (const f of a.flat ?? []) s.put(draw((o) => f(o, q, thing), THING.w, THING.h, THING.foot), Math.round(cx + mx * 10), Math.round(cy - (my + Z) * 7.07));
      for (const t of a.stand ?? []) if (!t.needs || !option.bare || here!.needs?.includes(t.needs)) up.push({ x: mx + num(t.x, q), y: my + num(t.y, q), z: Z, p: () => draw((o) => t.draw(o, q, thing), THING.w, THING.h, THING.foot) });
      a.seats.slice(0, Number(option.seats ?? a.seats.length)).forEach((seat, i) => { const pose = a.pose(i, q, thing); up.push({ x: mx + seat.x + (pose.dx ?? 0), y: my + seat.y + (pose.dy ?? 0), z: Z, p: () => figure(who[i % who.length], undefined, undefined, pose.face ?? seat.face, pose) }); });
    };
    for (const c of creatures) show(c.act, c.at, []);
    show(act, here?.at ?? [act.seats[0]?.x ?? 0, act.seats[0]?.y ?? 0, 0], kinds);
    for (const u of up.sort((a, b) => b.y - a.y)) s.put(u.p(), Math.round(cx + u.x * 10), Math.round(cy - (u.y + u.z) * 7.07));
    for (const b of before) s.put(b.picture, cx + b.x, cy + b.y);
    all.sheet(s, (n % 3) * (w + 2), Math.floor(n / 3) * (h + 2));
  }
  all.save(out, 5);
  console.log(`${out}: frames ${frames.join(", ")} of ${act.loop}`);
  // A picture that can't be drawn stops the whole city: every moment is tried, and says which one it was.
  for (let k = 0; k < act.loop; k++) try {
    for (const f of act.flat ?? []) draw((o) => f(o, k), THING.w, THING.h, THING.foot);
    for (const t of act.stand ?? []) { num(t.x, k); num(t.y, k); draw((o) => t.draw(o, k), THING.w, THING.h, THING.foot); }
    act.seats.forEach((seat, i) => { const pose = act.pose(i, k); figure(kinds[(k + i) % kinds.length], undefined, undefined, pose.face ?? seat.face, pose); });
  } catch (e) { console.error(`${name}: frame ${k} can't be drawn: ${(e as Error).stack}`); process.exit(1); }
} else if (what === "wild") {
  const [name, out] = rest, animal = await load<Animal>("wild", name);
  const frames = option.frames?.split(",").map(Number) ?? Array.from({ length: 18 }, (_, n) => Math.floor((animal.loop * n) / 18));
  const w = 2 * animal.reach.x + animal.size.w, h = 2 * animal.reach.y + animal.size.h, rows = Math.ceil(frames.length / 6);
  const all = new Sheet(w * 6 + 10, (h + 2) * rows - 2, "#ffffff");
  for (const [i, k] of frames.entries()) {
    const s = new Sheet(w, h, option.ground ?? "#88ba5d"), home = { x: w >> 1, y: animal.reach.y + animal.size.foot }, step = animal.step(k, 0);
    for (const [dx, dy] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]]) s.data.set([60, 40, 90, 255], ((home.y + dy) * w + home.x + dx) * 4);
    if (step) s.put(picture(animal, step.key), home.x + (step.x ?? 0), home.y + (step.y ?? 0));
    all.sheet(s, (i % 6) * (w + 2), Math.floor(i / 6) * (h + 2));
  }
  all.save(out, 5);
  console.log(`${out}: frames ${frames.join(", ")} of ${animal.loop}`);
} else if (what === "kinds") {
  const [out, list] = rest, wanted = list?.split(",") ?? names;
  const poses: [Face, Pose][] = [[0, {}], [1, {}], [2, {}], [3, { step: 1 }], [1, { step: 3 }], [0, { step: 1 }], [0, { sit: true }], [1, { sit: true }], [0, { blink: true, arms: [[-1, .35, 0, .3], [1, .35, 0, .3]] }], [1, { arms: [[-1, 0, .35, -.05], [1, 0, .35, -.05]] }]];
  const all = new Sheet(34 * poses.length, 34 * wanted.length, "#d8b27c");
  for (const [j, n] of wanted.entries()) { const kind = await load<Kind>("kinds", n); poses.forEach(([f, p], i) => all.put(figure(kind, undefined, undefined, f, p), 34 * i + 14, 34 * j + 29)); }
  all.save(out, 4);
} else throw new Error("say what to show: act, wild or kinds");
