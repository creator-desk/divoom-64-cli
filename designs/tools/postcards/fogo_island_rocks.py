"""fogo-island-rocks: three little wooden houses on one great hump of bare rock above the surf on Fogo Island, for the Newfoundland and Labrador series.

The picture. A bright windy day after rain, the sun on the left. One smooth ice-scoured hump of stone runs across the panel, pale grey rose on top and plum below, with leaning joints, broken ledges and crusts of orange lichen,
and drops to black wet rock and white water. A white, a red and an ochre house stand far apart on it, each propped level on short posts with light showing through beneath. A caribou stands on the ridge against the sky; a small
pale iceberg lies far out on the horizon.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0 has the burst at its height: a swell has broken on the foot of the rock. The water falls, runs along the stone to the right and drains back
to lace; the caribou lowers its head and grazes while a cloud's shadow slides over the rock and the houses and off again; it lifts its head and flicks an ear; the next swell rises, leans over and breaks.

How the loop closes: clouds move 2 px a pose, 64 in 32 poses; the long swells pass twice and the thicker parts of the smoke four times; everything else returns to its place.

The face. The clock and date lie on clear sky. The rock is lower, rising to the right, where the caribou stands beside the date, turned round and a column shorter. It moves only at x 55 and beyond, and the shadow passes below
its feet, so nothing at x 10-54 above row 28 changes; the one cloud there is still, and the smoke is blown out level at row 28 and below.

The ramps and the helpers down to `sea` are the series' own, from iceberg_alley.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fogo-island-rocks'
FRAMES, SPEED = 48, 200
META = {"title": "Fogo Island", "category": "nature",
        "description": "Little wooden houses cling to bare rock above the surf on Fogo Island in Newfoundland, an iceberg far out and a caribou grazing on the "
                       "ridge. #newfoundland #island #pixelart"}
# the series' day pair, dark on pale
TEXT = ('#4C0C1E', '#0A2460')
TEXT_MIN_LUMA = 0.30

# The series' ramps, as the opener sets them, and this design's own nl_fogo_ ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and clear day sky: cool blue (0-2), ice blue (3-4), pale rose (5-6), peach (7-8), soft gold (9-10)
    'nl_sky': pk.make_ramp(['#6099DA', '#86B6E8', '#BCD8F0', '#F0D6DC', '#FFCCA4', '#FFEAB0']),
    # iceberg ice in shade: cobalt (0-2), blue (3), turquoise (4-5), pale aqua (6-7), cold white (8-10)
    'nl_ice': pk.make_ramp(['#163E94', '#1C6CBC', '#2EA4CC', '#7CD0DC', '#C4ECEE', '#F4FCF8']),
    # sea by day: deep blue-green (0-2), sea blue-green (3-4), clear teal (5-6), pale aqua (7-8), peach shine (9-10)
    'nl_sea': pk.make_ramp(['#0C2C54', '#124C70', '#237894', '#68AEBC', '#C0DCD8', '#FFE2BC']),
    # fog, silver and not grey: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'nl_fog': pk.make_ramp(['#6C98C4', '#94B8D8', '#B8D2E6', '#D6E6EE', '#ECF2F0', '#FFFAEC']),
    # house red: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'nl_red': pk.make_ramp(['#3C1038', '#801C3C', '#C42C38', '#F0503C', '#FF9468', '#FFDCB0']),
    # house yellow: umber (0-1), ochre (2-3), mustard (4-5), clear yellow (6-7), pale (8-10)
    'nl_yellow': pk.make_ramp(['#7C3C2C', '#BC6C20', '#EC9C1C', '#FFC830', '#FFE474', '#FFF8C8']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'nl_white': pk.make_ramp(['#4C74B0', '#80A4D0', '#B4CCE4', '#DCE6EE', '#FCF0E0', '#FFFCF0']),
    # weathered wood, stages and wharves: plum (0-2), silver brown (3-5), driftwood (6-7), sunlit (8-10)
    'nl_wood': pk.make_ramp(['#281C44', '#54405C', '#846870', '#B4948C', '#E4C4A8', '#FFECCC']),
    # roofs, tar paper, iron and dark boots: ink (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'nl_roof': pk.make_ramp(['#0E1434', '#202C54', '#3C4C78', '#6C7CA0', '#ACACBC', '#FFDCBC']),
    # bare ice-scoured stone: wet plum (0-2), mauve (3-5), grey rose (6-7), pale rose (8-10)
    'nl_fogo_rock': pk.make_ramp(['#1C1840', '#3E2E58', '#6C4E70', '#A08294', '#D2B8B8', '#F8E8DC']),
    # orange lichen: plum (0-2), rust (3-5), orange (6-7), pale gold (8-10)
    'nl_fogo_lichen': pk.make_ramp(['#2C1A40', '#6C3048', '#A85038', '#DC8038', '#F4B45C', '#FFE0A0']),
    # surf: deep blue-green (0-2), teal shade (3-4), pale aqua (5-6), foam (7-10)
    'nl_fogo_surf': pk.make_ramp(['#0E3458', '#1C6484', '#4CA4B0', '#A0D8DC', '#E0F4F2', '#FFFFFA']),
    # a caribou's summer coat: near black (0-1), brown (2-5), tan (6-7), cream (8-10)
    'nl_fogo_coat': pk.make_ramp(['#1E1428', '#44282C', '#74482E', '#A87848', '#DCC098', '#FFF6E4']),
})
FINE = ('nl_sky',)                    # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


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


def sky(T, stops, glow=None, ramp='nl_sky'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def sea(T, top, bands, ramp='nl_sea', seed=2):
    """Calm water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


