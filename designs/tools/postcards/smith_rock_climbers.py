"""smith-rock-climbers: Smith Rock, in the Oregon series.

The picture. The tall tan and rust needles of welded tuff at Smith Rock stand sheer out of the high desert on a clear May evening, unlike in height and
each leaning its own way. The sun is low on the right: their right faces are gold, their left faces plum. The Crooked River comes in from the
distance on the right, swings round the foot of the rock and runs off below us, green and smooth, with the gold cliff upside down in it. On the near bank
are fresh grass, silver sagebrush and one old juniper.

Something alive. One tiny climber in a blue top and a white helmet is on a thin pale rope on the sunlit face of the main needle, a partner holding the rope at its
foot. A river otter swims the bend.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the climber reaches for a hold, the otter is in the middle of the pool.
The climber makes three moves up, sits back on the rope and is lowered, feet on the rock, to the same hold. Meanwhile the otter rolls
over once, showing a pale belly and two paws, swims on and goes behind the near bank; another like it has come in on the left and reaches the first one's place
as the loop ends.

The face. Plain evening sky lies behind the clock and the date. The main needle stands in the left side column, and the rest of the group tops out below the
date. Nothing at x 10-54 above row 28 changes.

The outline is our own. The park's best-known pillar is left out, and no dark pocket or ledge pairs up into a face.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'smith-rock-climbers'
FRAMES, SPEED = 48, 200
META = {"title": "Smith Rock", "category": "nature",
        "description": "The tan spires of Smith Rock stand over a bend of the Crooked River, with a tiny climber on a rope and an otter in the water. "
                       "#smithrock #climbing #pixelart"}
# the series' day and sunset pair, dark on pale: a marionberry clock and a lake-blue date
TEXT = ('#4C0A2C', '#06325A')

# The series' ramps, from its opener: shadow .. full light, 11 steps (0-10). Then this design's own.
pk.register_ramps({
    # day to evening sky: clear blue (0-1), soft blue (2-3), pale blue (4-5), cream (6), clear gold (7-8), pale gold (9-10)
    'or_sky': pk.make_ramp(['#4C90CA', '#84BAE2', '#BCDAEA', '#F0E2CC', '#FFD48A', '#FFF0BC']),
    # fir, pine and cedar: blue shade (0-2), deep evergreen (3-5), lit needles (6-7), evening gold (8-10)
    'or_fir': pk.make_ramp(['#0A1E38', '#0D3A48', '#185844', '#3E7C3E', '#92A63E', '#F4D468']),
    # meadow and new leaf: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'or_meadow': pk.make_ramp(['#123E4C', '#1C6A4C', '#48983A', '#94BE3A', '#DCDA56', '#FFF2A0']),
    # mist, spray, haze on far hills: blue (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'or_mist': pk.make_ramp(['#44699E', '#6A8EC2', '#94ACD8', '#BEC4E4', '#EADCE0', '#FFF2DA']),
    # tan canyon rock: plum shade (0-2), rose-brown (3-4), tan (5-6), gold (7-8), cream (9-10)
    'or_tan': pk.make_ramp(['#3C2450', '#6E445E', '#A66E58', '#D49C62', '#F2CA88', '#FFF0C0']),
    # sand and dry grass: violet shade (0-2), damp sand (3-4), dry gold (5-7), pale gold (8-10)
    'or_sand': pk.make_ramp(['#54446A', '#886C82', '#BA9880', '#DEC286', '#F4E0A0', '#FFF6D0']),
    # weathered wood, bark, rope: violet-brown (0-2), brown (3-5), silver-tan (6-7), sunlit board (8-10)
    'or_wood': pk.make_ramp(['#24183C', '#4C2C46', '#7C4C42', '#AA7A5C', '#D4AE88', '#FAE6BC']),
    # rust-red tuff: plum shade (0-2), brick (3-4), rust (5-6), orange gold (7-8), straw (9-10)
    'or_smith_rust': pk.make_ramp(['#3A2250', '#743A58', '#AC5848', '#DA8A4E', '#F4C076', '#FFE8B0']),
    # sagebrush: blue shade (0-2), grey-green (3-5), silver sage (6-8), evening cream (9-10)
    'or_smith_sage': pk.make_ramp(['#1E3C58', '#3E6670', '#6C9484', '#A4BC94', '#D8DCA8', '#FAF2CC']),
    # a slow green river: deep blue-green (0-2), river green (3-5), pale green (6-7), gold shine (8-10)
    'or_smith_river': pk.make_ramp(['#0A2C4C', '#0E4C60', '#1C7676', '#46A68C', '#A4D2A4', '#FFE9A6']),
    # the cliff mirrored in it: blue-green (0-1), violet brown (2-4), old gold (5-7), pale gold (8-10)
    'or_smith_mirror': pk.make_ramp(['#0E3A56', '#34506A', '#7A6068', '#B88658', '#E0B066', '#F8DC94']),
})
FINE = ('or_sky',)                    # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, warm=None, clouds=(), ramp='or_sky'):
    """The sky: stops of (row, step of the ramp); warm: (x, row, reach, lift) round the sun; clouds: (x, row, half length,
    depth), long thin drifts lit along their lower edge."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if warm:
        x, y, r, up = warm
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(clouds):
        u = (XX - cx) / half
        y0 = cy - 0.06 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.6 + 0.8 * vn(XX, 0 * XX, 5, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.2 + 1.2 * (YY >= np.round(y0)), s)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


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


