"""kejimkujik-canoe: a canoe crossing the firelight on a still lake at Kejimkujik by night, in the Nova Scotia series.

The picture. A clear June night, blue and violet, with a soft drift of the Milky Way. A small low island of granite carries a few tall white pines, all leaning the way the wind has pushed them, and at its
water's edge a campfire beside a small tent. The fire lights the trunks from below and lays one long broken column of gold on the lake. A plain red canoe with two people in ordinary jackets crosses that column,
dark against the gold. On a branch of a near pine at the left sits a barred owl.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The canoe glides through the gold and breaks it, and the pieces mend behind it; it leaves on the right. A shooting star passes, with
a fainter one in the lake. The owl turns its head after it, looks out again and blinks once. The canoe comes in from the left and is back in the gold.

How the loop closes: the canoe moves 3 px a pose on a lap of 96 px, which is wider than the panel and the canoe together, so there is never a second one. The fire breathes twice a loop.

The face. The lake lies lower, the pines stand in the right side column and the owl in the left one; clock and date lie on plain dark sky, with no star near them. Text: the series' dusk and night pair.

Light. Everything the fire reaches is kept as a ramp and a step, and the fire adds steps: ns_lamplit for trunks and ground, ns_keji_pine for needles, ns_keji_lake for the water, which goes from ink through
violet and rose to gold, so that gold on violet water never turns grey or khaki."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'kejimkujik-canoe'
FRAMES, SPEED = 48, 200
META = {"title": "Kejimkujik", "category": "nature",
        "description": "A canoe crosses the firelight on a still lake at Kejimkujik in Nova Scotia, under the stars: tall pines, a campfire on a small "
                       "island, and a barred owl looking on. #novascotia #canoe #pixelart"}
# the series' dusk and night pair, light on dark
TEXT_DARK = ('#F6ECFF', '#FFB8D4')

pk.register_ramps({
    # the series' ramps, as the opener (lupin_road.py) sets them
    # dusk and night sky: ink violet (0-2), deep blue violet (3-4), violet (5-6), lupin lilac (7-8), rose ember (9-10)
    'ns_night': pk.make_ramp(['#0C1238', '#1A2264', '#303A90', '#5860B4', '#9484CC', '#E8A8C4']),
    # red paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'ns_red': pk.make_ramp(['#440E3E', '#8E1A40', '#D62A3A', '#F85844', '#FFA078', '#FFE2C0']),
    # ochre paint: plum brown (0-1), ochre (2-4), gold ochre (5-6), yellow (7-8), pale (9-10)
    'ns_ochre': pk.make_ramp(['#6C2A40', '#B45A2C', '#E88E28', '#FFBC3C', '#FFDE80', '#FFF8D4']),
    # lamplight and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ns_lamp': pk.make_ramp(['#3C1850', '#8E3054', '#E05E38', '#FFA236', '#FFD66C', '#FFF8D2']),
    # ground, boards and walls near a lamp at night: night blue (0-2), plum (3-4), rose brown (5-6), amber (7-8), cream (9-10)
    'ns_lamplit': pk.make_ramp(['#14184C', '#3A2C68', '#78406E', '#C06A5A', '#F6AA58', '#FFE8A8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ns_skin': pk.make_ramp(['#3A182E', '#6C3432', '#A45A3A', '#D88C60', '#FABE98', '#FFE8D4']),
    # plain warm cloth, brown hair: plum (0-1), rust (2-4), orange ochre (5-6), oat (7-8), cream (9-10)
    'ns_wool': pk.make_ramp(['#40183E', '#84303E', '#CA5E3A', '#F0984E', '#FAD28E', '#FFF6DE']),
    # plain cool cloth, denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'ns_denim': pk.make_ramp(['#10163E', '#1C346C', '#34609E', '#6496CA', '#ACCEE8', '#FCF8EA']),
    # this design's own
    # still lake by night: ink (0-1), blue violet (2-3), violet (4), rose (5-6), gold (7-8), cream (9-10)
    'ns_keji_lake': pk.make_ramp(['#10163E', '#26286C', '#463E94', '#9A5080', '#EC9044', '#FFE6A4']),
    # pine needles: ink blue (0-1), night green (2-3), then rust and gold where the fire reaches them (6-10)
    'ns_keji_pine': pk.make_ramp(['#0A1236', '#123450', '#2A5254', '#80503E', '#DC8440', '#FFD27C']),
    # barred owl: plum brown (0-3), grey brown (4-6), oat (7-8), cream (9-10)
    'ns_keji_owl': pk.make_ramp(['#1E1236', '#4A3048', '#7C5A5C', '#AC8C7E', '#DCC6AC', '#FFF4DC']),
})
FINE = ('ns_night', 'ns_keji_lake')          # ramps laid in quarter steps; the others in half steps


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


# ---- the plan: rows and columns of both versions

PLAN = {
    True: dict(
        sky=[(0, 1.5), (10, 2.4), (19, 3.5), (24, 4.6), (28, 5.6)], horizon=28,
        way=dict(spine=[(12, -4), (70, 27)], half=7.5, dim=34), clear=None,
        far=[(-1, 25.4), (6, 24.6), (14, 25.4), (22, 26.6), (30, 26.2), (40, 26.8), (52, 25.6), (58, 24.8), (64, 25.2)],
        water=35, crest=[(12, 35.4), (15, 33.4), (20, 31.4), (25, 31), (30, 32), (35, 32.6), (39, 31.4), (44, 29.4), (50, 28.4), (56, 29.6), (61, 32.6), (65, 35.4)],
        fire=(34, 33), tent=(19, 32), canoe=53, start=30,
        pines=[((17, 32), (21, 11), 'b'), ((58, 31), (63, 17), 'c'), ((41, 30), (44, 18), 'd'), ((48, 29), (54, 1), 'a')],
        owl=(5, 21), trunk=[(0, 2.6), (30, 3.6), (63, 5.6)],
        stars=[(3, 3, 9.6), (14, 4, 8.2), (28, 12, 9.0), (9, 7, 7.2), (25, 3, 8.4), (33, 7, 9.8), (38, 2, 7.4), (34, 15, 7.6), (41, 10, 8.4), (15, 15, 8.0), (30, 19, 9.0), (37, 20, 8.2), (44, 5, 9.0), (62, 3, 9.4),
               (62, 10, 7.8), (19, 8, 7.4), (47, 2, 7.2), (31, 24, 7.2)],
        swells=[(28, 12), (33, 7), (30, 19), (62, 3)], mirrored=[(17, 55, 5.4), (50, 60, 5.2), (10, 47, 5.0), (58, 46, 5.4), (22, 61, 4.8)],
        meteor=((38, 6), 0.5), twin=((26, 60), -0.34)),
}
PLAN[False] = dict(
    PLAN[True], sky=[(0, 1.5), (12, 2.2), (24, 3.1), (29, 4.4), (34, 5.6)], horizon=34,
    way=dict(spine=[(44, -10), (76, 40)], half=8.0, dim=40), clear=(15, 46),
    far=[(-1, 31.4), (6, 30.6), (14, 31.4), (22, 32.6), (30, 32.2), (40, 32.8), (52, 31.6), (58, 30.8), (64, 31.2)],
    water=41, crest=[(15, 41.4), (18, 39.4), (23, 37.6), (28, 37.2), (33, 38), (38, 38.6), (42, 37.4), (47, 35.6), (53, 34.4), (59, 35.6), (65, 37.6), (70, 41.4)],
    fire=(37, 39), tent=(22, 38), canoe=57, start=33,
    pines=[((19, 38), (21, 25), 'e'), ((59, 36), (63, 20), 'c'), ((45, 36), (48, 25), 'e'), ((52, 35), (56, 5), 'f')],
    owl=(2, 26), trunk=[(0, 0.6), (30, 1.2), (63, 2.6)],
    stars=[(3, 3, 9.6), (12, 4, 8.2), (9, 9, 7.6), (14, 13, 8.4), (22, 1, 8.0), (33, 2, 9.0), (42, 1, 7.6), (3, 12, 7.6), (13, 21, 7.4), (28, 28, 8.6), (41, 27, 8.4), (48, 3, 8.8),
           (62, 2, 9.4), (48, 13, 7.8), (16, 27, 7.4), (62, 12, 7.8)],
    swells=[(28, 28), (3, 3), (62, 2)], mirrored=[(17, 60, 5.4), (51, 62, 5.0), (9, 51, 5.0), (61, 53, 5.2)],
    meteor=((38, 28), 0.17), twin=((28, 50), -0.17))


# ---- the sky

def galaxy(P):
    """How bright the Milky Way is, 0 .. 1: a broad soft river of unlike clouds along a slanting spine, its grain stretched along it, with one dark lane."""
    (x0, y0), (x1, y1) = P['spine']
    long = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / long, (y1 - y0) / long
    s, d = (XX - x0) * ux + (YY - y0) * uy, -(XX - x0) * uy + (YY - y0) * ux
    d = d + 3.0 * (vn(s, d, 10.0, 1) - 0.5)
    grain = vn(s / 2.6, d, 2.6, 5) - 0.5
    v = np.exp(-(np.abs(d) / P['half']) ** 2.0) * (0.72 + 0.5 * vn(s, d, 9.0, 3)) * (1 + 0.7 * grain)
    lane = 1.2 + 1.6 * np.sin(s / 8.0)
    v = v - 0.42 * np.exp(-(np.abs(d - lane) / (1.1 + 0.8 * grain)) ** 2) * (vn(s, 0 * s, 8.0, 9) > 0.3)
    return np.clip(v, 0, 1) * (1 - 0.45 * ease((s - P['dim']) / 16.0))                   # fainter toward the horizon


def heavens(T, P):
    s = np.interp(YY, *zip(*P['sky']))
    g = galaxy(P['way'])
    if P['clear']:                                           # plain sky for the clock and the date
        a, b = P['clear']
        g = g * np.where(YY < 26, ease((XX - b - 0.06 * (26 - YY)) / 4.0), ease((XX - b + 2.2 * (YY - 26)) / 5.0))
    g = np.round(g * 9) / 9
    dust = (_hash(XX, YY, 21) > 0.95) * (g > 0.34) * (1.0 + 1.2 * _hash(XX, YY, 22))
    T.put(YY < P['horizon'], 'ns_night', whole(np.clip(s + 4.4 * g ** 1.15 + dust, 0, 8.6), 4))


def stars(T, P, p):
    """Stars of unlike brightness, each one pixel; a few swell and dim once a loop."""
    for i, (x, y, step) in enumerate(P['stars']):
        if (x, y) in P['swells']:
            step += 0.9 * math.sin(2 * math.pi * p / BEATS + 1.7 * i) - 0.4
        if T.name[y, x] == T.index('ns_night'):
            T.dot(x, y, 'ns_night' if step < 8 else 'ns_keji_owl', step if step >= 8 else step + 0.4)


# ---- the fire and what it lights

# three slow poses of the fire, each held for four poses; letters are steps of ns_lamp
FLAMES = [['...n...', '..no...', '..oo.n.', '.noqno.', '.oqroo.', 'noqrqon', '.oqsqo.'], ['.......', '...on..', '.n.oo..', '.ooqo..', '.oqrqn.', 'noqrqo.', '.oqsqo.'],
          ['....n..', '...no..', '..noo..', '.noqo..', '.oqrqn.', '.oqrqon', '.oqsqo.']]
TURNS = (0, 1, 0, 2, 0, 1, 2, 1)


def breath(p):
    """How strong the fire is at pose p: two slow breaths a loop."""
    return 1 + 0.07 * math.sin(4 * math.pi * p / BEATS + 0.6)


def glow(P, p, rx=15.0, up=17.0):
    """The steps the fire adds at each pixel: strong at its foot, reaching higher than wide."""
    x, y = P['fire']
    d = np.hypot((XX - x) / rx, (YY - y + 2) / np.where(YY < y, up, 9.0))
    still = (YY < 29) & (P['clear'] is not None)             # nothing beside the clock changes
    return 8.0 * np.where(still, 1.0, breath(p)) * np.exp(-1.35 * d ** 1.25)


# plumes of each white pine, from the top down: (share of the trunk from its top, columns to the tip, depth in rows). The wind has drawn the long ones to the right.
PLUMES = {
    'a': [(0.00, 2.5, 2.0), (0.06, -2.5, 2.0), (0.13, 6.0, 2.6), (0.20, -4.5, 2.4), (0.28, 8.5, 3.0), (0.37, -6.5, 2.8), (0.46, 7.5, 3.0), (0.57, -4.5, 2.2), (0.66, 5.0, 2.0)],
    'b': [(0.00, 2.5, 2.0), (0.10, -3.0, 2.0), (0.20, 5.5, 2.6), (0.33, -5.0, 2.4), (0.45, 4.5, 2.6), (0.60, -3.0, 1.8)],
    'c': [(0.00, 2.5, 2.0), (0.10, -2.5, 2.0), (0.22, 5.0, 2.6), (0.35, -4.0, 2.4), (0.48, 5.0, 2.4), (0.62, -3.5, 1.8)],
    'e': [(0.00, 1.6, 1.4), (0.16, -2.0, 1.4), (0.32, 4.0, 1.7), (0.48, -3.6, 1.6), (0.66, 3.0, 1.3)],
    'd': [(0.00, 2.0, 1.8), (0.15, -2.0, 1.8), (0.32, 4.0, 2.2), (0.50, -3.0, 1.8)],
    'f': [(0.00, 2.5, 2.0), (0.06, -2.5, 2.0), (0.13, 6.0, 2.6), (0.20, -4.0, 2.4), (0.28, 7.5, 3.0), (0.37, -5.0, 2.8), (0.46, 7.5, 3.0), (0.57, -4.0, 2.2), (0.66, 5.0, 2.0)],
}


def pine(T, foot, top, kind, light, seed=0):
    """A white pine: a bare leaning trunk lit from below and long upswept plumes on alternate sides at unlike heights."""
    (xf, yf), (xt, yt) = foot, top
    at = lambda u: xt + (xf - xt) * (0.65 * u + 0.35 * u * u)
    for y in range(int(yt), int(yf) + 1):
        u = (y - yt) / (yf - yt)
        x = int(round(at(u)))
        for q in range(2 if u > 0.42 else 1):
            T.dot(x + q, y, 'ns_lamplit', 1.3 + (0.95 if q == 0 else 0.6) * light[min(N - 1, y), min(N - 1, max(0, x + q))])
    for i, (u, reach, deep) in enumerate(PLUMES[kind]):
        row, x0, way = yt + u * (yf - yt), at(u), 1 if reach > 0 else -1
        for q in range(-1, int(abs(reach)) + 1):
            t = max(0.0, q) / abs(reach)
            mid = row - 1.3 * t ** 1.5 + 0.4
            tall = deep * (1 - t ** 2.2) ** 0.6 * (0.75 + 0.5 * _hash(float(q), float(i), seed))
            a, b = int(round(mid - tall * 0.5)), int(round(mid + tall * 0.5))
            for y in range(a, max(a, b - 1) + 1):
                x = int(round(x0 + way * q))
                if 0 <= x < N and 0 <= y < N:
                    T.dot(x, y, 'ns_keji_pine', whole(1.5 + 1.2 * (y == a) + 0.95 * light[y, x] * (1.0 if y > a else 0.6), 2))


def island(T, P, p):
    light = glow(P, p)
    w, top = P['water'], np.round(curve(P['crest'], XX))
    on = (YY >= top) & (YY < w) & (XX >= P['crest'][0][0]) & (XX <= P['crest'][-1][0])
    stone = vn(XX + 0.7 * YY, YY * 1.7, 3.4, 4)
    T.put(on, 'ns_lamplit', whole(np.clip(0.7 + 0.9 * (YY == top) + 0.8 * (stone > 0.6) + light * (0.62 + 0.3 * (stone > 0.5)), 0, 8.6), 2))
    for i, (foot, tip, kind) in enumerate(P['pines']):
        pine(T, foot, tip, kind, light, 3 + i)


TENT = ['..jjjjk...', '.jjjjkll..', 'jjjjkllnl.', 'jjjkllnnll', 'ooooooooo.']


def camp(T, P, p):
    x, y = P['tent']
    T.sprite(TENT, x, y, dict(j=('ns_denim', 4.0), k=('ns_denim', 6.6), l=('ns_lamp', 5.0), n=('ns_lamp', 7.6), o=('ns_lamplit', 0.6)))
    x, y = P['fire']
    T.sprite(FLAMES[TURNS[p // 4]], x - 3, y, inks('ns_lamp', 0.0))
    for q, s in ((-3, 3.0), (3, 3.4)):
        T.dot(x + q, y, 'ns_lamplit', s)
    for q, s in zip(range(-4, 5), (4.6, 2.6, 3.6, 2.4, 3.0, 2.2, 3.4, 2.6, 4.4)):           # a ring of dark stones keeps the fire apart from its light on the water
        T.dot(x + q, y + 1, 'ns_lamplit', s)


# ---- the lake

# the fire's column on the water: rows below the waterline, pieces of (first column from the fire, length, step)
GOLD = [(0, [(-1, 3, 8.2)]), (1, [(-2, 5, 9.0)]), (2, [(-1, 2, 7.4)]), (3, [(-2, 4, 8.6)]), (4, [(0, 3, 8.2)]), (5, [(-3, 3, 7.4), (1, 2, 6.8)]), (6, [(-1, 4, 8.4)]), (7, [(-2, 6, 8.2)]), (8, [(-4, 2, 6.4)]),
        (9, [(-1, 3, 8.0)]), (10, [(-3, 5, 7.8)]), (11, [(3, 2, 6.6)]), (12, [(-2, 7, 8.2)]), (13, [(-1, 4, 7.4)]), (14, [(-5, 2, 6.4)]), (15, [(0, 4, 7.8)]), (16, [(-4, 5, 7.8)]), (17, [(2, 3, 6.8)]),
        (18, [(-3, 8, 7.8)]), (19, [(-1, 3, 6.8)]), (20, [(-5, 3, 6.4), (2, 2, 6.4)]), (21, [(-2, 5, 7.6)]), (22, [(0, 5, 7.2)]), (23, [(-5, 3, 6.4)]), (24, [(-3, 7, 7.4)]), (25, [(3, 2, 6.2)]),
        (26, [(-1, 4, 7.0)]), (27, [(-4, 5, 6.8)])]
LAP, STEP, BOW = 96, 3, 21


def place(P, p):
    """The column of the canoe's stern at pose p: 3 px a pose on a lap of 96."""
    return (P['start'] + STEP * p + 26) % LAP - 26