# ---- the picture

R, L, S, C = 'nl_fogo_rock', 'nl_fogo_lichen', 'nl_fogo_surf', 'nl_fogo_coat'

PLAN = {
    True: dict(
        sky=[(0, 0.0), (8, 0.75), (16, 1.75), (24, 3.0), (30, 3.75)], horizon=30,
        bands=[(30, 6.0), (32, 5.0), (35, 4.0), (39, 3.0), (45, 2.5), (52, 1.5), (59, 1.0)],
        berg=(3, 29),
        crest=[(9, 49), (10, 45), (12, 44), (13, 39.4), (15, 38), (16, 35), (20, 33), (25, 30.6), (31, 27), (32, 25.6), (38, 22.6), (44, 20.4), (45, 19), (52, 18.6), (58, 19), (59, 20.4), (64, 22)],
        foot=[(9, 49), (14, 50.4), (22, 52.6), (34, 54.6), (50, 57), (64, 58.6)],
        houses=[('white', 17, 29, (34, 33, 31)), ('red', 33, 38, (43, 42, 40)), ('ochre', 51, 43, (47, 46, 45))],
        caribou=(42, 18, False), clouds=[(5, 9, 0), (38, 4, 1), (60, 6, 2)], crust=(20, .22), wave=(0, 0), wind=1),
    False: dict(
        sky=[(0, 0.0), (12, 0.5), (24, 1.75), (30, 2.75), (36, 3.75)], horizon=37,
        bands=[(37, 6.0), (39, 5.0), (41, 4.0), (45, 3.0), (50, 2.5), (55, 1.5), (60, 1.0)],
        berg=(2, 36),
        crest=[(8, 52), (9, 49), (11, 48), (12, 44.6), (14, 43.4), (15, 41), (19, 39.4), (26, 36.6), (32, 34), (33, 33), (40, 31), (48, 29), (51.4, 28), (52.6, 26), (59, 26), (60, 25), (64, 25)],
        foot=[(8, 52), (13, 53.4), (21, 55), (34, 57), (50, 59), (64, 60.4)],
        houses=[('white', 14, 37, (44, 42, 40)), ('red', 34, 44, (49, 48, 46)), ('ochre', 52, 47, (51, 50, 49))],
        caribou=(53, 25, True), clouds=[(49, 6, 1)], wave=(-1, 3), wind=0),
}

