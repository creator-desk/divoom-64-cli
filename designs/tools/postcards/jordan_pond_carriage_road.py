"""jordan-pond-carriage-road: cyclists on a carriage road in Acadia, for the Maine series on a 64x64 LED panel.

The picture. A granite bridge crosses a small rocky stream in deep green woods: one round arch with its ring of wedge stones, rough blocks of unlike size in soft rose and grey-lilac, and a low parapet of big squared
stones, level on one row right across. Cyclists in bright clothes and helmets ride over it before a glade full of sun, between firs and leaves. The stream comes out through the arch and down two steps between
boulders, with ferns on both banks, and sunlight lies in broad soft patches on leaves and stone.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Two riders are over the arch; they ride on and out behind the leaves at the right. A third comes from behind the fir at the left, lifts a hand
to the stream and rides on, and the first two come again. The water runs all the while, a fern nods twice, and the patches of sun drift a column and back.

The face. The same bridge stands lower and smaller, with a smaller drawing of each cyclist, under an open gap of clear sky between the firs. Nothing at x 10-54 above row 28 changes.

Helpers: cyclist (four pedalling poses, two sizes, `ride` and `wave`), riders (a lap of 96 columns at 3 px a pose closes in one loop), bridge and inside (a square-on arch bridge in any size), stones (rough courses), water
(pools and chutes), rock, clump, firs, birch, fern, sunlight, tidy (takes out stray single pixels)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'jordan-pond-carriage-road'
FRAMES, SPEED = 48, 200
META = {"title": "Carriage Road", "category": "nature",
        "description": "Cyclists cross a granite arch bridge on a carriage road in the green woods of Acadia, in Maine, one of them waving at the stream that tumbles out below between ferns. "
                       "#maine #cycling #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sea blue and a date in lobster red; every pixel behind it has relative luminance 0.302 or more
TEXT = ('#0C2450', '#5C0A2A')

# The series' ramps (from lobster_boat_dawn.py) and this picture's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # salt-blue morning sky: salt blue (0-2), clear blue (3-4), pale blue (5-6), silver (7-8), cream (9-10)
    'me_morning': pk.make_ramp(['#2F6AB8', '#5592D6', '#86B8EA', '#B6D8F2', '#DDEBF0', '#FFF6E0']),
    # pink granite: violet shade (0-2), mauve (3-4), rose (5-6), pink granite (7-8), sunlit (9-10)
    'me_granite': pk.make_ramp(['#3A3464', '#6C5486', '#A87896', '#DCA09E', '#F8C8B0', '#FFEAD4']),
    # spruce: ink blue (0-1), blue spruce (2-3), spruce green (4-5), light green (6-7), sunlit tips (8-10)
    'me_spruce': pk.make_ramp(['#071A34', '#0C3244', '#14504C', '#2C7650', '#74A85C', '#DCDC90']),
    # birch and maple leaf: blue shade (0-1), deep green (2-3), leaf green (4-5), yellow green (6-7), sunlit (8-10)
    'me_leaf': pk.make_ramp(['#0C3A4C', '#1A6C58', '#44A048', '#94CC4C', '#DCEA74', '#FFFAC0']),
    # fern, meadow and blueberry leaf: blue shade (0-1), blue green (2-3), fern green (4-5), fresh green (6-7), sunlit (8-10)
    'me_meadow': pk.make_ramp(['#103250', '#175C5C', '#2E8C5C', '#6CBA68', '#BCDC84', '#FAF4B4']),
    # ripe blueberries, and denim or any blue cloth: ink (0-1), deep blue (2-3), blue (4-5), powder blue (6-8), bloom (9-10)
    'me_berry': pk.make_ramp(['#161C4A', '#2A3A80', '#4860B4', '#7C94D6', '#B4C8EE', '#EEF0FA']),
    # weathered shingle: violet shade (0-2), slate lilac (3-4), silver lilac (5-7), sunlit (8-10)
    'me_shingle': pk.make_ramp(['#2E3060', '#54588C', '#8082B0', '#B0AACA', '#DECED4', '#FFF0DC']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-5), lilac white (6-7), warm white (8-10)
    'me_white': pk.make_ramp(['#3E5CA0', '#6E90C8', '#A4BEE4', '#D2DCF0', '#FFF0DC', '#FFFEF6']),
    # red and coral paint: wine (0-1), dark red (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'me_red': pk.make_ramp(['#3A0E34', '#7C1A3C', '#C42C34', '#F0543E', '#FF9A78', '#FFDCC0']),
    # teal paint of boats and buoys, and green cloth: navy (0-1), deep teal (2-3), teal (4-5), aqua (6-7), pale (8-10)
    'me_teal': pk.make_ramp(['#0A2444', '#0E4C66', '#127C84', '#36AEA4', '#8CDCC8', '#E8FAEC']),
    # oilskins, orange and yellow paint, yellow trap wire, warm cloth: wine (0-1), rust (2-3), orange (4-5), amber (6), yellow (7-8), pale (9-10)
    'me_oilskin': pk.make_ramp(['#4E1A3A', '#A83428', '#EE6A1C', '#FFA81C', '#FFDC48', '#FFF6B0']),
    # sail canvas: violet shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), white (9-10)
    'me_canvas': pk.make_ramp(['#5A5C96', '#8C88B8', '#C4B4CC', '#EED2C4', '#FFEACC', '#FFFBEE']),
    # moose, beaver, dark fur and hair: ink (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'me_moose': pk.make_ramp(['#1A1230', '#3E2438', '#6E4440', '#A46E4E', '#D6A678', '#FAE0B8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'me_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # clear brook water: deep green-blue shade (0-2), teal (3-4), clear aqua (5-6), pale aqua (7-8), white in the sun (9-10)
    'me_carriage_brook': pk.make_ramp(['#0C2C50', '#145A7A', '#2A92A2', '#74CCC6', '#C8EEE0', '#FFFCEA']),
    # a raspberry jersey: wine (0-2), raspberry (3-6), pink (7-10)
    'me_carriage_pink': pk.make_ramp(['#4A1048', '#8C1C60', '#D02C78', '#F45C9C', '#FFA4C4', '#FFE0EA']),
})
FINE = ('me_morning',)          # ramps laid in quarter steps; the others in half steps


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


# ---- light through the leaves

# broad soft patches of sun, laid by hand: (column, row, half width, half height, steps added). They slant the way the light falls, and drift one column and back in a loop.
PATCHES = {
    True: [(19, 31, 7, 4, 2.4), (45, 35, 6, 4.5, 2.4), (30, 60, 9, 3, 1.2), (9, 47, 6, 4, 1.8), (56, 47, 6, 5, 1.6), (8, 12, 4, 5, 1.2), (4, 33, 4, 4, 1.8), (57, 16, 6, 5, 1.4)],
    False: [(18, 44, 7, 3, 2.4), (45, 48, 5, 4, 2.4), (30, 61, 9, 2.5, 1.1), (6, 46, 5, 3, 1.4), (58, 48, 4, 3, 1.4), (4, 34, 4, 5, 2.0), (6, 18, 3, 4, 1.6), (59, 36, 5, 5, 1.2)],
}


def sunlight(art, p):
    """The steps the sun adds at each pixel: hand-laid slanting ellipses with one half-lit ring, drifting a column over the loop."""
    move = (0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS)) * (art | (YY > 29))          # on the face nothing beside the text moves
    s = np.zeros((N, N))
    for x, y, a, b, up in PATCHES[art]:
        u = (XX - x - move + 0.5 * (YY - y)) / a
        d = np.hypot(u, (YY - y) / b) + 0.35 * (vn(XX, YY, 3.0, int(x)) - 0.5)
        s = np.maximum(s, np.select([d < 0.72, d < 1.0], [up, up / 2], 0))
    return whole(s, 2)


# ---- woods

def clump(T, x, y, a, b, ramp='me_leaf', step=4.0, seed=0, sun=1, deep=1.9, rough=0.62):
    """One mass of leaves: a ragged round of small sprays, dark at its foot and paler toward the sun at the upper right."""
    u, v = (XX - x) / a, (YY - y) / b
    r = np.hypot(u, v)
    d = r + rough * (_hash(np.floor(XX / 2 + 0.5 * (YY % 2)), YY, seed) - 0.5) * (r > 0.5)
    own = 0.6 * sun * u - 0.8 * v + 0.75 * (vn(XX * 0.8, YY * 1.5, 2.2, seed + 9) - 0.5)
    T.put(d < 1, ramp, whole(step + np.select([own > 0.62, own > 0.15, own > -0.4], [deep, deep / 2, 0], -deep * 0.7), 2))


def spruce(T, x, foot, tall, wide, seed=0, light=0.0, sun=1):
    """A near spruce with drooping boughs at unlike heights on its two sides, lit toward the sun."""
    for j in range(tall):
        y, u = foot - tall + 1 + j, (j + 1) / tall
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.5 + 0.5 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                edge = q >= reach - 1.2
                T.dot(x + side * q, y, 'me_spruce', 3.4 + (1.2 if side == sun else -0.8) + (0.9 if part == 1 else -0.8 if part == 3 else 0) + (1.4 if edge and side == sun else 0) + light)


def firs(T, trees, foot, step, ramp='me_spruce', seed=0, sun=1):
    """A rank of firs in two flat tones: trees, hand-laid (column, tip row, half width at the foot), pointed crowns that widen downward in drooping tiers, their two sides out of step; filled below down to row `foot`."""
    for k, (x, tip, half) in enumerate(trees):
        for y in range(tip, foot + 1):
            j = y - tip
            for side in (-1, 1):
                part = (j + (2 if side > 0 else 0) + k) % 4
                reach = 0 if j < 2 else min(half, half * (j / (half * 3.2)) ** 0.85) * (0.45, 0.75, 1.0, 1.3)[part]
                for q in range(0, int(reach + 0.5) + 1):
                    T.dot(x + side * q, y, ramp, step + (1.0 if side == sun and q else 0) - (1.0 if part == 0 and q else 0) + (0.9 if side == sun and q and q >= int(reach + 0.5) - 1 and part > 1 else 0))


def birch(T, pts, wide=2, light=0.0, seed=0):
    """A pale birch trunk along hand-laid (column, row) points, its sunny side to the right, with short dark scars on alternate sides."""
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    xs, ys = [a for a, _ in pts], [b for _, b in pts]
    for y in range(y0, y1 + 1):
        x = int(math.floor(np.interp(y, ys, xs) + 0.5))
        for i in range(wide):
            scar = (y * 3 + seed) % 11 == (0 if i else 5)
            T.dot(x + i, y, 'me_canvas', (7.4 if i == wide - 1 else 4.6) - 3.4 * scar + light)


# a clump of fern, by hand: fronds that arch out from one crown. q the pale rib, o lit leaflets, m leaflets in shade below it
FERN = {
    'big': ['.......o.....o......',
            '..ooo..oq...qo..oo..',
            '.oqqqo..qo.oq.ooqqo.',
            'o.mqqqo.oq.qooqqmmqo',
            '..m.mqqo.qoqoqqm.m.o',
            '.....mqqoqqqqqm.....',
            '.oooo.mmqqqqqmoooo..',
            'oqqqqqo.mqqqmoqqqqo.',
            'o.m.mqqooqqooqqm.mqo',
            '....m.mqqqqqqqm.m..o',
            '........mqqqm.......',
            '.........mqm........'],
    'small': ['.....o...o.....',
              '.ooo.qo.oq.oo..',
              'oqqqo.q.q.oqqo.',
              'o.mqqoqoqoqqmqo',
              '.oo.mqqqqqqm..o',
              'oqqqo.mqqmooo..',
              'o.mqqqoqqoqqqqo',
              '....m.mqqm.m..o']}


def fern(T, x, foot, size='big', nod=0, flip=False, light=0.0):
    """The clump, its first column at x and its last row on `foot`; nod: rows the outer third of its sunny side dips."""
    rows = FERN[size]
    w = len(rows[0])
    ink = dict(q=7.4, o=5.4, m=3.4)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ink:
                T.dot(x + (w - 1 - i if flip else i), foot - len(rows) + 1 + j + (nod if i >= w * 0.72 else 0), 'me_meadow', ink[ch] + light)


# ---- the bridge

def stones(x, y, rows, seed):
    """Rough granite by courses: rows, hand-set course heights from the top down; in each course blocks of unlike length. Gives each pixel (block number, column in the block, row in the course)."""
    out = np.zeros((N, N, 3))
    r = y
    for k, h in enumerate(rows):
        c, i = x - int(5 * _hash(float(k), 2.0, seed)), 0
        while c < N:
            w = (4, 7, 5, 8, 3, 6, 5)[int(7 * _hash(float(k), float(i), seed))]
            for yy in range(max(0, r), min(N, r + h)):
                for xx in range(max(0, c), min(N, c + w)):
                    out[yy, xx] = (k * 40 + i, xx - c, yy - r)
            c, i = c + w, i + 1
        r += h
    return out


def bridge(T, P):
    """The bridge, seen square on: a level parapet of big squared stones over one true half circle with its ring of wedge stones; rough blocks of unlike size in rose and grey-lilac between."""
    top, cx, cy, r, ring = P['top'], P['cx'], P['cy'], P['r'], P['ring']
    s = stones(0, top + P['wall'], P['courses'], 4)
    tone = _hash(s[..., 0], 1.0, 3)
    kind = _hash(s[..., 0], 2.0, 8)
    on = (YY >= top) & (YY <= P['foot'])
    base = 4.2 + 2.0 * tone + 0.5 * (s[..., 2] == 0) - 1.3 * (s[..., 1] == 0) * (tone < 0.75) - 0.05 * (YY - top)
    T.put(on & (kind < 0.5), 'me_granite', whole(base + 0.5, 2))
    T.put(on & (kind >= 0.5), 'me_shingle', whole(base - 0.1, 2))
    # the road of fine crushed granite, seen a little from above, then the parapet: long squared stones under one unbroken pale edge, and a row of shade where the road's edge juts out
    T.put((YY < top) & (YY >= top - 2), 'me_canvas', whole(np.where(YY == top - 1, 4.0, 5.6) + 0.5 * (vn(XX, YY, 3.0, 6) > 0.6), 2))
    c, i = -3, 0
    for w in P['big']:
        for x in range(max(0, c), min(N, c + w)):
            for y in range(top, top + P['wall']):
                q = y - top
                step = 8.4 if q == 0 else (6.1, 6.9, 5.5, 6.5, 5.9)[i % 5] - 0.5 * (q == P['wall'] - 2) - 2.0 * (x == c)
                T.dot(x, y, 'me_granite' if i % 3 else 'me_shingle', step if q < P['wall'] - 1 else 2.6)
        c, i = c + w, i + 1
    # the ring of wedge stones, the same on both sides of its keystone
    dx, dy = XX - cx, cy - YY
    d = np.hypot(dx, dy)
    ang = np.degrees(np.arctan2(np.abs(dx), np.maximum(dy, 1e-6)))
    each = 180.0 / P['wedges']
    k = np.floor((ang + each / 2) / each)
    ringed = (d >= r) & (d < r + ring) & (YY <= cy)
    leg = YY > cy
    k = np.where(leg, 20 + np.floor((YY - cy) / 3), k)
    w = 6.2 + 1.7 * (k % 2 == 0) - 0.4 * (dx < -0.3 * r)
    side = (np.abs(dx) >= r) & (np.abs(dx) < r + ring) & leg & (YY <= P['foot'])
    T.put((ringed & ~leg) | side, 'me_granite', whole(w, 2))
    T.put((d >= r + ring) & (d < r + ring + 0.9) & ~leg, 'me_granite', 2.8)


def tidy(T, rounds=2):
    """Take out single pixels that no neighbour shares, so that the edges of leaf against stone, sky and fir stay whole."""
    stone = [T.names.index(n) for n in ('me_granite', 'me_shingle') if n in T.names]
    for _ in range(rounds):
        g = np.where(np.isin(T.name, stone), 98, T.name)
        alike = sum((np.roll(g, s, a) == g).astype(int) for s, a in ((1, 0), (-1, 0), (1, 1), (-1, 1)))
        for y, x in zip(*np.where((alike == 0) | (alike == 1) & (g == 98))):
            near = [q for q in ((y, x - 1), (y, x + 1), (y - 1, x), (y + 1, x)) if 0 <= min(q) and max(q) < N]
            if near:
                kinds = [g[q] for q in near]
                best = [q for q in near if g[q] != g[y, x] and kinds.count(g[q]) >= 2]
                if best:
                    T.name[y, x], T.step[y, x] = T.name[best[0]], T.step[best[0]]


def hang(T, leaves):
    """Lay leaves over the ends of the bridge: no tongue of stone thinner than three rows stands between them, and they throw a shade on the stone beside and below them."""
    for _ in range(2):
        on = leaves.step >= 0
        up, down = np.roll(on, 1, 0), np.roll(on, -1, 0) | np.roll(on, -2, 0)
        for y, x in zip(*np.where(~on & up & down & (YY > 1) & (YY < N - 2))):
            leaves.name[y, x], leaves.step[y, x] = leaves.name[y - 1, x], leaves.step[y - 1, x]
    over(T, leaves)
    on = leaves.step >= 0
    near = np.roll(on, 1, 0) | np.where(XX < 32, np.roll(on, 1, 1), np.roll(on, -1, 1))
    stone = np.isin(T.name, [T.names.index(n) for n in ('me_granite', 'me_shingle', 'me_canvas') if n in T.names])
    shade = near & ~on & stone & (YY > 24) & ((XX < 14) | (XX > 49))
    T.step[shade] = np.maximum(T.step[shade] - 1.4, 0)


def inside(T, P):
    """What shows through the arch: the curved stone of its left side catching light off the water, its right side in shade, and beyond it sunlit leaves."""
    cx, cy, r = P['cx'], P['cy'], P['r']
    d = np.hypot(XX - cx, np.minimum(YY - cy, 0))
    hole = (d < r) & (YY <= P['foot'])
    vx, vy, q = cx + 2.5, cy - 1.5, 0.70
    back = np.hypot(XX - (vx + (cx - vx) * q), np.minimum(YY - (vy + (cy - vy) * q), 0)) < r * q
    T.put(hole, 'me_granite', whole(np.where(XX < cx, 3.4 - 0.09 * (cy - YY), 1.4) + 0.8 * (_hash(np.floor((YY + XX * 0.3) / 2.5), np.floor(XX / 3), 5) - 0.5), 2))
    T.put(hole & back, 'me_leaf', whole(4.8 + 2.4 * (vn(XX * 1.3, YY, 2.4, 31) - 0.4) + 0.9 * (XX - cx > 1) - 0.16 * (YY - cy + r), 2))
    return hole


# ---- the stream

def water(T, P, p):
    """The stream, down hand-laid steps: dark clear pools with a few level gleams, and between them separate chutes, each a handful of 1 px threads that slide two rows a pose, with broken foam at the foot."""
    left, right = np.interp(YY, *zip(*[(y, a) for y, a, _ in P['bed']])), np.interp(YY, *zip(*[(y, b) for y, _, b in P['bed']]))
    on = (YY >= P['bed'][0][0]) & (XX >= left) & (XX <= right)
    T.put(on, 'me_carriage_brook', whole(2.5 + 1.2 * (vn(XX / 5.0, YY * 1.0, 1.0, 12) - 0.5), 2))
    for i, (x, y, long) in enumerate(P['gleams']):
        up = 0.8 * math.sin(2 * math.pi * (p / BEATS * 2 + i * 0.37))
        for c in range(x, x + long):
            T.dot(c, y, 'me_carriage_brook', 5.2 + up)
    for i, (x0, x1, y, deep) in enumerate(P['chutes']):
        for x in range(x0, x1 + 1):
            own = float(_hash(float(x), float(i), 21))
            long = deep if i == 0 else deep + (1 if own > 0.6 and x0 < x < x1 else 0) - (1 if x in (x0, x1) and deep > 2 else 0)
            for j in range(long):
                run = (j - 2 * p + int(own * 8)) % 8
                tone = 9.0 if j == 0 else (7.6, 8.2, 6.8, 7.2, 8.0, 7.8, 6.6)[(x - x0 + i) % 7] + (0.5 if run < 4 else -0.5) - 0.3 * j
                T.dot(x, y + j, 'me_carriage_brook', tone)
            if own > 0.35 and i:
                T.dot(x, y + long, 'me_carriage_brook', 6.6 + 1.0 * math.sin(2 * math.pi * (p / 8 + own)))


def rock(T, x, y, a, b, ramp='me_granite', light=0.0, moss=False, seed=0):
    """A boulder of flat faces, its middle at (x, y): pale top toward the sun, plain front, dark foot on the left."""
    u, v = (XX - x) / a, (YY - y) / b
    d = (np.abs(u) ** 2.6 + np.abs(v) ** 2.2) + 0.25 * (_hash(XX, YY, seed) - 0.5) * (np.abs(u) > 0.6)
    own = 0.45 * u - 0.9 * v
    T.put(d < 1, ramp, whole(light + np.select([own > 0.62, own > 0.1, own > -0.45], [7.6, 6.0, 4.4], 2.6), 2))
    if moss:
        T.put((d < 1) & (own > 0.45 + 0.5 * (vn(XX, YY, 2.0, seed) - 0.5)) & (u < 0.5), 'me_leaf', 5.6 + light)


# ---- cyclists, drawn by hand, riding to the right. Each is laid in four layers: the far leg, the bicycle, the near leg, then the rider from the hips up. m helmet, M its lit top, h hair, s skin, u skin in shade,
# c jersey, d its shade, t shorts, T the far leg's, k saddle, bar and shoes, b frame, w tyre. The art's is 14 x 14 px, the face's 12 x 12; their last row stands on the road, just above the parapet's edge.

BODY = {
    'art': {'ride': ['.......MMm....', '......mmmmm...', '......hsss....', '.....cccu.....', '...cccccc.....', '...ccccdsss...', '...cccd...sk..'],
            'wave': ['.......MMm..s.', '......mmmmm.s.', '......hsss.ss.', '.....cccu.cc..', '...cccccccc...', '...cccccs.....', '...ccc..ssssk.']},
    'face': {'ride': ['......MMm...', '.....mmmm...', '.....hss....', '....ccu.....', '..ccccc.....', '..cccdsss...', '..ccd...sk..'],
             'wave': ['......MMm.s.', '.....mmmm.s.', '.....hss.cs.', '....ccu.cc..', '..cccccc....', '..cccds.....', '..ccd..ssk..']}}
BIKE = {
    'art': ['....kbbbbbkk..', '.wwww.b..bwww.', 'w....wb.w.b..w', 'w....w..w.b..w', 'w....w..w....w', 'w....w..w....w', '.wwww....wwww.'],
    'face': ['...kbbbbkk..', '.www.b.bbww.', 'w...w..w.b.w', 'w...w..w...w', 'w...w..w...w', '.www....www.']}
# the near leg with its pedal down, forward, up and back
LEGS = {
    'art': [['....ttt.......', '.....ttt......', '......tt......', '.......s......', '......ss......', '......kk......', '..............'],
            ['....ttttt.....', '.......tt.....', '........s.....', '........s.....', '........kk....', '..............', '..............'],
            ['....ttttt.....', '.......tt.....', '.......s......', '.......kk.....', '..............', '..............', '..............'],
            ['....ttt.......', '.....ttt......', '......tt......', '.....ss.......', '....kk........', '..............', '..............']],
    'face': [['...tt.......', '....tt......', '.....ts.....', '......s.....', '.....kk.....', '............'],
             ['...tttt.....', '......tt....', '.......s....', '.......kk...', '............', '............'],
             ['...tttt.....', '......ts....', '......kk....', '............', '............', '............'],
             ['...ttt......', '.....tt.....', '.....s......', '....kk......', '............', '............']]}
LOOKS = [dict(m=('me_teal', 7.0), M=('me_teal', 8.8), h=('me_moose', 1.0), s=('me_skin', 7.6), u=('me_skin', 6.0), c=('me_red', 5.0), d=('me_red', 3.6), t=('me_berry', 1.4), b=('me_oilskin', 6.4)),
         dict(m=('me_white', 7.4), M=('me_white', 9.4), h=('me_moose', 0.4), s=('me_skin', 4.6), u=('me_skin', 3.6), c=('me_berry', 4.4), d=('me_berry', 3.0), t=('me_moose', 1.4), b=('me_white', 8.0)),
         dict(m=('me_oilskin', 7.4), M=('me_oilskin', 8.8), h=('me_moose', 3.0), s=('me_skin', 7.0), u=('me_skin', 5.4), c=('me_carriage_pink', 5.0), d=('me_carriage_pink', 3.4), t=('me_berry', 2.0), b=('me_teal', 6.0))]


def cyclist(T, x, foot, size, look, turn=0, pose='ride', light=0.0):
    """One cyclist, the bicycle's first column at x and its last row on `foot`; turn: 0 to 3, where the pedals are; pose: 'ride' or 'wave'."""
    ink = dict(LOOKS[look], k=('me_moose', 0.6), w=('me_berry', 0.8))
    far = {'t': (ink['t'][0], ink['t'][1] + 1.4), 's': (ink['u'][0], ink['u'][1] - 0.6), 'k': ('me_moose', 2.0)}
    T.sprite(LEGS[size][(turn + 2) % 4], x, foot, far)
    T.sprite(BIKE[size], x, foot, ink)
    T.sprite(LEGS[size][turn % 4], x, foot, ink)
    T.sprite(BODY[size][pose], x, foot - len(BIKE[size]), ink, light=light)


