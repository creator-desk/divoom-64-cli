"""mint-julep: Mint Julep, in the Kentucky series.

The picture. Late afternoon on a farmhouse porch. On the broad white rail, near and large, stands a frosted silver cup: a
straight-sided beaker with a beaded band at rim and foot. Crushed ice fills it from side to side just above the rim, a sprig of mint stands
in the ice at the left and a short silver straw to the right. Frost covers the middle of the cup; the bare silver at rim and foot, and
along the track of one old drop, mirrors the green lawn and the warm rail. Beyond the rail, on the porch floor, stand two empty
rocking chairs, and behind them a green lawn with a dark plank fence and one great tree.

The story, once a loop (48 frames at 200 ms). Frame 0: all is still. A drop gathers on the frost under the rim, runs down the
cup in whole steps and leaves a clear track. A small breeze lifts the mint and rocks the nearer chair twice, and three pieces
of the ice glint softly, one after another. The track frosts over again from the top, and all is still.

The face. The cup stands low at the left with its mint in the corner beside the clock; the clock and the date sit on
open sky, and nothing at x 10-54 above row 28 changes.

The ramps, the text pair and the helpers curve, vn, ease, whole, colours, Tones, ridge, hill, tree and fence are those of
the series' opener, Bluegrass Morning.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mint-julep'
FRAMES, SPEED = 48, 200
META = {"title": "Mint Julep", "category": "everyday",
        "description": "A frosted silver cup of mint julep on a porch rail, with crushed ice and a sprig of mint, rocking chairs "
                       "and a green Kentucky lawn behind. #kentucky #mintjulep #pixelart"}
# the series' day pair, dark on pale: an oak-brown clock and a deep blue date
TEXT = ('#3C1A0A', '#06304A')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # bluegrass: blue shade (0-2), blue-green (3-5), fresh green (6-7), low sun on it (8-10)
    'ky_grass': pk.make_ramp(['#082A3C', '#0E4A54', '#1C7264', '#3E9C6C', '#8CC676', '#EEF0A4']),
    # spring trees, mint, tobacco: blue-green shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'ky_leaf': pk.make_ramp(['#10303A', '#1E5646', '#3C7E3E', '#74A83C', '#B8D058', '#F4EE9C']),
    # hazy ridges: near blue (0-2), middle (3-5), far lilac (6-8), rose-gold haze (9-10)
    'ky_hill': pk.make_ramp(['#234A6E', '#42708C', '#6E94AC', '#A0B2C4', '#D8CACC', '#FAE4C4']),
    # barrels, dark timber, fences, horses: near black (0-1), dark oak (2-4), amber wood (5-7), honey (8-10)
    'ky_oak': pk.make_ramp(['#1A1220', '#3C2228', '#6E3C2A', '#A86434', '#DC9C54', '#FBDCA0']),
    # this design: late-afternoon sky, soft blue (0-3) through cream (4-6) to gold (7-10); every step is safe behind TEXT
    'ky_julep_sky': pk.make_ramp(['#7098CC', '#98B6D8', '#C2C8D0', '#E6CCA8', '#F6C07C', '#FFDC98']),
    # silver and frost: blue-violet shade (0-3), cool silver (4-6), frost white (7-10)
    'ky_julep_silver': pk.make_ramp(['#34325E', '#62689C', '#96A4C8', '#C6D2E0', '#EEF0EE', '#FFFDF2']),
    # the lawn and the warm rail mirrored in bare silver
    'ky_julep_lawn': pk.make_ramp(['#1C3C50', '#2E6660', '#5A9A78', '#9CC89A', '#DCECC4', '#FAFCE4']),
    'ky_julep_warm': pk.make_ramp(['#5A3C5C', '#946468', '#C89470', '#EEC080', '#FFE0A0', '#FFF6D4']),
    # crushed ice: blue hollows (0-3), pale blue (4-6), white (7-10)
    'ky_julep_ice': pk.make_ramp(['#3E6CA4', '#6EA2D0', '#A2CCE6', '#CCE6F2', '#EEF8F8', '#FFFFFF']),
    # white paint in low sun: violet shade (0-3), lilac (4-5), cream (6-10)
    'ky_julep_paint': pk.make_ramp(['#4C4672', '#7C749C', '#B0A4BC', '#E2CCC4', '#F8E6CC', '#FFF8E4']),
    # grey-blue porch boards
    'ky_julep_floor': pk.make_ramp(['#2A3052', '#48507A', '#6A769A', '#929CB0', '#C0BEBE', '#EADCC8']),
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
SUN = (0.90, -0.44)                   # toward the sun: low on the right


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
            im[on] = colours(name, whole(s, 4 if name == 'ky_julep_sky' else 2))[on]


def ridge(T, line, step, rag, seed, gold=None):
    """One hazy far ridge, paler toward its foot; rag: the depth of its rounded tree crowns; gold: the sun's column, where
    its crest is warmest."""
    top = np.round(curve(line, XX) - rag * np.abs(np.sin(XX / 2.7 + 2.6 * vn(XX, 0 * XX, 6, seed))))
    d = YY - top
    s = step + 0.35 * np.clip(d, 0, 8)
    if gold is not None:
        s = s + 1.6 * np.exp(-((XX - gold) / 15) ** 2)
    T.put(d >= 0, 'ky_hill', whole(s, 2))


# ---- hills, tree, fence, mist

def hill(T, H, seed):
    """One big soft swell of bluegrass. H: its skyline (line), the light along it (light: column, step), how far the light
    falls (fall) within how many rows (deep), the lean and width of its broad folds (lean, roll), the fine upright grass (grass)."""
    top = np.round(curve(H['line'], XX))
    on = YY >= top
    d = YY - top
    lean = XX + H['lean'] * d
    s = curve(H['light'], lean) - H['fall'] * ease(d / H['deep'])
    s = s + 0.8 * np.sin((lean + 8 * vn(XX, YY, 18, seed)) / H['roll']) * ease(d / 5)
    s = s + H['grass'] * (vn(XX + 0.3 * YY, YY * 0.36, 1.35, seed + 1) - 0.5) * ease(d / 8)
    s = s + H.get('rim', 1.6) * (d < 1)
    T.put(on, 'ky_grass', whole(np.clip(s, 1.0, 9.0), 1))
    return on


# the tree's tufts, low ones first: (right of the trunk, below the crown's middle, radius), all in crown radii
TUFTS = [(-0.60, 0.44, 0.36), (0.66, 0.42, 0.36), (0.04, 0.42, 0.40), (-0.86, 0.12, 0.32), (0.88, 0.04, 0.34), (-0.36, 0.14, 0.40),
         (0.42, 0.10, 0.42), (-0.66, -0.26, 0.34), (0.62, -0.34, 0.36), (0.02, -0.18, 0.42), (-0.28, -0.56, 0.34), (0.32, -0.62, 0.32),
         (0.00, -0.78, 0.28)]


def tree(T, cx, cy, size, foot, seed=40, low=0.8, high=8.0, pale=0.0):
    """One great round tree: a short trunk, then overlapping ragged tufts, shaded as one round form with the sun on its
    right. (cx, cy): the crown's middle; size: its radius; foot: the trunk's last row; pale: steps of haze."""
    half = max(0.6, 0.13 * size)
    for y in range(int(cy), foot + 1):
        for x in range(int(round(cx - half)), int(round(cx + half)) + 1):
            T.dot(x, y, 'ky_oak', (3.6 if x > cx + 0.3 else 1.4) + pale)
    for n, (u, v, r) in enumerate(TUFTS):
        x, y, q = cx + u * size, cy + v * size, r * size
        a = np.arctan2(YY - y, XX - x)
        d = np.hypot(XX - x, (YY - y) * 1.25) / (q * (1 + 0.55 * (vn(4 + 3 * np.cos(a), 4 + 3 * np.sin(a), 1.0, seed + n) - 0.5)))
        light = 0.62 * (XX - x) / q - 0.8 * (YY - y) / q
        s = 3.4 + 2.3 * u - 1.4 * v + 1.5 * light + 1.2 * (vn(XX, YY, 1.7, seed + 41 + n) - 0.5) + pale
        T.put(d <= 1, 'ky_leaf', whole(np.clip(s, low, high), 1))


def fence(T, F, ink=0.5, post=2.2):
    """A run of dark planks on posts over a hill. F: the ground line (line: column, row), the height in rows at each post
    (posts: (column, height), left to right) and the last column (end). The planks keep one height from post to post and step
    down with the ground one row at a time, all in the same column, so they stay whole. Four planks at a height of 7 or more,
    then three, two and one. The posts stand behind the planks, softer; where a plank runs straight past one, the gap above
    it stays open, so no plank and post make a cross."""
    foot = np.round(curve(F['line'], XX[0])).astype(int)
    posts = list(F['posts']) + [(F['end'], 0)]
    down = [x for x in range(1, N) if foot[x] > foot[x - 1]]
    for i in range(1, len(posts) - 1):                   # grow only where the ground steps down, so the top plank runs on level
        (x, high), past = posts[i], posts[i - 1]
        if high > past[1]:
            posts[i] = (min([q for q in down if q > past[0] + 1] or [x], key=lambda q: abs(q - x)), high)
    wood = T.index('ky_oak')
    mine = np.zeros((N, N), bool)
    for (x0, high), (x1, _) in zip(posts, posts[1:]):
        for x in range(max(0, x0), min(N, x1)):
            for i, r in enumerate(range(high, 0, -2)):
                if i < 4 and 0 <= foot[x] - r < N:
                    T.dot(x, foot[x] - r, 'ky_oak', ink + (0.8 if i == 0 and high >= 5 else 0))
                    mine[foot[x] - r, x] = True
    for x, high in posts[:-1]:
        if not 0 < x < N - 1:
            continue
        rows = [foot[x] - r for r in range(high) if 0 < foot[x] - r < N - 1 and not mine[foot[x] - r, x]]
        for y in rows:                                   # from the foot up; a plank never has the post on both sides of it
            if not (y + 2 in rows and mine[y + 1, x - 1] and mine[y + 1, x + 1]):
                T.step[y, x], T.name[y, x] = post, wood
            else:
                rows[rows.index(y)] = -9


# ---- the porch and what lies beyond it

def backdrop(T, P):
    """Plain afternoon sky, a hazy ridge, the lawn with its fence, and the great tree."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, r, up = P['warm']
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.6 * r)) ** 2)
    T.put(YY < N, 'ky_julep_sky', whole(np.clip(s, 0, 9.6), 4))
    for line, step, rag, seed in P['ridges']:
        ridge(T, line, step, rag, seed)
    hill(T, P['lawn'], 11)
    fence(T, P['fence'], 1.2, 3.0)
    tree(T, *P['tree'], seed=40, low=2.4, high=7.6, pale=0.9)