# ledges where slabs of rock have broken away, in (column, share of the way from the ridge to the sea) points, each with the depth of the shade under it: they sweep along the hump and end free
LEDGES = [([(9, .36), (13, .33), (17, .38), (20, .37), (26, .41)], 2), ([(30, .51), (33, .55), (38, .54), (44, .59), (49, .55)], 2), ([(11, .72), (16, .67), (20, .69), (25, .64), (28, .65)], 2),
          ([(33, .84), (38, .78), (43, .79), (50, .71), (56, .75), (65, .68)], 3), ([(48, .17), (52, .23), (57, .22), (65, .29)], 1)]
# long joints in the stone, all leaning one way, of unlike length
CRACKS = [[(33, .03), (30, .18), (29, .36)], [(44, .08), (41, .22), (40, .30)], [(55, .32), (51, .45)], [(25, .48), (22, .60)], [(33, .63), (30, .80)], [(47, .83), (44, .95)], [(60, .77), (57, .93)]]
# broad faces turned a little toward the light or away from it: corners, steps
FACES = [([(33, 0), (44, 0), (41, .22), (40, .56), (30, .52), (29, .38), (30, .18)], 0.5), ([(48, .17), (65, .29), (65, .68), (50, .71), (51, .45), (55, .32)], -0.7), ([(22, .60), (29, .50), (35, .56), (31, .78), (30, 1), (18, 1)], -1.0),
         ([(44, .59), (50, .55), (50, .71), (43, 1), (34, 1), (33, .84)], -0.6), ([(9, .36), (26, .41), (22, .60), (9, .72)], -0.4), ([(57, .8), (65, .7), (65, 1), (54, 1)], -0.8)]
# lichen, crusts of orange with ragged rims: (column, share of the way down, the crust by hand)
BIG = ['...n.oo..', '.oppo.o..', 'nopopp.n.', '..oo..n..']
LICHEN = [(47, .05, ['..po.pp.', 'ppqpp..o', '.o.pp...']), (57, .13, ['.oo.n', 'opo..', '..n..']), (13, .50, ['..n.', 'mo.m', '.nm.']), (39, .34, ['.o...', 'npo.n', '..o..'])]


def ground(P):
    """For every pixel: the row of the ridge above it, the row of the water below it, and how far down between them it lies."""
    top, low = np.round(np.interp(XX, *zip(*P['crest']))), np.round(np.interp(XX, *zip(*P['foot'])))
    return top, low, (YY - top) / np.maximum(1, low - top)


def row_at(P, x, u):
    a, b = np.interp(x, *zip(*P['crest'])), np.interp(x, *zip(*P['foot']))
    return a + (b - a) * u


