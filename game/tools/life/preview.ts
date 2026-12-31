// Shows residents and activities as they are drawn in the game, enlarged, for whoever makes them. From game/:
//     npx tsx tools/life/preview.ts <subject> act <name> <out.png> [kinds]    six moments of the activity, kinds in its seats
//         --frames 0,8,16    these moments instead, three to a row
//         --seats 1          only this many of its seats taken
//         --thing            with a red box standing in for the building's own thing
//     npx tsx tools/life/preview.ts <subject> wild <name> <out.png>           eighteen moments of an animal (src/life/wild.ts), the
//         --frames 0,8,16    these moments instead, six to a row         cross marking its home
//         --ground "#3f8fc4" on this colour instead of meadow
//     npx tsx tools/life/preview.ts <subject> kinds <out.png> [kinds]         each kind standing, walking, sitting, from every side
import { deflateSync } from "node:zlib";
import { readdirSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { parseArgs } from "node:util";
import { draw, rgbOf, type Picture } from "../../src/life/draw";
import { figure, SIZE, THING, type Act, type Face, type Kind, type Pose, type Thing } from "../../src/life/figure";
import { picture, type Animal } from "../../src/life/wild";

const { positionals, values: option } = parseArgs({ allowPositionals: true, options: { frames: { type: "string" }, seats: { type: "string" }, thing: { type: "boolean" }, ground: { type: "string" } } });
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
function crc(b: Buffer) { let c = -1; for (const x of b) { c ^= x; for (let k = 0; k < 8; k++) c = (c >>> 1) ^ (c & 1 ? 0xedb88320 : 0); } return ~c >>> 0; }

if (what === "act") {
  const [name, out, list] = rest, act = await load<Act>("acts", name), kinds = await Promise.all((list?.split(",") ?? ["pencil", "brick", "chalk", "pot", "milk", "crayon", "eraser"]).map((n) => load<Kind>("kinds", n)));
  const frames = option.frames?.split(",").map(Number) ?? [0, 1, 2, 3, 4, 5].map((n) => Math.floor((act.loop * n) / 6)), rows = Math.ceil(frames.length / 3);
  const thing: Thing | undefined = option.thing ? (q, x, y, z) => void q.box("red", x, y - .3, z, .6, .6, .6) : undefined;
  const w = 130, h = 100, all = new Sheet(w * 3 + 4, (h + 2) * rows - 2, "#ffffff"), num = (v: number | ((k: number) => number), k: number) => (typeof v === "number" ? v : v(k));
  for (const [n, k] of frames.entries()) {
    const s = new Sheet(w, h, n % 2 ? "#98ca6c" : "#d8b27c");
    const put = (p: Picture, x: number, y: number) => s.put(p, Math.round(65 + x * 10), Math.round(62 - y * 7.07));
    for (const f of act.flat ?? []) put(draw((q) => f(q, k, thing), THING.w, THING.h, THING.foot), 0, 0);
    const up = [
      ...(act.stand ?? []).map((t) => ({ x: num(t.x, k), y: num(t.y, k), p: () => draw((q) => t.draw(q, k, thing), THING.w, THING.h, THING.foot) })),
      ...act.seats.slice(0, Number(option.seats ?? act.seats.length)).map((seat, i) => { const pose = act.pose(i, k, thing); return { x: seat.x + (pose.dx ?? 0), y: seat.y + (pose.dy ?? 0), p: () => figure(kinds[i % kinds.length], undefined, undefined, pose.face ?? seat.face, pose) }; }),
    ].sort((a, b) => b.y - a.y);
    for (const u of up) put(u.p(), u.x, u.y);
    all.sheet(s, (n % 3) * (w + 2), Math.floor(n / 3) * (h + 2));
  }
  all.save(out, 5);
  console.log(`${out}: frames ${frames.join(", ")} of ${act.loop}`);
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
