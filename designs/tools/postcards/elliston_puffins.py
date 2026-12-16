"""elliston-puffins: small puffins on a grassy headland, and a root cellar's door in a green hill, at Elliston.

The picture. Clear midday light in June, the sun high on the left. On this side of a narrow gap of deep blue water stands a round green hill with a low dry-stone front and a little red plank door in it, standing a little open: a
root cellar, with a basket of potatoes beside it and a path of flat stones. Across the gap lies a flat-topped headland with steep rust-dark sides, its turf dotted with burrows, and small puffins about them. A far iceberg
stands on the horizon; buttercups and daisies grow in the near grass.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Quiet; the puffin at the headland's edge springs off and whirrs away over the gap; another whirrs in, lands with its wings up and patters to a
burrow; from the next burrow a third pops out, looks both ways and hops to the edge, into the place the first one left. A breeze leans the grass once.

The face. Headland and hill stand lower and smaller; clock and date lie on plain sky. Nothing at x 10-54 above row 28 changes.

The ramps nl_* and the helpers from beat to sea come from iceberg_alley.py, the opener of the series; nl_elliston_rock and nl_elliston_stone are this design's own.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'elliston-puffins'
FRAMES, SPEED = 48, 200
META = {"title": "Elliston", "category": "nature",
        "description": "Small puffins come and go on a grassy headland full of burrows at Elliston, Newfoundland, across the water from a root cellar with a "
                       "little red door. #newfoundland #puffins #pixelart"}
TEXT = ('#4C0C1E', '#0A2460')          # the series' day pair, dark on pale

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'nl_sky': pk.make_ramp(['#6099DA', '#86B6E8', '#BCD8F0', '#F0D6DC', '#FFCCA4', '#FFEAB0']),
    'nl_ice': pk.make_ramp(['#163E94', '#1C6CBC', '#2EA4CC', '#7CD0DC', '#C4ECEE', '#F4FCF8']),
    'nl_berg': pk.make_ramp(['#6CA8DC', '#A8C8EC', '#E4CCDC', '#FFD2B4', '#FFEAD0', '#FFFDF6']),
    'nl_sea': pk.make_ramp(['#0C2C54', '#124C70', '#237894', '#68AEBC', '#C0DCD8', '#FFE2BC']),
    'nl_fog': pk.make_ramp(['#6C98C4', '#94B8D8', '#B8D2E6', '#D6E6EE', '#ECF2F0', '#FFFAEC']),
    'nl_rock': pk.make_ramp(['#141C40', '#30345C', '#585478', '#8C7C90', '#CCA89C', '#FFDCB4']),
    'nl_green': pk.make_ramp(['#0E3C50', '#1C6850', '#3C944C', '#80BC50', '#C8DC6C', '#F8F2A8']),
    'nl_red': pk.make_ramp(['#3C1038', '#801C3C', '#C42C38', '#F0503C', '#FF9468', '#FFDCB0']),
    'nl_blue': pk.make_ramp(['#142058', '#20408C', '#2C6CC4', '#5CA0E0', '#A8D0F0', '#F4F4E4']),
    'nl_yellow': pk.make_ramp(['#7C3C2C', '#BC6C20', '#EC9C1C', '#FFC830', '#FFE474', '#FFF8C8']),
    'nl_white': pk.make_ramp(['#4C74B0', '#80A4D0', '#B4CCE4', '#DCE6EE', '#FCF0E0', '#FFFCF0']),
    'nl_wood': pk.make_ramp(['#281C44', '#54405C', '#846870', '#B4948C', '#E4C4A8', '#FFECCC']),
    'nl_roof': pk.make_ramp(['#0E1434', '#202C54', '#3C4C78', '#6C7CA0', '#ACACBC', '#FFDCBC']),
    'nl_lamp': pk.make_ramp(['#341A50', '#843450', '#D46038', '#FFA438', '#FFD468', '#FFF6CC']),
    # the headland's bedded rock: plum shade (0-2), dark rust (3-4), rust (5-6), warm sandstone (7-8), sunlit edge (9-10)
    'nl_elliston_rock': pk.make_ramp(['#24183C', '#4C2842', '#80403E', '#B46A4A', '#DCA070', '#FFD8A4']),
    # dry stone in the sun: plum joints (0-2), slate (3-4), warm grey (5-6), buff (7-8), sunlit edge (9-10)
    'nl_elliston_stone': pk.make_ramp(['#2C2446', '#5A4E6C', '#8E7E84', '#BEA896', '#E6D0AE', '#FFF2D4']),
})
FINE = ('nl_sky',)                     # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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


YY, XX = np.mgrid[0:N, 0:N].astype(float)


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


def sky(T, stops, glow=None, ramp='nl_sky'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def sea(T, top, bands, ramp='nl_sea', seed=2):
    """Calm water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


