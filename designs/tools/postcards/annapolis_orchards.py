"""annapolis-orchards: apple orchards in new leaf roll down the Annapolis Valley on a June evening, in the Nova Scotia series.

The picture. Mid June, the blossom over, a low sun on the right and off the panel. Rows of round apple trees on short trunks run down a gentle slope, through the cool hollow and up the next one, smaller with
distance: gold on their sunny sides, violet green in their long shadows. Behind them North Mountain, a long level wooded ridge, lies right across the panel in violet and rose. Near us stand four box beehives
(three on the face) in pale unlike colours, a patch of clover, and a small wooden farm stand under a striped cloth, with strawberries, rhubarb and honey on its counter.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A buyer at the stand is handed a basket and walks off to the right; another comes from the right, takes one and leaves; the first
place is filled again as the loop ends. The bees fly from the hives to the clover and back, a swallow dives to the tops of the far trees and climbs away, and the shadow of one small cloud slides over the rows.

The face. The same land lies lower and flatter, with plain evening sky behind the clock and the date. Nothing at x 10-54 above row 28 changes.

TEXT, the ns_ ramps of the first list and the first helpers come from the series' opener, lupin_road.py.
Parts to reuse: orchard (rows laid by hand, with TREES and near_tree), ridge, hive, stand, BUYER with VISIT, SWALLOW, cloud_shade; ramps ns_valley_ridge, ns_valley_leaf, ns_valley_grass.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'annapolis-orchards'
FRAMES, SPEED = 48, 200
META = {"title": "Annapolis Valley", "category": "nature",
        "description": "Evening light on the apple orchards of Nova Scotia's Annapolis Valley: rows of trees in new leaf, bees at their hives, a small "
                       "farm stand, and North Mountain across the valley. #novascotia #orchard #pixelart"}
TEXT = ('#2C0E58', '#620A2C')           # the series' day and evening pair: a clock in deep lupin violet, a date in mailbox wine
TEXT_MIN_LUMA = 0.32                    # every pixel behind the text is at least this bright

# Ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # the series' own, from its opener, lupin_road.py
    'ns_evening': pk.make_ramp(['#7C90DC', '#A8A4E4', '#D6B2DE', '#FAB8B8', '#FFCC90', '#FFEEB4']),
    'ns_fog': pk.make_ramp(['#7C9CCC', '#9CB8E0', '#BCD0EC', '#D8E4F4', '#EEF0F6', '#FFFCF2']),
    'ns_apple': pk.make_ramp(['#1A4258', '#24785A', '#54AC50', '#98CE5C', '#D2EA88', '#FCFCCC']),
    'ns_pink': pk.make_ramp(['#4A1250', '#8C2472', '#D0448E', '#F47CB0', '#FFB4CE', '#FFEAEC']),
    'ns_red': pk.make_ramp(['#440E3E', '#8E1A40', '#D62A3A', '#F85844', '#FFA078', '#FFE2C0']),
    'ns_ochre': pk.make_ramp(['#6C2A40', '#B45A2C', '#E88E28', '#FFBC3C', '#FFDE80', '#FFF8D4']),
    'ns_blue': pk.make_ramp(['#141C60', '#1C4298', '#2874D0', '#58A8EC', '#A4D6FA', '#F2FAF4']),
    'ns_white': pk.make_ramp(['#5C76B8', '#8CA6D8', '#BCCEEC', '#E0E8F4', '#FCF2E6', '#FFFEF4']),
    'ns_wharf': pk.make_ramp(['#2C1844', '#5E3858', '#965E60', '#C69078', '#ECC69C', '#FFEECC']),
    'ns_roof': pk.make_ramp(['#10143C', '#242C64', '#444C90', '#747EB8', '#B0B0D4', '#FFDEC8']),
    'ns_lamp': pk.make_ramp(['#3C1850', '#8E3054', '#E05E38', '#FFA236', '#FFD66C', '#FFF8D2']),
    'ns_skin': pk.make_ramp(['#3A182E', '#6C3432', '#A45A3A', '#D88C60', '#FABE98', '#FFE8D4']),
    'ns_wool': pk.make_ramp(['#40183E', '#84303E', '#CA5E3A', '#F0984E', '#FAD28E', '#FFF6DE']),
    'ns_denim': pk.make_ramp(['#10163E', '#1C346C', '#34609E', '#6496CA', '#ACCEE8', '#FCF8EA']),
    'ns_lupin': pk.make_ramp(['#281450', '#482490', '#6E3CC4', '#986CE8', '#C8A8F8', '#F6E8FF']),
    # this design's own. North Mountain in low sun: deep violet (0-2), violet (3-4), mauve (5-6), rose (7-8), rose gold (9-10)
    'ns_valley_ridge': pk.make_ramp(['#3C3484', '#5A4AA0', '#8466B8', '#B884BC', '#E8A4B0', '#FFD0A4']),
    # apple leaf in evening sun: violet blue (0-1), blue green (2-3), green (4-5), new leaf (6-7), gold on it (8-10)
    'ns_valley_leaf': pk.make_ramp(['#22386A', '#22705E', '#48A04C', '#94C84C', '#E4DC60', '#FFF2A4']),
    # orchard grass in the evening: violet (0-1), blue green (2-3), green (4-5), sunny green (6-7), gold on it (8-10)
    'ns_valley_grass': pk.make_ramp(['#2C2A6C', '#2C5080', '#34846C', '#6CB058', '#BCD05C', '#FFEC98']),
})
FINE = ('ns_evening',)                # laid in quarter steps; the others in half steps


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
SUN = (0.80, -0.60)                   # toward the sun: high on the right, off the panel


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- sky, fog and far land

def sky(T, stops, glow=None, ramp='ns_day'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud_bars(T, bars, ramp='ns_fog'):
    """Long level bars of cloud: (from column, to column, row of the underside, depth, step of the body). Level below, stepped above, tapering at both ends, lit on top."""
    for i, (a, b, row, deep, step) in enumerate(bars):
        u = (XX - a) / (b - a)
        tall = np.maximum(1, np.round(deep * np.clip(np.sin(math.pi * np.clip(u, 0, 1)) * 1.5, 0, 1) * (0.55 + 0.75 * vn(XX, 0 * XX, 9.0, i))))
        on = (u >= 0) & (u <= 1) & (YY <= row) & (YY > row - tall)
        T.put(on, ramp, whole(step + 1.2 * (YY <= row - tall + 1) * (tall > 1), 2))


# ---- North Mountain and the valley floor

def ridge(T, crest, foot, folds, seed=5):
    """The long level wooded ridge: crest (column, row) points, the row of its foot; folds: shallow wooded hollows, (column at the crest, column at the foot, width, depth in steps), each leaning
    down to the left, its left bank facing the sun. The crest catches the light; the whole ridge sinks into violet haze toward its foot."""
    line = curve(crest, XX)
    top = np.round(line)
    on = (YY >= top) & (YY <= foot)
    u = np.clip((YY - top) / np.maximum(1, foot - top), 0, 1)
    s = 6.3 - 2.6 * u
    for a, b, wide, deep in folds:                           # a band of shade with ragged sides, as wide at the top as at the foot, and a paler bank beside it
        d = XX - (a + (b - a) * u) - 3.4 * (vn(XX * 0.6, YY * 0.9, 2.2, seed + 2) - 0.5)
        s = s - deep * ((d > 0) & (d < wide) & (YY > top + 1)) + 0.5 * deep * ((d <= 0) & (d > -0.4 * wide))
    s = s + 0.9 * (vn(XX + 0.5 * YY, YY * 1.3, 1.9, seed + 4) - 0.5)
    s = np.where(YY == top, 7.6, np.where(YY == top + 1, np.maximum(s, 6.6), s))
    T.put(on, 'ns_valley_ridge', whole(np.clip(s, 1.6, 9), 1.5))


def floor(T, fields, hedges):
    """The valley floor: fields, (corners, ramp, step), and hedgerows of far round trees, (first column, last column, row, height, step)."""
    for pts, ramp, step in fields:
        T.put(poly(pts), ramp, step)
    for i, (a, b, row, tall, step) in enumerate(hedges):
        h = np.round(tall * (0.45 + 0.75 * vn(XX, 0 * XX, 2.4, 40 + i)))
        on = (XX >= a) & (XX <= b) & (YY <= row) & (YY > row - np.maximum(1, h))
        T.put(on, 'ns_valley_grass', whole(step + 1.6 * (YY <= row - h + 1) + 0.8 * (vn(XX, YY, 1.7, 50 + i) > 0.6)))


# ---- the orchard: rows laid by hand, down the near slope and up the next

def row_line(pts, per=40):
    """A smooth curve through hand-laid (column, row) points, as an array of close points."""
    t = np.linspace(0, len(pts) - 1, per * (len(pts) - 1))
    k = list(range(len(pts)))
    return np.stack([curve(list(zip(k, [q[i] for q in pts])), t) for i in (0, 1)], 1)


# one apple tree for each size, by hand, two or three of each: low round heads with the sun on the right. j .. s the steps 0 .. 9 of ns_valley_leaf, t trunk
TREES = {2: [['pr', 'mo'], ['rs', 'np']],
         3: [['.r.', 'oqs', 'mnp', '.t.'], ['.rr', 'nqr', '.mo', '.t.'], ['.q.', 'prs', 'mop', '..t']],
         4: [['.qr.', 'oprs', 'mnpq', '.ln.', '.t..'], ['..rr', '.oqs', 'nmpq', 'lmo.', '..t.'], ['.rr.', 'oqrs', 'lnpr', '.mn.', '.t..']],
         5: [['..rr.', '.oqrs', 'npoqr', 'lmnpq', '.lmn.', '..t..', '..t..'], ['.qr..', 'oprrs', 'nnpqs', '.lnop', '.lm..', '..t..', '..t..'], ['..qrr', 'opqqs', 'mnpor', 'lmnq.', '..mn.', '..t..', '..t..']],
         7: [['...rr..', '.oqrrs.', 'npoqprs', 'mnpqoqr', 'lmnopnq', '.lmlno.', '..lt...', '...t...', '...t...'],
             ['..qrr..', '.pprqrs', 'noqopss', 'lmnpqor', '.lnmop.', '.kl.mn.', '...t...', '...tt..', '...t...'],
             ['....rr.', '.pqrqrs', 'nopqrps', 'mmnoqqr', 'klnmopq', '.kl.ln.', '...tt..', '...t...', '...t...']]}


def tree(T, x, foot, wide, seed):
    """An apple tree of the far and middle rows, `wide` pixels across."""
    size = min(TREES, key=lambda w: abs(w - wide))
    rows = TREES[size][int(_hash(seed, 3.0, 1) * len(TREES[size]))]
    light = round(2 * (_hash(seed, 5.0, 2) - 0.5)) * 0.5
    T.sprite(rows, int(round(x - size / 2 + 0.01)), foot, inks('ns_valley_leaf', light=light, t=('ns_wharf', 2.0)))


# the crowns of the near trees: overlapping leafy clouds on their boughs, back to front, (across, up, radius) in shares of the crown's half width
CROWNS = [[(-0.42, 1.18, 0.40), (0.34, 1.26, 0.42), (-0.04, 1.40, 0.40), (-0.68, 0.78, 0.38), (0.66, 0.86, 0.40), (0.05, 0.92, 0.46), (-0.34, 0.60, 0.34), (0.42, 0.56, 0.32)],
          [(-0.30, 1.30, 0.40), (0.44, 1.10, 0.42), (-0.66, 0.94, 0.36), (0.08, 1.02, 0.44), (0.74, 0.70, 0.34), (-0.44, 0.62, 0.38), (0.22, 0.62, 0.34)],
          [(0.12, 1.36, 0.42), (-0.46, 1.10, 0.42), (0.58, 1.02, 0.40), (0.02, 0.88, 0.42), (-0.74, 0.70, 0.32), (0.64, 0.58, 0.30), (-0.26, 0.56, 0.32)]]


def near_tree(T, x, foot, wide, kind, seed):
    """A near apple tree: a short forked trunk, then its crown as separate leafy clouds, each lit at its upper right over a dark foot, with gaps where boughs and sky show."""
    r = wide / 2.0
    tall = 1.0 * r
    for k in range(int(tall * 1.1) + 1):                      # the trunk, and two boughs that leave it at unlike heights
        y = foot - k
        T.dot(x - 1, y, 'ns_wharf', 2.0)
        T.dot(x, y, 'ns_wharf', 4.6)
        if k > 0.42 * tall:
            T.dot(x + (k - 0.42 * tall) * 0.8, y, 'ns_wharf', 4.6)
        if k > 0.62 * tall:
            T.dot(x - 1 - (k - 0.62 * tall) * 0.9, y, 'ns_wharf', 2.0)
    for i, (a, up, rad) in enumerate(CROWNS[kind]):
        cx, cy, c = x + a * r, foot - 0.32 * tall - up * r * 0.86, rad * r
        dx, dy = (XX - cx) / c, (YY - cy) / (0.82 * c)
        rough = 0.5 * (vn(XX + 13 * i, YY + 7 * i, 1.7, seed + i) - 0.5)
        on = np.hypot(dx, dy) + rough < 1.0
        s = 5.2 + 2.5 * (0.72 * dx - 0.70 * dy) + 1.5 * a + 0.9 * (up - 1.0) + 0.9 * (vn(XX + 5 * i, YY, 2.0, seed + 20 + i) - 0.5)
        T.put(on, 'ns_valley_leaf', whole(np.clip(s, 1.2, 9)))


def orchard(T, O):
    """The grass, the rows and their long shadows. O: crest, the far edge of the orchard (column, row); rows: each row of trees as (column, row) points where its trunks stand, from the left; size: (row, crown width in px)
    points, how large a tree is whose trunk stands there; gap: the space from tree to tree in crown widths; cast: how far a shadow reaches to the left, in crown widths; missing: (row, tree) that are not there."""
    top = np.round(curve(O['crest'], XX))
    on = YY >= top
    wide = lambda y: np.interp(y, *zip(*O['size']))
    lines = [row_line(p) for p in O['rows']]
    near = np.full((N, N), 99.0)
    for L in lines:                                          # how far each pixel lies from the nearest row, in crown widths
        d = np.min(np.hypot(XX[..., None] - L[:, 0], 1.5 * (YY[..., None] - L[:, 1])), -1) / wide(YY)
        near = np.minimum(near, d)
    s = 5.4 + 0.7 * (vn(XX * 0.45, YY, 2.6, 61) - 0.5) - 1.5 * (near < 0.42) + 1.4 * (near > 0.80)
    x, y, rx, ry = O['hollow']                               # cool in the hollow between the slopes, warm on the next slope's shoulder
    s = s - 0.9 * np.exp(-((XX - x) / rx) ** 2 - ((YY - y) / ry) ** 2) + 0.9 * np.clip((XX - 34) / 20, 0, 1) * np.clip((y - YY) / 10, 0, 1)
    T.put(on, 'ns_valley_grass', whole(np.where(YY == top, 7.0, np.clip(s, 1, 8.5)), 2))
    stand = []
    for j, L in enumerate(lines):
        go, n = 0.0, 0
        run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(L, axis=0).T))])
        while go < run[-1]:
            x, y = (float(np.interp(go, run, L[:, i])) for i in (0, 1))
            w = float(wide(y)) * (0.86 + 0.28 * _hash(float(j), float(n), 9))
            if (j, n) not in O['missing'] and y >= np.interp(x, *zip(*O['crest'])) - 0.5:
                stand.append((y, x, w, j * 31 + n))
            go, n = go + float(wide(y)) * O['gap'] * (0.88 + 0.3 * _hash(float(j), float(n), 8)), n + 1
    for y, x, w, _ in stand:                                  # the shadows: long, low, to the left and a little toward us
        u = (x - XX) / (O['cast'] * w)
        mid = y + 0.10 * w * u
        deep = 0.5 + 0.17 * w * np.interp(u, [0, 0.35, 0.8, 1], [0.1, 0.7, 1, 0.3])
        T.put(on & (u >= -0.05) & (u <= 1) & (np.abs(YY - np.round(mid)) < deep), 'ns_valley_grass', whole(2.4 + 0.6 * (vn(XX * 0.5, YY, 2.0, 63) > 0.6), 2))
    for y, x, w, seed in sorted(stand):
        if w < 8.4:
            tree(T, x, int(round(y)), w, seed)
        else:
            near_tree(T, int(round(x)), int(round(y)), w, seed % 3, seed)


# ---- near us: the bank, the hives and the farm stand

def bank(T, crest, clover, seed=71):
    """The grassy bank in front: crest (column, row) points; clover: (column, row, flowers) of its patches."""
    top = np.round(curve(crest, XX))
    on = YY >= top
    down = YY - top
    s = 5.8 - 0.11 * down + 1.0 * (vn(XX * 0.5 + 0.3 * YY, YY, 2.4, seed) - 0.5)
    T.put(on, 'ns_valley_grass', whole(np.where(down == 0, 7.5, s), 2))
    for i, (x, y, n) in enumerate(clover):
        for k in range(n):
            a, b = x + 9 * (_hash(float(k), float(i), 3) - 0.5), y + 4 * (_hash(float(k), float(i), 4) - 0.5)
            T.dot(a, b + 1, 'ns_valley_grass', 3.5)
            T.dot(a, b, 'ns_pink' if k % 3 else 'ns_white', 7.6 if k % 3 else 8.6)


def shade(T, pts, lift=-3.4):
    """A shadow on the grass: the ramp steps inside a polygon go down."""
    on = poly(pts) & (T.name == T.index('ns_valley_grass'))
    T.step[on] = np.maximum(1.5, np.round(T.step[on] + lift))


def hive(T, x, foot, boxes, paint, front=5.0):
    """A box beehive, 4 px of front and 2 of its sunny side: its boxes, (rows, change of step), from the bottom up, a seam between them, a flat lid that juts out, a dark slit and a landing board."""
    y = foot
    T.dot(x, y, 'ns_wharf', 2.0)
    T.dot(x + 5, y, 'ns_wharf', 2.0)
    y -= 1
    for q in range(-1, 6):                                   # the landing board sticks out in front
        T.dot(x + q, y, 'ns_wharf', 6.6 if q < 4 else 4.0)
    for i, (rows, more) in enumerate(boxes):
        for j in range(rows):
            y -= 1
            for q in range(6):
                T.dot(x + q, y, paint, (front if q < 4 else front + 3.0) + more - (1.6 if j == rows - 1 and i < len(boxes) - 1 else 0))
            if i == 0 and j == 0:
                for q in (1, 2):
                    T.dot(x + q, y, 'ns_roof', 1.0)
    for q in range(-1, 7):
        T.dot(x + q, y - 1, 'ns_white', 5.0 if q < 4 else 8.8)
    for q in range(0, 6):
        T.dot(x + q, y - 2, 'ns_white', 8.8)


# the farm stand, by hand: a striped cloth roof on posts, the one who keeps it, a counter of baskets and jars, a sloping rack of more in front
def stand(T, x, foot, reach=False, full=True):
    """The farm stand: 17 px wide and 18 high. x: its left post; foot: the row its posts stand on; reach: the keeper holds a hand out over the counter; full: there is a basket ready at its end."""
    top = foot - 17
    for y in range(top + 4, foot - 6):                       # a back wall of boards
        for q in range(1, 16):
            T.dot(x + q, y, 'ns_wharf', 1.6 + 0.8 * (q % 4 == 0))
    for y in range(top + 3, foot + 1):
        T.dot(x, y, 'ns_wharf', 3.4)
        T.dot(x + 16, y, 'ns_wharf', 7.4)
    for j in range(4):                                       # the cloth: red and cream, each stripe 2 px, its front edge hanging in short scallops
        a, b = (2, 15) if j == 0 else (1, 16) if j == 1 else (0, 17)
        for q in range(a - 1, b + 1):
            red = (q + 1) // 2 % 2 == 0
            s = (7.8, 7.4, 6.8, 5.0)[j] + 0.05 * q
            T.dot(x + q, top + j, 'ns_red' if red else 'ns_ochre', s - 1.4 if red else s + 2.2)
    for q in range(-1, 18):
        if (q + 1) // 2 % 2 == 0:
            T.dot(x + q, top + 4, 'ns_red', 3.6)
    for q, ramp, s in ((2, 'ns_lamp', 6.0), (3, 'ns_lamp', 7.0), (5, 'ns_red', 5.4), (7, 'ns_lamp', 6.4)):        # jars on the shelf behind
        T.dot(x + q, top + 6, ramp, s)
        T.dot(x + q, top + 7, ramp, s - 1.2)
    for q in range(1, 9):
        T.dot(x + q, top + 8, 'ns_wharf', 5.6)
    T.sprite(KEEPER[reach], x + 10, foot - 7, KEEPER_INK)
    T.sprite(COUNTER, x, foot, COUNTER_INK)
    if full:
        T.sprite(['gg', 'RR', 'bb'], x + 14, foot - 5, COUNTER_INK)


# the keeper, from the waist up, at rest and with a hand out: h hair, s skin, c shirt, d its shade, a apron
KEEPER = {False: ['.hh..', 'hhss.', 'hsss.', 'dccs.', 'dcaac', 'dcaac'], True: ['.hh..', 'hhss.', 'hsss.', 'dcccs', 'dcaa.', 'dcaa.']}
KEEPER_INK = dict(h=('ns_wool', 2.8), s=('ns_skin', 8.0), c=('ns_blue', 6.6), d=('ns_blue', 4.6), a=('ns_white', 8.4))
# the counter: R strawberries, r those in shade, g leaves, y honey, o its shade, k lids, p rhubarb, q its shade, b basket, n its shade, w board, v board in shade, u dark gaps, t legs
COUNTER = ['..gg..kk.g.......',
           '.RRRr.yy.pgp.....',
           '.bbbn.oo.ppq.....',
           'wwwwwwwwwwwwwwwww',
           '.gRRg.yyyy.ppgpg.',
           '.bbbn.oooo.bbbbn.',
           'vvvvvvvvvvvvvvvvv',
           't...............t']
COUNTER_INK = dict(R=('ns_red', 5.8), r=('ns_red', 4.0), g=('ns_apple', 5.6), y=('ns_lamp', 6.8), o=('ns_lamp', 5.0), k=('ns_white', 7.0), p=('ns_pink', 5.4), q=('ns_pink', 3.6),
                   b=('ns_ochre', 4.6), n=('ns_ochre', 2.8), w=('ns_wharf', 8.2), v=('ns_wharf', 5.6), t=('ns_wharf', 2.4))

# ---- what moves

# the buyers, 9 px, heading left: h hair, s skin, c shirt, l its sunny side, t trousers, q the leg in shade, k shoe
BUYER = {'stand': ['.hh.', '.sh.', '.sh.', '.cl.', 'scl.', '.cl.', '.qt.', '.qt.', '.qt.'],
         'walk': ['.hh.', '.sh.', '.sh.', '.cl.', '.cl.', '.cl.', '.qt.', 'q.t.', 'q..t'],
         'pass': ['.hh.', '.sh.', '.sh.', '.cl.', '.cl.', '.cl.', '.qt.', '.qt.', '.t..']}
BUYER_INK = [dict(h=('ns_wool', 2.0), s=('ns_skin', 8.4), c=('ns_white', 6.4), l=('ns_white', 9.0), t=('ns_denim', 4.6), q=('ns_denim', 2.8)),
             dict(h=('ns_roof', 0.4), s=('ns_skin', 4.6), c=('ns_ochre', 6.2), l=('ns_ochre', 8.0), t=('ns_lupin', 4.0), q=('ns_lupin', 2.2))]
# their story by pose: (who, columns from their place at the counter, drawing, heading right, with a basket). Nobody is there in the poses left out
VISIT = {0: (0, 0, 'stand', 0, 0), 1: (0, 0, 'stand', 0, 0), 2: (0, 0, 'stand', 0, 1), 3: (0, 0, 'stand', 0, 1), 4: (0, 2, 'walk', 1, 1), 5: (0, 4, 'pass', 1, 1), 6: (0, 6, 'walk', 1, 1), 7: (0, 8, 'pass', 1, 1),
         11: (1, 7, 'pass', 0, 0), 12: (1, 5, 'walk', 0, 0), 13: (1, 3, 'pass', 0, 0), 14: (1, 1, 'walk', 0, 0), 15: (1, 0, 'stand', 0, 0), 16: (1, 0, 'stand', 0, 0), 17: (1, 0, 'stand', 0, 0),
         18: (1, 0, 'stand', 0, 1), 19: (1, 0, 'stand', 0, 1), 20: (1, 2, 'walk', 1, 1), 21: (1, 4, 'pass', 1, 1), 22: (1, 6, 'walk', 1, 1), 23: (1, 8, 'pass', 1, 1),
         28: (0, 7, 'pass', 0, 0), 29: (0, 5, 'walk', 0, 0), 30: (0, 3, 'pass', 0, 0), 31: (0, 1, 'walk', 0, 0)}
REACH = (1, 2, 8, 17, 18, 25)                                # the poses in which the keeper holds a hand out
EMPTY = (2, 3, 4, 5, 6, 7, 18, 19, 20, 21, 22, 23, 24)       # the poses in which the basket at the counter's end is gone


def buyer(T, x, foot, p):
    """Whoever is at the stand at pose p. x: the column of the place in front of the counter's end."""
    if p not in VISIT:
        return
    who, off, pose, right, basket = VISIT[p]
    T.sprite(BUYER[pose], x + off, foot, BUYER_INK[who], flip=bool(right))
    if basket:
        T.sprite(['RR', 'bb'], x + off + (3 if right else -1), foot - 3, COUNTER_INK)


