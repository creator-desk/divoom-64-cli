"""trinity-harbour: the village of Trinity across its calm round harbour on a June evening, for the Newfoundland and Labrador series.

The picture. A calm round harbour in low golden light, seen from a grassy bank. Across it a green peninsula carries seven small wooden houses, most of them saltboxes (a tall front and a long low back roof, so the
gable is lopsided), in red, yellow, white, blue and green, and one white church: a plain square tower with a slim plain pyramid on it and nothing at its tip. Blue wooded hills stand behind. The sky goes from cool blue
to apricot, with the sun out of sight on the left. The village hangs in the still water in long level pieces, gold and peach between them, blue-green near us. In front, buttercups at unlike heights, two of them pale, and grass leaning right.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A red kayak with one paddler glides to the left; its thin wake throws the reflections sideways and they mend behind it. It leaves on the left,
three windows light one after another, a breath of wind leans the bank from left to right, and a gull passes (over the hills' sky in the art version, low over the water on the face). The kayak comes in again on the right and the windows dim.

How the loop closes: the kayak moves 5 px every three frames, so a loop is one lap of 80 columns, 2 more than the panel and the boat together, so only one is ever in view; everything else returns to its place.

The face. Clock and date lie on plain evening sky (nl_evening up to row 24); the spire stands in the right side column. Nothing at x 10-54 above row 28 changes.

Helpers to copy: saltbox (a saltbox house on its corner, either way round), church, water (long reflections laid in level pieces), wake with slipped (a wake that breaks a painted reflection and lets it mend), KAYAK, CUPS with bank.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'trinity-harbour'
FRAMES, SPEED = 48, 200
META = {"title": "Trinity", "category": "nature",
        "description": "A white church spire and painted saltbox houses around the still harbour at Trinity, Newfoundland, on a golden June evening, a kayak gliding "
                       "through their reflections past a bank of buttercups. #newfoundland #trinity #pixelart"}
# the series' day and evening pair, dark on pale
TEXT = ('#4C0C1E', '#0A2460')

# The series' ramps (from iceberg_alley.py), shadow (0) to full light (10), and three of this design's own.
pk.register_ramps({
    'nl_evening': pk.make_ramp(['#6C94D4', '#9CACE0', '#CCB8DC', '#F4B4B4', '#FFC084', '#FFE49C']),
    'nl_rock': pk.make_ramp(['#141C40', '#30345C', '#585478', '#8C7C90', '#CCA89C', '#FFDCB4']),
    'nl_green': pk.make_ramp(['#0E3C50', '#1C6850', '#3C944C', '#80BC50', '#C8DC6C', '#F8F2A8']),
    'nl_spruce': pk.make_ramp(['#0A2440', '#103C4C', '#1C5C54', '#3C8458', '#88B468', '#E4DC94']),
    'nl_red': pk.make_ramp(['#3C1038', '#801C3C', '#C42C38', '#F0503C', '#FF9468', '#FFDCB0']),
    'nl_yellow': pk.make_ramp(['#7C3C2C', '#BC6C20', '#EC9C1C', '#FFC830', '#FFE474', '#FFF8C8']),
    'nl_paint_green': pk.make_ramp(['#0C3448', '#105C58', '#1C8C68', '#54B87C', '#A8DC9C', '#F4F8C8']),
    'nl_blue': pk.make_ramp(['#142058', '#20408C', '#2C6CC4', '#5CA0E0', '#A8D0F0', '#F4F4E4']),
    'nl_white': pk.make_ramp(['#4C74B0', '#80A4D0', '#B4CCE4', '#DCE6EE', '#FCF0E0', '#FFFCF0']),
    'nl_roof': pk.make_ramp(['#0E1434', '#202C54', '#3C4C78', '#6C7CA0', '#ACACBC', '#FFDCBC']),
    'nl_lamp': pk.make_ramp(['#341A50', '#843450', '#D46038', '#FFA438', '#FFD468', '#FFF6CC']),
    'nl_skin': pk.make_ramp(['#3C1C2C', '#6C3830', '#A45C40', '#D88C60', '#F8BC90', '#FFE4C8']),
    # wooded hills in evening haze: slate blue (0-2), blue (3-5), lilac blue (6-7), rose rim (8-10)
    'nl_trinity_hill': pk.make_ramp(['#1E3C64', '#30588C', '#4C78AC', '#7C98C8', '#B8ACD0', '#F4BCB4']),
    # the still harbour under that sky: blue-green (0-3), steel blue (4-5), lilac (6), rose (7-8), gold (9-10)
    'nl_trinity_water': pk.make_ramp(['#0C3450', '#17506E', '#3A7698', '#8C94C0', '#ECA8A4', '#FFD88C']),
    # white walls and the spire in low sun: violet-blue shade (0-3), lilac (4-5), peach (6-7), cream (8-10)
    'nl_trinity_white': pk.make_ramp(['#4A64A0', '#7488C0', '#A8A8D4', '#F0C8C0', '#FFE8C4', '#FFFAEA']),
})
FINE = ('nl_evening',)          # the ramp laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='nl_sky'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


# ---- the village

def saltbox(T, x, base, G, F, hb, hf, hr, peak, ramp, side=1, lit=7.2, shade=4.0, panes=()):
    """A saltbox house seen on its corner: a gable end of G columns whose ridge stands near the tall front and whose back roof runs long and low, and F columns of the tall front wall beside it.
    x: its left column; base: the row of its foot; hb, hf, hr: rows of wall at the low back, at the front and at the ridge; peak: the ridge's column, counted from the back.
    side 1: the front is on the right, in shade, the gable in the sun; side -1: the front is on the left, in the sun, the gable in half shade. panes: (column from x, rows above the foot, height)."""
    W = G + F
    tall = [int(round(hb + (hr - hb) * q / peak)) if q <= peak else int(round(hr + (hf - hr) * (q - peak) / max(1, G - 1 - peak))) for q in range(G)]
    end, wall = (lit, shade) if side > 0 else (lit - 2.0, lit + 0.6)

    def at(q, up, name, step):
        T.dot(x + (q if side > 0 else W - 1 - q), base - up, name, step)
    for r in range(hf, hr + 1):                                   # the front slope of the roof, behind the gable
        a = G - 1 - int(round((r - hf) * (G - 1 - peak) / max(1, hr - hf)))
        for q in range(a, a + F + (1 if r == hf else 0)):
            at(min(q, W - 1 + (side < 0)), r, 'nl_roof', 2.4 if side > 0 else 4.0)
    for q in range(G, W):
        for r in range(hf):
            at(q, r, ramp, wall - (0.9 if r == 0 else 0))
    for q in range(G):
        for r in range(tall[q]):
            at(q, r, ramp, end - (0.9 if r == 0 else 0))
        rise = max(tall[q] + 1, tall[q + 1] if q < G - 1 and q < peak else 0, tall[q - 1] if q > peak else 0)
        for r in range(tall[q], rise):                            # the edge of the roof
            at(q, r, 'nl_roof', (6.4 if side > 0 else 2.6) if q <= peak else (3.0 if side > 0 else 6.4))
    for q, up, h in panes:
        for j in range(h):
            T.dot(x + q, base - up - j, 'nl_roof', 1.4)


def church(T, C):
    """The white church: a long low nave under a dark roof and, at its sunny end, a plain square tower with a slim plain pyramid on it. Its two edges step in on different rows; there is nothing on it and nothing at its tip."""
    x, base, w, up, high, nave, hall, pitch = (C[k] for k in ('x', 'base', 'w', 'tower', 'spire', 'nave', 'hall', 'pitch'))
    s = C['side']                                                  # which way the nave runs from the tower
    for q in range(nave):
        a = x + w + q if s > 0 else x - 1 - q
        for r in range(hall):
            T.dot(a, base - r, 'nl_trinity_white', (4.6 if s > 0 else 7.4) - (0.8 if r == 0 else 0))
        for r in range(pitch):
            if q < nave - (r * 2) // 3:
                T.dot(a, base - hall - r, 'nl_roof', (2.4 if s > 0 else 3.4) + (1.6 if r == pitch - 1 else 0))
    for q, r in C['panes']:
        for j in range(2):
            T.dot(x + w + q if s > 0 else x - 1 - q, base - r - j, 'nl_roof', 2.0)
    sun = (w + 1) // 2
    for r in range(up):
        for q in range(w):
            T.dot(x + q, base - r, 'nl_trinity_white', (9.2 if q < sun else 2.8) - (0.8 if r == 0 else 0))
    top = base - up
    mid = (w - 1) / 2
    for r in range(high):
        u = (r + 0.6) / high
        a, b = int(round(x + (mid - 0.2) * u)), int(round(x + w - 1 - (mid + 0.2) * u + 0.2))
        for q in range(min(a, x + int(mid)), max(b, x + int(mid)) + 1):
            T.dot(q, top - r, 'nl_trinity_white', 9.6 if q - x < sun - 0.5 * u else 3.0)
    for q in range(w):                                             # the shadow line under the pyramid
        T.dot(x + q, top + 1, 'nl_trinity_white', 7.0 if q < sun else 1.6)
    for j in range(C['slit']):
        T.dot(x + 1, base - up + 3 + j, 'nl_roof', 2.4)


def spruce(T, x, foot, tall, light=0.0):
    """A small dark fir: ragged, its sunny side a step lighter, its two sides out of step."""
    for r in range(tall):
        half = (tall - r - 1) * 0.48
        a, b = int(round(half + (0.4 if r % 2 else 0))), int(round(half + (0 if r % 2 else 0.4)))
        for q in range(-min(a, 2), min(b, 2) + 1):
            T.dot(x + q, foot - r, 'nl_spruce', (4.6 if q < 0 else 2.6 if q == 0 else 1.4) + light)


def land(T, P):
    """The wooded hills in evening haze, then the green peninsula with a pale strip of beach and a dark waterline."""
    for i, (crest, step, rim) in enumerate(P['hills']):
        rough = np.round(1.1 * (vn(XX, 0 * XX, 4.5, 11 + i) - 0.5))
        top = np.round(curve(crest, XX)) + rough
        on = (YY >= top) & (YY <= P['far'])
        wood = 0.8 * (vn(XX + 0.6 * YY, YY * 1.5, 4.5, 21 + i) > 0.56)                     # broad folds of the forest
        T.put(on, 'nl_trinity_hill', whole(step - wood + rim * (YY == top) + 0.06 * (YY - top), 2))
    crest, shore = np.round(curve(P['crest'], XX)), np.round(curve(P['shore'], XX))
    on = (XX >= P['crest'][0][0]) & (YY >= crest) & (YY <= shore)
    u = (YY - crest) / np.maximum(1, shore - crest)
    s = 6.8 - 2.6 * u + 1.0 * (vn(XX - 2.0 * YY, YY * 2.4, 7.0, 5) > 0.55) - 0.03 * XX
    T.put(on, 'nl_green', whole(np.where(YY == crest, 8.0 - 0.02 * XX, s), 1))
    T.put(on & (YY == shore), 'nl_rock', whole(5.0 + 2.0 * (vn(XX, 0 * XX, 3.0, 3) > 0.5), 1))


# ---- the harbour

def water(P):
    """The still harbour as one painting: the evening sky turned over in level bands, gold far off and blue-green near us, with the village's long reflections in it as level pieces in each house's own colour."""
    T = Tones()
    s = np.full((N, N), float(P['bands'][0][1]))
    for row, step in P['bands'][1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, 2) > 0.55), step, s)
    T.put(YY > P['far'], 'nl_trinity_water', s)
    shore = np.round(curve(P['shore'], XX))
    in_ = XX >= P['crest'][0][0] + 1
    T.put(in_ & (YY == shore + 1), 'nl_trinity_water', whole(2.0 + 2.0 * (vn(XX, 0 * XX, 3.2, 8) > 0.55), 1))
    T.put(in_ & (YY == shore + 2) & (vn(XX, 0 * XX, 4.0, 9) > 0.5), 'nl_trinity_water', 4.5)
    for n, (a, b, deep, ramp, step) in enumerate(P['gleams']):
        mid, half = (a + b) / 2, (b - a) / 2
        top = int(round(float(curve(P['shore'], mid)))) + 2
        for d in range(deep):
            u = d / deep
            if d and _hash(float(d), float(n), 5) < 0.16 + 0.34 * u:                        # plain water between the pieces
                continue
            w = half * (1 - 0.42 * u) * (0.62 + 0.46 * _hash(float(d), float(n), 1))
            off = round((0.8 + 1.0 * u) * math.sin(d * 2.1 + n * 1.7))
            for x in range(int(round(mid - w)) + off, int(round(mid + w)) + off + 1):
                T.dot(x, top + d, ramp, step - 1.2 * u - (0.8 if x > mid + w * 0.3 else 0))
    for y, marks, step in P['glints']:
        for x, long in marks:
            for q in range(x, x + long):
                T.dot(q, y, 'nl_trinity_water', step)
    return T


def wake(P, p):
    """What the kayak does to the water at pose p: (how far each pixel's reflection is thrown sideways, the lift of the two thin arms of its wake)."""
    x0, y0 = kayak_at(P, p)
    gone = (XX - (x0 + LONG - 2)) % LAP                             # how far behind the stern
    t = gone / 2.5
    arm = 0.6 + 0.20 * gone
    side = YY - y0
    inside = (gone < 46) & (np.abs(side) <= arm + 0.5) & (gone > 0)
    throw = np.where(inside, np.round(3.0 * np.exp(-t / 6.5) * np.sin(YY * 2.6 + 0.4)), 0)
    edge = np.abs(np.abs(side) - arm) < 0.5
    up = np.where((gone < 30) & edge, 4.2 * (1 - gone / 30), 0)
    return throw.astype(int), up


def slipped(W, p, throw, up):
    """The harbour at pose p: pairs of rows swaying by a pixel, and the wake's throw on top."""
    T = Tones()
    T.names = list(W.names)
    pair = np.floor(YY / 2)
    sway = np.round(0.9 * np.sin(2 * math.pi * p / BEATS + pair * 1.7) * np.clip((YY - 40) / 8, 0, 1)).astype(int)
    xi = np.clip(XX.astype(int) + sway + throw, 0, N - 1)
    yi = YY.astype(int)
    T.step, T.name = W.step[yi, xi].copy(), W.name[yi, xi].copy()
    i = T.index('nl_trinity_water')
    on = (up > 0.4) & (T.step >= 0)
    T.name[on] = np.where(up[on] > 1.0, i, T.name[on])
    T.step = np.where(on, np.clip(T.step + np.where(T.step > 6, -0.7 * up, up), 0, 9), T.step)      # pale on dark water, lilac on the gold
    return T


# ---- the kayak, drawn by hand, heading left: r hull, d its shade, t its lit tips, k the open cockpit, v vest, w its shade, h hair, s skin, a arm, p shaft, b blade
KAYAK = ['.......hh.....',
         '......ssh.....',
         '......vvw.....',
         '.....avvw.....',
         't....avvwkk..t',
         '.rrrrrrrrrrrr.',
         '..dddddddddd..']
PADDLE = {0: [(4, 3, 'p'), (3, 4, 'p'), (2, 5, 'b'), (1, 6, 'b'), (10, 1, 'p'), (11, 0, 'b')],
          1: [(9, 3, 'p'), (10, 4, 'p'), (11, 5, 'b'), (12, 6, 'b'), (4, 2, 'p'), (3, 1, 'b')]}
KAYAK_INKS = dict(r=('nl_red', 5.4), d=('nl_red', 2.2), t=('nl_red', 7.4), v=('nl_yellow', 6.6), w=('nl_yellow', 3.6), h=('nl_roof', 0.6), s=('nl_skin', 5.6), a=('nl_yellow', 3.4), k=('nl_red', 0.8),
                  p=('nl_roof', 4.6), b=('nl_white', 8.6))
LONG, LAP = 14, 80                                                  # the kayak's length and the columns of one lap


def kayak_at(P, p):
    """The kayak's left column and waterline row: five columns every three frames, one lap a loop."""
    return P['kayak'][0] - (p // 2 * 5 + p % 2 * 3), P['kayak'][1]


def kayak(T, P, p):
    x0, y = kayak_at(P, p)
    stroke = p // 4 % 2
    for x in (x0, x0 + LAP):
        for q in range(2, 12):
            T.dot(x + q, y + 1, 'nl_trinity_water', 0.6)
        for q, r, name, step in ((4, 2, 'nl_red', 3.0), (5, 2, 'nl_red', 3.0), (6, 2, 'nl_yellow', 3.0), (7, 2, 'nl_yellow', 3.0), (9, 2, 'nl_red', 3.0), (6, 3, 'nl_yellow', 2.6), (7, 3, 'nl_yellow', 2.6), (8, 3, 'nl_red', 2.2)):
            T.dot(x + q, y + r, name, step)
        T.sprite(KAYAK, x, y, KAYAK_INKS)
        for q, r, ch in PADDLE[stroke]:
            T.dot(x + q, y - 6 + r, *KAYAK_INKS[ch])


# ---- the bank of buttercups

# the flower from the side and a little above: a light cup, a deep heart. j .. s: steps 0 to 9 of the yellow
CUPS = {'big': ['.rs.r..', 'rssrsr.', 'qsnnrr.', '.qrrrqp', '..qqp..'],
        'mid': ['.sr.', 'ssrr', 'qnrq', '.qp.'],
        'side': ['s.rs.', 'rsrrq', '.qqp.'],
        'small': ['sr', 'qp'],
        'bud': ['s', 'q']}


def lean(x, p):
    """How far the breath of wind bends the bank at column x and pose p: 0 at rest, 1 at its height; it comes from the left, once a loop."""
    return float(np.exp(-((p - 15 - x / 9.0) / 4.0) ** 2))


def bank(T, P, p):
    """The near bank: a dark grassy edge, blades all leaning to the right, and buttercups at unlike heights."""
    top = np.round(curve(P['bank'], XX))
    on = YY >= top
    d = YY - top
    s = 4.6 - 0.28 * d + 1.4 * (vn(XX - 0.8 * YY, YY * 0.55, 2.6, 31) > 0.58) - 1.2 * (vn(XX - 0.7 * YY, YY * 0.5, 2.4, 47) > 0.62)
    T.put(on, 'nl_green', whole(np.clip(s + 1.6 * (d == 0), 0.4, 8), 1))
    for x, up, bend, step in P['blades']:
        foot = int(round(float(curve(P['bank'], x)))) + 1
        reach = bend + 1.6 * lean(x, p)
        for r in range(up + 1):
            T.dot(x + reach * (r / up) ** 1.7, foot - r, 'nl_green', step - 1.6 * (1 - r / up))
    for x, foot, up, bend, kind, pale in P['cups']:
        reach = bend + 1.5 * lean(x, p) * min(1.0, up / 7)
        rows = CUPS[kind]
        for r in range(up + 1):
            T.dot(x + reach * (r / up) ** 1.5, foot - r, 'nl_green', 2.4 + 1.6 * r / up)
        hx = int(round(x + reach)) - len(rows[0]) // 2
        T.sprite(rows, hx, foot - up, inks('nl_yellow', light=0.8 if pale else -1.0))


# ---- windows

GLOW = (1.5, 3.0, 5.0, 6.5, 7.6)                                    # plum, rust, orange, amber: a lamp coming on, a step a pose


def lamps(T, P, p):
    """The windows: one lit all evening; the others light one after another, and each dims again before the loop ends. Each lays two short warm dashes on the water."""
    for x, y, h, on, off, gx, gy in P['lamps']:
        k = len(GLOW) if on is None else min(p - on + 1, off - p)
        if k <= 0:
            continue
        step = GLOW[min(k, len(GLOW)) - 1]
        for j in range(h):
            T.dot(x, y + j, 'nl_lamp', step)
        if step > 5:
            for q, r in ((0, 0), (1, 0), (-1, 2), (0, 2)):
                T.dot(gx + q, gy + r, 'nl_lamp', step - 0.8)


# ---- a gull passing
GULL = {'up': ['k.......', '.g....gk', '..gwwg..', '....ww..'],
        'mid': ['kgg..ggk', '..gwwg..', '....ww..'],
        'down': ['...ww...', '..gwwgg.', '.g..ww.g', 'k.......']}
GULL_INKS = dict(w=('nl_white', 9.0), g=('nl_white', 4.6), k=('nl_roof', 2.4))


def gull(T, P, p):
    """One gull crosses on a shallow hand-laid line."""
    start, n, path = P['gull']
    i = p - start
    if 0 <= i < n:
        x = path[0][0] + (path[-1][0] - path[0][0]) * i / (n - 1)
        y = float(curve(sorted(path), x))
        T.sprite(GULL[('mid', 'up', 'mid', 'down')[i // 2 % 4]], int(round(x)), int(round(y)), GULL_INKS, flip=path[-1][0] < path[0][0])


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.5), (8, 2.0), (14, 3.75), (19, 5.5), (24, 7.25), (30, 9.0)], glow=(0, 27, 24, 2.2, 0.6),
        hills=[([(0, 25), (10, 22), (20, 19.4), (30, 21), (42, 18.4), (50, 16), (57, 15), (64, 17.6)], 5.6, 1.4), ([(0, 27), (12, 25.4), (24, 26), (36, 22), (46, 21), (64, 22)], 3.4, 1.0)],
        far=30, crest=[(5, 33), (10, 30), (20, 27), (34, 25.6), (48, 25), (64, 26)], shore=[(5, 33), (14, 34), (30, 35), (48, 36), (64, 37)],
        bands=[(31, 9.0), (35, 8.5), (39, 8.0), (42, 7.0), (45, 5.5), (48, 4.0), (52, 3.0), (56, 2.0)],
        church=dict(x=42, base=29, w=6, tower=9, spire=16, nave=12, hall=4, pitch=3, side=1, panes=[(3, 1), (8, 1)], slit=2),
        back=[dict(x=17, base=28, G=5, F=2, hb=2, hf=4, hr=5, peak=3, ramp='nl_yellow', panes=[(3, 1, 1)]),
              dict(x=28, base=27, G=5, F=3, hb=2, hf=4, hr=5, peak=3, ramp='nl_trinity_white', side=-1, panes=[(1, 1, 2)])],
        front=[dict(x=9, base=33, G=6, F=3, hb=2, hf=5, hr=7, peak=4, ramp='nl_red', panes=[(3, 3, 1), (7, 2, 2)]),
               dict(x=21, base=34, G=7, F=3, hb=2, hf=5, hr=7, peak=5, ramp='nl_trinity_white', side=-1, panes=[(1, 3, 1), (4, 2, 2)]),
               dict(x=33, base=34, G=6, F=3, hb=2, hf=5, hr=7, peak=4, ramp='nl_blue', panes=[(4, 2, 2), (7, 3, 1)]),
               dict(x=46, base=35, G=7, F=3, hb=2, hf=5, hr=7, peak=5, ramp='nl_yellow', side=-1, panes=[(1, 1, 2), (5, 2, 2)]),
               dict(x=58, base=36, G=6, F=3, hb=2, hf=5, hr=7, peak=4, ramp='nl_paint_green', panes=[(4, 2, 2)])],
        trees=[(15, 31, 4), (39, 30, 5), (56, 33, 5), (63, 27, 5), (26, 28, 4)],
        gleams=[(9, 17, 9, 'nl_red', 4.8), (21, 30, 12, 'nl_trinity_white', 7.4), (33, 41, 9, 'nl_blue', 5.0), (42, 46, 18, 'nl_trinity_white', 8.4), (47, 55, 9, 'nl_yellow', 5.2), (58, 64, 8, 'nl_paint_green', 5.0)],
        glints=[(32, [(0, 4), (6, 3)], 10), (34, [(1, 5)], 10), (36, [(0, 3), (5, 3)], 9.8), (39, [(2, 4), (18, 3)], 9.4), (41, [(0, 3)], 9.0), (44, [(3, 4)], 8.4), (52, [(30, 5), (50, 4)], 4.5), (55, [(40, 6), (24, 3)], 4.0)],
        kayak=(17, 46),
        bank=[(0, 51), (8, 53.4), (18, 57), (30, 59.4), (44, 60), (64, 57)],
        blades=[(1, 6, 3, 6.5), (6, 6, 3, 5.5), (12, 4, 2, 7), (17, 6, 3, 5.5), (24, 4, 2, 6.5), (29, 6, 3, 5), (37, 4, 2, 6.5), (43, 6, 3, 5.5), (50, 5, 2, 6.5), (56, 7, 3, 5.5), (61, 5, 2, 6.5)],
        cups=[(4, 62, 9, 1, 'big', 0), (10, 62, 5, 1, 'mid', 0), (15, 64, 4, 1, 'big', 1), (21, 63, 6, 2, 'mid', 0), (27, 63, 2, 1, 'side', 0), (34, 63, 4, 1, 'side', 1), (40, 64, 2, 1, 'mid', 0), (47, 63, 5, 1, 'mid', 0),
              (53, 64, 3, 1, 'side', 0), (59, 63, 9, 1, 'big', 0)],
        gull=(10, 15, [(-7, 13), (6, 10), (20, 5), (34, -1)]),
        lamps=[(16, 30, 2, None, 0, 15, 38), (37, 31, 2, 3, 29, 37, 39), (25, 31, 2, 7, 27, 25, 40), (62, 33, 2, 11, 21, 60, 41)]),
}
PLAN[False] = dict(
    sky=[(0, 0.25), (12, 1.5), (22, 3.0), (27, 4.75), (31, 6.75), (36, 8.75)], glow=(0, 34, 24, 2.2, 0.45),
    hills=[([(0, 31), (10, 29.4), (20, 28.6), (30, 30), (42, 29.6), (51, 28.4), (58, 27.4), (64, 28.6)], 5.6, 1.4), ([(0, 33.4), (12, 32.4), (24, 33), (36, 31.4), (46, 31), (64, 31.4)], 3.4, 1.0)],
    far=36, crest=[(4, 39), (9, 36.4), (19, 34.6), (34, 33.6), (48, 33), (64, 34)], shore=[(4, 39), (13, 39.6), (30, 40.4), (48, 41.4), (64, 42.4)],
    bands=[(37, 9.0), (41, 8.5), (44, 8.0), (46, 7.0), (49, 5.5), (52, 4.0), (55, 3.0), (58, 2.0)],
    church=dict(x=53, base=36, w=5, tower=9, spire=17, nave=7, hall=3, pitch=3, side=1, panes=[(3, 1)], slit=2),
    back=[dict(x=16, base=35, G=4, F=2, hb=2, hf=3, hr=4, peak=2, ramp='nl_yellow', panes=[(2, 1, 1)]),
          dict(x=28, base=35, G=5, F=2, hb=1, hf=3, hr=4, peak=3, ramp='nl_trinity_white', side=-1, panes=[(1, 1, 1)])],
    front=[dict(x=8, base=39, G=5, F=3, hb=2, hf=4, hr=6, peak=3, ramp='nl_red', panes=[(2, 2, 1), (6, 1, 2)]),
           dict(x=20, base=39, G=6, F=2, hb=2, hf=4, hr=6, peak=4, ramp='nl_trinity_white', side=-1, panes=[(1, 1, 2), (4, 2, 1)]),
           dict(x=32, base=40, G=5, F=3, hb=2, hf=4, hr=6, peak=3, ramp='nl_blue', panes=[(3, 1, 2), (6, 2, 1)]),
           dict(x=44, base=40, G=6, F=2, hb=2, hf=4, hr=6, peak=4, ramp='nl_yellow', side=-1, panes=[(1, 1, 2), (4, 3, 1)]),
           dict(x=57, base=41, G=6, F=3, hb=2, hf=4, hr=6, peak=4, ramp='nl_paint_green', panes=[(3, 1, 2)])],
    trees=[(15, 38, 4), (41, 38, 5), (25, 35, 3), (54, 40, 4)],
    gleams=[(8, 15, 7, 'nl_red', 4.8), (20, 27, 9, 'nl_trinity_white', 7.4), (32, 39, 7, 'nl_blue', 5.0), (53, 56, 14, 'nl_trinity_white', 8.4), (44, 51, 8, 'nl_yellow', 5.2), (58, 64, 6, 'nl_paint_green', 5.0)],
    glints=[(38, [(0, 3)], 10), (40, [(1, 5)], 10), (42, [(0, 3), (5, 3)], 9.8), (44, [(2, 4), (17, 3)], 9.4), (46, [(0, 3)], 9.0), (49, [(3, 4)], 8.2), (54, [(30, 5), (46, 4)], 4.5), (57, [(40, 5), (24, 3)], 4.0)],
    kayak=(17, 50),
    bank=[(0, 54), (8, 56), (18, 59), (30, 61), (44, 61), (64, 59)],
    blades=[(1, 6, 3, 6.5), (6, 5, 3, 5.5), (12, 4, 2, 7), (17, 5, 3, 5.5), (24, 3, 2, 6.5), (29, 5, 3, 5), (37, 3, 2, 6.5), (43, 5, 3, 5.5), (50, 4, 2, 6.5), (56, 6, 3, 5.5), (61, 4, 2, 6.5)],
    cups=[(4, 63, 7, 1, 'big', 0), (11, 64, 5, 1, 'mid', 0), (16, 65, 3, 1, 'big', 1), (22, 64, 4, 2, 'mid', 0), (28, 64, 1, 1, 'side', 0), (35, 64, 3, 1, 'side', 1), (41, 65, 2, 1, 'mid', 0), (48, 64, 4, 1, 'mid', 0), (59, 64, 8, 1, 'big', 0)],
    gull=(3, 19, [(65, 53), (44, 55), (20, 55), (-7, 52)]),
    lamps=[(14, 37, 2, None, 0, 13, 43), (38, 38, 1, 3, 29, 37, 44), (24, 37, 1, 7, 27, 24, 45), (60, 39, 2, 11, 21, 60, 45)])
_STILL = {}


def still(art):
    """What never moves: (sky, hills and village; the harbour)."""
    if art not in _STILL:
        P, A = PLAN[art], Tones()
        sky(A, P['sky'], P['glow'], 'nl_evening')
        A.step[YY > P['far']] = -1
        land(A, P)
        for h in P['back']:
            saltbox(A, **h)
        church(A, P['church'])
        for x, foot, tall in P['trees']:
            spruce(A, x, foot, tall)
        for h in P['front']:
            saltbox(A, **h)
        _STILL[art] = A, water(P)
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, W = still(art)
    T = Tones()
    over(T, slipped(W, p, *wake(P, p)))
    over(T, A)
    gull(T, P, p)
    over(T, A, ~np.isin(A.name, [A.index('nl_evening'), A.index('nl_trinity_hill')]))      # roofs and tower hide it
    lamps(T, P, p)
    kayak(T, P, p)
    bank(T, P, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harbour')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('nl_evening', s)) for y, s in PLAN[False]['sky'][:3]]}
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nl_evening', i / 10))) for t in TEXT for i in range(2, 101)) >= 4.6
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
