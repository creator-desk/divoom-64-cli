"""falls-of-the-big-sioux: the Big Sioux River steps down pink quartzite in Sioux Falls at dusk, for the South Dakota series on a 64x64 LED panel.

The picture. The river spreads across the whole panel and comes down in broken drops at unlike heights, white water threading between tilted, fractured blocks of rosy stone, with a dark pool at the bottom. Above it
runs a park path with three round lamps. On the left bank stand the roofless stone walls of an old mill, the dusk sky showing through the upper openings. An adult with a child on the shoulders and a friend look at
the falls; a night heron stands in the pool.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The water slides down every drop in its own time. The lamps ease down a little and come back to full, and their light goes with them on
the stones, the grass and the pool. Someone walks off to the right, later comes out from behind the mill, stops by the first lamp and walks on. The heron stretches its neck and settles again.

The face. The falls are pressed to seven tenths of their height and stand below the date, with the mill in the left side column. Nothing at x 10-54 above row 28 changes.

How it is drawn. DROPS are the river's drops and SLABS the rock, both laid by hand in one plan that serves both versions (`row_`). Dark level water shows between one drop and the next, which is what makes them steps.
A slab is a paler top that leans back, a front of flat leaning faces and a dark end wall; the three big ones have their faces laid by hand. Level ledges with square blocks would be masonry.
The ramps sd_night to sd_white come from the series' opener, badlands_sunrise.py; sd_falls_* are this picture's own."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'falls-of-the-big-sioux'
FRAMES, SPEED = 48, 200
META = {"title": "Sioux Falls", "category": "nature",
        "description": "The Big Sioux River steps down broken pink quartzite in a park in Sioux Falls at dusk, lamps lit on the path above, beside the roofless stone walls of an old mill. "
                       "#southdakota #siouxfalls #pixelart"}
# the series' dusk and night pair, light on dark: a clock in the cream of lit rock and a date in badlands pink
TEXT_DARK = ('#FFF2DC', '#FFB4A4')

pk.register_ramps({
    # dusk and night sky: ink (0-2), night blue (3-4), blue violet (5-6), violet rose (7-8), ember peach (9-10)
    'sd_night': pk.make_ramp(['#0A1034', '#161E5C', '#2C3488', '#5A50AC', '#A474BC', '#F2A4A4']),
    # June grass: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), evening gold green (8-10)
    'sd_grass': pk.make_ramp(['#1C2C64', '#1A5C6C', '#2E905C', '#70BA50', '#BCDC62', '#FAF4A0']),
    # pine and spruce: ink violet (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'sd_pine': pk.make_ramp(['#141C50', '#16405E', '#206660', '#468E58', '#98BE64', '#F2E494']),
    # steel, rails, roofs, tyres: ink (0-2), blue slate (3-4), steel blue (5-6), pale steel (7-8), sunlit (9-10)
    'sd_steel': pk.make_ramp(['#10163E', '#26326C', '#4A5A9C', '#7C90C6', '#B8C4E4', '#FFE8CC']),
    # lamps, lit windows, coals: plum (0-1), red rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'sd_lamp': pk.make_ramp(['#401A56', '#94305A', '#E4603C', '#FFA63A', '#FFD870', '#FFF8D4']),
    # ground, boards and walls near a lamp by night: night blue (0-2), plum (3-4), rose brown (5-6), amber (7-8), cream (9-10)
    'sd_lamplit': pk.make_ramp(['#141850', '#3C2C6C', '#7C4272', '#C46C5C', '#F8AC5C', '#FFEAAC']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'sd_skin': pk.make_ramp(['#3A1830', '#6E3436', '#A85C3E', '#DC9064', '#FCC09A', '#FFE8D4']),
    # plain warm cloth: wine (0-1), brick (2-4), orange (5-6), apricot (7-8), cream (9-10)
    'sd_warm': pk.make_ramp(['#44163E', '#8C3040', '#D25C3C', '#F69A50', '#FFD290', '#FFF6DE']),
    # plain cool cloth and denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'sd_cool': pk.make_ramp(['#12183E', '#1E3870', '#3666A4', '#669CCE', '#AED2EA', '#FCF6E8']),
    # cream paint and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), cream (7-8), white (9-10)
    'sd_white': pk.make_ramp(['#5468B4', '#8698D4', '#BAC4EC', '#E6E0F2', '#FFF0DE', '#FFFEF4']),
    # the river at dusk: night blue (0-2), blue violet (3-4), lilac blue (5-6), pale lilac (7-8), rosy white (9-10)
    'sd_falls_river': pk.make_ramp(['#10184C', '#243080', '#4C58B0', '#948ED4', '#D8C4EA', '#FFF4F0']),
    # wet pink quartzite at dusk: deep violet (0-1), plum (2-3), rose (4-5), pink (6-7), lamplit peach (8) to amber cream (9-10)
    'sd_falls_stone': pk.make_ramp(['#2A1A58', '#5C2C70', '#A0487A', '#DC7A8A', '#FFB08E', '#FFE4B0']),
    # lamps in the dark water: night blue (0-1), plum (2-3), rose (4-5), amber (6-7), cream (8-10)
    'sd_falls_gleam': pk.make_ramp(['#1A2468', '#4A3078', '#A04870', '#EC8456', '#FFC468', '#FFF0B8']),
})
FINE = ('sd_night',)                   # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='sd_dawn'):
    """The sky: stops of (row, step of the ramp); glow: (column, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


# ---- the plan: everything in the art version's panel columns and rows; the face squeezes the rows of the falls (`row_`) and has its own bank

PLAN = {
    True: dict(sky=[(0, 3.0), (7, 5.0), (12, 6.75), (17, 8.5), (22, 10)], top=24, squeeze=1.0, pool=54, path=22, mill=(0, 25),
               lamps=[(27, 23, 10, 3), (45, 22, 8, 2), (59, 21, 7, 2)], pair=(34, 23), heron=(47, 57)),
}
PLAN[False] = dict(PLAN[True], sky=[(0, 3.5), (12, 4.25), (25, 5.0), (27, 6.0), (30, 8.0), (35, 10)], top=38, squeeze=0.7, pool=59, path=36, mill=(-4, 39),
                   lamps=[(22, 38, 7, 3), (46, 36, 6, 2), (59, 35, 9, 2)], pair=(29, 37), heron=(47, 61))

# the river's drops, upper ones first, all hand-laid at unlike heights: (first column, last column, lip at the first, lip at the last, rows it falls)
DROPS = [(22, 46, 30, 29, 2), (46, 64, 28, 29.5, 3), (12, 38, 35, 33, 3), (38, 64, 33, 34.5, 4), (4, 30, 41, 39, 3), (27, 50, 39, 40.5, 7), (54, 64, 42, 41, 4),
         (0, 12, 46, 47.5, 4), (26, 50, 50, 48.5, 2.5), (0, 12, 53, 54, 4), (26, 50, 53, 54, 4), (46, 64, 54, 52, 5)]
# the rock, back slabs first: (upper front edge, lower front edge, how far its top goes back (columns, rows), cracks as (column above, column below) or, on the big ones, faces as (corners, tone), and the plain tone)
SLABS = [
    ([(27, 29.5), (34, 28.5)], [(27, 32), (34, 32)], (1.5, -1), [], 3.4),
    ([(47, 28), (51, 29.5)], [(46, 32), (51, 32)], (-1.5, -1), [], 3.2),
    ([(59, 30), (65, 28.5)], [(58, 34), (65, 34)], (1.5, -1.5), [(62, 61)], 3.4),
    ([(13, 34.5), (20, 32), (20, 33), (28, 35.5)], [(11, 38.5), (28, 38)], (-2, -1.6), [(17, 15), (23, 24)], 3.6),
    ([(37, 35.5), (44, 34)], [(36, 38.5), (44, 38)], (2, -1.5), [(41, 40)], 3.2),
    ([(-1, 38.5), (9, 41.5)], [(-1, 46), (8, 45.5)], (-2, -2), [(4, 3)], 3.4),
    ([(49, 40.5), (55, 38), (55, 36.5), (65, 34)], [(47, 47), (65, 48)], (2, -2), [([(48, 40), (55, 37), (53, 43), (46, 48)], 4.4), ([(55, 35.5), (66, 33), (66, 40), (59, 42.5), (54, 40)], 4), ([(59, 42.5), (66, 40), (66, 49), (56, 49)], 2)], 3),
    ([(8, 49), (14, 46.5), (14, 45), (22, 42.5), (22, 45.5), (29, 47.5)], [(8, 57.5), (30, 57)], (2, -2.2), [([(7, 48), (14, 45), (12.5, 52), (7, 59)], 4.4), ([(12.5, 52), (20, 49.5), (17, 59), (9, 59)], 2), ([(22, 44), (30, 46), (27, 52), (20, 49.5)], 4.4), ([(27, 52), (30, 46), (31, 59), (24, 59)], 2)], 3),
    ([(38, 48), (44, 46.5)], [(37, 51), (45, 50.5)], (1.5, -1.6), [], 3.6),
    ([(-1, 51.5), (6, 54)], [(-1, 59), (6, 58)], (-2, -2.2), [], 3.0),
    ([(6, 55), (11, 53), (15, 54.5)], [(5, 58), (16, 58.5)], (2, -1.6), [(11, 10)], 4),
    ([(34, 55), (38, 53.5)], [(33, 58), (39, 58)], (1.5, -1.6), [], 3.4),
    ([(46, 53), (53, 50.5), (53, 51.5), (59, 53)], [(44, 59.5), (60, 59)], (2, -2.4), [([(45, 52), (52.5, 49), (50, 55), (43, 61)], 4.4), ([(57, 51), (60, 52), (61, 60), (55, 60)], 2)], 3.2),
]


def row_(P, y):
    """A row of the falls in the art's plan, on this version's panel."""
    return P['top'] + (np.asarray(y, float) - 27) * P['squeeze']


def river(T, P, p):
    """The whole river, under the rock: dark level water, and at each drop 1 px threads, each with its own phase, that slide 2 px a pose and go blue at their feet."""
    T.put(YY >= P['top'] - 1, 'sd_falls_river', whole(2.8 + 1.2 * (vn(XX / 3, YY, 1.6, 3) > 0.6), 1))
    for k, (x0, x1, ya, yb, drop) in enumerate(DROPS):
        on = (XX >= x0) & (XX <= x1)
        lip = np.round(row_(P, ya + (yb - ya) * (XX - x0) / (x1 - x0)))
        deep = np.maximum(2, np.round(drop * P['squeeze'] + 1.3 * (vn(XX, 0 * XX, 2.4, 30 + k) - 0.5)))
        d = YY - lip
        own = _hash(XX, 0 * XX, 40 + k)
        wave = np.cos(2 * np.pi * ((d - 2 * p) / 16 + 1.3 * own + 0.37 * k))
        tone = 7.9 + 2.2 * (own - 0.5) + 0.9 * wave - 1.3 * np.clip((d - 1) / np.maximum(deep, 1), 0, 1)
        T.put(on & (d >= 0) & (d <= deep), 'sd_falls_river', whole(np.where(d == 0, 9.2, tone), 1))
        T.put(on & (d == deep + 1) & (vn(XX, 0 * XX, 2.4, 50 + k) > 0.42), 'sd_falls_river', 8.2)


def thread(T, P, p):
    """A thin stream that slips through the notch of the biggest slab and down its crack."""
    for y in range(int(round(float(row_(P, 44)))), P['pool'] + 1):
        t = (y - float(row_(P, 44))) / (P['pool'] - float(row_(P, 44)))
        x = 22.6 - 4.2 * t
        for q in range(2 if t < 0.35 else 3):
            T.dot(x + q, y, 'sd_falls_river', whole(8.2 - 1.4 * (q == 1) + 0.9 * np.cos(2 * np.pi * ((y - 2 * p) / 16 + 0.3 * q)) - 0.8 * t))


def slab(T, P, top, foot, back, cuts, tone, seed):
    """One broken slab of quartzite: a paler top and a dark end wall that go back, a front of flat faces parted by slanting cracks, a broken ledge across part of it and a wet foot."""
    up, low = [(x, float(row_(P, y))) for x, y in top], [(x, float(row_(P, y))) for x, y in foot]
    dx, dy = back[0], back[1] * max(0.8, P['squeeze'])
    lid, front = poly(up + [(x + dx, y + dy) for x, y in up[::-1]]), poly(up + low[::-1])
    (x, y), (a, b) = (up[-1], low[-1]) if dx > 0 else (up[0], low[0])
    T.put(poly([(x, y), (x + dx, y + dy), (a + dx, b + dy), (a, b)]), 'sd_falls_stone', 1.0 if dx > 0 else 4.0)
    edge, base = np.interp(XX, *zip(*up)), np.interp(XX, *zip(*low))
    u = np.clip((YY - edge) / np.maximum(base - edge, 1), 0, 1)
    if cuts and isinstance(cuts[0][0], list):
        face, s = np.zeros((N, N)), np.full((N, N), float(tone))
        for k, (corners, t) in enumerate(cuts):
            on = poly([(x, float(row_(P, y))) for x, y in corners])
            face[on], s[on] = k + 1, t
    else:
        face = sum(((XX > q + (r - q) * u).astype(float) for q, r in cuts), np.zeros((N, N)))
        s = whole(tone + 2.4 * (_hash(face, 0 * face, seed) - 0.5))
    s = np.where(base - YY < 1, s - 1, s)
    T.put(lid & ~front, 'sd_falls_stone', whole(6.0 + 0.9 * (_hash(face, 2 + 0 * face, seed) - 0.5) - 0.8 * (vn(XX, YY, 2.4, seed) > 0.66), 1))
    T.put(front, 'sd_falls_stone', np.where(YY - edge < 0.6, 5, s))


# the lamps in the pool: level pieces under each lamp, as (column from the lamp, row under the pool's edge, length, step)
GLEAMS = [(-2, 1, 5, 7.6), (0, 2, 3, 5.4), (-3, 3, 4, 6.6), (1, 4, 4, 5.0), (-1, 5, 3, 5.8), (-3, 6, 3, 4.2)]


# pale pieces of the falls in the pool: (column, row under the edge, length, step)
PALE = [(33, 2, 7, 5.6), (37, 4, 4, 4.8), (31, 5, 3, 4.6), (6, 3, 4, 4.8), (61, 4, 4, 4.8), (13, 6, 6, 4.2), (40, 7, 5, 4.2)]


def slip(p, row):
    """How far a piece of a reflection sways: one column to each side, once a loop, in pairs of rows."""
    return int(round(0.9 * np.sin(2 * np.pi * p / BEATS + 1.9 * (row // 2))))


def pool(T, P, p, light):
    """The dark pool under the falls: level bands, white foam where the water lands, pale pieces of the falls and warm ones of the lamps."""
    y0 = P['pool']
    edge = y0 + (vn(XX, 0 * XX, 4.0, 61) > 0.5)
    T.put(YY >= edge, 'sd_falls_river', whole(3.0 - 0.3 * (YY - y0) + 0.8 * (vn(XX / 5, YY, 1.2, 8) > 0.6), 1))
    white = np.zeros((N, N), bool)
    river_ = T.names.index('sd_falls_river')
    for x in range(N):                                         # foam only where white water comes down, two rows deep in places
        y = int(edge[0, x])
        if T.name[y - 1, x] == river_ and T.step[y - 1, x] > 5.5:
            white[y, x] = True
            white[y + 1, x] = vn(float(x), 0.0, 1.8, 62) > 0.55
    T.put(white, 'sd_falls_river', whole(np.where(YY == edge, 8.0, 6.4) + 0.8 * np.cos(2 * np.pi * (p / 16 + vn(XX, 0 * XX, 3.0, 63))), 1))
    for x, dy, long, step in PALE:
        for q in range(long):
            T.dot(x + q + slip(p, dy), y0 + dy, 'sd_falls_river', step)
    for i, (x, foot, tall, big) in enumerate(P['lamps']):
        for dx, dy, long, step in GLEAMS[:6 if big == 3 else 4]:
            for q in range(long - (big == 2)):
                at = x + dx + q + (big == 2) + slip(p, dy)
                if not P['heron'][0] - 1 <= at <= P['heron'][0] + 11:
                    T.dot(at, y0 + dy, 'sd_falls_gleam', 1.2 + (step - 1.2 - (big == 2)) * (0.45 + 0.55 * light))


GLOBE = {3: ['klk', 'lml', 'klk'], 2: ['lm', 'kl']}


def lamps(T, P, light):
    for x, foot, tall, big in P['lamps']:
        for j in range(tall + (big == 2)):
            T.dot(x, foot - j, 'sd_steel', 1.2)
        for q in range(-1, 2):
            T.dot(x + q, foot - tall, 'sd_steel', 1.6) if big == 3 else None
        for j, row in enumerate(GLOBE[big]):
            for i, ch in enumerate(row):
                T.dot(x + i - (big == 3), foot - tall - big + j, 'sd_lamp', {'k': 6.6, 'l': 8.4, 'm': 9.6}[ch] - 3.2 * (1 - light))


# the crowns of the far trees: (column, rows above the path); low behind the people, so that they stand against the sky
TREES = [(0, 5), (20, 6), (25, 7), (30, 4), (33, 2), (43, 1.6), (48, 3), (52, 6), (55, 5), (59, 6), (62, 10), (65, 11)]


def bank(T, P):
    """The park above the falls: far trees, lawn and path, and the near bank on the left that the mill stands on."""
    b = P['path']
    c = b - np.interp(XX, *zip(*TREES)) - 1.1 * (vn(XX, 0 * XX, 2.1, 4) - 0.5)
    on = (YY >= np.round(c)) & (YY < P['top'] + 1)
    T.put(on, 'sd_pine', whole(np.where(YY - c < 1.6, 2.4, 1.3) + 0.9 * (vn(XX, YY, 2.0, 6) > 0.62), 1))
    T.put((YY >= b) & (YY <= b + 1), 'sd_lamplit', 3.0)
    T.put((YY > b + 1) & (YY < P['top'] + 1), 'sd_grass', 2.4)
    edge = np.interp(XX, [0, 8, 16, 24, 30], [row_(P, 39), row_(P, 36), row_(P, 31.5), row_(P, 28.5), P['top'] - 1])
    T.put((YY >= b + 1) & (YY < edge) & (XX < 30), 'sd_grass', whole(2.2 + 0.9 * (vn(XX, YY * 1.6, 2.4, 9) > 0.5), 1))


def mill(T, P):
    """What is left of the old mill: the front wall, broken lower toward the right, its upper openings showing the sky, and a shaded end wall."""
    x0, foot = P['mill']
    front = poly([(x0 + a, foot - b) for a, b in ((-1, -1), (-1, 18), (4, 18), (4, 19), (8, 19), (8, 16), (11, 16), (11, 13), (14, 12), (14, 9), (17, 9), (17, 12), (20, 11), (20, -1))])
    n = vn(XX / 2.4, YY, 1.3, 71)
    T.put(front, 'sd_falls_stone', whole(3.5 + 1.1 * (n - 0.5), 2))
    T.put(front & ~np.roll(front, 1, 0) & (YY > 0), 'sd_falls_stone', 5.0)
    T.put(poly([(x0 + a, foot - b) for a, b in ((20, -1), (20, 11), (23, 8), (23, 0))]), 'sd_falls_stone', 2.2)
    for a, b in ((1, 13), (6, 12), (11, 7), (4, 4), (16, 5)):
        for i in (0, 1):
            for j in range(3):
                y, x = foot - b - j, x0 + a + i
                if 0 <= x < N:
                    T.dot(x, y, *(('sd_night', float(np.interp(y, *zip(*P['sky'])))) if b > 8 else ('sd_falls_stone', 0.8)))


def lamplight(P, light):
    """The steps the lamps add at every pixel: a pool round each lamp's foot, flat on the ground and broken a little by the stones."""
    up = np.zeros((N, N))
    for x, foot, tall, big in P['lamps']:
        r = {3: 15, 2: 9}[big]
        far = np.hypot((XX - x) / r, (YY - foot - 1) / (0.62 * r * max(0.8, P['squeeze'])))
        up = np.maximum(up, {3: 3.2, 2: 2.4}[big] * (1 - ease(far + 0.22 * (vn(XX, YY, 3.0, 81) - 0.5))))
    return up * light


# people of today, all drawn by hand: h hair, s skin, c coat, t near leg, q far leg; the pair: an adult with a child (H, y, b) on the shoulders
PAIR = ['.HH.', '.Hs.', '.yyy', '.yy.', '.hhb', '.hsb', '.ccb', '.ccc', '.ccs', '.qt.', '.qt.', '.qt.']
FRIEND = ['hh.', 'hs.', 'dc.', 'dc.', 'dcs', 'qt.', 'qt.', 'qt.']
WALK = [['.hh.', '.hs.', '.dc.', '.dcs', '.dc.', '.qt.', 'q..t', 'q..t'], ['.hh.', '.hs.', '.dc.', '.dc.', '.ds.', '.qt.', '.qt.', '.tq.']]
INKS = {'pair': dict(H=('sd_hide', 4.2), h=('sd_hide', 1.0), s=('sd_skin', 7.6), y=('sd_lamp', 7.0), b=('sd_warm', 3.4), c=('sd_cool', 6.8), q=('sd_cool', 1.6), t=('sd_cool', 2.6)),
        'friend': dict(h=('sd_hide', 0.6), s=('sd_skin', 4.6), c=('sd_warm', 8.0), d=('sd_warm', 6.4), q=('sd_hide', 1.6), t=('sd_hide', 2.6)),
        'walk': dict(h=('sd_hide', 1.4), s=('sd_skin', 7.0), c=('sd_warm', 4.4), d=('sd_warm', 3.2), q=('sd_cool', 1.4), t=('sd_cool', 2.8))}
HERON = {'low': ['..kkk.....', 'bbbwww....', '...wwkkk..', '...wwggkk.', '....wggggg', '.....wwgg.', '.....l.l..', '.....l.l..', '.....l.l..'],
         'high': ['.kkk......', 'bbbww.....', '...ww.....', '...wwkkk..', '...wwggkk.', '....wggggg', '.....wwgg.', '.....l.l..', '.....l.l..', '.....l.l..']}
HERON_INKS = dict(k=('sd_steel', 0.6), b=('sd_steel', 1.4), w=('sd_white', 5.4), g=('sd_white', 1.4), l=('sd_hide', 6.6))


def glow(p):
    """The lamps' strength at pose p: full at the join, easing down to about a half and back once a loop."""
    return 0.76 + 0.24 * float(np.cos(2 * np.pi * p / BEATS))


def walker(p):
    """The column of the one walker at pose p, 2 px a pose: out at the right, away, then out from behind the mill, a pause by the first lamp and on to the place of pose 0; None when off the panel or behind the wall."""
    if p <= 8:
        return 49 + 2 * p
    return None if p < 12 else 27 - 2 * max(0, 19 - p) + 2 * max(0, p - 21)


def picture(art, p=0):
    P = PLAN[art]
    light = glow(p)
    T = Tones()
    sky(T, P['sky'], ramp='sd_night')
    bank(T, P)
    river(T, P, p)
    bank_ = Tones()
    bank(bank_, P)
    over(T, bank_, (YY < P['top'] + 12) & (bank_.step >= 0))
    for i, (top, foot, back, cuts, tone) in enumerate(SLABS):
        slab(T, P, top, foot, back, cuts, tone, 100 + i)
    thread(T, P, p)
    pool(T, P, p, light)
    x = walker(p)
    if x is not None:
        someone, wall = Tones(), P['mill'][0] + 23
        someone.sprite(WALK[0 if 19 <= p <= 21 else p % 2], x, P['path'], INKS['walk'])
        over(T, someone, XX >= wall)                           # nothing of them over the wall's broken top
    mill(T, P)
    up = lamplight(P, light)
    for name, share in (('sd_falls_stone', 1.0), ('sd_grass', 0.9), ('sd_lamplit', 1.5), ('sd_pine', 0.4)):
        if name in T.names:
            on = T.name == T.names.index(name)
            T.step[on] = np.clip(T.step + share * whole(up, 2), 0, 9.6)[on]
    lamps(T, P, light)
    T.sprite(PAIR, *P['pair'], INKS['pair'])
    T.sprite(FRIEND, P['pair'][0] + 5, P['pair'][1], INKS['friend'])
    hx, hy = P['heron']
    for y, a, b, step in ((hy, 1, 9, 5.6), (hy + 1, 0, 11, 3.2), (hy + 2, 1, 10, 1.6)):     # its low stone
        for x in range(hx + a, hx + b):
            T.dot(x, y, 'sd_falls_stone', step + 1.0 * (a == 0 and x < hx + 5))
    T.sprite(HERON['high' if 13 <= p <= 21 else 'low'], *P['heron'], HERON_INKS)
    return T


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for p in range(BEATS):
            im = np.zeros((N, N, 3))
            T = picture(art, p)
            uncross(T)
            T.lay(im)
            poses[p] = np.clip(im, 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'falls')


if __name__ == '__main__':
    ground = {'dusk over the park': [(y, pk.shade('sd_night', s)) for y, s in PLAN[False]['sky'][:3]]}
    for text in TEXT_DARK:
        assert min(pk.contrast(rgb(text), rgb(c)) for _, c in ground['dusk over the park']) >= 4.5
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=ground)
    pk.finish(problems, code)