def since(P, p, x):
    """Poses since the canoe's stern passed column x."""
    return ((P['start'] + STEP * p - x) % LAP) / STEP


def lake(T, P, p):
    w, h, (fx, fy) = P['water'], P['horizon'], P['fire']
    s = np.interp(YY, [h, h + 3, h + 9, 50, 63], [4.1, 3.6, 3.0, 2.4, 1.9])
    s = s + 0.35 * (vn(XX / 6.0, YY, 1.0, 6) > 0.6)
    s = s + 0.8 * np.exp(-((XX - 22 - 0.6 * (YY - h)) / 9.0) ** 2) * (YY > h + 3)          # the Milky Way, faint, in the lake
    top = np.round(curve(P['crest'], XX))                    # the island and its pines, dark in the water
    d = YY - w
    under = (d >= 0) & (XX >= P['crest'][0][0] + 3) & (XX <= P['crest'][-1][0])
    deep = (w - top) * 1.2 + 2 + 2.0 * vn(XX, 0 * XX, 2.4, 8)
    for (foot, tip, _) in P['pines']:
        deep = np.maximum(deep, (foot[1] - tip[1]) * 0.8 * np.exp(-((XX - (foot[0] + (tip[0] - foot[0]) * np.clip(d / 24, 0, 1))) / 3.6) ** 2))
    deep = deep * ease((XX - P['crest'][0][0] + 1) / 7.0)
    dark = under & (d < deep) & (_hash(np.floor((XX + 2 * np.floor(YY / 2)) / 4), YY, 5) > 0.12 + 0.03 * d)
    s = np.where(dark, np.minimum(s, 1.2 + 0.05 * d), s)
    near = np.exp(-((XX - fx) / (5.5 + 0.10 * np.maximum(0, d))) ** 2) * (d >= 0)          # the water round the column, warmed
    s = s + near * (2.1 - 0.03 * d) * breath(p)
    T.put(YY >= h, 'ns_keji_lake', whole(np.clip(s, 0, 5.4), 4))
    for x, y, step in P['mirrored']:
        T.dot(x, y, 'ns_keji_lake', step)
    for row, pieces in GOLD:
        y = w + row
        if y >= N:
            continue
        for i, (a, long, step) in enumerate(pieces):
            t = since(P, p, fx + a + long / 2)
            hit = math.exp(-((t - 1) / 5.5) ** 2) if 0 <= t < 16 and -3 <= y - P['canoe'] <= 8 else 0.0
            slip = int(round(hit * 3.2 * math.sin(2.1 * row + i)))
            cut = int(round(hit * (2 + row % 2)))
            for q in range(long):
                if hit > 0.12 and (q + row) % 3 < cut - 0.5:
                    continue
                T.dot(fx + a + q + slip, y, 'ns_keji_lake', whole(step + 3.0 * (breath(p) - 1) - 1.4 * hit - 0.5 * (q in (0, long - 1)), 2))


