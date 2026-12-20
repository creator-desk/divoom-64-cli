"""Mangrove Nursery: a split view of a red mangrove's prop roots in Florida Bay, green crowns above the water line and small fish among the roots below. Below the Surface series.

The picture: the water line is one level row across the panel. Above it stand the crowns and trunks of red mangroves (Rhizophora mangle), hazy green islands and a morning sky that warms toward the horizon. Below it the prop roots arch down through clear green water to pale sand: the near ones dark, with small oysters and soft weed, a second tree's
thinner and paler, the far ones only darker water. Some thirty young fish hang between them, silver, gold and striped, with a gray snapper and a sergeant major nearer to us. A young southern stingray lies on the sand, and a great white heron, the white form of the great blue heron that lives in south Florida, stands at the right on long yellow legs.

Scale: the near roots and the ray about 75 px to the metre, so a root 3.5 cm thick is 2.6 px, the ray 24 cm across is 18 px, the snapper 12 cm long is 9 px and a small fish of 6 cm is 5 px. The heron and the second tree stand a little further off, at about 55 px to the metre: its bare legs are 45 cm, 25 px. The water is about half a metre deep.

The story, one a loop: the fish hang and drift; the ray lifts off and glides to the left, and they draw together behind the roots; it settles in a puff of sand, turns, glides back and settles where it lay, and the fish turn and spread out again. Meanwhile the heron lifts one leg, folds it and sets it down in its own print. It catches nothing. Leaves stir above,
and bent light plays over the sand and the roots.

The motion: each group of fish moves on its own frame of every three (`tick`); the ray, the heron's leg and the light share the beat of 32 poses. Every fish has a home that a search found for it, where it touches no other at any move.

The face: the water line is four rows lower, so that the clock and date lie in plain sky between the crowns and the roots and fish keep the 35 rows below them. Nothing at columns 10 to 54 above row 28 changes.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mangrove-nursery'
FRAMES, SPEED = 48, 200
META = {"title": "Mangrove Nursery", "category": "nature",
        "description": "The water line splits the view: green mangroves above, tangled roots below full of tiny fish, a small ray on the sand and a heron's long legs. #mangrove #underwater #pixelart"}
# the series' dark pair, for pale water and pale sky
TEXT = ('#06164A', '#4A0840')

pk.register_ramps({
    # the surface seen from below: clear blue (0-2), bright aqua (3-5), pale (6-8), sun white (9-10)
    'uw_surface': pk.make_ramp(['#2488CC', '#4CB6EC', '#8CDCFA', '#CCF4FC', '#FFFFF0']),
    # pale sand under water: blue violet shade (0-2), blue grey (3-4), soft sand (5-7), sunlit and bent light on it (8-10)
    'uw_sand': pk.make_ramp(['#284880', '#5484A8', '#94B4B8', '#D2D2B4', '#F4EACA', '#FFFBE8']),
    # reef and wreck rock: indigo (0-2), blue mauve (3-5), warm grey (6-8), sunlit (9-10)
    'uw_rock': pk.make_ramp(['#10184A', '#2E3E72', '#5C6A90', '#94989E', '#CCC4AE', '#F8EED0']),
    # rusted iron under water: ink (0-1), rust plum (2-3), rust (4-6), orange (7-8), pale (9-10)
    'uw_rust': pk.make_ramp(['#101838', '#3C2C4C', '#7A4448', '#B46C4C', '#E0A46C', '#FAE0B0']),
    # seagrass: deep blue green (0-2), green (3-5), leaf green (6-7), sunlit (8-10)
    'uw_seagrass': pk.make_ramp(['#0A3858', '#12645E', '#2C9458', '#74C05C', '#C0E284', '#F4FCCC']),
    # roots, bark and brown weed: ink plum (0-1), brown (2-5), tan (6-8), pale (9-10)
    'uw_root': pk.make_ramp(['#1C1C40', '#44344A', '#785450', '#AE8260', '#DCB884', '#FAE8BE']),
    # silver fish: deep blue back (0-2), steel (3-5), silver (6-8), glint (9-10)
    'uw_silver': pk.make_ramp(['#0E2A66', '#2C5C96', '#6C9CC4', '#B0CEDC', '#E8F2F0', '#FFFFFA']),
    # yellow and gold fish: teal shade (0-1), bronze (2-3), gold (4-7), pale (8-10)
    'uw_gold_fish': pk.make_ramp(['#24486C', '#8A6048', '#DCA430', '#FFD040', '#FFEC90', '#FFFDDC']),
    # white and cream feathers, bellies and shells, in blue light: blue (0-2), pale blue (3-5), cream (6-8), white (9-10)
    'uw_white': pk.make_ramp(['#3C6CB4', '#7CA8D8', '#B8D4EC', '#E8ECE8', '#FFF8E6', '#FFFFFC']),
    # black of penguins, gannets' wing ends, dark eyes: black (0-2), blue black (3-5), slate sheen (6-8)
    'uw_black': pk.make_ramp(['#040614', '#0C1430', '#1C2A50', '#3C5078', '#7C90AC', '#CCD8E0']),
    # ---- this picture's own
    # clear shallow water in a mangrove creek: deep green blue (0-2), jade (3-5), amber green (6-7), sunlit (8-10)
    'uw_mangrove_water': pk.make_ramp(['#123E58', '#1C6470', '#2F8C84', '#68B290', '#B4D2A0', '#F2F2CC']),
    # the sky behind the crowns: morning blue (0-2), rose cream (4-6), peach gold (7-10)
    'uw_mangrove_sky': pk.make_ramp(['#5896C8', '#88B4D6', '#C4C2D0', '#F0C8AE', '#FAC08C', '#FFE0AC']),
    # the mangroves' leaves: blue green shade (0-2), glossy green (3-6), leaf in the sun (7-8), shine (9-10)
    'uw_mangrove_leaf': pk.make_ramp(['#123A40', '#1C5A40', '#2F8440', '#62AC40', '#A8D050', '#EAF29C']),
    # the far mangroves, in haze: blue green (0-4), soft green (5-8)
    'uw_mangrove_far_leaf': pk.make_ramp(['#2C6468', '#4A8474', '#78A67C', '#A8C486', '#D8DEA0']),
    # pale sand under green water: jade shade (0-3), straw (5-7), sunlit (8-10)
    'uw_mangrove_sand': pk.make_ramp(['#2C6C74', '#5C9488', '#98B492', '#CCCC9C', '#ECE2B4', '#FFF8D8']),
    # a southern stingray: plum brown shade (0-2), sandy brown (3-6), tan (7-10)
    'uw_mangrove_ray': pk.make_ramp(['#3A3444', '#70584A', '#A8845A', '#D2AC72', '#F2DCA8']),
    # a great white heron's legs: olive shade (0-2), straw yellow (4-6), lit (7-10)
    'uw_mangrove_leg': pk.make_ramp(['#5A5A48', '#9C8840', '#DCB848', '#F6DC74', '#FFF2B0']),
})
FINE = ('uw_mangrove_water', 'uw_mangrove_sky')   # ramps laid in quarter steps; the others in half steps

def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS            # one turn a loop, a pose at a time
TICKS = FRAMES // 3                   # 16 moves a loop for what must share the 5% flash limit: each group moves on its own frame of every three


def tick(k, slot):
    """The moves made by the frame k by a group that moves on the frame `slot` (0, 1 or 2) of every three: -1 to 15, where -1 is the last move of the loop before."""
    return (k - slot) // 3


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps (per=2: half steps, 4: quarter steps), so that shapes stay crisp."""
    return np.round(step * per) / per

YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, bent light) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, y0, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its first row on row y0; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def surface(T, depth=3, p=0, seed=9, ramp='uw_surface', strong=1.0):
    """The surface seen from below along the panel's top: `depth` rows of bright water broken by long level lenses of blue, smaller toward its lower edge, which is ragged. Each lens swells and fades once a loop in its own time."""
    edge = depth - 1 + 1.9 * vn(XX, 0 * XX, 5.0, seed)
    lens = vn(XX / (2.6 - 0.35 * YY).clip(1.2), YY * 1.35, 2.0, seed + 1)
    own = 2 * math.pi * vn(XX, YY * 3, 9.0, seed + 2)
    s = 7.6 - 1.1 * YY + 3.4 * (lens - 0.42) + 0.55 * np.sin(TURN * p + own)
    T.put(YY <= edge, ramp, whole(s * strong, 2))


def bent_light(p, top, seed=3, strong=2.2):
    """The steps that bent light adds to a sandy bottom below the row `top`: wide, nearly level meshes, small far off and large near us, that slide one mesh sideways a loop. Add it to uw_sand, uw_rock or a back in the shallows with Tones.lay(lift=...)."""
    deep = np.clip(YY - top, 0, None) + 1.5
    u, v = (XX - 31.5) / deep ** 0.55 * 0.62, 5.0 * np.log(deep)
    ph = TURN * p
    a = np.sin(u + 0.9 * np.sin(v * 1.3 + ph) + 0.6 * np.sin(0.53 * u - v))
    b = np.sin(0.83 * u - 1.1 * np.sin(v * 1.1 - ph + 1.7) + 1.3 * v + seed)
    line = np.exp(-((a + b) / 0.42) ** 2)
    return np.where(YY >= top, strong * line, 0.0)

# ---- the picture. Columns and rows are the panel's; the water line lies at the top of row P['line'].
WATER, SKY, LEAF, LEG = 'uw_mangrove_water', 'uw_mangrove_sky', 'uw_mangrove_leaf', 'uw_mangrove_leg'
ROOT, SAND, SILVER, GOLD, WHITE = 'uw_root', 'uw_sand', 'uw_silver', 'uw_gold_fish', 'uw_white'
FINER = 5                             # samples a pixel, each way, where a shape is laid by how much of a pixel it covers
SUB = (np.arange(N * FINER) + 0.5) / FINER
SX, SY = np.meshgrid(SUB, SUB)


def cover(on):
    """The share of each panel pixel that a mask of samples covers."""
    return on.reshape(N, FINER, N, FINER).mean(axis=(1, 3))


def curve(points, per=14):
    """A smooth line through hand-laid points of (column, row, width)."""
    q = np.array([points[0], *points, points[-1]], float)
    out = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for f in np.linspace(0, 1, per, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3))
    return np.array(out + [q[-1]])


_STROKES = {}


def stroke(points):
    """A root, a trunk or a limb along a hand-laid line: (its pixels, how far each lies from its sunny left edge to its shaded right one, -1 to 1, the row along it)."""
    key = tuple(points)
    if key not in _STROKES:
        line = curve(points)
        best, side = np.full(SX.shape, 9.0), np.zeros(SX.shape)
        for (x, y, w), (x2, y2, _) in zip(line, np.vstack([line[1:], 2 * line[-1:] - line[-2:-1]])):
            d = np.hypot(SX - x, SY - y) / (w / 2)
            near = d < best
            best[near] = d[near]
            t = math.hypot(x2 - x, y2 - y) or 1
            nx, ny = (y2 - y) / t, -(x2 - x) / t      # across the line
            if nx * -0.8 + ny * -0.6 > 0:
                nx, ny = -nx, -ny                     # always pointing away from the sun
            side[near] = (((SX - x) * nx + (SY - y) * ny) / (w / 2))[near]
        on = best <= 1
        c = cover(on)
        s = (np.where(on, side, 0).reshape(N, FINER, N, FINER).sum(axis=(1, 3))) / np.maximum(c * FINER ** 2, 1)
        _STROKES[key] = c, s
    return _STROKES[key]


