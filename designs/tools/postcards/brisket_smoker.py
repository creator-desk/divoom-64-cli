"""brisket-smoker: Low and Slow, for the Texas series.

The picture. Dawn in a Texas yard. A long black steel barbecue pit stands on legs under a live oak: a barrel with two
lids and a wooden shelf along its front, a lower firebox at the left end with its door open on glowing oak coals, and
a chimney at the right end. The first light comes low from the east, on the right: it catches the barrel's rounded end
and top, the chimney and the edges of the oak's leaves. Split oak is stacked at the left, and a plain mixed-breed dog
sits in front of the pit, waiting.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`), so there are 32 poses. Thin
blue-white smoke leans away from the chimney the whole time. The dog wags its tail slowly, looks up at the pit while
the coals glow brighter, wags again, and settles as it began. Frame 0: the dog waiting, the coals at rest.

How it is made. Everything solid is a `Tones` painting: a ramp and a step for each pixel, so that the coals' light on
the firebox, the logs and the ground is added in steps along each material's own ramp. The smoke is one unbroken band
along a leaning line (`smoke`), denser and thinner in slow waves that climb it. The dog is a set of hand-drawn
sprites (`DOG`). The face has the same yard, smaller and lower: the oak's crown comes down the left side and passes
under the date, the smoke climbs the right side, and nothing at x 10-54 above row 28 moves.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'brisket-smoker'
FRAMES, SPEED = 48, 200
META = {"title": "Low and Slow", "category": "nature",
        "description": "A long steel barbecue pit smokes under a live oak at dawn, its firebox full of glowing coals, "
                       "with a stack of split oak beside it and a dog waiting. #texas #barbecue #pixelart"}
# the series' pair: a warm white clock and a gold date, on the deep upper sky
TEXT = ('#FFF6E0', '#FFD080')

pk.register_ramps({
    # the series' ramps (bluebonnets_hill_country.py)
    'tx_sky': pk.make_ramp(['#1A1650', '#2C2880', '#4C3C9E', '#8A529E', '#D6748C', '#F9A070', '#FFD07E', '#FFEDBA']),
    'tx_bluebonnet': pk.make_ramp(['#1A1450', '#28268C', '#3A42C6', '#5570F0', '#8FA6FA', '#CDD2FC', '#FCF8F0']),
    'tx_grass': pk.make_ramp(['#33243C', '#684638', '#A4743A', '#DCA646', '#F8D274', '#FFF2B8']),
    'tx_oak': pk.make_ramp(['#0C1632', '#132E38', '#20483A', '#3E6A38', '#7E8E3C', '#D8C466']),
    'tx_wood': pk.make_ramp(['#1B142E', '#3A2C40', '#645056', '#947E78', '#C8B29C', '#F2E2C6']),
    'tx_haze': pk.make_ramp(['#302E70', '#544E96', '#8A6CA8', '#C48EA4', '#ECB69C', '#FFDEB0']),
    'tx_lamp': pk.make_ramp(['#3A1440', '#862C40', '#D65A30', '#FD9836', '#FFD068', '#FFF6CE']),
    # this design's own: black steel from night blue through mauve to first light; the yard's earth, violet in shade
    # and rose-gold in the light; split oak; the dog's sandy coat
    'tx_brisket_steel': pk.make_ramp(['#0B0B20', '#17172F', '#2A2A4A', '#4C4468', '#966880', '#EE9E7C', '#FFDC9C']),
    'tx_brisket_earth': pk.make_ramp(['#2A1C44', '#4A3056', '#77485E', '#AE6C60', '#DE9C6C', '#FFD694']),
    'tx_brisket_split': pk.make_ramp(['#2A1634', '#5A2E3C', '#96563E', '#CE8C52', '#F2C27E', '#FFE9B4']),
    'tx_brisket_coat': pk.make_ramp(['#2A1A30', '#5C3A3A', '#9C6A46', '#D6A062', '#F6D498', '#FFF4D8']),
})
SKY, OAK, STEEL, EARTH = 'tx_sky', 'tx_oak', 'tx_brisket_steel', 'tx_brisket_earth'
SPLIT, COAT, LAMP, WOOD = 'tx_brisket_split', 'tx_brisket_coat', 'tx_lamp', 'tx_wood'


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float)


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
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (0.82, -0.57)                   # toward the first light: low on the right


class Tones:
    """A painting kept as ramp and step for each pixel, so that the coals' light can be added along each material's
    own ramp and never turns grey. A step of -1: nothing."""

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

    def box(self, x0, y0, x1, y1, name, step):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.dot(x, y, name, step)

    def lay(self, im, lift=None):
        """Colour it over im, with `lift` steps added per pixel."""
        for i, name in enumerate(self.names):
            on = (self.name == i) & (self.step >= 0)
            s = self.step if lift is None else self.step + lift
            im[on] = colours(name, whole(s, 2))[on]


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    xs, ys = np.array(xs, float), np.array(ys, float)
    return ys[i] + (ys[i + 1] - ys[i]) * ease((x - xs[i]) / (xs[i + 1] - xs[i]))


# ---- the picture's plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 1.0), (10, 2.2), (18, 3.6), (24, 5.2), (29, 7.0), (36, 9.0)],
        far=[(0, 35), (14, 34), (30, 35.4), (46, 34.4), (64, 35)], yard=39,
        barrel=(19, 27, 50, 42), box=(8, 35, 20, 48), legs=(54, (24, 43)), lids=[(22, 35), (37, 46)],
        chimney=(53, 56, 16, 37), shelf=(21, 46, 42), stack=(0, 62, 'big'), dog=(48, 61),
        tufts=[(57, 46), (60, 48), (27, 62), (33, 63)],
        trunk=[(1, 48, 6.5), (2, 34, 5.4), (5, 22, 5), (9, 12, 4.4)],
        limbs=[[(5, 22, 4), (14, 16, 3.4), (25, 12, 2.6), (37, 9, 2), (43, 7, 1)],
               [(17, 15, 2), (25, 18, 1.8), (33, 18, 1)], [(3, 28, 2.6), (-3, 22, 2)]],
        crown=[(-2, 2, 7, -.8), (6, 1, 7, -.8), (15, 1, 7, -.8), (25, 0, 6, -.8), (34, 0, 5, -.8), (2, 11, 6, -.6),
               (11, 8, 6, -.4), (20, 6, 5.6, -.2), (29, 5, 5, 0), (36, 4, 4.6, .2), (42, 3.6, 3.4, .4),
               (-1, 18, 4.4, -.4), (5, 15, 3.6, 0), (12, 12, 3.6, .3), (29, 16, 3.4, .1), (34, 17.4, 2.8, .5),
               (24, 9, 3.2, .5), (33, 8, 3, .6), (40, 7.4, 2.6, .8), (17, 3, 3.6, .6), (45, 4.4, 2, .9)],
        smoke=[(54.5, 15), (54.4, 9), (57.4, 3), (59, -5)], puff=(1.3, 3.2)),
    False: dict(
        sky=[(0, 0.5), (12, 1.8), (24, 3.4), (28, 4.8), (32, 6.6), (39, 9.0)],
        far=[(0, 42), (14, 41), (30, 42.4), (46, 41.4), (64, 42)], yard=45,
        barrel=(20, 37, 48, 48), box=(10, 43, 20, 53), legs=(57, (25, 42)), lids=[(23, 34), (36, 45)],
        chimney=(51, 53, 32, 45), shelf=(21, 44, 48), stack=(0, 63, 'small'), dog=(49, 62),
        tufts=[(56, 50), (60, 52), (27, 63), (33, 62)],
        trunk=[(2, 52, 5), (2, 41, 4), (3, 33, 3.6), (4, 26, 3)],
        limbs=[[(3, 36, 2.6), (11, 33, 2), (22, 32.4, 1.6), (33, 33, 1)]],
        crown=[(0, 8, 6, -.8), (-1, 16, 7, -.6), (2, 24, 8, -.5), (-1, 31, 5, -.5), (8, 29.4, 4.6, -.4),
               (14, 30, 4, -.2), (20, 30.4, 3.8, 0), (25.6, 31, 3.2, .2), (4, 5, 3.6, .2), (5, 14, 4, .3),
               (8, 21, 4, .4), (11, 26.8, 3.2, .4), (17.4, 29.4, 2.4, .7), (30.6, 31.6, 2.5, .5), (2, 19, 3, .5),
               (23, 29.8, 2, .9), (34.4, 32.6, 1.7, .9)],
        smoke=[(52.3, 31), (56.6, 27.4), (59.8, 21), (59.4, 12), (61, 3), (62, -6)], puff=(1.0, 2.6)),
}


def sky(P):
    """Dawn: deep blue-violet above, and the first light low on the right."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    low = P['sky'][-1][0]
    s = s + 1.3 * np.exp(-((XX - 63) / 30) ** 2 - ((YY - low) / 6.0) ** 2) * ease((YY - low + 10) / 5)
    return colours(SKY, whole(s, 4))


