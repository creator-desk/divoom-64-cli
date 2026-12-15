"""chattanooga-incline: The Incline.

The picture. A hazy spring day high on Lookout Mountain, looking down across a steep railway. The track runs from the
upper right corner down to the lower left and shrinks as it goes, cut straight through the trees. A small stepped car
stands on it: three compartments like stairs, each with its own window and orange roof, blue below and cream above with
a yellow line, in colours of our own. Redbud and dogwood are in flower beside the track. Far below lies the valley floor
with the river's one wide bend, pale gold and silver, and a small soft town on its far bank.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`). The car rests at its nearest, goes
back down the mountain size by size, waits a moment far below and climbs up to us again. A hawk makes one slow circle
over the valley, and a cloud's shade crosses the fields. Frame 0: the car at its nearest.

The face. The same mountainside moved down 17 rows under a plain hazy sky; nothing at x 10-54 above row 28 moves.

How it is made. TRACK is one small camera in metres: the track's line on the panel points down and to the left, which is
what makes the hill look steep (from straight above the track, downhill points up the panel and it looks level). CARS
holds the car drawn by hand at fourteen sizes, so it keeps clean edges and one set of colours as it moves.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chattanooga-incline'
FRAMES, SPEED = 48, 200
META = {"title": "The Incline", "category": "nature",
        "description": "A small railway car climbs the steep track up Lookout Mountain, with Chattanooga and the "
                       "river's bend far below. #tennessee #railway #pixelart"}
TEXT = ('#06302E', '#581A08')

pk.register_ramps({
    'tn_sky': pk.make_ramp(['#2C6480', '#5496A0', '#8CC0A8', '#BCDAA4', '#E2EAAE', '#FFF2C0']),
    'tn_haze': pk.make_ramp(['#1C4E5E', '#34767A', '#5A9C88', '#8ABE94', '#BAD8A2', '#E6ECBA']),
    'tn_moss': pk.make_ramp(['#0C2E38', '#1C5240', '#447C34', '#82A834', '#C0CC4C', '#F2EC94']),
    'tn_leaf': pk.make_ramp(['#0A3440', '#12604E', '#2E9252', '#6EBE54', '#B2DE70', '#EAF6B0']),
    'tn_stone': pk.make_ramp(['#1A2242', '#2E3C66', '#486890', '#6E9E9C', '#ACBC88', '#F0E0AC']),
    'tn_petal': pk.make_ramp(['#4A4C92', '#7C82C0', '#AAB6DC', '#D2DEF0', '#F0F2DA', '#FFFAE4']),
    'tn_rust': pk.make_ramp(['#3A1238', '#7A1E34', '#C03A28', '#EE6A30', '#FFA45C', '#FFDCA4']),
    'tn_lamp': pk.make_ramp(['#3E1A48', '#8A3040', '#D4602C', '#F89C34', '#FFCE6C', '#FFF2C6']),
    'tn_timber': pk.make_ramp(['#2C1A38', '#5A3038', '#8E5638', '#BE8448', '#E2B470', '#FAE2AC']),
    # redbud blossom: plum shade (0-3), magenta rose (4-6), pale pink (7-10)
    'tn_incline_redbud': pk.make_ramp(['#4A2450', '#8A3470', '#C8548E', '#EE86AC', '#FFBCC8', '#FFE4DC']),
    # the car's painted panels: deep blue (0-3), cornflower (4-6), pale blue (7-10)
    'tn_incline_blue': pk.make_ramp(['#141E58', '#20409A', '#2C70D0', '#54A4EC', '#9CD4F6', '#E0F4F8']),
    # the valley floor in haze: woods (0-3), spring pasture (4-7), far sunlit haze (8-10)
    'tn_incline_floor': pk.make_ramp(['#2C6A58', '#4E8C5C', '#7CB06C', '#A8C87C', '#CCDC98', '#E8EEC0']),
    # the river in soft sun: bank shade (0-3), blue-green silver (4-6), pale gold (7-10)
    'tn_incline_river': pk.make_ramp(['#2C6C7C', '#4E9CB0', '#8CCCD0', '#CCECDC', '#FFF2BC', '#FFFADC']),
})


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade can be laid on
    afterwards along each material's own ramp and never turn grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lay(self, im, lift=None, only=None):
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 2))[on]


# ---- the view: metres, seen from the mountainside beside the track

TRACK = dict(f=41.0, m=1.27, a=10.2, s=13.6, hz=9.0, cx=5.0)      # one mountainside; each version moves it whole
PLAN = {
    True: dict(dx=0, dy=0, hz=9, seed=3, sky=[(0, 4.6), (5, 5.9), (10, 7.0)], rise=1.0, bloom=[(30, 43, 'small', 0), (52, 35, 'redbud', 1), (42, 49, 'dogwood', 0), (19, 56, 'small', 1), (32, 55, 'redbud', 0),
                     (56, 54, 'redbud', 0), (24, 51, 'sprig', 0)],
               hawk=(10, 41, 6.5, 3.5),
               sizes=(0, 0.5, 1, 1.5, 2, 3, 4, 5, 6, 7, 8)),
    False: dict(dx=1, dy=17, hz=28, seed=5, sky=[(0, 3.1), (10, 3.8), (24, 5.1), (30, 6.1)], rise=0.7, bloom=[(54, 51, 'redbud', 0), (43, 57, 'dogwood', 1), (33, 59, 'small', 0)],
                hawk=(9, 55, 5.5, 2.4),
                sizes=(1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5)),
}
for _p in PLAN.values():
    _p.update({k: v for k, v in TRACK.items() if k != 'hz'}, thz=TRACK['hz'] + _p['dy'], tcx=TRACK['cx'] + _p['dx'])
S = 6
SX, SY = (np.arange(N * S) + 0.5) / S - 0.5, (np.arange(N * S) + 0.5) / S - 0.5


def track_at(P, side, z):
    """Panel column and row of a point of the track's bed, side metres right of its middle and z metres ahead."""
    return P['tcx'] + P['f'] * (P['s'] + side) / z, P['thz'] + P['f'] * (P['m'] - P['a'] / z)