def figure(im, rows, x, foot, ink, flip=False):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


def sparkle(glints, p):
    """The sun broken on the river at pose p: {(x, row): step of or_river}. glints: dashes of unlike lengths laid by hand as (row, column, length). Each slips one
    whole pixel out and back once a loop, and brightens once, at a time of its own."""
    out = {}
    for i, (r, x, long) in enumerate(glints):
        u = p / BEATS + 0.37 * i
        slip = int(round(0.8 * math.sin(2 * math.pi * u)))
        for q in range(x + slip, x + slip + long):
            out[q, r] = 8.6 + round(1.2 * (0.5 + 0.5 * math.sin(2 * math.pi * (u + 0.2)))  * 2) / 2
    return out


# ---- the rock

def spire(T, s):
    """One needle or fin of tuff. left, right, edge: its two outlines and the arris between its shaded and its sunlit side, by hand as (row, column) from the
    tip down; lit, shade: the steps of both sides; ramp; slab: the width of its upright flakes; lean: columns they drift a row; cuts: dark
    cracks as (x, row, x, row), each a slanting line; planes: facets that turn from or toward the sun, (corners, steps); lips: short tilted ledges (x, row, length), lit above and dark below; seed."""
    rows = [r for r, _ in s['left']]
    top, foot = rows[0], s['foot']
    chip = 1.1 * (_hash(0 * YY, np.floor(YY / 2.6), s['seed']) - 0.5)
    chip2 = 1.1 * (_hash(0 * YY + 3, np.floor((YY + 1) / 3.1), s['seed']) - 0.5)
    calm = np.clip((YY - top - 5) / 6, 0, 1)                   # no loose chips on a tip
    chip, chip2 = chip * calm, chip2 * calm
    a = np.interp(YY, *zip(*s['left'])) + chip
    b = np.interp(YY, *zip(*s['right'])) + chip2
    e = np.interp(YY, *zip(*s['edge'])) + 0.5 * chip
    on = (YY >= top) & (YY <= foot) & (XX >= np.round(a)) & (XX <= np.round(b))
    sun = XX >= np.round(e)
    wide, seed = s.get('slab', 2.8), s['seed'] * 7 + 3
    u = (XX - e - s.get('lean', 0.04) * (YY - top)) / wide + 0.5 * (vn(XX, YY, 7.0, seed) - 0.5)
    c = np.floor(u)
    v = YY + 0.8 * (u - c) * wide * np.where(_hash(c, 2, seed) > 0.5, 1, -1) + 30 * _hash(c, 1, seed)
    long = 8 + 9 * _hash(c, 3, seed)
    n = np.floor(v / long)
    grain = _hash(c, n, seed + 1) - 0.5
    ledge = (v - n * long < 1) & (_hash(c, n, seed + 2) > 0.35)
    across = np.clip((XX - e) / np.maximum(1.0, b - e), 0, 1)
    down = np.clip((YY - top) / (foot - top), 0, 1)
    bright = s['lit'] + 1.2 * across + s.get('grain', 2.2) * grain + 0.8 * ledge - 0.9 * down
    dark = s['shade'] + 1.5 * grain + 0.5 * ledge + 0.7 * down
    T.put(on, s['ramp'], whole(np.clip(np.where(sun, bright, dark), 0.4, 9.6), 2))
    T.put(on & (XX == np.round(b)) & (down < 0.8), s['ramp'], whole(np.clip(bright + 0.8, 0, 9.8), 2))
    for pts, less in s.get('planes', ()):
        there = on & poly(pts)
        T.step[there] = whole(np.clip(T.step[there] + less, 0.8, 9.8), 2)
    for x0, y0, x1, y1 in s.get('cuts', ()):
        for x, y in pk.line(x0, y0, x1, y1):
            if on[y, x]:
                T.step[y, x] = max(0.6, T.step[y, x] - (3.2 if sun[y, x] else 1.0))
    for x, y, long_ in s.get('lips', ()):
        for i in range(long_):
            r = y + (i * 2) // 5
            if on[r, x + i]:
                T.step[r, x + i] = min(9.8, T.step[r, x + i] + 1.4)
                if on[r + 1, x + i]:
                    T.step[r + 1, x + i] = max(0.8, T.step[r + 1, x + i] - 2.6)