def porch(T, P):
    """The porch floor beyond the rail, the post and the broad white rail across the bottom."""
    edge = P['floor']
    on = YY >= edge
    depth = (YY - edge) / max(1, P['rail'] - edge)
    # boards run toward the lawn and lean out from a point far off to the right
    board = np.floor((XX - P['vanish']) / (0.35 + 0.65 * np.clip(depth, 0, 1.2)) / 7.0)
    s = 4.2 + 0.7 * (_hash(board, 0 * board, 3) > 0.5) + 0.8 * (YY < edge + 1) + 0.6 * ((XX - 40) / 24)
    T.put(on, 'ky_julep_floor', whole(s, 2))
    x0, x1 = P['post']
    tone = {0: 3.6, 1: 5.2}
    for x in range(x0, min(N, x1 + 1)):
        col = (XX == x) & (YY < P['rail'] + 1)
        T.put(col, 'ky_julep_paint', tone.get(x - x0, 6.4 if x - x0 < 4 else 7.4))
    top, lip, n = P['rail'], P['lip'], N
    t = (YY - top) / (lip - top)
    T.put(YY >= top, 'ky_julep_paint', whole(np.where(XX + 2.2 * (YY - top) > P['sun'], 7.4, 4.6) + 0.5 * (t < 0.2), 2))
    T.put(YY >= lip, 'ky_julep_paint', 8.4)
    T.put(YY >= lip + 1, 'ky_julep_paint', 4.6)
    T.put(YY >= lip + 2, 'ky_julep_paint', 3.4)
    T.put(YY >= lip + 4, 'ky_julep_paint', 2.2)