def stone(T, P):
    """The hump of bare rock: one great rounded form, pale on top and plum at the sea, then broad faces, ledges, long cracks and lichen laid by hand."""
    top, low, u = ground(P)
    on = (XX >= P['crest'][0][0]) & (YY >= top) & (YY <= low)
    n = vn(XX + 1.5 * YY, YY, 5.0, 4) - 0.5
    s = np.interp(u + 0.10 * n, [0, .12, .30, .48, .66, .82, 1], [8.6, 8.0, 7.2, 6.0, 4.6, 3.2, 2.0])
    for pts, up in FACES:
        s = s + up * poly([(x, row_at(P, x, v)) for x, v in pts])
    T.put(on, R, whole(s, 1))
    T.put(on & (YY == top), R, 9.4)
    crust = Tones()
    for x, v, rows in ([(*P['crust'], BIG)] if 'crust' in P else []) + (LICHEN if 'crust' in P else LICHEN[:2]):
        crust.sprite(rows, x, int(round(row_at(P, x + 3, v))) + len(rows) - 1, inks(L, light=1.0))
    over(T, crust, on & (YY > top))
    for pts in CRACKS:
        for i, (x, y) in enumerate(trace([(x, row_at(P, x, v)) for x, v in pts])):
            if 0 <= x < N and 0 <= y < N and on[y, x] and i % 11 < 9:
                T.dot(x, y, R, max(1.0, s[y, x] - 3.0))
    for j, (pts, deep) in enumerate(LEDGES):
        line = trace([(x, row_at(P, x, v)) for x, v in pts])
        for i, (x, y) in enumerate(line):
            if not (0 <= x < N and 0 <= y < N - 4 and on[y, x]):
                continue
            end = min(i, len(line) - 1 - i)
            T.dot(x, y, R, min(9.4, s[y, x] + 1.8))
            for d in range(1, 1 + (deep if end > 4 else 1)):
                if on[y + d, x]:
                    T.dot(x, y + d, R, max(0.6, s[y, x] - 3.6 + 0.8 * d))
    wet = low - 2.5 - 2.2 * vn(XX, 0 * XX, 4.0, 9)
    T.put(on & (YY >= wet), R, whole(np.where(YY >= wet + 1.4, 0.6, 1.8), 2))
    return on


# the houses, each by hand, the sunlit gable on the left and the long side in half shade: A sunny wall, B shaded wall, c corner board, t roof edge, r roof, w window, d door
HOUSES = {
    'white': ['........h..', '...tkkkkk..', '..tAkrrrrr.', '.tAAAkrrrrr', 'tAAAAAkrrrr', '.cAwAcBBBB.', '.cAwAcBwBB.', '.cAAAcBwBB.', '.cAAAcBBBB.'],
    'red': ['........h..', '..tkkkkkhk.', '.tAkrrrrrr.', 'tAAAkrrrrrr', '.AAAcBBBBB.', '.AwAcBBwBB.', '.AwAcBBwBB.', '.AAAcBBBBB.'],
    'ochre': ['...tkkkkk..', '..tAkrrrrr.', '.tAAAkrrrrr', '.AAAAcBBBB.', '.AAwAcBddB.', '.AAwAcBddB.', '.AAAAcBddB.']}
WALLS = {'white': ('nl_white', 9.0, 4.4), 'red': ('nl_red', 5.8, 3.2), 'ochre': ('nl_yellow', 5.4, 2.6)}


def house(T, kind, x, base, posts):
    """One house on its posts. The floor is level and the rock falls away under it, so each post is a little shorter than the one on its left; between them the light shows through. posts: the row where each stands."""
    ramp, sun, dim = WALLS[kind]
    T.sprite(HOUSES[kind], x, base, dict(A=(ramp, sun), B=(ramp, dim), c=('nl_white', 8.6), t=('nl_roof', 8.0), k=('nl_roof', 5.4), r=('nl_roof', 2.8), w=('nl_roof', 1.2), d=('nl_red', 3.6), h=('nl_red', 2.2)))
    cols = (x + 1, x + 5, x + 9)
    line = np.interp(XX, cols, posts)
    under = (XX >= cols[0]) & (XX <= cols[2]) & (YY > base) & (YY <= line) & (T.step >= 0)
    T.put(under, R, 8.0)                                  # lit rock seen through the gap
    for q in range(x + 1, x + 10):
        T.dot(q, base + 1, 'nl_wood', 1.0)
    for q, foot in zip(cols, posts):
        for y in range(base + 2, foot + 1):
            T.dot(q, y, 'nl_wood', 1.6)
    for q in range(x + 2, x + 13):                        # the shade it throws down the slope on the right
        y = int(round(np.interp(q, cols, posts))) + 1
        if 0 <= q < N and T.step[y, q] >= 0:
            T.dot(q, y, R, max(1.0, T.step[y, q] - 2.4) if T.name[y, q] == T.index(R) else 2.0)


