"""emerald-bay-tahoe: Emerald Bay on Lake Tahoe, in the California series.

The picture. A clear late afternoon from the granite above the head of the bay. Two wooded arms of land close in on a narrow mouth, with
the wide blue lake and a low blue range with the last snow beyond it. In the middle lies one small island of granite and pines.
The water is the subject: pale jade over sand near us, then turquoise, clear green and deep blue in broad bands that follow the
shore. Round boulders lie on the bottom in the shallows, softer and greener than the dry granite boulders in front. The
cinnamon trunk of a Jeffrey pine stands at the right with its sunny side gold.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: a lone paddleboarder is over the shallows.
She paddles across to the left, her shadow running over the pale bottom below her and her wake opening and closing behind; she
passes out at the left, the bay lies empty for a moment, and she comes out again from behind the pine. Meanwhile one patch of
wind ripples crosses the deep water, and an osprey flies over the bay once.

The face. The horizon lies lower, so that the clock and the date sit on plain sky. The pine stands in the right side column and
the wooded slope rises in the left one. Nothing at x 10-54 above row 28 changes.

Helpers to copy:
- Shore: the bay's plan. Its shores are laid by hand on the panel, carried back to the water's plane, and the water's tone comes from the
  true distance to the nearest shore, so the bands keep the right perspective; `deeps` gives each shore its own slope.
- woods: a slope of small overlapping pines, far ones first. sunk: boulders under water with their shade on the sand.
- trunk: one near pine trunk in long plates. tufts: its needles. ISLAND, PADDLER and OSPREY: sprites.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'emerald-bay-tahoe'
FRAMES, SPEED = 48, 200
META = {"title": "Emerald Bay", "category": "nature",
        "description": "A lone paddleboarder crosses the clear green shallows of Emerald Bay on Lake Tahoe, her shadow gliding over the boulders "
                       "below, with a small wooded island behind. #laketahoe #california #pixelart"}
TEXT = ('#2C1660', '#581E08')         # the series' day pair, dark on pale
TEXT_MIN_LUMA = 0.34

pk.register_ramps({
    # from the opener: granite, pine and bark
    'ca_granite': pk.make_ramp(['#28244E', '#474680', '#7A7C9E', '#B0A8B0', '#EEC288', '#FFE4AC']),
    'ca_pine': pk.make_ramp(['#0C1A3C', '#10324A', '#1A5048', '#3E7446', '#8EA048', '#F0D47C']),
    'ca_bark': pk.make_ramp(['#2A1238', '#5A2438', '#93402E', '#C46C3C', '#EAA468', '#FFE0A8']),
    # a clear afternoon: mountain blue (0-2), soft blue (3-6), cream low down (8-10); safe behind the day pair from step 1
    'ca_emerald_sky': pk.make_ramp(['#64A2DC', '#86BAE6', '#A6CEEC', '#C8E0EA', '#ECECD4', '#FFF0C4']),
    # the bay by depth: deep blue (0-2), blue-green (3-4), emerald (5-6), jade (7-8), pale sand under clear water (9-10)
    'ca_emerald_bay': pk.make_ramp(['#14387E', '#125C9C', '#0C8C9C', '#1CB48E', '#78D8A8', '#DCF2C6']),
    # boulders under water: teal shade (0-2), green (3-5), pale jade (6-8), sunlit (9-10)
    'ca_emerald_stone': pk.make_ramp(['#125A6C', '#1C7C78', '#3C9C80', '#74BC94', '#AAD8AC', '#DCEEC4']),
    # the far range in haze: blue (0-4), pale blue (5-7), snow (8-10)
    'ca_emerald_far': pk.make_ramp(['#3E66A4', '#567EB4', '#7698C4', '#9CB8D6', '#DCE6EC', '#FFF6E4']),
})
FINE = ('ca_emerald_sky',)            # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.90, -0.44)                  # toward the sun: low on the left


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


def boulders(T, rocks, ramp='ca_sandstone', light=0.0):
    """Rounded boulders, far ones first: (x, row of the middle, half width, half height, lean, step). Each is one smooth solid
    lit from the sun's side, its tones rounded to whole steps, with one slanting crack."""
    for i, (cx, cy, rx, ry, lean, step) in enumerate(rocks):
        x, y = (XX - cx - lean * (YY - cy)) / rx, (YY - cy) / ry
        r = np.abs(x) ** 2.6 + np.abs(y) ** 2.4
        on = r <= 1
        nz = np.sqrt(np.clip(1 - r, 0, 1))
        s = step + light + 2.6 * (x * SUN[0] + y * SUN[1]) + 1.2 * (nz - 0.5) + 0.7 * (vn(XX, YY, 2.6, 40 + i) - 0.5)
        T.put(on, ramp, whole(np.clip(s, 0.4, 10)))
        if rx > 5:
            crack = on & (np.abs(x - 0.25 - 0.35 * y) < 0.5 / rx) & (y > -0.7) & (y < 0.5)
            T.put(crack, ramp, whole(np.clip(s - 2.2, 0.4, 10)))


