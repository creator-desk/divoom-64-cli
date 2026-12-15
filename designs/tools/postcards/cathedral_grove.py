"""cathedral-grove: Cathedral Grove, of the British Columbia series.

The picture. The floor of an old wood on Vancouver Island on a May morning. Giant Douglas firs rise straight out of the top of the
panel, their thick bark split into long broken plates, gold along the edge the sun reaches and mossy on the other side. Behind
them the far trunks dissolve in blue-green haze. Broad soft shafts of sun slant down between them, all from one point high on the
right, and land on sword ferns. A path of brown needles winds back among the trunks.

Something alive. A tiny walker in a bright jacket stands at the foot of the largest tree, head tipped back.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the walker looks up. They walk on along
the path, stop, look up again, and come back to the first tree. The shafts brighten and dim one after another, each change
travelling down the shaft. Motes drift, a spray of needles spins down through the light and a fern frond nods.

The face. The same grove with the giants in the side columns and pale lit mist between them, so that the clock and the date sit on
plain mist; the shafts and everything that moves are below row 28.

The series' ramps, its text pair and the helper class Tones are the opener's (stanley_park_seawall.py).

Helpers to copy: giant (a furrowed trunk in long plates), fern (a sword fern of arching fronds), shafts (beams from one point).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cathedral-grove'
FRAMES, SPEED = 48, 200
META = {"title": "Cathedral Grove", "category": "nature",
        "description": "A tiny walker looks up at giant Douglas firs on Vancouver Island while shafts of sun slant down onto the "
                       "ferns. #forest #sunbeams #pixelart"}
# the series' day pair, dark on pale: a deep spruce clock and an arbutus-red date
TEXT = ('#06332C', '#5E1020')

# Shadow .. full light, 11 steps (0-10). bc_leaf is the series' own, from its opener.
pk.register_ramps({
    # meadow, sedge, fern and new leaf: blue-green shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'bc_leaf': pk.make_ramp(['#12363E', '#1C5E4A', '#428A42', '#88B640', '#C8DA5C', '#FAF2A6']),
    # the air of the wood: blue-green shade (0-3), sage haze (4-5), pale green mist (6-7), gold light (8-10)
    'bc_grove_haze': pk.make_ramp(['#174650', '#2F6A6C', '#5C9488', '#9CC2A2', '#DCE0A8', '#FFF2BC']),
    # fir bark: violet-black furrows (0-1), violet-brown (2-4), cinnamon (5-6), gold where the sun reaches (8-10)
    'bc_grove_bark': pk.make_ramp(['#1C1630', '#40283E', '#6E4040', '#A4623E', '#DE9C54', '#FFDF92']),
    # the same bark further off, in the haze
    'bc_grove_dim': pk.make_ramp(['#2A4A58', '#405A60', '#64655F', '#927A66', '#C6A87A', '#F6E2A6']),
    # the path of fallen needles: plum shade (0-2), red-brown (3-5), tan (6-8), sun (9-10)
    'bc_grove_path': pk.make_ramp(['#34222E', '#5C3A38', '#8C5A40', '#BC8650', '#E6BC74', '#FFE9AE']),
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
            im[on] = colours(name, whole(s, 4 if name == 'bc_grove_haze' else 2))[on]


# ---- the wood

def giant(T, x, wide, foot, seed, tone=4.6, ramp='bc_grove_bark', plate=3.0, long=10.0, flare=3.0, moss=0.5, lean=0.0, gold=1.0, top=0):
    """A great fir trunk running out of the top of the panel: `wide` across at mid height, flared at the foot. Its bark is long
    broken upright plates with dark furrows between them that wander and fork; gold down the right edge, moss on the left."""
    rnd = np.random.RandomState(seed)
    edges, at = [], 0.0
    while at < 1:                                         # the furrows, as shares of the width, at unlike distances
        at += rnd.uniform(0.62, 1.38) * plate / wide
        edges.append(at)
    edges = np.array(edges)
    breaks = [np.cumsum(rnd.uniform(0.55, 1.45, 30) * long) - rnd.uniform(0, long) for _ in range(len(edges) + 1)]
    tones = rnd.uniform(-1, 1, (len(edges) + 1, 32))
    for y in range(top, min(N, foot + 1)):
        up = foot - y
        half = wide / 2 * (1 - 0.0022 * up) + flare * math.exp(-up / 4.2)
        c = x + lean * up
        a, b = int(round(c - half)), int(round(c + half)) - 1
        root = 0.7 * (up < 3)
        for i in range(a, b + 1):
            if not 0 <= i < N:
                continue
            u = (i + 0.5 - (c - half)) / (2 * half)
            wander = 1.5 * (float(vn(i * 0.0, y, 9, seed)) - 0.5) / wide
            n = int(np.searchsorted(edges, u + wander))
            m = int(np.searchsorted(breaks[n], y + 1.1 * (i - a) * (1 if n % 2 else -1)))
            left = n == 0 or u - 1 / (2 * half) + wander > edges[n - 1]
            furrow = not left and i < b                   # the first column of a plate is its furrow
            lit = u + 1 / (2 * half) + wander > edges[n] if n < len(edges) else True
            s = tone + 1.5 * tones[n, m] + 2.2 * (u - 0.5) - 1.8 * max(0, 0.22 - u) * 4 + 0.9 * lit - root
            if furrow:
                s = tone - 2.9 + 1.0 * (u - 0.4) + 0.9 * (tones[n, m] > 0.45)
            rim = b - i
            if gold and rim < 2 + (tones[-1, y // 7 % 32] > 0.3):
                s += gold * ((3.4, 2.2, 1.2)[rim] - 1.8 * furrow) * (0.75 + 0.5 * float(vn(0, y, 5, seed + 3)))
            name = ramp
            mossy = moss * (1.15 - 2.6 * u) + 0.55 * (up < 9) * (1 - up / 9) * moss
            if float(vn(i, y * 0.45, 2.2, seed + 5)) < mossy or (up < 11 and u < 0.2 and ramp == 'bc_grove_bark'):
                name, s = 'bc_leaf', 2.2 + 0.9 * tones[n, m] + (0 if furrow else 0.9)
            T.dot(i, y, name, round(s))


def fern(T, x, foot, fronds, tone, light=1.0, nod=0.0, ramp='bc_leaf'):
    """A sword fern. fronds: (reach to the side, height, droop of the tip, depth of the blade) by hand, back ones first. Each
    arches out of the one crown: a pale unbroken rib, a solid blade hanging under it with a toothed lower edge, and a dark line
    below that parts it from the frond behind. nod: rows that the last frond's tip bends down."""
    for k, (reach, high, droop, broad) in enumerate(fronds):
        bend = droop + (nod if k == len(fronds) - 1 else 0)
        steps = 80
        rib = {}
        for j in range(steps + 1):
            t = j / steps
            py = foot - high * math.sin(min(1.0, t / 0.8) * math.pi / 2) + bend * max(0.0, (t - 0.5) / 0.5) ** 1.8
            c, y = int(round(x + reach * t)), int(round(py))
            lo, hi, _ = rib.get(c, (y, y, t))
            rib[c] = min(lo, y), max(hi, y), t
        s = tone + 0.3 * k
        cols = sorted(rib, key=lambda c: rib[c][2])
        under = {}
        for n, c in enumerate(cols):
            t = rib[c][2]
            deep = broad * math.sin(math.pi * min(1.0, 0.10 + 0.88 * t)) ** 0.7
            under[c] = rib[c][1] + int(round(deep - (0.9 if n % 2 else 0)))
        for c in cols:
            for y in range(rib[c][0] + 1, under[c] + 2):
                T.dot(c, y, ramp, 0.8)
        for c in cols:
            lo, hi, t = rib[c]
            for y in range(lo, under[c] + 1):
                T.dot(c, y, ramp, round(s + 0.5 * light * t - (y > hi + 1) + (0.7 if c % 2 else -0.7)))
        for c in cols:
            lo, hi, t = rib[c]
            last = t > 0.97
            for y in range(lo, hi + 1 if abs(reach) < 4 or hi - lo < 2 else lo + 2):
                T.dot(c, y, ramp, round(s + 2.0 + light * t - last))