def caribou(T, P, p):
    x, foot, flip = P['caribou']
    rows = CARIBOU[GRAZE.get(p, 'up')]
    if flip:                                              # on the face a column shorter in the body, and turned round
        rows = [r[:9] + r[10:] for r in rows]
    T.sprite(rows, x, foot, COAT, flip=flip)


# what the caribou does, by pose: it lowers its head, grazes, lifts it again and flicks an ear
GRAZE = {9: 'half', 20: 'half', 25: 'ear', 26: 'ear', 28: 'ear', **{p: 'down' if p % 6 < 4 else 'bite' for p in range(10, 20)}}

CARIBOU = {
    'up': ['...a..A.....',
           '.a..a..A....',
           '..aaa..A....',
           '....a.A.....',
           '..a.aA......',
           '..hhhn......',
           '.ttehnnRRRRw',
           '...hnnnmmmmw',
           '....nnmmmmmm',
           '.....ddddddd',
           '.....k.q..kq',
           '.....k.q..kq'],
    'half': ['............',
             '............',
             '..a..A......',
             'a..a..A.....',
             '.aaa..A.....',
             '...a.A......',
             '.a.anRRRRRRw',
             '.hhhnnmmmmmw',
             '.ehhnnmmmmmm',
             'tt...ddddddd',
             '.....k.q..kq',
             '.....k.q..kq'],
    'down': ['............',
             '............',
             '............',
             '............',
             'a...A.......',
             'a.a..A......',
             '.aa...RRRRRw',
             '..a..Anmmmmw',
             '..a.Annmmmmm',
             '.hhhnnnddddd',
             '.ehh.k.q..kq',
             'tt...k.q..kq']}
CARIBOU['ear'] = CARIBOU['up'][:5] + ['..hhhnhh....'] + CARIBOU['up'][6:]
CARIBOU['bite'] = CARIBOU['down'][:10] + ['tehh.k.q..kq', 'tt...k.q..kq']
COAT = dict(a=(C, 2.0), A=(C, 4.0), h=(C, 4.0), e=(C, 0), t=(C, 7.0), n=(C, 8.6), R=(C, 5.4), m=(C, 4.0), d=(C, 2.4), k=(C, 1.4), q=(C, 3.0), w=(C, 9.6))


# ---- the sea: one swell that rises, leans over, breaks on the foot of the rock and runs back. Hand-laid outlines at key poses, each from the foot of its hollow up to the lip, over the crest and down its back to the left
WAVE = [(0, [(11, 61), (10, 58), (8, 55), (5, 51), (2, 49), (-2, 47.6), (-8, 47)]),
        (4, [(12, 61), (10, 59), (7, 57.4), (4, 55.4), (1, 53.6), (-3, 52.4), (-8, 52)]),
        (8, [(14, 61), (11, 60), (8, 59), (4, 58), (0, 57.4), (-4, 57), (-8, 56.8)]),
        (13, [(14, 61), (11, 59.6), (8, 58.4), (4, 57.2), (0, 56.4), (-4, 56), (-8, 56)]),
        (18, [(16, 61), (12, 59), (9, 56.4), (6, 54), (2, 51.6), (-3, 50.6), (-8, 50.4)]),
        (23, [(18, 61), (13, 57), (11, 53.4), (9, 50), (5, 47.4), (-1, 46.2), (-8, 46.6)]),
        (26, [(18, 61), (12, 57), (11.4, 53), (15, 49.4), (10, 45.2), (2, 44.6), (-8, 45.6)]),
        (28, [(15, 61), (11.4, 57), (12, 54), (16, 51.6), (10.4, 46.6), (2, 45), (-8, 45.8)]),
        (32, [(11, 61), (10, 58), (8, 55), (5, 51), (2, 49), (-2, 47.6), (-8, 47)])]