# ---- the picture

# The headland across the gap: `turf`, the corners of its grassy top seen a little from above; `lip`, the near edge of that top; `foot`, where the rock meets the water; `faces`, hand-laid planes of rock as (step, corners);
# `holes`, burrows as (column, row, width); `stay`, the puffins that stay, as (column, row of the feet, facing left). The near hill: `crest`, its skyline; `door`, the left column and the foot row of the doorway; `tall`, rows of door.
# The story: `perch`, the place at the edge; `off` and `back`, the flights out and in, a place a pose; `walk`, the way to the burrow `home`; `pop`, the burrow the third comes out of; `hops`, its way to the perch; `peek`, one that only looks out.
PLAN = {
    True: dict(
        sky=[(0, 0.0), (10, 1.25), (21, 3.75)], clouds=[(46, 5, 'big'), (-5, 6, 'small')], horizon=21, berg=(51, 21),
        bands=[(22, 4.5), (24, 3.5), (28, 2.75), (34, 2.0), (44, 1.25), (54, 0.75)],
        turf=[(-1, 17), (6, 15.6), (16, 14.6), (27, 15), (36, 17), (42, 19.6), (46, 22.4), (44, 25), (38, 27), (30, 28.6), (20, 29), (10, 28), (-1, 29)],
        lip=[(0, 29), (6, 28), (10, 28), (16, 29), (22, 29), (30, 28.4), (36, 27.4), (41, 26), (45, 23)], foot=[(0, 46), (10, 45), (18, 46), (28, 44), (36, 44), (41, 42), (46, 41)],
        faces=[(5.5, [(-1, 27), (5, 27), (7, 47), (-1, 47)]), (3, [(5, 27), (9, 27), (12, 47), (7, 47)]), (6, [(9, 27), (19, 27), (17, 36), (20, 47), (12, 47)]), (2.5, [(19, 27), (23, 27), (25, 47), (20, 47), (17, 36)]),
               (5.5, [(23, 27), (32, 26), (33, 35), (31, 47), (25, 47)]), (3.5, [(32, 26), (37, 25), (38, 47), (31, 47), (33, 35)]), (2, [(37, 25), (47, 20), (48, 47), (38, 47)])],
        holes=[(12, 23, 4), (20, 26, 4), (27, 21, 4), (22, 19, 2), (36, 27, 2), (0, 19, 2), (9, 27, 2)],
        stay=[(3, 16, False), (12, 17, True), (21, 15, False), (3, 27, False)],
        crest=[(12, 64), (18, 59), (25, 51), (33, 42), (42, 35.4), (51, 33), (58, 33.6), (64, 35.4)], door=(47, 55), tall=8, stones=[(47, 57, 5), (44, 59, 5), (38, 60, 5), (36, 62, 6)],
        pail=(57, 62), flowers=[(38, 43), (41, 41), (40, 45), (34, 48), (36, 46), (31, 53), (59, 39), (61, 41), (56, 38), (24, 59), (27, 57), (54, 59), (52, 62)],
        daisies=[(45, 39), (47, 38), (33, 52), (29, 60), (26, 55), (55, 61), (49, 36)],
        surf=[(1, 47, 4), (9, 46, 3), (15, 47, 5), (25, 45, 3)],
        rust=[(0, 48, 5), (7, 47, 6), (16, 48, 7), (2, 50, 6), (12, 49, 4), (19, 50, 4), (6, 52, 4), (14, 52, 5)], glints=[(47, 25, 5), (56, 27, 6), (50, 30, 4), (2, 55, 6), (10, 57, 5), (5, 60, 5), (1, 62, 4)],
        blades=[(31, 2), (49, 2), (54, 2), (61, 1)],
        perch=(36, 24), off=[(39, 20), (43, 16), (47, 13), (52, 12), (57, 12), (62, 11)], back=[(62, 12), (56, 12), (50, 13), (44, 16), (38, 21), (32, 25)], landing=(30, 27),
        walk=[(28, 27), (27, 27), (25, 27), (23, 27), (21, 26)], home=(20, 26), pop=(28, 21), peek=(12, 23), hops=[(29, 22), (31, 23), (33, 24), (35, 24)]),
    False: dict(
        sky=[(0, 0.0), (12, 0.75), (24, 1.75), (33, 3.75)], clouds=[(57, 6, 'small'), (-5, 14, 'small')], horizon=33, berg=(57, 33),
        bands=[(34, 4.5), (36, 3.5), (40, 2.75), (45, 2.0), (52, 1.25), (59, 0.75)],
        turf=[(-1, 30), (8, 29), (18, 28.6), (28, 29), (36, 31), (41, 32.6), (44.6, 34.6), (41, 37), (35, 38.6), (28, 39.6), (18, 40), (8, 39), (-1, 40)],
        lip=[(0, 40), (8, 39), (14, 40), (20, 40), (28, 39.4), (35, 38.4), (40, 37), (43, 35)], foot=[(0, 53), (10, 52), (18, 53), (28, 51), (36, 51), (40, 50), (44, 49)],
        faces=[(5.5, [(-1, 37), (5, 37), (7, 54), (-1, 54)]), (3, [(5, 37), (9, 37), (11, 54), (7, 54)]), (6, [(9, 37), (18, 37), (17, 45), (20, 54), (11, 54)]), (2.5, [(18, 37), (22, 37), (23, 54), (20, 54), (17, 45)]),
               (5.5, [(22, 37), (30, 36), (32, 44), (30, 54), (23, 54)]), (3.5, [(30, 36), (36, 35), (37, 54), (30, 54), (32, 44)]), (2, [(36, 35), (46, 30), (47, 54), (37, 54)])],
        holes=[(12, 36, 4), (19, 38, 4), (26, 32, 4), (21, 33, 2), (9, 38, 2)],
        stay=[(1, 30, False), (9, 31, True), (17, 31, False), (3, 39, False)],
        crest=[(18, 64), (24, 58), (31, 51), (39, 44), (47, 40.4), (54, 39), (60, 39.6), (64, 41)], door=(48, 58), tall=7, stones=[(48, 60, 5), (43, 62, 6)],
        pail=(57, 63), flowers=[(40, 49), (43, 47), (41, 51), (36, 53), (34, 55), (59, 45), (61, 47), (57, 43), (28, 61), (31, 59), (54, 61), (38, 58)],
        daisies=[(46, 43), (48, 42), (35, 58), (33, 62), (29, 57), (52, 41)],
        surf=[(1, 54, 4), (9, 53, 3), (14, 54, 5), (24, 52, 3)],
        rust=[(0, 55, 5), (7, 54, 6), (15, 55, 7), (2, 57, 6), (12, 56, 4), (17, 57, 4), (7, 59, 4)], glints=[(46, 36, 5), (56, 37, 6), (2, 60, 5), (11, 61, 5), (5, 63, 5)],
        blades=[(34, 2), (50, 2), (55, 2), (61, 1)],
        perch=(34, 36), off=[(37, 35), (42, 34), (48, 33), (55, 26), (60, 23), (64, 20)], back=[(63, 21), (57, 25), (49, 33), (43, 33), (38, 34), (32, 36)], landing=(30, 38),
        walk=[(28, 38), (27, 38), (25, 38), (23, 38), (20, 38)], home=(19, 38), pop=(27, 32), peek=(12, 36), hops=[(28, 35), (30, 35), (32, 37), (33, 36)]),
}