# ---- the bay

class Shore:
    """The bay's plan, worked out from shorelines laid by hand on the panel. hor: the horizon's row; lines: {name: (points, reach)}, points a
    shoreline of (column, row) and reach how far from it, in water units, the bottom takes to fall away to the deep."""

    def __init__(self, hor, lines, flat=64.0):
        self.hor = hor
        z = flat / np.maximum(0.8, YY - hor)
        x = (XX - 31.5) * z / flat
        self.depth = np.full((N, N), 9.0)
        for pts, reach in lines.values():
            near = np.full((N, N), 99.0)
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                for t in np.linspace(0, 1, 24):
                    a, b = x0 + (x1 - x0) * t, max(hor + 0.8, y0 + (y1 - y0) * t)
                    w = flat / (b - hor)
                    near = np.minimum(near, np.hypot(x - (a - 31.5) * w / flat, 0.55 * (z - w)))
            self.depth = np.minimum(self.depth, near / reach)


def woods(T, crest, shore, size, seed, step=4.0, bare=0.10):
    """A wooded slope between its crest and its shoreline: overlapping pointed pines, far ones first and growing toward us, each with a sunny
    left side and a dark foot, and here and there a patch of pale granite. size: rows of a pine at the top and the foot of the slope."""
    rnd = np.random.RandomState(seed)
    x0, x1 = crest[0][0], crest[-1][0]
    top = np.interp(XX, *zip(*crest))
    low = np.interp(XX, *zip(*shore))
    T.put((YY >= np.round(top)) & (YY <= np.round(low)) & (XX >= x0) & (XX <= x1), 'ca_pine', 1.6)
    a, b = min(r for _, r in crest), max(r for _, r in shore)
    row = a
    while row <= b:
        tall = size[0] + (size[1] - size[0]) * (row - a) / max(1, b - a)
        x = x0 + rnd.uniform(-1, 1.5)
        while x <= x1:
            up, dn = np.interp(x, *zip(*crest)), np.interp(x, *zip(*shore))
            if up + 0.3 <= row <= dn:
                if rnd.rand() < bare and up + 2 < row < dn - 2:
                    for i in range(rnd.randint(2, 4)):
                        T.dot(x + i, row, 'ca_granite', 7.5 - i)
                        T.dot(x + i + 1, row + 1, 'ca_granite', 4.0)
                else:
                    h = int(round(tall * rnd.uniform(0.7, 1.25)))
                    tone = step + rnd.choice([-0.8, 0, 0.3, 1.2])
                    for j in range(h):
                        half = 0.2 + 0.46 * j - 0.8 * (j % 3 == 2) * (h > 4)
                        for i in range(-int(half + 0.5), int(half + 0.5) + 1):
                            edge = i == -int(half + 0.5)
                            lit = 1.5 * (edge and i < 0) + 1.5 * (i < 0) + 0.4 * (i == 0) - 1.6 * (i > 0) - 0.22 * j
                            T.dot(round(x) + i, round(row - h + 1 + j), 'ca_pine', max(1.0, tone + lit))
            x += tall * rnd.uniform(0.62, 1.15)
        row += max(1.3, tall * 0.5)