# Rocking chairs by hand, facing left, the last row on the floor: level (0), tipped back (1) and tipped forward (-1).
# H lit wood, w wood, d wood in shade.
CHAIR = {
    True: {
        0: ['......HHHHH.',
            '......HdHdH.',
            '......HdHdH.',
            '......HdHdH.',
            '......HdHdH.',
            'HHHHHHHdHdH.',
            'w....wHHHHH.',
            'w....w...dw.',
            'HHHHHHHHHHw.',
            'dddddddddd..',
            '.w.d....w.d.',
            '.w.d....w.d.',
            '.w.d....w.d.',
            'ww......w..w',
            '.wwwwwwwwww.'],
        1: ['.......HHHHH',
            '.......HdHdH',
            '.......HdHdH',
            '.......HdHdH',
            'HHHHHHHHdHdH',
            'w....w.HdHdH',
            'w....w.HHHHH',
            'HHHHHw...dw.',
            'dddddHHHHHw.',
            '.w.d.ddddd..',
            '.w.d....w.d.',
            '.w.d....w.d.',
            'ww.d....w.d.',
            '.ww.....w.d.',
            '...wwwwwwwww'],
        -1: ['.....HHHHH..',
            '.....HdHdH..',
            '.....HdHdH..',
            '.....HdHdH..',
            '.....HdHdH..',
            '.....HdHdH..',
            'HHHHHHHHHH..',
            'w...w....dw.',
            'w....HHHHHw.',
            'HHHHHddddd..',
            'dddd....w.d.',
            '.w.d....w.d.',
            '.w.d....w.dw',
            '.w.d....w.w.',
            'wwwwwwwww...'],
    },
    False: {
        0: ['......HHHH..',
            '......HdHd..',
            '......HdHd..',
            '......HdHd..',
            '.HHHHHHdHd..',
            '.w...wHHHH..',
            'HHHHHHHHHH..',
            'ddddddddd...',
            '.w.d....wd..',
            '.w.d....wd..',
            'ww......w..w',
            '.wwwwwwwwww.'],
        1: ['.......HHHH.',
            '.......HdHd.',
            '.......HdHd.',
            '.HHHHHHHdHd.',
            '.w...w.HdHd.',
            'HHHHHw.HHHH.',
            'dddddHHHHH..',
            '.w.d.dddd...',
            '.w.d....wd..',
            'ww.d....wd..',
            '.ww.....wd..',
            '...wwwwwwwww'],
        -1: ['.....HHHH...',
            '.....HdHd...',
            '.....HdHd...',
            '.....HdHd...',
            '.....HdHd...',
            '.HHHHHHHH...',
            '.w...HHHHH..',
            'HHHHHdddd...',
            'dddd....wd..',
            '.w.d....wd.w',
            '.w.d....w.w.',
            'wwwwwwwww...'],
    },
}