# a puffin of 6 x 7 px: k black back, w white front, f pale face, o orange bill, r its red tip, t orange feet
PUFFIN = {'stand': ['.kkk..', 'kkffo.', 'kkffor', 'kkkk..', 'kkwww.', '.kwww.', '..t.t.'],
          'step': ['.kkk..', 'kkffo.', 'kkffor', 'kkkk..', 'kkwww.', '.kwww.', '.t.t..'],
          'land': ['k.......', 'kk.kkk..', '.kkkffo.', '..kkffor', '.kkkkk..', '..kwww..', '...t.t..'],
          'up': ['..k.....', '..kk....', '...kkkk.', 'kkkkkffo', '.kwwwffr', 'tt.ww...'],
          'down': ['....kkk.', 'kkkkkffo', '.kkkwffr', 'ttkkww..', '..kk....']}
INK = dict(k=('nl_roof', 0.4), w=('nl_white', 9.4), f=('nl_white', 8.4), o=('nl_lamp', 5.5), r=('nl_red', 5.6), t=('nl_lamp', 4.4))
CLOUD = {'big': ['......sss.......', '...ssssssss.ss..', '.ssssqsssssssss.', 'qqqqqqqqqqqqqqqq'], 'small': ['...sss....', '.sssssss..', 'qqqqqqqqqq']}
BERG = ['..s......', '.ssq.....', '.ssqo..s.', 'ssqqo.sqo', 'ssqqossqo', 'sqqoosqoo']
# a blue pail of potatoes: p, q and n potatoes in sun and shade, h its rim, a, b and c its side from sun to shade
PAIL = ['..pqp.', 'pqnpqn', 'hhhhhh', 'abbbbc', 'abbbbc', '.abbc.']
PAIL_INK = dict(p=('nl_elliston_rock', 9.2), q=('nl_elliston_rock', 7.6), n=('nl_elliston_rock', 5.5), h=('nl_blue', 8.4), a=('nl_blue', 7.0), b=('nl_blue', 5.0), c=('nl_blue', 3.0))
# the cellar's front, left and right of the door: courses from the ground up, each of stones laid outward from the door (width, step, ramp)
WALL = {-1: [[(5, 5.0, 'stone'), (4, 7.0, 'stone'), (4, 5.5, 'stone')], [(3, 7.2, 'stone'), (4, 5.0, 'stone'), (5, 6.5, 'stone')], [(5, 6.0, 'stone'), (4, 7.5, 'stone')],
             [(3, 6.4, 'rock'), (3, 5.5, 'stone')], [(3, 6.5, 'stone')]],
        1: [[(4, 7.0, 'stone'), (3, 5.2, 'stone'), (4, 6.5, 'stone')], [(5, 5.2, 'stone'), (4, 6.4, 'rock')], [(3, 7.2, 'stone'), (4, 5.5, 'stone')], [(4, 5.5, 'stone')], [(2, 6.5, 'stone')]]}
