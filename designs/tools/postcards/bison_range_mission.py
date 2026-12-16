"""bison-range-mission: bison on gold grass below the sharp wall of the Mission Mountains, a small lake, and a meadowlark singing on the fence: the Montana series on a 64x64 LED panel.

The wall is the hero: a hand-set crest of unequal peaks, sunlit on the left faces and blue-violet on the right, its gullies holding broken streaks of old snow, standing straight up from a flat gold valley over a ragged foot of hazy forest. The lake
turns the same wall over in short level cells. Five grown bison graze, stand and lie on the grass with one rusty calf. The art fills the upper half with the wall; the face keeps tall peaks at the sides and low ones under the date.

One story per loop: the lark on the post lifts its head and sings twice; the calf trots to its mother, who raises her head to it, and trots back; one soft wave of wind crosses the grass from left to right; the lake sways a pixel and returns.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bison-range-mission'
FRAMES, SPEED = 48, 200
META = {"title": "Mission Mountains", "category": "nature",
        "description": "Bison graze gold grass below the sharp, snow-streaked Mission Mountains in Montana, a small lake holding their reflection, while a western meadowlark sings on the fence. "
                       "#montana #bison #pixelart"}
# the series' dark pair, for pale skies: a clock in deep mountain blue and a date in dark rust
TEXT = ('#08244A', '#561804')
SAFE = {'mt_day': 1.7}                                                  # the lowest step of the sky that may lie behind the text

# The series' ramps used here, then this picture's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # huge clear day: strong blue (0-2), azure (3-4), pale blue (5-6), pearl (7), apricot haze over the horizon (8-10)
    'mt_day': pk.make_ramp(['#2C7CDC', '#4C9EEC', '#7CC0F6', '#BEDCF4', '#FBDCC2', '#FFC890']),
    # snow, spray and falling water: blue shade (0-2), ice blue (3-5), cool white (6-7), warm white (8-10)
    'mt_snow': pk.make_ramp(['#3C68B8', '#6C9CDC', '#A6CCF0', '#DAEAF6', '#FFF6E2', '#FFFFFA']),
    # wheat, hay and dry grass: plum (0-1), copper (2-3), amber gold (4-5), gold (6-7), straw (8-10)
    'mt_wheat': pk.make_ramp(['#5E3058', '#A85A4C', '#E49440', '#FCC354', '#FFE28C', '#FFF8D2']),
    # alpine meadow: blue-green shade (0-1), green (2-4), fresh green (5-6), sunlit lime (7-8), pale gold green (9-10)
    'mt_meadow': pk.make_ramp(['#0C4858', '#14744E', '#3CA44A', '#84CC50', '#CCE86E', '#FAFABA']),
    # yellow flowers, butter cloth, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mt_butter': pk.make_ramp(['#6C2E50', '#BE6444', '#F4A238', '#FFD04C', '#FFEA94', '#FFFBDC']),
    # brown fur: bison, marmots, bark, brown hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mt_bison': pk.make_ramp(['#1E0E30', '#4E2434', '#844034', '#BC6A42', '#EEAA70', '#FFE8C6']),
    # the mountain wall: deep blue violet (0-1), blue violet (2-3), mauve (4-5), rose stone (6-7), warm cream (8-10)
    'mt_mission_rock': pk.make_ramp(['#1C2468', '#36449A', '#6A68B8', '#B48CB4', '#F2B89E', '#FFE6C2']),
    # the little lake, holding wall and sky: navy (0-1), blue (2-4), periwinkle (5-6), lilac rose (7-8), pale shine (9-10)
    'mt_mission_lake': pk.make_ramp(['#10245E', '#1E4890', '#3C78C4', '#8CA4E0', '#E0C4DC', '#FFF0DC']),
    # a young bison's coat: plum (0-1), deep rust (2-4), rusty orange (5-6), apricot (7-8), cream (9-10)
    'mt_mission_calf': pk.make_ramp(['#4A1834', '#8C2C2C', '#CC5028', '#F0843C', '#FFBC78', '#FFE8C0']),
    # dark forest on the range's lower slopes, in morning haze: ink blue (0-1), deep blue green (2-4), blue green (5-7), pale (8-10)
    'mt_mission_wood': pk.make_ramp(['#14245C', '#1C3C70', '#2A5C80', '#4C8890', '#8CB8A4', '#DCE8C4']),
    # old fence wood, warm silver: ink violet (0-1), slate brown (2-3), driftwood (4-5), silver (6-7), sunlit (8-10)
    'mt_mission_rail': pk.make_ramp(['#2C2048', '#5A4660', '#90786E', '#C4AC94', '#EAD8B8', '#FFF6DC']),
})
FINE = ('mt_day',)                                                       # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.80, -0.60)                  # toward the sun on the panel (right, down): on the left, off the panel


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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def sky(T, stops, glow=None, ramp='mt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the mountain wall

def wall(T, P, light=0.0, seed=4):
    """The range: one skyline laid by hand, then ribs and gullies, each a line that starts at the crest or part-way down and runs to the foot. Between a gully and the next rib the rock faces the morning sun, between a rib and the next gully it is in blue shade.
    Lines are (kind, column where it starts, where it starts as a share of the way from crest to foot, column at the foot); snow is (gully, from, to, how wide), in shares of the way down."""
    foot = P['foot']
    crest = np.round(np.interp(XX, *zip(*P['crest'])))
    top = crest.min()
    on = (YY >= crest) & (YY <= foot)
    share = np.clip((YY - crest) / np.maximum(foot - crest, 1), 0, 1)
    ledge = np.floor((YY + 0.35 * XX) / 3.4)
    s = np.full((N, N), 2.4)
    near = np.full((N, N), -99.0)
    at = []
    for k, (kind, x0, a, x1) in enumerate(P['lines']):
        after = P['lines'][min(k + 1, len(P['lines']) - 1)]
        if kind == 'g' and a and after[2] and after[0] == 'r':          # a face that opens part-way down starts as a point
            x0, a = after[1] - 0.8, after[2]
        y0 = float(np.interp(x0, *zip(*P['crest']))) if a == 0 else top + a * (foot - top)
        u = np.clip((YY - y0) / (foot - y0), 0, 1)
        x = np.floor(x0 + (x1 - x0) * u + 1.9 * (_hash(ledge * 1.0, 3.0 + k, seed) - 0.5) * (u > 0.06) + 0.5)
        at.append((x, y0))
        here = ((YY >= y0) | (a == 0)) & (XX >= x) & (x >= near)
        near = np.where(here, x, near)
        s = np.where(here, P['tones'][k], s)
    slab = _hash(np.floor((XX + 0.3 * YY) / 3.2), np.floor((YY - 0.5 * XX) / 4.6), seed)
    s = s + np.select([slab > 0.80, slab < 0.18], [0.7, -0.8], 0.0) - 0.9 * ease((share - 0.45) / 0.55) * (s > 4)
    rim = on & (YY == crest) & (s > 4)
    T.put(on, 'mt_mission_rock', whole(np.clip(s + 0.9 * rim + light, 0, 10), 2))
    for k, a, b, w in P['snow']:
        x, y0 = at[k]
        run = (YY - y0) / (foot - y0)
        wide = np.round(w * (1.0 - 0.45 * np.clip((run - a) / (b - a), 0, 1)) * (0.6 + 0.8 * vn(0 * XX + 5 * k, YY, 1.7, seed)))
        patch = on & (run >= a) & (run <= b)
        T.put(patch & (XX >= x) & (XX < x + np.maximum(wide, 1)), 'mt_snow', 8.4)
        T.put(patch & (XX < x) & (XX >= x - (wide > 1)), 'mt_snow', 3.4)
    for pts, step in P['caps']:
        T.put(on & poly(pts), 'mt_snow', step)
    rough = np.interp(XX, *zip(*P['wood'])) + 1.6 * (vn(XX, 0 * XX, 1.5, seed + 1) - 0.5)
    low = (YY >= rough) & (YY <= foot)
    T.put(low, 'mt_mission_wood', whole(4.0 - 0.45 * (YY - rough) + 1.6 * (vn(XX + YY, YY, 2.6, seed + 2) - 0.5), 2))


# ---- the grass

def grass(T, swells, p=0, seed=7):
    """Rolling bunchgrass. swells: far ones first, (crest as (column, row) points, step at the crest, how much it darkens into the next hollow, how strongly the blades show); light grass at each crest, amber in the hollows, short upright blades that grow toward us."""
    for k, (pts, step, fall, rough) in enumerate(swells):
        crest = np.round(curve(pts, XX) - 0.8 * (vn(XX, 0 * XX, 1.4, seed + k) > 0.7) * (rough > 0.5))
        d = YY - crest
        blade = vn(XX + 0.25 * YY, YY / 3.4, 1.2, seed + k)
        broad = vn((XX + 2.2 * YY) / 4.2, YY, 3.2, seed + 9 + k)
        s = step + 0.9 * (d < 1) - fall * ease(d / 11.0) + rough * np.select([blade > 0.80, blade < 0.20], [0.8, -0.8], 0.0) * np.clip((YY - 42) / 10, 0.2, 1) + 1.3 * (np.round(broad * 3) / 3 - 0.5)
        T.put(d >= 0, 'mt_wheat', whole(s, 2))


def sedge(T, line_, a, b, deep=3.0, seed=2):
    """The damp green rim of the lake: ragged sedge standing along hand-laid (column, row) points from column a to b, gold at some tips."""
    for x in range(a, b + 1):
        y = int(round(float(curve(line_, x))))
        up = 1 + int(round(deep * float(vn(x, 0.0, 1.3, seed)) * (0.6 + 0.4 * (x - b) / (a - b))))
        down = int(round(1.6 * float(vn(x, 9.0, 2.5, seed))))
        for j in range(-down, up + 1):
            T.dot(x, y - j, 'mt_meadow', 3.0 - 0.6 * (j <= 0) + (1.4 if j == up else 0) - 0.8 * (x % 3 == 1))
        if x % 4 == 2:
            T.dot(x, y - up, 'mt_wheat', 6.0)


GUST = (4, 27)                                                          # the poses between which the wind crosses the grass


def gust(p):
    """The steps one soft wave of wind adds to the grass: a slanting front from left to right, its edge worn by noise."""
    u = (p - GUST[0]) / (GUST[1] - GUST[0])
    if not 0 < u < 1:
        return 0 * XX
    d = (XX + 0.9 * (YY - 45) + 7 * (vn(XX, YY * 2, 6.0, 31) - 0.5) - (-24 + 112 * u)) / 9.0
    return 1.5 * np.exp(-d ** 2)


# ---- the lake

def lake(T, src, P, p=0, seed=5):
    """The small lake: its far and near banks laid by hand, the wall turned over in broken level bands on the lake's own ramp by brightness; pairs of rows sway a pixel, once a loop."""
    far, near_ = np.round(curve(P['far'], XX)), np.round(curve(P['near'], XX))
    a, b = P['span']
    on = (XX >= a) & (XX <= b) & (YY >= far) & (YY <= near_)
    im = np.zeros((N, N, 3))
    src.lay(im)
    g = (im @ np.array([0.299, 0.587, 0.114])) / 255
    foot, top = P['foot'], int(far[:, a:b].min())
    for y in range(N):
        if not on[y].any():
            continue
        up = int(foot - 1 - (y - top) * P['press'])
        pair = (y - top) // 2
        start = int(3 * float(_hash(pair * 1.0, 8.0, seed)))
        slip = int(round(0.9 * math.sin(2 * math.pi * (p / BEATS) + 2.2 * pair) + 1.0 * (float(_hash(pair * 1.0, 2.0, seed)) - 0.5)))
        for x in np.where(on[y])[0]:
            m = (x - slip - start) // 3 * 3 + slip + start
            cols = [min(N - 1, max(0, m + i)) for i in range(3)]
            v = float(np.mean([g[max(0, up), c] for c in cols]))
            T.dot(x, y, 'mt_mission_lake', whole(min(8.4, max(1.2, 12.5 * v - 2.2)), 2))
    T.put(on & (YY == far) & (vn(XX, 0 * XX, 4.5, seed) > 0.36), 'mt_mission_lake', 1.8)
    edge = on & ~np.roll(on, -1, axis=0)
    T.put(edge, 'mt_mission_lake', 7.0)
    return on