def wave(T, P, p):
    """The swell at pose p: deep blue-green at the foot, daylight showing through its thin top, a white lip once it leans over."""
    dx, dy = P['wave']
    i = max(j for j, (q, _) in enumerate(WAVE[:-1]) if q <= p)
    (a, A), (b, B) = WAVE[i], WAVE[i + 1]
    t = (p - a) / (b - a)
    pts = [(x0 + (x1 - x0) * t + dx, y0 + (y1 - y0) * t + dy) for (x0, y0), (x1, y1) in zip(A, B)]
    on = poly([(pts[0][0], 66)] + pts + [(-12, 66)])
    crest = np.full((N, N), 99.0)
    for x in range(N):
        ys = np.nonzero(on[:, x])[0]
        if len(ys):
            crest[:, x] = ys[0]
    d = YY - crest
    high = float(np.clip((57 + dy - min(y for _, y in pts)) / 11, 0, 1))
    lean = XX + 0.55 * d
    s = 1.6 + 4.6 * high * np.exp(-(d / 5.0) ** 2) + 1.6 * high * (vn(lean, 0 * XX, 1.7, 5) - 0.5) - 0.05 * d
    s = np.where((XX > pts[3][0] + 0.5) | ((crest > pts[3][1] + 4) & (XX > 4)), 1.6, s)               # the water in front of the lip is dark
    T.put(on, 'nl_sea', whole(np.clip(s, 1.0, 7.0), 1))
    if high > 0.3:
        T.put(on & (d < 1) & (YY < pts[3][1] + 1), S, 3.0 + 5.0 * high)
    lip = float(ease((p - 22) / 4)) if p < 31 else 0.0         # foam along the lip, thickest at the tip
    if lip > 0:
        tip = pts[3][0]
        thick = 1 + 3.0 * lip * np.clip(1 - (tip - XX) / 13, 0, 1) + 0.9 * (vn(XX, YY, 1.6, 7) - 0.5)
        T.put(on & (d < thick) & (XX > tip - 15 * lip) & (YY < pts[3][1] + 3), S, np.where(d < 1, 9.6, np.where(d < 2, 8.0, 6.0)))


# the burst: tongues of water thrown up along the rock, far ones first: (where it leaves, sideways speed, upward speed, width, delay in poses)
TONGUES = [(-6, -0.75, 3.4, 1.7, 0.9), (6, 0.85, 3.8, 1.8, 1.0), (2, 0.3, 4.8, 2.0, 0.0), (-4, -0.42, 4.2, 1.9, 0.5), (4.4, 0.5, 4.2, 2.0, 0.7), (-1.6, -0.16, 4.5, 2.2, 0.2), (0.8, 0.1, 4.0, 2.5, 0.3),
           (-7, -1.15, 2.2, 1.4, 1.5), (7, 1.2, 2.3, 1.5, 1.3), (-3.6, -0.35, 3.3, 2.4, 0.6), (3.6, 0.4, 3.4, 2.4, 0.4), (0, 0.0, 2.3, 3.0, 0.4)]
FALL = 0.82                                              # what gravity takes from the upward speed in a pose
STRIKE = (18, 55)                                        # where the swell meets the rock
DROPS = [(1.0, 3.8, 0.4), (0.45, 5.0, 0.2), (2.0, 2.8, 0.6)]