_STILL = {}


def headland(T, P):
    """The headland: planes of bedded rock laid by hand under a grassy top with burrows in it."""
    turf = poly(P['turf'])
    lip, foot = curve(P['lip'], XX), np.round(np.interp(XX, *zip(*P['foot'])))
    end = P['lip'][-1][0]
    side = (XX <= end + 1) & (YY >= np.round(lip) - (XX > end - 4)) & (YY <= foot)
    T.put(side, 'nl_elliston_rock', 4)
    for step, pts in P['faces']:
        T.put(side & poly(pts), 'nl_elliston_rock', step)
    bed = (YY - 0.22 * XX + 2.2 * vn(XX, 0 * XX, 7.0, 3)) % 5            # tilted beds: a dark joint and a paler ledge, broken along their length
    broken = vn(XX / 2.6, YY, 3.0, 8) > 0.4
    T.step = np.where(side & broken & (bed < 1), T.step - 1.2, T.step)
    T.step = np.where(side & broken & (bed >= 1) & (bed < 2), T.step + 0.9, T.step)
    T.put(side & (YY == foot), 'nl_elliston_rock', 0.6)
    top = P['turf'][2][1]
    u = (YY - top) / (P['lip'][1][1] - top)
    T.put(turf, 'nl_green', whole(6.6 - 1.2 * u + 1.6 * (vn(XX / 2.2, YY, 2.4, 5) - 0.5), 1))
    hem = np.round(lip + 1.6 * vn(XX, 0 * XX, 2.0, 6))
    T.put((XX <= end) & (YY >= np.round(lip) - 1) & (YY < hem), 'nl_green', 3.5)
    for x, y, w in P['holes']:
        for i in range(w):
            T.dot(x + i, y, 'nl_elliston_rock', 0.6)
            if i:
                T.dot(x + i, y - 1, 'nl_elliston_rock', 0.6)
            T.dot(x + i - 1, y + 1, 'nl_elliston_rock', 6.5)


