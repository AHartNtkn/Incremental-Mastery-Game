"""Draws a building and its upgrades in the town's look (LOOK.md). Run it from anywhere:

    python3 game/tools/art/draw.py <subject> <skill> brief [upgrade]      what the maker needs to know
    python3 game/tools/art/draw.py <subject> <skill> [piece ...]          draws the building and each upgrade that has a
                                                                          drawing, or only the pieces named
    python3 game/tools/art/draw.py <subject> scenery [name ...]           draws the town's other sprites
    python3 game/tools/art/draw.py <subject> <skill> preview <out.png>    the building, each upgrade on it and all of them, large, and
                                                                          the building in its street at the size it is seen

    python3 game/tools/art/draw.py <subject> <skill> finished <drawing.py> <out.png>
                                                                          one drawing of the whole finished place, large and in
                                                                          its street

A piece's drawing is a file beside the images it makes, game/content/<subject>/town/buildings/<skill>/: building.py, or
<upgrade id>.py. It defines draw(k), k being the kit (kit.py): (0, 0, 0) is the middle of the building's front at the
ground. The images are building.png, arriving.png (the building with the creatures that live there,
if it has any, for its pop-up book), ground.png (its doorstep and the shadows on the ground, drawn under everything that
stands) and <upgrade id>.png, all layers of one canvas. An upgrade's image is every pixel it changes, shadows included, so
upgrades may be bought in any order; two that would cover the same pixels are refused.

Everything else that stands in the town is drawn the same way: scenery/<name>.py in the subject's town folder makes <name>.png
and <name>-ground.png. The subject town-defaults is the shared art any town falls back on (game/content/town-defaults/), its
stopgap/ houses included. The ground itself is drawn by ground.py.
"""
import json
import runpy
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from kit import Kit            # noqa: E402
from look import CONTACT_ALPHA, SHADOW, SHADOW_ALPHA, hexed, paint, save_flat   # noqa: E402

ROOT = HERE.parents[2]
# Every building's canvas: its middle is the plot, and the middle of the building's front stands FOOT pixels below that.
# It is wide enough for the longest shadow.
WIDTH, HEIGHT, FOOT = 280, 136, 40
YARD = 2     # units of ground before the front wall that belong to the plot; the street begins after them
WIDE = 8     # a plot's width, in units, where layout.json gives it none
LOW = 8      # units: above this only the middle third of the plot's width may rise, so that the doors behind stay in view


def kit(seed):
    """A kit with nothing in it but bare ground to catch the shadows."""
    k = Kit(seed)
    k.box("air", 0, -20, -1, 60, 60, 1)
    return k


def shaded(picture, where):
    """RGBA for the shadows on open ground."""
    out = np.zeros(where.shape + (4,), "uint8")
    out[where & picture.contact] = (*(hexed(SHADOW) * 255).round(), round(255 * CONTACT_ALPHA))
    out[where & picture.shadow] = (*(hexed(SHADOW) * 255).round(), round(255 * SHADOW_ALPHA))
    return out


def layers(solids, width=WIDTH, height=HEIGHT, left=WIDTH // 2, base=HEIGHT // 2 + FOOT):
    """The picture of the solids, and its two layers: what stands, and what lies on the ground (as RGBA)."""
    p = paint(solids, width, height, left, base)
    opaque = np.dstack([p.rgb, np.full(p.rgb.shape[:2], 255, "uint8")])
    stands = (p.tag != "") & (p.tag != "ground")
    lies = np.where((p.tag == "ground")[..., None], opaque, shaded(p, p.tag == ""))
    return p, np.where(stands[..., None], opaque, 0).astype("uint8"), lies.astype("uint8")


def changes(before, after, own):
    """Where an upgrade changes the building's picture: its own pixels, and the shadow and light around them."""
    moved = (before.rgb != after.rgb).any(-1) & (after.tag != "")
    moved |= (after.tag == "") & (after.shadow & ~before.shadow)
    crowd = sum(np.roll(moved | own, s, (0, 1)).astype(int) for s in ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)))
    return own | (moved & (crowd >= 3))


def foldername(skill):
    """The folder of a skill's building: its id, with a dash for a colon, which some systems refuse in a path."""
    return skill.replace(":", "-")


def load(subject, skill):
    folder = ROOT / "game/content" / subject / "town/buildings" / foldername(skill)
    layout = folder.parents[1] / "layout.json"
    width = (json.loads(layout.read_text())["plots"].get(skill, {}) if layout.exists() else {}).get("width", WIDE)
    upgrades = json.loads((folder / "building.json").read_text())["upgrades"] if (folder / "building.json").exists() else []
    return folder, upgrades, width


