"""organ-pipe: Organ Pipe, the second design of the Arizona series.

The picture. Sunset in the far south of the Sonoran Desert. One great organ pipe cactus fills the middle of the
scene: more than a dozen tall ribbed stems that rise together from one foot, the outer ones curving out low down and
then standing up, at heights and gaps that never repeat, some in front of others, each with a rounded tip. It has no
trunk and no side arms. The stems are dark blue-green, nearly silhouettes, and each has one edge of gold where the low
sun catches it. Behind burns a red and coral sky, gold along the horizon and deep violet overhead, with thin level
clouds lit from below. Smaller clusters of the same cactus stand farther back on the desert floor, before low, dark,
jagged hills. A pale sandy wash winds across the foreground between ragged banks of scrub.

Something alive. A small lean coyote, large ears up and bushy tail low, trots along the wash, stops, looks back over
its shoulder, and trots on. The glow along the horizon deepens and eases once, and the gold on the stems with it; the
clouds drift a pixel or so and back; two bats pass high at the left.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the coyote stands in the wash to the left of the great
cactus, ears up. It runs LAP columns in a loop, off the right edge and in again from the left, so it is back in its
place as the loop ends. It is a fixed hand-drawn sprite moved by whole pixels, never turned.

The light is the series' dusk: az_dusk for the sky, warmed toward its own red (az_organ_ember) below the text.
az_organ_stem is the cactus against the light, from near-black teal to the gold rim; az_organ_coat is the coyote's.

The face. The clock and the date sit on still violet and plum sky, at or below step 4.0 of az_dusk. The great cluster
stands right of the middle: the stems under the text stop below it, and those in the right-hand column rise beside it.
Nothing changes at x 10-54 above row 28. The art version brings the cluster closer and gives it the sky.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'organ-pipe'
FRAMES, SPEED = 48, 200
META = {"title": "Organ Pipe", "category": "nature",
        "description": "A great organ pipe cactus stands dark against a red Sonoran Desert sunset while a coyote trots "
                       "along a sandy wash. #arizona #cactus #pixelart"}
# the Arizona series' pair: a warm white clock and a soft apricot-gold date
TEXT = ('#FFFAF0', '#FFD092')

pk.register_ramps({
    # the series' shared ramps
    'az_dusk': pk.make_ramp(['#1E1450', '#3E1E6A', '#6C2C7C', '#A23E7E', '#D65C74', '#F48664', '#FFB25C', '#FFD88A']),
    'az_sand': pk.make_ramp(['#523A56', '#805A68', '#AE8070', '#D2A47C', '#EAC492', '#F8DEB0', '#FFF2D2']),
    'az_scrub': pk.make_ramp(['#122A34', '#1E423E', '#346046', '#588250', '#8AA660', '#BCC67C', '#E6E2A4']),
    'az_far': pk.make_ramp(['#33285E', '#4A3A7C', '#665298', '#866EAE', '#AA8CBE', '#D0ACC4', '#F0CCC4']),
    # this sunset's red, for the low sky and the clouds lit from below
    'az_organ_ember': pk.make_ramp(['#46205E', '#7E2458', '#BC2E4C', '#E84A40', '#FA7A40', '#FFAE50', '#FFE08E']),
    # organ pipe stems against the light: near-black teal, blue-green, and the gold rim
    'az_organ_stem': pk.make_ramp(['#0E1632', '#12283E', '#1A4048', '#2E5C4C', '#6E7C48', '#D8A24C', '#FFE290']),
    # the hills and the desert floor at dusk: indigo, plum, dusty rose
    'az_organ_floor': pk.make_ramp(['#261A48', '#40244E', '#643454', '#8E4A58', '#BC6C5C', '#E49A6A']),
    # the coyote: dark umber, grey-brown, tawny, cream
    'az_organ_coat': pk.make_ramp(['#221A2C', '#443440', '#705850', '#A48466', '#DCBC90', '#FFECC8']),
})


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def col(name, step):
    return arr(pk.shade(name, step))


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


# ---- noise and arrays

def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` pixels across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


YY, XX = np.mgrid[0:N, 0:N].astype(float)
MATS = ['az_scrub', 'az_sand', 'az_far', 'az_organ_stem', 'az_organ_floor', 'az_organ_ember']
SCRUB, SAND, FAR, STEM, FLOOR, EMBER = range(6)
_TABLE = np.array([[rgb(c) for c in pk.paint_kit.RAMPS[m]] for m in MATS], float)
_DUSK = np.array([rgb(c) for c in pk.paint_kit.RAMPS['az_dusk']], float)


def on_ramp(table, s):
    s = np.clip(s, 0, 9.9999)
    i = np.floor(s).astype(int)
    t = (s - i)[..., None]
    return table[i] * (1 - t) + table[i + 1] * t


class Picture:
    """The land as materials: each pixel a ramp, a step on it and how much the sunset's glow warms it. `on` marks the
    pixels painted at all (the rest is sky)."""

    def __init__(self):
        self.mat = np.zeros((N, N), int)
        self.step = np.zeros((N, N))
        self.rim = np.zeros((N, N))
        self.on = np.zeros((N, N), bool)

    def put(self, x, y, mat, step, rim=0.0):
        if 0 <= x < N and 0 <= y < N:
            self.mat[y, x], self.step[y, x], self.rim[y, x], self.on[y, x] = mat, step, rim, True

    def render(self, sky, warm):
        s = np.clip(self.step + self.rim * warm, 0, 9.9999)
        i = np.floor(s).astype(int)
        t = (s - i)[..., None]
        c = _TABLE[self.mat, i] * (1 - t) + _TABLE[self.mat, i + 1] * t
        return np.where(self.on[..., None], c, sky)


# ---- the sky

# (row, step of az_dusk) from the top down
SKY = {True: [(0, 0.8), (8, 2.2), (15, 3.8), (22, 5.4), (29, 6.9), (36, 8.6), (41, 9.6), (63, 9.8)],
       False: [(0, 0.8), (12, 2.4), (25, 3.9), (28, 5.2), (33, 7.2), (39, 8.9), (43, 9.7), (63, 9.8)]}
# the rows over which the sky turns from the dusk's rose to this sunset's red
RED = {True: (10, 24), False: (25, 31)}
SUN = {True: (20.0, 40.0), False: (19.0, 43.0)}         # where the sun has just gone down

# thin level clouds: (middle column, row, half length, rows deep, strength)
CLOUDS = {
    True: [(6, 8, 10, 2, 0.75), (62, 11, 8, 2, 0.8), (15, 15, 8, 1, 0.8), (3, 20, 11, 2, 0.95),
           (9, 28, 9, 2, 1.0), (19, 32, 6, 1, 0.8)],
    False: [(9, 30, 12, 2, 1.0), (24, 33, 6, 1, 0.9), (1, 35, 7, 1, 0.9)],
}


def sky_stops(art):
    return [(y, pk.shade('az_dusk', s)) for y, s in SKY[art]]


def swell(p):
    """The glow: it deepens and eases once a loop, 0 at pose 0."""
    return smoothstep(0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS))


def sky_at(art, p):
    """The sky at pose p: dusk above, red below, gold where the sun went down, and the clouds."""
    g = swell(p)
    rows = np.interp(YY, [y for y, _ in SKY[art]], [s for _, s in SKY[art]])
    a, b = RED[art]
    t = np.clip((YY - a) / (b - a), 0, 1)
    sx, sy = SUN[art]
    near = np.exp(-(((XX - sx) / 26.0) ** 2 + ((YY - sy) / 11.0) ** 2))
    s = rows + t * (1.5 * near - 1.0)                      # away from the sun the red stays deeper
    low = np.clip((YY - (28 if not art else 12)) / 6.0, 0, 1)
    s = s + low * g * (0.35 + 0.65 * near)
    c = on_ramp(_DUSK, s)
    c = c + (on_ramp(_TABLE[EMBER], s - 0.5) - c) * (0.72 * t)[..., None]
    drift = 1.6 * math.sin(2 * math.pi * p / BEATS)
    for n, (cx, cy, half, deep, k) in enumerate(CLOUDS[art]):
        x = XX - cx - drift * (1 if n % 2 else 0.7)
        for j in range(deep):
            # each row a level streak with soft ends; the lower row is the longer and the brighter
            h = half * (1.0 if j == deep - 1 else 0.62)
            off = (0 if j == deep - 1 else (2.5 if n % 2 else -2.0))
            m = np.clip((h - np.abs(x - off)) / 3.0, 0, 1) * (YY == cy + j)
            lit = rows + (2.0 if j == deep - 1 else -0.4) + 0.4 * g
            c = c + (on_ramp(_TABLE[EMBER], np.minimum(lit, 9.6)) - c) * (m * k)[..., None]
    return c


# ---- hills and desert floor

HILLS = {
    True: ([(-2, 38), (4, 35.5), (8, 36.5), (12, 33.5), (15, 36), (21, 37.5), (27, 36), (45, 37), (52, 35), (56, 36.5),
            (60, 32.5), (66, 34)],
           [(-2, 40), (7, 39), (14, 40.5), (24, 39), (38, 40.5), (50, 39), (58, 38), (66, 39)]),
    False: ([(-2, 39), (2, 37), (6, 39), (11, 40), (16, 37.6), (19, 38.8), (22, 36.2), (26, 39.4), (34, 40), (48, 38.6),
             (56, 39), (60, 36), (66, 38)],
            [(-2, 42), (8, 41), (17, 42.4), (27, 41.2), (40, 42.6), (54, 41), (66, 41.4)]),
}
FLOOR_ROW = {True: 41, False: 43}


def hills(P, art):
    """Two low ranges before the glow: a far jagged one in plum and a nearer, darker one."""
    back, front = HILLS[art]
    for x in range(N):
        t = float(np.interp(x, [q[0] for q in back], [q[1] for q in back])) + 1.2 * (float(vn(x, 3, 1.7, 41)) - 0.5)
        rise = float(np.interp(x + 1, [q[0] for q in back], [q[1] for q in back])
                     - np.interp(x - 1, [q[0] for q in back], [q[1] for q in back]))
        for y in range(int(round(t)), 48):
            P.put(x, y, FLOOR, 3.6 + (0.9 if rise < 0 else -0.5) + 0.25 * (y - t), 0.3)
        t = float(np.interp(x, [q[0] for q in front], [q[1] for q in front])) + 1.0 * (float(vn(x, 9, 2.1, 43)) - 0.5)
        for y in range(int(round(t)), 48):
            P.put(x, y, FLOOR, 1.6 + 0.3 * (y - t))


# the wash: its middle row at the left edge, its fall per column, half depth
WASH = {True: (57.8, -0.06, 4.2), False: (58.6, -0.06, 4.0)}


def wash_row(art, x):
    """The wash's middle row at column x: it climbs a little to the right and winds."""
    a, b, _ = WASH[art]
    return a + b * np.asarray(x, float) + 0.9 * np.sin((np.asarray(x, float) - 6) / 9.0)