def burst(T, P, p):
    """The swell breaking on the rock, as water thrown up in twelve tongues of unlike height: each is a string of drops that left the rock one after the other, so it climbs, leans out, parts from the rock and falls by
    itself. White toward the sun on the left, blue on the other side and low down."""
    q = (p + 5) % BEATS + 0.7                            # poses since it struck
    cx, cy = STRIKE[0] + P['wave'][0], STRIKE[1] + P['wave'][1]
    if q > 14:
        return
    for x0, vx, vy, wide, late in TONGUES:
        for e in np.arange(3.6, -0.01, -0.3):            # the last to leave first, the tip last
            t = q - late - e
            if t <= 0:
                continue
            v = vy * (1 - 0.13 * e)
            up = v * t - FALL / 2 * t * t - 0.12 * max(0, t - 6.5) ** 2
            if up < -1:
                continue
            x, y = cx + x0 + vx * t * (1 - 0.1 * e), cy - up
            r = wide * (0.66 + 0.17 * e) * (1 if t < 7 else max(0.5, 1 - 0.07 * (t - 7)))
            on = np.hypot(XX - x, YY - y) < r + 0.5 * (vn(XX, YY, 1.5, 3) - 0.5)
            tone = 8.3 - 1.3 * (XX - cx) / 9.0 + 1.6 * (-(XX - x) * 0.8 - (YY - y) * 0.6) / max(r, 1) - 0.6 * e - 0.2 * max(0, t - 6) - (1.6 if vy < 3 else 0)
            T.put(on, S, whole(np.clip(tone, 3.6, 9.6), 1))
    for vx, vy, late in DROPS:                           # drops thrown clear of it
        t = q - late
        up = vy * t - FALL / 2 * t * t
        if 2 < t < 13 and up > 2:
            x, y = cx + vx * t * 0.9 + 3 * np.sign(vx), cy - up
            T.dot(x, y, S, 9.0)
            T.dot(x, y + 1, S, 6.6)


def wash(T, P, p):
    """White water along the foot of the rock: it runs up the wet stone from the burst to the right, then drains back in threads, and thins to lace on the sea below. At rest only a broken line of it is left."""
    low = np.round(np.interp(XX, *zip(*P['foot'])))
    q = (p + 5 - np.clip(XX - STRIKE[0], 0, 64) / 7.0) % BEATS
    surge = ease((q - 1) / 4.0) * (1 - ease((q - 5) / 11.0))
    rough = vn(XX, 0 * XX, 3.0, 17)
    up = 2.6 * surge * (0.5 + 0.8 * rough) + 1.6 * (rough > 0.45) * (0.5 + 0.5 * np.sin(2 * math.pi * p / BEATS + XX / 6.0) > 0.3)
    d = YY - low
    near = XX >= P['foot'][0][0]
    T.put(near & (d <= 0) & (d > -up), S, whole(np.where(d <= 1 - up, 8.8, 7.2) - 2.2 * (1 - surge) * (d > 1 - up), 1))
    spread = ease((q - 3) / 6.0) * (1 - ease((q - 8) / 13.0))
    lace = vn(XX * 0.42 + 0.06 * p, YY, 1.25, 21)
    T.put(near & (d > 0) & (d <= 1.4 + 3.4 * spread) & (lace < 0.36 + 0.34 * spread), S, whole(6.2 - 0.6 * d + 2.2 * spread, 1))


def swell(T, P, p):
    """Long low swells coming in, two a loop: broad bands of light and shade on the water's own ramp, closer together toward the horizon and gone there."""
    h = P['horizon']
    d = np.clip(YY - h, 0, 64)
    w = np.cos(2 * math.pi * (3.4 * np.log(d + 5.0) + 0.020 * XX + 0.55 * vn(XX, YY * 2.0, 11.0, 5) - 2 * p / BEATS))
    return 0.95 * w * np.clip((d - 3) / 8, 0, 1)


CAPS = [(3, 9, 4, 2), (15, 25, 5, 9), (2, 17, 3, 14), (34, 30, 5, 6), (22, 29, 3, 18), (9, 5, 3, 21), (52, 32, 4, 24), (6, 22, 4, 12)]          # whitecaps: column, rows below the horizon, length, pose


def caps(T, P, p):
    """A few whitecaps, each coming up and going once a loop."""
    for x, d, long, at in CAPS:
        up = {0: 4.4, 1: 6.4, 2: 7.6, 3: 6.4, 4: 5.0, 5: 4.0}.get((p - at) % BEATS)
        y = P['horizon'] + d
        if up and y < N:
            for i in range(long):
                if T.name[y, x + i] == T.index('nl_sea'):
                    T.dot(x + i, y, S, up - (1.2 if i in (0, long - 1) else 0))


