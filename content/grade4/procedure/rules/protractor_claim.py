"""Grade 4: protractor_claim's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The angle is given as its two rays, each a segment [[x, y], [x, y]] from
the vertex; the placement is a statement of how the protractor lies on it, as written; the reading is a number of
degrees. Whether something holds is true or false.
"""
import math as _math
import re as _re


def _placed(angle, placement):
    """Whether the statement puts the protractor's center on the vertex and its 0° line along a ray. What it says
    lies along the ray is read with anything it says is *not* there taken out."""
    s = placement.lower().replace("centre", "center")
    centered = "center on" in s
    along = [c.split("along")[0] for c in _re.split(r"[;.]", s) if "along" in c]
    zero = any(_re.search(r"\b0\s*°?\s*line\b|\bzero line\b",
                          _re.sub(r",?\s*not (?:its|the) [^,]*,?", " ", c)) for c in along)
    return centered and zero


def _measure(angle):
    """The angle between the two rays, in whole degrees."""
    (v, p), (v2, q) = angle["rays"]
    if v != v2:
        raise ValueError("the rays don't share a vertex")
    a = _math.atan2(p[1] - v[1], p[0] - v[0]) - _math.atan2(q[1] - v[1], q[0] - v[0])
    d = abs(_math.degrees(a)) % 360
    return round(min(d, 360 - d))


def _claim(placed, reading):
    if placed:
        raise ValueError("with the protractor placed right, the reading must be compared with the angle itself")
    return False


RULES = {
    "protractor_claim": {
        "result": {
            "words": "[whether the protractor is placed right (its center on the vertex and its 0° line along one "
                     "ray), whether the claim is right]: the claim is right only where the protractor is placed "
                     "right and the reading is the angle's measure",
            "run": lambda angle, placement, reading: [_placed(angle, placement),
                                                      _placed(angle, placement) and reading == _measure(angle)],
        },
        "placed": {
            "words": "whether the protractor, placed as stated, has its center on the angle's vertex and its 0° line "
                     "along one of the rays",
            "run": _placed,
        },
        "claim": {
            "words": "whether the reading is the angle's measure, where the protractor is not placed right: it is "
                     "not, so the claim is wrong (false)",
            "run": _claim,
        },
    },
}