def sunk(T, rocks, wet):
    """Boulders on the bottom, far ones first: (x, row, half width, half height, step). Each is a smooth round stone in the water's own
    greens, with its shade lying on the sand to the right and below."""
    for i, (cx, cy, rx, ry, step) in enumerate(rocks):
        sx, sy = (XX - cx - 0.45 * rx) / (1.02 * rx), (YY - cy - 0.6 * ry) / (0.9 * ry)
        T.put(wet & (sx ** 2 + sy ** 2 <= 1), 'ca_emerald_stone', max(1.5, step - 3.2))
        x, y = (XX - cx) / rx, (YY - cy) / ry
        r = np.abs(x) ** 2.3 + np.abs(y) ** 2.3
        s = step + 1.9 * (-0.6 * x - 0.8 * y) + 0.8 * (vn(XX, YY, 3.0, 60 + i) - 0.5)
        T.put(wet & (r <= 1), 'ca_emerald_stone', whole(np.clip(s, 1, 9.5)))


def trunk(T, left, right, seed=4):
    """The near trunk of a Jeffrey pine between two edges, (row, column) lists: long plates of one tone each with dark furrows between, gold on the
    sun's side and wine in the shade."""
    a, b = np.interp(YY, *zip(*left)), np.interp(YY, *zip(*right))
    u = (XX - a + 0.5) / np.maximum(1, b - a)
    on = (XX >= np.round(a)) & (XX < np.round(b))
    c = np.floor(4.2 * np.clip(u, 0, 0.999) ** 0.9 + 0.35 * (vn(0 * XX, YY, 9, seed) - 0.5))      # plates widen with the foot
    long = 11 + 8 * _hash(c, 2, seed)
    v = YY + 31 * _hash(c, 1, seed) + 1.0 * (XX % 3)
    n = np.floor(v / long)
    s = 8.8 - 6.2 * np.clip(u, 0, 1) ** 0.85 + 1.5 * (_hash(c, n, seed + 1) - 0.5)
    cut = (v - n * long < 1) | (np.roll(c, -1, 1) != c) & (_hash(c, n, seed + 3) > 0.35) & (u < 0.9)
    T.put(on, 'ca_bark', whole(np.clip(s - 2.4 * cut, 0.6, 9)))


