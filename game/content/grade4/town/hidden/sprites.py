"""What the hidden things share: painting on a patch of the town's own art, and saving the drawings (hidden.json)."""
import json
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).parent


def rgb(s):
    return np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], "uint8")


AIR = rgb("#ff00ff")  # where the town's picture has nothing, and whatever stands behind it shows


def patch(name, x, y, w, h):
    """The part of scenery/<name>.png a hidden thing plays on, which may reach past the picture's edges, and its middle seen
    from the picture's."""
    im = Image.open(HERE.parent / f"scenery/{name}.png").convert("RGBA")
    a = np.array(im.crop((x, y, x + w, y + h)))
    a[a[..., 3] == 0, :3] = AIR
    return a[..., :3], (x + w / 2 - im.width / 2, y + h / 2 - im.height / 2)


def solid(base):
    """Where the town's picture is, for what goes behind it."""
    return (base != AIR).any(2)


def put(a, colours, rows, x, y, clip=None):
    """Paints rows of letters, each a colour, or a dot for none, with their corner at (x, y), only where `clip` holds."""
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c != "." and 0 <= y + j < a.shape[0] and 0 <= x + i < a.shape[1] and (clip is None or clip[y + j, x + i]):
                a[y + j, x + i] = rgb(colours[c])


def save(name, frame, base, tenths, on, x, y, tap, sound):
    """Writes hidden/<name>.png, its different drawings side by side, only where they differ from the town's own art, and
    its entry in hidden.json: it is part of the scenery `on`, its middle (x, y) from that picture's. `frame(t)` is the patch at t seconds."""
    drawings, play = [], []
    for i in range(tenths):
        a = frame(i / 10 + 1e-6)
        d = np.dstack([a, np.where((a != base).any(2), 255, 0).astype("uint8")])
        d[d[..., 3] == 0] = 0
        k = next((k for k, e in enumerate(drawings) if (e == d).all()), len(drawings))
        if k == len(drawings):
            drawings.append(d)
        play.append(k)
    Image.fromarray(np.concatenate(drawings, 1)).save(HERE / f"{name}.png", optimize=True)
    file = HERE.parent / "hidden.json"
    all = json.loads(file.read_text()) if file.exists() else {}
    all[name] = {"on": on, "x": x, "y": y, "wide": base.shape[1], "tap": dict(zip("xywh", tap)), "play": play, "sound": sound}
    file.write_text("{\n" + ",\n".join(f"  {json.dumps(k)}: {json.dumps(v)}" for k, v in all.items()) + "\n}\n")
    print(name, len(drawings), "drawings")


def look(frame, times, out, zoom=9, wide=4):
    """A sheet of the frames at these seconds, to look at."""
    def seen(a):
        a = a.copy()
        a[~solid(a)] = rgb("#d7ae76")
        return Image.fromarray(a)
    ims = [seen(frame(t)) for t in times]
    w, h = ims[0].width * zoom, ims[0].height * zoom
    o = Image.new("RGB", (w * wide, h * -(-len(ims) // wide)))
    for i, im in enumerate(ims):
        o.paste(im.resize((w, h), 0), (i % wide * w, i // wide * h))
    o.save(out)


def main(name, frame, base, middle, tenths, on, tap, sound, times):
    """Saves it; and with a path given, a sheet of it at those seconds."""
    import sys
    if len(sys.argv) > 1:
        look(frame, times, sys.argv[1])
    save(name, frame, base, tenths, on, *middle, tap, sound)