def root(T, points, tone, light=1.4, ramp=ROOT, cut=0.42):
    """Lay a stroke: its sunny side lighter and its far side darker than `tone`."""
    c, s = stroke(points)
    on = c >= cut
    T.put(on, ramp, whole(tone - light * s, 2))
    return on


def leaf(T, x, y, angle, long, tone, wide=0.30, ramp=LEAF):
    """One mangrove leaf: a pointed oval from its stalk at (x, y) toward `angle` degrees (0 right, positive up), its upper half in the sun."""
    a = math.radians(angle)
    u = (SX - x) * math.cos(a) - (SY - y) * math.sin(a)
    v = (SX - x) * math.sin(a) + (SY - y) * math.cos(a)          # positive: the lower side
    if math.cos(a) < 0:
        v = -v
    half = long * wide * np.sqrt(np.clip(np.sin(np.pi * np.clip(u / long, 0, 1)), 0, 1))
    on = (np.abs(v) <= half) & (u > 0) & (u < long)
    c = cover(on)
    low = cover(on & (v > 0.12 * long * wide))
    T.put(c >= 0.46, ramp, tone)
    T.put((c >= 0.46) & (low > 0.5 * c), ramp, max(0.5, tone - 1.5))


def crown(T, clumps, tone, seed, ramp=LEAF, long=4.0, lit=2.6):
    """A mangrove's crown: hand-placed rounds (column, row, half width, half height) filled with leaves that fan upward and out, over their own dark shade; each round is lit from the upper left."""
    for n, (cx, cy, a, b) in enumerate(clumps):
        d = np.hypot((XX + 0.5 - cx) / a, (YY + 0.5 - cy) / b)
        T.put(d + 0.30 * (vn(XX, YY, 1.7, seed + n) - 0.5) <= 0.95, ramp, whole(tone - 2.2, 2))
        many = int(3.4 * a * b / long ** 1.6) + 4
        spots = [(math.sqrt(_hash(i, 1.0, seed + n)), 2 * math.pi * _hash(i, 2.0, seed + n), i) for i in range(many)]
        for r, t, i in sorted(spots, key=lambda q: -math.sin(q[1]) * q[0]):
            u, v = r * math.cos(t), r * math.sin(t)
            angle = 90 - 75 * u + 70 * (_hash(i, 3.0, seed + n) - 0.5) if v < 0.45 else (-20 if u > 0 else 200) + 40 * (_hash(i, 3.0, seed + n) - 0.5)
            turn = -0.5 * u - 0.85 * v
            leaf(T, cx + a * 0.86 * u, cy + b * 0.86 * v, angle, long * (0.8 + 0.4 * _hash(i, 4.0, seed + n)), float(whole(np.clip(tone + lit * turn + 0.8 * (_hash(i, 5.0, seed + n) - 0.5), 1, 9), 2)), ramp=ramp)