# ---- the canoe

# heading right: r red hull, d its shade, w the rail, o inside; people: h hair, s skin, c and b jackets, e their shade
HULL = ['r....................r', 'rr..................rr', 'wrwwwwwwwwwwwwwwwwwwrw', '.rrrrrrrrrrrrrrrrrrrr.', '..dddddddddddddddddd..']
SIT = ['.hh.', 'hhs.', 'hhs.', '.ccc', 'eccc', 'ecc.', 'ecc.']
# the bow paddler's stroke, columns from that person's left and rows from the rail: reaching, pulling, the end of the pull, coming forward; the last two marks are the blade
STROKE = [[(4, -3), (5, -2), (6, -1), (7, 0), (8, 1), (8, 2), (9, 3), (9, 4)], [(4, -3), (4, -2), (5, -1), (5, 0), (6, 1), (6, 2), (7, 3), (7, 4)], [(4, -3), (4, -2), (3, -1), (3, 0), (2, 1), (2, 2), (1, 3), (1, 4)],
          [(4, -3), (5, -2), (6, -2), (7, -1), (8, 0), (9, 1), (10, 2), (11, 2)]]
SEATS = (4, 12)
WEAR = (dict(h=('ns_wool', 1.6), s=('ns_skin', 6.0), c=('ns_denim', 2.8), e=('ns_denim', 1.4)),
        dict(h=('ns_skin', 1.0), s=('ns_skin', 4.4), c=('ns_wool', 2.4), e=('ns_wool', 1.0)))