def tuft(T, x, foot, rx, ry, ramp, step, seed, rough=0.5):
    """A round bush or a clump of needles: ragged, lit at the upper right over a dark foot."""
    ux, uy = (XX - x) / rx, (YY - foot + ry) / ry
    on = (np.hypot(ux, uy) < 1 + rough * (vn(XX, YY, 1.5, seed) - 0.5)) & (YY <= foot)
    s = step + 2.0 * (0.75 * ux - 0.75 * uy) + 1.6 * (vn(XX, YY, 1.3, seed + 9) - 0.5)
    T.put(on, ramp, whole(np.clip(s, 0.6, 9.4)))


def juniper(T, J):
    """The old juniper: a twisted trunk, then its clumps by hand, far ones first: (column, foot, half width, half height, step)."""
    for (x0, y0), (x1, y1) in zip(J['trunk'], J['trunk'][1:]):
        for x, y in pk.line(x0, y0, x1, y1):
            T.dot(x, y, 'or_wood', 3.0)
            T.dot(x + 1, y, 'or_wood', 6.4)
    for i, (x, foot, rx, ry, step) in enumerate(J['clumps']):
        tuft(T, x, foot, rx, ry, 'or_fir', step, J['seed'] + i, 0.7)


# ---- the two layouts. The sun is low on the right.
PLAN = {
    True: dict(
        sky=[(0, 0.6), (12, 1.6), (24, 3.2), (34, 5.2), (42, 7.4)],
        hills=[([(44, 37), (49, 34), (55, 36), (60, 33), (70, 35)], 43, 'or_mist', 4.2), ([(47, 42), (54, 40), (60, 41), (70, 39)], 45, 'or_smith_sage', 4.6)],
        wall=([(-1, 27), (4, 25), (7, 28), (12, 25), (14, 27), (29, 26), (33, 29), (38, 24), (45, 29), (48, 33), (52, 37)], 44, 3.0),
        spires=[
            dict(left=[(17, 45), (30, 43.4), (43, 41)], right=[(17, 45), (20, 47), (23, 48), (24, 49.4), (33, 51), (35, 53), (43, 55)],
                 edge=[(17, 45), (23, 46), (30, 45), (43, 47)], lit=5.8, shade=2.6, ramp='or_smith_rust', foot=43, seed=4, lean=0.06, grain=1.6,
                 planes=[([(48, 27), (51, 30), (50, 44), (47, 44)], -1.6)]),
            dict(left=[(6, -6), (47, -8)], right=[(6, -1), (9, 1), (15, 2.4), (18, 4), (29, 5), (32, 7), (47, 8)], edge=[(4, -4), (20, -1), (47, 1)], lit=5.6, shade=2.4,
                 ramp='or_smith_rust', foot=48, seed=9, grain=1.8, planes=[([(1, 19), (4, 21), (4, 48), (0, 48)], -1.4)]),
            dict(left=[(8, 32), (20, 31), (45, 28)], right=[(8, 32), (10, 34), (13, 35), (15, 37.6), (18, 38), (20, 40.4), (27, 42), (36, 44), (45, 45.5)],
                 edge=[(8, 32), (14, 33), (24, 33), (34, 35), (45, 34)], lit=6.2, shade=2.2, ramp='or_tan', foot=45, seed=5, lean=0.06,
                 planes=[([(36, 12), (38.5, 14), (39, 26), (37, 33), (36, 22)], -2.4), ([(40, 28), (44, 30), (45, 45), (41, 45)], -1.2)]),
            dict(left=[(11, 12), (14, 10.4), (24, 7.6), (48, 4)], right=[(11, 12), (14, 13), (24, 14.2), (33, 15.2), (35, 17), (48, 18)],
                 edge=[(11, 12), (18, 11), (28, 10), (48, 11)], lit=6.0, shade=2.0, ramp='or_tan', foot=48, seed=6, lean=0.05,
                 planes=[([(13, 24), (15, 25), (15, 48), (12, 48)], -1.8)]),
            dict(left=[(0, 22), (4, 20), (12, 17.6), (24, 15.6), (26, 13.8), (47, 12)], right=[(0, 22), (2, 24), (7, 25.4), (9, 27), (19, 28.6), (21, 30), (34, 31.4), (36, 33.2), (47, 35)],
                 edge=[(0, 22), (8, 22), (15, 20), (25, 22), (35, 20), (47, 22)], lit=6.7, shade=1.8, ramp='or_tan', foot=47, seed=13, lean=0.08, slab=3.4, grain=1.5,
                 planes=[([(22, 9), (24, 12), (24, 30), (21, 38), (22, 24)], -1.8), ([(31, 34), (34, 37), (35, 48), (32, 48)], -1.4)]),
        ],
        shore=[(-1, 49), (8, 47.8), (20, 46.7), (32, 45.8), (44, 45), (54, 44.4), (64, 44)],
        bench=[(-1, 45.6), (10, 44.8), (22, 44), (34, 43.4), (46, 42.6), (64, 42)],
        bank=[(47.4, 66), (48.4, 56), (49.6, 46), (51.4, 38), (53.4, 33), (55.4, 31.6), (57.4, 34), (60, 40), (64, 47)],
        trees=[(2, 47, 2.2, 2.6, 3.0), (6, 46, 1.8, 2.0, 3.6), (41, 45, 2.0, 2.0, 3.4), (46, 44, 1.6, 1.6, 4.0), (51, 44, 1.5, 1.5, 3.6)],
        sage=[(48, 52, 2.4, 1.5, 5.8), (40, 55, 2.4, 1.5, 5.0), (46, 60, 3.0, 2.0, 5.6)],
        blades=[(36, 54, 3), (42, 60, 4), (50, 62, 4), (60, 64, 3), (50, 56, 3), (60, 50, 3)],
        juniper=dict(trunk=[(57, 63), (56, 61), (58, 57), (56, 52)], seed=50,
                     clumps=[(54, 56, 3.2, 2.6, 2.6), (61, 55, 3.4, 2.8, 3.4), (57, 52, 2.8, 2.4, 3.6), (53, 60, 3.0, 2.2, 3.0), (62, 60, 3.2, 2.4, 3.8), (58, 56, 3.0, 2.4, 4.2)]),
        rope=[(22, 3), (24, 14), (26, 30), (28, 45)], climb=33, partner=(28, 45), mirror=6.4,
        otter=[(-14, 57), (6, 57.2), (20, 58), (34, 58.8), (60, 59.4)], glints=[(62, 4, 4), (63, 21, 5), (53, 27, 3), (49, 44, 3)]),
}
PLAN[False] = dict(
    PLAN[True], sky=[(0, 1.1), (20, 1.3), (28, 2.2), (35, 4.2), (42, 7.2)],
    wall=([(-1, 30), (12, 33), (18, 34), (23, 32), (31, 36), (36, 34), (45, 37), (52, 39)], 44, 3.0),
    spires=[
        dict(left=[(29, 46), (43, 42)], right=[(29, 46), (32, 48), (36, 49.4), (38, 51), (43, 53)], edge=[(29, 46), (36, 46.6), (43, 47)], lit=5.8, shade=2.6,
             ramp='or_smith_rust', foot=43, seed=4, lean=0.06, grain=1.6),
        dict(left=[(28, 33), (36, 31.4), (45, 28)], right=[(28, 33), (30, 35), (33, 37), (35, 39.4), (40, 41), (45, 43.4)], edge=[(28, 33), (35, 34), (45, 33)],
             lit=6.2, shade=2.2, ramp='or_tan', foot=45, seed=5, lean=0.06, planes=[([(38, 36), (40, 38), (41, 46), (39, 46)], -1.6)]),
        dict(left=[(31, 23), (36, 21), (46, 18)], right=[(31, 23), (34, 25), (39, 26), (41, 27.4), (46, 28.6)], edge=[(31, 23), (38, 23), (46, 22)], lit=5.8, shade=2.2,
             ramp='or_smith_rust', foot=46, seed=8, lean=0.06),
        dict(left=[(2, 3), (6, 1), (14, -1), (48, -4)], right=[(2, 3), (4, 5), (9, 6.4), (11, 7.6), (19, 8.6), (27, 9), (28, 10.6), (35, 12.4), (37, 15), (48, 17)],
             edge=[(2, 3), (10, 3), (18, 1.6), (28, 3.4), (38, 2), (48, 4)], lit=6.7, shade=1.8, ramp='or_tan', foot=48, seed=13, lean=0.08, slab=3.4, grain=1.5,
             planes=[([(12, 37), (15, 39), (17, 49), (14, 49)], -1.6)]),
    ],
    rope=[(3, 4), (5, 16), (7, 32), (11, 46)], climb=36, partner=(11, 46))