def in_wash(art, x, y):
    """Rows inside the wash from its nearer edge, < 0 outside; the two banks wander apart from each other."""
    c, h = float(wash_row(art, x)), WASH[art][2]
    side = 0 if y < c else 40
    h += 0.7 if side else 7.5 * smoothstep((x - 50) / 15.0)  # at the right it comes down from behind the cactus
    h += 1.7 * smoothstep((40 - x) / 36.0)                  # it opens toward the viewer on the left
    h += 0.6 * math.sin(x / 8.0 + (0.5 if side else 2.4)) + 2.6 * (float(vn(x, side, 6.5, 21)) - 0.5)
    return h - abs(y + 0.5 - c)


def floor(P, art):
    """The desert floor: plum and dusty rose in long level patches with low dark scrub, and the pale wash across it."""
    f0 = FLOOR_ROW[art]
    for x in range(N):
        for y in range(f0, N):
            v = (y - f0) / (63 - f0)
            g = in_wash(art, x, y)
            up = y < float(wash_row(art, x))
            if g > 0:
                # damp and dry streaks lie along the wash's own fall
                s = 5.3 + 1.5 * (float(vn(x, (y - float(wash_row(art, x))) * 3.0, 8.0, 22)) - 0.5) + 0.7 * smoothstep((34 - x) / 30.0)
                if g < 1.0 and up:
                    s = 2.6                                # the cut bank's own shade
                elif g < 1.0:
                    s = 6.0                                # the near lip catches the sky
                P.put(x, y, SAND, s, 0.35)
                continue
            s = 3.9 + 2.2 * (float(vn(x, y * 3.2, 9.0, 13)) - 0.5) - 0.9 * v + 0.6 * smoothstep((30 - x) / 30.0)
            if not up:
                s = 1.5 + 1.4 * (float(vn(x, y * 1.6, 4.0, 17)) - 0.5)
            P.put(x, y, FLOOR, s, 0.2)