# Every root is a hand-laid line of (column, height, width): a height below 0 is rows above the water line, 0 to 1 the way down from the line to the panel's foot. The first of each starts inside its trunk, the last stands in the sand.
# near: about 75 px to the metre; mid: about 50; far: about 25.
PLAN = {
    True: dict(
        line=24,
        trunks=[([(9, -26, 5.0), (9.6, -16, 5.0), (9, -6, 4.4)], 3.4)],
        near=[
            [(9, -9, 3.0), (4, -5, 2.7), (1.2, 0.05, 2.6), (1.4, 0.50, 2.4), (0.4, 0.95, 2.4)],
            [(9, -7, 3.2), (8, 0.10, 2.7), (9.6, 0.45, 2.6), (8.2, 0.94, 2.5)],
            [(9, -10, 3.2), (14, -6.5, 2.9), (17.6, 0.04, 2.7), (18.8, 0.40, 2.5), (17.4, 0.84, 2.5)],
            [(9, -14, 3.4), (17, -10.5, 3.0), (24, -4.5, 2.8), (28.4, 0.10, 2.7), (30.4, 0.45, 2.5), (28.6, 0.88, 2.5)],
            [(24.6, -4, 2.4), (31.4, 0.08, 2.3), (36, 0.40, 2.2), (38, 0.78, 2.1)],
            [(18, 0.12, 2.0), (21, 0.34, 2.0), (23.4, 0.60, 1.9), (23.6, 0.80, 1.8)],
        ],
        crust=[(0, 0.10), (1, 0.06), (1, 0.24), (2, 0.08), (2, 0.30), (3, 0.06), (3, 0.24), (4, 0.12), (4, 0.30)],
        weed=[(1, 0.50), (2, 0.50), (3, 0.60), (4, 0.56)],
        mid_trunks=[[(43, -26, 3.2), (43.4, -14, 3.0), (43, -6, 2.6)], [(23, -26, 2.6), (22.6, -16, 2.6), (23, -5, 2.2)]],
        mid=[
            [(43, -9, 2.0), (38.6, -5, 1.8), (35.6, 0.06, 1.7), (34.6, 0.40, 1.6), (33.2, 0.74, 1.5)],
            [(43, -6, 1.9), (43.4, 0.10, 1.7), (42.2, 0.40, 1.6), (42.8, 0.75, 1.5)],
            [(43, -6.5, 1.9), (46.8, -2.8, 1.8), (49.2, 0.08, 1.7), (49, 0.40, 1.6), (48, 0.73, 1.5)],
            [(49, 0.0, 1.6), (51.8, 0.36, 1.5), (52.6, 0.71, 1.4)],
            [(23, -8, 1.8), (16.6, -4.5, 1.7), (13.8, 0.10, 1.6), (13.4, 0.40, 1.5), (14.2, 0.72, 1.5)],
            [(23, -5, 1.7), (24.2, 0.06, 1.6), (24.8, 0.36, 1.5), (25.6, 0.73, 1.5)],
        ],
        far=[(3, 5), (6, 5), (12, 11), (16, 15), (21, 21), (27, 26), (32, 33), (40, 39), (46, 46), (55, 56), (57, 57), (60, 61)],
        sky=[(0, 1.0), (6, 2.5), (14, 5.0), (24, 7.5)],
        far_crowns=[(2, 19, 8, 5), (14, 20.5, 8, 4), (26, 21, 9, 4), (37, 20, 7, 5), (48, 21, 8, 4), (58, 20, 8, 5)],
        crowns=[(41, 2, 9, 5), (46, 0, 7, 3.6), (27, 1, 7, 4.6), (34, 1, 6, 3.4)],
        near_crowns=[(1, 2, 7, 6), (13, 0, 8, 5)],
        low_crowns=[], heron=(45, 1),
    ),
}
PLAN[False] = dict(
    PLAN[True], line=28,
    trunks=[([(6, -30, 4.8), (6.6, -18, 4.8), (6, -7, 4.2)], 3.4)],
    near=[
        [(6, -9, 3.0), (2, -5, 2.7), (-0.6, 0.05, 2.6), (-0.4, 0.50, 2.4), (-1, 0.95, 2.4)],
        [(6, -7, 3.2), (5.4, 0.10, 2.7), (7, 0.45, 2.6), (5.8, 0.94, 2.5)],
        [(6, -12, 3.2), (10.8, -8.5, 2.9), (14.2, -1, 2.7), (16.4, 0.12, 2.6), (17.6, 0.40, 2.5), (16.2, 0.84, 2.5)],
        [(6, -8.5, 3.2), (11, -4.6, 3.0), (16.4, -1.3, 2.8), (23.4, -0.4, 2.6), (28.0, 0.12, 2.6), (30.4, 0.45, 2.5), (28.6, 0.88, 2.5)],
        [(24.6, 0.0, 2.3), (32.4, 0.10, 2.3), (36.4, 0.40, 2.2), (38, 0.78, 2.1)],
        [(17, 0.14, 2.0), (20.4, 0.34, 2.0), (22.6, 0.60, 1.9), (22.8, 0.80, 1.8)],
    ],
    mid_trunks=[], mid=[
        [(40, -1.8, 1.9), (36.4, 0.06, 1.7), (34.8, 0.40, 1.6), (33.2, 0.74, 1.5)],
        [(42, -1.8, 1.9), (43.2, 0.10, 1.7), (42.2, 0.40, 1.6), (42.8, 0.75, 1.5)],
        [(45, -1.8, 2.0), (49.0, 0.06, 1.7), (49, 0.40, 1.6), (48, 0.73, 1.5)],
        [(49, 0.04, 1.6), (51.8, 0.36, 1.5), (52.6, 0.71, 1.4)],
        [(15, -1.5, 1.8), (12.4, 0.10, 1.6), (12, 0.40, 1.5), (12.8, 0.72, 1.5)],
        [(22, -1.8, 1.7), (23.8, 0.06, 1.6), (24.8, 0.36, 1.5), (25.6, 0.73, 1.5)],
    ],
    sky=[(0, 0.75), (10, 2.0), (20, 4.0), (28, 7.5)],
    far_crowns=[(3, 25, 8, 4), (14, 28, 8, 2.3), (27, 28.6, 9, 2.4), (38, 28.4, 8, 2.4), (50, 27, 9, 3), (60, 25, 7, 5)],
    low_crowns=[(35, 28.4, 6, 2.2), (43, 27.6, 6, 2.6), (50, 27.8, 5, 3)],
    crowns=[(56, 0, 7, 4)], near_crowns=[(1, 2, 8, 6), (9, 0, 7, 4)], heron=(45, 5),
)


def high(P, v):
    """The row of a height: rows above the line when it is below 0, a share of the water's depth otherwise."""
    return P['line'] + (v if v < 0 else v * (N - 1 - P['line']))


def placed(P, points):
    return tuple((x, high(P, v), w) for x, v, w in points)


def far_crown(T, clumps, tone, seed, line):
    """Mangroves in the haze: overlapping rounds with soft lumpy tops, pale toward the sun, in three or four flat tones."""
    for n, (cx, cy, a, b) in enumerate(clumps):
        u, v = (XX + 0.5 - cx) / a, (YY + 0.5 - cy) / b
        rag = 0.22 * (vn(XX, 0 * XX, 3.2, seed + n) - 0.5)
        lump = vn(XX, YY * 1.5, 2.8, seed + 9 + n) - 0.5
        T.put((np.hypot(u, v) + rag <= 1) & (YY < line), FAR_LEAF, np.round(np.clip(tone - 1.3 * v - 0.6 * u + 2.6 * lump, 0.5, 7)))


