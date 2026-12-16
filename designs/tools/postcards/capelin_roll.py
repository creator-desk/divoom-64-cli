"""capelin-roll: silver capelin roll ashore at dusk while neighbours scoop them up, for the Newfoundland and Labrador series.

The picture. Dusk, the afterglow low on the left: ink blue and violet over rose and amber, the sea lilac and steel. One great curve sweeps across the panel, the front of a wave sliding up a pebble beach,
and behind it the dark water is full of small silver fish, each slim, with a blue-green back, a bright belly and a forked tail. Foam is lilac and rose, never white, so that nothing but the fish is silver.
On the stones a netter in a yellow jacket lifts a round dip net on a long handle, a neighbour in red holds a bucket, a child points out to sea and someone in blue bends to the stones; a lantern on a flat
stone warms the pebbles. Close behind the breaker a whale lies in the water: one smooth low arch with a small hooked fin, and one soft blow.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the wave at its highest, the net just lifted full. The net swings to the bucket and empties; the wave draws back and
takes most of the fish with it, and the rest lie in a bright band on the stones, flipping over now and then; the whale rolls forward under its fin, lifts its tail and slides under. The wave comes again over the band, the
whale comes up head first and blows, the net dips in the water's edge and comes up full.

How the loop closes: every part is a function of the pose alone, and the wave, the net and the whale each end where they began.

Nothing twinkles: a fish keeps its light and only changes place or drawing, once in four poses or more, a quarter of the shoal at a time.

The face. Clock and date lie on plain dusk sky in the series' dusk pair, TEXT_DARK; the whale's blow stays under it, and nothing at x 10-54 above row 28 changes.

Helpers of its own: edge and reach (the wave's front between two hand-laid lines), swash, breaker, pebbles, shoal (where each fish is), net, lantern (its light laid as steps of nl_lamplit), whale.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'capelin-roll'
FRAMES, SPEED = 48, 200
META = {"title": "The Capelin Are In", "category": "nature",
        "description": "Silver capelin roll ashore in the waves of a Newfoundland beach at dusk, neighbours scoop them up with a net and buckets, "
                       "and a whale rolls close by. #newfoundland #capelin #pixelart"}
# the series' dusk and night pair, light on dark: a clock in pale ice and a date in house yellow
TEXT_DARK = ('#D6F4FF', '#FFD262')
TEXT_DARK_MAX_LUMA = 0.095

# The series' ramps used here: shadow .. full light, 11 steps (0-10); the nl_capelin_* ones are this picture's own.
pk.register_ramps({
    # dusk and night sky: ink blue (0-2), deep blue (3-4), steel blue (5-6), cold lilac (7-8), rose ember (9-10)
    'nl_night': pk.make_ramp(['#081434', '#10285C', '#1E4484', '#4668A8', '#8C8CC0', '#E4A8A8']),
    # ice under water, shallows over sand: deep teal (0-2), teal (3-4), turquoise (5-6), glowing aqua (7-8), pale mint (9-10)
    'nl_glow': pk.make_ramp(['#0C3A60', '#0E6484', '#1498A8', '#3CCCC4', '#90ECD8', '#E0FFF0']),
    # sea at dusk and by night: ink (0-2), night blue (3-4), steel (5-6), lilac shine (7-8), rose gold (9-10)
    'nl_sea_dusk': pk.make_ramp(['#081838', '#12305C', '#265284', '#5C7CAC', '#B4A4C4', '#FFCCA8']),
    # bare wet rock: ink violet (0-2), slate plum (3-4), warm slate (5-6), rosy stone (7-8), sunlit edge (9-10)
    'nl_rock': pk.make_ramp(['#141C40', '#30345C', '#585478', '#8C7C90', '#CCA89C', '#FFDCB4']),
    # house red: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'nl_red': pk.make_ramp(['#3C1038', '#801C3C', '#C42C38', '#F0503C', '#FF9468', '#FFDCB0']),
    # house yellow: umber (0-1), ochre (2-3), mustard (4-5), clear yellow (6-7), pale (8-10)
    'nl_yellow': pk.make_ramp(['#7C3C2C', '#BC6C20', '#EC9C1C', '#FFC830', '#FFE474', '#FFF8C8']),
    # house green: deep (0-2), bottle green (3-4), painted green (5-6), mint (7-8), sunlit (9-10)
    'nl_paint_green': pk.make_ramp(['#0C3448', '#105C58', '#1C8C68', '#54B87C', '#A8DC9C', '#F4F8C8']),
    # house blue: navy (0-2), royal (3-4), clear blue (5-6), sky blue (7-8), sunlit (9-10)
    'nl_blue': pk.make_ramp(['#142058', '#20408C', '#2C6CC4', '#5CA0E0', '#A8D0F0', '#F4F4E4']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'nl_white': pk.make_ramp(['#4C74B0', '#80A4D0', '#B4CCE4', '#DCE6EE', '#FCF0E0', '#FFFCF0']),
    # weathered wood, stages and wharves: plum (0-2), silver brown (3-5), driftwood (6-7), sunlit (8-10)
    'nl_wood': pk.make_ramp(['#281C44', '#54405C', '#846870', '#B4948C', '#E4C4A8', '#FFECCC']),
    # roofs, tar paper, iron and dark boots: ink (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'nl_roof': pk.make_ramp(['#0E1434', '#202C54', '#3C4C78', '#6C7CA0', '#ACACBC', '#FFDCBC']),
    # lamplight and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'nl_lamp': pk.make_ramp(['#341A50', '#843450', '#D46038', '#FFA438', '#FFD468', '#FFF6CC']),
    # ground, boards and walls near a lamp at night: night blue (0-2), plum (3-4), rose brown (5-6), amber (7-8), cream (9-10)
    'nl_lamplit': pk.make_ramp(['#101C48', '#343060', '#704468', '#B86C58', '#F4AC5C', '#FFE8A8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'nl_skin': pk.make_ramp(['#3C1C2C', '#6C3830', '#A45C40', '#D88C60', '#F8BC90', '#FFE4C8']),
    # plain warm cloth, sweaters and oilskin: plum (0-1), rust (2-4), orange ochre (5-6), oat (7-8), cream (9-10)
    'nl_wool': pk.make_ramp(['#3C1C40', '#7C3844', '#C06040', '#E8944C', '#F4CC8C', '#FFF4DC']),
    # plain cool cloth, denim and jackets: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'nl_denim': pk.make_ramp(['#101838', '#1C305C', '#34588C', '#6890B8', '#B0CCDC', '#FCF4E4']),
    # the afterglow under a dusk sky, taking over from nl_night at step 4.75: violet-blue (0-1), violet (2-3), rose (4-5), coral (6), amber (7-8), pale gold (9-10)
    'nl_capelin_glow': pk.make_ramp(['#48589C', '#7C6CB0', '#C080AC', '#F09890', '#FFB870', '#FFE09C']),
    # capelin: blue-green back (0-3), silver side (4-7), bright belly (8-10)
    'nl_capelin_fish': pk.make_ramp(['#0E3C58', '#1C6478', '#4C9CA8', '#A4CCD8', '#E0F0F0', '#FFFFF4']),
    # foam at dusk, duller than any fish: steel violet (0-2), violet (3-4), lilac (5-6), rose (7-8), rose cream (9-10)
    'nl_capelin_foam': pk.make_ramp(['#34487C', '#5C68A4', '#8C88BC', '#BCA4C8', '#E4BCC4', '#FCDCC8']),
})
FINE = ('nl_night', 'nl_capelin_glow')          # ramps laid in quarter steps; the others in half steps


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


def trace(pts, ease_=True):
    """The pixels of a thin line through (x, row) points, once each and in order, with no doubled corners."""
    P = np.array(pts, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.linspace(0, at[-1], int(at[-1] * 12) + 2)
    f = curve if ease_ else lambda p, q: np.interp(q, [i for i, _ in p], [j for _, j in p])
    xs, ys = f(list(zip(at, P[:, 0])), s), f(list(zip(at, P[:, 1])), s)
    out = []
    for q in zip(np.floor(xs + 0.5).astype(int).tolist(), np.floor(ys + 0.5).astype(int).tolist()):
        if not out or out[-1] != q:
            out.append(q)
            while len(out) > 2 and abs(out[-1][0] - out[-3][0]) == 1 and abs(out[-1][1] - out[-3][1]) == 1:
                out.pop(-2)
    return out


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


# ---- the place, one plan for each version

PLAN = {
    True: dict(
        sky=[(0, 2.0), (4, 3.25), (8, 4.75)], glow=[(8, 0.0), (11, 2.0), (14, 4.5), (16, 6.5), (18, 8.5)], horizon=18,
        coast=[(33, 18), (39, 16.6), (45, 15), (50, 12.6), (55, 11.8), (60, 9.6), (64, 8.8)],
        sea=[(19, 9.4), (20, 8.4), (22, 7.4), (24, 6.8), (27, 6.0), (30, 5.2)],
        breaker=[(0, 31.5), (12, 32), (24, 31), (38, 28.6), (50, 26.4), (63, 25)],
        high=[(0, 47), (10, 51.5), (22, 54), (34, 52), (44, 46.4), (54, 40), (63, 36)], low=[(0, 40), (12, 42.6), (24, 43.6), (36, 41.4), (46, 37.4), (55, 33.8), (63, 31.6)],
        heads=[(-1, 0, 5, 2.4), (7, 0.4, 4.2, 2), (14, 0, 5, 2.6), (21, 0.6, 3.6, 1.8), (27, 0.2, 4.4, 2.3), (34, 0, 3.4, 1.6), (40, 0, 3.2, 1.3), (58, 0, 4, 1.4), (64, 0.5, 3.6, 2)], whale=(3, 28)),
    False: dict(
        sky=[(0, 2.25), (12, 3.5), (24, 4.75)], glow=[(24, 0.0), (26, 1.75), (28, 4.5), (30, 8.5)], horizon=30,
        coast=[(40, 30), (46, 28.8), (52, 27.6), (56, 25.4), (60, 24.6), (64, 22.6)],
        sea=[(31, 9.4), (32, 8.2), (34, 7.2), (36, 6.4), (39, 5.4)],
        breaker=[(0, 40.5), (12, 41), (24, 40), (38, 38), (50, 36.2), (63, 35)],
        high=[(0, 52), (10, 55.6), (22, 57.4), (34, 55.6), (44, 51), (54, 46), (63, 42.6)], low=[(0, 46.6), (12, 48.6), (24, 49.4), (36, 47.6), (46, 44.4), (55, 41.4), (63, 39.4)],
        heads=[(-1, 0, 5, 2.2), (7, 0.4, 4, 1.8), (13, 0, 4.6, 2.2), (20, 0.4, 3.4, 1.6), (26, 0, 4, 2), (32, 0, 3, 1.3), (39, 0, 3.2, 1.2), (57, 0, 4, 1.3), (63, 0.4, 3.6, 1.7)], whale=(2, 38)),
}


def reach(p):
    """How far the wave is up the beach at pose p: 1 at its highest (frame 0), 0 drawn back."""
    p = p % BEATS
    if p < 2:
        return 1.0
    if p < 15:
        return 1 - float(ease((p - 1) / 14 * 0.86 + 0.07) - ease(0.07)) / float(ease(0.93) - ease(0.07))
    if p < 18:
        return 0.0
    return float(min(1.0, ease((p - 17) / 13 * 0.86 + 0.07) / ease(0.93)) - 0.02 * (p == 18))


def edge(P, r):
    """The row of the wave's front in every column when it is up the beach by r."""
    x = np.arange(N, dtype=float)
    lo, hi = curve(P['low'], x), curve(P['high'], x)
    return np.round(lo + (hi - lo) * r)