# low bushes, drawn by hand, wider than tall: h a gold-lit leaf, l lit, m middle, d shade
BUSH = {
    'a': ['..hl...', '.hlmml.', 'lmmdmmd', '.ddddd.'],
    'b': ['.hl..', 'lmmmd', '.ddd.'],
    'c': ['.h.', 'lmd'],
    'near': ['...h..hl..', '.hlmhlmml.', 'lmmmlmmdmm', 'mdmddmmddd', 'dddddddddd'],
    'near2': ['..hl...h..', '.lmmlhlml.', 'hmmdmmmdmd', 'dddmddddd.'],
}
LEAF = {'h': 7.6, 'l': 5.2, 'm': 3.0, 'd': 1.0}
BUSHES = {True: [('c', 2, 49), ('b', 17, 47), ('c', 12, 49)],
          False: [('c', 1, 47), ('b', 20, 49), ('c', 11, 50), ('c', 25, 46)]}
NEAR = {True: [('near', -3, 64), ('near2', 10, 66), ('near2', 32, 65), ('near', 42, 64), ('near2', 54, 63)],
        False: [('near', -4, 65), ('near2', 9, 66), ('near2', 33, 66), ('near', 43, 65), ('near2', 55, 64)]}


def bushes(P, items):
    for name, x, foot in items:
        rows = BUSH[name]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in LEAF:
                    P.put(x + i, foot - len(rows) + 1 + j, SCRUB, LEAF[ch], 0.4 if ch in 'hl' else 0)