def lay_above(T, P):
    """The sky, the far mangroves and the crowns over the water."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    T.put(YY < P['line'], SKY, whole(s, 4))
    T.put((YY < P['line']) & (YY >= P['line'] - 2), FAR_LEAF, 3)
    far_crown(T, P['far_crowns'], 4.2, 40, P['line'])


def lay_water(T, P):
    """Clear water, pale under the surface and deep green among the far roots, and the sand that comes up to us out of the haze."""
    top, deep = P['line'], N - 1 - P['line']
    v = (YY - top) / deep
    s = np.interp(v, [0, 0.10, 0.30, 0.50, 0.66], [6.0, 5.0, 4.0, 3.5, 4.25]) + 0.8 * (vn(XX, YY * 2, 12.0, 4) - 0.5)
    T.put(YY >= top, WATER, whole(s, 4))
    edge = high(P, 0.62) + 1.6 * vn(XX, 0 * XX, 9.0, 8)
    sand = np.interp(YY - edge, [0, 3, 8, 20], [3.6, 4.2, 5.0, 5.6]) + 0.9 * (vn(XX, YY * 2.4, 8.0, 12) - 0.5)
    T.put(YY >= edge, FLOOR, whole(sand, 2))


def lay_crust(T, P):
    """Small oysters and soft weed on the near roots."""
    for r, v in P['crust']:
        line = curve(placed(P, P['near'][r]))
        y = high(P, v)
        x, _, w = line[np.argmin(np.abs(line[:, 1] - y))]
        side = 1 if (r + int(v * 50)) % 2 else -1
        x = x + side * (w / 2 - 0.4)
        for dx, dy, t in ((0, 0, 8.5), (side, 0, 7.0), (0, 1, 6.5), (side, 1, 4.0), (0, -1, 7.0)):
            T.dot(math.floor(x) + dx, round(y) + dy, 'uw_rock', t)
    for r, v in P['weed']:
        line = curve(placed(P, P['near'][r]))
        y = high(P, v)
        x, _, w = line[np.argmin(np.abs(line[:, 1] - y))]
        side = -1 if (r + int(v * 50)) % 2 else 1
        x = math.floor(x + side * (w / 2))
        for dx, dy, t in ((0, 0, 5.0), (side, 1, 6.0), (0, 1, 4.0), (side, 2, 4.5), (2 * side, 2, 5.5), (0, 2, 3.0), (side, 3, 3.5)):
            T.dot(x + dx, round(y) + dy, 'uw_seagrass', t)


def feet(T, P, roots, dark):
    """A soft shadow on the sand at each root's foot, falling to the right."""
    for pts in roots:
        x, v, w = pts[-1]
        y = high(P, v)
        d = np.hypot((XX + 0.5 - x - w) / (w * 1.7), (YY + 0.5 - y) / (w * 0.45))
        on = (d <= 1) & (T.name == T.index(FLOOR))
        T.step[on] -= dark


FAR_LEAF = 'uw_mangrove_far_leaf'
FLOOR = 'uw_mangrove_sand'
RAY = 'uw_mangrove_ray'

HERON = ['.........www......',
         '........wwwww.....',
         '.......ywkwwww....',
         '.....yyYY.wwwww...',
         '....yY.....sww....',
         '...y........sww...',
         '............sww...',
         '...........sww....',
         '..........sww.....',
         '..........ww......',
         '..........ww...www',
         '..........wwwwwwww',
         '..........wwwwwwwv',
         '...........wwwwwvv',
         '...........swwwvvv',
         '............ssvvss',
         '.............ssss.']
FEATHERS = dict(w=(WHITE, 8.0), v=(WHITE, 5.6), s=(WHITE, 3.8), y=('uw_gold_fish', 5.0), Y=('uw_gold_fish', 3.0), k=('uw_black', 2.0))


# the near leg: down, half lifted, folded. (joint, foot) as columns from the sprite's corner and rows from the hip
LEG_POSES = (None, ((11.6, 10.0), (12.2, 20.0)), ((9.4, 8.0), (10.2, 17.0)))
STEPS = ((12, 1), (14, 2), (22, 1), (24, 0))          # the pose the near leg takes at each time


def line_of(a, b):
    """One column to each row from a to b, so that a thin leg has no gaps or doubled steps."""
    rows = range(round(a[1]), round(b[1]) + 1)
    return [(math.floor(a[0] + (b[0] - a[0]) * (y - a[1]) / max(1, b[1] - a[1]) + 0.5), y) for y in rows]


def lay_heron(T, P, p=0):
    """A great white heron at the panel's right edge: body, neck and bill above the line, two long straight yellow legs with a thick joint below it, and spread toes on the sand. Once a loop the near leg lifts, folds and comes down in its own print."""
    x, y = P['heron']
    hip = y + 16
    pose = ([0] + [q for s, q in STEPS if p >= s])[-1]
    far = ((x + 16, high(P, 0.22)), (x + 16, high(P, 0.75)))
    near = ((x + 14, high(P, 0.30)), (x + 13, high(P, 0.82)))
    if pose:
        near = tuple((x + a, hip + b) for a, b in LEG_POSES[pose])
    for start, (joint, foot), tone, near_one in (((x + 16, hip), far, 3.2, False), ((x + 13, hip), near, 6.4, True)):
        for cx, cy in line_of(start, joint) + line_of(joint, foot):
            T.dot(cx, cy, LEG, tone)
        jx, jy = math.floor(joint[0] + 0.5), round(joint[1])
        for dx, dy, t in ((0, -1, 0.8), (0, 0, 0.8), (0, 1, 0), (1, -1, -2.4), (1, 0, -2.4)):
            T.dot(jx + dx, jy + dy, LEG, tone + t)
        fx, fy = math.floor(foot[0] + 0.5), round(foot[1])
        toes = ((-1, 1, 0), (-2, 1, 0), (-3, 2, -0.6), (0, 1, 0), (0, 2, 0), (-1, 3, -0.6), (1, 1, -2), (2, 1, -2.4), (3, 2, -2.4)) if near_one and not pose else ((-1, 1, 0), (0, 1, 0), (-1, 2, -0.5), (0, 2, -1.5), (-1, 3, -1)) if near_one else ((-1, 1, 0), (-2, 2, 0), (0, 1, 0), (1, 1, -0.5), (2, 2, -0.5))
        for dx, dy, t in toes:
            T.dot(fx + dx, fy + dy, LEG, tone + t)
    T.sprite(HERON, x, y, FEATHERS)


# ---- the ray