def track_row(P, side, col):
    """The row where a line along the track, side metres from its middle, crosses a column."""
    return P['thz'] + P['f'] * P['m'] - P['a'] / (P['s'] + side) * (col - P['tcx'])


# The car, drawn by hand at each size it has on its way: {size: (column and row of its top left corner on the art
# version, rows of letters)}. Each size is 1.15 times smaller than the one a whole number before it.
# o, O, R, r: the roof and its eaves; C, c: cream frames; G, g: glass; h, s: a passenger's hair and face;
# B, b: blue panels; y, Y: the yellow line; k: the frame below.
CARS = {
    0: (30, 17, [
        '..........ooooooo',
        '.........OOORRRrrrrrrrr',
        '.........RRRCCCcccccccc',
        '.........CCCGGCcggggggc',
        '.........CGGGGCcghggggc',
        '.........CGhGGCcgsgghgc',
        '....oooooCGsGGCcggggsgc',
        '....OOOOOCGGCCCcccccccc',
        '....OORRRCCCBBBbbbbbbbb',
        '....RRCCCBBBBByYYYYYYYY',
        'ooooCCGGCBBBBykkkkkkkk',
        'OoooCGhGCBByyk',
        'OOOOCGsGCBykk',
        'OORRCGCCCyk',
        'RRGGCCBBBk',
        'CGGGBBByk',
        'CGGGBByk',
        'CGCCyyk',
        'CCBBkk',
        'BBBk',
        'BBk',
        'Bk',
        'k',
    ]),
    0.5: (29, 19, [
        '........ooooooo',
        '........OOOOOooooo',
        '........OORRRrrrrrrrr',
        '........RRCCCcccccccc',
        '........CCGGCcggggggc',
        '........CGGGCcghggggc',
        '...oooooCGhGCcgsgghgc',
        '...OOOOOCGsGCcggggsgc',
        '...OORRRCGCCCcccccccc',
        '...RRGGCCCBBBYYYYYYYY',
        'oooCGGGCBBBykkkkkkkk',
        'OooCGGGCBByk',
        'OOOCGCCCByk',
        'ORRCCBBByk',
        'RGGBBBBBk',
        'CGGBBBBk',
        'CGGBBkk',
        'CCCBk',
        'CBBk',
        'BBk',
        'Bk',
        'k',
    ]),
    1: (28, 21, [
        '.......ooooooo',
        '.......OOOOOooooo',
        '.......OORRRrrrrrrr',
        '.......RRCCCccccccc',
        '.......CCGGCcgggggc',
        '...ooooCGGGCcghgggc',
        '...OoooCGGGCcgsgggc',
        '...OOOOCGCCCccccccc',
        '...OORRCCBBBbbbbbbb',
        'oooRRGGBBBByYYYYYYY',
        'OooCGGGBBBykkkkkkk',
        'OOOCGGGBByk',
        'ORRCGCCByk',
        'RGGCCBByk',
        'CGGBBBkk',
        'CGGBBk',
        'CCCBk',
        'CBBk',
        'BBk',
        'kk',
    ]),
    1.5: (27, 24, [
        '......ooooooo',
        '......OOOOOoooo',
        '......OORRRrrrrrr',
        '......RRCCCcccccc',
        '...oooCCGGCcggggc',
        '...OooCGGGCcggggc',
        '...OOOCGGGCcggggc',
        '...ORRCGCCCbbbbbb',
        'oooRGGCCBBBYYYYYY',
        'OooCGGBBBykkkkkk',
        'OOOCGGByyk',
        'ORRCCCykk',
        'RGGCBBk',
        'CGGBBk',
        'CCCBk',
        'CBBk',
        'Bkk',
        'k',
    ]),
    2: (26, 25, [
        '.....ooooooo',
        '.....Oooooooo',
        '.....OOOOoooooo',
        '.....OORRrrrrrrr',
        '.....RRGGcgggggc',
        '..oooCGGGcgggggc',
        '..OooCGGGcgggggc',
        '..OOOCGCCccccccc',
        'ooORRCCBBbbbbbbb',
        'OoRGGBBByYYYYYYY',
        'OOCGGBBBkkkkkkk',
        'ORCGGBBk',
        'RGCCCBk',
        'CGCBBk',
        'CCBBk',
        'CBkk',
        'Bk',
        'k',
    ]),
    2.5: (25, 28, [
        '.....oooooo',
        '.....Ooooooo',
        '.....OOOooooo',
        '..oooORRrrrrrr',
        '..OooRGGcggggc',
        '..OOOCGGcggggc',
        'ooORRCGGcggggc',
        'OoRGGCCCbbbbbb',
        'OOCGGCByYYYYYY',
        'OGCCCBBkkkkkk',
        'CGCBBBk',
        'CCBBBk',
        'CBBkk',
        'BBk',
        'Bk',
        'k',
    ]),
    3: (24, 30, [
        '....oooooo',
        '....Ooooooo',
        '....OOOooooo',
        '..ooORRrrrrrr',
        '..OoRGGcggggc',
        '..OOCGGcggggc',
        'ooORCGGcggggc',
        'OoRGCCCbbbbbb',
        'OOCGCBBkkkkk',
        'CGCCBBk',
        'CGCBkk',
        'CCBk',
        'BBk',
        'Bk',
        'k',
    ]),
    3.5: (23, 32, [
        '....ooooo',
        '....Oooooo',
        '..oooOOoooo',
        '..OoORRrrrrr',
        '..OORGBcgggc',
        'ooOGCGBcgggc',
        'OoCGCCCccccc',
        'OOCCCBBbbbbb',
        'CGCBBkkkkkk',
        'CGBBk',
        'CCBk',
        'BBk',
        'Bk',
        'k',
    ]),
    4: (22, 33, [
        '....ooooo',
        '....Ooooo',
        '....OOoooo',
        '..ooORrrrrr',
        '..OoRBcgggc',
        'ooOOCBcgggc',
        'OoCGCCccccc',
        'OOCGCBbbbbb',
        'CGCCBkkkkk',
        'CGBBk',
        'CCBk',
        'BBk',
        'kk',
    ]),
    4.5: (21, 35, [
        '...ooooo',
        '...Ooooo',
        '..ooOoooo',
        '..oOBcgggc',
        'ooOCBcgggc',
        'OoGCCccccc',
        'OOGCBbbbbb',
        'CGCBBbbbbb',
        'CGBBkkkkk',
        'CCBk',
        'Bkk',
        'k',
    ]),
    5: (20, 37, [
        '...oooo',
        '..oooooo',
        '..oOOooo',
        'ooOCBcggc',
        'OoGCBcggc',
        'OOGCCcccc',
        'CGCBBbbbb',
        'CGBBkkkk',
        'BBkk',
        'Bk',
        'k',
    ]),
    6: (19, 39, [
        '..ooo',
        '..oooo',
        '.oOooo',
        '.oBcggc',
        'oOBcggc',
        'OGBbbbb',
        'GGBbbbb',
        'GBkkkk',
        'Bk',
        'k',
    ]),
    7: (17, 43, [
        '..ooo',
        '.oOooo',
        'oOBcgg',
        'OGBcgg',
        'GBBbbb',
        'BBkkk',
        'Bk',
        'k',
    ]),
    8: (16, 45, [
        '.ooo',
        '.Oooo',
        'oBcgg',
        'OBbbb',
        'GBbbb',
        'kkkk',
    ]),
}
INK = {'o': ('tn_rust', 6.0), 'O': ('tn_rust', 7.0), 'R': ('tn_rust', 5.0), 'r': ('tn_rust', 4.4),
       'G': ('tn_incline_blue', 2.4), 'g': ('tn_incline_blue', 1.6), 'C': ('tn_petal', 9.4), 'c': ('tn_petal', 7.6),
       'B': ('tn_incline_blue', 6.0), 'b': ('tn_incline_blue', 4.6), 'k': ('tn_stone', 0.6),
       'y': ('tn_lamp', 8.0), 'Y': ('tn_lamp', 7.0), 'h': ('tn_timber', 2.0), 's': ('tn_timber', 7.6)}