# fronds of the near ferns, by hand, back ones first
BIG = [(4, 14, 1, 1.6), (-5, 13, 1.6, 1.8), (10, 11.4, 3.4, 2.4), (-14, 6, 3.4, 2.4), (14, 5.4, 3.4, 2.4), (-10, 10.4, 3.6, 2.4)]
WIDE = [(-4, 13, 1, 1.6), (4, 13.4, 1.6, 1.8), (13.4, 5.6, 3.4, 2.4), (-10, 8, 3, 2.4), (9.4, 10.4, 3.6, 2.4)]
MID = [(2, 6.6, 1, 1), (-5, 5, 2.8, 1.6), (6, 4.2, 2.6, 1.6)]
TINY = [(-3, 3.6, 1.6, 0.9), (3.4, 4, 1.8, 0.9)]


def sized(fronds, k, flip=False):
    return [((-a if flip else a) * k, b * k, c * k, d * k) for a, b, c, d in fronds]


def far_trunks(T, rows, trunks, clear):
    """Trunks dissolving in the haze: (left column, width, foot row, how many steps darker than the air).
    clear: how far each row has come out of the light, 0 to 1."""
    for x, w, foot, dark in trunks:
        on = (XX >= x) & (XX < x + w) & (YY <= foot)
        s = rows - dark * (0.75 + 0.25 * (XX < x + w - 1)) * 1.0
        s = np.where(XX == x + w - 1, s + 0.5 * dark, s)
        if w > 3:                                         # a broad one keeps a few furrows
            s = s - 0.5 * ((XX - x + (vn(0 * XX, YY, 6, x) > 0.5)) % 3 == 1)
        T.put(on, 'bc_grove_haze', whole(rows + (s - rows) * clear, 4))