def ray(T, x, y, heading, up=0.0, wave=0.0, size=1.0):
    """A young southern stingray seen from above and one side: a rounded diamond about 18 px from wing tip to wing tip with a rippling edge, a raised middle, two raised eyes, and a long thin tail. (x, y): where its middle lies on the sand; heading in degrees (0 right, 90 away from us); up: rows it swims above the sand; wave: how
    far the ripple has run back along its edge, in turns."""
    a = math.radians(heading)
    u = np.linspace(-1.1, 1.1, 89)
    U, V = np.meshgrid(u, u)                      # u toward the nose, v toward its left side
    R = (np.abs(U) ** 1.25 + np.abs(V) ** 1.25) ** (1 / 1.25)
    inside = R <= 1
    U, V, R = U[inside], V[inside], R[inside]
    edge = np.clip((np.abs(V) - 0.3) / 0.7, 0, 1) ** 1.2
    lift = up + 0.7 * np.exp(-(np.hypot(U, 1.6 * V) / 0.6) ** 2) + min(1.0, up) * (1.1 * math.sin(2 * math.pi * wave) * edge ** 2 + 0.4 * np.sin(2 * math.pi * (0.6 * U + wave)) * edge)
    along, side = U * 6.6 * size, V * 9.6 * size
    px = x + along * math.cos(a) - side * math.sin(a)
    py = y - (along * math.sin(a) + side * math.cos(a)) * TILT
    floor = T.name == T.index(FLOOR)
    shade = np.zeros((N, N))
    ok = (px >= 0) & (px < N - 1.5) & (py + 1.6 < N) & (py > 0)
    np.add.at(shade, ((py[ok] + 1.6).astype(int), (px[ok] + 0.8 + 0.8 * up).astype(int)), 1)
    T.step[(shade >= 9) & floor] -= 1.5
    line = [(x + math.cos(a) * q * size, y - math.sin(a) * q * TILT * size - up * 0.8 - 0.2, q) for q in np.arange(-5.0, -15.5, -0.25)]
    for tx, ty, _ in line:
        tx, ty = math.floor(tx + 0.6 * up), math.floor(ty + 1.4 + up)
        if 0 <= tx < N and 0 <= ty < N and floor[ty, tx]:
            T.step[ty, tx] = min(T.step[ty, tx], 4.0)
    for tx, ty, q in line:
        T.dot(math.floor(tx), math.floor(ty), RAY, 4.0)
        if q > -7.0:
            T.dot(math.floor(tx), math.floor(ty) + 1, RAY, 2.8)
    sy = py - lift
    ok = (px >= 0) & (px < N - 0.01) & (sy >= 0) & (sy < N - 0.01)
    iy, ix = sy[ok].astype(int), px[ok].astype(int)
    many, tone = np.zeros((N, N)), np.zeros((N, N))
    np.add.at(many, (iy, ix), 1)
    toward = -U * math.sin(a) - V * math.cos(a)          # toward us
    right = U * math.cos(a) - V * math.sin(a)
    ridge = np.exp(-(V / 0.20) ** 2) * (U > -0.8)
    slope = 5.4 + 1.2 * ridge + 0.9 * (lift - up) - 0.6 * right - 1.2 * ((toward > 0.12) & (np.abs(V) > 0.2)) + 1.5 * ((R > 0.80) & (toward < 0))
    np.add.at(tone, (iy, ix), slope[ok])
    on = many >= 0.40 * many.max()
    for _ in range(2):          # no holes where the edge folds
        gap = ~on & ((np.roll(on, 1, 0) & np.roll(on, -1, 0)) | (np.roll(on, 1, 1) & np.roll(on, -1, 1)))
        tone[gap], many[gap], on = 5.0, 1, on | gap
    T.put(on, RAY, whole(np.where(on, tone / np.maximum(many, 1), 0), 2))

    def at(su, sv, h):
        return (math.floor(x + su * 6.6 * math.cos(a) * size - sv * 9.6 * math.sin(a) * size), math.floor(y - (su * 6.6 * math.sin(a) + sv * 9.6 * math.cos(a)) * TILT * size - up - h))
    for su, sv in ((0.42, 0.15), (0.42, -0.15)):          # its eyes, raised on its back
        T.dot(*at(su, sv, 0.9), RAY, 2.0)


TILT = 0.60                                       # how much of its length a thing lying on the sand keeps when it points away from us
# pose: column, row below the sand's edge row 55, heading, rows above the sand
GLIDE = ((0, 43, 57, 118, 0), (4, 43, 57, 118, 0), (5, 42.6, 56.8, 120, 1.0), (6, 41.2, 56.6, 126, 1.8), (12, 25, 55.6, 128, 1.8), (13, 23, 55.6, 122, 1.0), (14, 22, 55.6, 118, 0), (17, 22, 55.6, 118, 0), (18, 21.6, 55.6, 140, 1.2), (19, 21, 56.2, 195, 1.8),
         (20, 21.6, 56.8, 255, 1.8), (21, 23.6, 57.2, 295, 1.8), (22, 26.6, 57.4, 310, 1.8), (26, 39, 57.8, 316, 1.8), (27, 42, 57.8, 350, 1.8), (28, 43.6, 57.4, 415, 1.8), (29, 43.4, 57.2, 460, 1.0), (30, 43, 57, 478, 0), (32, 43, 57, 478, 0))
PUFFS = ((14, 22, 56), (30, 43, 57.6))