def car(T, P, size):
    x, y, rows = CARS[size]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(x + P['dx'] + i, y + P['dy'] + j, *INK[ch])


def track(T, P):
    """Bed, sleepers toned into level bands that widen toward us, two rails and the cable between them."""
    up = (P['thz'] + P['f'] * P['m'] - YY) / P['f']
    z = P['a'] / np.maximum(1e-3, up)
    on = (up > 0.02) & (z > 3) & (z < 75)
    across = (XX - P['tcx']) * z / P['f'] - P['s']
    T.put(on & (np.abs(across) < 2.9), 'tn_moss', 6.0)
    bed = on & (np.abs(across) < 2.1)
    T.put(bed, 'tn_timber', 5.0)
    T.put(bed & ((z / 1.5) % 1 < 0.5) & (z < 40), 'tn_timber', 3.6)
    for side, name, step in ((0, 'tn_timber', 2.0), (-1.15, 'tn_stone', 9.0), (1.15, 'tn_stone', 8.0)):
        for y in range(N):                              # each row takes the run the line crosses there, so it never breaks
            q = (P['thz'] + P['f'] * P['m'] - np.array([y - 0.5, y + 0.5])) * (P['s'] + side) / P['a'] + P['tcx']
            if side == 0 and q[1] < P['tcx'] + 20 or q[1] < P['tcx'] + 8:
                continue
            for x in range(int(math.floor(q[1] + 0.5)), max(int(math.floor(q[1] + 0.5)) + 1, int(math.floor(q[0] + 0.5)))):
                T.dot(x, y, name, step)