def path_at(P):
    c = curve([(r, c) for r, c, _ in P['path']], YY)
    w = curve([(r, w) for r, _, w in P['path']], YY)
    ragged = 1.2 * (vn(XX * 0, YY, 1.4, 31) - 0.5)
    ragged2 = 1.2 * (vn(XX * 0, YY, 1.4, 32) - 0.5)
    on = (YY >= P['path'][0][0]) & (XX >= c - w + ragged) & (XX <= c + w + ragged2)
    return on, (XX - c) / np.maximum(w, 0.5)


def shafts(P, p):
    """The shafts of sun at pose p, in ramp steps per pixel. Every pixel is carried along its ray from the sun down to row 50; a
    shaft is a soft band there. Each swells once a loop, one after another, and the change runs down it with a delay."""
    sx, sy = P['sun']
    land = sx + (XX - sx) * (50 - sy) / (YY - sy)
    out = np.zeros((N, N))
    for n, (c, half, soft, power, phase) in enumerate(P['shafts']):
        band = ease((half + soft - np.abs(land - c)) / soft)
        swell = ease(0.5 + 0.5 * np.cos(2 * math.pi * ((p - phase - YY / 16) / BEATS)))
        if P['text']:                                     # on the face the shafts come out below the text or beside it, and
            swell = swell * ease((YY - 28) / 8)           # only what lies below row 28 ever changes
        one = band * power * (0.62 + 0.38 * swell)
        if P['text']:
            below = ease((YY - 24 - 0.16 * (46 - XX)) / 10)
            one = one * (np.maximum(below, ease((XX - 45.5) / 3)) if n == P['beside'] else below)
        out = np.maximum(out, one)
    return out


# ---- the walker, side on or from behind. h hair, s skin, j jacket, k its shade, b the pack, t legs
WALK = {
    'up': ['sh.', '.hh', 'jjb', 'jkb', 'tt.', 'tt.'],
    'stand': ['hh.', 'sh.', 'jjb', 'jkb', 'tt.', 'tt.'],
    'a': ['hh.', 'sh.', 'jjb', 'jkb', 'tt.', 't.t'],
    'b': ['hh.', 'sh.', 'jjb', 'jkb', 'tt.', '.t.'],
}
WALK_INK = dict(h='#4A2430', s='#FFC89C', j='#FF3C50', k='#D42450', b='#FFD24A', t='#222448')


def walker(p, P):
    """Where the walker is at pose p: (sprite, facing right, column, foot row)."""
    (x0, _), (x1, _) = P['walk']
    go, back, n = 6, 21, abs(x1 - x0)
    if p < go:
        x, pose, right = x0, 'up' if p < go - 1 else 'stand', False
    elif p < go + n:
        x, right = x0 + (p - go + 1), True
        pose = 'ab'[(p - go) % 2]
    elif p < back:
        x, right = x1, True
        pose = 'up' if p > go + n else 'stand'
    elif p < back + n:
        x, right = x1 - (p - back + 1), False
        pose = 'ab'[(p - back) % 2]
    else:
        x, right, pose = x0, False, 'stand' if p < back + n + 1 else 'up'
    (xa, ya), (xb, yb) = P['walk']
    return WALK[pose], right, x, int(round(ya + (yb - ya) * (x - xa) / (xb - xa)))