def lay_ray(T, p):
    """The ray where it is at the pose p, with a low puff of sand at its edges each time it settles."""
    at = [float(np.interp(p, [q[0] for q in GLIDE], [q[i] for q in GLIDE])) for i in range(1, 5)]
    for first, x, y in PUFFS:
        old = (p - first) % BEATS
        if old < 6:
            for i, (dx, dy, r) in enumerate(((-9, 0, 1.6), (9, 0.4, 1.5), (-6, 2.4, 1.7), (6.5, -2.4, 1.4), (1.5, 3.0, 1.5))):
                grow = 1 + 0.22 * old
                d = np.hypot((XX + 0.5 - x - dx * (1 + 0.05 * old)) / (r * grow * 1.35), (YY + 0.5 - y - dy + 0.35 * old) / (r * grow * 0.8))
                soft = np.clip(1.3 - d, 0, 1) * (1 - old / 6)
                on = (soft > 0.15) & (T.name == T.index(FLOOR))
                T.step[on] += 2.6 * soft[on]
    ray(T, at[0], at[1], at[2], at[3], wave=-p / 8)


# ---- the fish. Facing right; t tail, k back, s side, e eye, d a dark bar, g gold, a and b a snapper's back and flank
FISH = dict(
    silver=['t.kk.', '.kkes', 't.ss.'], gold=['.kkk.', 'tsses'], slim=['.kkk.', 'tsses'], tiny=['tks'],
    striped=['.gdgd', 'tgdge', '.sds.'],
    sergeant=['...dg..', 't.gdgdg', '.tgdgde', 't.sdsds', '...ds..'],
    snapper=['...aaa...', 't.aaaaad.', 'ttaaaadea', 't.bbbbbb.', '...bbb...'])
SKINS = dict(
    silver=dict(t=(SILVER, 5.6), k=(SILVER, 4.6), s=(SILVER, 7.4), e=(SILVER, 1.4)),
    gold=dict(t=(GOLD, 5.0), k=(GOLD, 4.0), s=(GOLD, 6.6), e=(GOLD, 1.0)),
    slim=dict(t=(SILVER, 5.6), k=(SILVER, 4.6), s=(SILVER, 7.4), e=(SILVER, 1.4)),
    tiny=dict(t=(WATER, 6.0), k=(WATER, 6.75), s=(WATER, 7.75)),
    striped=dict(t=(GOLD, 5), g=(GOLD, 6.4), d=(SILVER, 0.6), s=(WHITE, 6), e=(SILVER, 0.2), k=(GOLD, 5), ),
    sergeant=dict(t=(GOLD, 4.6), g=(GOLD, 6.0), d=(SILVER, 0.6), s=(WHITE, 6.4), e=(SILVER, 0.2)),
    snapper=dict(t=('uw_rust', 5.5), a=('uw_rock', 5.5), b=('uw_rock', 8.0), d=('uw_rock', 3.5), e=('uw_rock', 0.5)))
# turning round, a fish is seen nearly head on
HEAD_ON = dict(striped=['gd', 'ge', 's.'], silver=['kk', 'es', 'ss'], slim=['kk', 'es'], gold=['kk', 'es'], tiny=['ks'])
# Three loose groups: the kinds in turn, how many, the box their homes lie in (columns; heights), the way they face at rest (1 right), how far they go to gather, the frame of three they move on, whether they swim behind the middle roots
GROUPS = (
    dict(kinds=('silver', 'slim', 'gold', 'slim'), many=15, box=(0, 32, 0.12, 0.62), way=-1, go=(-4, 2), slot=0, behind=False, seed=3),
    dict(kinds=('gold', 'striped', 'silver', 'slim'), many=9, box=(30, 52, 0.11, 0.62), way=-1, go=(-7, 1), slot=1, behind=False, seed=35),
    dict(kinds=('tiny',), many=16, box=(1, 54, 0.14, 0.56), way=1, go=(5, 0), slot=2, behind=True, seed=40),
)
BIG = {True: (('snapper', 37, 0.36, 1, 0), ('sergeant', 47, 0.50, 1, 2)), False: (('snapper', 37, 0.36, 1, 0), ('sergeant', 47, 0.50, 1, 2))}
GATHER = (0, 0, 0, .25, .5, .75, 1, 1, 1, 1, 1, .75, .5, .25, 0, 0)          # how close a group has drawn together at each of its 16 moves
TURNS = {10: 'front', 11: 'back', 12: 'back', 13: 'back', 14: 'front'}          # round to swim home, and round again


def fish_at(g, home, t):
    """(Column, row, turn) of a fish of the group g whose home is (column, row) at the group's move t."""
    (x0, x1, _, _), (dx, dy) = g['box'], g['go']
    near = GATHER[t % TICKS]
    mid = (x0 + x1) / 2
    x = home[0] + near * (dx - 0.30 * (home[0] - mid))
    y = home[1] + near * (dy - 0.25 * (home[1] - g['row']))
    bob = 0.7 * math.sin(2 * math.pi * (t / TICKS + home[0] * 0.37)) * (1 - near)
    return math.floor(x + 0.5), math.floor(y + bob + 0.5), TURNS.get(t % TICKS, '')


def cells(kind, x, y, flip):
    rows = FISH[kind]
    return {(x + i, y + j) for j, r in enumerate(rows) for i, c in enumerate(r[::-1] if flip else r) if c != '.'}


_HOMES = {}