def pieces(folder, skill, upgrades, width, wanted=None):
    """Draws the pieces wanted (all that have a drawing, if None) on a plot `width` units wide: {name: RGBA}."""
    def scene(*names):
        k = kit(skill)
        for name in names:
            k.tag = "building" if name == "building" else name
            k.at(0, 0)
            runpy.run_path(str(folder / f"{name}.py"))["draw"](k)
        return k.solids
    drawn = [u["id"] for u in upgrades if (folder / f"{u['id']}.py").exists()]
    alone = scene("building")
    before, stands, lies = layers(alone)
    out, where, clashes = {"building": stands, "ground": lies}, {}, []
    check("building", alone, stands[..., 3] > 0, width)
    for id in drawn:
        solids = scene("building", id)
        after, above, below = layers(solids)
        own = after.tag == id
        if not own.any():
            raise SystemExit(f"{id}: nothing of it can be seen")
        check(id, [s for s in solids if s["tag"] == id], own, width)
        changed = changes(before, after, own)
        out[id] = np.where(changed[..., None], np.where(above[..., 3:] > 0, above, below), 0).astype("uint8")
        for other, theirs in where.items():
            if (theirs & own).any():
                rows, columns = np.nonzero(theirs & own)
                clashes.append(f"{id} covers {len(rows)} pixels of {other}, from x {(columns.min() - WIDTH / 2) / 10:.1f} to {(columns.max() + 1 - WIDTH / 2) / 10:.1f},"
                               f" {(HEIGHT / 2 + FOOT - rows.max() - 1) / 7:.1f} to {(HEIGHT / 2 + FOOT - rows.min()) / 7:.1f} up the front wall")
        where[id] = own
    if clashes:
        raise SystemExit("every upgrade needs a place of its own:\n  " + "\n  ".join(clashes))
    # An upgrade's shadow never paints over another upgrade, whichever is bought first.
    for id in drawn:
        for other in drawn:
            if other != id:
                out[id][where[other]] = 0
    if wanted is not None:
        missing = [w for w in wanted if w not in out]
        if missing:
            raise SystemExit(f"no drawing for {', '.join(missing)} in {folder}")
    return out