def pebbles(T, top, seed=4):
    """A beach of wet rounded stones from the rows `top` down: small and close far up, larger near us, each a few flat tones with a lit upper left edge and a dark foot."""
    T.put(YY >= top, 'nl_rock', 0.6)
    y, j = 24.0, 0
    while y < N + 4:
        big = 1.0 + 2.0 * np.clip((y - 36) / 26, 0, 1)
        x, i = -3 + 2.3 * big * _hash(float(j), 1.0, seed), 0
        while x < N + 5:
            a, b, c = (float(_hash(float(i), float(j), seed + q)) for q in (2, 3, 4))
            rx, ry = big * (0.95 + 0.5 * a), big * (0.78 + 0.22 * b)
            cy = y + 1.1 * (b - 0.5) * big
            u, v = (XX - x - 0.3 * a) / rx, (YY - cy) / ry
            on = (np.abs(u) ** 2.3 + np.abs(v) ** 2.3 <= 1.0) & (YY >= top)
            ramp, step = ('nl_wool', 1.2 + 1.2 * b) if c > 0.85 else ('nl_roof', 2.2 + 1.2 * b) if c > 0.66 else ('nl_rock', 2.0 + 1.6 * a)
            lit = -0.5 * u - 0.9 * v
            T.put(on, ramp, whole(step + np.where(lit > 0.62, 1.8, 0) - np.where(lit < -0.5, 1.0, 0), 2))
            x += 1.95 * rx
            i += 1
        y += 1.55 * big
        j += 1