def homes(art):
    """Find each fish a home by trying places until none touches another of its layer, or a big fish, at any move, and each is in plain view at frame 0."""
    if art in _HOMES:
        return _HOMES[art]
    P = PLAN[art]
    near, mid = np.zeros((N, N), bool), np.zeros((N, N), bool)
    for pts in P['near']:
        near |= stroke(placed(P, pts))[0] >= 0.42
    for pts in P['mid']:
        mid |= stroke(placed(P, pts))[0] >= 0.42
    big = set()
    for kind, x, v, way, _ in BIG[art]:
        for dx in range(-1, 5):
            for dy in (0,):
                big |= cells(kind, x + dx, round(high(P, v)) + dy, way < 0)
    taken = [set(big) for _ in range(TICKS)]
    out = []
    for g in GROUPS:
        g = dict(g, row=high(P, (g['box'][2] + g['box'][3]) / 2))
        rnd, found, tries = random.Random(g['seed']), [], 0
        busy = [set(big) for _ in range(TICKS)] if g['behind'] else taken
        hide = near | mid if g['behind'] else near
        while len(found) < g['many'] and tries < 12000:
            tries += 1
            kind = g['kinds'][(len(found) + tries // 700) % len(g['kinds'])]
            x0, x1, v0, v1 = g['box']
            home = (rnd.randint(x0, x1), rnd.randint(round(high(P, v0)), round(high(P, v1))))
            if any(abs(home[0] - q[0]) <= 1 and abs(home[1] - q[1]) <= 8 for _, q in found):          # no ladders
                continue
            spots = []
            for t in range(TICKS):
                x, y, turn = fish_at(g, home, t)
                spots.append(cells(kind, x, y, (g['way'] < 0) != (turn == 'back')))
            if any(q[1] < P['line'] + 4 for s in spots for q in s):
                continue
            if any(not (0 <= q[0] < N) for q in spots[0]) or sum(hide[q[1], q[0]] for q in spots[0]) > 1:
                continue
            space = [{(a + i, b + j) for a, b in s for i in (-1, 0, 1) for j in (-1, 0, 1)} for s in spots]
            if any(a & b for a, b in zip(space, busy)):
                continue
            for a, b in zip(spots, busy):
                b |= a
            found.append((kind, home))
        out.append((g, found))
    _HOMES[art] = out
    return out


def lay_fish(T, art, k, behind):
    """The small fish at the frame k: those behind the middle roots, or those before them."""
    for g, found in homes(art):
        if g['behind'] != behind:
            continue
        for kind, home in found:
            x, y, turn = fish_at(g, home, tick(k, g['slot']))
            if turn == 'front':
                T.sprite(HEAD_ON[kind], x + 1, y, SKINS[kind])
            else:
                T.sprite(FISH[kind], x, y, SKINS[kind], flip=(g['way'] < 0) != (turn == 'back'))


NUDGE = (0, 0, 0, 1, 2, 3, 3, 3, 3, 3, 3, 3, 2, 2, 1, 0)          # columns a big fish has drifted ahead at each move


def lay_big(T, art, k):
    """The snapper and the sergeant major, which only drift ahead a little and ease back."""
    P = PLAN[art]
    for kind, x, v, way, slot in BIG[art]:
        T.sprite(FISH[kind], x + way * NUDGE[tick(k, slot) % TICKS], round(high(P, v)), SKINS[kind], flip=way < 0)


# ---- all of it

_STILL = {}


def still(art):
    """The parts that never move: (what lies behind the fish, the far half; the middle roots; the near roots)."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    back, mid, near = Tones(), Tones(), Tones()
    lay_above(back, P)
    lay_water(back, P)
    for a, b in P['far']:
        for y in range(P['line'], int(high(P, 0.64 + 0.03 * (a % 3)))):
            back.dot(a if y < high(P, 0.26 + 0.05 * (b % 4)) else b, y, WATER, 2.75)
    feet(back, P, P['mid'], 1.0)
    feet(back, P, P['near'], 1.5)
    for pts in P['mid_trunks']:
        root(mid, placed(P, pts), 4.8, 1.2)
    for pts in P['mid']:
        root(mid, placed(P, pts), 4.6, 1.0)
    far_crown(mid, P['low_crowns'], 2.6, 70, P['line'])
    crown(mid, P['crowns'], 5.8, 60, long=3.6)
    for pts, tone in P['trunks']:
        root(near, placed(P, pts), tone, 1.9)
    for pts in P['near']:
        root(near, placed(P, pts), 2.8, 1.7)
    lay_crust(near, P)
    crown(near, P['near_crowns'], 6.4, 80)
    _STILL[art] = back, mid, near
    return _STILL[art]


def over(T, top):
    """Lay one painting over another."""
    for i, name in enumerate(top.names):
        T.put((top.name == i) & (top.step >= 0), name, top.step)


def scene(art, k=0):
    """One frame as a picture."""
    P, p = PLAN[art], beat(k)
    back, mid, near = still(art)
    T = Tones()
    over(T, back)
    lay_fish(T, art, k, True)
    over(T, mid)
    lay_heron(T, P, p)
    lay_fish(T, art, k, False)
    over(T, near)
    lay_big(T, art, k)
    lay_ray(T, p)
    U = Tones()
    surface(U, 3, p)
    W = P['line']
    for d in range(1, 4):          # the surface seen from below, under the line
        on = (U.step[d - 1] >= 0) & (T.name[W + d] == T.index(WATER))
        T.step[W + d][on] = whole(5.25 + 0.3 * U.step[d - 1][on], 2)
    wet = T.name[W] == T.index(WATER)
    legs = T.name[W] == T.index(LEG)
    by = (np.roll(legs, 1) | np.roll(legs, -1)) & ~legs          # dimmer beside the legs, or leg and line make a cross
    T.step[W] = np.where(wet, np.where(by, 7, 10), np.where(legs, T.step[W] - 1, np.minimum(T.step[W] + 2, 10)))          # the line: one row, right across, over roots and legs too
    breeze = np.clip(1.6 * np.sin(TURN * p - 2 * math.pi * (XX / 52 + YY / 40)), -1, 1) * 0.8
    if not art:
        breeze = np.where((XX > 8) & (XX < 56), 0, breeze)
    im = np.zeros((N, N, 3))
    light = bent_light(p, high(P, 0.62), strong=1.6) + 0.6 * bent_light(p, W + 4, seed=7, strong=1.6) * (T.name == T.index(ROOT))
    T.lay(im, lift=np.where(T.name == T.index(LEAF), breeze, light), only=(FLOOR, ROOT, LEAF))
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'creek')


if __name__ == '__main__':
    skies = {'warm sky': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky'] if y <= 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)

