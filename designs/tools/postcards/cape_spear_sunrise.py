"""cape-spear-sunrise: the old square white lighthouse on its bare headland, the first sun over an empty ocean, and whales blowing far out.

The picture. The sun stands just clear of a wide sea on the left, its gold path broken on the swell, under long low clouds lit rose and apricot from beneath. On the right a headland of dark
layered rock and low green heath slopes down to the water. On its brow stands the lighthouse: a square white wooden house of two storeys with a low hipped roof, a short round lantern room
rising from the middle, its dome striped red and white, and one red chimney. A boardwalk with plain posts climbs to the door, and two people on the rock watch the sun.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A whale blows; the breath leans, thins and is gone, and the long back rolls under. The lantern goes out in the new
daylight. A second whale answers farther off. Two seabirds pass toward the sun. The first whale's tail lifts and slides under, and one of the watchers points. The lantern is lit again, and the whale comes up to blow.

How the loop closes: every light swells once a loop, and every mover starts and ends off the panel or under the water.

The face. The same headland nine rows lower with a smaller house, drawn again by hand; clock and date lie on plain even sky, and nothing at x 10-54 above row 28 changes.

The series' ramps and Tones, sky and sea come from iceberg_alley.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cape-spear-sunrise'
FRAMES, SPEED = 48, 200
META = {"title": "Cape Spear", "category": "nature",
        "description": "A small white lighthouse on the easternmost headland of North America at sunrise, whales blowing far out on a golden sea. "
                       "#newfoundland #lighthouse #pixelart"}
# the series' day pair, dark on pale: every pixel behind it has a relative luminance of TEXT_MIN_LUMA or more
TEXT = ('#4C0C1E', '#0A2460')
TEXT_MIN_LUMA = 0.30

# Shadow .. full light, 11 steps (0-10). The first ones are the series' own, from iceberg_alley.py.
pk.register_ramps({
    # sunrise and clear day sky: cool blue (0-2), ice blue (3-4), pale rose (5-6), peach (7-8), soft gold (9-10)
    'nl_sky': pk.make_ramp(['#6099DA', '#86B6E8', '#BCD8F0', '#F0D6DC', '#FFCCA4', '#FFEAB0']),
    # iceberg ice in low sun: clear blue (0-1), pale blue (2-3), rose (4), apricot (5-6), cream (7-8), warm white (9-10)
    'nl_berg': pk.make_ramp(['#6CA8DC', '#A8C8EC', '#E4CCDC', '#FFD2B4', '#FFEAD0', '#FFFDF6']),
    # sea by day: deep blue-green (0-2), sea blue-green (3-4), clear teal (5-6), pale aqua (7-8), peach shine (9-10)
    'nl_sea': pk.make_ramp(['#0C2C54', '#124C70', '#237894', '#68AEBC', '#C0DCD8', '#FFE2BC']),
    # bare wet rock: ink violet (0-2), slate plum (3-4), warm slate (5-6), rosy stone (7-8), sunlit edge (9-10)
    'nl_rock': pk.make_ramp(['#141C40', '#30345C', '#585478', '#8C7C90', '#CCA89C', '#FFDCB4']),
    # summer green, grass and low heath: deep teal (0-2), green (3-4), fresh green (5-6), yellow-green (7-8), sunlit (9-10)
    'nl_green': pk.make_ramp(['#0E3C50', '#1C6850', '#3C944C', '#80BC50', '#C8DC6C', '#F8F2A8']),
    # house red: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'nl_red': pk.make_ramp(['#3C1038', '#801C3C', '#C42C38', '#F0503C', '#FF9468', '#FFDCB0']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'nl_white': pk.make_ramp(['#4C74B0', '#80A4D0', '#B4CCE4', '#DCE6EE', '#FCF0E0', '#FFFCF0']),
    # weathered wood, stages and wharves: plum (0-2), silver brown (3-5), driftwood (6-7), sunlit (8-10)
    'nl_wood': pk.make_ramp(['#281C44', '#54405C', '#846870', '#B4948C', '#E4C4A8', '#FFECCC']),
    # roofs, tar paper, iron and dark boots: ink (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'nl_roof': pk.make_ramp(['#0E1434', '#202C54', '#3C4C78', '#6C7CA0', '#ACACBC', '#FFDCBC']),
    # house yellow: umber (0-1), ochre (2-3), mustard (4-5), clear yellow (6-7), pale (8-10)
    'nl_yellow': pk.make_ramp(['#7C3C2C', '#BC6C20', '#EC9C1C', '#FFC830', '#FFE474', '#FFF8C8']),
    # lamplight and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'nl_lamp': pk.make_ramp(['#341A50', '#843450', '#D46038', '#FFA438', '#FFD468', '#FFF6CC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'nl_skin': pk.make_ramp(['#3C1C2C', '#6C3830', '#A45C40', '#D88C60', '#F8BC90', '#FFE4C8']),
    # plain warm cloth, sweaters and oilskin: plum (0-1), rust (2-4), orange ochre (5-6), oat (7-8), cream (9-10)
    'nl_wool': pk.make_ramp(['#3C1C40', '#7C3844', '#C06040', '#E8944C', '#F4CC8C', '#FFF4DC']),
    # plain cool cloth, denim and jackets: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'nl_denim': pk.make_ramp(['#101838', '#1C305C', '#34588C', '#6890B8', '#B0CCDC', '#FCF4E4']),
    # low clouds lit from beneath: blue lilac (0-2), rose (3-5), apricot (6-7), gold (8-10)
    'nl_spear_cloud': pk.make_ramp(['#8C98D0', '#B49CD0', '#E89CB4', '#FFA888', '#FFCC80', '#FFF0C0']),
    # the sun's path: sea blue (0-1), violet blue (2-3), rose (4-5), apricot (6-7), gold (8-10)
    'nl_spear_path': pk.make_ramp(['#1C5C84', '#4C70A0', '#B4849C', '#F8A070', '#FFCC68', '#FFF6C8']),
    # the lantern's glass: blue by day (0-2), rose (3-4), amber (5-7), cream (8-10)
    'nl_spear_glass': pk.make_ramp(['#34508C', '#6C74A8', '#C88490', '#F8A450', '#FFD468', '#FFF6CC']),
    # a whale's breath: sea blue where it is thin (0-2), lilac (3-5), rose cream (6-7), warm white (8-10)
    'nl_spear_breath': pk.make_ramp(['#2C6C90', '#6C90B8', '#B0A8CC', '#F0C4C4', '#FFE4C8', '#FFFBEE']),
})
FINE = ('nl_sky',)                    # ramps laid in quarter steps; the others in half steps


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


def along(path):
    """For every pixel: how far along a hand-laid path of (x, row, width) its nearest point lies, how far off it is (minus on the
    left of the way), and the path's width there."""
    P = np.array(path, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.arange(0, at[-1], 0.2)
    x, y, w = (curve(list(zip(at, P[:, i])), s) for i in range(3))
    far = np.hypot(XX[..., None] - x, YY[..., None] - y)
    i = far.argmin(2)
    dx, dy = np.gradient(x), np.gradient(y)
    side = np.sign((XX - x[i]) * -dy[i] + (YY - y[i]) * dx[i])
    return s[i], side * np.take_along_axis(far, i[..., None], 2)[..., 0], w[i], (s, x, y, w)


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

# the house seen on its corner, the sun on the left. Letters j .. s are steps 0 .. 9 of white paint; the rest are in INKS.
HOUSE = {
    True: ['...........aa...........',
           '..........AswB..........',
           '.........AAswBB.........',
           '........sAAswBBn........',
           '........sAAswBBn........',
           '........sLLsLDDn...cC...',
           '........sLLsLDDn...cC...',
           '........sLLsLDDn...cC...',
           '.......eeeeeeeeEE..cC...',
           '........srrqonnm...cC...',
           '........srrqonnm...cC...',
           '......uuuvvvvvvvvvvcCv..',
           '....uuuuvvvvvvvvvvvvvv..',
           '..uuuuuvvvvvvvvvvvvvvvvv',
           'xxxxxxxyyyyyyyyyyyyyyyyy',
           '.rssssqnooooooooooooooo.',
           '.rsggsqnoGGooooGGoooGGo.',
           '.rssssqnooooooooooooooo.',
           '.rssssqnooooooooooooooo.',
           '.rsggsqnoGGoomddoooGGoo.',
           '.rsggsqnoGGoomddoooGGoo.',
           '.rsggsqnoGGoomddoooGGoo.',
           '.rssssqnooooomddooooooo.',
           '.qrrrrpmnnnnnmddnnnnnnn.'],
    False: ['.........aa........',
            '........AswB.......',
            '.......AAswBB......',
            '.......AAswBB......',
            '.......sLLLDn......',
            '.......sLLLDn..cC..',
            '.......sLLLDn..cC..',
            '......eeeeeeEE.cC..',
            '.......srqonm..cC..',
            '.....uuuvvvvvvvcCv.',
            '...uuuuvvvvvvvvvvv.',
            '.xxxxxxyyyyyyyyyyyy',
            '..rsssqnoooooooooo.',
            '..rsgsqnGGoooooGGo.',
            '..rsssqnoooooooooo.',
            '..rsgsqnGGoomdoGGo.',
            '..rsgsqnGGoomdoGGo.',
            '..rsssqnooooomdooo.',
            '..qrrrpmnnnnnmdnnn.'],
}
INKS = dict({ch: ('nl_white', i) for i, ch in enumerate('jklmnopqrs')}, a=('nl_red', 2.0), A=('nl_red', 5.6), B=('nl_red', 3.2), w=('nl_white', 5.6),
            D=('nl_roof', 2.0), e=('nl_roof', 5.0), E=('nl_roof', 2.4), c=('nl_red', 5.0), C=('nl_red', 2.4), u=('nl_roof', 6.6), v=('nl_roof', 3.6), x=('nl_roof', 8.6), y=('nl_roof', 1.6),
            g=('nl_lamp', 7.0), G=('nl_roof', 1.4), d=('nl_denim', 4.0))

PLAN = {
    True: dict(
        sky=[(0, 0.0), (7, 1.25), (13, 2.75), (19, 4.5), (25, 6.0), (33, 7.25)], horizon=33, sun=(13, 28, 4.2), glow=(13, 31, 15, 1.5, 0.6),
        bars=[(-8, 9, 22, 3, 4.0), (16, 42, 18, 3, 3.0), (-8, 24, 12, 3, 2.5), (19, 37, 26, 2, 5.0), (55, 78, 15, 3, 2.5)],
        bands=[(34, 5.0), (36, 4.0), (40, 3.0), (46, 2.0), (54, 1.0)], dy=0, house=(39, 38)),
    False: dict(
        sky=[(0, 0.0), (12, 0.75), (22, 2.0), (28, 3.75), (34, 5.25), (42, 6.75)], horizon=42, sun=(12, 37, 4.2), glow=(12, 40, 14, 1.5, 0.6),
        bars=[(-8, 9, 31, 3, 4.0), (12, 40, 26, 2, 3.5), (22, 44, 35, 2, 5.0), (56, 74, 24, 2, 2.5)],
        bands=[(43, 5.0), (45, 4.0), (49, 3.0), (55, 2.0), (61, 1.0)], dy=9, house=(42, 47)),
}
CREST = [(-1, 63.4), (3, 62), (7, 61.4), (8, 58.6), (12, 58), (15, 57.4), (17, 54), (21, 53), (24, 52.4), (25.4, 48), (27.6, 46), (29, 43.4), (36, 42.6), (37.4, 40), (39, 38.6), (46, 38), (64, 37.4)]
HEM = [(37, 38), (40, 42), (38, 46), (43, 49), (37, 53), (40, 57), (33, 60), (31, 65)]          # (column, row): rock to the left, heath to the right
# the rock's ledges, upper ones first: (the line of the ledge, how deep its flat top shows at each end, the leaning cuts of the face below it: (column at the ledge, column at its foot, tone to the right))
LEDGES = [([(26, 44), (30, 43), (36, 42), (44, 40)], (1, 4), [(0, 0, 4.0), (32, 30, 2.5), (37, 36, 3.5)]),
          ([(22, 50), (28, 49.6), (31, 48), (38, 47), (46, 45)], (1, 3), [(0, 0, 4.5), (29, 27, 2.0), (35, 34, 3.5), (39, 37, 1.5)]),
          ([(14, 55), (20, 54), (23, 55), (31, 52.4), (33, 53.4), (46, 50)], (1, 3), [(0, 0, 4.0), (21, 18, 2.5), (27, 25, 1.5), (33, 31, 3.5)]),
          ([(4, 60), (11, 59), (14, 60), (24, 58), (26, 59), (36, 57), (46, 55)], (1, 3), [(0, 0, 3.5), (10, 8, 2.0), (17, 14, 4.0), (25, 23, 1.5), (31, 30, 3.0)]),
          ([(-1, 64), (12, 63), (30, 62), (46, 60)], (2, 2), [(0, 0, 2.0)]),
          ([(-1, 80), (46, 80)], (1, 1), [])]
WALK = [(33, 66, 5), (45, 58, 4.4), (55, 52, 3.4), (57.4, 48, 2.6), (54, 39, 1.8)]


def cloud(T, bars):
    for i, (a, b, row, deep, step) in enumerate(bars):
        u = (XX - a) / (b - a)
        tall = np.maximum(1, np.round(deep * np.clip(np.sin(math.pi * np.clip(u, 0, 1)) * 1.5, 0, 1) * (0.55 + 0.75 * vn(XX, 0 * XX, 6.0, i))))
        on = (u >= 0) & (u <= 1) & (YY <= row) & (YY > row - tall)
        T.put(on, 'nl_spear_cloud', whole(step - 1.2 * (row - YY) + 2.6 * (YY == row), 2))


def land(T, dy):
    top = np.round(np.interp(XX, *zip(*CREST))) + dy
    on = YY >= top
    y = YY - dy
    hem = np.interp(y, [p[1] for p in HEM], [p[0] for p in HEM]) + 2.5 * (vn(XX, y, 2.6, 8) - 0.5)
    T.put(on, 'nl_rock', 3)
    for (line, (d0, d1), cuts), (below, _, _) in zip(LEDGES, LEDGES[1:]):
        a, b = np.round(np.interp(XX, *zip(*line))), np.round(np.interp(XX, *zip(*below)))
        here = on & (y >= a) & (y < b)
        flat = np.round(d0 + (d1 - d0) * np.clip((XX - line[0][0]) / (line[-1][0] - line[0][0]), 0, 1) + 0.8 * (vn(XX, 0 * XX, 3.0, 5) - 0.5))
        u = (y - a) / np.maximum(1, b - a)
        s = np.full((N, N), 3.0)
        for c, d, tone in cuts:
            s = np.where(XX >= c + (d - c) * u, tone, s)
        bed = (np.abs(y - a - flat - 1.6 - 0.10 * XX % 2) < 0.5) & (vn(XX, y, 4.0, 11) > 0.35)
        s = np.where(bed, s - 1.2, s)
        s = np.where(y == b - 1, np.minimum(s, 1.0), s)
        T.put(here, 'nl_rock', whole(s, 2))
        T.put(here & (y < a + flat), 'nl_rock', whole(5.4 + 1.6 * (y == a) - 0.03 * XX, 2))
    T.put(on & (YY == top) & (XX < 38), 'nl_rock', 8.0)
    # heath: low mounds, lit on top
    g = 3.2 + 3.0 * (vn(XX + 0.6 * y, y * 1.9, 6.0, 21) - 0.45) - 0.03 * (y - 38)
    T.put(on & (XX > hem), 'nl_green', whole(g, 2))
    T.put(on & (XX > hem) & (YY == top), 'nl_green', 6.5)
    for x, r, rows in STONES:
        T.sprite(rows, x, r + dy, inks('nl_rock'))
    return on


STONES = [(41, 43, ['.qqpo..', 'qpooml.', '.mlllk.']), (60, 46, ['.qpo.', 'qoomm', 'llklk']), (52, 64, ['..qqpo...', '.qpoomm..', 'qoommllk.', 'lllkkkk..']), (43, 49, ['.qqp...', 'qpoomm.', 'ollllkk'])]


POSTS = (7, 12, 16.5, 20.5, 24.5)             # where the rail's posts stand, along the boardwalk


def walk(T, dy):
    """The boardwalk: cross planks, a dark edge, and on its sea side plain posts under one rail."""
    s, off, w, (at, x, y, wide) = along([(a, b + dy, c) for a, b, c in WALK])
    on = np.abs(off) <= w / 2
    T.put((np.abs(off) <= w / 2 + 1) & (off > 0), 'nl_wood', 1.0)
    T.put(on, 'nl_wood', np.where(np.floor(s / 1.5) % 2 == 0, 8.0, 6.0))
    top = {}
    nx, ny = np.gradient(y), -np.gradient(x)
    long = np.hypot(nx, ny)
    px, py, high = x + nx / long * (wide / 2 + 0.6), y + ny / long * (wide / 2 + 0.6), 0.9 + wide * 0.75
    for i in range(0, len(at), 1):
        q = int(round(px[i]))
        if at[i] > 5.5:
            top.setdefault(q, int(round(py[i] - high[i])))
    for q, r in top.items():
        T.dot(q, r, 'nl_wood', 8.6)
    for u in POSTS:
        i = int(np.searchsorted(at, u))
        q = int(round(px[i]))
        for r in range(top[q] + 1, int(round(py[i])) + 1):
            T.dot(q, r, 'nl_wood', 7.0)


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P, A, B = PLAN[art], Tones(), Tones()
    sky(A, P['sky'], P['glow'])
    cloud(A, P['bars'])
    x, y, r = P['sun']
    A.put(np.hypot(XX - x, YY - y) <= r, 'nl_lamp', 9.5)
    sea(A, P['horizon'] + 1, P['bands'])
    land(B, P['dy'])
    walk(B, P['dy'])
    _STILL[art] = A, B
    return _STILL[art]


# the sun's path, row by row from the horizon: (first column from the sun's middle, length) of each level dash
PATH = [[(-5, 3), (0, 4)], [], [(-4, 7)], [(5, 2)], [(-6, 4), (1, 4)], [(-2, 3)], [(-3, 8)], [(-7, 2)], [(-5, 5), (3, 3)], [], [(-4, 9)], [(-7, 2), (5, 2)], [(-2, 6)], [(-6, 3)],
        [(-5, 4), (1, 5)], [], [(-7, 9)], [(4, 3)], [(-3, 8)], [(-8, 3)], [(-5, 5), (2, 5)], [(-1, 2)], [(-7, 10)], [(6, 2)], [(-4, 8)], [(-9, 3)], [(-6, 5), (1, 6)], [], [(-8, 9)], [(3, 3)]]


def path(T, art, p):
    """The sun's path: broken level dashes, gold in the middle and rose at the ends, their brightness moving toward us in slow broad steps."""
    P = PLAN[art]
    x0, top = P['sun'][0], P['horizon'] + 1
    for d, marks in enumerate(PATH):
        for a, long in marks:
            swell = 1.5 * math.sin(2 * math.pi * (p / BEATS - d / 14.0 + 0.02 * a))
            for q in range(a, a + long):
                x, y = int(x0) + q, top + d
                if 0 <= x < N and y < N and T.names[T.name[y, x]] == 'nl_sea':
                    T.dot(x, y, 'nl_spear_path', 8.4 - 0.26 * abs(q) - 0.9 * (q in (a, a + long - 1)) - 0.5 * (long < 4) + swell)


def surf(T, B, p, dy):
    """A little white water where the sea meets the rock; each piece swells and sinks once a loop."""
    land_ = B.step >= 0
    near = np.roll(land_, -1, 1) | np.roll(land_, -1, 0)
    near[:, -1] = near[-1] = False
    far = np.roll(near, -1, 1)
    for wet, most in ((far, 6.0), (near, 8.6)):
        n = _hash(np.floor((XX + YY) / 3), np.floor(YY / 2), 13)
        s = most - 1.6 + 1.8 * np.sin(2 * math.pi * (p / BEATS + n)) - 4 * (n < 0.3)
        T.put(wet & ~land_ & (YY > 43 + dy) & (s > 4.0), 'nl_sea', np.minimum(8.5, s))


# A whale's breath: one bushy fan that rises, stands, leans with the air and thins. (sprite, columns it has drifted, steps it has faded)
BREATH = [(['.s.', '.s.'], 0, 0), (['.rr.q.', 'rssrrq', '.rssr.', '..ss..', '..s...'], -1, 0), (['...rq.q..', '.qrssrq..', 'qr.rssrrq', '.rrsrsr.q', '..rssrq..', '...ssr...', '...ss....', '...s.....'], -2, 0),
          (['...rq.q..', '.qrssrq..', 'qr.rssrrq', '.rrsrsr.q', '..rssrq..', '...ssr...', '...ss....', '...s.....'], -2, 0), (['....rrq..', '.qr.ssrq.', 'q.rrsrr.q', '..rssrrq.', '...rsrq..', '...rr....'], -2, 0.6),
          (['..rq.qq.', '.rrsqrrq', 'qr.rrqrq', '..qrrq..', '....q...'], -1, 1.8), (['..qr.qq..', '.qrqqrrq.', '..qrrq.qq', '....qrq..'], -1, 3.2), (['..qq..qq.', '..qqq..qq', '....qqq..'], 1, 4.6), (['..qq...qq', '....qq...'], 2, 5.6)]
BREATH_FAR = [(['.s', '.s'], 0, 0), (['qrr', '.sr', '.s.'], 0, 0), (['rq.r', 'qssr', '.ss.', '.s..'], 0, 0), (['rq.r', 'qssr', '.ss.', '.s..'], 0, 0), (['rqrrq', '.rsrr', '..rr.'], 0, 1.0), (['.qrq.', 'qqrrq'], 1, 2.6), (['.qqq'], 1, 4.2)]
# the long low back, rolling over; the tail, lifting and sliding under
BACK = {'rise': ['..olk.....'], 'long': ['...ppo....', '.pokkkkk..', 'okkkkkkkkk'], 'roll': ['....ppo...', '..pkkkkkk.', '.okkkkkkkk'], 'fin': ['......ok..', '...pokkkk.'], 'sink': ['....okk...']}
TAIL = {'stub': ['..okk..'], 'half': ['oo..kk.', '.okkkk.', '..okk..'], 'up': ['pk....kk', 'pkk.kkk.', '.pkkkk..', '..pkk...', '..pkk...', '..pkkk..'], 'tip': ['pkk.kkk.', '.pkkkk..', '..pkk...', '..pkkk..'], 'slip': ['.pk.kkk.', '..pkkk..']}
DIVE = {28: 'rise', 29: 'long', 30: 'long', 31: 'long', 0: 'long', 1: 'long', 2: 'long', 3: 'roll', 4: 'roll', 5: 'fin', 6: 'fin', 7: 'sink'}
FLUKES = {17: 'stub', 18: 'half', 19: 'up', 20: 'up', 21: 'up', 22: 'up', 23: 'tip', 24: 'slip', 25: 'stub'}
FAR = {9: ['.lk.'], 10: ['olkk'], 11: ['olkkk'], 12: ['olkkk'], 13: ['olkkk'], 14: ['.olkk'], 15: ['..lk.']}
BIRD = {'up': ['m.....', '.m..mm', '..nn..'], 'mid': ['mm..mm', '..nn..'], 'down': ['..n...', '.mnnm.', 'm....m']}


def whales(T, art, p):
    dy = PLAN[art]['dy']
    x, y = 19, 41 + dy
    i = (p - 29) % BEATS
    if i < len(BREATH):
        rows, dx, fade = BREATH[i]
        T.sprite(rows, x + 3 + dx, y - 3 - (i > 4) - (i > 6), inks('nl_spear_breath', light=0.4 - fade))
    if p in DIVE:
        T.sprite(BACK[DIVE[p]], x, y, inks('nl_roof'))
        for q in (x - 1, x, x + 9):
            T.dot(q, y + 1, 'nl_sea', 6.0)
    if p in FLUKES:
        T.sprite(TAIL[FLUKES[p]], x + 1, y, inks('nl_roof'))
        for q in (x + 2, x + 6, x + 7):
            T.dot(q, y + 1, 'nl_sea', 6.0)
    x, y = 2, 38 + dy
    i = p - 10
    if 0 <= i < len(BREATH_FAR):
        rows, dx, fade = BREATH_FAR[i]
        T.sprite(rows, x + dx, y - 1 - (i > 4), inks('nl_spear_breath', light=-fade))
    if p in FAR:
        T.sprite(FAR[p], x, y, inks('nl_roof', light=0.6))


def birds(T, art, p):
    """Two seabirds on their way toward the sun."""
    line = [(66, 8), (40, 6), (20, 8), (-10, 5)] if art else [(66, 35), (40, 34), (28, 31), (14, 30), (-10, 30)]
    xs, ys = [a for a, _ in line][::-1], [b for _, b in line][::-1]
    for i, (start, low) in enumerate(((3, 0), (6, 3 if art else 0))):
        x = 66 - 3 * (p - start)
        if start <= p < start + 25 and (art or x <= 39):          # on the face they come out from behind the house
            T.sprite(BIRD[('up', 'mid', 'down', 'mid')[(p + 3 * i) // 2 % 4]], x, int(round(np.interp(x, xs, ys))) + low, inks('nl_roof', light=0.5 * i))


# the two who watch, from the side and from behind: h hair, s skin, c coat, d its shade, t legs; pointing while the tail is up
WATCHERS = [((32, 42), ['hh', 'sh', 'cd', 'cd', 'tt'], dict(h=('nl_wool', 1.4), s=('nl_skin', 8.0), c=('nl_yellow', 7.0), d=('nl_yellow', 4.6), t=('nl_denim', 1.6))),
            ((35, 42), ['hh', 'sh', 'cd', 'cd', 'tt'], dict(h=('nl_wool', 3.6), s=('nl_skin', 7.0), c=('nl_red', 6.0), d=('nl_red', 4.0), t=('nl_roof', 1.6)))]


def lamp(p):
    """How bright the lantern is: lit as the loop begins, out in the new daylight, and lit again."""
    return 9.0 - 7.5 * ease((p - 3) / 8) + 7.5 * ease((p - 21) / 8)


def frame_at(p, art):
    P = PLAN[art]
    A, B = still(art)
    T = Tones()
    over(T, A)
    path(T, art, p)
    surf(T, B, p, P['dy'])
    whales(T, art, p)
    birds(T, art, p)
    over(T, B)
    x, foot = P['house']
    T.sprite(HOUSE[art], x, foot, dict(INKS, L=('nl_spear_glass', lamp(p)), D=('nl_spear_glass', lamp(p) * 0.6)))
    for (a, b), rows, ink in WATCHERS:
        T.sprite(rows, a, b + P['dy'], ink)
    if 18 <= p <= 24:
        T.dot(31, 40 + P['dy'], 'nl_yellow', 6.0)
        T.dot(30, 39 + P['dy'], 'nl_skin', 8.0)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'headland')


def luminance(im):
    """The relative luminance of an n x n x 3 picture."""
    a = im / 255
    return np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4) @ np.array([0.2126, 0.7152, 0.0722])


if __name__ == '__main__':
    assert min(luminance(im)[4:25, 17:46].min() for im in film(False)) >= TEXT_MIN_LUMA
    skies = {'sunrise': [(y, pk.shade('nl_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