# ---- the bison, drawn by hand, all facing right; j .. s are steps 0 .. 9 of mt_bison, H a dull horn, e an eye

BISON = {
    'graze': ['.......noo.....',
              '.....onnnnn....',
              '....oonnmmmm...',
              '.ppppoonnmmml..',
              'ppppppoonmmmlH.',
              'qppppooonmmlkk.',
              'ppooooonnmmlkkk',
              'o.ooooo.nmmlkkk',
              'o.oo....nnm.kkk',
              'n..o....n.m.kk.',
              '...o.o..n.m..k.',
              '..n..n..m.l....',
              '..n..n..m.l....'],
    'greet': ['.......noo.....',
              '.....onnnnn....',
              '....oonnmmmlH..',
              '.ppppoonnmmlkk.',
              'ppppppoonmmlkkk',
              'qppppooonmmlkkk',
              'ppooooonnmm.kkk',
              'o.ooooo.nmm.kk.',
              'o.oo....nnm.k..',
              'n..o....n.m....',
              '...o.o..n.m....',
              '..n..n..m.l....',
              '..n..n..m.l....'],
    'stand': ['......noo......',
              '....onnnnn.....',
              '...oonnmmmmHk..',
              '.pppoonnmmlkkH.',
              'pppppoonmmlkkkk',
              'qppppoonmmlkkkk',
              'ppooooonmmm.kkk',
              'o.oooo.nmm..kk.',
              'o.oo...nnm..k..',
              'n..o...n.m.....',
              '...o.o.n.m.....',
              '..n..n.m.l.....'],
    'lying': ['.....noo..H.H.',
              '...onnnnm.lkk.',
              '.pppoonnmmlkkk',
              'ppppooonnmmkkk',
              'qppooooonmm.k.',
              '.ooonnnnn.mll.'],
    'far': ['....no...',
            '..onnnm..',
            'ppoonnmH.',
            'pppoonmkk',
            'o.ooonmkk',
            'n.n..m.k.',
            '..n..l...'],
    'farther': ['...no..',
                '.ponnlH',
                'pponnkk',
                'o.onmkk',
                '.n..l..'],
}
CALF = {'stand': ['.......q..',
                  '.qrrrrqrq.',
                  'qrrrrrqkqo',
                  'pqqqqqq.oo',
                  '.pqqqqo...',
                  '.pp..oo...',
                  '.o...o.n..',
                  '.o...n.n..',
                  '.n...n.m..'],
        'trot': ['.......q..',
                 '.qrrrrqrq.',
                 'qrrrrrqkqo',
                 'pqqqqqq.oo',
                 '.pqqqqo...',
                 '.ppp.ooo..',
                 'o..o.n..o.',
                 'o..n.n...n',
                 'n....n....'],
        'nose': ['......q...',
                 '.qrrrqrqq.',
                 'qrrrrrrkqo',
                 'pqqqqqqqoo',
                 '.pqqqqo...',
                 '.pp..oo...',
                 '.o...o.n..',
                 '.o...n.n..',
                 '.n...n.m..'],
        'short': ['.....q..',
                  '.qrrrqr.',
                  '.rrrrqkq',
                  '.pqqq.oo',
                  '.pqqo...',
                  '.p..o...',
                  '.o..n...',
                  '.o..n...',
                  '.n..m...']}