_STILL = {}


def still(art):
    """The parts that never move: the sky with the rock, the water with the mirrored cliff, the near bank, and the juniper the otter goes behind."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    A, B, E = Tones(), Tones(), Tones()
    sky(A, P['sky'])
    for line, foot, ramp, step in P['hills']:
        top = np.round(np.interp(XX, *zip(*line)) + 1.2 * (vn(XX, 0 * XX, 3.0, 5) - 0.5))
        A.put((YY >= top) & (YY <= foot) & (XX >= line[0][0]), ramp, whole(step + 0.35 * (YY - top) + 1.4 * (vn(XX, YY, 2.4, 6) - 0.5), 2))
    crest, foot, step = P['wall']                             # the shaded wall that joins the needles behind
    top = np.round(np.interp(XX, *zip(*crest)) + 1.6 * (vn(XX, 0 * XX, 2.0, 21) - 0.5))
    A.put((YY >= top) & (YY <= foot) & (XX <= crest[-1][0]), 'or_tan', whole(step + 1.6 * (vn(XX, YY * 0.3, 2.2, 22) - 0.5) - 0.8 * (YY - top < 1), 2))
    for s in P['spires']:
        spire(A, s)
    rock = A.name.copy()
    bench, shore = curve(P['bench'], XX), np.round(curve(P['shore'], XX))
    d = YY - np.round(bench + 0.5 * (vn(XX, 0 * XX, 2.4, 31) - 0.5))
    A.put(d >= 0, 'or_sand', whole(np.clip(6.2 - 0.7 * d + 1.8 * (vn(XX, YY, 2.2, 32) - 0.5), 2, 8), 2))
    A.put((d >= 0) & (YY >= shore - 1), 'or_meadow', whole(np.clip(4.4 + 2.0 * (vn(XX, YY, 2.0, 33) - 0.5), 2, 7)))
    for i, q in enumerate(P['trees']):
        tuft(A, *q[:4], 'or_fir', q[4], 60 + i, 0.6)
    # the water: each column turned over about its own shore, pressed to half its height, on a ramp of its own
    below = YY - shore
    wet = below >= 0
    slip = np.round(1.0 * np.sin(np.floor(YY / 2) * 2.4))
    sx = np.clip(XX + slip, 0, N - 1).astype(int)
    sy = np.clip(np.round(shore - 3 - 1.9 * below), 0, N - 1).astype(int)
    src, kind = A.step[sy, sx], rock[sy, sx]
    stone = np.isin(kind, [A.index('or_tan'), A.index('or_smith_rust')])
    s = np.where(below < 1, 2.4, 3.8 + 0.10 * below) + 1.6 * (vn(XX * 0.22, YY, 1.15, 41) - 0.5)
    A.put(wet, 'or_smith_river', whole(np.clip(s, 1, 7), 2))
    deep = P['mirror'] + 3.0 * (vn(XX * 0.35, YY, 1.3, 45) - 0.5)     # it breaks up and ends a few rows out, so that the otter has plain water
    A.put(wet & stone & (below >= 1) & (below < deep), 'or_smith_mirror', whole(np.clip(src + 1.3 * (src > 4.4) - 0.1 * below, 1.2, 8.8), 2))
    A.put(wet & stone & (below > 2) & (vn(XX * 0.22, YY, 1.1, 47) > 0.70), 'or_smith_river', 4.5)
    # the near bank: a dark cut edge, then fresh grass that deepens toward us
    tip = curve(P['bank'], YY) + 1.2 * (vn(0 * YY, YY, 1.7, 43) - 0.5)
    e = XX - np.round(tip)
    land = (e >= 0) & (YY >= P['bank'][0][0])
    edge = land & (e < 1 + (YY > 55)) & (YY > 51)
    B.put(land, 'or_meadow', whole(np.clip(7.4 - 0.22 * (YY - 46) + 2.6 * (vn(XX + 0.6 * YY, YY * 0.7, 2.2, 44) - 0.5), 2, 9), 2))
    B.put(edge, 'or_fir', 2.4)
    for i, (x, y, tall) in enumerate(P['blades']):              # bunchgrass, its tips turning gold
        for q in range(tall):
            B.dot(x + (q + i) // 3 % 2, y - q, 'or_meadow', 3.0 + 4.6 * q / (tall - 1))
            B.dot(x + 2 + q // 2, y - q, 'or_meadow', 2.4 + 4.0 * q / (tall - 1))
    for i, q in enumerate(P['sage']):
        tuft(B, *q[:4], 'or_smith_sage', q[4], 70 + i, 0.6)
    juniper(E, P['juniper'])
    uncross(A, 10)
    uncross(B, 10)
    _STILL[art] = A, B, E, wet & ~land
    return _STILL[art]


# ---- the climber and the partner, by hand, seen from behind and a little from the right
CLIMBER = {
    'reach': ['...s.', '.hhj.', '.nhj.', '.jjj.', 'sjj..', '.ppp.', 'k..k.'],
    'step': ['s....', 'jhh..', 'jnh..', '.jjj.', '.jjs.', '.ppp.', 'k..k.'],
    'high': ['s....', 'jhh..', 'jnh..', '.jjjs', '.jjp.', '.pp.k', '.k...'],
    'sit': ['..hh.', 's.nh.', '.jjj.', '..jj.', 'kpjj.', '.kpp.'],
    'sit2': ['..hh.', 's.nh.', '.jjj.', 'k.jj.', '.pjj.', 'kpp..'],
}
CLIMBER_INK = dict(h='#FFFFFF', n='#B8BCE4', j='#1C50D8', s='#8A4A3C', p='#2A1C48', k='#2A1C48')
PARTNER = ['.hh', '.nh', 'scc', '.cc', '.tt', '.t.']
PARTNER_INK = dict(h='#1E9C98', n='#12606C', c='#B8205C', s='#8A4A3C', t='#2A1C48')


def climb():
    """The climber's loop: (rows up, drawing) at each pose. Three moves of four rows, a rest, down on the rope, and quiet."""
    up = [(0, 'reach')] * 3
    for i in range(3):
        a, b = ('high', 'step') if i % 2 == 0 else ('high', 'reach')
        up += [(4 * i + 2, a), (4 * i + 4, b), (4 * i + 4, b)]
    up += [(12, 'sit')] * 4
    up += [(12 - 2 * i, 'sit2' if i % 2 else 'sit') for i in range(1, 7)]
    up += [(0, 'sit')] * 3
    return up + [(0, 'reach')] * (BEATS - len(up))


