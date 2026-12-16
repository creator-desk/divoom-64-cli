"""cabot-trail: a road curls along green headlands high above the sea, for the Nova Scotia series.

The picture. From high up, looking along the coast on a clear late afternoon in June, the sun on the right. One pale road comes in at the near left, rounds a bend at the nose of the first headland, curls back and
runs out along the second; a thread of it shows again on the third. Each headland is cooler and paler than the one before, warm green toward the sun and violet-blue in its hollows, with bare rosy rock and a thin
broken line of white at its foot; fog lies as a silver edge under the farthest. On a level green shelf near us a moose, its antlers still small and in velvet, stands at a dark pond with a patch of sky in it. Far
below, a pod of pilot whales: low dark backs, hooked fins, small pale breaths.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A small red car drives up the road, round both bends and out of sight behind the second headland's nose. A cloud's shadow crosses the far
slopes. The moose lowers its head, rings spread from its muzzle, and it lifts its head dripping. The whales rise, breathe and sink one after another.

How the loop closes: the car is out of sight before it comes in again at the near left edge, so there is never a second one; each whale sinks before it rises where it first rose; everything else is back in its place.

The face. The horizon lies lower and the ground is pressed together; the second headland rises in the left side column only, and clock and date lie on plain sky. Nothing at x 10-54 above row 28 changes.

The ramps ns_day to ns_wharf, Tones and its helpers, sky, cloud_bars, fog_edge, sea and dashes are the series' own, from lupin_road.py.
New here: mound (a headland from hand-laid ribs), surf, ribbon (a road along a hand-laid line), drive and car, whale, MOOSE in three poses, pool, shade (a cloud's shadow)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cabot-trail'
FRAMES, SPEED = 48, 200
META = {"title": "Cabot Trail", "category": "nature",
        "description": "The Cabot Trail curls along green headlands high above the sea in Nova Scotia: a moose drinks at a pond, a small red car rounds the bends, and "
                       "pilot whales pass far below. #novascotia #moose #pixelart"}
# the series' day pair, dark on pale: a clock in deep lupin violet and a date in mailbox wine
TEXT = ('#2C0E58', '#620A2C')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # soft June day sky: sea blue (0-2), pale blue (3-4), silver lilac (5-6), pearl rose (7-8), cream (9-10)
    'ns_day': pk.make_ramp(['#6CA2E2', '#92C0F0', '#BAD8F6', '#DEE4F6', '#F8E4E8', '#FFF2DA']),
    # sea by day: deep blue (0-2), sea blue (3-4), clear blue (5-6), blue silver (7-8), silver shine (9-10)
    'ns_sea': pk.make_ramp(['#123468', '#1C548E', '#347CB4', '#6AA8D0', '#AED0E8', '#F4F6F2']),
    # fog and far shores: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'ns_fog': pk.make_ramp(['#7C9CCC', '#9CB8E0', '#BCD0EC', '#D8E4F4', '#EEF0F6', '#FFFCF2']),
    # summer meadow: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), sunlit (8-10)
    'ns_meadow': pk.make_ramp(['#1E2A5C', '#1A5A64', '#2A8C5C', '#68B854', '#B4DA68', '#F6F4A8']),
    # granite, and a country road: violet shade (0-2), lilac stone (3-5), rosy stone (6-7), sunlit (8-10)
    'ns_granite': pk.make_ramp(['#2C2C64', '#56528E', '#8880B4', '#BCA8CA', '#EACCC8', '#FFF0D8']),
    # red paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'ns_red': pk.make_ramp(['#440E3E', '#8E1A40', '#D62A3A', '#F85844', '#FFA078', '#FFE2C0']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'ns_white': pk.make_ramp(['#5C76B8', '#8CA6D8', '#BCCEEC', '#E0E8F4', '#FCF2E6', '#FFFEF4']),
    # roofs, iron, tyres: ink violet (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'ns_roof': pk.make_ramp(['#10143C', '#242C64', '#444C90', '#747EB8', '#B0B0D4', '#FFDEC8']),
})
FINE = ('ns_day',)                    # ramps laid in quarter steps; the others in half steps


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


def fog_edge(T, row, spans, ramp='ns_fog', lit=8.5):
    """Fog as a thin silver edge lying on the water: spans of (from column, to column, depth in rows) above `row`, pearl on top and silver blue beneath, each tapering to one row at its ends."""
    for i, (a, b, deep) in enumerate(spans):
        u = np.clip((XX - a) / (b - a), 0, 1)
        tall = np.round(1 + (deep - 1) * np.sin(math.pi * u) * (0.5 + 0.9 * vn(XX, 0 * XX, 6.0, 11 + i)))
        on = (XX >= a) & (XX <= b) & (YY <= row) & (YY > row - tall)
        T.put(on, ramp, whole(lit - 1.6 * (YY - (row - tall + 1)), 2))


def sea(T, top, bands, ramp='ns_sea', seed=2):
    """Calm water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