def motes(im, P, p):
    """Dust in the light: each speck lives twelve poses, moves one pixel every third and fades in and out once."""
    for x, y, born, side in P['motes']:
        t = (p - born) % BEATS
        if t < 12:
            i, j = x + side * (t // 3 % 2) + side * (t // 6), y + t // 3
            glow = (0.35, 0.7, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.6, 0.3)[t]
            im[j, i] += (np.array(rgb('#FFFBE0')) - im[j, i]) * glow


TWIG = [((0, 0), (1, 0)), ((0, 0), (1, 1)), ((0, 0), (0, 1)), ((1, 0), (0, 1))]


def twig(im, P, p):
    """A dead sprig of needles turning as it falls down through the light."""
    x, top, foot, start = P['needle']
    t = p - start
    y = top + 2.6 * t
    if t >= 0 and y < foot:
        for i, j in TWIG[t % 4]:
            im[int(y) + j, x + i + (t // 2 % 2)] = rgb(SPRIG)


SPRIG = '#8E3E2A'

# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        glow=1.2, sun=(68, -34), air=[(0, 5.6), (14, 5.2), (28, 3.5), (38, 3.0), (44, 4.6), (48, 5.0)],
        text=False, shafts=[(6, 4, 2.6, 3.8, 22), (25.5, 4.6, 2.6, 4.8, 1), (43, 3, 2.2, 4.2, 11)],
        far=[[(22, 1, 43, 0.8), (27, 2, 43, 0.9), (41, 2, 43, 0.8), (62, 2, 43, 0.9), (1, 2, 43, 0.8)], [(24, 2, 44, 1.7), (45, 2, 44, 1.6), (60, 3, 44, 1.5)]],
        ground=[(0, 45), (20, 45), (30, 44), (46, 44), (64, 45)],
        path=[(46, 43.6, 1.6), (47, 41.6, 2.4), (48, 39, 3), (50, 33, 4.4), (53, 27.5, 6), (57, 26.5, 7.6), (60, 28, 8.6), (64, 30, 10)],
        giants=[dict(x=35.5, wide=9, foot=47, seed=4, tone=4.8, ramp='bc_grove_dim', plate=2.4, long=8, flare=1.6, moss=0.25, gold=0.8),
                dict(x=54, wide=12, foot=51, seed=9, tone=4.4, plate=2.9, long=10, flare=2.2, moss=0.45)],
        near=[dict(x=12, wide=16, foot=55, seed=3, tone=4.6, plate=3.2, long=12, flare=2.8, moss=0.5)],
        walk=((23, 54), (31, 53)),
        back_ferns=[(45, 51, TINY, 1, 0, 2.6), (39, 56, MID, 0.9, 0, 1.4)],
        near_ferns=[(64, 58, WIDE, 0.9, 1, 1.8), (3, 64, WIDE, 1.0, 0, 2.4), (50, 64, BIG, 1.0, 0, 2.8)], nod=2.4, nods=2,
        lost=(-9, -8), needle=(44, 6, 45, 9), motes=[(24, 22, 3, 1), (28, 33, 14, -1), (43, 14, 24, 1), (40, 30, 8, 1), (22, 41, 20, 1), (45, 24, 0, -1)]),
    False: dict(
        glow=1.2, sun=(60, -34), air=[(0, 5.9), (12, 5.7), (23, 5.3), (30, 4.2), (39, 3.0), (46, 4.4), (50, 5.0)],
        text=True, beside=2, shafts=[(11, 2.2, 2.0, 4.2, 22), (25.5, 5.2, 2.4, 5.6, 1), (43.5, 3.2, 2.2, 3.8, 11)],
        far=[[(13, 1, 46, 0.8), (29, 2, 46, 0.9), (43, 1, 46, 0.8)], [(20, 2, 47, 1.6), (36, 3, 48, 1.4), (50, 3, 47, 1.6)]],
        ground=[(0, 48), (20, 48), (30, 47), (46, 47), (64, 48)],
        path=[(49, 43.6, 2.2), (50, 41.6, 3.4), (51, 38, 4.4), (52, 33.4, 5), (55, 25.5, 5.6), (58, 26, 8), (61, 28.5, 9), (64, 31, 10)],
        giants=[dict(x=61, wide=12, foot=53, seed=9, tone=4.4, plate=2.9, long=10, flare=2.2, moss=0.45)],
        near=[dict(x=2, wide=16, foot=57, seed=3, tone=4.6, plate=3.2, long=12, flare=2.8, moss=0.5)],
        walk=((21, 56), (29, 55)),
        back_ferns=[(46, 54, TINY, 1, 0, 2.6), (38, 59, MID, 0.9, 0, 1.4)],
        near_ferns=[(64, 61, WIDE, 0.8, 1, 1.8), (2, 65, WIDE, 0.8, 0, 2.4), (51, 65, BIG, 0.9, 0, 2.8)], nod=2.4, nods=2,
        lost=(25, 41), needle=(41, 30, 48, 13), motes=[(18, 38, 3, 1), (29, 34, 13, -1), (34, 41, 24, 1), (46, 33, 8, 1), (23, 43, 20, 1), (48, 40, 29, -1)]),
}
_STILL = {}


def still(art):
    """The layers that never change, far to near, as (painting, share of the shafts that falls on it)."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    air = np.interp(YY, [r for r, _ in P['air']], [v for _, v in P['air']])
    air = air + P['glow'] * ease(1.35 - np.hypot(XX - 56, YY + 6) / 44) * ease((46 - YY) / 20)
    clear = ease((YY - P['lost'][0]) / (P['lost'][1] - P['lost'][0]))
    A = Tones()
    A.put(YY < N, 'bc_grove_haze', whole(air, 4))
    for n, rank in enumerate(P['far']):
        far_trunks(A, whole(air, 4), rank, clear)
        if n == 0:                                        # a soft low rank of young firs far off
            top = curve(P['ground'], XX) - 3 - 5 * vn(XX, 0 * XX, 4.5, 71) ** 1.3 - 1.6 * vn(XX, 0 * XX, 1.6, 72)
            A.put(YY >= top, 'bc_grove_haze', whole(air - 1.0 + 0.5 * (YY - top < 1), 4))
    g = curve(P['ground'], XX) + 1.2 * (vn(XX, 0 * XX, 2.2, 41) - 0.5)
    deep = (YY - g) / (63 - g)
    leaf = 3.6 - 2.3 * ease(deep * 1.5) + 1.6 * (vn(XX, YY * 1.7, 3.2, 42) - 0.5)
    B = Tones()
    B.put(YY >= g, 'bc_leaf', whole(np.clip(leaf, 1, 8)))
    on, across = path_at(P)
    needles = 4.4 - 1.2 * np.abs(across) ** 3 + 2.0 * (vn(XX * 0.45, YY, 1.3, 43) - 0.5)
    G = Tones()
    for t in P['giants']:
        giant(G, **t)
    for x, foot, kind, k, flip, tone in P['back_ferns']:
        fern(G, x, foot, sized(kind, k, flip), tone)
    Q = Tones()
    Q.put(on, 'bc_grove_path', whole(np.clip(needles, 1.5, 8)))
    G.step[on & (YY > 47)] = np.where(Q.step >= 0, -1, G.step)[on & (YY > 47)]
    G.name[on & (YY > 47)] = -1
    H = Tones()
    for t in P['near']:
        giant(H, **t)
    _STILL[art] = A, B, Q, G, H
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, B, Q, G, H = still(art)
    L = shafts(P, p)
    im = np.zeros((N, N, 3))
    A.lay(im, L)
    B.lay(im, L * np.interp(YY, [47, 54], [0.9, 0.2]))
    Q.lay(im, 0.9 * L)
    dim = G.name == G.index('bc_grove_dim')
    G.lay(im, L * np.where(dim, 0.55, np.where(YY > P['ground'][0][1] + 2, 0.5, 0)))
    H.lay(im)
    twig(im, P, p)
    motes(im, P, p)
    rows, right, x, foot = walker(p, P)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if right else row):
            if ch in WALK_INK:
                im[foot - len(rows) + 1 + j, x + i] = rgb(WALK_INK[ch])
    F = Tones()
    bend = P['nod'] * ease(1 - abs(p - 14) / 4)
    for n, (fx, fy, kind, k, flip, tone) in enumerate(P['near_ferns']):
        fern(F, fx, fy, sized(kind, k, flip), tone, light=1.8, nod=bend if n == P['nods'] else 0)
    F.lay(im, 0.35 * L)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'grove')


if __name__ == '__main__':
    skies = {'mist': [(y, pk.shade('bc_grove_haze', s)) for y, s in PLAN[False]['air'][:3]]}
    keep = set(WALK_INK.values()) | {SPRIG}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