def tufts(T, groups, seed=9):
    """Long needles in flat ragged clumps, far ones first: (x, row, half width, half height, step)."""
    for i, (cx, cy, rx, ry, step) in enumerate(groups):
        x, y = (XX - cx) / rx, (YY - cy) / ry
        rag = 1.1 * (_hash(XX, 0 * YY, seed + i) - 0.45) * np.where(y > 0, 1, 0.6)
        on = x ** 2 + y ** 2 <= 1 + rag
        s = step - 1.9 * y - 1.1 * x + 1.2 * (_hash(XX, YY // 2, seed + i) - 0.5)
        T.put(on, 'ca_pine', whole(np.clip(s, 1.0, 9)))


# ---- sprites

# the island: t a pine's sunny side, p pine, d its shade, w lit granite, g granite, s its shade, v the dark line at the water
ISLAND = {
    True: ['...........t..........',
           '......t.tp.p..........',
           '......p.ppdpd..t......',
           '...t.tpdtppdptpd.t....',
           '...p.ppdppdtppdp.p....',
           '..tpdppdwgtpptppdpd...',
           '..ppdpdwwgsppdppdtpd..',
           '.tpdwgptpwgsdtpdgppd.t',
           '.pwwgspppdwwgppdsdwgpd',
           'wwgspwwgsdwwgssdwwgssd',
           '.wggswgggsgwggswgggss.'],
    False: ['.........t........',
            '....t.tp.p..t.....',
            '....p.ppdpdtp.....',
            '..t.ptpdtppdpdt...',
            '..ptpdwgppdtppd...',
            '.tppdwwgsptppdpdt.',
            '.pdwgtpdgspdwgppd.',
            'wwgsppdwwgsdwwgssd',
            '.wgswwggsgwggsggs.'],
}
ISLAND_INK = dict(t=('ca_pine', 8.0), p=('ca_pine', 5.0), d=('ca_pine', 2.4), w=('ca_granite', 8.6), g=('ca_granite', 6.0), s=('ca_granite', 3.4))

# the paddleboarder, facing left, three strokes of the paddle: h hair, s skin, r vest, o its shade, k leggings, p shaft, q blade, y board, c its edge
PADDLER = {
    'reach': ['....hh...',
              '....sh...',
              '..psrr...',
              '..psro...',
              '.p..kk...',
              '.p..kk...',
              'qyyyyyyyy',
              '.cccccccc'],
    'pull': ['....hh...',
             '....sh...',
             '..psrr...',
             '..pssro..',
             '..p.kk...',
             '..p.kk...',
             'yyyyyyyyy',
             '.qcccccc.'],
    'lift': ['....hh...',
             '....sh...',
             '...srr...',
             '..psro...',
             '.p..kk...',
             'q...kk...',
             'yyyyyyyyy',
             '.cccccccc'],
}
PADDLER_INK = dict(h='#4A2030', s='#D88C64', r='#F0563C', o='#B43048', k='#2C2458', p='#6A3A34', q='#4A2438', y='#FFD45C', c='#D87838')
# an osprey seen from a little above, flying left: b brown wing, d its dark edge, w white head and body, k the eye stripe, t the tail
OSPREY = [['........dd.',
           '.......bb..',
           '......bb...',
           '.....bbb...',
           '.wwbbbbb...',
           'kwwwwbbbbtt',
           '....wbb....',
           '.....bbd...',
           '...........',
           '...........'],
          ['...........',
           '...........',
           '......bd...',
           '.....bb....',
           '.wwbbbb....',
           'kwwwwbbbbtt',
           '....bbb....',
           '.....bbb...',
           '......bbd..',
           '........dd.']]
OSPREY_INK = dict(b='#6A4450', d='#34244A', w='#FFF6E4', k='#34244A', t='#A88078')


def figure(im, rows, x, foot, ink, where=None):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N and (where is None or where[q[1], q[0]]):
                im[q[1], q[0]] = rgb(ink[ch])


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        hor=14, sky=[(0, 0.4), (5, 2.0), (10, 4.4), (14, 6.0)],
        far=[(0, 9), (5, 8), (9, 9.4), (14, 6.6), (18, 8.8), (22, 4.6), (25, 6), (28, 8.6), (32, 9.6), (36, 7), (38, 8), (42, 5.6), (46, 8), (51, 9.6), (58, 8), (64, 10)],
        left=dict(crest=[(-1, 8), (5, 10), (11, 13), (18, 15.6), (25, 18), (29, 19.8)],
                  shore=[(-1, 37), (2, 36), (4, 34), (7, 32.6), (9, 29.6), (14, 28.4), (17, 25), (22, 23.6), (26, 22), (29, 21.2)], size=(3.0, 7.5), seed=3),
        right=dict(crest=[(42, 20), (47, 18), (53, 15.6), (58, 14), (65, 12)],
                   shore=[(42, 21), (46, 22), (49, 25), (53, 26), (58, 30), (65, 36)], size=(3.0, 6.5), seed=8),
        reach=dict(left=0.42, right=0.42, near=1.35, isle=0.50), near=[(-8, 60), (14, 66), (34, 69), (50, 66), (72, 58)],
        isle=(23, 34), glass=3,
        sunk=[(37, 45, 2.4, 1.3, 5.0), (12, 46, 2.8, 1.5, 5.0), (44, 49, 3.4, 1.9, 5.8), (22, 50, 3.4, 1.9, 5.8), (32.6, 53.4, 4.4, 2.5, 6.6), (46, 56.4, 4.2, 2.6, 7.0), (24.4, 59, 5.2, 3.2, 7.4), (38.4, 61, 4.8, 3.2, 7.6)],
        glints=[(13, 43, 4), (33, 50, 5), (19, 54, 4), (42, 43, 3), (38, 57, 5), (27, 62, 4), (6, 41, 3)],
        rocks=[(3, 52, 5, 4.4, 0.0, 5.4), (12, 58.6, 6.4, 4.6, -0.1, 6.0), (2, 61.6, 8, 6.4, 0.1, 6.4), (61, 56, 7, 5, 0.0, 4.6), (51, 62, 6.6, 4.6, 0.1, 5.8), (62, 63, 7, 4.6, 0, 4.4)],
        trunk=([(0, 54.6), (30, 53.6), (50, 52.6), (56, 51), (60, 49)], [(0, 60.6), (30, 61), (50, 61.6), (56, 63), (60, 64)]),
        bough=[(54, 8, 49, 6), (49, 6, 43, 7)],
        tufts=[(61, 4, 5, 3, 3), (52, 3, 5, 2.6, 4), (46, 5, 5, 2.4, 5), (39.6, 8, 4.6, 2.2, 5.6), (50, 10, 4.6, 2.2, 4.4), (62, 17, 4, 2.6, 3)],
        paddle=dict(x=24, foot=46, lap=76, hide=54, shade=(4, 6)),
        wind=dict(row=38, tall=2.8, half=9, a=-6, b=66, when=(15, 31)), osprey=dict(a=(56, 39), b=(-12, 43), when=(6, 17))),
    False: dict(
        hor=33, sky=[(0, 1.0), (12, 2.0), (22, 3.4), (28, 4.6), (33, 6.0)],
        far=[(0, 31), (6, 30), (12, 31), (17, 30), (20, 31), (25, 28), (28, 29), (31, 31), (36, 31.4), (41, 29), (44, 30.4), (48, 31), (52, 30), (58, 31), (64, 31)],
        left=dict(crest=[(-1, 21), (4, 24), (8, 28), (13, 31.6), (19, 33.8), (24, 35.6), (27, 36.4)],
                  shore=[(-1, 47.4), (3, 46.6), (5, 45), (8, 44.4), (11, 42.4), (16, 41.4), (19, 39.4), (24, 38.4), (27, 37.6)], size=(3.0, 7.0), seed=3),
        right=dict(crest=[(40, 36.6), (45, 35), (50, 33.4), (55, 31.6), (65, 29)],
                   shore=[(40, 37.4), (45, 38.6), (50, 40.4), (55, 43), (65, 50)], size=(2.6, 6.0), seed=8),
        reach=dict(left=0.55, right=0.55, near=2.6, isle=0.8), near=[(-8, 62), (14, 66), (34, 68), (50, 66), (72, 60)],
        isle=(23, 46), glass=2,
        sunk=[(11, 53, 2.4, 1.2, 5.2), (41, 53, 2.8, 1.4, 5.4), (27, 56, 3.6, 1.8, 6.2), (47, 58, 3.6, 2.0, 6.6), (20, 60, 4.2, 2.3, 7.0), (36, 61, 4.8, 2.6, 7.2)],
        glints=[(12, 51, 4), (44, 51, 3), (33, 58, 5), (22, 57, 4), (38, 62, 4)],
        rocks=[(2, 57, 4.6, 3.6, 0.0, 5.4), (10, 62, 5.4, 3.2, -0.1, 6.0), (1, 63, 6, 4, 0.1, 6.4), (61, 59, 6, 4, 0.0, 4.6), (52, 63, 5.4, 3.2, 0.1, 5.8), (63, 64, 6, 3.6, 0, 4.4)],
        trunk=([(0, 57.6), (30, 57), (52, 56), (58, 54.4), (61, 52.6)], [(0, 63), (30, 64), (64, 65)]),
        bough=[(57, 33, 53, 31.4), (53, 31.4, 49, 32)],
        tufts=[(62, 7, 3.4, 2.6, 4), (61, 18, 3.4, 2.4, 3.4), (58, 30, 3.4, 2, 3.6), (53.4, 31, 3.6, 1.8, 4.6), (48.6, 32.4, 3, 1.6, 5.4)],
        paddle=dict(x=26, foot=55, lap=76, hide=57, shade=(4, 5)),
        wind=dict(row=49, tall=2.2, half=9, a=-6, b=68, when=(15, 31)), osprey=dict(a=(58, 53), b=(-12, 56), when=(6, 17))),
}