def rim(T, rows, x0, foot, name, flip, up=1.3):
    """The morning sun on an animal: the pixels of its upper half with nothing of it to the left or above grow paler."""
    R = [r[::-1] if flip else r for r in rows]
    H = len(R)
    solid = lambda i, j: 0 <= j < H and 0 <= i < len(R[j]) and R[j][i] != '.'
    for j in range(H * 3 // 5):
        for i in range(len(R[j])):
            x, y = x0 + i, foot - H + 1 + j
            if solid(i, j) and not (solid(i, j - 1) and solid(i - 1, j)) and 0 <= x < N and 0 <= y < N and T.names[T.name[y, x]] == name:
                T.step[y, x] = min(T.step[y, x] + (up if not solid(i, j - 1) else 0.6 * up), 8.2)


def clear_under(T, x, foot, wide):
    """Plain gold in the row under the hooves, so that no dark blade there makes a cross of a leg and its shadow."""
    y = foot + 1
    for c in range(max(0, x), min(N, x + wide)):
        if y < N and T.names[T.name[y, c]] == 'mt_wheat':
            T.dot(c, y, 'mt_wheat', 6.0)


def bison(T, kind, x, foot, flip=False, light=0.0):
    """One bison with its left column x, its hooves on row `foot`, and its shadow falling away from the sun."""
    rows = BISON[kind]
    wide = max(len(r) for r in rows)
    rows = [r.ljust(wide, '.') for r in rows]
    for i in range(1, wide + (3 if wide > 10 else 1)):
        if T.name[min(N - 1, foot), min(N - 1, x + i)] >= 0 and foot < N and x + i < N and T.names[T.name[foot, x + i]] == 'mt_wheat':
            T.dot(x + i, foot, 'mt_wheat', 1.6)
    clear_under(T, x, foot, wide)
    T.sprite(rows, x, foot, inks('mt_bison', light, H=('mt_mission_rail', 8.6), e=('mt_bison', 0)), flip=flip)
    rim(T, rows, x, foot, 'mt_bison', flip)


def calf(T, pose, x, foot, flip=False):
    rows = CALF[pose]
    for i in range(1, 9):
        if 0 <= x + i < N and T.names[T.name[foot, x + i]] == 'mt_wheat':
            T.dot(x + i, foot, 'mt_wheat', 2.2)
    clear_under(T, x, foot, 10)
    T.sprite(rows, x, foot, inks('mt_mission_calf', -1.4, k=('mt_bison', 0.4)), flip=flip)


# ---- the fence and the larks

def fence(T, posts, rails, seed=3):
    """An old post-and-rail fence. rails: (column, row, column, row) of each rail's upper edge, two rows thick, sunlit on top; they meet a post at unlike rows on its two sides, so that no joint is a cross. posts: (left column, top row, width), their tops worn aslant."""
    for x0, y0, x1, y1 in rails:
        for x in range(max(0, x0), min(N - 1, x1) + 1):
            y = math.floor(y0 + (y1 - y0) * (x - x0) / (x1 - x0) + 0.5)
            g = float(vn(x, y0 * 3.0, 3.0, seed))
            T.dot(x, y, 'mt_mission_rail', whole(7.6 + 1.2 * (g - 0.5), 1))
            T.dot(x, y + 1, 'mt_mission_rail', whole(3.8 + 1.6 * (g - 0.5), 1))
            if y + 2 < N and T.names[T.name[y + 2, x]] == 'mt_wheat':
                T.step[y + 2, x] = max(1.0, T.step[y + 2, x] - 1.6)
    for x, top, w in posts:
        for y in range(top, N):
            for i in range(w):
                g = float(vn(i * 2.3 + x, y, 4.0, seed + 1))
                T.dot(x + i, y, 'mt_mission_rail', whole((7.4, 5.4, 3.0, 2.0)[i if w == 4 else i if i < w - 1 else 2] + 1.6 * (g - 0.5), 1) if y > top else (8.6 if i < w - 1 else 6.0))


# the western meadowlark, facing right: b brown back, d its dark streaks, w white brow, k dark crown and bill, y yellow, v the black V, l bill, t tail, g legs
LARK = {
    'rest': ['.....ccc...',
             '....cwkclll',
             '....byyy...',
             '..bbbdyvv..',
             '.bdbdbyvyy.',
             'bdbdbyyyyy.',
             'dbb..yyyY..',
             't....g.g...'],
    'lift': ['.....ccc.l.',
             '....cwkcl..',
             '....byyy...',
             '..bbbdyvv..',
             '.bdbdbyvyy.',
             'bdbdbyyyyy.',
             'dbb..yyyY..',
             't....g.g...'],
    'sing': ['.....ccc.l.',
             '....cwkcl..',
             '....byyyyll',
             '..bbbdyyvv.',
             '.bdbdbyvvyy',
             'bdbdbyyyyyy',
             'dbb..yyyyY.',
             't....g.g...'],
}
FEATHER = dict(k=('mt_bison', 1.0), w=('mt_mission_rail', 7.6), b=('mt_bison', 6.4), d=('mt_bison', 2.6), y=('mt_butter', 6.4), Y=('mt_butter', 4.2), v=('mt_bison', 0.0), c=('mt_bison', 2.8), l=('mt_bison', 0.8), t=('mt_bison', 3.4), g=('mt_mission_rail', 3.0))


BLADES = ((2, 7, 1), (4, 5, 0), (12, 6, 1), (14, 9, 1), (16, 7, 0), (18, 5, 1), (24, 4, 0), (26, 6, 1), (29, 5, 0), (40, 5, 1), (42, 8, 1), (44, 6, 0), (46, 9, 0), (48, 6, 1), (50, 4, 0), (55, 5, 1), (57, 7, 0))       # tall grass at the fence: (column, how tall, 1 leaning right 0 left)


def blades(T, p=0, share=1.0):
    """The tall bunchgrass at our feet, behind the rails so that no blade crosses one: blades by hand with pale heads over copper feet, bent a pixel further while the wind passes."""
    blow = gust(p)[58]
    for x, tall, right in BLADES:
        tall = int(round(tall * share))
        for w, dy in ((0, 0), (1, 2)):
            for j in range(tall - dy):
                u = j / tall
                bend = int(round(0.030 * j * j * (1 if right else -1) * (1 if w == 0 else -0.6) + (blow[min(N - 1, x)] > 0.8) * (u > 0.6)))
                T.dot(x + w + bend, N - 1 - j, 'mt_wheat', whole(1.6 + 7.2 * u ** 0.8 - 0.8 * w, 1))


def lark(T, pose, x, foot):
    T.sprite(LARK[pose], x, foot, FEATHER)


# ---- the picture

SONG = {2: 'lift', 3: 'sing', 4: 'sing', 5: 'sing', 6: 'lift', 9: 'lift', 10: 'sing', 11: 'sing', 12: 'sing', 13: 'lift'}                       # the lark's two songs, by pose

LINES = [('g', -5, 0, -5), ('r', 3, 0, 0), ('g', 5, .45, 4), ('r', 7, .5, 6.5), ('g', 9, 0, 7.5), ('r', 12, .35, 10), ('g', 14, .30, 12.5), ('r', 17.5, 0, 16), ('g', 19, .30, 19.5), ('r', 21.5, .34, 23), ('g', 27, 0, 26.5), ('r', 30, .5, 29), ('g', 31.5, .42, 31.5),
         ('r', 34, 0, 35.5), ('g', 40.5, 0, 39.5), ('r', 45, .40, 42.5), ('g', 46.5, .34, 45.5), ('r', 49.5, 0, 49), ('g', 52, .32, 52.5), ('r', 54, .40, 56), ('g', 57.5, 0, 58.5), ('r', 62, 0, 63)]
TONES = [6.0, 2.2, 5.6, 2.8, 6.2, 3.4, 6.8, 2.0, 5.0, 2.8, 6.0, 3.4, 6.6, 2.2, 6.2, 3.4, 6.8, 1.8, 5.0, 2.8, 6.0, 2.2]
SNOW = [(4, .02, .46, 1.5), (6, .0, .60, 2.2), (8, .06, .44, 1.4), (10, .04, .62, 2.2), (12, .05, .36, 1.4), (14, .02, .40, 1.8), (16, .0, .64, 2.2), (18, .02, .40, 1.4), (20, .05, .52, 1.8)]

PLAN = {
    True: dict(
        blades=1.0, sky=[(0, 0.25), (6, 1.5), (12, 3.5), (18, 6.0), (24, 8.0)],
        wall=dict(foot=27, wood=[(-4, 22), (3, 25), (8, 23), (12, 24), (18, 25.6), (24, 23), (28, 24), (33, 25.6), (41, 22.6), (45, 24), (50, 25.6), (57, 22.4), (61, 24), (68, 25)], lines=LINES, tones=TONES, snow=SNOW,
                  crest=[(-9, 14), (0, 11), (3, 8), (5, 10), (7, 13), (9, 14), (12, 10), (14, 8), (16, 4), (17.5, 2), (19, 4), (21, 8), (24, 10), (27, 13), (30, 11), (32, 8), (34, 6.5), (36, 9), (39, 12), (40.5, 13), (44, 10), (46, 7), (48, 4), (49.5, 3), (51, 5.5), (53, 9), (57, 12), (60, 9), (62, 7), (64, 9), (72, 12)],
                  caps=[([(17, 2), (18, 2), (17, 7), (15, 9), (15, 6)], 8.8), ([(49, 2.6), (50, 3), (49, 8), (47, 9), (47, 6)], 8.8), ([(34, 6), (34, 10), (32, 11), (32, 8)], 8.6)]),
        plain=[([(-4, 28), (20, 28), (40, 28), (68, 27.6)], 5.6, 1.4, 0.5)],
        lake=dict(far=[(-4, 32), (10, 31), (24, 31), (32, 32.4), (38, 35)], near=[(-4, 46), (10, 45.6), (18, 44.4), (27, 41), (33, 38), (38, 35)], span=(0, 37), foot=28, press=1.8),
        swells=[([(-4, 47), (10, 46.6), (18, 45.4), (27, 42), (33, 39), (40, 36), (50, 34.4), (68, 35.4)], 5.2, 1.8, 0.4), ([(-4, 51), (14, 50), (32, 48), (48, 43.6), (68, 40)], 5.4, 1.8, 0.8), ([(-4, 54), (18, 56), (40, 55), (68, 51)], 5.4, 2.4, 1.0)],
        sedge=([(-4, 47), (10, 46.6), (18, 45.4), (27, 42), (33, 39), (39, 36.4)], 0, 37),
        herd=[('farther', 42, 32, False, 0), ('far', 55, 34, True, 0), ('lying', 37, 39, False, 0), ('stand', 17, 50, True, 0), ('graze', 48, 51, True, 0)],
        calf=(35, 53), posts=[(6, 44, 4), (29, 51, 3), (61, 50, 3)],
        rails=[(-2, 50, 6, 49), (-2, 58, 6, 57), (10, 51, 28, 54), (10, 59, 28, 61), (32, 56, 60, 54), (32, 62, 60, 60)], lark=(4, 43)),
}
FACE_LINES = [('g', -7, 0, -7), ('r', -1, .45, -2), ('g', 1, .38, 0.5), ('r', 5, 0, 3.5), ('g', 6.5, .34, 7), ('r', 9, .42, 10.5), ('g', 19, 0, 18.5), ('r', 25, 0, 24), ('g', 31, 0, 30.5), ('r', 38.5, 0, 38), ('g', 44, 0, 44.5), ('r', 49, .55, 47.5),
              ('g', 51, .48, 50), ('r', 59, 0, 56.5), ('g', 60, .34, 60), ('r', 62, .44, 64)]
FACE_TONES = [6.0, 2.8, 6.6, 2.0, 5.2, 2.6, 6.0, 2.4, 6.2, 2.6, 6.2, 3.0, 6.8, 2.0, 5.2, 2.4]
FACE_SNOW = [(2, .04, .40, 1.4), (4, .04, .46, 1.4), (6, .0, .60, 1.6), (8, .0, .45, 1.2), (10, .0, .40, 1.2), (12, .02, .56, 2.2), (14, .04, .44, 1.6)]


def lowered(P, by):
    """The same land `by` rows lower, for the face."""
    down = lambda pts: [(x, y + by) for x, y in pts]
    lake_ = dict(P['lake'], far=down(P['lake']['far']), near=down(P['lake']['near']), foot=P['lake']['foot'] + by)
    return dict(P, plain=[(down(a), *q) for a, *q in P['plain']], lake=lake_, swells=[(down(a), *q) for a, *q in P['swells']], sedge=(down(P['sedge'][0]), *P['sedge'][1:]), herd=[(k, x, y + by, *q) for k, x, y, *q in P['herd']],
                calf=(P['calf'][0], P['calf'][1] + by), posts=[(x, y + by, w) for x, y, w in P['posts']], rails=[(a, b + by, c, d + by) for a, b, c, d in P['rails']], lark=(P['lark'][0], P['lark'][1] + by))


PLAN[False] = dict(
    lowered(PLAN[True], 8), blades=0.5, sky=[(0, 1.75), (4, 1.75), (14, 2.25), (20, 3.25), (25, 5.5), (29, 8.0)],
    wall=dict(foot=35, lines=FACE_LINES, tones=FACE_TONES, snow=FACE_SNOW, wood=[(-4, 30), (3, 33), (9, 31), (14, 32), (20, 33.6), (26, 31.6), (31, 33), (36, 33.6), (43, 31.4), (47, 32.4), (52, 33.6), (58, 30.6), (62, 32), (68, 33)],
              crest=[(-9, 22), (-3, 17), (0, 14), (2, 12), (3.5, 9), (5, 7), (6, 9), (8, 12), (10, 16), (12, 18), (14, 22), (16, 24.6), (19, 29), (21, 28), (23, 26.4), (25, 24.6), (26, 26.4), (28, 28), (31, 30), (34, 28.6), (36, 27), (38.5, 24.6), (39.6, 26.6), (42, 28), (44, 29), (47, 26), (50, 21), (53, 18), (55, 14), (57, 12), (59, 9), (61, 12), (63, 15), (67, 19)],
              caps=[([(4.6, 7), (5.4, 7), (4.4, 12), (2, 15), (2.4, 11)], 8.8), ([(58.6, 9), (59.4, 9), (58, 14), (55.6, 17), (56, 13)], 8.8)]))


# the calf's walk to its mother and back, by pose: (drawing, columns moved, turned round)
TROT = {14: ('trot', 1, False), 15: ('stand', 2, False), 16: ('trot', 3, False), 17: ('stand', 3, False), 18: ('nose', 3, False), 19: ('nose', 3, False), 20: ('nose', 3, False), 21: ('stand', 3, False), 22: ('stand', 3, False), 23: ('short', 4, True),
        24: ('trot', 2, True), 25: ('stand', 1, True), 26: ('trot', 0, True), 27: ('stand', 0, True), 28: ('stand', 0, True), 29: ('short', 1, False)}


def calf_at(P, p):
    pose, dx, flip = TROT.get(p, ('stand', 0, False))
    return pose, P['calf'][0] + dx, P['calf'][1], flip


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    wall(T, P['wall'])
    W = Tones()
    sky(W, P['sky'])
    wall(W, P['wall'])
    grass(T, P['plain'])
    lake(T, W, P['lake'], p)
    grass(T, P['swells'], seed=8)
    wheat = T.name == T.index('mt_wheat')
    T.step = np.where(wheat, np.clip(T.step + gust(p), 0, 9), T.step)
    sedge(T, *P['sedge'])
    for kind, x, foot, flip, light in P['herd']:
        if kind == 'graze' and 18 <= p <= 23:
            kind = 'greet'                                              # the mother lifts her head to her calf
        bison(T, kind, x, foot, flip, light)
    pose, x, foot, flip = calf_at(P, p)
    calf(T, pose, x, foot, flip)
    blades(T, p, P['blades'])
    fence(T, P['posts'], P['rails'])
    lark(T, SONG.get(p, 'rest'), *P['lark'])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'valley')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT for n, v in SAFE.items() for i in range(round(v * 10), 101)) >= 4.55
    skies = {'morning': [(y, pk.shade('mt_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