def hill(T, P):
    """The near hill, a round green mound lit from the upper left, with short streaks of grass falling down its flank."""
    top = np.round(curve(P['crest'], XX))
    on = (YY >= top) & (XX >= P['crest'][0][0])
    d = YY - top
    s = 7.6 - 0.11 * d - 0.05 * np.maximum(0, XX - 40) + 1.8 * (vn(XX + 0.6 * YY, YY / 2.2, 2.6, 11) - 0.5)
    T.put(on, 'nl_green', whole(np.clip(s, 3, 8.5), 1))
    for pts, ramp, step in ((P['flowers'], 'nl_yellow', 7.4), (P['daisies'], 'nl_white', 9.4)):
        for x, y in pts:
            T.dot(x, y, ramp, step)


def cellar(T, P):
    """The root cellar: a low dry-stone front whose two arms step down from a broad lintel into the grass, a plank door standing a little open, stones leading to it and a pail of potatoes."""
    x0, base = P['door']
    top = base - P['tall'] + 1
    for side, courses in WALL.items():
        for n, course in enumerate(courses[:P['tall'] // 2 + 1]):              # from the ground up, each course two rows deep
            x, low = (x0 if side < 0 else x0 + 6), base - 2 * n
            for w, tone, kind in course:
                for q in range(1, w + 1):
                    at, lit = x + side * q, tone - (1.0 if (q == w if side < 0 else q == 1) else 0)
                    T.dot(at, low - 1, 'nl_elliston_' + kind, lit + 0.6)
                    T.dot(at, low, 'nl_elliston_' + kind, lit - 0.9)
                x += side * w
    for x in range(x0 - 2, x0 + 9):                                       # the lintel, one broad flat stone
        T.dot(x, top - 2, 'nl_elliston_stone', 9.0)
        T.dot(x, top - 1, 'nl_elliston_stone', 6.5 if -1 < x - x0 < 7 else 7.5)
    for y in range(top, base + 1):
        for i in range(7):
            T.dot(x0 + i, y, 'nl_roof', 0.6)
        for i in range(2, 7):                                             # the door, hinged on the right, upright planks
            if y > top or i > 3:
                T.dot(x0 + i, y, 'nl_red', (7.6, 5.6, 6.4, 5.2, 6.0)[i - 2] - (1.6 if y == top else 0))
    T.dot(x0 + 2, base + 1, 'nl_red', 6.6)
    T.dot(x0 + 3, base + 1, 'nl_red', 4.6)
    T.dot(x0 + 3, top + P['tall'] // 2, 'nl_yellow', 7.6)
    for i, (x, y, w) in enumerate(P['stones']):
        for q in range(w):
            T.dot(x + q, y, 'nl_elliston_stone', 8.5 - 0.5 * (q > w // 2))
            if 0 < q:
                T.dot(x + q - 1, y + 1, 'nl_elliston_stone', 5.0)
    T.sprite(PAIL, P['pail'][0], P['pail'][1], PAIL_INK)


def still(art):
    if art in _STILL:
        return _STILL[art]
    P, T, H = PLAN[art], Tones(), Tones()
    sky(T, P['sky'])
    for x, y, kind in P['clouds']:
        T.sprite(CLOUD[kind], x, y, {'s': ('nl_fog', 9.0), 'q': ('nl_fog', 6.0)})
    sea(T, P['horizon'] + 1, P['bands'])
    T.sprite(BERG, P['berg'][0], P['berg'][1], {'s': ('nl_berg', 9.5), 'q': ('nl_ice', 7.5), 'o': ('nl_ice', 5.5)})
    headland(T, P)
    hill(H, P)
    cellar(H, P)
    _STILL[art] = T, H
    return _STILL[art]


def puffin(T, pose, x, y, left=False, cut=None):
    """One puffin with its feet on row y; cut: the rows below this one are down a burrow."""
    if x > 60:                                             # only a scrap of it shows at the panel's edge
        return
    rows = PUFFIN[pose]
    if cut is not None:
        rows = [r if y - len(rows) + 1 + j <= cut else '' for j, r in enumerate(rows)]
    w = max(len(r) for r in rows)
    T.sprite([r.ljust(w, '.') for r in rows], x, y, INK, flip=left)


def story(T, P, p):
    """The puffins that move, pose by pose."""
    x, y = P['perch']
    if p < 3 or p >= 31:
        puffin(T, 'stand', x, y)
    elif p - 3 < len(P['off']):
        puffin(T, ('up', 'down')[p % 2], *P['off'][p - 3])
    q = p - 9
    if 0 <= q < 6:
        puffin(T, ('up', 'down')[q % 2], *P['back'][q], left=True)
    elif q == 6 or q == 7:
        puffin(T, 'land' if q == 6 else 'stand', *P['landing'], left=True)
    elif 8 <= q < 13:
        puffin(T, ('step', 'stand')[q % 2], *P['walk'][q - 8], left=True)
    elif q == 13 or q == 14:
        a, b = P['home']
        puffin(T, 'stand', a, b + (2 if q == 13 else 4), left=True, cut=b)
    a, b = P['pop']
    if p == 23:
        puffin(T, 'stand', a, b + 4, left=True, cut=b)
    elif p == 24:
        puffin(T, 'stand', a, b + 2, left=True, cut=b)
    elif p in (25, 26):
        puffin(T, 'stand', a, b + 2, cut=b)
    elif 27 <= p < 31:
        c, d = P['hops'][p - 27]
        puffin(T, 'stand', c, d - (p % 2))


def shore(T, P, p):
    """The gap of water: rust in pieces under the rock, white edges that stretch and draw in once a loop, a few level glints."""
    for i, (x, y, long) in enumerate(P['rust']):
        for q in range(long):
            T.dot(x + q, y, 'nl_elliston_rock', 2.6 - 0.4 * (i % 3))
    for i, (x, y, long) in enumerate(P['surf']):
        out = int(round(0.9 + 0.9 * math.sin(2 * math.pi * p / BEATS + 1.7 * i)))
        for q in range(-1, long + out + 1):
            T.dot(x + q, y + 1, 'nl_sea', 5.0)
        for q in range(long + out):
            T.dot(x + q, y, 'nl_white', 8.6 if q else 6.5)
    for i, (x, y, long) in enumerate(P['glints']):
        lift = 1.1 * math.sin(2 * math.pi * p / BEATS + 1.3 * i)
        for q in range(long):
            T.dot(x + q, y, 'nl_sea', 3.4 + lift)


def breeze(T, P, p):
    """One breath of wind over the near hill, from the left: a soft lighter band crosses the grass, and the loose blades on the skyline lean as it passes."""
    front = 4 + 3.4 * p
    far = np.abs(XX + 0.5 * (YY - 50) - front)
    green = T.name == T.index('nl_green')
    T.step = np.where(green & (far < 13), T.step + 0.5 * whole(2 * 0.9 * (1 + np.cos(math.pi * np.clip(far / 13, 0, 1))) / 2), T.step)
    for x, tall in P['blades']:
        y = int(round(float(curve(P['crest'], float(x)))))
        lean = 1 if abs(x + 0.5 * (y - 50) - front) < 9 else 0
        for j in range(1, tall + 1):
            T.dot(x + j - 1 + lean * (j == tall), y - j, 'nl_green', 7.0 if j == tall else 5.5)


def frame_at(p, art):
    P = PLAN[art]
    A, H = still(art)
    T, G = Tones(), Tones()
    over(T, A)
    shore(T, P, p)
    for x, y, left in P['stay']:
        puffin(T, 'stand', x, y, left)
    a, b = P['peek']
    puffin(T, 'stand', a, b + 2, cut=b)
    story(T, P, p)
    over(G, H)
    breeze(G, P, p)
    over(T, G)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'puffins')


if __name__ == '__main__':
    skies = {'midday': [(y, pk.shade('nl_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