def crown(T, cx, cy, r, name, step, seed):
    """A round leafy crown: overlapping tufts shaded as one form, sun from high on the left."""
    rnd = np.random.RandomState(seed)
    n = 5 if r < 3 else 9
    tufts = [(0, 0, 0.8)] + [(math.cos(a) * 0.66, math.sin(a) * 0.6, 0.34 + 0.16 * rnd.rand())
                             for a in np.arange(n) * 2 * math.pi / n + rnd.rand()]
    tufts = tufts[:1] + sorted(tufts[1:], key=lambda q: -q[1] - q[0])
    for i, (ux, uy, ur) in enumerate(tufts):
        x, y, q = cx + ux * r, cy + uy * r, ur * r
        on = np.hypot(XX - x, (YY - y) * 1.08) <= q
        whole_form = -((XX - cx) * 0.5 + (YY - cy) * 0.86) / r
        own = -((XX - x) * 0.5 + (YY - y) * 0.86) / max(q, 1)
        T.put(on, name, whole(np.clip(step + 1.9 * whole_form + (1.1 * own if i else 0), 0.8, 9.0)))


KIND = {'l': ('tn_leaf', 4.6), 'm': ('tn_moss', 4.8), 'd': ('tn_leaf', 3.4), 'p': ('tn_incline_redbud', 5.4)}
# blossoming trees, drawn by hand: redbud P, p, q light to shade; dogwood W, w, v light to shade; l, d leaves
BLOOM = {
    'redbud': ['....PP....',
               '..PPpPPp..',
               '.PPPPppPPq',
               'PPpPPPPppq',
               'pPPqppPpqd',
               '.ppPpqqpq.',
               'dqqpqdqq..',
               '..dqdd....'],
    'small': ['..PPp.',
              'PPPpPq',
              'pPqPpq',
              'dqppqd',
              '..qd..'],
    'dogwood': ['...WWw...',
                '.WWlWWWw.',
                'WWwWWlwwv',
                'lwvlwwWvd',
                '.dwwvdvd.',
                '...dd....'],
    'sprig': ['.WWw.',
              'WlWwv',
              'dvwd.'],
}
BLOOM_INK = {'P': ('tn_incline_redbud', 6.6), 'p': ('tn_incline_redbud', 5.2), 'q': ('tn_incline_redbud', 3.6),
             'W': ('tn_petal', 8.4), 'w': ('tn_petal', 7.0), 'v': ('tn_petal', 5.0), 'l': ('tn_leaf', 6.0), 'd': ('tn_leaf', 2.4)}