WOOD = {'H': 8.2, 'w': 6.4, 'd': 3.8}


def seat(T, art, x0, foot, tilt, light):
    T.sprite(CHAIR[art][tilt], x0, foot, {ch: ('ky_oak', s) for ch, s in WOOD.items()}, light=light)


# ---- the cup

def cup_space(C):
    """For every pixel: u across the cup (-1 left edge, 1 right edge), t rows below the front of the rim, and whether it is
    on the cup. C: middle column, front rim row, front foot row, half widths at rim and foot, depth of the curve."""
    cx, top, foot, a, b, bow = C['cx'], C['top'], C['foot'], C['rim'], C['base'], C['bow']
    half = a + (b - a) * np.clip((YY - top) / (foot - top), 0, 1)
    far = np.abs(XX - cx)
    t = np.round(YY - top + bow * (1 - np.sqrt(np.clip(1 - (far / (half + 2)) ** 2, 0, 1))))
    band = (t < C['band']) | (t > foot - top - C['band'])
    half = half + band                                      # the bands stand out a pixel on each side
    return (XX - cx) / half, t, (far <= half) & (t >= 0) & (t <= foot - top)


def mirror(u, t, high):
    """Bare silver: the ramp and step of what it mirrors at each place, in plain upright bands."""
    edges = [-1.01, -0.84, -0.58, -0.22, 0.04, 0.20, 0.56, 0.80, 1.01]
    ramps = ['silver', 'silver', 'lawn', 'silver', 'silver', 'silver', 'warm', 'silver']
    steps = [4.0, 0.6, 3.2, 6.6, 1.8, 9.8, 6.0, 1.6]
    return [((u > lo) & (u <= hi), 'ky_julep_' + r, s) for lo, hi, r, s in zip(edges, edges[1:], ramps, steps)]