def dashes(T, rows, p=0, ramp='ns_sea', swell=0.9):
    """Level dashes of light lying still on water: rows of (row, [(first column, length), ...], step). Each row swells and dims by `swell` steps once a loop, one row after the other: the sea glints."""
    for i, (y, marks, step) in enumerate(rows):
        for j, (x, long) in enumerate(marks):
            lift = swell * math.sin(2 * math.pi * p / BEATS + 1.9 * i + 2.3 * j)
            for q in range(x, x + long):
                T.dot(q, y, ramp, step + lift)


# this design's own ramps: the headlands one behind another, each cooler and paler than the one before
pk.register_ramps({
    # the near headland: violet-blue hollows (0-2), deep green (3-4), green (5-6), warm sunlit green (7-8), gold (9-10)
    'ns_cabot_near': pk.make_ramp(['#232C6A', '#22506E', '#2A7C56', '#62A844', '#B0D054', '#F6EC94']),
    # the second one
    'ns_cabot_mid': pk.make_ramp(['#38509A', '#3C6C9A', '#489288', '#7CB87C', '#BCD890', '#F2F0B8']),
    # the third one
    'ns_cabot_far': pk.make_ramp(['#6C8CCC', '#7098CC', '#80B0CA', '#A2CAC6', '#C8DED0', '#EEF2DC']),
    # the whales: deep blue-violet (0-3), wet light (5-7)
    'ns_cabot_whale': pk.make_ramp(['#181A50', '#242A68', '#30447E', '#5A6CB0', '#98AEDC', '#DCE8F8']),
    # the moose: black-brown (0-2), brown (3-5), tan of the velvet and the legs (6-8), sunlit edge (9-10)
    'ns_cabot_moose': pk.make_ramp(['#1E1230', '#3E2230', '#6C4034', '#A06E4C', '#DCAE7C', '#FFE6BC']),
})


# ---- the headlands and the road

def spread(pts, f):
    """Points moved to the version's rows."""
    return [(x, f(y)) for x, y in pts]