_STILL = {}


def still(art):
    """What never moves: sky, far shore, open sea and the whole beach."""
    if art in _STILL:
        return _STILL[art]
    P, T = PLAN[art], Tones()
    T.put(YY < N, 'nl_night', whole(np.interp(YY, *zip(*P['sky'])), 4))
    a, b = P['glow'][0][0], P['glow'][-1][0]
    lean = 1.5 * ease((XX - 16) / 40)                                   # the glow is strongest on the left, where the sun went down
    T.put((YY >= a + 1) & (YY <= b), 'nl_capelin_glow', whole(np.clip(np.interp(YY, *zip(*P['glow'])) - lean, 0, 10), 4))
    c = np.round(curve(P['coast'], XX))
    T.put((XX >= P['coast'][0][0]) & (YY >= c) & (YY <= P['horizon']), 'nl_sea_dusk', whole(3.6 + 1.0 * (YY == P['horizon']) + 0.8 * (YY == c), 2))
    s = np.full((N, N), P['sea'][0][1])
    for row, step in P['sea'][1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, 2) > 0.55), step, s)
    T.put(YY > P['horizon'], 'nl_sea_dusk', s)
    pebbles(T, np.round(curve(P['low'], XX)) - 2)
    _STILL[art] = T
    return T


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


# ---- the water's edge