def silver(T, C, p):
    """The cup at pose p: bare silver, then the frost over its middle, the drop and its track."""
    u, t, on = cup_space(C)
    high = C['foot'] - C['top']
    for where, name, step in mirror(u, t, high):
        T.put(on & where, name, step)
    # frost: a soft white bloom with ragged edges, cool on the left and bright where the sun reaches it
    lo, hi = C['frost']
    rag = 2.2 * (vn(XX, 0 * XX, 2.3, 5) - 0.5)
    frosted = on & (t >= lo + rag) & (t <= hi + 1.4 * rag)
    bloom = 4.6 + 3.6 * np.exp(-((u - 0.38) / 0.42) ** 2) - 2.5 * ease((-0.30 - u) / 0.6) - 2.4 * ease((u - 0.72) / 0.3)
    bloom = bloom + 0.9 * (vn(XX, YY, 2.2, 8) - 0.5) - 0.8 * ((t <= lo + rag + 1) | (t >= hi + 1.4 * rag - 1))
    T.put(frosted, 'ky_julep_silver', whole(np.clip(bloom, 1, 9.6), 1))
    # beaded bands at rim and foot
    for r0, rows in ((0, C['band']), (high - C['band'] + 1, C['band'])):
        for j in range(rows):
            row = on & (t == r0 + j)
            base = [9.0, 5.6, 1.6][j]
            s = base + 1.4 * np.exp(-((u - 0.38) / 0.3) ** 2) - 3.2 * ease((-0.2 - u) / 0.7) - 1.6 * ease((u - 0.75) / 0.3)
            if j == 1:
                s = s + 1.6 * (np.mod(XX - C['cx'], 2) < 1) * (np.abs(u) < 0.9)
            T.put(row, 'ky_julep_silver', whole(np.clip(s, 0.5, 9.8), 1))
    # an old track that stays clear, and the new one
    x0 = C['old'][0]
    for r in range(C['old'][1], hi):
        wet(T, C, x0, r, 0.35 + 0.4 * ease((r - C['old'][1]) / 5))
    x1 = C['run'][0]
    a, b = C['run'][1], C['run'][2]
    for r in range(a, b + 1):
        wet(T, C, x1, r, clear(p, (r - a) / (b - a)))
    size, at = drop(p)
    if size:
        row = C['top'] + a + at * (b - a)
        bead(T, x1, int(round(row)), size)


def clear(p, v):
    """How clear the track is at v (0 top, 1 foot) at pose p: 1 just after the drop, and frosted again from the top down."""
    if p <= GATHER[1]:
        return 0.0
    passed = drop(p)[1]
    if v > passed + 1e-6:
        return 0.0
    return float(np.clip(1 - (p - 19 - 5 * v) / 5, 0, 1))


GATHER, RUN = (2, 6), (6, 14)         # the drop's poses: gathering, then running


def drop(p):
    """The drop's size (0 none, 1 small, 2 whole) and how far down the cup it has run (0..1)."""
    if p < GATHER[0]:
        return 0, 0.0
    if p < GATHER[1]:
        return (1 if p < GATHER[0] + 2 else 2), 0.0
    if p <= RUN[1]:
        return 2, (p - RUN[0]) / (RUN[1] - RUN[0])
    return (2 if p < 17 else 1 if p < 19 else 0), 1.0


def wet(T, C, x, r, a):
    """One row of clear track, 2 px wide, at strength a: the bare silver shows through, deep blue with a bright edge."""
    y = C['top'] + r
    for i, s in ((0, 1.6), (1, 4.0)):
        if a > 0.02:
            q = (int(y), int(x + i))
            was, T.name[q] = T.step[q], T.index('ky_julep_silver')
            T.step[q] = round((was + (s - was) * a) * 2) / 2


def bead(T, x, y, size):
    """The drop: bright above, with a dark foot."""
    if size == 1:
        T.dot(x, y, 'ky_julep_silver', 2.6)
        T.dot(x + 1, y, 'ky_julep_silver', 10)
        return
    for dx, dy, s in ((0, -1, 4.0), (1, -1, 10), (0, 0, 2.0), (1, 0, 10), (2, 0, 4.0), (0, 1, 1.0), (1, 1, 3.4)):
        T.dot(x + dx, y + dy, 'ky_julep_silver', s)


# ---- ice, straw and mint