def mound(T, H):
    """One headland: its crest falls from the left to a nose over the sea. ribs: hand-laid ridge lines, each (its points (column, row) from the top down, the share of the ground before the next rib that
    lies in the sun, how much lighter or darker it is). A rib may start part-way down. Toward the sun a rib is lit, and the hollow behind the next one lies in violet-blue shade.
    rock: the bare foot as (first column, rows at the nose, ramp, step); its faces lean, one tone each."""
    on = poly(H['crest'] + H['foot'])
    top = np.interp(XX, *zip(*H['crest']))
    foot = np.interp(XX, *zip(*sorted(H['foot'])))
    u = XX + H['rag'] * (vn(XX, YY, 2.4, H['seed']) - 0.5) + 2.2 * (vn(0 * XX, YY, 7.0, H['seed'] + 1) - 0.5)
    left, right = np.full((N, N), -14.0), np.full((N, N), 99.0)
    sun, more = np.full((N, N), 0.5), np.zeros((N, N))
    for pts, share, up in H['ribs']:
        line = np.interp(YY, [q[1] for q in pts], [q[0] for q in pts])
        live = YY >= pts[0][1]
        here = live & (line <= u) & (line > left)
        left, sun, more = np.where(here, line, left), np.where(here, share, sun), np.where(here, up, more)
        right = np.where(live & (line > u) & (line < right), line, right)
    t = (u - left) / np.maximum(right - left, 1)
    lit, dark = H['tones']
    s = np.where(t < sun, lit + more - 1.7 * t / np.maximum(sun, 0.01), dark + 0.5 * more + 1.2 * (t - sun) / np.maximum(1 - sun, 0.01))
    s = s + H['grain'] * (vn(XX, YY * 1.2, 2.8, H['seed'] + 3) - 0.5) - H.get('fall', 0) * np.clip((YY - top) / np.maximum(foot - top, 1), 0, 1)
    s = s + 0.9 * (YY - np.round(top) < 1)
    T.put(on, H['ramp'], whole(np.clip(s, 0.5, 9.3), 1))
    x0, rows, ramp, step = H['rock']
    end = H['crest'][-1][0]
    deep = rows * np.clip((XX - x0) / max(1, end - x0), 0, 1) ** 0.7 * (0.75 + 0.5 * vn(XX, 0 * XX, 2.6, H['seed'] + 5))
    face = _hash(np.floor((XX + 0.45 * YY) / 2.3), np.floor((YY + 0.3 * XX) / 4.0), H['seed'] + 6)
    stone = on & (XX >= x0) & (YY > foot - deep)
    T.put(stone, ramp, whole(np.clip(step + 3.4 * (face - 0.5) + 1.4 * (XX > end - 3) - 1.2 * (YY > foot - 1), 0.5, 9), 1))
    return on


def surf(T, land, rows, seed):
    """The thin white line where the sea meets the rock: the first row of water under the land, broken into unlike pieces. rows: the rows it may lie in."""
    sea_ = T.name == T.index('ns_sea')
    edge = sea_ & (np.roll(land, 1, 0) | (np.roll(land, 1, 1) & np.roll(land, 2, 0))) & (YY >= rows[0]) & (YY <= rows[1])
    n = _hash(np.floor(XX / 3), YY, seed)
    T.put(edge & (n < 0.85), 'ns_white', np.where(n < 0.3, 7.0, 9.4))


def ribbon(path):
    """The road as a mask: path points (column, row, width), a brush flattened to the slant of the ground, laid along a smooth line."""
    p = np.array(path, float)
    t = np.arange(len(p))
    tt = np.linspace(0, len(p) - 1, 900)
    x, y, w = (curve(list(zip(t, p[:, i])), tt) for i in range(3))
    on = np.zeros((N, N), bool)
    for a, b, c in zip(x, y, w):
        rx, ry = max(c / 2, 0.5), max(c * 0.30, 0.5)
        on |= ((XX - a) / rx) ** 2 + ((YY - b) / ry) ** 2 <= 1.0
    return on


# ---- what is alive