# the riders, all at 3 px a pose on a lap of 96 columns, which closes in one loop: (look, column at pose 0)
LAP, STEP = 96, 3
PARTY = [(0, 33), (1, 15), (2, -27)]


def riders(T, P, p):
    for look, start in PARTY:
        x = (start + STEP * p + 16) % LAP - 16
        if not P['lane'][0] - len(BIKE[P['size']][0]) + 5 <= x <= P['lane'][1] - 5:          # never a scrap of wheel beside the leaves
            continue
        S = Tones()
        cyclist(S, x, P['top'] - 1, P['size'], look, p + look, 'wave' if look == 2 and 16 <= x <= 37 else 'ride')
        over(T, S, YY < P['top'])


# ---- the picture

PLAN = {
    True: dict(size='art', lane=(5, 60), cover=5, ends=[(69, 12, 8, 6, 4.2), (66, 19, 7, 4.4, 3.4), (65, 25, 10, 5.4, 4.2), (66, 31, 7, 3.4, 3.8), (66, 37, 7.6, 4.6, 3.4), (67, 43, 5, 3.4, 4.0), (-1, 24.5, 10, 4.8, 4.2), (-1, 30, 7, 3, 3.8), (-2, 35, 7, 4.4, 3.4), (-2, 41, 6, 4, 3.8)], top=27, wall=6, big=(9, 7, 10, 8, 6, 9, 7, 10, 8), cx=31.5, cy=49.0, r=12.0, ring=4, wedges=13, foot=52, courses=(3, 2, 4, 3, 3, 2, 4, 3, 3),
               bed=[(46, 26, 39), (49, 22, 42), (53, 19, 45), (57, 16, 46), (63, 12, 49)],
               chutes=[(27, 30, 44, 2), (23, 28, 49, 3), (32, 39, 50, 3), (17, 23, 56, 3), (28, 34, 57, 3), (39, 44, 56, 3)],
               gleams=[(27, 47, 4), (35, 48, 4), (22, 54, 5), (33, 55, 5), (24, 61, 6), (36, 62, 6), (15, 62, 4)]),
    False: dict(size='face', lane=(5, 60), cover=5, ends=[(65, 31, 7, 5.5, 4.0), (64, 40, 7.4, 4.4, 3.4), (66, 47, 6, 4, 4.0), (-1, 39.5, 9.4, 4, 4.0), (-2, 46, 7, 4.2, 3.4)], top=41, wall=4, big=(8, 6, 9, 7, 6, 8, 6, 9, 8), cx=31.5, cy=56.0, r=8.5, ring=3, wedges=11, foot=57, courses=(2, 3, 2, 3, 3, 2, 3, 3),
                bed=[(53, 27, 37), (56, 24, 40), (59, 21, 43), (63, 16, 47)],
                chutes=[(28, 30, 52, 1), (24, 28, 56, 2), (33, 39, 57, 2), (20, 26, 61, 2), (34, 41, 61, 2)],
                gleams=[(28, 54, 4), (29, 59, 5), (26, 63, 5)]),
}