# a bee, 3 px: pale wings over a striped body
BEE = ['ww.', 'kyk']
BEE_INK = dict(w=('ns_white', 9.4), y=('ns_ochre', 7.0), k=('ns_roof', 0.4))


def bee(T, points, out, home, p):
    """A bee at pose p: it leaves its hive along hand-laid points, out=(from, to), feeds on the clover, and flies home the same way, home=(from, to). A bee whose trip begins on the clover has home first."""
    (a, b), (c, d) = out, home
    if a < c:
        u = ease((p - a) / (b - a)) if p < c else 1 - ease((p - c) / (d - c))
    else:
        u = 1 - ease((p - c) / (d - c)) if p < a else ease((p - a) / (b - a))
    at = np.linspace(0, 1, len(points))
    x, y = (float(curve(list(zip(at, [q[i] for q in points])), u)) for i in (0, 1))
    T.sprite(BEE, int(math.floor(x + 0.5)), int(math.floor(y + 0.5)), BEE_INK, flip=c <= p < d)


# a swallow by hand, heading right: b its blue back, w wings and tail, r rust throat, c cream belly
SWALLOW = {'glide': ['w.......', '.ww.....', '..www...', 'w..wbbb.', '.wbbbbrb', 'w...cc..'],
           'dip': ['...w....', '...ww...', 'w..www..', '.wbbbb..', 'w..bbbb.', '....ccrb'],
           'rise': ['w.....bb', '.ww..brb', '..wwbbc.', '..wbbc..', 'w.bbc...', '.ww.....', '..w.....']}
