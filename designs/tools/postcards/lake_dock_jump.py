"""lake-dock-jump: children take turns leaping off a wooden dock into a clear lake at golden hour, for the Maine series on a 64x64 LED panel.

The picture. A level dock of plain planks comes in from the right on evenly spaced posts. A child hangs at the top of a leap off its end, knees up and arms flung wide, against the dark spruces of the far shore; a second waits on
the dock, bouncing, and a third climbs the ladder, dripping. A grown-up sits on the edge with feet in the water, two striped towels hang over the rail, and stones show through the shallows. Birches and a small camp stand
on the shore before low blue hills and a low sun; a loon rests far off at the left, and honey light lies on the lake in broken level bars.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Each of the three children makes one whole round (ROUND): leap, cannonball, splash, up laughing, a few strokes to the ladder, up it, along the dock,
a bounce, a run and off again. They are 9, 9 and 14 poses apart (AHEAD), so three leaps follow one another, then the lake calms while all three climb out, and every child ends exactly where it began. No child comes down until the
one before has swum clear, and nobody steps up from the ladder until the runner has gone.

The face. The lake lies seven rows lower and the leap is a little lower, under plain sky. Nothing at x 10-54 above row 28 changes.

Helpers to reuse: KIDS with LOOKS (three children of 13 to 14 px in fourteen poses), ROUND with AHEAD (several unlike figures sharing one round, which always closes), splash, dock, rail with TOWELS, ladder, ADULT, stones."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lake-dock-jump'
FRAMES, SPEED = 48, 200
META = {"title": "Off the Dock", "category": "nature",
        "description": "At golden hour three children take turns leaping off a wooden dock into a clear Maine lake, with towels on the rail and a loon well out of the way. #maine #lake #pixelart"}
TEXT = ('#0C2450', '#5C0A2A')          # the series' dark pair, for pale skies: a clock in deep sea blue and a date in lobster red

# the series' ramps used here, from the opener (lobster_boat_dawn.py): shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # golden-hour sky: blue (0-1), periwinkle (2-3), rose cream (4-5), apricot (6-7), gold (8), pale gold (9-10)
    'me_golden': pk.make_ramp(['#4C80CC', '#94ACE2', '#E6C4D2', '#FFC298', '#FFD676', '#FFF0AE']),
    # foam and spray: blue shade (0-2), pale blue (3-4), pale aqua (5-6), white (7-10)
    'me_foam': pk.make_ramp(['#4A7CB0', '#7CAED0', '#ACD4E4', '#D4ECF0', '#F4F8F4', '#FFFFFA']),
    # spruce: ink blue (0-1), blue spruce (2-3), spruce green (4-5), light green (6-7), sunlit tips (8-10)
    'me_spruce': pk.make_ramp(['#071A34', '#0C3244', '#14504C', '#2C7650', '#74A85C', '#DCDC90']),
    # birch and maple leaf: blue shade (0-1), deep green (2-3), leaf green (4-5), yellow green (6-7), sunlit (8-10)
    'me_leaf': pk.make_ramp(['#0C3A4C', '#1A6C58', '#44A048', '#94CC4C', '#DCEA74', '#FFFAC0']),
    # ripe blueberries, and denim or any blue cloth: ink (0-1), deep blue (2-3), blue (4-5), powder blue (6-8), bloom (9-10)
    'me_berry': pk.make_ramp(['#161C4A', '#2A3A80', '#4860B4', '#7C94D6', '#B4C8EE', '#EEF0FA']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'me_wood': pk.make_ramp(['#2A1C44', '#5C3852', '#94624E', '#C8945C', '#F0C88C', '#FFEECA']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-5), lilac white (6-7), warm white (8-10)
    'me_white': pk.make_ramp(['#3E5CA0', '#6E90C8', '#A4BEE4', '#D2DCF0', '#FFF0DC', '#FFFEF6']),
    # red and coral paint: wine (0-1), dark red (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'me_red': pk.make_ramp(['#3A0E34', '#7C1A3C', '#C42C34', '#F0543E', '#FF9A78', '#FFDCC0']),
    # teal paint of boats and buoys, and green cloth: navy (0-1), deep teal (2-3), teal (4-5), aqua (6-7), pale (8-10)
    'me_teal': pk.make_ramp(['#0A2444', '#0E4C66', '#127C84', '#36AEA4', '#8CDCC8', '#E8FAEC']),
    # oilskins, orange and yellow paint, yellow trap wire, warm cloth: wine (0-1), rust (2-3), orange (4-5), amber (6), yellow (7-8), pale (9-10)
    'me_oilskin': pk.make_ramp(['#4E1A3A', '#A83428', '#EE6A1C', '#FFA81C', '#FFDC48', '#FFF6B0']),
    # lamps and lit windows, and whatever stands in lamplight: night blue (0-1), plum (2), brick rose (3-4), orange (5-6), butter (7-8), cream (9-10)
    'me_lamp': pk.make_ramp(['#1C2258', '#5A3068', '#BC5850', '#FF9C38', '#FFD66C', '#FFF6D0']),
    # sail canvas: violet shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), white (9-10)
    'me_canvas': pk.make_ramp(['#5A5C96', '#8C88B8', '#C4B4CC', '#EED2C4', '#FFEACC', '#FFFBEE']),
    # moose, beaver, dark fur and hair: ink (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'me_moose': pk.make_ramp(['#1A1230', '#3E2438', '#6E4440', '#A46E4E', '#D6A678', '#FAE0B8']),
    # gull and loon, black and white: black (0-1), slate (2-4), back of a gull (5-6), pale grey (7-8), white (9-10)
    'me_gull': pk.make_ramp(['#0A1024', '#2A3450', '#5C6C90', '#98A8C8', '#D4DCEA', '#FFFFFA']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'me_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # clear lake at golden hour: deep blue-green (0-2), lake blue (3-4), teal (5-6), clear aqua (7-8), pale shine (9-10)
    'me_dock_lake': pk.make_ramp(['#0A2C4C', '#10507A', '#1C7C9C', '#3CA8AC', '#86D0BC', '#E6F2CC']),
    # golden light on that water: violet blue (0-1), mauve (2-3), rose (4-5), apricot (6-7), honey (8), pale gold (9-10)
    'me_dock_gold': pk.make_ramp(['#3C62A0', '#9078A8', '#DC8C8C', '#FFAC6C', '#FFCC6C', '#FFEEA8']),
    # stones under clear water: deep teal (0-2), green brown (3-5), tan (6-8), pale (9-10)
    'me_dock_stone': pk.make_ramp(['#14507A', '#386E8C', '#708C9C', '#A8A8A0', '#D8C6A4', '#F8E8C4']),
    # low blue hills: blue (0-3), violet (4-6), rose (7-10)
    'me_dock_hill': pk.make_ramp(['#3C5C9C', '#5A76B4', '#8490C8', '#B4A4CC', '#E0B4BC', '#FFCCA8']),
})
FINE = ('me_golden',)                  # laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='me_sunrise'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the picture: rows and columns of the two versions

PLAN = {
    True: dict(sky=[(0, 0.75), (8, 2.5), (15, 4.5), (21, 6.6), (27, 8.8)], shore=31, deck=44, pool=53, sun=(57, 22), leap=1.34),
    False: dict(sky=[(0, 1.2), (12, 2.4), (22, 4.0), (28, 6.0), (36, 8.6)], shore=38, deck=51, pool=59, sun=(59, 30), leap=1.0),
}
END = 25                               # the dock's end column


# spruces: (column, height, half width, tone), far ones first
SPRUCES = [(1, 14, 4, -1), (6, 18, 4, -1), (12, 15, 4, -1), (17, 19, 4, -1), (23, 15, 4, -1), (28, 11, 3, -1), (33, 8, 3, -1),
           (-1, 18, 4, 0), (4, 12, 4, 0), (9, 21, 5, 0), (15, 13, 4, 0), (20, 16, 4, 0), (25, 11, 4, 0), (31, 7, 3, 0), (37, 6, 2, 0)]


def hills(T, P):
    foot = P['shore']
    for pts, step in (([(20, 5), (34, 8), (43, 10), (52, 7), (63, 9)], 6.6), ([(26, 3), (38, 5), (48, 4), (56, 6), (63, 5)], 3.6)):
        top = foot - np.round(curve(pts, XX))
        T.put((YY >= top) & (YY < foot) & (XX > 18), 'me_dock_hill', step)


def trees(T, P, art):
    foot = P['shore']
    for x in range(N):                                                              # a low dark thicket along the whole shore
        h = int(round(float(np.interp(x, [0, 10, 26, 36, 44, 63], [9, 10, 7, 4, 3, 2])) + 1.4 * float(vn(x, 0, 2.5, 4)) - 0.7))
        for j in range(h):
            T.dot(x, foot - 1 - j, 'me_spruce', 1.5 if j < h - 1 else 2.5)
    for k, (x, tall, half, tone) in enumerate(SPRUCES):
        tall = tall if art else min(tall, 12 - k % 2 * 2) if 9 < x < 55 else tall
        for j in range(tall):
            for side in (-1, 1):
                part = (j + k + (side > 0)) % 3
                reach = 0 if j < 2 else half * (j / (tall - 1)) ** 0.85 * (0.55, 0.85, 1.15)[part]
                for q in range(int(round(reach)) + 1):
                    s = (2.9 if q == 0 else (4.6 if part == 2 else 3.6) if side > 0 else (2.0 if part == 2 else 1.4)) + tone
                    if side > 0 and q == int(round(reach)) and part == 2 and tone == 0:
                        s = 6.4
                    T.dot(x + side * q, foot - tall + j, 'me_spruce', s - 0.8 * (j > tall - 4))
    sp = T.index('me_spruce')
    for y in range(1, foot):
        for x in range(1, N - 1):
            if T.name[y, x] != sp and sum(T.name[b, a] == sp for a, b in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))) >= 3:
                T.dot(x, y, 'me_spruce', 2.0)


# a small camp: r roof, R its sunny edge, w wall, W sunny wall, d dark door, g lit window, s stone foot
CAMP = ['....R....', '...rrR...', '..rrrrR..', '.rrrrrrR.', 'rrrrrrrrR', '.wwwwwWW.', '.wggwdWW.', '.wggwdWW.', '.sssssss.']
CAMP_INK = dict(r=('me_berry', 2.4), R=('me_berry', 5.4), w=('me_wood', 4.4), W=('me_wood', 7.0), d=('me_wood', 1.0), g=('me_lamp', 8.4), s=('me_wood', 2.0))


def birch(T, x, foot, tall, lean, seed):
    for j in range(int(tall * 0.72)):
        T.dot(x + lean * j / tall, foot - 1 - j, 'me_canvas', 6.4 if (j * 5 + seed) % 7 else 1.6)
    for k, (a, b, r, up) in enumerate(((-2, 0.62, 2.6, 2.2), (2.4, 0.72, 2.6, 2.2), (-0.6, 0.98, 2.8, 2.6))):
        cx, cy = x + lean + a, foot - tall * b - 1
        u, v = (XX - cx) / r, (YY - cy) / up
        d = np.hypot(u, v) + 0.6 * (_hash(XX, YY, seed + k) - 0.5) * (np.hypot(u, v) > 0.5)
        T.put(d < 1, 'me_leaf', whole(4.6 + np.select([0.6 * u - 0.8 * v > 0.4, 0.6 * u - 0.8 * v > -0.3], [2.0, 0.4], -1.4), 1))


def water(T, P, art, p):
    top = P['shore']
    q = YY - top
    s = np.interp(q, [0, 4, 12, 20, N - top], [3.4, 4.0, 3.4, 4.6, 5.4]) + 0.9 * np.where(vn(XX / 9.0, YY / 1.3, 1.0, 3) > 0.62, 1, np.where(vn(XX / 8.0, YY / 1.3, 1.0, 8) > 0.66, -0.9, 0))
    T.put(q >= 0, 'me_dock_lake', whole(s, 2))
    for x in range(N):                                                              # the dark shore upside down, broken toward us
        h = np.interp(x, [0, 11, 16, 26, 36, 44, 63], [4, 4, 8, 7, 4, 2, 2])   # short at the left, where the loon swims on open water
        for j in range(int(h)):
            if float(vn(x / 5.0, j * 1.7, 1.0, 11)) > 0.18 + 0.5 * j / h:
                T.dot(x, top + j, 'me_dock_lake', 1.2 + 0.12 * j)


# hand-laid bars of golden light: (row below the shore, first column, length, step)
FAR_GOLD = [(0, 55, 6, 8.4), (1, 48, 5, 6.8), (2, 57, 7, 9.0), (3, 50, 6, 7.4), (4, 56, 5, 7.8), (5, 47, 4, 6.2), (6, 59, 5, 8.2), (8, 49, 4, 6.4), (10, 57, 6, 7.4), (12, 50, 3, 6.6),
            (5, 24, 5, 5.0), (8, 30, 5, 5.2), (14, 1, 6, 5.6), (13, 8, 5, 5.0)]
NEAR_GOLD = [(-5, 0, 5, 6.0), (-2, 1, 6, 7.0), (0, 0, 4, 7.6), (2, 1, 7, 7.8), (3, 27, 8, 6.6), (5, 53, 11, 8.6), (5, 11, 7, 6.4), (6, 0, 6, 8.2), (6, 38, 8, 7.4), (7, 17, 9, 7.6), (8, 5, 8, 8.4), (8, 58, 6, 9.0), (9, 30, 9, 8.2), (10, 14, 8, 8.6), (10, 46, 9, 8.6)]

def gold(T, marks, row, p):
    for i, (y, x, long, step) in enumerate(marks):
        up = 0.8 * math.sin(2 * math.pi * (p / BEATS + 0.37 * i))
        for q in range(x, x + long):
            if 0 <= q < N and 0 <= row + y < N:
                T.dot(q, row + y, 'me_dock_gold', whole(step + up - (1.2 if q in (x, x + long - 1) else 0), 2))


STONES = [(32, 6, 4), (41, 4, 5), (50, 7, 5), (60, 3, 4), (24, 9, 4), (39, 10, 4), (61, 9, 4)]


def stones(T, P):
    for k, (x, y, r) in enumerate(STONES):
        y += P['pool']
        u, v = (XX - x) / r, (YY - y) / (r * 0.46)
        d = np.hypot(u, v)
        T.put((np.hypot(u, v - 0.7) < 1.1) & (YY > y), 'me_dock_lake', 3.6)
        T.put(d < 1, 'me_dock_stone', whole(np.select([0.5 * u - 0.9 * v > 0.5, 0.5 * u - 0.9 * v > -0.3], [5.6, 4.4], 3.0) + (k % 3) * 0.5, 1))


def dock(T, P):
    d, pool = P['deck'], P['pool']
    for x in range(END, N):                                                         # the shade under it and the posts behind
        for y in range(d + 3, pool + 1):
            if T.names[T.name[y, x]] != 'me_dock_gold' or y < d + 5:
                T.dot(x, y, 'me_dock_lake', 1.0 if y < pool - 1 else 2.0)
    for x in range(END + 1, N, 8):
        for y in range(d + 3, pool + 2):
            for i in range(2):
                T.dot(x + i, y, 'me_wood', (3.0, 5.6)[i] - (1.4 if y >= pool else 0))
        for j, a, long in ((2, 0, 3), (4, 1, 2)):                                   # its broken image
            for i in range(long):
                if x + a + i < N and T.names[T.name[min(63, pool + j), x + a + i]] == 'me_dock_lake':
                    T.dot(x + a + i, pool + j, 'me_dock_lake', 3.0)
    for x in range(END, N):
        seam = (x - END) % 4 == 3
        T.dot(x, d, 'me_wood', 8.6 - 1.0 * seam)
        T.dot(x, d + 1, 'me_wood', 7.4 - 1.6 * seam)
        T.dot(x, d + 2, 'me_wood', 4.6 - 1.8 * seam)
        T.dot(x, d + 3, 'me_wood', 1.6)


RAIL = (52, 63)
# towels over the rail: the first row lies over it; a and b its stripes, A and B in the sun, f the fringe; x: the shorter half behind
TOWELS = [(53, ['aaaA.', 'aaaAx', 'bbbBx', 'aaaAx', 'bbbBx', 'aaaA.', 'aaaA.', 'bbbB.', 'f.f..'], 'me_oilskin', 'me_canvas'),
          (58, ['abaB.', 'abaBx', 'abaBx', 'abaBx', 'abaBx', 'abaBx', 'abaB.', 'aaaA.', 'f.f..'], 'me_teal', 'me_oilskin')]


def rail(T, P):
    d = P['deck']
    for x in (RAIL[0], 62):
        for y in range(d - 10, d):
            T.dot(x, y, 'me_wood', 6.0)
            T.dot(x + 1, y, 'me_wood', 3.4)
    for x in range(RAIL[0], N):
        T.dot(x, d - 10, 'me_wood', 8.2)
        T.dot(x, d - 9, 'me_wood', 3.8)
    for x, rows, a, b in TOWELS:
        T.sprite(rows, x, d - 11 + len(rows) - 0, dict(a=(a, 4.4), A=(a, 6.0), b=(b, 7.2), B=(b, 8.8), x=(a, 2.4), f=(a, 5.2)))


LADDER = 28


def ladder(T, P):
    d, pool = P['deck'], P['pool']
    for y in range(d - 4, pool + 2):
        T.dot(LADDER, y, 'me_wood', 6.4)
        T.dot(LADDER + 5, y, 'me_wood', 8.4)
    for y in range(d + 3, pool + 2, 3):
        for x in range(LADDER + 1, LADDER + 5):
            T.dot(x, y, 'me_wood', 7.0)


LOON = ['....kk..', '....kkbb', '.kdkk...', 'kkkdkkw.', '.kkkkw..']
LOON_INK = dict(k=('me_gull', 0.8), d=('me_gull', 5.4), b=('me_gull', 7.6), w=('me_gull', 9.6))


# ---- the children and the grown-up. h hair, H hair in the sun, s skin, S skin in the sun, z skin in shade, c top, C top in the sun, w shorts, W shorts in the sun, m mouth
KIDS = {
    'top': ['....hhh....', 's..hhhhH..S', '.s.hsssH.S.', '.s.sssss.S.', '..s.smS.S..', '..sscccCS..', '...cccCC...', '....ccC....', '....wwW....', '..sswwWS...', '.ssss.SSS..', '.s.....SS..', '.ss....S...'],
    'rise': ['s...hhh..', '.s.hhhhHS', '.s.sssH.S', '..ssmsSS.', '...cccS..', '...ccC...', '...ccC...', '...wwW...', '..ssWW...', '..s..SS..', '.ss...SS.', '.s.....S.'],
    'tuck': ['...h.hh..', '..hhhhhH.', '..hhhhhH.', '..sssHH..', '..sssScC.', '.ssmscCC.', 'sssscccCC', 'szzzzzcCC', 's.sswwWWC', '.sssswWW.', '.ss.sSS..'],
    'crouch': ['..hhh...', '.hhhhH..', '.sssH..S', '.smsS..S', '..cccS.S', '.cccC.S.', '.wwWW...', '.sssS...', '.ss.SS..', '..s.S...', '.ss.SS..'],
    'run1': ['...hhh.....', '..hhhhH....', '..sssH.....', '..smsS.....', 's..cccS....', 's.ssccCS...', '.s.cccC.S..', '...wwW.S...', '..sssSS....', '.ss..SSS...', '.s.....SS..', '.s.......S.'],
    'run2': ['..hhh...', '.hhhhH..', '.sssH...', '.smsS...', '..cccS..', '..sccCS.', 's.sccC.S', '.swwW.S.', '..ssS...', '..sSSS..', '..s..S..', '.ss.....'],
    'wait': ['..hhh..', '.hhhhH.', '.sssH..', '.smsS..', '.scccS.', '.scccS.', '.sccC.S', 's.ccC.S', 's.wwWS.', '..s.S..', '..s.S..', '..s.S..', '.ss.SS.'],
    'hop': ['...hhh...', '..hhhhH..', 's.sssH..S', 's.smsS..S', 's.ccccS.S', '.s.ccC.S.', '...ccC...', '...ccC...', '...wwW...', '...s.S...', '...s.S...', '..s..S...'],
    'walk': ['..hhh..', '.hhhhH.', '.sssH..', '.smsS..', '.scccS.', '.scccS.', '.sccC.S', 's.ccC.S', 's.wwW.S', '..s.S..', '..s.SS.', '.s...S.', 'ss...S.'],
    'climb1': ['S..hhh...', 'S.hhhhH..', '.ShhhhH.S', '..shhH..S', '..scccS.S', '...ccC.S.', '...ccC...', '...wwW...', '..s..S...', '..s..SS..', '.ss...S..'],
    'climb2': ['...hhh..S', 's.hhhhH.S', 's.hhhhHS.', 's..hhHS..', '.sscccS..', '...ccC...', '...ccC...', '...wwW...', '..ss.S...', '...s.S...', '...s.SS..'],
    'swim1': ['....hhh.', 'ss.hhhhH', '.s.sssH.', '..ssmsSS'],
    'swim2': ['..hhh..SS', '.hhhhHSS.', '.sssH.S..', 's.msSSS..'],
    'pop': ['..hhh..', '.hhhhH.', '.sssSH.', '.smmS..', 's.ccC.S', 'ssccCSS'],
}
LOOKS = [dict(h=('me_moose', 5.0), H=('me_moose', 7.6), s=('me_skin', 7.4), z=('me_skin', 5.6), S=('me_skin', 9.0), c=('me_red', 5.0), C=('me_red', 7.0), w=('me_red', 5.0), W=('me_red', 7.0), m=('me_red', 2.6)),
         dict(h=('me_moose', 1.0), H=('me_moose', 4.6), s=('me_skin', 3.6), z=('me_skin', 2.0), S=('me_skin', 5.4), c=('me_oilskin', 7.4), C=('me_oilskin', 8.8), w=('me_teal', 4.6), W=('me_teal', 6.4), m=('me_white', 9.0)),
         dict(h=('me_moose', 0.4), H=('me_moose', 3.4), s=('me_skin', 5.8), z=('me_skin', 4.2), S=('me_skin', 7.4), c=('me_teal', 7.0), C=('me_teal', 8.8), w=('me_oilskin', 4.4), W=('me_oilskin', 5.8), m=('me_red', 1.4))]


def kid(T, x, foot, pose, look, flip=False, below=None):
    """A child, the sprite's middle column at x, feet on row foot; below: the first row hidden by the water."""
    rows = KIDS[pose]
    if below is not None:
        cut = max(0, foot - below + 1)
        rows, foot = rows[:len(rows) - cut], foot - cut
    T.sprite(rows, x - len(rows[0]) // 2 if rows else x, foot, LOOKS[look], flip=flip)


# the grown-up on the dock's edge: hair, shirt b, shorts w
ADULT = ['..hhh..', '.hhhhH.', '.hsssH.', '..sss..', '..ssS..', '.bbbbB.', 'bbbbbBB', 'bsbbbBS', 'bsbbbBS', '.swwwWS', '.wwwwWW', '.ss.SS.', '.ss.SS.', '.ss.SS.', '.ss.SS.', '.s..S..', '.s..S..', '.s..S..']
WAVING = ['...hhh..', '..hhhhH.', 's.hsssH.', 's..sss..', 's..ssS..', '.bbbbbB.', '..bbbbBB', '..bbbbBS', '..bbbbBS', '..wwwwWS'] + ['.' + row for row in ADULT[10:]]      # she waves to them
ADULT_INK = dict(h=('me_moose', 3.4), H=('me_moose', 6.0), s=('me_skin', 6.4), S=('me_skin', 8.4), b=('me_berry', 5.4), B=('me_berry', 7.6), w=('me_berry', 1.6), W=('me_berry', 3.4))

BEATS = beat(FRAMES - 1) + 1


# one child's whole round in 32 poses: (pose, column, rows above the dock, faces right)
ROUND = [('top', 17, 9, 0), ('top', 17, 9, 0), ('tuck', 16, 7, 0), ('tuck', 15, 1, 0), ('tuck', 15, -5, 0), ('tuck', 15, -12, 0), None, None, None,
         ('pop', 16, 0, 0), ('pop', 16, 0, 1), ('swim1', 20, 0, 1), ('swim2', 25, 0, 1),
         ('climb1', 31, -12, 0), ('climb2', 31, -11, 0), ('climb2', 31, -11, 0), ('climb1', 31, -11, 0), ('climb1', 31, -11, 0), ('climb1', 31, -11, 0), ('climb1', 31, -11, 0), ('climb2', 31, -9, 0), ('climb1', 31, -3, 0),
         ('walk', 36, 0, 1), ('hop', 39, 2, 0), ('wait', 39, 0, 0), ('wait', 39, 0, 0), ('run1', 37, 0, 0), ('run2', 33, 0, 0), ('run1', 29, 0, 0), ('crouch', 27, 0, 0), ('rise', 24, 4, 0), ('rise', 20, 8, 0)]
AHEAD = (0, 14, 23)                    # how far round each child is in frame 0: one at the top of the leap, one on the ladder, one waiting on the dock


# the splash: how far it reaches at each angle from the water, left to right, when fully grown; unlike tongues
REACH = [(0, 8.0), (14, 6.2), (30, 9.4), (44, 6.6), (58, 10.6), (72, 7.0), (88, 9.0), (101, 6.6), (116, 11.0), (130, 6.8), (146, 9.0), (162, 6.0), (180, 7.6)]
REACH_LOW = [(0, 8.0), (14, 6.0), (28, 8.6), (42, 6.0), (54, 7.6), (64, 11.8), (74, 7.2), (88, 7.6), (101, 6.0), (114, 8.4), (126, 6.0), (138, 6.6), (152, 10.4), (165, 5.8), (180, 7.6)]      # on the face, lower in the panel
GROWN = (0.45, 0.68, 0.86, 0.90, 0.80, 0.54, 0.28)

# the first foam, a low ragged collar round a child going in: w bright, f soft, e thin edge
COLLAR = ['.w...........', '.wf..........', 'w.ffw.....fw.', 'effwfwwwwfwwe', '...ffw.wwf...']
COLLAR_INK = dict(w=('me_foam', 9.0), f=('me_foam', 7.4), e=('me_foam', 5.4))


def splash(T, x, y, age):
    """The round splash of a child going in at (x, y), over 7 poses."""
    if not 0 <= age < len(GROWN):
        return
    dx, up = XX - x, y - YY + 0.4
    a, rr = np.degrees(np.arctan2(up, -dx)), np.hypot(dx, up * (0.95 if age < 4 else 1.25))
    reach = np.interp(a, *zip(*(REACH if y < 58 else REACH_LOW))) * GROWN[age] * (0.94 + 0.12 * _hash(XX, YY, 7))
    on = (up >= 0) & (rr < reach)
    u = rr / np.maximum(reach, 0.1)
    s = np.select([u > 0.78, u > 0.45], [9.0, 7.4], 5.4) - 0.5 * (dx < -1) - (0.5 * max(0, age - 3))
    T.put(on, 'me_foam', whole(s, 1))
    for vx, vy in ((-2.0, 4.4), (-0.7, 5.6), (1.2, 5.0), (2.5, 3.7)):
        t = age + 0.8
        h = vy * t - 0.72 * t * t
        if h > 2:
            T.dot(x + vx * t, y - h, 'me_foam', 8.6)


def rings(T, x, y, age):
    """Rings round the place, open at the sides, that widen and fade."""
    for lag in (0, 3):
        t = age - lag
        if not 0 <= t <= 8:
            continue
        a, b = 5.0 + 1.5 * t, 1.6 + 0.5 * t
        for q in range(-int(a), int(a) + 1):
            if abs(q) > 0.84 * a or _hash(float(q + 30), float(lag), 5) < 0.11 * t:
                continue
            for side in (-1, 1):
                r, c = int(math.floor(y + side * b * math.sqrt(1 - (q / a) ** 2) + 0.5)), x + q
                if 0 <= c < N and 0 <= r < N and T.names[T.name[r, c]] == 'me_dock_lake':
                    T.dot(c, r, 'me_dock_lake', min(9, whole(T.step[r, c] + 3.6 * (1 - t / 10.0) * (1 if side > 0 else 0.7), 2)))


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    d, pool = P['deck'], P['pool']
    sx, sy = P['sun']
    sky(T, P['sky'], glow=(sx, sy, 16, 1.4, 0.6), ramp='me_golden')
    T.put(np.hypot(XX - sx, YY - sy) < 3.4, 'me_golden', 10)
    T.put(np.hypot(XX - sx, YY - sy) < 2.6, 'me_lamp', 10)
    hills(T, P)
    trees(T, P, art)
    T.sprite(CAMP, 40, P['shore'] - 1, CAMP_INK)
    birch(T, 30, P['shore'], 12 if art else 9, -1, 5)
    birch(T, 35, P['shore'], 9 if art else 7, 1, 9)
    water(T, P, art, p)
    gold(T, FAR_GOLD, P['shore'], p)
    stones(T, P)
    gold(T, NEAR_GOLD, P['pool'], p)
    T.sprite(LOON, 2, P['shore'] + 9, LOON_INK)
    for y, a, b in ((10, 3, 8), (11, 4, 5), (11, 6, 8)):                            # its short dark reflection
        for x in range(a, b):
            T.dot(x, P['shore'] + y, 'me_dock_lake', 1.4)
    at = [(p + a) % BEATS for a in AHEAD]
    for a in at:
        rings(T, 15, pool + 1, a - 6)
    dock(T, P)
    rail(T, P)
    ladder(T, P)
    for look, a in sorted(enumerate(at), key=lambda i: i[1] < 13):                  # those in the water and in the air go in front
        now = ROUND[a]
        splash(T, 15, pool + 1, a - 5 if a > 5 else -1)
        if a == 5:
            T.sprite(COLLAR, 9, pool + 2, COLLAR_INK)
        if now:
            pose, x, up, flip = now
            up = int(round(up * P['leap'])) if up > 2 else up                        # the leap is higher in the art version
            if pose in ('pop', 'swim1', 'swim2'):
                kid(T, x, pool + (1 if a % 2 else 0), pose, look, flip)
            else:
                kid(T, x, d - up, pose, look, flip, below=pool + 1)
        if 14 <= a <= 21:                                                           # water runs off the one on the ladder
            for q, y in ((-2, 0), (1, 3)):
                y = d - now[2] + 1 + (y + 2 * a) % 6
                if y < pool:
                    T.dot(31 + q, y, 'me_foam', 5.0)
    wave = 25 <= p <= 29
    T.sprite(WAVING if wave else ADULT, 42 if wave else 43, d + 8, ADULT_INK)
    for x in (43, 44, 46, 47, 49, 50):                                              # the water round the feet
        T.dot(x, pool, 'me_dock_lake', 7.6)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lake')


if __name__ == '__main__':
    skies = {'golden': [(y, pk.shade('me_golden', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