def forest(T, P, upper):
    """Trees beside the cut, far to near: upper, the tops that show beyond the track; lower, the side nearer us."""
    rnd = np.random.RandomState(P['seed'] + upper)
    trees = []
    if upper:
        z = 120.0
        while z > 5.5:
            x, y = track_at(P, -2.9, z)
            r = P['f'] * (1.35 + 0.6 * rnd.rand()) / z * P['rise']
            q = rnd.rand()
            trees.append((x + r * 0.2, y + r * 0.2, r, 'p' if q < 0.12 and z > 28 else 'l' if q < 0.5 else 'm', 1.0))
            z *= 0.87
    else:
        x0, y0 = P['tcx'], P['thz'] + P['f'] * P['m']
        y = y0 - 40
        while y < N + 6:
            x = -2.0
            while x < N + 4:
                d = math.hypot(max(0, x - x0), y - y0)
                r = min(5.6, 1.35 + 0.085 * d) * (0.85 + 0.35 * rnd.rand())
                cx, cy = x + r * rnd.rand(), y + r * 0.7 * rnd.rand()
                if cy - 0.9 * r > track_row(P, 2.5, cx - 0.35 * r):
                    q = rnd.rand()
                    kind = 'l' if q < 0.45 else 'm' if q < 0.75 else 'd'
                    trees.append((cx, cy, r, kind, 1.0 * ease(1 - d / 24)))
                x += 1.55 * r
            y += 1.5 + 0.075 * max(0, y - y0 + 40)
    for i, (cx, cy, r, kind, lift) in enumerate(sorted(trees, key=lambda t: t[1])):
        if r >= 0.9 and -r < cx < N + r and -r < cy < N + r:
            crown(T, cx, cy, r, KIND[kind][0], KIND[kind][1] + lift, i * 13 + P['seed'])
    if not upper:
        for x, y, kind, flip in P['bloom']:
            for j, row in enumerate(BLOOM[kind]):
                for i, ch in enumerate(row[::-1] if flip else row):
                    if ch != '.':
                        T.dot(x + i, y + j, *BLOOM_INK[ch])