# the moose, facing left: a near antler in velvet, c the far one, b coat, h its lit back, d belly in shade, n pale muzzle, p near legs, q far legs
MOOSE = {'up': ['.....a.......',
                'c.c.aaa.a....',
                '.cc.aaaa.....',
                '..cba..uuu...',
                '..bbbuuuubbh.',
                '.bbbbbbbbbbbh',
                '.bb.bbbbbbbbb',
                'nbb.bbbbbbbbb',
                'nn..dbbb.dbbb',
                '....p.q...q.p',
                '....p.q...q.p',
                '....p.q...q.p',
                '....p.q...q.p'],
         'mid': ['.......bbb...',
                 '..a.a.bbbbbh.',
                 'c.aaabbbbbbbh',
                 'cc.abbbbbbbbb',
                 '..bbbbbbbbbbb',
                 '.bbbdbbb.dbbb',
                 'nbb.p.q...q.p',
                 'nn..p.q...q.p',
                 '....p.q...q.p',
                 '....p.q...q.p'],
         'low': ['.......bbb...',
                 '......bbbbbh.',
                 '.....bbbbbbbh',
                 '....bbbbbbbbb',
                 'a.abbbbbbbbbb',
                 'aaabbbbb.dbbb',
                 '.aabp.q...q.p',
                 '.bbbp.q...q.p',
                 '.bbbp.q...q.p',
                 'nbb.p.q...q.p',
                 'nn...........']}
_M = 'ns_cabot_moose'
MOOSE_INKS = dict(a=(_M, 8.0), c=(_M, 6.4), b=(_M, 2.5), u=(_M, 3.5), h=(_M, 5.2), d=(_M, 1.2), n=(_M, 5.6), p=(_M, 7.2), q=(_M, 5.4))
# the car of our own, heading right, smaller as it goes: w cream roof, g glass, r red, l its lit nose, d shade, k tyres; 'turn': seen from its end in a bend
CAR_INKS = dict(r=('ns_red', 5.6), l=('ns_red', 7.4), d=('ns_red', 3.4), w=('ns_white', 9.0), g=('ns_roof', 2.4), k=('ns_roof', 0.6))
CAR = [(5.2, ['.wwww..', '.gwggl.', 'rrrrrrl', 'dkkdkkd'], ['.www.', '.ggg.', 'rrrrl', 'kdddk']),
       (4.1, ['.www..', '.gggl.', 'rrrrrl', 'dk.dk.'], ['.ww.', '.gg.', 'rrrl', 'k..k']),
       (3.1, ['.ww..', 'rrrrl', '.kdk.'], ['ww.', 'rrl', 'k.k']),
       (2.5, ['.dd.', 'rrrl'], ['dd', 'rr']),
       (0, ['dd.', 'rrl'], ['d.', 'rr'])]
# a pilot whale seen from high up, swimming left and away from us, so that its body lies on a slant, the tail lowest: k the wet back, h the light along its top, m where it slides under, o the paler water round it
WHALE = {'nose': ['.oo..', 'ohko.', 'omkmo', '..oo.'],
         'fore': ['.hhk.....', 'hkkkk..kk', 'okkkmmkkm', '.ooo.ooo.'],
         'back': ['....kk...', '.hhkk....', 'hkkkkkm..', 'ommmkkkkm', '..ooo.oo.'],
         'sink': ['...kk...', '.ohkkm..', '..omkkkm', '...oooo.'],
         'tail': ['kk..k.', '.kkkk.', '..kk..', '.omkoo', '..ooo.'],
         'last': ['......', 'kk.kk.', '.mkmoo', '.oooo.'],
         'slick': ['.ooo..', 'o...oo', '.ooo..']}
WHALE_INKS = dict(k=('ns_cabot_whale', 2.0), h=('ns_cabot_whale', 6.0), m=('ns_cabot_whale', 4.0))
# what a whale shows at each pose after it begins to rise: the round forehead first, then the back rolling over, then the flukes
MOMENTS = ['nose'] + ['fore'] * 4 + ['back'] * 11 + ['sink'] * 2 + ['tail'] * 3 + ['last', 'slick']
# the pod of each version, close together on one slanting path: the column and lowest row of each whale where it rises, and the pose in which it rises. One at least is always up
POD = {True: [(55, 43, 30), (51, 38, 25), (56, 31, 20), (49, 31, 14)],
       False: [(50, 44, 28), (58, 39, 22), (51, 38, 14)]}


