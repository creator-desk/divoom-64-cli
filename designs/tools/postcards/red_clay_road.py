"""red-clay-road: Heritage Road, for the Prince Edward Island series on a 64x64 LED panel.

The picture. Late in the day a narrow brick-red clay road, two soft wheel tracks with grass between them, runs away from us, swings right and bends left once under old maples whose crowns meet above it. The trunks lean, each its own
way, violet in shade with gold on the sun's side; further off they and the leaves turn paler and bluer, up to a small opening of warm light. The banks are low, red and full of ferns. On the right a bicycle with a basket leans on a plain
rail fence. A red fox is on the road.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The fox trots a few steps, stops, looks back, trots on round the bend and goes behind a far tree. A leaf or two falls through the light, the near fern nods, and
the fox steps out from behind the nearest maple and its ferns and comes back to its first place. A slow breeze passes through the crowns and the patches of sun on the road drift with it.

The face. Eye level lies twelve rows lower. The clock and the date sit on the even shade under the crowns (pe_road_shade), in the series' light pair; nothing at x 10-54 above row 28 changes.

How it is made. PLAN holds both versions' hand-laid numbers.
- crown(), clump(): a rank of leaf clumps everywhere outside a hand-laid outline; three ranks on three ramps (pe_road_far, pe_road_mid, pe_maple), each with its own opening, make the tunnel.
- trunk(), limb(): old maples from hand-laid edges. fern(): arching fronds, each with a dark line under it.
- Road: the lane's middle by hand, its width in metres; lay_road() its tracks, grass strip and banks; dapples() the sun on it, added as steps.
- fence(), bicycle() (BIKE), fox() (FOX, four sizes; PLAN's `trot` gives its place, size and pose for every pose of the loop).
The ramps named pe_* without `road` are the series' own, from red_cliffs_cavendish.py."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'red-clay-road'
FRAMES, SPEED = 48, 200
META = {"title": "Heritage Road", "category": "nature",
        "description": "A red clay road on Prince Edward Island tunnels under old maples toward the evening light, a bicycle left against the fence, and a fox trots on ahead. "
                       "#pei #fox #pixelart"}
# the series' light pair, for shade and dusk: a clock in pale mint and a date in dusty clay rose
TEXT = ('#E4FFEA', '#FFC6A4')

# Ramps, shadow .. full light, 11 steps (0-10): the series' own, as its opener red_cliffs_cavendish.py sets them, then this road's.
pk.register_ramps({
    # golden-hour sky: blue (0-1), periwinkle (2-3), rose cream (4-5), apricot (6-7), gold (8), pale gold (9-10)
    'pe_golden': pk.make_ramp(['#5488D8', '#98B0E8', '#E4C8DA', '#FFCCAC', '#FFDA88', '#FFF2BE']),
    # red clay, dry: earth banks and roads: plum (0-1), wine (2-3), red clay (4-5), clay rose (6-7), dusty rose (8-10)
    'pe_clay': pk.make_ramp(['#48183E', '#862C42', '#BA463C', '#DE7054', '#F4A282', '#FFD8BC']),
    # deep green field and potato leaf: blue shade (0-1), deep green (2-3), leaf green (4-6), light leaf (7-8), sunlit (9-10)
    'pe_field': pk.make_ramp(['#0A2A46', '#0E4C4E', '#1A7048', '#3C9A4C', '#86C45C', '#DEEE94']),
    # maple leaf and fern: blue shade (0-1), forest green (2-3), maple green (4-5), fern green (6-7), sunlit (8-10)
    'pe_maple': pk.make_ramp(['#103E52', '#1C6C56', '#42A04C', '#88CE54', '#CEEC78', '#FAFCC4']),
    # yellow paint, boats and cloth: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    # weathered wood and shingle, boardwalks, posts: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver (6-7), sunlit (8-10)
    'pe_wood': pk.make_ramp(['#2A2452', '#56507C', '#8E74A4', '#CAA4B0', '#E6CEB8', '#FFF0D8']),
    # mussel shells, cormorants, roofs and anything blue-black: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
    # fox, fur and hair: ink plum (0-1), dark brown (2-3), russet (4-5), orange (6), apricot (7-8), white fur (9-10)
    'pe_fox': pk.make_ramp(['#2C1234', '#6A2834', '#B24A2C', '#EA7A34', '#FFB87A', '#FFF0DE']),
    # crowns at middle distance, one step bluer and paler than pe_maple: blue teal (0-2), sea green (3-5), soft leaf (6-8), light through it (9-10)
    'pe_road_mid': pk.make_ramp(['#1C566A', '#2E7C74', '#54A272', '#8CC87C', '#C8E692', '#F6F8C0']),
    # the farthest crowns, in the haze before the light: blue-green (0-2), pale jade (3-5), mint (6-7), lemon light (8-10)
    'pe_road_far': pk.make_ramp(['#4A8C98', '#6CAE9E', '#94CAA0', '#BEE0A8', '#E6F0B4', '#FFF8CE']),
    # the deep shade under the crowns behind the clock, text-safe at every step for the light pair: blue-green (0-4), deep green (5-10)
    'pe_road_shade': pk.make_ramp(['#0C3848', '#0E4450', '#105052', '#125850', '#155E4E', '#18644C']),
    # maple bark in shade, with the late sun along one side: ink (0-1), plum (2-3), mauve grey (4-5), rose grey (6-7), gold (8-10)
    'pe_road_bark': pk.make_ramp(['#1E1840', '#3C2C56', '#62486C', '#92707E', '#D8A084', '#FFDCA0']),
    # the same bark further off, in blue-green air
    'pe_road_bark_far': pk.make_ramp(['#2A4468', '#44607E', '#647E92', '#90A0A0', '#CCC4A4', '#FFE8B4']),
})
FINE = ('pe_golden', 'pe_road_shade')                 # ramps laid in quarter steps; the others in half steps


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


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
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


# ---- leaves, trunks and ferns

def rim(pts):
    """Points closely spaced round a closed hand-laid outline, and the mask inside it."""
    q = []
    for (a, b), (c, d) in zip(pts, pts[1:] + pts[:1]):
        n = int(max(abs(c - a), abs(d - b)) * 2) + 1
        q += [(a + (c - a) * i / n, b + (d - b) * i / n) for i in range(n)]
    return np.array(q), poly(pts)


def crown(T, hole, ramp, tone, size, glow=1.6, spread=1.0, low=40, seed=1, keep=None, reach=99):
    """One rank of crowns meeting over the road: clumps of leaf on a jittered lattice everywhere outside `hole` (a hand-laid outline, or several) down to the row `low`, those round its edge last, so that they hang whole before the light.
    size: a clump's radius across; tone: its middle step; glow: steps added toward the light at the tunnel's end; keep: a mask nothing is painted in; reach: how far from the hole the rank goes."""
    parts = [rim(h) for h in (hole if isinstance(hole[0], list) else [hole])]
    edge, inside = np.vstack([q for q, _ in parts]), np.any([m for _, m in parts], axis=0)
    lx, ly = LIGHT['at']
    todo = []
    gap = size * 1.25
    for j in range(-1, int(low / (gap * 0.8)) + 2):
        for i in range(-1, int(N / gap) + 2):
            x = (i + 0.5 * (j % 2) + 0.7 * (float(_hash(float(i), float(j), seed)) - 0.5)) * gap
            y = (j + 0.7 * (float(_hash(float(i), float(j), seed + 1)) - 0.5)) * gap * 0.8
            d = float(np.hypot(edge[:, 0] - x, edge[:, 1] - y).min())
            if y > low or (0 <= x < N and 0 <= y < N and inside[int(y), int(x)]) or d < size * 0.45 or d > reach:
                continue
            todo.append((-d, x, y, size * (0.85 + 0.4 * float(_hash(float(i), float(j), seed + 2))), float(_hash(float(i), float(j), seed + 3))))
    for k, (d, x, y, r, n) in enumerate(sorted(todo)):
        clump(T, x, y, r, ramp, tone + 1.0 * (n - 0.5) + glow * math.exp(-math.hypot(x - lx, (y - ly) * 1.1) / LIGHT['reach']), seed + k, spread, keep)


def clump(T, x, y, r, ramp, tone, seed, spread=1.0, keep=None):
    """One ragged clump of leaf, pale above toward the sun and dark at its foot, a few single leaves catching the light."""
    u, v = (XX - x) / r, (YY - y) / (0.72 * r)
    on = np.hypot(u, v) + 0.50 * (vn(XX, YY, 1.6, seed) - 0.5) < 1
    own = 0.62 * u - 0.80 * v + 0.30 * (vn(XX, YY, 1.9, seed + 50) - 0.5)
    s = tone + spread * np.select([own > 0.50, own > -0.10, own > -0.55], [1.8, 0.3, -0.9], -1.9) + 1.3 * ((own > 0.35) & (vn(XX, YY, 1.4, seed + 77) > 0.68))
    T.put(on if keep is None else on & ~keep, ramp, whole(np.clip(s, 0.4, 9.4), 1))


def trunk(T, left, right, tone=(1.4, 6.6), ramp='pe_road_bark', split=0.62, plates=5.0, seed=3, moss=None, below=None):
    """An old trunk or limb from its hand-laid edges, (column, row) points from the top down: shade on the left, a lit band toward the sun on the right, long leaning plates of bark between; moss: (from row, to row) on the shaded side."""
    a = np.interp(YY, [q[1] for q in left], [q[0] for q in left])
    z = np.interp(YY, [q[1] for q in right], [q[0] for q in right])
    on = (XX >= np.round(a)) & (XX <= np.round(z)) & (YY >= left[0][1]) & (YY <= left[-1][1])
    if below is not None:
        on &= below
    u = (XX - a + 0.5) / np.maximum(z - a + 1, 1)
    bark = vn(u * plates * 1.3, YY / 8.0, 1.0, seed)                                         # plates run up the trunk
    s = np.interp(u, [0, 0.25, split, split + 0.18, 1], [tone[0] + 0.6, tone[0], tone[0] + 0.36 * (tone[1] - tone[0]), tone[1] - 0.8, tone[1]])
    s = s + np.select([bark > 0.66, bark < 0.32], [1.1, -1.2], 0.0)
    T.put(on, ramp, whole(np.clip(s, 0.3, 8.6), 1))
    if moss:
        T.put(on & (u < 0.42) & (YY >= moss[0]) & (YY <= moss[1]) & (vn(XX, YY, 2.4, seed + 4) > 0.45), 'pe_maple', whole(2.4 + 1.8 * (vn(XX, YY, 1.6, seed + 5) > 0.6), 1))
    return on


def limb(T, pts, ramp='pe_road_bark', tone=2.4, light=2.4, hidden=None):
    """A bough: (column, row, width) points laid by hand, a smooth line between; its upper side toward the light is paler."""
    at = np.arange(len(pts), dtype=float)
    t = np.linspace(0, len(pts) - 1, 160)
    xs, ys, ws = (curve(list(zip(at, [q[i] for q in pts])), t) for i in range(3))
    best = np.full((N, N), 9.0)
    side = np.zeros((N, N))
    for x, y, w, dx, dy in zip(xs, ys, ws, np.gradient(xs), np.gradient(ys)):
        d = np.hypot(XX - x, YY - y) / max(w / 2, 0.5)
        g = math.hypot(dx, dy) or 1
        nx, ny = -dy / g, dx / g
        if nx * 0.6 - ny * 0.8 < 0:
            nx, ny = -nx, -ny
        new = d < best
        best = np.where(new, d, best)
        side = np.where(new, ((XX - x) * nx + (YY - y) * ny) / max(w / 2, 0.5), side)
    on = best <= 1.0
    if hidden is not None:
        on &= ~hidden
    T.put(on, ramp, whole(np.clip(tone + np.select([side > 0.4, side < -0.4], [light, -1.0], 0.3), 0.3, 8), 1))


def fern(T, x, foot, fronds, tone, size=1.0, nod=0.0, light=0.8, ramp='pe_maple'):
    """A fern: fronds (reach to the side, height, droop of the tip, depth of the blade) laid by hand from one crown, back ones first. Each arches over: a pale unbroken rib, a toothed blade hanging under it, and a dark line below that
    parts it from the frond behind. nod: rows that the tips of the last two fronds dip."""
    for k, (reach, high, droop, broad) in enumerate(fronds):
        reach, high, broad = reach * size, high * size, broad * size
        bend = droop * size + (nod if k == len(fronds) - 1 else 0.6 * nod if k == len(fronds) - 2 else 0)
        rib = {}
        for j in range(81):
            t = j / 80
            row = foot - high * math.sin(min(1.0, t / 0.8) * math.pi / 2) + bend * max(0.0, (t - 0.5) / 0.5) ** 1.8
            c, y = int(math.floor(x + reach * t + 0.5)), int(math.floor(row + 0.5))
            lo, hi, _ = rib.get(c, (y, y, t))
            rib[c] = min(lo, y), max(hi, y), t
        cols = sorted(rib, key=lambda c: rib[c][2])
        s, under = tone + 0.3 * k, {}
        for n, c in enumerate(cols):
            deep = broad * math.sin(math.pi * min(1.0, 0.10 + 0.88 * rib[c][2])) ** 0.7
            under[c] = rib[c][1] + int(math.floor(deep - (0.9 if n % 2 else 0) + 0.5))
        for c in cols:
            for y in range(rib[c][0] + 1, under[c] + 2):
                T.dot(c, y, ramp, 0.6)
        for c in cols:
            lo, hi, t = rib[c]
            for y in range(lo, under[c] + 1):
                T.dot(c, y, ramp, whole(s + light * t - (y > hi + 1) + (0.5 if c % 2 else -0.5), 1))
        for c in cols:
            lo, hi, t = rib[c]
            for y in range(lo, hi + 1 if abs(reach) < 4 or hi - lo < 2 else lo + 2):
                T.dot(c, y, ramp, whole(s + 1.8 + light * t - (t > 0.97), 1))


# fronds of the ferns, by hand, back ones first
BIG = [(4, 14, 1, 1.6), (-5, 13, 1.6, 1.8), (10, 11.4, 3.4, 2.4), (14, 5.4, 3.4, 2.4), (-10, 10.4, 3.6, 2.4), (7, 7.5, 4, 2.2)]
WIDE = [(-4, 13, 1, 1.6), (4, 12.4, 1.6, 1.8), (12, 5.6, 3.4, 2.4), (-10, 8, 3, 2.4), (-13, 4, 2.6, 2.2)]
MID = [(2, 6.6, 1, 1), (-5, 5, 2.8, 1.6), (6, 4.2, 2.6, 1.6)]


# ---- the road

class Road:
    """The lane in metres. middle: (row, column) points of its middle by hand; H: eye level's row; eye: its height in metres. `out` is each pixel's place across it, -1 at the left edge to 1 at the right; `scale` the pixels to a metre."""

    def __init__(self, P):
        self.H = P['H']
        self.scale = np.maximum(YY - P['H'], 0.6) / P['eye']
        rows = np.arange(N, dtype=float)
        mid = curve(P['middle'], np.clip(rows, P['middle'][0][0], P['middle'][-1][0]))
        self.mid = mid
        self.half = P['wide'] / 2 * np.maximum(rows - P['H'], 0.6) / P['eye'] + P.get('more', 0.0)
        self.off = XX - mid[:, None]
        self.out = self.off / self.half[:, None]
        self.beyond = (np.abs(self.off) - self.half[:, None]) / self.scale                # metres outside its edge


def lay_road(T, R, P):
    """Packed red clay: two soft wheel tracks, a ragged strip of grass between them, crumbling edges; low red banks with turf hanging over them."""
    y = YY - P['H']
    far = np.clip(1 - y / 10.0, 0, 1)
    # grass on both sides, deeper in shade near us
    n = vn(XX + 0.6 * YY, YY * 1.7, 4.0, 11)
    land = YY >= curve(P['land'], np.arange(N, dtype=float))[None, :]
    T.put(land, 'pe_field', whole(3.0 + 1.6 * (n > 0.62) - 1.0 * (n < 0.34) + 1.2 * far, 1))
    T.put(land & (vn(XX, YY * 1.4, 2.2, 12) > 0.60), 'pe_maple', whole(2.4 + 1.6 * (n > 0.5) + 1.6 * far, 1))
    here = land & (YY > P['H'] + P.get('start', 2))
    left = R.off < 0
    wob = 0.16 * (vn(XX, YY, 2.6, 21) - 0.5)
    bank = np.where(left, P['bank'][0], P['bank'][1]) * (1 + 1.1 * (vn(XX / 3.0, YY, 2.0, 22) - 0.5))
    q = R.beyond
    face = here & (q > 0) & (q < bank)
    T.put(face, 'pe_clay', whole(np.where(left, 4.6, 2.0) + 1.0 * (vn(XX, YY, 2.0, 23) - 0.4) + 1.0 * far, 1))
    T.put(here & (q >= bank) & (q < bank + 0.10 + 0.9 / R.scale), 'pe_field', 1.2)
    on = here & (R.out > -1 + wob) & (R.out < 1 + wob)
    grain = vn(XX / 2.6, YY, 1.5, 24)
    s = 3.2 + 0.0 * grain - 0.5 * (grain < 0.16)
    a = np.abs(R.out - 0.02)
    rut = (a > 0.34) & (a < 0.72)
    s = s + np.where(rut, 0.8, 0.0) - 0.7 * (a > 0.90)
    T.put(on, 'pe_clay', whole(np.clip(s + 1.6 * far, 1, 8), 2))
    strip = on & (a < 0.13 + 0.16 * (vn(XX, YY * 1.5, 2.0, 25) - 0.4)) & (y > 5)
    T.put(strip, 'pe_field', whole(4.0 + 1.8 * (vn(XX, YY, 1.5, 26) > 0.55) + far, 1))
    return on, strip


def dapples(P, p):
    """Steps that the late sun adds where it comes through the leaves: soft uneven patches laid by hand, (column, row, half width, half height, strength), leaning away from the sun. They drift a little as a breeze moves the
    crowns, each in its own time, and come back."""
    lift = np.zeros((N, N))
    for k, (x, y, a, b, up) in enumerate(P['sun']):
        sway = math.sin(2 * math.pi * (p / BEATS + 0.21 * k)) - math.sin(2 * math.pi * 0.21 * k)
        gx = XX - x - 1.1 * sway + 0.9 * (YY - y)
        d = np.hypot(gx / a, (YY - y - 0.3 * sway) / b) + 1.3 * (vn(gx, YY * 1.8, 2.8, 40 + k) - 0.5)
        lift = np.maximum(lift, up * ease((1.08 - d) / 0.42))
    return whole(lift, 2)


# ---- the bicycle and the fence

# w tyre, b frame, s saddle, h handlebar, k pedal and crank, r a wicker basket, R its shade
BIKE = {
    'art': ['...........hhh....',
            '.ssss......h......',
            '...b.......b.rrrr.',
            '...bbbbbbbbb.RrRr.',
            '..wwb.....bb.www..',
            '.w...b...b..b...w.',
            'w....bwb...w.b...w',
            'w..bbbkb...w..b..w',
            'w.....wk...w.....w',
            '.w...w......w...w.',
            '..www........www..'],
    'face': ['.......hh....',
             'sss....h.....',
             '.b.....b.rrr.',
             '.bbbbbbb.RrR.',
             '.wwb...bbwww.',
             'w..bw.b.wb..w',
             'w.bbkb..w.b.w',
             'w...w...w...w',
             '.www.....www.'],
}


def fence(T, P):
    """A plain rail fence beside the road: two level rails between stout posts whose tops end at the upper rail, so that nothing crosses."""
    f = P['fence']
    for x in f['posts']:
        for j in range(f['rails'][0][0], f['foot'] + 1):
            for i in range(2):
                T.dot(x + i, j, 'pe_wood', 4.8 if i else 1.8)
    for y, t in f['rails']:
        for x in range(f['from'], N):
            T.dot(x, y, 'pe_wood', t + (0.8 if vn(x / 4.0, y, 1.0, 5) > 0.5 else 0))
            T.dot(x, y + 1, 'pe_wood', 1.6)


def bicycle(T, x, foot, size):
    """A plain bicycle leaning on the rail, its tyres on row `foot`."""
    T.sprite(BIKE[size], x, foot, dict(w=('pe_wood', 7.4), b=('pe_butter', 6.6), s=('pe_wood', 8.6), h=('pe_wood', 8.6), k=('pe_mussel', 2.0), r=('pe_butter', 3.6), R=('pe_butter', 2.0)))


# ---- the fox

# facing right, feet on the last row: o coat, l its lit back, a shaded brush, w white tip and cheek, e eye, n nose, k black legs and ear tips, r a leg behind
FOX = {
    'big': {'trot': ['.......k.k..', '.......ooo..', 'ww.....oeo..', 'waa.lllowwn.', '.aallllow...', '...oooooo...', '...ko..ko...', '..k.k..k.k..', '..k..k.k..k.'],
           'step': ['.......k.k..', '.......ooo..', '.......oeo..', 'ww..lllowwn.', 'waallllow...', '..aoooooo...', '...oko.ok...', '....kk..kk..', '....k....k..'],
           'stand': ['.......k.k..', '.......ooo..', '.......oeo..', '....lllowwn.', '..allllow...', '.aaoooooo...', 'ww.ko..ko...', 'w..k.r.k.r..', '...k.r.k.r..']},
    'mid': {'trot': ['......k.k.', '......ooo.', 'w.....oown', 'waalllow..', '..ooooow..', '..oo.oo...', '.k..k..k..'],
           'step': ['......k.k.', '......ooo.', '......oown', 'wwalllow..', '.aooooow..', '..oo.oo...', '...kk.k...'],
           'stand': ['......k.k.', '......ooo.', '......oown', '...lllow..', '.aooooow..', 'aa.ooooo..', 'w..k.r.kr.'],
           'look': ['.....k.k..', '.....ooo..', '....nwoo..', '...lwwoo..', '.aooooow..', 'aa.ooooo..', 'w..k.r.kr.']},
    'small': {'trot': ['....k.k', 'w...oon', 'waoooow', '.ooooo.', '.k..k..'],
             'step': ['....k.k', '....oon', 'wwoooow', '.ooooo.', '..kk...']},
    'far': {'trot': ['...k.', 'wooo.', '.ooo.', '.k.k.'],
           'step': ['...k.', 'wooo.', '.ooo.', '..kk.']}}
COAT = dict(o=('pe_fox', 6.6), l=('pe_fox', 8.0), a=('pe_fox', 5.2), r=('pe_fox', 2.0), w=('pe_fox', 9.8), e=('pe_fox', 0.0), n=('pe_fox', 0.2), k=('pe_fox', 0.2))


def fox(T, P, p):
    """The fox at pose p, from the hand-written P['trot']: pose: (column of its left edge, row of its feet, size, drawing, facing right). A soft shadow on the ground, then the animal. Left out while it is out of sight."""
    if p not in P['trot']:
        return
    x, foot, size, pose, right = P['trot'][p]
    rows = FOX[size][pose]
    bark = np.isin(T.name, [T.names.index(n) for n in ('pe_road_bark', 'pe_road_bark_far')])          # it goes behind the trees
    S = Tones()
    S.sprite(rows, x, foot, COAT, flip=not right)
    on = (S.step >= 0) & ~bark
    if on.any(0).sum() < 4:                                                                   # never a loose scrap of it beside a tree
        return
    for q in range(x + 2, x + len(rows[0]) - 2):
        if 0 <= q < N and foot + 1 < N and T.names[T.name[foot + 1, q]] in ('pe_clay', 'pe_field', 'pe_maple') and on[foot - 3:foot + 1, q].any():
            T.step[foot + 1, q] = max(1.0, T.step[foot + 1, q] - 1.0)
    over(T, S, on)


def leaves(T, P, p):
    """Three leaves let go at unlike times and rock down through the light."""
    for x, top, foot, start, long, tone in P['fall']:
        u = (p - start) / long
        if 0 < u < 1:
            y = top + (foot - top) * u
            x = x + 2.2 * math.sin(5.2 * u + x) - 3.0 * u
            T.dot(x, y, 'pe_maple', tone)
            T.dot(x + 1, y - (1 if math.sin(9 * u + x) > 0 else 0), 'pe_maple', tone - 1.4)


# ---- the picture

PLAN = {
    True: dict(H=26, eye=2.0, wide=2.4, more=0.8,
               middle=[(27, 19), (29, 23.5), (31, 29), (33, 34), (35, 37), (38, 37.6), (42, 34.4), (47, 29.0), (54, 22.5), (63, 15.5)],
               land=[(0, 42), (8, 40), (18, 35), (24, 31), (32, 29), (44, 31), (54, 34), (63, 36)], bank=(0.42, 0.30),
               light=dict(at=(28, 23), reach=14.0),
               holes=[[(24, 30), (23, 25), (23, 20), (26, 16), (30, 14), (34, 15), (36, 19), (35, 24), (33, 27), (33, 30)],
                      [(19, 34), (16, 24), (18, 15), (25, 10), (34, 8), (42, 12), (46, 21), (44, 33)],
                      [(8, 44), (7, 28), (10, 17), (18, 9), (30, 5), (43, 7), (53, 14), (56, 26), (54, 40)]],
               trunks=[([(38, 12), (39, 20), (38, 31)], [(39, 12), (40, 20), (41, 31)], (2.4, 7.0), 'pe_road_bark_far', 4),
                       ([(21, 12), (20, 22), (17, 33)], [(22, 12), (22, 22), (22, 33)], (1.8, 7.0), 'pe_road_bark_far', 5),
                       ([(13, 6), (14, 16), (13, 27), (12, 33), (9, 39)], [(17, 6), (17, 16), (17, 27), (18, 33), (22, 39)], (1.4, 6.8), 'pe_road_bark', 6),
                       ([(43, 6), (46, 16), (47, 27), (46, 32), (44, 37)], [(45, 6), (48, 16), (50, 27), (51, 32), (54, 37)], (1.8, 7.0), 'pe_road_bark', 7),
                       ([(56, 14), (57, 24), (57, 34), (55, 40), (52, 44)], [(60, 14), (61, 24), (62, 34), (64, 40), (67, 44)], (1.0, 6.6), 'pe_road_bark', 12),
                       ([(-1, 0), (-3, 12), (-4, 26), (-3, 42), (-6, 58)], [(4, 0), (5, 12), (6, 26), (7, 40), (9, 48), (13, 54), (15, 57)], (1.0, 6.6), 'pe_road_bark', 9)],
               limbs=[[(3, 22, 5), (9, 13, 4), (17, 8, 3), (27, 6, 2.2), (34, 7, 1.4)], [(60, 24, 5), (58, 15, 4), (53, 9, 2.6), (46, 6, 1.8)]],
               cover=[(34.5, 7, 3.0), (48.6, 7, 3.6)],
               over=[(8, 44), (6, 28), (8, 14), (20, 1), (40, 0), (54, 8), (60, 26), (64, 50)], overlow=12,
               far_land=28, sun=[(28, 30, 5, 1.6, 2.4), (30, 59, 8, 3.0, 2.2), (39, 47, 5, 2.2, 2.0), (35, 53, 4, 1.4, 1.5), (18, 54, 4, 1.6, 1.4), (20, 61, 4, 1.8, 1.8), (37, 35.5, 6, 1.6, 2.2), (31, 41, 4, 1.3, 1.2), (53, 56, 5, 2, 1.6), (12, 38, 4, 1.6, 2.0)],
               wisps=[(33.5, 15.5, 2.8), (24, 21, 2.0)],
               fence={'from': 44, 'foot': 50, 'posts': (44, 61), 'rails': ((40, 4.4), (44, 3.6))}, shade=(24, 47, 13, 9), bike=(45, 53, 'art'),
               ferns=[(15, 41, 'MID', 3.0, 1.0)], front=[(2, 62, 'BIG', 3.4, 1.0), (58, 66, 'WIDE', 3.2, 1.0)],
               trot={0: (16, 48, 'big', 'trot', True), 1: (18, 47, 'big', 'step', True), 2: (20, 46, 'big', 'trot', True), 3: (23, 45, 'mid', 'step', True), 4: (25, 43, 'mid', 'stand', True),
                     **{p: (25, 43, 'mid', 'look', True) for p in range(5, 9)}, 9: (25, 43, 'mid', 'stand', True), 10: (27, 42, 'mid', 'trot', True), 11: (30, 40, 'mid', 'step', True),
                     12: (33, 38, 'small', 'trot', True), 13: (33, 36, 'small', 'step', False), 14: (31, 34, 'small', 'trot', False), 15: (29, 32, 'far', 'step', False), 16: (26, 31, 'far', 'trot', False),
                     17: (23, 30, 'far', 'step', False), 18: (20, 30, 'far', 'trot', False),
                     24: (3, 57, 'big', 'trot', True), 25: (5, 56, 'big', 'step', True), 26: (7, 55, 'big', 'trot', True), 27: (9, 54, 'big', 'step', True), 28: (11, 53, 'big', 'trot', True),
                     29: (13, 51, 'big', 'step', True), 30: (15, 49, 'big', 'trot', True), 31: (16, 48, 'big', 'stand', True)},
               fall=[(31, 12, 44, 17, 12, 8.6), (39, 9, 47, 5, 13, 8.0), (25, 12, 38, 24, 10, 9.0)]),
    False: dict(H=38, eye=2.0, wide=2.4, more=0.6,
                middle=[(39, 20), (41, 25), (43, 30), (45, 33.4), (47, 34.4), (50, 33), (54, 28.5), (59, 21.5), (63, 16)],
                land=[(0, 50), (8, 48), (18, 45), (24, 42), (32, 40), (44, 42), (54, 44), (63, 46)], bank=(0.42, 0.30),
                light=dict(at=(28, 35), reach=10.0),
                holes=[[(22, 42), (22, 38), (21, 35), (24, 32), (28, 32), (31, 31), (34, 33), (33, 37), (35, 39), (35, 42)],
                       [(19, 46), (17, 38), (19, 31), (25, 28), (34, 27), (41, 29), (45, 35), (43, 45)],
                       [[(8, 56), (8, 40), (11, 32), (18, 30), (30, 28), (43, 30), (51, 33), (54, 40), (54, 52)], [(24, -4), (19, 2), (12, 5), (10, 9), (14, 13), (12, 18), (16, 22), (18, 26), (31, 26), (45, 25), (48, 20), (52, 15), (48, 10), (52, 5), (38, 1), (35, -4)]]],
                trunks=[([(38, 27), (39, 34), (38, 43)], [(39, 27), (39, 34), (41, 43)], (2.4, 7.0), 'pe_road_bark_far', 4),
                        ([(21, 27), (20, 35), (17, 45)], [(21, 27), (21, 35), (21, 45)], (1.8, 7.0), 'pe_road_bark_far', 5),
                        ([(13, 22), (14, 30), (13, 40), (10, 49)], [(16, 22), (16, 30), (17, 40), (20, 49)], (1.4, 6.8), 'pe_road_bark', 6),
                        ([(45, 24), (47, 32), (47, 40), (45, 47)], [(47, 24), (49, 32), (50, 40), (53, 47)], (1.8, 7.0), 'pe_road_bark', 7),
                        ([(56, 14), (57, 28), (58, 44), (55, 52)], [(60, 14), (61, 28), (63, 44), (66, 52)], (1.0, 6.6), 'pe_road_bark', 12),
                        ([(-1, 8), (-3, 20), (-3, 46), (-6, 60)], [(4, 8), (5, 20), (6, 36), (6, 48), (9, 55), (13, 60)], (1.0, 6.6), 'pe_road_bark', 9)],
                limbs=[[(3, 34, 4), (8, 25, 3.2), (9, 22, 2)], [(60, 32, 4), (57, 25, 3), (56, 22, 2)]],
                over=[(9, 60), (7, 34), (11, 20), (12, -4), (50, -4), (52, 20), (58, 34), (64, 60)], overlow=22,
                hang=[(13, 26.5, 4.6), (50, 28.0, 4.8), (19, 29.4, 4.6), (43, 30.2, 4.6), (25, 27.8, 3.6), (37.5, 28.4, 4.2), (31, 27.2, 3.2)], far_land=40, sun=[(28, 42, 4, 1.2, 2.4), (25, 60.5, 6, 2.0, 2.2), (34, 55, 4, 1.5, 2.0), (27, 56.5, 3, 1.2, 1.4), (14, 61, 3, 1.4, 1.5), (34, 47, 5, 1.2, 2.2), (54, 62, 5, 1.6, 1.6), (12, 49, 4, 1.4, 2.0)],
                wisps=[(34.5, 34, 2.4)],
                fence={'from': 43, 'foot': 57, 'posts': (43, 61), 'rails': ((48, 4.4), (52, 3.6))}, shade=(22, 54, 13, 6), bike=(45, 60, 'face'),
                ferns=[(15, 50, 'MID', 3.0, 0.9)], front=[(2, 65, 'BIG', 3.4, 0.85), (64, 69, 'WIDE', 3.2, 0.8)],
                trot={0: (16, 55, 'big', 'trot', True), 1: (18, 54, 'big', 'step', True), 2: (20, 53, 'big', 'trot', True), 3: (22, 52, 'mid', 'step', True), 4: (24, 52, 'mid', 'stand', True),
                      **{p: (24, 52, 'mid', 'look', True) for p in range(5, 9)}, 9: (24, 52, 'mid', 'stand', True), 10: (27, 50, 'small', 'trot', True), 11: (29, 49, 'small', 'step', True),
                      12: (31, 48, 'small', 'trot', True), 13: (31, 47, 'small', 'step', False), 14: (30, 45, 'far', 'trot', False), 15: (27, 43, 'far', 'step', False), 16: (24, 42, 'far', 'trot', False), 17: (21, 42, 'far', 'step', False), 18: (18, 42, 'far', 'trot', False),
                      25: (3, 61, 'big', 'trot', True), 26: (5, 60, 'big', 'step', True), 27: (8, 59, 'big', 'trot', True), 28: (10, 58, 'big', 'step', True), 29: (12, 57, 'big', 'trot', True),
                      30: (14, 56, 'big', 'step', True), 31: (16, 55, 'big', 'stand', True)},
                fall=[(31, 30, 50, 17, 9, 8.6), (39, 30, 54, 5, 10, 8.0)]),
}
FRONDS = dict(BIG=BIG, WIDE=WIDE, MID=MID)
LIGHT = {}
STILL = {}


def copy_of(T):
    S = Tones()
    S.step, S.name, S.names = T.step.copy(), T.name.copy(), list(T.names)
    return S


def ground_of(art):
    """All that stays where it is, painted once: the light at the end, three ranks of crowns, the trees, the road, the fence and the bicycle."""
    P = PLAN[art]
    H = P['H']
    LIGHT.update(P['light'])
    T = Tones()
    d = np.hypot(XX - P['light']['at'][0], (YY - P['light']['at'][1]) * 1.1)
    T.put(YY < N, 'pe_golden', whole(np.clip(9.6 - 0.16 * d, 7, 10), 4))
    far, mid, near = P['holes']
    T.put(YY >= P['far_land'] + (vn(XX, 0 * XX, 3.0, 9) > 0.6), 'pe_road_far', whole(6.4 + 1.0 * (YY > P['far_land'] + 1), 1))
    tr = P['trunks']
    T.put(~rim(far)[1], 'pe_road_far', 2.6)
    crown(T, far, 'pe_road_far', 3.2, 2.8 if art else 2.2, glow=4.4, low=H + 5, seed=2)
    for k, (x, y, r) in enumerate(P['wisps']):
        clump(T, x, y, r, 'pe_road_far', 5.4, 400 + k)
    for q in tr[:2]:
        trunk(T, *q[:4], seed=q[4], plates=2)
    crown(T, mid, 'pe_road_mid', 2.6, 4.0 if art else 3.0, glow=3.4, low=H + 15, seed=8)
    for q in tr[2:4]:
        trunk(T, *q[:4], seed=q[4], plates=3)
    if not art:
        T.put(YY < 29, 'pe_road_shade', whole(2.0 + 1.6 * YY / 28, 4))
    crown(T, near, 'pe_maple', 2.3 if art else 2.0, 5.4 if art else 4.4, glow=2.4, low=H + 10, seed=15)
    for k, (x, y, r) in enumerate(P.get('hang', ())):
        clump(T, x, y, r, 'pe_maple', 2.2, 300 + k)
    for q in P['limbs']:
        limb(T, q)
    for k, (x, y, r) in enumerate(P.get('cover', ())):                                       # leaves in front of the boughs
        clump(T, x, y, r, 'pe_maple', 2.6, 500 + k)
    lay_road(T, Road(P), P)
    trunk(T, *tr[4][:4], seed=tr[4][4], plates=4)
    trunk(T, *tr[5][:4], seed=tr[5][4], plates=5, moss=(18, 56))
    crown(T, P['over'], 'pe_maple', 1.8, 5.0, glow=1.0, low=P['overlow'], seed=33)
    for x, foot, kind, tone, size in P['ferns']:
        fern(T, x, foot, FRONDS[kind], tone, size)
    bark = np.isin(T.name, [T.index(n) for n in ('pe_road_bark', 'pe_road_bark_far')])
    for y, x in zip(*np.where(bark & (YY < P['overlow'] + 4))):                              # scraps of bough between the leaves
        if bark[max(0, y - 1):y + 2, max(0, x - 1):x + 2].sum() < 5:
            T.dot(x, y, 'pe_maple', 1.4)
    x, y, a, b = P['shade']                                                                  # an even patch of shade where the fox first stands
    soft = whole(1.6 * ease((1.25 - np.hypot((XX - x) / a, (YY - y) / b)) / 0.5), 2)
    T.step = np.where(T.name == T.index('pe_clay'), np.maximum(T.step - soft, 2.0), T.step)
    fence(T, P)
    bicycle(T, *P['bike'])
    if not art:                                                                              # no leaf within 2 px of any pixel the clock or the date can light
        T.put((XX >= 17) & (XX <= 45) & (YY >= 4) & (YY <= 24), 'pe_road_shade', whole(2.0 + 1.6 * YY / 28, 4))
    uncross(T)
    return T


def scene(art, p=0):
    P = PLAN[art]
    if art not in STILL:
        STILL[art] = ground_of(art)
    T = copy_of(STILL[art])
    lit = np.isin(T.name, [T.index(n) for n in ('pe_clay', 'pe_field', 'pe_maple')]) & (YY > P['H'] + 4)
    T.step = np.where(lit, T.step + dapples(P, p), T.step)
    crowns = np.isin(T.name, [T.index(n) for n in ('pe_maple', 'pe_road_mid')]) & (YY < P['H'] + 4) & (art | (YY > 29) | (XX < 9) | (XX > 55))
    wind = np.clip(np.cos(2 * math.pi * ((XX + 0.6 * YY) / 72.0 - p / BEATS)), 0, 1) ** 2          # a slow breeze through the crowns
    T.step = np.where(crowns, T.step + whole(1.1 * wind, 2), T.step)
    fox(T, P, p)
    for k, (x, foot, kind, tone, size) in enumerate(P['front']):
        nod = 2.0 * math.sin(math.pi * (p - 19) / 7) if k == 0 and 19 < p < 26 else 0
        fern(T, x, foot, FRONDS[kind], tone, size, nod=nod)
    leaves(T, P, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'road')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('pe_road_shade', i / 4))) for t in TEXT for i in range(41)) >= 4.55
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'shade under the crowns': [(0, pk.shade('pe_road_shade', 2.0)), (28, pk.shade('pe_road_shade', 3.6))]})
    pk.finish(problems, code)