CLIMB = climb()

# ---- the otter, heading right, in three parts with water between them: a round head, an arched hump of back, the tip of the tail.
# H head, e ear, k eye, m muzzle and throat, l lit edge of the back, b back, t tail, c belly, o paw
OTTER = {
    'swim': ['..........eHH.', 't...lll..HHkHm', '.t.bbbbb.HHmm.'],
    'side': ['..........eHH.', 't...bbb..HHkHm', '.t.bcccc.HHmm.'],
    'belly': ['...o..o....mm.', '...cccc..HHkmH', '.tbcccccb.HHH.'],
}
OTTER_INK = dict(H='#643832', e='#A06A50', k='#140C1C', m='#E0AE84', l='#9A643F', b='#4E2A2E', t='#4E2A2E', c='#F4D8AC', o='#42242C')


def swim():
    """Both otters at each pose, as (column of the nose, drawing). The first swims on, rolls over and goes behind the near bank; only once the second is wholly in
    the picture does the first begin to hide, and the second reaches the first one's place as the loop ends."""
    first = [26, 27, 28, 28, 28, 28, 28, 28, 29, 30, 31, 32, 33] + [33 + round(25 * i / 18) for i in range(1, 20)]
    pose = ['swim'] * 3 + ['side'] + ['belly'] * 3 + ['side'] + ['swim'] * 24
    second = [round(np.interp(p, (0, 12, BEATS), (-1, 12, 26))) for p in range(BEATS)]
    return [((x, what), (y, 'swim')) for x, what, y in zip(first, pose, second)]