# the road by hand: (column, row, width) in the art version's rows, from the near left edge round two bends to the second headland's nose; then its thread on the third
ROAD = ([(-4, 51, 6.4), (6, 49, 6), (15, 46.4, 5.4), (23, 42.4, 4.8), (30, 39.6, 4.4), (33.4, 36.4, 4), (30.6, 33.6, 3.6), (23, 32.8, 3.2), (15, 31.6, 3), (7.5, 29.6, 2.8), (4.6, 26.8, 2.6),
         (8.6, 24.6, 2.4), (15, 24.6, 2.2), (21, 22.8, 2), (28, 23.6, 2), (34, 24.2, 2), (39, 26.4, 2)],
        [(22, 15, 1), (28, 16.2, 1), (33, 15.8, 1), (38, 17, 1), (43, 19.4, 1)])
PLAN = {True: dict(
    sky=[(0, 0.0), (7, 1.25), (12, 3.5), (16, 6.5), (18, 8.0)], bars=[(30, 52, 5, 2, 7.0), (44, 62, 9, 2, 7.5)], horizon=17,
    bands=[(17, 7.5), (19, 6.5), (22, 5.5), (27, 4.5), (35, 3.5), (44, 2.5)],
    y=lambda y: y, tall=1.0, crests=dict(
        far=[(18, 15.6), (27, 13.6), (36, 13), (44, 14.4), (52, 16), (58, 17.4)],
        third=[(-1, 4), (10, 5), (20, 7), (30, 10), (37, 13.6), (42, 17.6), (46, 22.5)],
        second=[(-1, -6), (6, 0), (13, 5.4), (20, 9.6), (28, 15), (35, 21.4), (40, 28), (42, 33)],
        first=[(-1, 27), (8, 27.5), (16, 29), (24, 30.4), (31, 31.8), (36, 35), (39.4, 42), (41, 48), (42, 53)]),
    ribs=dict(
        third=[([(19, 6), (24, 14), (27, 25)], 0.6, 0), ([(29, 9.4), (33, 14), (40, 25)], 0.9, 0.4), ([(25, 15), (31, 25)], 0.5, -0.6)],
        second=[([(-8, -6), (-2, 12), (2, 40)], 0.6, 0.2), ([(7, 0), (10, 12), (19, 26), (23, 40)], 0.45, 0.2), ([(16, 6), (21, 14), (31, 28), (37, 40)], 0.75, 0.5), ([(2, 15), (8, 26), (12, 40)], 0.4, -0.5),
                ([(17, 17), (24, 27), (29, 40)], 0.45, -0.4)],
        first=[([(-8, 27), (-3, 44), (4, 60)], 0.5, 0), ([(9, 27), (13, 38), (25, 52), (30, 64)], 0.55, 0), ([(24, 30), (30, 39), (36, 60)], 0.95, 0.4), ([(4, 36), (10, 50), (18, 64)], 0.4, -0.5)]),
    moose=(46, 58), shelf=1.5)}
_LOW = (lambda y: 30 + (y - 17) * 0.70)


def lowered(ribs):
    return {k: [(spread(pts, _LOW), a, b) for pts, a, b in v] for k, v in ribs.items()}


PLAN[False] = dict(
    PLAN[True], sky=[(0, 0), (14, 0.75), (22, 2.0), (27, 5.0), (31, 8.0)], bars=[], horizon=30,
    bands=[(30, 7.5), (32, 6.5), (34, 5.5), (38, 4.5), (43, 3.5), (49, 2.5)],
    y=_LOW, tall=0.7, crests=dict(
        far=[(18, 29), (27, 27.8), (36, 27.2), (44, 28.2), (52, 29.4), (58, 30.4)],
        third=[(-1, 20), (10, 23), (20, 25), (30, 27), (37, 29), (42, 31), (46, 34)],
        second=[(-1, 5), (4, 11), (8, 18), (12, 24), (19, 28), (27, 30.4), (35, 34.4), (40, 38), (42, 41.2)],
        first=spread(PLAN[True]['crests']['first'], _LOW)),
    ribs=dict(lowered(PLAN[True]['ribs']), second=[([(-8, 0), (-3, 20), (2, 46)], 0.6, 0.2), ([(5, 12), (8, 24), (18, 36), (23, 46)], 0.45, 0.2), ([(12, 24), (22, 31), (31, 38), (37, 46)], 0.75, 0.5),
                                                  ([(1, 22), (7, 34), (12, 46)], 0.4, -0.5), ([(18, 32), (24, 37), (29, 46)], 0.45, -0.4)]),
    moose=(46, 60), shelf=3)