# ---- the organ pipe cactus

def stem(P, foot, out, width, tone=0.0, curve=11.0, clip=None):
    """One stem: it leaves the shared foot at `foot` (x, row), curves out and stands up to its rounded tip at
    `out` (x, row), `width` pixels across. Against the light it is dark, with darker grooves between its ribs, a gold
    edge on the left and its darkest on the right. tone > 0 is a stem standing farther back."""
    (x0, y0), (x1, y1) = foot, out
    r = width / 2.0
    rise = min(curve, (y0 - y1) * 0.6)
    pts = []
    for i in range(25):                                    # a quarter of an ellipse: out along the ground, then up
        a = math.pi / 2 * i / 24
        pts.append((x0 + 0.87 * (x1 - x0) * math.sin(a), y0 - rise * (1 - math.cos(a))))
    q = np.array(pts)
    d = np.hypot(XX[..., None] + 0.5 - q[:, 0], YY[..., None] + 0.5 - q[:, 1])
    mid = q[np.argmin(d, axis=2), 0]
    own = (np.min(d, axis=2) <= r + 0.02) & (YY <= y0)
    # above the curve it stands row by row, leaning out by a whole pixel here and there as it climbs
    top_y, turn = int(round(y1)), y0 - rise
    for yy in range(max(0, top_y), int(turn) + 1):
        cx = x1 - round(0.13 * (x1 - x0) * max(0.0, yy - y1 - 5) / max(1.0, turn - y1 - 5))
        dy = max(0.0, y1 + r - yy - 0.5)
        half = math.sqrt(max(0.0, r * r - dy * dy)) if dy else r
        own[yy] = np.abs(XX[yy] + 0.5 - cx) <= half + 0.02
        mid[yy] = cx
    if clip is not None:
        own &= clip
    for yy, xx in zip(*np.nonzero(own)):
        c = (xx + 0.5 - mid[yy, xx]) / r               # -1 the sunny side .. 1 the shaded one
        left = xx == 0 or not own[yy, xx - 1]
        right = xx == N - 1 or not own[yy, xx + 1]
        top = yy == 0 or not own[yy - 1, xx]
        low = smoothstep((yy - (y0 - 13)) / 13.0)          # the gold dies away toward the foot
        if left:
            s, w = 8.9 - 1.2 * tone - 3.6 * low, 1.0
        elif top and c < 0.3:
            s, w = 8.0 - 1.4 * tone - 5.0 * low, 0.8
        elif right:
            s, w = 0.7 + 0.5 * tone, 0
        else:
            rib = int(math.floor(c * r + r)) % 2
            s, w = (3.7 if rib else 2.0) - 0.9 * c - 0.3 * tone - 0.8 * low, 0.1
        P.put(int(xx), int(yy), STEM, max(0.4, s), w)