SWIM = swim()


def wake(x, r, long):
    """The ripples of one otter with its nose at (x, r): two thin broken lines that start at the nose, part behind it and fade; none lies between the parts of
    its body. {(x, row): step of the river's ramp}"""
    out = {}
    for side in (-1, 1):
        for i in range(5 if side < 0 else 2, long):
            q = x + 1 - i, int(round(r + (1.5 + 0.28 * i if side > 0 else -0.8 - 0.28 * i)))
            if (i + (side > 0) * 3) % 7 == 6 or (r - 1 <= q[1] <= r + 1 and q[0] <= x):
                continue
            out[q] = 8.2 - 1.3 * i / long
    return out


def ring(x, r, t):
    """The ripple the roll leaves, t from 0 to 1: two unlike arcs of one flat ellipse, spreading and fading."""
    out = {}
    if 0 < t < 1:
        w, h = 6 + 8 * t, 2.2 + 2.2 * t
        for a in np.linspace(0.2, 2.5, 40):
            out[int(round(x + w * math.cos(a))), int(round(r + h * math.sin(a)))] = 7.6 - 2.6 * t
        for a in np.linspace(3.5, 5.2, 34):
            out[int(round(x + w * math.cos(a))), int(round(r + h * math.sin(a)))] = 7.2 - 2.6 * t
    return out