def smoke(T, P, p):
    """Smoke from the white house's chimney, pulled out level by the wind and gone in a few lengths: thin at the chimney, then wider, the thicker parts carried along it."""
    kind, x, base, _ = P['houses'][0]
    x0, y0 = x + 8, base - 9
    for i in range(0, 13):
        w = 0.5 + 0.5 * math.cos(2 * math.pi * (i / 8.0 - p / 8.0))
        y = y0 - (0.22 if P['wind'] else 0.04) * i - 0.6 * w * min(1, i / 5)
        y = y if P['wind'] else max(y, 28)                # on the face nothing above row 28 may change
        tone = 8.6 - 0.36 * i
        T.dot(x0 + i, round(y), 'nl_fog', tone)
        if i > 3 and w > 0.4:
            T.dot(x0 + i, round(y) + 1, 'nl_fog', tone - 1.6)


# their ends are a tone near the sky's own, thin and blown, so that the crisp middle can go fast without a flash
CLOUDS = [['.......nssn.......', '....nssssssn.s....', '..nsssrssssssssn..', '.nsrrrrrrssrrrrsn.', 'nqrqqprrrrqqqrrqqn', '..nppoopppppoopn..', '......oo.ooo......'],
          ['......sss.....', '...nsssssn.r..', '.nsrrsssrrssn.', 'nrqqprrqqqrqqn', '...npoopppn...'],
          ['....ss...', '.nssssrn.', 'nqrqqrqqn']]


def clouds(T, P, p):
    """Broken clouds going fast down the wind, two pixels a pose: 64 a loop, so each comes back to its own place."""
    for x, y, k in P['clouds']:
        for lap in (-64, 0):
            T.sprite(CLOUDS[k], (x + 2 * p * P['wind']) % 64 + lap, y, inks('nl_fog'))


def shade(P, p):
    """The shadow of a cloud, as steps taken from the land: it slides over the stone from the left and off on the right, its edges soft and slanting."""
    mid = -34 + 7.2 * (p - 6)
    far = np.abs(XX + 0.5 * (YY - 40) + 5 * (vn(XX, YY, 9.0, 41) - 0.5) - mid)
    return -2.2 * ease((27 - far) / 15)


_STILL = {}


def still(art):
    """What never moves: (sky, sea and iceberg; the rock and its houses)."""
    if art not in _STILL:
        P, A, B = PLAN[art], Tones(), Tones()
        sky(A, P['sky'])
        sea(A, P['horizon'], P['bands'])
        x, y = P['berg']
        A.sprite(['...r....', '..srn...', '.ssrnr..', '.srrnrn.', 'ssrrorrn'], x, y, inks('nl_ice', light=0.6))
        stone(B, P)
        for h in P['houses']:
            house(B, *h)
        _STILL[art] = A, B
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, B = still(art)
    T, G = Tones(), Tones()
    over(T, A)
    T.step = np.where(T.name == T.index('nl_sea'), np.clip(T.step + swell(T, P, p), 0.5, 8), T.step)
    clouds(T, P, p)
    caps(T, P, p)
    over(G, B)
    if art:
        caribou(G, P, p)
    dim = shade(P, p)
    if not art:
        dim[:28, :55] = -0.5                             # the few pixels of the ledge beside the clock keep one tone
    G.step = np.where(G.step >= 0, np.maximum(0, G.step + dim), -1)
    over(T, G)
    if not art:                                          # on the face the shadow passes below its feet, since nothing beside the clock may change
        caribou(T, P, p)
    smoke(T, P, p)
    wash(T, P, p)
    wave(T, P, p)
    burst(T, P, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'surf')


if __name__ == '__main__':
    skies = {'clear day': [(y, pk.shade('nl_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