# the river's middle line on the valley floor: (metres right, metres ahead, half its width)
RIVER = [(5200, 4300, 230), (3300, 3700, 210), (2300, 3300, 190), (1300, 2850, 170), (500, 2400, 140), (0, 1900, 120), (-170, 1400, 92),
         (-40, 1040, 78), (330, 860, 64), (900, 760, 60)]
DEEP = 420.0                          # the valley floor, metres below the eye
# the town: blocks (column, width, rows tall, light), their feet on the far bank
TOWN = [(21, 4, 2, 6.8), (25, 2, 3, 7.6), (27, 3, 2, 6.6), (30, 3, 4, 8.0), (33, 3, 3, 7.2), (36, 4, 2, 6.8)]


# woods on the valley floor: (column, rows below the horizon, half width, half height)
WOODS = [(10, 9, 5, 0.9), (20, 7.4, 5, 0.7), (25, 11, 6.5, 1.3), (12, 13, 4, 1.1), (33, 8.4, 4, 0.8), (6, 4.6, 5, 0.6),
         (16, 21, 6, 1.0), (2, 19.5, 4, 0.9), (23, 15.2, 3, 0.8)]


def valley(T, P):
    """The hazy valley: far ridges, soft fields, the river's one bend and a small pale town on its far bank."""
    hz, f, cx = P['hz'], P['f'], 5.0
    drop = np.clip((YY - hz) / 26.0, 0, 1)
    deep = np.sqrt(np.maximum(0, YY - hz))
    fields = vn(XX / 8.0 + 0.10 * YY, deep * 1.7, 1.0, 12)
    s = 6.4 - 2.2 * ease(drop * 1.2) + np.where(fields > 0.62, 0.9, np.where(fields < 0.3, -0.7, 0))
    T.put(YY >= hz, 'tn_incline_floor', whole(s, 2))
    for line, step in (([(0, -3), (12, -1.6), (30, -2.6), (46, -1.0), (64, -2.4)], 7.4),
                       ([(0, -0.4), (14, -1.2), (32, 0.4), (48, 0), (64, -1)], 6.4)):
        T.put((YY >= np.round(hz + curve(line, XX) * (1 if P['thz'] < 20 else 0.5))) & (YY < hz + 1.6), 'tn_haze', step)
    xx, yy = np.meshgrid(SX, SY)
    z = f * DEEP / np.maximum(0.1, yy - hz)
    x = (xx - cx) * z / f
    wet = np.zeros(xx.shape, bool)
    at = np.linspace(0, len(RIVER) - 1, 240)
    idx = range(len(RIVER))
    for a, b, w in zip(*(curve(list(zip(idx, [q[j] for q in RIVER])), at) for j in range(3))):
        wet |= (x - a) ** 2 + (z - b) ** 2 <= w ** 2
    wet &= yy > hz
    cover = wet.reshape(N, S, N, S).mean((1, 3))
    river = cover >= 0.4
    bank = np.roll(river, 1, 0) & ~river
    woods = np.zeros((N, N), bool)
    for x, y, rx, ry in WOODS:
        woods |= ((XX - x - P['dx']) / rx) ** 2 + ((YY - hz - y + 0.9 * (vn(XX, 0 * YY, 1.7, 8) - 0.5)) / ry) ** 2 <= 1
    top = woods & ~np.roll(woods, 1, 0)
    T.put(woods, 'tn_incline_floor', whole(2.8 - 1.2 * drop, 2))
    T.put(top, 'tn_incline_floor', whole(4.0 - 1.4 * drop, 2))
    T.put(bank, 'tn_incline_floor', 2.0)
    T.put(river, 'tn_incline_river', whole(np.where(YY - hz < 8, 6.6, 8.0) - 1.6 * ease((XX - 12) / 16) * (YY - hz >= 8), 2))
    shore = river & ~np.roll(river, -1, 0) & (YY > hz + 8)
    T.put(shore, 'tn_incline_river', 4.6)
    for col, wide, tall, light in TOWN:
        col, foot = col + P['dx'], hz + 5
        for i in range(wide):
            for j in range(tall):
                T.dot(col + i, foot - j, 'tn_petal', light if i == 0 else light - 1.5)
        T.dot(col - 1, foot, 'tn_incline_floor', 3.0)