# The crushed ice by hand, two staggered ranks of blocks, its last row just above the front of the rim: k, m hollows, n, p, q facets, w white, g a gold glint;
# 1, 2 and 3 are the pieces that glint, one after another.
ICE = {
    True: ['..qqqq....wwwwn....',
           '..pppnkmqqpp1nkqqq.',
           'qqqnpnkqqqqk1nkppnk',
           'pp2nkwwwwnkqqqqnkqq',
           'p22nkpppnnkpp33nkpn',
           'ppnmkppnnmkpgpnmkpm'],
    False: ['..qqq..wwwn....',
            '..ppnkqp11nkqq.',
            'qqnkwwwnkqqqnkq',
            'p2nkppnnkp33nkp'],
}
FACET = dict(k=0.6, m=1.4, n=2.8, p=5.2, q=7.6, w=10.0)
GLINTS = {'1': 1, '2': 11, '3': 22}   # piece: the pose its glint begins


def ice(T, C, p, art, near=False):
    """The crushed ice, filling the cup from side to side; near: only the pieces in front of the sprig's foot."""
    cx, top = C['cx'], C['top']
    u = (XX - cx) / (C['rim'] + 2)
    bend = np.sqrt(np.clip(1 - u ** 2, 0, 1)) * C['bow']
    front = np.round(top - C['bow'] + bend)                  # the first row of the rim's near side
    rows = ICE[art]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = cx - len(row) // 2 + i, top - len(rows) + j
            if ch == '.' or y >= front[y, x] or (near and j < len(rows) // 2):
                continue
            if ch == 'g':
                T.dot(x, y, 'ky_julep_warm', 8.0)
            elif ch in GLINTS:
                T.dot(x, y, 'ky_julep_ice', 4.6 + glint(ch, p))
            else:
                T.dot(x, y, 'ky_julep_ice', FACET[ch])


def glint(piece, p):
    """A soft glint: up over three poses and down over three, once a loop."""
    return {1: 1.8, 2: 3.6, 3: 5.4, 4: 5.4, 5: 3.6, 6: 1.8}.get((p - GLINTS[piece]) % BEATS, 0)


def straw(T, S):
    """One short silver straw, two pixels wide."""
    (x0, y0), (x1, y1) = S
    for y in range(int(y1), int(y0) + 1):
        x = x0 + (x1 - x0) * (y - y0) / (y1 - y0)
        T.dot(round(x), y, 'ky_julep_silver', 1.4)
        T.dot(round(x) + 1, y, 'ky_julep_silver', 8.4)
    T.dot(round(x1), y1, 'ky_julep_silver', 5.0)
    T.dot(round(x1) + 1, y1, 'ky_julep_silver', 10)


SUB = 6


def leaf(L, base, angle, long, wide, bend=0.0, light=0.0, seed=0):
    """One mint leaf into the layer L: broad, pointed and toothed, one half lit and one in shade, with a pale rib and
    slanting veins. base: where it leaves the stem; angle: degrees up from the right; bend: how far the tip droops."""
    g = (np.arange(N * SUB) + 0.5) / SUB - 0.5
    gx, gy = np.meshgrid(g, g)
    a = math.radians(angle)
    dx, dy = gx - base[0], gy - base[1]
    s = (dx * math.cos(a) - dy * math.sin(a)) / long
    q = -(dx * math.sin(a) + dy * math.cos(a)) + bend * np.clip(s, 0, 1) ** 2          # + : the side turned counter-clockwise
    h = 0.5 * wide * np.clip(np.sin(math.pi * np.clip(s, 0, 1) ** 0.72), 0, 1) ** 0.8
    h = h * (1 + 0.10 * np.sign(np.sin(2 * math.pi * (s * long / 2.6 + seed * 0.3))))
    on = (s > 0) & (s < 1) & (np.abs(q) <= h)
    up = math.cos(a) * 0.8 - math.sin(a) * 0.6                                         # does the counter-clockwise side face the sun
    side = np.where(q > 0, 1, -1) * (1 if up >= 0 else -1)
    tone = np.where(side > 0, 7.0, 3.6) + light
    vein = np.mod(s * long - 0.9 * np.abs(q), 2.8) < 0.9
    tone = tone - 1.2 * vein * (np.abs(q) > 0.4)
    tone = np.where((np.abs(q) < 0.45) & (s < 0.86), 8.0 + light, tone)
    share = on.reshape(N, SUB, N, SUB).mean((1, 3))
    mean = (tone * on).reshape(N, SUB, N, SUB).sum((1, 3)) / np.maximum(1, on.reshape(N, SUB, N, SUB).sum((1, 3)))
    body = share >= 0.5
    rim = body & ~np.roll(body, -1, 0)                        # its lower edge is dark, so each leaf stands clear of the next
    seam = np.zeros((N, N), bool)                             # and a dark line where it lies over a leaf behind it
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        seam |= np.roll(body, (dy, dx), (0, 1))
    L.put(seam & ~body & (L.name == L.index('ky_leaf')), 'ky_leaf', 1.4)
    L.put(body, 'ky_leaf', whole(np.where(rim & (mean < 6.5), 1.6, mean), 1))


# The face's smaller sprig by hand, still and in the breeze: R rib, L lit half, l and d shaded, k the dark between leaves and the
# stem. Only its lowest pair of leaves moves, for the rest stands beside the date.
SPRIG = {
    False: ['......L.......',
            '.....lLL......',
            '....dlRLL.....',
            '....dlRLL.....',
            '....ddRLLk....',
            '.ll.kdRLkLLLL.',
            'lRLLkkdkLLRRLl',
            'dlRRLkkLRRLlld',
            '.dllRRkRLlldd.',
            '..dddllkdddd..',
            '..LLkddkk.....',
            '.LRRLLkkLLLL..',
            '.dllRlkdRRlll.',
            '...lllkkdddd..',
            '......k.......',
            '......k.......',
            '......k.......',
            '......k.......'],
    True: ['......L.......',
           '.....lLL......',
           '....dlRLL.....',
           '....dlRLL.....',
           '....ddRLLk....',
           '.ll.kdRLkLLLL.',
           'lRLLkkdkLLRRLl',
           'dlRRLkkLRRLlld',
           '.dllRRkRLlldd.',
           '..dddllkdLLl..',
           '.LL.kddkLRRll.',
           'LRRLLkkRRlldd.',
           'dlllRRkdddd...',
           '..ddddkk......',
           '......k.......',
           '......k.......',
           '......k.......',
           '......k.......'],
}
LEAF = dict(R=8.6, L=7.2, l=5.6, d=3.2, k=1.4)


def mint(T, M, sway):
    """The sprig: a curved stem with its leaves in pairs, the farther ones first; sway: 0 still, 1 the breeze at its height."""
    if 'sprite' in M:
        T.sprite(SPRIG[sway >= 1], *M['sprite'], {ch: ('ky_leaf', s) for ch, s in LEAF.items()})
        return
    x0, y0 = M['root']
    U = Tones()
    for v in np.linspace(0, 0.95, 40):
        px, py = stem(M, v, sway)
        U.dot(x0 + px, y0 + py, 'ky_leaf', 2.6)
    for (along, off, angle, long, wide, bend, light) in M['leaves']:
        px, py = stem(M, along, sway)
        leaf(U, (x0 + px + off[0], y0 + py + off[1]), angle - sway * M['turn'] * (0.4 + along), long, wide, bend, light, seed=along * 7 + angle)
    T.put(U.step >= 0, 'ky_leaf', U.step)


def stem(M, v, sway):
    """A place on the stem, v from 0 at the ice to 1 at its tip."""
    dx, dy = M['tip']
    return dx * v ** 1.2 + sway * M['push'] * v ** 1.5, dy * v


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 0.6), (10, 2.8), (19, 5.6), (26, 7.6)], warm=(50, 20, 24, 1.2),
        ridges=[([(0, 20.5), (14, 19.2), (30, 20.6), (46, 19), (64, 20)], 4.6, 0.0, 30)],
        lawn=dict(line=[(0, 24.4), (16, 23.4), (34, 23.0), (50, 23.4), (64, 24.6)], light=[(-10, 3.6), (14, 4.2), (34, 5.4), (64, 6.6), (90, 6.6)],
                  fall=1.8, deep=16, lean=-1.2, roll=6.0, grass=0.7),
        fence=dict(line=[(0, 31), (20, 30.2), (40, 30.0), (64, 31.4)], posts=[(2, 4), (10, 4), (36, 4), (43, 4), (50, 4)], end=64),
        tree=(48, 13, 8.2, 23),
        floor=43, vanish=78, rail=50, lip=59, post=(59, 63), sun=53,
        chairs=[(47, 46, -0.7, False), (34, 47, 0.0, True)],
        cup=dict(cx=21, top=31, foot=56, rim=10, base=8, bow=2.4, band=3, frost=(7, 20), old=(26, 11), run=(20, 7, 21)),
        straw=((27, 29), (31, 15)),
        mint=dict(root=(17, 29), tip=(-2, -16), push=-1.0, turn=-7, leaves=[
            (0.34, (0, 0), 168, 9, 6.5, -0.5, -0.8), (0.38, (0, 0), 24, 8.5, 6, 0.6, -0.8),
            (0.66, (0, 0), 150, 10, 7.5, -0.5, 0.0), (0.70, (0, 0), 36, 10, 7.5, 0.6, 0.4),
            (0.94, (0, 1), 100, 9.5, 6.5, 0, 0.8)])),
    False: dict(
        sky=[(0, 0.0), (10, 0.6), (20, 2.8), (32, 7.2)], warm=(50, 29, 22, 1.0),
        ridges=[([(0, 27.8), (30, 28.8), (64, 27.8)], 4.6, 0.0, 30)],
        lawn=dict(line=[(0, 32.4), (16, 31.4), (34, 31.0), (50, 31.4), (64, 32.4)], light=[(-10, 3.6), (14, 4.2), (34, 5.4), (64, 6.6), (90, 6.6)],
                  fall=1.8, deep=15, lean=-1.2, roll=6.0, grass=0.7),
        fence=dict(line=[(0, 37.6), (20, 36.8), (40, 36.6), (64, 37.8)], posts=[(2, 3), (10, 3), (32, 3), (40, 3), (49, 3)], end=64),
        tree=(51, 26.2, 5.0, 31),
        floor=47, vanish=78, rail=53, lip=60, post=(60, 63), sun=55,
        chairs=[(47, 49, -0.6, False), (36, 50, 0.0, True)],
        cup=dict(cx=16, top=40, foot=59, rim=8, base=6.4, bow=2.0, band=3, frost=(6, 14), old=(20, 8), run=(15, 6, 15)),
        straw=((21, 39), (24, 30)),
        mint=dict(sprite=(6, 39))),
}