SWALLOW_INK = dict(b=('ns_blue', 1.8), w=('ns_roof', 0.8), r=('ns_red', 5.6), c=('ns_white', 8.4))


def swallow(T, marks, p):
    """The swallow's one pass over the trees: marks: {pose: (drawing, left column, lowest row)}."""
    if p in marks:
        pose, x, y = marks[p]
        T.sprite(SWALLOW[pose], x, y, SWALLOW_INK)


def cloud_shade(p, C):
    """The shadow of one small cloud, as steps taken off the grass and the leaves: it comes in on the left, slides over the rows and leaves on the right. C: poses (from, to), columns (from, to), row of its
    middle at each end, half length and half depth, steps."""
    (a, b), (x0, x1), (y0, y1), (rx, ry), deep = C
    if not a <= p <= b:
        return np.zeros((N, N))
    u = (p - a) / (b - a)
    x, y = round(x0 + (x1 - x0) * u), y0 + (y1 - y0) * u
    out = 0.0
    for dx, dy, big in ((0, 0, 1.0), (-0.62, 0.22, 0.66), (0.6, -0.10, 0.70)):
        d = np.hypot((XX - x - dx * rx) / (rx * big), (YY - y - dy * ry) / (ry * big))
        out = np.maximum(out, np.clip((1.3 - d) / 0.7, 0, 1))
    return -deep * np.round(out * 4) / 4