# the great cluster, back to front: (foot column, tip column, tip row, width, how far back)
BASE = {True: 50, False: 53}
PIPES = {
    True: [(32, 27, 16, 3, 1.0), (39, 42, 13, 4, 1.0), (45, 56, 17, 4, 1.0),
           (36, 34.5, 4, 5, 0.4), (42, 48.5, 8, 5, 0.4),
           (31, 21.5, 25, 4, 0.2), (46, 60.5, 27, 4, 0.2),
           (34, 29.5, 22, 5, 0.1), (39, 40.5, 19, 5, 0.1), (44, 53.5, 24, 5, 0.1),
           (32, 25, 37, 4, 0.0), (37, 35.5, 31, 5, 0.0), (42, 46.5, 34, 5, 0.0)],
    False: [(38, 35, 29, 3, 1.0), (44, 46, 27, 4, 1.0), (50, 56.5, 8, 4, 0.8),
            (41, 40.5, 27, 5, 0.4), (49, 61.5, 17, 5, 0.3),
            (37, 30, 34, 4, 0.1), (46, 51.5, 30, 5, 0.1), (49, 57.5, 25, 5, 0.1),
            (43, 44.5, 37, 5, 0.0), (39, 35.5, 40, 4, 0.0), (50, 62.5, 36, 4, 0.0)],
}
# the smaller clusters farther back: (middle column, foot row, stems as (tip offset, height, width))
FAR_PIPES = {
    True: [(6, 46, [(-5, 8, 2), (-2, 13, 2), (2.5, 14, 3), (0.5, 9, 3), (5, 10, 2)]),
           (16, 42, [(-2, 4, 2), (0, 6, 2), (2, 3, 2)])],
    False: [(6, 48, [(-4, 10, 2), (-1, 15, 2), (3, 12, 2), (1.5, 8, 3), (6, 9, 2)]),
            (19, 45, [(-2, 5, 2), (0, 8, 2), (3, 6, 2)])],
}


def cactus(P, art):
    for mid, foot, stems in FAR_PIPES[art]:
        for dx, h, w in stems:
            stem(P, (mid + 0.3 * dx, foot), (mid + dx, foot - h), w, 0.8, 4.0)
    clip = None if art else ((YY >= 27) | (XX >= 54))
    for x0, x1, top, w, tone in PIPES[art]:
        stem(P, (x0, BASE[art]), (x1, top), w, tone, 13.0, clip)
    # scrub and fallen litter hide where the stems meet the ground
    b = BASE[art]
    items = [('b', 27, b + 1), ('a', 32, b + 1), ('c', 39, b + 1), ('b', 43, b + 1)]
    bushes(P, items if art else [(n, x + 5, y) for n, x, y in items])


# ---- the coyote

# Hand-drawn, facing right, never turned. E ear, G the grey-brown saddle, b tawny, d a leg on the far side,
# w cream, c the belly in shade, k eye, n nose, t tail, T its dark tip
COYOTE = {
    'stand': ['..........E.E.', '..........bbb.', '.........bbkbb', '...GGGGGbbbwwn', '..bbbbbbbbw...', '.ttbbbbbbbw...',
              'ttt.bccbbb....', 'Tt.b.d..db....', 'T..b.d...b....', '...b.d...b....'],
    'back': ['.........E.E..', '.........bbb..', '.......nbkbb..', '...GGG..wbbb..', '..bbbbbbbbbw..', '.ttbbbbbbbw...',
             'ttt.bccbbb....', 'Tt.b.d..db....', 'T..b.d...b....', '...b.d...b....'],
    'trot1': ['..............', '..........E.E.', '..........bbb.', '...GGGGGbbbkbb', '.tbbbbbbbbbwwn', 'tttbbbbbbbw...',
              'Tt.bbccbbbb...', 'T.bb.d..d.b...', '..b..d..d..b..', '.b....d.d...b.'],
    'trot2': ['..............', '..........E.E.', '..........bbb.', '...GGGGGbbbkbb', '.tbbbbbbbbbwwn', 'tttbbbbbbbw...',
              'Tt.bbccbbb....', 'T..bd...bd....', '....db.db.....', '....d.b.d.b...'],
}
COAT = {'E': 1.4, 'G': 1.8, 'b': 4.3, 'd': 2.6, 'w': 8.8, 'c': 6.4, 'k': 0.0, 'n': 0.0, 't': 3.4, 'T': 0.8}
LAP = 80                                    # columns it runs in a loop: off the right edge, in again from the left
TROTS = [(4, 4), (15, 16)]                  # (first pose, poses) of each trot
LOOK = (9, 14)                             # the poses in which it looks back
STRIDE = 4
START = {True: 7, False: 9}