BREEZE = {14: 0.5, 15: 1, 16: 1, 17: 1, 18: 0.5, 19: 0, 20: 0.5, 21: 0.5, 22: 0}
ROCK = {16: 1, 17: 1, 18: 0, 19: -1, 20: -1, 21: 0, 22: 1, 23: 1, 24: 0, 25: -1, 26: -1, 27: 0}


def shadows(P, art):
    """Where the cup, the straw and the chairs keep the low sun off the rail and the floor, in steps."""
    out = np.zeros((N, N))
    C = P['cup']
    # on the rail the cup's shadow runs off to the left, with a soft far edge
    y0 = C['foot'] - 1
    for y in range(P['rail'], P['lip']):
        reach = C['cx'] + C['base'] * 0.4
        if y0 - 3.4 - 0.10 * (C['cx'] - 0) <= y <= y0 + 0.6:
            out[y] = np.where((XX[0] <= reach) & (y >= y0 - 3.4 - 0.10 * (C['cx'] - XX[0])) & (y <= y0 + 0.8 - 0.16 * (C['cx'] - XX[0])), -3.0, 0)
    for x, foot, _, _ in P['chairs']:
        wide = len(CHAIR[art][0][0])
        on = (YY >= foot - 1) & (YY <= foot) & (XX >= x - 5) & (XX <= x + wide - 3) & (YY < P['rail'])
        out = np.where(on, -2.0, out)
    return out


_STILL = {}


def still(art):
    """The parts that never change."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        backdrop(T, P)
        porch(T, P)
        dark = shadows(P, art)
        fits = np.isin(T.name, [T.index('ky_julep_paint'), T.index('ky_julep_floor')])
        T.step = np.where(fits, np.clip(T.step + dark, 0.5, 10), T.step)
        _STILL[art] = T
    return _STILL[art]


def frame_at(p, art):
    P, S = PLAN[art], still(art)
    T = Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    for x, foot, light, rocks in P['chairs']:
        seat(T, art, x, foot, ROCK.get(p, 0) if rocks else 0, light)
    rail = YY >= P['rail']
    T.step[rail], T.name[rail] = S.step[rail], S.name[rail]
    silver(T, P['cup'], p)
    straw(T, P['straw'])
    ice(T, P['cup'], p, art)
    mint(T, P['mint'], BREEZE.get(p, 0))
    ice(T, P['cup'], p, art, near=True)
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
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'porch')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('ky_julep_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