PLAN = {
    True: dict(
        sky=[(0, 1.0), (5, 3.0), (10, 5.5), (14, 8.0)], bars=[(5, 26, 4, 2, 7.5), (34, 50, 8, 1, 9.0)],
        ridge=dict(crest=[(-1, 13.7), (12, 12.7), (28, 12), (42, 12.2), (54, 13.2), (64, 14.8)], foot=25, folds=[(8, -3, 6, 0.9), (30, 13, 9, 1.2), (48, 36, 6, 0.8), (67, 52, 8, 1.1)]),
        fields=[([(-1, 23.5), (65, 23.5), (65, 31), (-1, 31)], 'ns_valley_grass', 6.5), ([(4, 23.5), (27, 23.5), (34, 27), (2, 27)], 'ns_valley_grass', 8.0)],
        hedges=[(-1, 13, 24, 3, 2.6), (21, 40, 23, 2, 3.2), (12, 24, 26, 1.6, 3.4)],
        orchard=dict(crest=[(-1, 28), (10, 28.2), (22, 27), (34, 25), (48, 23.6), (64, 24)], gap=1.3, cast=1.2, missing=(), hollow=(16, 45, 16, 6), size=[(24, 2.4), (29, 3.6), (36, 5.2), (43, 7), (50, 10), (60, 14)],
                     rows=[[(-2, 31), (8, 32.4), (17, 31.4), (24, 26.8)], [(-2, 35.5), (9, 38), (20, 36.5), (29, 31), (35, 25)], [(-4, 42), (11, 46), (24, 44), (35, 37), (42, 30), (46, 24)],
                           [(-2, 51), (14, 56), (28, 54), (41, 46), (50, 36), (57, 24.4)], [(28, 66), (42, 58), (57, 46.4), (63, 37), (68, 27)]]),
        bank=dict(crest=[(-1, 49), (10, 51), (22, 53.6), (34, 54), (46, 52), (64, 49)], clover=[(31, 59, 8)]),
        hives=[(2, 57, [(3, 0), (2, 0.8)], 'ns_blue'), (10, 54, [(3, 1.4)], 'ns_lupin'), (18, 60, [(3, 0.5), (2, 0)], 'ns_pink'), (7, 62, [(2, 1.0)], 'ns_ochre')],
        stand=(38, 60), cloud=((3, 29), (-24, 92), (40, 33), (14, 8), 1.4),
        bees=[([(26, 54), (27, 51), (28, 53), (27, 57)], (4, 10), (18, 24)), ([(15, 47), (20, 44), (30, 46), (34, 61)], (21, 29), (10, 18)), ([(14, 61), (17, 62), (20, 62), (22, 60)], (14, 18), (25, 29))],
        swallow={9: ('dip', -4, 16), 10: ('dip', 4, 19), 11: ('dip', 12, 23), 12: ('glide', 20, 25), 13: ('glide', 29, 25), 14: ('rise', 38, 23), 15: ('rise', 46, 19), 16: ('glide', 54, 17)}),
}
PLAN[False] = dict(
    PLAN[True], sky=[(0, 0.75), (12, 2.25), (22, 4.5), (27, 7.0), (30, 8.5)], bars=[],
    ridge=dict(crest=[(-1, 29.7), (12, 28.7), (28, 28), (42, 28.2), (54, 29.2), (64, 30.8)], foot=38, folds=[(8, -3, 6, 0.9), (30, 13, 9, 1.2), (48, 36, 6, 0.8), (67, 52, 8, 1.1)]),
    fields=[([(-1, 35.5), (65, 35.5), (65, 42), (-1, 42)], 'ns_valley_grass', 6.5), ([(4, 35.5), (27, 35.5), (34, 39), (2, 39)], 'ns_valley_grass', 8.0)],
    hedges=[(-1, 13, 36, 2.4, 2.6), (21, 40, 35, 2, 3.2), (12, 24, 38, 1.6, 3.4)],
    orchard=dict(crest=[(-1, 39), (10, 39.2), (22, 38), (34, 36.6), (48, 35.4), (64, 36)], gap=1.2, cast=1.2, missing=(), hollow=(16, 53, 16, 5), size=[(36, 2.4), (40, 3.8), (45, 5.2), (51, 7.4), (58, 10), (64, 13)],
                 rows=[[(-2, 44.4), (9, 46), (19, 44.4), (27, 40.4), (32, 36.8)], [(-4, 52.4), (11, 55), (24, 52.4), (35, 46.4), (42, 41), (46, 35.8)],
                       [(31, 56), (42, 51.4), (50, 44.5), (57, 36)], [(42, 64), (52, 56), (61, 47), (68, 38)]]),
    bank=dict(crest=[(-1, 53), (10, 54.6), (22, 56.4), (34, 56.6), (46, 55), (64, 53)], clover=[(31, 60, 8)]),
    hives=[(2, 59, [(3, 0.5), (2, 0)], 'ns_pink'), (10, 57, [(3, 1.4)], 'ns_lupin'), (18, 62, [(3, 0.5), (2, 0)], 'ns_ochre')],
    stand=(38, 62), cloud=((3, 29), (-24, 92), (49, 44), (14, 7), 1.4),
    bees=[([(26, 56), (27, 53), (28, 55), (27, 59)], (4, 10), (18, 24)), ([(15, 50), (20, 47), (30, 49), (34, 62)], (21, 29), (10, 18)), ([(6, 61), (8, 59), (11, 60), (14, 60)], (14, 18), (25, 29))],
    swallow={9: ('dip', -4, 34), 10: ('glide', 4, 35), 11: ('glide', 12, 36), 12: ('glide', 20, 37), 13: ('glide', 29, 37), 14: ('glide', 38, 36), 15: ('glide', 46, 35), 16: ('glide', 54, 34)})