def coyote_at(art, p):
    """(left column, sprite) at pose p."""
    d, trotting = 0, False
    for a, n in TROTS:
        d += STRIDE * min(n, max(0, p - a + 1))
        trotting = trotting or a <= p < a + n
    x = (START[art] + d + 16) % LAP - 16
    if trotting:
        return x, 'trot1' if p % 2 else 'trot2'
    return x, 'back' if LOOK[0] <= p < LOOK[1] else 'stand'


def coyote(im, art, p):
    x, pose = coyote_at(art, p)
    rows = COYOTE[pose]
    feet = int(round(float(wash_row(art, x + 6)))) + 3
    for i in range(3, 15):                  # its shadow on the sand
        if 0 <= x + i < N:
            im[feet + 1, x + i] += (col('az_sand', 2.6) - im[feet + 1, x + i]) * 0.6
    under = im.copy()
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in COAT and 0 <= x + i < N:
                y, s = feet - len(rows) + 1 + j, COAT[ch]
                if ch in 'EGb' and (j == 0 or rows[j - 1][i] == '.') and under[y - 1, x + i].sum() < 210:
                    s = 7.6                 # before the dark cactus the sunset rims its back and ears
                im[y, x + i] = col('az_organ_coat', s)


# ---- two bats, high at the left

BAT = {'up': ['b...b', 'bb.bb', '..b..'], 'down': ['..b..', '.bbb.', 'b...b']}
# (first pose, places of its left column and top row, one a pose)
BATS = {True: [(6, [(-4, 17), (-1, 15), (2, 14), (5, 12), (7, 10), (8, 7), (7, 4), (6, 1), (5, -2)]),
               (10, [(-4, 24), (-1, 22), (2, 21), (4, 18), (5, 15), (4, 12), (2, 10), (-1, 8), (-4, 7)])],
        False: [(6, [(-4, 23), (-2, 21), (1, 20), (3, 18), (4, 15), (4, 12), (3, 9), (1, 7), (-2, 5), (-4, 4)]),
                (20, [(-4, 25), (-2, 24), (0, 22), (2, 20), (2, 17), (1, 14), (-1, 12), (-4, 11)])]}


def bats(im, art, p):
    for first, path in BATS[art]:
        if first <= p < first + len(path):
            x, y = path[p - first]
            for j, row in enumerate(BAT['up' if p % 2 else 'down']):
                for i, ch in enumerate(row):
                    if ch == 'b' and 0 <= x + i < N and 0 <= y + j < N:
                        im[y + j, x + i] = arr('#140E30')


# ---- one pose

_STILL = {}


def still(art):
    if art not in _STILL:
        P = Picture()
        hills(P, art)
        floor(P, art)
        bushes(P, BUSHES[art])
        cactus(P, art)
        if not art:                         # beside the clock and the date the gold on the stems stays still
            P.rim *= np.where((XX >= 10) & (XX <= 54), np.clip((YY - 27) / 5.0, 0, 1), 1.0)
        Q = Picture()
        bushes(Q, NEAR[art])
        _STILL[art] = (P, Q)
    return _STILL[art]


def frame_at(p, art):
    P, Q = still(art)
    g = swell(p)
    im = sky_at(art, p)
    bats(im, art, p)
    im = P.render(im, 0.9 * g)
    coyote(im, art, p)
    return Q.render(im, 0.9 * g)            # the near scrub stands before the coyote


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'sunset')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 26, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)[:3]}, keep=keep)
    pk.finish(problems, code)