# the pond by hand: rows from its far edge to its near one, each (first column, last column) from its middle; and the patch of sky in it
POND = [(-3, 6), (-9, 9), (-13, 10), (-14, 10), (-12, 8), (-8, 3)]
SKY_IN = [None, (-7, 0), (-11, 1), (-10, -2), (-7, -4), None]


def pool(T, x, y):
    """The dark pond: a ragged far bank in shade, deep blue water and a patch of sky."""
    x, y = int(x), int(y) - 3
    T.put((YY == y - 1) & (XX >= x - 2) & (XX <= x + 5), 'ns_meadow', 3)
    for j, (a, b) in enumerate(POND):
        T.dot(x + a - 1, y + j, 'ns_meadow', 3.5)
        T.dot(x + b + 1, y + j, 'ns_meadow', 3.5)
        for q in range(a, b + 1):
            T.dot(x + q, y + j, 'ns_sea', 0.8 if j == 0 else 1.6)
        if SKY_IN[j]:
            for q in range(SKY_IN[j][0], SKY_IN[j][1] + 1):
                T.dot(x + q, y + j, 'ns_day', 3.0 if j > 1 else 1.5)


# glints on the water: (row in the art version, [(first column, length), ...], step)
GLINTS = [(21, [(52, 4), (59, 3)], 7.6), (24, [(48, 3), (56, 5)], 6.8), (26, [(50, 3), (60, 3)], 6.4), (34, [(44, 3)], 5.4), (37, [(59, 3)], 5.2), (45, [(45, 3), (56, 4)], 4.4)]


TUFTS = [(3, 62, 3.4), (12, 60, 4.0), (17, 63, 3.0), (30, 54, 5.0), (39, 53, 5.2), (60, 60, 3.6), (7, 59, 4.6)]


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    f, A = P['y'], Tones()
    sky(A, P['sky'])
    cloud_bars(A, P['bars'])
    h = P['horizon']
    sea(A, h, P['bands'])
    C = P['crests']
    far = poly(C['far'] + [(58, h + 1), (18, h + 1)])
    A.put(far, 'ns_fog', 2.5)
    fog_edge(A, h + 1, [(24, 46, 2), (44, 62, 2)])
    foot3 = spread([(46, 22.5), (38, 23.4), (28, 24), (-1, 25)], f)
    R = P['ribs']
    land3 = mound(A, dict(crest=C['third'], foot=foot3, ribs=R['third'], tones=(7.4, 3.0), grain=0.6, rag=0.6, seed=4, ramp='ns_cabot_far', rock=(32, 3.5, 'ns_granite', 6.8)))
    A.put(ribbon([(x, f(y), w) for x, y, w in ROAD[1]]), 'ns_granite', 8.5)
    foot2 = spread([(42, 33), (37, 34.6), (26, 37), (-1, 40)], f)
    land2 = mound(A, dict(crest=C['second'], foot=foot2, ribs=R['second'], tones=(7.6, 2.4), grain=1.0, rag=1.2, seed=8, ramp='ns_cabot_mid', rock=(27, 6.5 * P['tall'], 'ns_granite', 6.0)))
    foot1 = spread([(42, 53), (36, 56), (20, 60), (-1, 64)], f)
    land1 = mound(A, dict(crest=C['first'], foot=foot1, ribs=R['first'], tones=(7.6, 2.0), grain=1.3, rag=1.6, seed=12, ramp='ns_cabot_near', rock=(29, 15 * P['tall'], 'ns_granite', 5.4), fall=0.8))
    surf(A, land3, (h + 3, f(26)), 3)
    surf(A, land2, (f(27), f(37)), 5)
    surf(A, land1, (f(46), 63), 7)
    road = ribbon([(x, f(y), w) for x, y, w in ROAD[0]])
    under = np.roll(road, 1, 0) & ~road
    A.put(under & (YY > f(27)), 'ns_cabot_near', 1.5)
    A.put(road, 'ns_granite', 8.5)
    # the near shelf
    d = P['shelf']
    brink = curve([(-1, 57 + d), (10, 56 + d), (22, 53.4 + d), (34, 51 + d), (46, 49.4 + d), (65, 47.4 + d)], XX)
    e = YY - np.round(brink)
    A.put(e >= 0, 'ns_meadow', whole(np.clip(7.4 - 0.22 * e + 1.2 * (vn(XX * 0.6, YY * 1.6, 3.0, 6) - 0.5) + 0.8 * (e < 1), 2, 9), 2))
    x, y = P['moose']
    px, py = x - 9, y + 1.0
    pool(A, px, py)
    for q, r, k in TUFTS:                                 # low heath on the shelf
        for i, up in enumerate((0, 1, 0)):
            for j in range(up + 1):
                A.dot(q + i, y - 58 + r - j, 'ns_meadow', k + 1.4 * (j == up) + 0.7 * (i == 2))
    _STILL[art] = A
    return A