_STILL = {}


def still(art):
    """The parts that never change: the view, what stands in front of the paddleboarder, and the masks of the water."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    hor = P['hor']
    T = Tones()
    T.put(YY < N, 'ca_emerald_sky', whole(np.interp(YY, *zip(*P['sky'])), 4))
    # the far range, with the last snow on its tops
    crest = np.round(np.interp(XX, *zip(*P['far'])) + 0.5 * (vn(XX, 0 * XX, 2.6, 5) - 0.5))
    d = YY - crest
    lean = vn(XX - 0.8 * d, 0.4 * YY, 3.0, 6) - 0.5
    T.put((d >= 0) & (YY <= hor), 'ca_emerald_far', whole(np.clip(2.6 + 0.35 * d + 3.0 * lean, 0, 6.6)))
    snow = (d >= 0) & (YY < hor - 1) & (d < (3.0 if art else 2.0) * np.clip(1.3 - (crest - min(r for _, r in P['far'])) / 3, 0, 1) + 4.0 * lean)
    T.put(snow, 'ca_emerald_far', whole(np.where(lean > -0.08, 9.4, 7.2)))
    # the open lake, deepest blue at the horizon
    T.put(YY > hor, 'ca_emerald_bay', whole(1.2 + 0.9 * (vn(0.22 * XX, YY, 1.2, 7) - 0.2), 2))
    T.put(YY == hor + 1, 'ca_emerald_bay', 0.8)
    L, R = P['left'], P['right']
    ix, iy = P['isle']
    wide = len(ISLAND[art][0])
    S = Shore(hor, dict(left=(L['shore'], P['reach']['left']), right=(R['shore'], P['reach']['right']), near=(P['near'], P['reach']['near']),
                        isle=([(ix + 1, iy), (ix + wide - 2, iy)], P['reach']['isle'])))
    mouth = L['shore'][-1][1]
    bay = YY > mouth
    q = np.clip(S.depth + 0.16 * (vn(0.45 * XX, YY, 3.2, 12) - 0.5), 0, 1)
    tone = np.interp(q, [0, 0.10, 0.32, 0.55, 0.8, 1.0], [9.2, 8.2, 6.8, 5.0, 3.0, 1.4])
    T.put(bay, 'ca_emerald_bay', whole(tone))
    wet = YY > hor
    woods(T, **L)
    woods(T, **R)
    for side in (L, R):                                  # the pale granite at the waterline, broken
        ys = np.round(np.interp(XX, *zip(*side['shore'])))
        on = (YY == ys) & (XX >= side['shore'][0][0]) & (XX <= side['shore'][-1][0]) & (_hash(XX // 2, 3, side['seed']) > 0.22)
        T.put(on, 'ca_granite', np.where(_hash(XX, 5, 2) > 0.4, 8.0, 5.6))
    wet = T.name == T.index('ca_emerald_bay')
    sunk(T, P['sunk'], wet)
    for j in range(P['glass']):                          # the island's dark green mirror
        row = iy + 1 + j
        for i in range(1 + j, wide - 2 - j):
            if _hash(i // 2, j, 6) > 0.16 + 0.22 * j:
                T.dot(ix + i, row, 'ca_emerald_bay', 3.4 + 0.6 * j)
    T.sprite(ISLAND[art], ix, iy, ISLAND_INK)
    wet = (T.name == T.index('ca_emerald_bay')) | (T.name == T.index('ca_emerald_stone'))
    F = Tones()
    boulders(F, P['rocks'], 'ca_granite', 0.6)
    trunk(F, *P['trunk'])
    for x0, y0, x1, y1 in P['bough']:
        for t in np.linspace(0, 1, 30):
            F.dot(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, 'ca_bark', 3.0)
    tufts(F, P['tufts'])
    rock = F.name == F.index('ca_granite')               # a broken pale line where the dry boulders meet the water
    rim = wet & ~rock & (np.roll(rock, -1, 0) | np.roll(rock, 1, 1)) & (_hash(XX // 2, YY // 2, 4) > 0.3)
    T.put(rim, 'ca_emerald_bay', 9.6)
    for x, y, n in P['glints']:                          # a few level glints that show where the surface is
        for i in range(n):
            T.dot(x + i, y, 'ca_emerald_bay', 9.8)
    _STILL[art] = T, F, wet
    return _STILL[art]


def paddler(P, p):
    """Where the paddleboarder is at pose p and which stroke she is in: (x, pose) or None while she is out of sight."""
    x = P['x'] - P['lap'] * p / BEATS
    if x < -12:
        x += P['lap']
    return int(round(x)), ('reach', 'pull', 'pull', 'lift')[p % 4]


def frame_at(p, art):
    P = PLAN[art]
    T, F, wet = still(art)
    im = np.zeros((N, N, 3))
    lift = np.zeros((N, N))
    W = P['wind']                                        # a patch of wind ripples crosses the deep water
    c = W['a'] + (W['b'] - W['a']) * (p - W['when'][0]) / (W['when'][1] - W['when'][0])
    a = np.clip(1.5 * (1 - ((XX - c) / W['half']) ** 2 - ((YY - W['row'] - 0.05 * (XX - 32)) / W['tall']) ** 2), 0, 1)
    dash = (YY % 2 == 0) & (_hash((XX + 3 * YY) // 4, YY, 3) > 0.35)
    lift += np.where(dash & (T.name == T.index('ca_emerald_bay')), np.round(2 * 2.0 * a) / 2, 0)
    K = P['paddle']
    x, pose = paddler(K, p)
    foot = K['foot']
    # her wake: two thin ripples that part behind the board and die away
    for side in (-1, 1):
        for i in range(0, 15):
            q = x + 9 + i, int(round(foot - 0.5 + side * (0.7 + 0.16 * i)))
            if 0 <= q[0] < N and (q[0] + side) % 5:
                lift[q[1], q[0]] += 1.6 * (1 - i / 15)
    dx, dy = K['shade']                                  # her shadow on the bottom
    sx, sy = x + dx, foot + dy
    board = ((XX - sx - 4) / 4.6) ** 2 + ((YY - sy) / 1.1) ** 2 <= 1
    body = (np.abs(YY - sy - 0.5 * (XX - sx - 5)) <= 0.8) & (XX >= sx + 5) & (XX <= sx + 10)
    shade = wet & (board | body) & (XX < K['hide'])
    T.lay(im, np.where(wet, lift, 0), only=('ca_emerald_bay', 'ca_emerald_stone'))
    im[shade] = colours('ca_emerald_stone', np.where(T.step > 6, 2.5, 1.5))[shade]
    O = P['osprey']
    t = (p - O['when'][0]) / (O['when'][1] - O['when'][0])
    bx = int(round(O['a'][0] + (O['b'][0] - O['a'][0]) * t))
    if 0 <= t <= 1 and -5 < bx <= K['hide'] - 6:
        figure(im, OSPREY[p // 2 % 2], bx, int(round(O['a'][1] + (O['b'][1] - O['a'][1]) * t)), OSPREY_INK, XX < K['hide'])
    if -4 < x <= K['hide'] - 4:                          # no scrap of her at the panel's edge or beside the trunk
        figure(im, PADDLER[pose], x, foot, PADDLER_INK, XX < K['hide'])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'bay')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('ca_emerald_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {c for ink in (PADDLER_INK, OSPREY_INK) for c in ink.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