_STILL = {}


def still(art):
    """What never moves: (sky, ridge, valley and orchard), (the bank with its hives)."""
    if art in _STILL:
        return _STILL[art]
    P, A, B = PLAN[art], Tones(), Tones()
    sky(A, P['sky'], ramp='ns_evening')
    cloud_bars(A, P['bars'])
    ridge(A, **P['ridge'])
    floor(A, P['fields'], P['hedges'])
    orchard(A, P['orchard'])
    bank(B, **P['bank'])
    for x, foot, boxes, _ in P['hives']:
        shade(B, [(x - 7, foot + 1), (x + 2, foot - 1.5), (x + 5, foot + 0.6)])
    x, foot = P['stand']
    shade(B, [(x - 11, foot + 2), (x, foot - 3), (x + 16, foot + 0.6), (x + 14, foot + 2)])
    for h in sorted(P['hives'], key=lambda q: q[1]):
        hive(B, *h)
    for T in (A, B):
        uncross(T)
    _STILL[art] = A, B
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, B = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im, cloud_shade(p, P['cloud']), only=('ns_valley_grass', 'ns_valley_leaf'))
    T = Tones()
    swallow(T, P['swallow'], p)
    over(T, B)
    x, foot = P['stand']
    stand(T, x, foot, p in REACH, p not in EMPTY)
    if p in VISIT:
        shade(T, [(x + 12 + VISIT[p][1], foot + 1.6), (x + 19 + VISIT[p][1], foot - 0.6), (x + 22 + VISIT[p][1], foot + 0.6)])
    buyer(T, x + 18, foot, p)
    for points, out, home in P['bees']:
        bee(T, points, out, home, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'orchard_evening')


if __name__ == '__main__':
    skies = {'June evening': [(y, pk.shade('ns_evening', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