def whale(T, x, row, age):
    """A whale `age` poses after it began to rise: it goes left and away along its slanting path, a pixel every third pose, breathes out once, rolls and goes under, flukes last."""
    if age >= len(MOMENTS):
        return
    x, row, rows = x - age // 3, row - age // 9, WHALE[MOMENTS[age]]
    foot = row + (1 if MOMENTS[age] in ('tail', 'last') else 0)
    T.sprite(rows, x, foot, WHALE_INKS)
    sea_ = T.name == T.index('ns_sea')
    for j, line in enumerate(rows):
        for i, ch in enumerate(line):
            q, r = x + i, foot - len(rows) + 1 + j
            if ch == 'o' and 0 <= q < N and 0 <= r < N and sea_[r, q]:
                T.dot(q, r, 'ns_sea', T.step[r, q] + 1.4)
    if 2 <= age <= 7:                                     # the breath: a low soft tuft over the forehead, silver and never white
        step = [7.0, 7.6, 7.6, 7.2, 6.6, 6.0][age - 2]
        for q, up in ([(2, 0)], [(2, 0), (1, 1), (2, 1)], [(2, 0), (1, 1), (2, 1), (3, 1)], [(1, 1), (2, 1), (3, 1), (2, 2)], [(1, 1), (2, 1), (2, 2)], [(1, 1), (2, 2)])[age - 2]:
            T.dot(x + q + age // 3 - 1, row - 5 - up, 'ns_sea', step - 0.7 * (q == 1))


def drive():
    """Where the car is at each pose: {pose: (column, row, width of the road, heading)}, at pose 0 on the near stretch. It slows with distance, goes behind the second headland's nose and is gone, then comes in
    again at the near left edge: there is never a second car."""
    p = np.array(ROAD[0], float)
    t = np.arange(len(p))
    tt = np.linspace(0, len(p) - 1, 3000)
    x, y, w = (curve(list(zip(t, p[:, i])), tt) for i in range(3))
    run = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(y) * 1.6) / (w[1:] + 2.6))])
    start = float(np.interp(GO['x'], x[:900], run[:900]))
    out = {}
    for i in range(GO['poses']):
        at = start + (run[-1] - start) * i / (GO['poses'] - 1)
        j = min(int(np.searchsorted(run, at)), len(x) - 2)
        out[i] = x[j], y[j], w[j], (x[j + 1] - x[j]) / math.hypot(x[j + 1] - x[j], y[j + 1] - y[j])
    pace = (run[-1] - start) / (GO['poses'] - 1)
    for i in range(1, BEATS - GO['poses']):
        j = int(np.searchsorted(run, start - pace * i))
        if start - pace * i <= 0:
            break
        out[BEATS - i] = x[j], y[j], w[j], 1.0
    return out