def canoe(T, P, p):
    x0, y0, fx = place(P, p), P['canoe'], P['fire'][0]
    C = Tones()
    rail = y0 - 2
    for seat, wear in zip(SEATS, WEAR):
        C.sprite(SIT, x0 + seat, rail, wear)
    C.sprite(HULL, x0, y0, dict(r=('ns_red', 4.0), w=('ns_red', 4.8), d=('ns_red', 1.6)))
    on = C.step >= 0
    up, left, right = np.roll(on, 1, 0), np.roll(on, 1, 1), np.roll(on, -1, 1)
    near = np.exp(-((XX - fx) / 15.0) ** 2)                  # a warm rim on the side toward the fire
    C.step[on & (np.abs(XX - fx) < 6) & (YY < rail)] -= 1.0          # against the gold they are dark
    C.step[:] = np.where(on, np.maximum(C.step, 0), -1)
    rim = on & (YY <= rail) & ((np.abs(XX - fx) >= 6) | (YY == rail)) & (~up & (YY >= rail - 1) | np.where(XX > fx, ~left, ~right) & (YY < rail - 1)) & (near > 0.22)
    C.put(rim, 'ns_lamp', whole(3.0 + 3.6 * near, 2))
    # its reflection, upside down and faint, on the lake's own ramp
    for y in range(y0 + 1, min(N, y0 + 10)):
        src = 2 * y0 + 1 - y
        for x in range(N):
            if 0 <= src < N and C.step[src, x] >= 0 and (y - y0 < 4 or (x + y) % 5):
                T.dot(x, y, 'ns_keji_lake', whole(0.45 * T.step[y, x] + (0.5 if y - y0 > 1 else -0.4), 4))
    for q, long, up_ in ((-4, 4, 1), (-9, 4, 1), (-7, 3, 2), (-15, 4, 2), (-13, 3, 3), (21, 2, 1)):           # its wake
        for i in range(long):
            x, y = x0 + q + i, y0 + up_
            if 0 <= x < N and y < N:
                T.dot(x, y, 'ns_keji_lake', whole(min(9, T.step[y, x] + 1.7), 4))
    over(T, C)
    for i, (dx, dy) in enumerate(STROKE[p // 2 % 4] if x0 + SEATS[1] > 1 else ()):
        T.dot(x0 + SEATS[1] + dx, rail + dy, 'ns_ochre', 3.4 if i < 6 else 5.0)


# ---- the near pine and the owl

# a barred owl, 7 x 10 px: b brown crown and wings, f pale face discs, k eyes, y bill, p pale bars and streaks, d dark streaks, t tail
OWL = {'front': ['.bbbbb.', 'bffbffb', 'bfkfkfb', 'bffyffb', '.bfffb.', 'bdpdpdb', 'bppdppb', 'bpdppdb', 'bdppdbb', '.bdpdb.', '..btt..'],
       'right': ['.bbbbb.', 'bbbffff', 'bbfkfkf', 'bbffyff', '.bbfff.', 'bdpdpdb', 'bppdppb', 'bpdppdb', 'bdppdbb', '.bdpdb.', '..btt..'],
       'blink': ['.bbbbb.', 'bffbffb', 'bfnfnfb', 'bffyffb', '.bfffb.', 'bdpdpdb', 'bppdppb', 'bpdppdb', 'bdppdbb', '.bdpdb.', '..btt..']}
OWL_INKS = dict(b=('ns_keji_owl', 3.6), f=('ns_keji_owl', 7.2), k=('ns_keji_owl', 0.0), n=('ns_keji_owl', 4.6), y=('ns_ochre', 5.6), p=('ns_keji_owl', 6.2), d=('ns_keji_owl', 3.8), t=('ns_keji_owl', 3.0))


def look(p):
    return 'right' if 17 <= p <= 23 else 'blink' if p in (27, 28) else 'front'


def near_pine(T, P):
    """The near pine at the left: its trunk along the panel's edge, the owl's branch and its tufts."""
    ox, oy = P['owl']
    edge = np.interp(YY, *zip(*P['trunk']))
    bark = vn(XX * 1.6, YY / 3.2, 1.6, 3)
    on = XX <= edge + 0.7 * (vn(0 * XX, YY, 3.0, 2) - 0.5)
    T.put(on, 'ns_lamplit', whole(1.2 + 1.3 * (bark > 0.55) + 1.6 * (XX > edge - 1), 2))
    for q in range(0, ox + 13):                              # the branch: rises a little, thins, ends in tufts
        y = oy + 1 - int(round(0.10 * q)) + (1 if q < 3 else 0)
        T.dot(q, y, 'ns_lamplit', 3.4)
        if q < ox + 4:
            T.dot(q, y + 1, 'ns_lamplit', 1.6)


def tufts(T, P):
    ox, oy = P['owl']
    for x, y, rows in ((ox + 6, oy - 1, ['....m..m.', '.m..mm.mm', '..mmlmmlm', 'lllkllkl.', '.kkkkkk.k', '..k.k..k.']), (ox - 6, oy + 3, ['.m.m..', 'mmlm.m', 'lllllm', 'kkklk.', '.k.k..'])):
        T.sprite(rows, x, y + len(rows) - 1, inks('ns_keji_pine', 0.4))


# ---- the picture

def meteor(T, way, p, top, over_):
    """One shooting star: way is its first (column, row) and the rows it falls per column; its head goes 4 px a pose to the left and its tail fades behind it."""
    (x0, y0), fall = way
    q = p - 14
    if not 0 <= q <= 5:
        return
    for i in range(9):
        go = 4 * min(q, 3) + 2 - i
        x, y = x0 - go, int(math.floor(y0 + fall * go + 0.5))
        step = top - 0.5 * i - 1.5 * max(0, q - 3)
        if go >= 0 and T.name[y, x] == T.index(over_) and T.step[y, x] < step - 0.4:
            T.dot(x, y, over_ if step < 8 or over_ != 'ns_night' else 'ns_keji_owl', step)


_STILL = {}


def frame_at(p, art):
    P = PLAN[art]
    if art not in _STILL:
        A = Tones()
        heavens(A, P)
        _STILL[art] = A
    T = Tones()
    over(T, _STILL[art])
    stars(T, P, p)
    meteor(T, P['meteor'], p, 9.8, 'ns_night')
    T.put((YY >= np.round(curve(P['far'], XX) + 1.4 * (vn(XX, 0 * XX, 6.0, 4) - 0.5))) & (YY < P['horizon']), 'ns_night', 2.0)
    lake(T, P, p)
    meteor(T, P['twin'], p, 5.4, 'ns_keji_lake')
    island(T, P, p)
    camp(T, P, p)
    uncross(T)
    if 4 - BOW < place(P, p) - P['trunk'][-1][1] and place(P, p) < N - 3:         # never only a scrap of it at either edge
        canoe(T, P, p)
    near_pine(T, P)
    ox, oy = P['owl']
    T.sprite(OWL[look(p)], ox, oy + 1, OWL_INKS)
    tufts(T, P)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'canoe')


if __name__ == '__main__':
    skies = {'June night': [(y, pk.shade('ns_night', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)