# the face's sky: (row, step of me_morning), safe behind the dark text pair from 2.4
SKY = [(0, 2.75), (14, 4.25), (24, 5.5), (30, 6.5)]


def woods(T, art):
    """What stands behind the road: dark firs, a glade full of sun between them, leaves at both sides; on the face two pale birches and the firs' tips stand under an open gap of sky."""
    if art:
        T.put(YY < N, 'me_leaf', whole(7.0 + 1.4 * (vn(XX, YY * 1.3, 4.0, 3) - 0.5) + 0.06 * (YY - 18), 2))
        T.put((YY < 9 + 3 * (vn(XX, 0 * XX, 5.0, 2) - 0.5)) & (np.abs(XX - 33) < 11), 'me_morning', whole(5.2 + 0.25 * YY, 4))
        firs(T, [(26, 8, 4), (39, 6, 4)], 22, 5.0, 'me_leaf')
        for x, y, a, b, s in ((29, 25, 6, 4, 6.2), (38, 24, 6, 5, 5.8), (33, 28, 6, 4, 7.0)):
            clump(T, x, y, a, b, step=s, seed=x)
        firs(T, [(21, 5, 4), (43, 3, 4), (16, 0, 5), (48, -2, 5)], 26, 5.0)
        firs(T, [(9, -8, 8), (56, -8, 8)], 30, 2.6)
        for x, y, a, b, s in ((13, 23, 7, 5, 4.2), (52, 23, 7, 5, 4.4), (54, 10, 8, 5, 4.0)):
            clump(T, x, y, a, b, step=s, seed=x + 1)
        for x, y, a, b, s in ((8, 6, 8, 4, 3.6), (18, 4, 9, 4.6, 4.2), (46, 4, 9, 4.4, 4.4), (6, 13, 4.6, 2.8, 4.4), (56, 12, 5, 2.8, 4.6)):
            clump(T, x, y, a, b, step=s, seed=x + 1)
    else:
        T.put(YY < N, 'me_morning', np.interp(YY, *zip(*SKY)))
        firs(T, [(16, 22, 4), (47, 23, 4)], 40, 3.2)
        for x, y, a, b, s in ((20, 32, 7, 5, 3.4), (43, 32, 7, 5, 3.6), (27, 32, 6, 5.6, 4.2), (36, 32.5, 6, 5.6, 3.8)):
            clump(T, x, y, a, b, step=s, seed=x)
        T.put(YY > 34.5 + 2.4 * (vn(XX, 0 * XX, 4.0, 7) - 0.5), 'me_leaf', whole(6.8 + 1.0 * (vn(XX, YY * 1.3, 4.0, 3) - 0.5), 2))
        T.put((XX < 11) & (YY > 9 + 0.8 * XX), 'me_spruce', 2.0)               # no sky between the firs' boughs
        firs(T, [(9, 7, 6), (54, 12, 5), (61, 1, 8)], 40, 2.8)
        birch(T, [(14, 18), (12, 39)], 2, seed=1)
        birch(T, [(50, 22), (51, 39)], 1, seed=4)
        for x, y, a, b, s in ((11, 17, 4.6, 4, 4.8), (55, 19, 6, 5, 4.8), (9, 34, 5, 4, 4.4), (56, 35, 5, 4, 4.4)):
            clump(T, x, y, a, b, step=s, seed=x)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    woods(T, art)
    back = Tones()
    bridge(back, P)
    hole = inside(back, P)
    back.put((YY > P['foot']) & ~hole, 'me_spruce', 1.6)
    over(T, back)
    water(T, P, p)
    nod = 1 if 6 <= p <= 11 or 14 <= p <= 17 else 0              # the fern by the water nods twice
    if art:
        for x, y, a, b, s in ((2, 61, 14, 7, 1.0), (62, 62, 14, 7, 1.0)):
            clump(T, x, y, a, b, 'me_spruce' if s < 2 else 'me_leaf', step=s, seed=x, deep=1.4, rough=0.4)
        for x, y, a, b, r, m in ((13, 53, 3, 2.2, 'me_granite', 0), (52, 53, 3.4, 2.4, 'me_shingle', 0), (18, 52, 4, 3, 'me_shingle', 1), (45, 52, 4, 3.4, 'me_granite', 0), (30, 51, 2.4, 2.2, 'me_granite', 0), (13, 59, 4, 3.4, 'me_granite', 1), (48, 60, 4.4, 4, 'me_shingle', 1), (26, 58, 2.4, 2.4, 'me_shingle', 0), (36.5, 58, 2.6, 2.6, 'me_granite', 0)):
            rock(T, x, y, a, b, r, moss=m, seed=int(x))
        fern(T, -3, 54, 'small', 0, light=-1.4)
        fern(T, 53, 53, 'small', 0, True, light=-1.2)
        fern(T, -5, 65, 'big', nod)
        fern(T, 50, 66, 'big', 0, True)
        firs(T, [(0, -6, 5)], 24, 2.2)
    else:
        for x, y, a, b, s in ((5, 61, 8, 5.4, 0.6), (57, 61, 8, 5.4, 0.6)):
            clump(T, x, y, a, b, 'me_spruce' if s < 2 else 'me_leaf', step=s, seed=x, deep=1.4, rough=0.4)
        for x, y, a, b, r, m in ((20, 57, 3.4, 2.4, 'me_shingle', 1), (43, 57, 3.2, 2.6, 'me_granite', 0), (30.5, 56.5, 2.2, 1.6, 'me_granite', 0), (16, 62, 3.6, 2.6, 'me_granite', 1), (47, 62, 4, 3, 'me_shingle', 1), (30, 61.5, 2.8, 1.8, 'me_shingle', 0)):
            rock(T, x, y, a, b, r, moss=m, seed=int(x))
        fern(T, -1, 63, 'small', nod)
        fern(T, 50, 63, 'small', 0, True)
        firs(T, [(1, 1, 5)], 38, 2.2)
    leaves = Tones()                        # rounded clumps that hang over both ends of the stone, of unlike size and reach
    for i, (x, y, a, b, s) in enumerate(P['ends']):
        clump(leaves, x, y, a, b, step=s, seed=i + 3, rough=0.3)
    hang(T, leaves)
    tidy(T)
    R = Tones()
    riders(R, P, p)
    cover = leaves.step >= 0                # riders come from behind the near fir and its leaves, and go out behind those on the right
    veil = np.logical_or.accumulate(cover & (XX > 32), axis=1) | np.logical_or.accumulate((cover & (XX < 32))[:, ::-1], axis=1)[:, ::-1]
    over(T, R, (XX >= P['cover']) & ~veil)
    uncross(T)
    return T


SUNNY = ('me_leaf', 'me_spruce', 'me_granite', 'me_shingle', 'me_meadow', 'me_carriage_brook')


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im, lift=sunlight(art, p), only=SUNNY)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'riders')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('me_morning', s)) for y, s in SKY[:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