def frame_at(p, art):
    P = PLAN[art]
    A, B, E, wet = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    light = dict(sparkle(P['glints'], p))
    otters = SWIM[p]
    for x, _ in otters:
        light.update(wake(x, int(round(float(curve(P['otter'], x)))), 20))
    light.update(ring(23, float(curve(P['otter'], 23)), (p - 4) / 12))
    for (x, r), a in light.items():
        if 0 <= x < N and 0 <= r < N and wet[r, x]:
            im[r, x] = colours('or_smith_river', np.array(round(2 * a) / 2))
    for x, what in otters:
        if x > 47:                                          # only the tail's tip would still show
            continue
        rows = OTTER[what]
        figure(im, rows, x - len(rows[0]) + 1, int(round(float(curve(P['otter'], x)))) + 1, OTTER_INK)
    up, what = CLIMB[p]
    xs, ys = zip(*P['rope'])
    foot = P['climb'] - up
    for y in range(ys[0], ys[-1] - 2):
        if not foot - 3 <= y <= foot:                       # it ends at the climber's belt and goes on below the boots
            im[y, int(round(np.interp(y, ys, xs)))] = rgb('#FFF0D0')
    x = int(round(np.interp(foot - 3, ys, xs))) - 3
    figure(im, CLIMBER[what], x, foot, CLIMBER_INK)
    figure(im, PARTNER, P['partner'][0] - 1, P['partner'][1], PARTNER_INK)
    B.lay(im)
    E.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'river')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('or_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = set(CLIMBER_INK.values()) | set(PARTNER_INK.values()) | set(OTTER_INK.values()) | {'#FFF0D0'}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