GO = dict(x=19, poses=23)
DRIVE = drive()


def car(T, p, f):
    """The car at pose p, in the size of the road where it is."""
    if p not in DRIVE:
        return
    x, y, w, way = DRIVE[p]
    side, end = next((a, b) for least, a, b in CAR if w >= least)
    rows = end if abs(way) < 0.72 else side
    wide = max(len(r) for r in rows)
    A = Tones()
    A.sprite(rows, int(math.floor(x - wide / 2 + 1)), int(math.floor(f(y) + 0.5)) + (1 if w > 4 else 0), CAR_INKS, flip=way < 0)
    over(T, A, T.name != T.index('ns_sea'))            # the nose of the headland hides it: nothing of it shows over the water


HEAD = dict(dips=9, drinks=11, lifts=21, up=23)          # the poses of the moose's drink


def rings(T, x, y, p):
    """Rings from the muzzle: near and far arcs only, spreading over the pond and dying."""
    for born in (12, 15, 18):
        age = p - born
        if 0 <= age <= 6:
            half, step = 1.5 + 1.5 * age, 7.0 - 0.8 * age
            for q in range(int(-half), 1):
                if abs(q) < half * 0.75:
                    for r, k in ((-1 - (age > 2), -0.6), (1 + (age > 3), 0)):
                        xx, yy = int(x + q - age // 2), int(y + r)
                        if 0 <= xx < N and 0 <= yy < N and T.name[yy, xx] in (T.index('ns_sea'), T.index('ns_day')) and T.name[yy, xx] == T.index('ns_sea'):
                            T.dot(xx, yy, 'ns_sea', max(1.6, step + k))


def shade(p, art):
    """The steps a cloud's shadow takes from the far slopes at pose p: one soft patch, on from the left and off over the nose."""
    c = -30 + 120 * (p - 3) / 27.0
    d = XX + 0.5 * YY - c - 12 + 5 * (vn(XX, YY, 9.0, 31) - 0.5)
    s = -2.0 * ease((17 - np.abs(d)) / 13)
    return s if art else s * np.clip((YY - 28) / 6, 0, 1)


SHADED = ('ns_cabot_mid', 'ns_cabot_far')


def frame_at(p, art):
    P = PLAN[art]
    f = P['y']
    T = Tones()
    over(T, still(art))
    dashes(T, [(int(round(f(r))), m, k) for r, m, k in GLINTS], p, swell=0.7)
    for x, row, born in POD[art]:
        whale(T, x, row, (p - born) % BEATS)
    car(T, p, f)
    x, y = P['moose']
    H = HEAD
    pose = 'low' if H['drinks'] <= p < H['lifts'] else 'mid' if H['dips'] <= p < H['up'] else 'up'
    rings(T, x, y + 1, p)
    T.sprite(MOOSE[pose], x, y + (pose == 'low'), MOOSE_INKS)
    for born, q in ((21, 0), (23, 1), (25, 0)):           # drops from the muzzle
        for i in range(2):
            if p == born + i:
                T.dot(x + q - (pose == 'up' and q == 0), y - 3 + 2 * i, 'ns_day', 4.0)
    im = np.zeros((N, N, 3))
    T.lay(im, lift=shade(p, art), only=SHADED)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'trail')


if __name__ == '__main__':
    skies = {'June afternoon': [(y, pk.shade('ns_day', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
