// Town art is PNG (game/TOWN.md). A PNG imported with the query "?sprite" becomes a sprite: its URL (Vite's own
// "?url" asset) and its size in pixels, read from the file's IHDR chunk when the module is built, so the town
// knows every image's size without loading it.
import { readFile } from "node:fs/promises";
import type { Plugin } from "vite";

const SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

/** A PNG file's width and height in pixels. */
export function pngSize(bytes: Buffer, path = "file"): { width: number; height: number } {
  if (bytes.length < 24 || !bytes.subarray(0, 8).equals(SIGNATURE) || bytes.toString("latin1", 12, 16) !== "IHDR")
    throw new Error(`${path} is not a PNG file`);
  return { width: bytes.readUInt32BE(16), height: bytes.readUInt32BE(20) };
}

export function pngSprites(): Plugin {
  return {
    name: "png-sprite",
    enforce: "pre",
    async load(id) {
      if (!id.endsWith(".png?sprite")) return;
      const file = id.slice(0, -"?sprite".length);
      const { width, height } = pngSize(await readFile(file), file);
      return `import src from ${JSON.stringify(`${file}?url`)};\nexport default { src, width: ${width}, height: ${height} };\n`;
    },
  };
}