def breaker(T, P, p):
    """The small wave breaking behind the swash: rolling white water in unlike heads over a dark face, its right end still unbroken."""
    b = np.round(curve(P['breaker'], XX))
    d = YY - b
    T.put((d >= 0) & (d < 5), 'nl_sea_dusk', whole(3.0 + 0.6 * (d == 4), 2))
    T.put((d >= 1) & (d < 3) & (vn(XX, 0 * XX, 7.0, 5) > 0.3), 'nl_glow', 2.4)
    T.put(d == 0, 'nl_sea_dusk', 8.0)
    for x, up, rx, ry in P['heads']:
        y = float(curve(P['breaker'], x)) - up + 0.6
        u, v = (XX - x) / rx, (YY - y) / ry
        on = u * u + v * v <= 1
        T.put(on, 'nl_capelin_foam', whole(5.2 - 2.6 * v - 0.8 * u, 1))
    T.put((d == 5) & (vn(XX + 2 * (p // 4), 0 * XX, 4.0, 7) > 0.5), 'nl_capelin_foam', 3.0)


def swash(T, P, p):
    """The sheet of water sliding on the pebbles: a white front, a deep blue band behind it for the fish, a lace of old foam, steel water beyond."""
    e = edge(P, reach(p))[None, :].repeat(N, 0)
    b = np.round(curve(P['breaker'], XX))
    u = e - YY                                                          # rows behind the front
    wet = (u >= 0) & (YY > b + 4)
    s = np.where(u < 11, 3.4, np.where(u < 13, 4.0, 4.6))
    T.put(wet, 'nl_sea_dusk', s)
    lace = 12 + np.round(2.4 * vn(XX, 0 * XX, 9.0, 21))
    if P is PLAN[True]:
        T.put(wet & (np.abs(u - lace) < 1) & (vn(XX, u, 4.0, 23) > 0.38), 'nl_capelin_foam', 3.0)
    front = 1 + (vn(XX, 0 * XX, 4.0, 31) > 0.5)
    T.put(wet & (u <= front), 'nl_capelin_foam', whole(8.0 - 1.8 * u, 2))
    T.put((u == -1), 'nl_rock', 0.6)                                    # the dark wet line ahead of the foam


# ---- the capelin, drawn by hand: b back, w belly, s silver side, e eye, t tail

FISH = {'level': ['.ebb.t', 'wwwwwt', '.sss.t'],
       'arch': ['.ebb..', 'wwwwb.', '.ss.wt', '....tt'],
       'up': ['....be', '..bbww', '.bwws.', 'tws...', 'tt....'],
       'down': ['eb....', 'wwbb..', '.swwb.', '...swt', '....tt']}
FISH_INKS = {'b': ('nl_capelin_fish', 3.8), 'w': ('nl_capelin_fish', 9.0), 's': ('nl_capelin_fish', 5.4), 'e': ('nl_capelin_fish', 0.6), 't': ('nl_capelin_fish', 6.2)}
DEEP_INKS = {'b': ('nl_capelin_fish', 2.0), 'w': ('nl_capelin_fish', 4.6), 's': ('nl_capelin_fish', 4.0), 'e': ('nl_capelin_fish', 2.0), 't': ('nl_capelin_fish', 3.0)}

# the fish in the wave's lip: (column, rows behind the front, pose, facing right); they go back with the wave. Those under DEPTH rows back are still under water, dim and blue.
LIP = {
    True: [(18, 9, 'level', 0), (-1, 9, 'up', 0), (48, 9, 'level', 0), (56, 8, 'arch', 1), (10, 9, 'down', 0), (26, 9, 'arch', 0), (41, 9, 'down', 1), (33, 15, 'arch', 0)],
    False: [(6, 8, 'down', 1), (18, 9, 'level', 1), (26, 9, 'up', 1), (41, 7, 'arch', 1), (57, 7, 'up', 0)]}
DEPTH = 11
# the fish the wave leaves lying on the stones until it comes again
LEFT = {
    True: [(50, 2, 'level', 0), (6, 2, 'up', 0), (1, 3, 'up', 0), (19, 2, 'up', 1), (26, 3, 'up', 1), (11, 2, 'arch', 0), (42, 2, 'up', 0)],
    False: [(-2, 2, 'down', 0), (9, 2, 'level', 0), (17, 2, 'up', 0), (25, 2, 'down', 0), (49, 2, 'level', 1)]}


def fish(T, x, foot, pose, flip, ink=FISH_INKS):
    rows = FISH[pose]
    T.sprite(rows, x, foot, ink, flip=bool(flip))


def shoal(P, art, p):
    """Where every capelin is at pose p, (column, foot row, drawing, flip, inks): those in the lip hop after the wave once in four poses, a quarter of them at a time; those left on the stones lie
    still and flip over now and then."""
    out = []
    top = np.round(curve(P['breaker'], np.arange(N, dtype=float)))
    for i, (x, back, pose, flip) in enumerate(LIP[art]):
        q = p - (p - i) % 4
        e = edge(P, reach(q))
        m = min(N - 1, x + 3)
        row = int(e[m]) - min(back, int(e[m] - top[m]) - (7 if back > DEPTH else 8))
        turn = {'level': 'arch', 'up': 'level', 'down': 'level', 'arch': 'level'}[pose] if (q // 4 + i) % 4 == 2 else pose
        out.append((x, row, turn, flip, DEEP_INKS if back > DEPTH else FISH_INKS))
    e = edge(P, 1.0)
    for i, (x, back, pose, flip) in enumerate(LEFT[art]):
        wag = 5 < p < 26 and (p + 5 * i) % 16 in (4, 5, 6, 7)
        out.append((x, int(e[min(N - 1, x + 3)]) - back, ('arch' if pose != 'arch' else 'level') if wag else pose, flip, FISH_INKS))
    return out


# ---- the whale

# the back by pose of the loop: (column of its head, length, height, how far back the fin stands or None). It comes up head first, rolls forward so that the fin travels along it, and is followed by the tail.
BACK = {26: (1, 13, 3, None), 27: (1, 17, 4, None), 28: (1, 21, 4, None), 29: (1, 25, 5, 0.64), 30: (1, 27, 5, 0.67), 31: (1, 27, 5, 0.67), 0: (1, 27, 5, 0.67), 1: (1, 27, 5, 0.64), 2: (1, 27, 5, 0.6), 3: (2, 25, 5, 0.55),
        4: (3, 23, 5, 0.5), 5: (4, 21, 4, 0.45), 6: (5, 18, 4, 0.4), 7: (6, 15, 3, 0.36)}
# how far in from the head and from the tail end each row of the arch begins, as shares of its length, from the water up
ARCH = {3: ((0, 0.12, 0.28), (0, 0.17, 0.38)), 4: ((0, 0.07, 0.17, 0.31), (0, 0.11, 0.24, 0.41)), 5: ((0, 0.05, 0.12, 0.22, 0.35), (0, 0.08, 0.18, 0.3, 0.45))}
FIN = {True: ['..kk', '.kk.', 'kkk.'], False: ['.kk', 'kk.']}
# the tail: two unlike flukes with a notch between them
TAIL = {'half': ['kk.....kk', '.kkk.kkk.', '...kkk...', '...kkk...'], 'up': ['kk.....kk', 'kkkk.kkk.', '.kkkkkkk.', '...kkk...', '...kkk...', '..kkkk...'], 'tip': ['kkk...kkk', '.kkk.kkk.', '..kkkkk..', '...kkk...']}
FLUKES = {8: 'half', 9: 'up', 10: 'up', 11: 'up', 12: 'up', 13: 'tip'}
# its breath, by pose: (drawing, column and rows up from the blowhole): it widens steadily from a narrow foot and leans, then drifts off and thins
BREATH = {26: (['.rq', '.s.', '.s.'], 1, -1, 0), 27: (['.rr.q.', 'rssrrq', '.rssr.', '..ss..', '..s...'], -1, 0, 0), 28: (['..rq.q..', '.rssrrq.', 'qrrssrq.', '..rssr..', '...ss...', '..ss....', '..s.....'], -1, 0, 0),
          29: (['...rq.q..', '.qrssrq..', 'qrrrssrrq', '.rrssrr.q', '..rssrq..', '..ssr....', '..ss.....', '..s......'], -1, 0, 0), 31: (['...rrq.q.', '.qrssrrq.', 'qrrsssrrq', '.qrrssr.q', '..rrsrq..', '..rsr....', '..rs.....', '..r......'], -1, 0, 0.2),
          2: (['..qr.rqq.', '.qrrsrrq.', 'q.rrsrr.q', '..qrrrq..', '...rrq...'], -1, 2, 0.7), 3: (['...qr.qq..', '.qrrqrrq.q', '..qrrrq.q.', '....qrq...'], 0, 3, 1.3), 4: (['..qq..qq..', '.q.qqq..q.', '....qq.q..'], 1, 4, 2.0)}
BREATH[30] = BREATH[29]
BREATH[0] = BREATH[1] = BREATH[31]


def whale(T, P, art, p):
    """A humpback close behind the breaker: one smooth low arch, a small hooked fin that travels along it as the whale rolls, and the tail, which lifts and slides under."""
    x0, foot = P['whale']
    size = 1.0 if art else 0.8
    ink = {'k': ('nl_roof', 0.8), 'r': ('nl_capelin_foam', 3.4)}
    lines = []
    if p in BACK:
        head, long, high, fin = BACK[p]
        head, long, high = x0 + int(round(head * size)), int(round(long * size)), high if art or high < 5 else high - 1
        tall = {}
        for j, (front, rear) in enumerate(zip(*ARCH[high])):
            for q in range(head + int(round(front * long)), head + long - int(round(rear * long))):
                T.dot(q, foot - j, 'nl_roof', 0.8)
                tall[q] = j
        for q in tall:                                                  # the last light along the top, on the side of the afterglow, a row inside the outline
            if tall[q] > 1 and q < head + 0.55 * long:
                T.dot(q, foot - tall[q] + 1, *ink['r'])
        if fin is not None:
            q = head + int(round(fin * long))
            T.sprite(FIN[art and high > 4], q - 1, foot - tall[q] - (0 if art and high > 4 else 1), ink)
        lines = [(head - 3, 0, 3), (head + long, 0, 4), (head + 1, 1, 5), (head + long // 2, 1, 6), (head + long - 3, 1, 3)]
    elif p in FLUKES:
        rows = TAIL[FLUKES[p]]
        T.sprite(rows, x0 + int(round(8 * size)), foot, ink)
        m = x0 + int(round(8 * size)) + 4
        lines = [(m - 7, 0, 4), (m + 3, 0, 5), (m - 4, 1, 3), (m + 1, 1, 4)]
    elif p in (14, 15, 16):                                             # the smooth patch it leaves
        m = x0 + int(round(8 * size)) + 4
        lines = [(m - 5, 0, 4), (m + 1, 0, 5)][:17 - p]
    for q, j, long in lines:
        for i in range(long):
            T.dot(int(round(q)) + i, foot + j, 'nl_sea_dusk', 8.4)
    if p in BREATH:
        rows, dx, up, fade = BREATH[p]
        T.sprite(rows, x0 + (2 if art else 1) + dx, foot - 3 - up, inks('nl_white', light=-2.0 - fade))


# ---- people: h hair, s skin, c coat, d its shade, t trousers, u far leg, b boot, k far boot

PEOPLE = {
    True: {'net': ['..hhh.', '..shh.', '..ss..', '.cccd.', '.ccccd', '.ccccd', '.ccccd', '..cccd', '..ttuu', '.bb.kk', '.bb.kk', 'bbb.kkk'],
           'carry': ['.hhh.', '.hsh.', '..s..', '.cccd', 'cccccd', 'c.cccd', 's.cccd', '..cccd', '..ttuu', '..bbkk', '..bbkk', '.bbbkk'],
           'child': ['.hh..', '.hs..', '.ccd.', 'ccccd', '.cccd', '.ttu.', '.bbk.', '.bbkk'],
           'kneel': ['...hh..', '..shh..', '..ccc..', '.ccccd.', 'c.cccd.', 's..ttuu', '...bbkk']},
    False: {'net': ['..hh.', '..sh.', '.ccd.', '.cccd', '.cccd', '.cccd', '..tu.', '.bbkk', '.bbkk'],
            'carry': ['.hh.', '.sh.', '.ccd', 'cccd', 'cccd', 's.cd', '.ttu', '.bbk', '.bbk'],
            'child': ['.hh.', '.hs.', '.ccd', '.ccd', '.ccd', '.tu.', '.bk.'],
            'kneel': ['..hh..', '..sh..', '.cccd.', 'c.ccd.', 's.ttuu', '..bbkk']}}
LOOKS = {'net': dict(h=('nl_roof', 0.8), s=('nl_skin', 8.0), c=('nl_yellow', 6.4), d=('nl_yellow', 4.0), t=('nl_denim', 5.0), u=('nl_denim', 3.6), b=('nl_paint_green', 5.0), k=('nl_paint_green', 3.4)),
         'carry': dict(h=('nl_wool', 2.8), s=('nl_skin', 8.6), c=('nl_red', 6.0), d=('nl_red', 4.0), t=('nl_denim', 5.6), u=('nl_denim', 4.0), b=('nl_yellow', 5.0), k=('nl_yellow', 3.0)),
         'child': dict(h=('nl_roof', 0.6), s=('nl_skin', 5.4), c=('nl_paint_green', 7.0), d=('nl_paint_green', 5.0), t=('nl_denim', 6.0), u=('nl_denim', 4.4), b=('nl_red', 5.6), k=('nl_red', 4.0)),
         'kneel': dict(h=('nl_wool', 1.6), s=('nl_skin', 8.0), c=('nl_blue', 6.4), d=('nl_blue', 4.6), t=('nl_wood', 4.0), u=('nl_wood', 3.0), b=('nl_roof', 5.0), k=('nl_roof', 3.6))}
WHERE = {True: dict(net=(46, 56), carry=(56, 58), child=(4, 62), kneel=(13, 63), lamp=(36, 62), bucket=(41, 60)),
         False: dict(net=(45, 59), carry=(54, 61), child=(3, 63), kneel=(11, 63), lamp=(30, 63), bucket=(40, 62))}
# the net: pose of the loop: (its hoop's middle, as columns and rows from the netter's feet); full while FULL, in the water while DIP
NET = {0: (-11, -16), 3: (-10, -14), 4: (-8, -10), 5: (-6, -6), 10: (-6, -7), 11: (-7, -10), 12: (-9, -13), 23: (-10, -10), 24: (-11, -8), 26: (-12, -7), 30: (-12, -10), 31: (-11, -14)}
FULL, DIP = (30, 31, 0, 1, 2, 3, 4, 5, 6, 7), (26, 27, 28, 29)
# the bag under the hoop: full, with its fish lying on one slant, and empty
HAUL = {True: ['mwwbswm', 'mbwwbsm', 'msbwwbm', 'mwsbwwm', '.mwsbm.', '..mmm..'], False: ['mwwbm', 'mbbsm', 'mswwm', '.mmm.']}
MESH = {True: ['n.n.n.n', '.n.n.n.', 'n.n.n.n', '..n.n..'], False: ['n.n.n', '.n.n.', '..n..']}
BUCKET = {True: ['wsws.', 'rrrrr', 'mmmnn', 'mmmnn', '.mnn.'], False: ['sws.', 'rrrr', 'mmnn', 'mmnn']}
BUCKET_INKS = dict(w=('nl_capelin_fish', 9.0), s=('nl_capelin_fish', 5.0), r=('nl_white', 5.6), m=('nl_blue', 5.4), n=('nl_blue', 3.4))


def net(T, art, p):
    """A round dip net on a long pale handle: a hoop seen from a little above and the bag under it, heavy and silver when it comes up full."""
    x, foot = WHERE[art]['net']
    dx, dy = NET[max(q for q in NET if q <= p)]
    if not art:
        dx, dy = dx + 1, dy + (0 if p in DIP else 3)
    cx, cy = x + dx, foot + dy
    hx, hy = x - 1, foot - (6 if art else 4) + int(round((dy + 8) * 0.25))
    r = 3 if art else 2
    for a, b in trace([(hx, hy), (cx + r, cy)], False):
        T.dot(a, b, 'nl_wood', 8.4)
    full, wet = p in FULL, p in DIP
    if not wet:
        rows = (HAUL if full else MESH)[art]
        T.sprite(rows, cx - r, cy + len(rows), dict(FISH_INKS, m=('nl_capelin_fish', 1.6), n=('nl_capelin_fish', 4.0)))
    for i in range(-r, r + 1):                                          # the hoop
        T.dot(cx + i, cy - (abs(i) < r), 'nl_yellow', 7.0)
        if abs(i) < r:
            T.dot(cx + i, cy, 'nl_capelin_fish', (9.0 if i % 2 else 5.0) if full else 1.0)
    c = LOOKS['net']['d']                                               # the arms reach along the handle
    for a, b in trace([(x + 2, foot - (8 if art else 6)), (hx, hy)], False):
        T.dot(a, b, *c)
    T.dot(hx, hy, 'nl_skin', 8.0)


def lantern(T, art):
    """A lantern on a flat stone, and the warm light it lays on the stones round it."""
    x, foot = WHERE[art]['lamp']
    far = np.hypot(XX - x - 1, (YY - foot + 1) * 1.5)
    near = (far < 13) & (T.name != T.index('nl_capelin_foam'))
    for n in ('nl_rock', 'nl_roof', 'nl_wool'):
        on = near & (T.name == T.index(n))
        T.put(on, 'nl_lamplit', whole(np.clip(T.step * 0.75 + 0.6 + 4.4 * np.clip(1 - far / 13, 0, 1) ** 1.2, 0, 8.6), 2))
    T.sprite(['.kk.', 'kllk', '.ll.', '.lm.', 'kkkk', 'nnnnnn'], x, foot, dict(k=('nl_roof', 2.0), l=('nl_lamp', 9.2), m=('nl_lamp', 7.4), n=('nl_lamplit', 7.0)))


def people(T, art, p):
    W = WHERE[art]
    bx, by = W['bucket']
    T.sprite(BUCKET[art], bx, by, BUCKET_INKS)
    for who in ('carry', 'net', 'child', 'kneel'):
        x, foot = W[who]
        T.sprite(PEOPLE[art][who], x, foot, LOOKS[who], flip=False)
    x, foot = W['carry']                                                # the bucket in the carrier's hand
    T.sprite(BUCKET[art], x - (3 if art else 2), foot - 1 , BUCKET_INKS)
    x, foot = W['child']                                                # the child's arm, pointing out to sea
    top = foot - (5 if art else 4)
    for i in range(3):
        T.dot(x + (4 if art else 3) + i, top - i, *(LOOKS['child']['c'] if i < 2 else LOOKS['child']['s']))
    net(T, art, p)


def frame_at(p, art):
    P, T = PLAN[art], Tones()
    over(T, still(art))
    whale(T, P, art, p)
    breaker(T, P, p)
    swash(T, P, p)
    lantern(T, art)
    for one in shoal(P, art, p):
        fish(T, *one)
    people(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'capelin')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('nl_night', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)