def land(im, P):
    """Open country under the dawn, then the yard: gold grass at its far edge, bare earth in the oak's shade."""
    top = np.round(curve(P['far'], XX) - 1.4 * vn(XX, 0 * XX, 6, 3))
    on = YY >= top
    im[on] = colours('tx_haze', whole(3.0 + 2.2 * np.clip((YY - top) / 4, 0, 1) + XX / N))[on]
    T = Tones()
    edge = P['yard'] + np.round(0.8 * vn(XX, 0 * XX, 7, 4))
    u = np.clip((YY - edge) / (63 - edge), 0, 1)
    T.put(YY >= edge, 'tx_grass', whole(5.6 - 2.0 * (XX < 30) * (1 - XX / 30) + 1.4 * (vn(XX, 3 * YY, 3, 5) - .5)))
    bare = edge + 3 + np.round(1.6 * vn(XX, 0 * XX, 5, 6))
    s = 4.3 - 1.7 * u + 1.6 * (XX - 34) / 34 + 1.5 * (vn(XX + 2 * YY, 2.6 * YY, 6, 7) - .5)
    T.put(YY >= bare, EARTH, whole(s))
    return T


def oak(P):
    """The live oak: a thick leaning trunk, long low boughs, and a crown of ragged clumps whose right-hand edges catch
    the light."""
    T = Tones()
    for pts in [P['trunk']] + P['limbs']:
        for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
            n = int(3 * max(abs(x1 - x0), abs(y1 - y0)))
            level = abs(x1 - x0) > abs(y1 - y0)
            for i in range(n + 1):
                q = i / n
                x, y, w = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q, w0 + (w1 - w0) * q
                k = max(1, int(round(w)))
                for j in range(k):
                    e = j - (k - 1) / 2
                    if level:
                        T.dot(x, round(y - (k - 1) / 2) + j, WOOD, 2.6 if j == k - 1 and k > 1 else 1.0)
                    else:
                        g = float(_hash(int(x + e), int(y) // 2, 9))
                        T.dot(round(x - (k - 1) / 2) + j, y, WOOD, 4.6 if j == k - 1 else 1 + 1.4 * (g > .6))
    for i, (cx, cy, r, more) in enumerate(P['crown']):
        ux, uy = XX - cx, YY - cy
        g = _hash(XX, YY, 13.0 * (i % 7) + 3)
        on = np.hypot(ux, uy * 1.3) < r * (0.84 + 0.34 * g)
        s = 2.4 + more + 2.3 * (ux * SUN[0] + uy * SUN[1]) / r + 0.9 * (g - 0.5) + 0.045 * cx
        T.put(on, OAK, whole(np.clip(s, 0.4, 9)))
    # the first light along the leaves that face it
    leaf = (T.name == T.index(OAK)) & (T.step >= 0)
    open_to = leaf & ~np.roll(leaf, -1, 1) & (XX < 60) & (_hash(XX, YY // 2, 41) > 0.25)
    T.step = np.where(open_to, np.minimum(9, T.step + 1.2 + 0.05 * XX), T.step)
    return T


def pit(P):
    """The barbecue pit: firebox, barrel, lids, shelf, chimney and legs. Black steel, with the first light on its top
    and its right-hand end. Returns the painting and the pixels of the firebox's mouth."""
    T = Tones()
    x0, y0, x1, y1 = P['barrel']
    h = y1 - y0 + 1
    foot, legs = P['legs']
    for x in legs:
        for y in range(y1, foot + 1):
            T.dot(x, y, STEEL, 2.2)
            T.dot(x + 1, y, STEEL, 5.4)
    # the chimney comes out of the barrel's end, turns up and has a plain lip
    a, b, top, low = P['chimney']
    for y in range(top, low + 1):
        for x in range(a, b + 1):
            s = 6.8 if x == b else 4.6 if x == b - 1 else 1.4
            T.dot(x, y, STEEL, s + (1.0 if y == top else 0) - (1.6 if y > low - 3 else 0))
    # the barrel: a cylinder seen a little from its right, so that its far end shows as a narrow lit round
    body = [5.2, 8.0, 5.6, 3.6, 2.4, 1.6, 1.0, .6, .4, .4, .6, 1.0, 1.8, 2.8, 2.2, 1.0]
    half = 3.0 if h > 14 else 2.2
    for y in range(y0, y1 + 1):
        v = (y - y0 + 0.5) / h
        side = half * math.sqrt(max(0, 1 - (2 * v - 1) ** 2))
        s = body[min(len(body) - 1, int(v * len(body)))]
        for x in range(x0, int(round(x1 + side)) + 1):
            q = s * (0.70 + 0.32 * (x - x0) / (x1 - x0)) if s > 3 else s
            if x > x1 - side:
                q = 7.0 - 3.6 * v + 0.5 * (x - x1) / half
                if x - x1 + side < 1:
                    q = 0.4
            T.dot(x, y, STEEL, whole(q, 2))
    # two lids: a dark seam round each, a bright edge inside it, and a wire handle
    for i, (a, b) in enumerate(P['lids']):
        seam = y0 + int(round(h * 0.62))
        for y in range(y0, seam + 1):
            T.dot(a, y, STEEL, 0.2)
            T.dot(b, y, STEEL, 0.2)
            if y > y0 + 2:
                T.dot(a + 1, y, STEEL, 3.4)
        for x in range(a, b + 1):
            T.dot(x, seam, STEEL, 0)
            T.dot(x, seam - 1, STEEL, 3.4)
        m = (a + b) // 2
        left, right = (m - 2, m + 3) if i == 0 else (m, m + 2)       # a long handle and a short one
        for x in range(left, right + 1):
            T.dot(x, seam - 3, STEEL, 8.4)
        T.dot(left, seam - 2, STEEL, 5.4)
        T.dot(right, seam - 2, STEEL, 5.4)
    T.step[y0, x0] = -1
    # the shelf of oak planks along the front
    a, b, y = P['shelf']
    for x in range(a, b + 1):
        T.dot(x, y, SPLIT, 7.2 - 1.4 * (x < (a + b) / 2) - 1.0 * (x % 7 == 3))
        T.dot(x, y + 1, SPLIT, 2.2)
    # the firebox: a lower, square-shouldered box with its door swung open
    x0, y0, x1, y1 = P['box']
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if (x in (x0, x1) and y in (y0, y1)):
                continue
            s = 5.0 if y == y0 else 3.4 if y == y0 + 1 else 1.4
            T.dot(x, y, STEEL, s)
    for x in (x0 + 1, x1 - 2):
        for y in range(y1 + 1, foot + 1):
            T.dot(x, y, STEEL, 1.6)
            T.dot(x + 1, y, STEEL, 3.4)
    # its door, swung open to the left: the inner side, turned to the fire
    for x in range(x0 - 4, x0):
        rise = (x0 - x) // 2
        up, low = y0 + 1 + rise, y1 - 2 + rise
        for y in range(up, low + 1):
            edge = y in (up, low) or x == x0 - 4
            T.dot(x, y, STEEL if edge else LAMP, 1.2 if edge else 2.0 + 0.7 * (x - x0 + 4) - 0.8 * (y < up + 3))
    mouth = np.zeros((N, N), bool)
    mouth[y0 + 4:y1 - 1, x0 + 2:x1 - 1] = True
    return T, mouth


def coals(im, mouth, glow):
    """The fire in the firebox: a bank of oak coals, brightest low down, in soft patches that brighten and ease."""
    ys, xs = np.nonzero(mouth)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    heap = y0 + (y1 - y0) * (0.34 + 0.30 * (vn(XX, 0 * XX, 2.6, 21)))
    down = (YY - heap) / (y1 - y0)
    s = np.where(YY < heap, 1.2 + 1.4 * np.clip((YY - y0) / 3, 0, 1),
                 4.8 + 4.4 * down + 3.4 * (vn(XX, YY * 1.2, 1.9, 22) - 0.5))
    s = s + glow * (0.9 + 0.8 * vn(XX, YY, 3, 23))
    im[mouth] = colours(LAMP, whole(np.clip(s, 0.6, 9.4), 2))[mouth]


# the stack of split oak, its ends toward us: each a wedge of its own, pale wood (3, 4), bark (b) and dark gaps (.)
WOODPILE = {
    'big': ['....bbbb......',
            '...b4444b.....',
            '.b.b4434b.bb..',
            'b4b.4444.b44b.',
            'b344.44.b4443b',
            'b34444.b.4444b',
            'bbbbbb.4bb443b',
            'b4444b444b.4.b',
            '.4434.4444b.bb',
            'b.44.b3444.b4b',
            '4b..b.bbbb.444',
            '444b44444b4444',
            '3444b.444.b344',
            'bbbbbbbbbbbbbb'],
    'small': ['..bbbb....',
              '.b4444b...',
              'b.4434.bb.',
              '4b.44.b44b',
              '344..b4443',
              '3444.b.444',
              'bbbb.4bb4b',
              '4444.44b.b',
              '.444b444b4',
              'b.4b4444.4',
              '4b.bbbbbb4'],
}


def stack(P):
    T = Tones()
    x0, foot, size = P['stack']
    rows = WOODPILE[size]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            tone = 7.4 if (i // 5 + j // 4) % 2 else 6.4
            T.dot(x0 + i, foot - len(rows) + 1 + j, SPLIT, {'.': 0.2, 'b': 2.2, '3': 5.2, '4': tone}[ch])
    for i in range(len(rows[0])):                 # the sky side of the heap: nothing above its topmost log
        for j, row in enumerate(rows):
            if row[i] != '.':
                break
            T.step[foot - len(rows) + 1 + j, x0 + i] = -1
    return T


# a few bluebonnets in the yard, the rest of the series' flower
TUFT = ['..w...', 'w.v..w', 'vuvu.v', 'uLLuvu', 'LL.LL.']
TUFTC = {'w': ('tx_bluebonnet', 8), 'v': ('tx_bluebonnet', 5.6),
         'u': ('tx_bluebonnet', 3.4), 'L': (OAK, 5.4)}


def tufts(T, P):
    for x0, foot in P['tufts']:
        for j, row in enumerate(TUFT):
            for i, ch in enumerate(row):
                if ch in TUFTC:
                    T.dot(x0 + i, foot - len(TUFT) + 1 + j, *TUFTC[ch])


# ---- the dog

DOGC = {'h': 6.4, 'H': 8.2, 'd': 3.6, 'e': 1.6, 'k': 0.2}
BODY = ['....hhhH...',
        '...HhhhhH..',
        '...HhhddH..',
        '...HhhdddH.',
        '...hh.hddH.',
        '...hh.dhhhH',
        '..HHhhHhhhd']
DOG = {
    'wait': ['...hhee....',
             '.Hhkhee....',
             'kHhhhee....',
             '...HhdH....'] + BODY,
    'up': ['k..........',
           'HHhhh......',
           '.HhkhH.....',
           '..hheed....',
           '...HeedH...'][1:] + BODY,
}
DOG['up'][0] = 'kH.hhh.....'
TAIL = {'low': ['...', '...', 'hhd'], 'mid': ['...', '.hd', 'h..'], 'high': ['..d', '.h.', 'h..']}
# pose by pose, from pose 0: the head, and the tail
HEAD = {p: 'up' for p in range(10, 23)}
TAILS = {4: 'mid', 5: 'mid', 6: 'high', 7: 'high', 8: 'mid', 9: 'mid',
         14: 'mid', 15: 'mid', 16: 'high', 17: 'high', 18: 'mid', 19: 'mid', 20: 'low', 21: 'low',
         24: 'mid', 25: 'mid', 26: 'mid'}


def dog(im, P, p):
    x0, foot = P['dog']
    rows, tail = DOG[HEAD.get(p, 'wait')], TAIL[TAILS.get(p, 'low')]
    for rr, dx, up in ((tail, 11, 3), (rows, 0, len(rows))):
        for j, row in enumerate(rr):
            for i, ch in enumerate(row):
                x, y = x0 + i + dx, foot - up + 1 + j
                if ch in DOGC and 0 <= x < N and 0 <= y < N:
                    im[y, x] = arr(ramp(COAT, DOGC[ch]))


# ---- smoke and the coals' light

def smoke(im, P, p):
    """Thin blue-white oak smoke: one unbroken band from the chimney, widening as it goes, with slow waves of denser
    smoke climbing it. Laid on in a few soft steps."""
    pts = np.array(P['smoke'], float)
    q = np.linspace(0, len(pts) - 1, 160)
    i = np.minimum(q.astype(int), len(pts) - 2)
    t = q - i
    g = np.gradient(pts, axis=0)
    h = lambda c: ((2 * t ** 3 - 3 * t ** 2 + 1) * pts[i, c] + (t ** 3 - 2 * t ** 2 + t) * g[i, c]
                   + (3 * t ** 2 - 2 * t ** 3) * pts[i + 1, c] + (t ** 3 - t ** 2) * g[i + 1, c])
    cx, cy = h(0), h(1)
    along = np.concatenate([[0], np.cumsum(np.hypot(np.diff(cx), np.diff(cy)))])
    turn = 2 * np.pi * p / BEATS
    u = along / along[-1]
    cx = cx + 1.1 * ease(u * 2) * np.sin(2 * np.pi * along / 19 - turn)
    d = np.hypot(XX[..., None] - cx, YY[..., None] - cy)
    near = d.argmin(-1)
    d = d.min(-1)
    a, uu = along[near], u[near]
    wide = P['puff'][0] + (P['puff'][1] - P['puff'][0]) * uu ** 0.8
    thick = (0.86 - 0.42 * uu) * (0.80 + 0.20 * np.sin(2 * np.pi * a / 13 - 2 * turn))
    s = np.clip(1.25 - d / wide, 0, 1) * thick
    s = np.round(np.clip(s, 0, 1) * 6) / 6
    s[YY > P['smoke'][0][1] + 0.5] = 0
    if P is PLAN[False]:                          # the clock's space stays still
        s[(XX < 55) & (YY < 28)] = 0
    pale = arr('#CFD6F6')
    im[:] = im * (1 - s[..., None]) + pale * s[..., None]


def glow_at(p):
    """The coals through the loop: at rest at pose 0, brightest while the dog looks up."""
    return float(np.interp(p, [0, 4, 15, 18, 28, 32], [0, 0, 1, 1, 0, 0]))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = sky(P)
        yard, tree, (steel, mouth), wood = land(im, P), oak(P), pit(P), stack(P)
        x0, _, x1, _ = P['barrel']
        foot = P['legs'][0]
        shade = np.hypot((XX - (x0 + x1) / 2 + 9) / 28, (YY - foot) / 3.4) < 1
        yard.step = np.where(shade & (yard.step >= 0), np.maximum(0.6, yard.step - 2), yard.step)
        x, y = P['dog']
        lee = np.hypot((XX - x - 1) / 8, (YY - y - .4) / 1.5) < 1
        yard.step = np.where(lee & (yard.step >= 0), np.maximum(0.6, yard.step - 1.5), yard.step)
        tufts(yard, P)
        a, _, b, low = P['box']
        mx, my = (a + b) / 2, low - 3
        reach = np.exp(-(np.hypot((XX - mx) * 0.85, (YY - my - 4) * 1.3) / 8.5) ** 2)
        _STILL[art] = im, yard, tree, steel, mouth, wood, reach
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    base, yard, tree, steel, mouth, wood, reach = still(art)
    im = base.copy()
    g = glow_at(p)
    warm = reach * (2.2 + 1.2 * g)
    yard.lay(im, warm)
    tree.lay(im)
    smoke(im, P, p)
    steel.lay(im, 0.5 * warm)
    coals(im, mouth, g)
    wood.lay(im, 0.7 * warm)
    dog(im, P, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'yard')


if __name__ == '__main__':
    behind = sorted({hexc(c) for c in film(False)[:, 5:24, 18:45].reshape(-1, 3)})   # all the clock and date can meet
    assert min(pk.contrast(rgb(t), rgb(c)) for t in TEXT for c in behind) >= 4.5
    skies = {'dawn': [(y, ramp(SKY, s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = sorted({hexc(c) for c in film(False)[0, 0:28, 40]})
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
