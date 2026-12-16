"""letchworth-gorge: a high railway arch over a waterfall in a deep green gorge. New York series.

The picture. We look up the gorge of the Genesee at Letchworth on a June morning. One slim steel arch leaps from rim to rim, dark plum on the bright sky, its deck a level line, a few upright posts well
apart. Beyond and below it the river drops over a wide fall in three unlike steps, and mist rises under the arch. The river runs toward us between tall walls of level beds: violet-blue shade on the
left, warm tan in the sun on the right, with big round woods in new green on both rims. A hot air balloon in raspberry and gold hangs far above.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: a short freight train, a plain dark engine and four small cars, in the middle of the bridge. It runs on into the
trees; the bridge is empty for a moment, and the balloon's burner glows once; then the next train comes out of the woods and stands where the first one was.

How the loop closes: the train has a lap of 96 px at 3 px a pose; the water slides 2 px a pose in a run of 16 rows; the mist breathes once.

The face. The clock and date stand on plain sky, the deck and the train pass below row 28, and the balloon hangs in the right side column.

Helpers: span (arch, deck and posts), train, wall (level beds that fall toward us, broken from rib to rib), crowns (round woods), falls (steps of falling water), mist, balloon.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'letchworth-gorge'
FRAMES, SPEED = 48, 200
META = {"title": "Letchworth Gorge", "category": "nature",
        "description": "A little freight train crosses the high arch over a thundering waterfall in Letchworth's deep green gorge, while a hot air balloon "
                       "hangs far above. #newyork #letchworth #pixelart"}
TEXT = ('#43102A', '#062C3C')         # the series' day pair: a wine-brown clock, a harbour-teal date

# Ramps, shadow .. full light, 11 steps (0-10): the series' (from brooklyn_bridge_dawn.py), the clear sky of finger_lakes_sail.py, then this design's own.
pk.register_ramps({
    # clear June sky: blue (0-3), pale blue (4-6), cream (8-10)
    'ny_finger_sky': pk.make_ramp(['#6C9CDC', '#84B2E6', '#A4CAEC', '#C8DEE8', '#F0E6D0', '#FFF2CC']),
    # falling white water and foam: deep blue-green (0-1), blue (2-4), pale blue (5-6), white (7-8), sunlit white (9-10)
    'ny_foam': pk.make_ramp(['#2C6088', '#5490B4', '#8CBCD4', '#C0DEE8', '#E8F4F0', '#FFFBEA']),
    # new leaf: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'ny_leaf': pk.make_ramp(['#0E3A4C', '#146450', '#2C9048', '#6CBC44', '#BCDC54', '#F8F2A0']),
    # pink and red: wine (0-2), crimson (3-4), geranium (5-6), pink (7-8), blush (9-10)
    'ny_geranium': pk.make_ramp(['#5C1448', '#A81C50', '#E83860', '#FF7488', '#FFB4B8', '#FFE8E0']),
    # yellow: russet (0-1), orange (2-4), marigold (5-6), yellow (7-8), pale (9-10)
    'ny_marigold': pk.make_ramp(['#8C3428', '#D8641C', '#FA961C', '#FFC42C', '#FFE468', '#FFF8C0']),
    # weathered wood: violet-brown (0-2), brown (3-4), warm plank (5-6), pale plank (7-8), cream (9-10)
    'ny_wood': pk.make_ramp(['#281844', '#4E2E52', '#844E54', '#B87E5E', '#E8B880', '#FFECBE']),
    # the gorge wall in the sun: plum joints (0-2), rose-brown (3-4), tan (5-6), gold (7-8), cream (9-10)
    'ny_letch_sun': pk.make_ramp(['#4C2C50', '#7C4C5C', '#B07A62', '#DCA870', '#F6D092', '#FFF0C0']),
    # the gorge wall in shade: ink violet (0-2), slate violet (3-5), lilac-blue (6-8)
    'ny_letch_shade': pk.make_ramp(['#1C1E4C', '#30346C', '#4A528C', '#6C78AC', '#9CA8CC', '#CCD4E4']),
    # painted steel: dark plum (0-3), rust-plum (4-5), rust (6-7), a lit edge (8-10)
    'ny_letch_steel': pk.make_ramp(['#240E34', '#431A40', '#702C48', '#A44C4C', '#D88060', '#FFC898']),
    # the river: deep teal (0-2), jade (3-5), pale jade (6-7), shine (8-10)
    'ny_letch_river': pk.make_ramp(['#0C3454', '#125A70', '#1F8484', '#58B09C', '#AEDCC4', '#F6FAE6']),
    # the far hills under the arch, blue-green in the haze
    'ny_letch_far': pk.make_ramp(['#2E7488', '#4A9490', '#78B494', '#A8D0A4', '#D4E6BC', '#F6F4D4']),
    # mist: blue (0-2), pale blue (3-5), white (6-8), sunlit cream (9-10)
    'ny_letch_mist': pk.make_ramp(['#6C94BC', '#94B8D2', '#BCD6E2', '#DCEAEA', '#F4F4E6', '#FFF6DA']),
})
FINE = ('ny_finger_sky',)             # laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]



YY, XX = np.mgrid[0:N, 0:N].astype(float)
BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
RUN = 16                              # rows in one run of falling water: 2 px a pose, so it closes the loop


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.25), (8, 1.25), (15, 3.0), (21, 5.5), (27, 7.5), (33, 8.75)],
        deck=19, train=11, crown=22, middle=31, reach=20, drop=14, posts=(-20, -15, -10, 10, 15, 20), balloon=(38, 1),
        far=[([(8, 27), (18, 29.5), (26, 32), (33, 33), (42, 30.5), (54, 26)], 4.6), ([(8, 30), (18, 32), (27, 34.6), (36, 35), (44, 32.6), (54, 29)], 2.4)],
        steps=[(22, 39, 35, 48, 0.8), (35, 42, 37, 42, -0.4), (39, 45, 42, 50, 0.2)], rocks=[(39, 40, 2), (41, 41, 3)],
        left=[(-1, 25), (9, 29), (14, 32), (18, 35), (22, 38), (21, 47), (19, 51), (13, 57), (9, 64), (-1, 64)],
        right=[(64, 24), (55, 29), (50, 32), (46, 36), (43, 39), (45, 45), (46, 51), (51, 57), (54, 64), (64, 64)],
        haze=[(21, 32, 4, 3, 1), (25.5, 34, 4, 2.2, 0.9)], shore=49, horizon=34, mist=[(20.5, 36, 2.4, 2.6, 0.7), (19.5, 40, 2.8, 3, 0.75), (19, 44, 3.4, 3, 0.8), (21, 47.4, 4.6, 2.6, 1), (28, 49, 6, 2.2, 1), (36, 50, 5, 1.8, 0.8), (43, 51, 4, 1.4, 0.8)]),
    False: dict(
        sky=[(0, 0.25), (10, 1.0), (20, 2.25), (27, 4.0), (33, 6.5), (40, 8.5)],
        deck=32, train=12, crown=35, middle=32, reach=20, drop=12, posts=(-20, -15, -10, 10, 15, 20), balloon=(54, 1),
        far=[([(8, 38), (18, 40), (26, 41.6), (33, 42), (42, 40), (54, 37)], 4.6), ([(8, 41), (18, 42), (27, 43.4), (36, 43.6), (44, 42), (54, 40)], 2.4)],
        steps=[(23, 39, 44, 53, 0.8), (35, 42, 45, 49, -0.4), (39, 45, 49, 55, 0.2)], rocks=[(39, 47, 2), (41, 48, 3)],
        left=[(-1, 36), (9, 40), (14, 42), (18, 44), (22, 46), (21, 52), (19, 55), (14, 60), (11, 65), (-1, 65)],
        right=[(64, 35), (55, 39), (50, 42), (46, 45), (43, 47), (45, 51), (46, 55), (50, 60), (52, 65), (64, 65)],
        haze=[(21, 41.4, 4, 2.6, 1), (25.5, 43, 4, 2, 0.9)], shore=54, horizon=43, mist=[(20.5, 45, 2.4, 2, 0.7), (19.6, 47.6, 2.8, 2, 0.75), (19.4, 50, 3.4, 2, 0.8), (22, 52, 5, 2.2, 1), (29, 54, 6, 1.8, 1), (37, 55, 5, 1.6, 0.8)]),
}
# the woods on the rims, back to front: (column, row, half width, half height, tone)
WOODS = {
    True: [(1, 13, 5, 5, 4.0), (7, 18, 4.6, 4.6, 4.6), (0, 20, 6, 5, 3.4), (11.4, 22.6, 3.6, 3.4, 4.4), (5, 25, 6, 4, 3.8), (13, 28, 4, 3.2, 3.8), (0, 28, 5, 4, 3.0), (7, 30, 5, 3, 3.2), (16, 32.6, 3.2, 2.2, 3.6),
           (63, 11, 5.5, 5.5, 6.4), (56, 17, 5, 4.8, 6.8), (63, 20, 5.5, 5, 5.8), (51, 24, 3.8, 3.8, 6.4), (57, 25, 5, 4, 6.0), (63, 27, 5, 4, 5.4), (50, 29.4, 4, 3, 5.8), (56, 30.4, 4.6, 3, 5.2), (47, 33.4, 3.2, 2.2, 5.4)],
    False: [(1, 25, 4.6, 5, 4.0), (6, 31, 4, 4.4, 4.6), (0, 33, 5, 5, 3.4), (11, 36, 4, 3.4, 4.4), (5, 37, 6, 3.6, 3.8), (14, 40, 3.8, 2.6, 3.8), (0, 39, 5, 3, 3.0), (8, 41, 4.6, 2.4, 3.2), (17, 43, 3, 1.8, 3.6),
            (63, 24, 4.6, 5, 6.4), (58, 30, 4, 4.4, 6.8), (63, 32, 5, 5, 5.8), (53, 36, 3.8, 3.4, 6.4), (58, 37, 5, 3.6, 6.0), (63, 38.6, 5, 3.4, 5.4), (50, 40, 4, 2.6, 5.8), (56, 41, 4.6, 2.4, 5.2), (47, 43.4, 2.8, 1.8, 5.4)],
}
# ground under the woods, so that no sky shows between the crowns
BANKS = {True: ([(-1, 14), (6, 18), (12, 24), (14, 32), (-1, 32)], [(64, 12), (57, 18), (52, 24), (50, 32), (64, 32)]),
         False: ([(-1, 26), (6, 31), (11, 36), (14, 42), (-1, 42)], [(64, 25), (58, 31), (53, 36), (50, 42), (64, 42)])}
# the beds of the walls from the top down: (rows deep, tone); a pale ledge over each change, unlike depths
BEDS = [(1, 0.2), (1, -1.6), (1, 1.6), (2, 0.4), (1, -2.4), (2, -0.2), (1, 1.5), (1, 0.2), (1, -1.6), (2, 0.6), (1, -2.4), (1, 1.6), (2, 0.0), (1, -1.5), (3, 0.5), (1, -2.4), (1, 1.5), (2, 0.2), (1, -1.5), (2, 0.7), (1, -2.4), (1, 1.6), (4, 0.1)]
# the ribs of each wall: (first column, rows its beds are shifted, tone)
RIBS = {-1: [(0, 1, -0.7), (6, 0, 0.3), (11, 1, -0.4), (17, 0, 0.8)], 1: [(0, 0, 0.5), (48, 1, -0.5), (53, 0, 0.4), (60, 1, -0.4)]}


def crowns(T, art):
    """Round masses of new leaf, far ones first, each shaded as one form: lit at the upper left, dark at the foot, with a ragged edge."""
    for pts, step in zip(BANKS[art], (2.0, 4.0)):
        T.put(poly(pts), 'ny_leaf', step)
    for i, (x, y, rx, ry, tone) in enumerate(WOODS[art]):
        u, v = (XX - x) / rx, (YY - y) / ry
        r = np.hypot(u, v) + 0.34 * (vn(XX, YY, 2.0, 40 + i) - 0.5)
        light = -0.55 * u - 0.85 * v + 0.9 * (vn(XX, YY, 2.2, 60 + i) - 0.5)
        s = tone + np.select([light > 0.62, light > 0.15, light > -0.35], [2.0, 0.8, -0.6], -2.0)
        T.put(r < 1, 'ny_leaf', np.clip(s, 0.4, 9.4))


def wall(T, pts, ramp, base, out, horizon, seed):
    """One side of the gorge: level beds seen at a slant, so that below the eye they fall toward us, broken and shifted from rib to rib. out: -1 the left wall, 1 the right one."""
    on = poly(pts)
    far = np.abs(XX - 32)
    i = np.searchsorted([x for x, _, _ in RIBS[out]], XX + np.round(2.4 * vn(YY, 0 * YY, 5.0, seed) - 1.2), side='right') - 1
    shift, face = (np.array([rib[k] for rib in RIBS[out]])[np.maximum(i, 0)] for k in (1, 2))
    b = np.floor(YY - 0.2 * (YY - horizon) * (far - 12) / 12 + shift + 0.6 * vn(XX, 0 * XX, 4.0, seed + 1)) - horizon + 8
    cut = np.cumsum([d for d, _ in BEDS])
    i = np.clip(np.searchsorted(cut, b, side='right'), 0, len(BEDS) - 1)
    tone = np.array([t for _, t in BEDS])[i]
    tone = np.where((np.abs(tone) > 1.3) & (vn(XX, i * 7.0, 5.0, seed + 2) > 0.7), 0.2, tone)          # joints and ledges break off
    T.put(on, ramp, whole(np.clip(base + tone + face, 0.4, 9.4), 2))
    tuft = on & (tone > 1.3) & (vn(XX, i * 5.0, 5.0, seed + 9) > 0.6) & (YY < horizon + 14)            # grass along the upper ledges
    T.put(tuft, 'ny_leaf', 3.0 if out < 0 else 5.6)


def falls(T, art, p):
    """The wide fall in unlike steps: a pale lip, threads that slide down, bluer toward the foot of each step."""
    for j, (a, b, lip, foot, tone) in enumerate(PLAN[art]['steps']):
        edge = np.round(0.9 * vn(XX, 0 * XX, 3.0, 20 + j))
        wide = np.round(0.5 * (YY - lip) * 0.4)
        on = (XX >= a - wide) & (XX <= b + wide * (j > 0)) & (YY >= lip + edge) & (YY <= foot)
        deep = (YY - lip - edge) / (foot - lip)
        phase = np.floor(_hash(XX, 0 * XX + j, 4) * RUN)
        wave = np.cos(2 * math.pi * ((YY - 2 * p + phase) % RUN) / RUN)
        thread = 3.6 * (_hash(XX, 0 * XX + j, 7) - 0.5)
        s = 6.6 + tone + thread + 0.6 * wave - 1.0 * deep
        s = np.where(YY - lip - edge < 1, np.where((j == 2) & (XX == 41), 5.0, 9.2), s)          # one dull pixel, or a thread crosses the lip
        T.put(on, 'ny_foam', whole(np.clip(s, 3.0, 9.6), 2))
    for x, y, w in PLAN[art]['rocks']:                             # wet dark rock showing between the steps
        for i in range(w):
            T.dot(x + i, y, 'ny_letch_shade', 4.4 + (i + y) % 2)


def river(T, art, p):
    """Jade water: pale foam under the fall, level bands darker toward us, a few streaks that brighten and dim in their place."""
    top = PLAN[art]['shore']
    d = np.maximum(0, YY - top)
    s = 6.6 - 3.8 * ease(d / 13)
    f = vn(XX / (2.5 + 0.35 * d), YY, 1.0, 31)
    lift = 0.5 * np.sin(2 * math.pi * (p / BEATS + vn(XX / 9, YY / 2, 1.0, 33)))
    s = s + np.where(f > 0.8, 2.6 + lift, np.where(f > 0.62, 1.0, 0))
    T.put(YY >= top, 'ny_letch_river', whole(np.clip(s, 1, 9.4), 2))


def mist(T, art, p, which='mist'):
    """One soft cloud where the water lands, drawn up the shaded wall, and more of it ('haze') rising beyond the lip under the arch; its puffs breathe in turn. The tone comes from its thickness: blue where thin, white where thick."""
    thick = np.zeros((N, N))
    for i, (x, y, rx, ry, much) in enumerate(PLAN[art][which]):
        a = 2 * math.pi * (p / BEATS + i * 0.37)
        thick += much * (1 + 0.12 * math.sin(a)) * np.exp(-((XX - x - 0.7 * math.cos(a)) / rx) ** 2 - ((YY - y) / ry) ** 2)
    thick *= 0.7 + 0.6 * vn(XX, YY, 3.5, 50)
    T.put(thick > 0.4, 'ny_letch_mist', whole(np.clip(3.0 + 5.0 * (thick - 0.2), 5 if which == 'haze' else 4, 6 if which == 'haze' else 8.4), 1))


def span(T, art):
    """The bridge: a level deck two rows deep, one smooth arch under it and a few upright posts, all in dark plum with a thin warm light along the deck."""
    P = PLAN[art]
    m, y0 = P['middle'], P['deck']
    u = (XX - m) / P['reach']
    top = P['crown'] + P['drop'] * u * u
    thick = 1.6 * np.sqrt(1 + (2 * P['drop'] * u / P['reach']) ** 2)
    for q in P['posts']:
        T.put((XX == m + q) & (YY > y0) & (YY <= top), 'ny_letch_steel', 2.4)
    T.put((np.abs(u) <= 1.1) & (YY >= np.round(top)) & (YY < np.round(top + thick)), 'ny_letch_steel', np.where(XX > m + 3, 3.4, 2.2))
    T.put(YY == y0, 'ny_letch_steel', 5.0)
    T.put(YY == y0 + 1, 'ny_letch_steel', 1.6)


# ---- the train: e engine, k its dark running gear; r o t v the cars' colours, near one another in brightness so that nothing blinks as they pass; capitals the lit roofs
TRAIN = ['.RRRRRR.........VVVVVV........eee......',
         '.rrrrrr.TTTTTT..vvvvvv.OOOOOO.eeeeeeee.',
         '.rrrrrr.tttttt..vvvvvv.oooooo.eeeeeeeey',
         '.kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk']
TRAIN_INKS = {'e': ('ny_letch_steel', 1.4), 'k': ('ny_letch_steel', 1.0), 'r': ('ny_letch_steel', 5.4), 'o': ('ny_wood', 4.8), 't': ('ny_letch_shade', 4.0), 'v': ('ny_letch_river', 2.6),
              'R': ('ny_letch_steel', 6.4), 'O': ('ny_wood', 5.4), 'T': ('ny_letch_shade', 4.8), 'V': ('ny_letch_river', 3.6), 'y': ('ny_marigold', 8.4)}


def train(T, art, p):
    """The freight train runs to the right, 3 px a pose on a lap of 96 px, out of the woods on one rim and into those on the other."""
    x = (PLAN[art]['train'] + 3 * p + 42) % 96 - 42
    T.sprite(TRAIN, x, PLAN[art]['deck'] - 1, TRAIN_INKS)


# ---- the balloon: a b c raspberry, light to dark; g h i gold, light to dark; w the mouth, r ropes, n basket
BALLOON = {True: ['....ghb....', '..bgghhbc..', '.abgghhbbc.', 'aabgghhbbcc', 'aabgghhbbcc', 'aabgghhbbcc', '.abgghhbbc.', '.abgghhbbc.', '..bgghhbc..', '....ghc....', '....r.r....', '....nnm....', '....nmm....'],
           False: ['...ghb...', '.bgghhbc.', 'abgghhbbc', 'abgghhbbc', 'abgghhbbc', '.bgghhbc.', '.bgghhbc.', '..bghbc..', '...ghc...', '...r.r...', '...nnm...', '...nmm...']}
BALLOON_INKS = dict(a=('ny_geranium', 7.0), b=('ny_geranium', 5.2), c=('ny_geranium', 3.2), g=('ny_marigold', 8.2), h=('ny_marigold', 6.4), r=('ny_wood', 3.0), n=('ny_wood', 5.0), m=('ny_wood', 2.6))


def balloon(T, art, p):
    """It hangs still; while the bridge is empty its burner glows once, and the light climbs from the mouth."""
    x, y = PLAN[art]['balloon']
    rows = BALLOON[art]
    T.sprite(rows, x, y + len(rows) - 1, BALLOON_INKS)
    mid = x + (4 if art else 3)
    for j in range(len(rows) - 3):                                 # the glow: up over three poses, down over six, strongest at the mouth
        up = len(rows) - 4 - j
        g = max(0.0, min((p - 12 - 0.3 * up) / 3, (23 - p) / 6, 1.0)) * max(0.0, 1 - up / 7)
        for i in range(len(rows[0])):
            if rows[j][i] in 'ghbc' and g > 0:
                ramp, step = BALLOON_INKS[rows[j][i]]
                T.dot(x + i, y + j, ramp, step + round(2 * 2.2 * g * (1 if abs(i - 4.5) < 3 else 0.5)) / 2)
    if 13 <= p <= 18:
        T.dot(mid + 1, y + len(rows) - 3, 'ny_marigold', (6.4, 8.4, 9.4, 9.4, 8.4, 6.4)[p - 13])


def still(art):
    """What never moves: (what lies behind the train, what stands before it)."""
    P = PLAN[art]
    A, B = Tones(), Tones()
    A.put(YY < N, 'ny_finger_sky', whole(np.interp(YY, *zip(*P['sky'])), 4))
    for i, (line, step) in enumerate(P['far']):
        top = np.round(curve(line, XX) + 1.4 * (vn(XX, 0 * XX, 2.6, 70 + i) - 0.5))
        A.put(YY >= top, 'ny_letch_far', whole(step + 1.2 * (YY - top < 1) + 0.8 * (vn(XX, YY, 2.5, 80 + i) > 0.6), 2))
    return A, B


def frame_at(p, art):
    P = PLAN[art]
    T, _ = still(art)
    mist(T, art, p, 'haze')
    river(T, art, p)
    falls(T, art, p)
    span(T, art)
    train(T, art, p)
    W = Tones()
    wall(W, P['left'] + [(-1, 10)], 'ny_letch_shade', 4.2, -1, P['horizon'], 3)
    wall(W, P['right'], 'ny_letch_sun', 6.2, 1, P['horizon'], 8)
    uncross(W)
    crowns(W, art)
    over(T, W)
    mist(T, art, p)
    balloon(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'train')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('ny_finger_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