def still(art):
    """What never moves: (the sky and valley, the mountainside with its track)."""
    P = PLAN[art]
    V, T = Tones(), Tones()
    V.put(YY < N, 'tn_sky', whole(np.interp(YY, [q[0] for q in P['sky']], [q[1] for q in P['sky']]), 2))
    valley(V, P)
    T.put(YY > track_row(P, 0, XX), 'tn_moss', whole(4.0 + 1.4 * (vn(XX, YY, 2.0, 9) > 0.5)))
    forest(T, P, True)
    track(T, P)
    forest(T, P, False)
    return V, T


# the hawk, seen from above as it circles: b body, h pale head, t rust tail, w the dark wings
HAWK = {
    'right': ['ww.....',
              '.www...',
              '..wwbh.',
              '.tbbbb.',
              't..www.',
              '..www..',
              '.ww....'],
    'away': ['w......w.',
             '.ww..hww.',
             '..wwbbw..',
             '...bbb...',
             '...tt....'],
    'near': ['.w......w',
             '.wwt..ww.',
             '..wbbww..',
             '...bbb...',
             '....h....'],
}
HAWK['left'] = [r[::-1] for r in HAWK['right']]
HAWK_INK = {'w': ('tn_timber', 1.4), 'b': ('tn_timber', 2.6), 'h': ('tn_timber', 8.0), 't': ('tn_rust', 5.4)}


def hawk(T, P, p):
    """One slow circle a loop over the valley, a new place every second pose."""
    i = (p // 2) % (BEATS // 2)
    a = 2 * math.pi * i / (BEATS // 2) + math.pi / 2     # from the near side round to the right
    cx, cy, rx, ry = P['hawk']
    x, y = cx - rx * math.cos(a), cy + ry * math.sin(a)
    turn = math.sin(a)
    pose = 'right' if turn > 0.6 else 'left' if turn < -0.6 else 'away' if x > cx else 'near'
    for j, row in enumerate(HAWK[pose]):
        for k, ch in enumerate(row):
            if ch != '.':
                T.dot(round(x) - 3 + k, round(y) - 2 + j, *HAWK_INK[ch])


def cloud(P, p):
    """A cloud's shade on the valley floor, in ramp steps: it comes in from the left and goes out behind the mountain."""
    cx, cy = -15 + 2 * p, P['hz'] + 15
    d = np.minimum(np.hypot((XX - cx + 0.5 * (YY - cy)) / 10.5, (YY - cy) / 5.5),
                   np.hypot((XX - cx - 7 + 0.5 * (YY - cy)) / 7.5, (YY - cy + 4) / 3.6))
    return -1.3 * ease((1.15 - d) / 0.35)


def size_at(p, sizes):
    """The car's size at pose p: it rests at its nearest, goes down size by size, waits below and climbs back."""
    n = len(sizes) - 1
    wait = 3
    rest = BEATS - 2 * n - wait + 1                     # poses at the nearest place, the last of them before the loop's join
    first = rest - 2
    if p < first:
        return sizes[0]
    if p < first + n:
        return sizes[p - first + 1]
    if p < first + n + wait - 1:
        return sizes[n]
    return sizes[max(0, n - 1 - (p - first - n - wait + 1))]


_STILL = {}


def frame_at(p, art):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    base, land = _STILL[art]
    im = np.zeros((N, N, 3))
    base.lay(im, cloud(P, p) * (YY >= P['hz'] + 3))
    land.lay(im)
    F = Tones()
    hawk(F, P, p)
    car(F, P, size_at(p, P['sizes']))
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'incline')


if __name__ == '__main__':
    skies = {'haze': [(y, pk.shade('tn_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