def scenery(folder, names=()):
    """Draws the sprites of the folder's scenery/ and stopgap/, each on the smallest canvas its middle allows."""
    for source in sorted([*folder.glob("scenery/*.py"), *folder.glob("stopgap/*.py")]):
        if names and source.stem not in names:
            continue
        k = kit(source.stem)
        runpy.run_path(str(source))["draw"](k)
        if source.stem == "ground":   # a square of it, to repeat
            save_flat(paint(k.solids, 256, 256, 128, 128), source.with_suffix(".png"))
            continue
        width, height = 360, 280
        _, stands, lies = layers(k.solids, width, height, width // 2, height // 2 + FOOT)
        for name, art in ((source.stem, stands), (f"{source.stem}-ground", lies)):
            ys, xs = np.nonzero(art[..., 3])
            if not len(xs):
                continue
            w = max(width // 2 - xs.min(), xs.max() + 1 - width // 2)
            h = max(height // 2 - ys.min(), ys.max() + 1 - height // 2)
            Image.fromarray(art[height // 2 - h:height // 2 + h, width // 2 - w:width // 2 + w]).save(source.with_name(f"{name}.png"), optimize=True)
        print(source.with_suffix(".png").relative_to(ROOT))


def check(name, solids, own, width):
    edges = own[0].any() or own[-1].any() or own[:, 0].any() or own[:, -1].any()
    solid = [s for s in solids if s["mat"] != "air" and s["tag"] != "ground"]
    left, right = min(s["lo"][0] for s in solid), max(s["hi"][0] for s in solid)
    if edges:
        raise SystemExit(f"{name}: it reaches the edge of the {WIDTH} by {HEIGHT} canvas")
    if left < -width / 2 or right > width / 2:
        raise SystemExit(f"{name}: it spans {left:.2f} to {right:.2f}; its plot is {width} wide, from {-width / 2:.1f} to {width / 2:.1f}")
    if min(s["lo"][1] for s in solid) < -YARD:
        raise SystemExit(f"{name}: it stands {-min(s['lo'][1] for s in solid):.2f} before the front wall; the street begins at {YARD}")
    high = [s for s in solid if s["lo"][2] >= LOW]
    if high and (min(s["lo"][0] for s in high) < -width / 6 or max(s["hi"][0] for s in high) > width / 6):
        print(f"{name}: above {LOW} units it is wider than the middle third of its plot, and may hide a door behind it")


SHOWN = 160


def street(subject, skill, across, down, neighbors=False):
    """The town's own ground around the skill's plot, `across` by `down`, with the plot in the middle; with the neighbors, what
    is finished around it stands there too. Plain paving in a town whose ground isn't drawn."""
    town = ROOT / "game/content" / subject / "town"
    layout = json.loads((town / "layout.json").read_text())
    base, here = Image.new("RGBA", (across, down), "#d7ae76"), layout["plots"].get(skill)
    if not here or not (town / "scenery/ground.png").exists():
        return base
    left, top = here["x"] - across // 2, here["y"] - down // 2
    base.paste(Image.open(town / "scenery/ground.png").convert("RGBA"), (layout["ground"]["x"] - left, layout["ground"]["y"] - top))
    if neighbors:
        stand = [(p, town / "buildings" / foldername(i)) for i, p in layout["plots"].items() if i != skill and (town / "buildings" / foldername(i) / "building.png").exists()]
        for name in ("ground", "building"):
            for p, folder in sorted(stand, key=lambda s: s[0]["y"]):
                lay(base, Image.open(folder / f"{name}.png").convert("RGBA"), p["x"] - left, p["y"] - top)
    return base


def lay(base, art, x, y):
    """Lays the image on the base with its middle at (x, y), whatever of it falls inside."""
    whole = Image.new("RGBA", base.size)
    whole.paste(art, (x - art.width // 2, y - art.height // 2))
    base.alpha_composite(whole)


def over(ground, *images):
    """The layers on the ground, without the canvas's empty sides."""
    base = ground.copy()
    for a in images:
        base.alpha_composite(Image.fromarray(a))
    return base.crop((WIDTH // 2 - SHOWN // 2, 0, WIDTH // 2 + SHOWN // 2, HEIGHT))


def creatures(folder, subject, skill, bought):
    """The building's living creatures (building.json `lives`, `creature`) as they rest, one layer, for those whose upgrades
    are bought. The game draws them, so no piece may; what is judged by eye needs them."""
    lives = json.loads((folder / "building.json").read_text()).get("lives", []) if (folder / "building.json").exists() else []
    here = [life for life in lives if life.get("creature") and set(life.get("needs", [])) <= set(bought)]
    layer = Image.new("RGBA", (WIDTH, HEIGHT))
    if here:
        with tempfile.TemporaryDirectory() as to:
            subprocess.run(["npx", "tsx", "tools/life/preview.ts", subject, "creatures", skill, to], cwd=ROOT / "game", check=True)
            for life in here:
                drawn = Path(to) / ("-".join(life["does"].lower().split()) + ".rgba")
                if drawn.exists():
                    layer.alpha_composite(Image.frombytes("RGBA", (WIDTH, HEIGHT), drawn.read_bytes()))
    return np.array(layer)


def people(folder, skill, names, spots):
    """The whole building with a plain figure, 1 wide and 2 tall, at each spot where an upgrade's life has somebody stand."""
    k = kit(skill)
    for name in ("building", *names):
        k.tag = name
        k.at(0, 0)
        runpy.run_path(str(folder / f"{name}.py"))["draw"](k)
    k.at(0, 0)
    for x, y, z in spots:
        k.cone("pinkchalk", x, y, z, .5, .3, 1.3)
        k.ball("pinkchalk", x, y, z + 1.55, .45)
    return layers(k.solids)[1]


def preview(out, art, subject, skill, zoom=4):
    """Each piece large on its own ground, all of them, a figure at each spot in the upgrades' lives, and last the building
    in its street at the size it is seen in the game."""
    ground = street(subject, skill, WIDTH, HEIGHT)
    names = [n for n in art if n not in ("building", "ground")]
    views = [[art["ground"], art["building"]]] + [[art["ground"], art["building"], art[n]] for n in names]
    if len(names) > 1:
        for some in (names[::2], names[1::2], names):   # two halves, as if bought in different orders, and all of them
            views.append([art["ground"], art["building"], *(art[n] for n in some)])
    folder, upgrades, _ = load(subject, skill)
    always, whole = creatures(folder, subject, skill, []), creatures(folder, subject, skill, names)
    for v in views:
        v.append(always)
    views[-1][-1] = whole
    shown = [over(ground, *v).resize((SHOWN * zoom, HEIGHT * zoom), Image.NEAREST) for v in views]
    spots = [u["life"]["at"] for u in upgrades if u["id"] in names and "at" in (u.get("life") or {})]
    if spots:
        shown.append(over(ground, art["ground"], people(folder, skill, names, spots)).resize((SHOWN * zoom, HEIGHT * zoom), Image.NEAREST))
    place = street(subject, skill, SHOWN * zoom // 2, HEIGHT * zoom // 2, True)
    for a in [art["ground"], art["building"], *(art[n] for n in names), whole]:
        lay(place, Image.fromarray(a), place.width // 2, place.height // 2)
    shown.append(place.resize((SHOWN * zoom, HEIGHT * zoom), Image.NEAREST))
    across = min(4, len(shown))
    sheet = Image.new("RGB", (across * SHOWN * zoom, -(-len(shown) // across) * HEIGHT * zoom))
    for i, v in enumerate(shown):
        sheet.paste(v.convert("RGB"), (i % across * SHOWN * zoom, i // across * HEIGHT * zoom))
    sheet.save(out)


def finished(source, out, subject, skill, zoom=6):
    """One drawing of the whole finished place: large on its own ground, and in its street at the size it is seen in the game."""
    width = load(subject, skill)[2]
    k = kit(skill)
    k.at(0, 0)
    runpy.run_path(str(source))["draw"](k)
    _, stands, lies = layers(k.solids)
    check("the finished place", k.solids, stands[..., 3] > 0, width)
    large = over(street(subject, skill, WIDTH, HEIGHT), lies, stands).resize((SHOWN * zoom, HEIGHT * zoom), Image.NEAREST)
    place = street(subject, skill, SHOWN * zoom // 2, HEIGHT * zoom // 2, True)
    for a in (lies, stands):
        lay(place, Image.fromarray(a), place.width // 2, place.height // 2)
    sheet = Image.new("RGB", (2 * large.width, large.height))
    sheet.paste(large.convert("RGB"), (0, 0))
    sheet.paste(place.resize(large.size, Image.NEAREST).convert("RGB"), (large.width, 0))
    sheet.save(out)


def brief(subject, skill, upgrade=None):
    folder, upgrades, width = load(subject, skill)
    town = folder.parents[1]
    node = next((n for n in json.loads((ROOT / "content" / subject / "dag.json").read_text())["nodes"] if n["id"] == skill), None)
    if node is None:
        raise SystemExit(f"{skill} is not a skill of {subject}")
    plots = json.loads((town / "layout.json").read_text())["plots"]
    place = plots[skill]["neighborhood"]
    beside = [i for i, p in plots.items() if i != skill and p["neighborhood"] == place and (town / "buildings" / foldername(i) / "building.png").exists()]
    what = next(u for u in upgrades if u["id"] == upgrade)["name"] if upgrade else "the building"
    print(f"Draw {what} for the skill \"{node['title']}\" ({skill}), in {place}.\nIts rule: {node['rule']}\n")
    print(f"Read {HERE.relative_to(ROOT) / 'LOOK.md'}, {(town / 'NEIGHBORHOODS.md').relative_to(ROOT)} (the paragraph on {place}) and kit.py.")
    print(f"Its plot is {width} units wide for the building and all its upgrades; the building alone is about {width - 3}.")
    print("Standing in this neighborhood already, to be unlike: " + (", ".join(str((town / "buildings" / foldername(i)).relative_to(ROOT)) for i in beside) or "nothing yet"))
    if upgrades:
        print("The building's upgrades: " + "; ".join(f"{u['name']} ({u['id']}{', drawn' if (folder / (u['id'] + '.png')).exists() else ''})" for u in upgrades))
    if not upgrade:
        print(subprocess.run([sys.executable, ROOT / "game/tools/life.py", subject, "near", skill], capture_output=True, text=True, check=True).stdout.strip())
    print(f"Write {(folder / ((upgrade or 'building') + '.py')).relative_to(ROOT)}, then run draw.py {subject} {skill} preview <out.png> and look at it.")


def main(args):
    if len(args) < 2:
        raise SystemExit(__doc__)
    subject, skill, *rest = args
    if skill == "scenery":
        content = ROOT / "game/content"
        return scenery(content / subject if subject == "town-defaults" else content / subject / "town", rest)
    if rest[:1] == ["brief"]:
        return brief(subject, skill, *rest[1:])
    folder, upgrades, width = load(subject, skill)
    if rest[:1] == ["finished"]:
        return finished(rest[1], rest[2], subject, skill)
    if rest[:1] == ["preview"]:
        return preview(rest[1], pieces(folder, skill, upgrades, width), subject, skill)
    art = pieces(folder, skill, upgrades, width, rest or None)
    for name in rest or art:
        Image.fromarray(art[name]).save(folder / f"{name}.png", optimize=True)
        if name == "building":
            Image.fromarray(art["ground"]).save(folder / "ground.png", optimize=True)
            alive = creatures(folder, subject, skill, [])
            if alive.any():   # as it stands up out of its book, before the game brings its creatures to life
                both = Image.fromarray(art[name])
                both.alpha_composite(Image.fromarray(alive))
                both.save(folder / "arriving.png", optimize=True)
    subprocess.run([sys.executable, HERE / "upkeep.py", subject, skill], check=True)     # worked out from the pictures just drawn
    print(f"{folder.relative_to(ROOT)}: drew {', '.join(rest or art)}")


if __name__ == "__main__":
    main(sys.argv[1:])
