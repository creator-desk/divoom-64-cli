"""greenwich-boardwalk: the floating boardwalk across the pond to the high dunes at Greenwich, for the Prince Edward Island series on a 64x64 LED panel.

The picture. A boardwalk of silver planks starts wide at our feet, low on the water, and crosses a blue-green pond in one long bend to the foot of high pale dunes: cream and rose sand, mauve on the faces turned left,
marram grass on their crowns, a strip of sea in the gap between them. The deck has a thin sunlit edge and a dark line of shade on the water, and no rail. The dunes lie in the pond in broad broken bands. Cattails stand in
both near corners, lily pads float at the right, and three small walkers are out on the planks: one in red with a camera at the edge, a parent in white and a child in yellow.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A swallow dips, touches the pond and leaves a ring, and the walker in red stands and looks down at it, then goes on. The other two walk along the
bend and away behind the grassy knoll. A second swallow touches the water at the right, a third skims far off, and one breath of wind leans the cattails. Each walker makes the same round once a loop at their own offset: out
from behind the left cattails, away behind the knoll (ROUND), so the loop closes with nobody twice in the picture.

The face. The shore lies seven rows lower and the dunes keep to the sides and below the date, so the text has plain sky. Nothing at x 10-54 above row 28 changes.

Helpers worth copying: Walk (a deck of constant width on still water from a hand-laid middle line, with its planks, lit edge and shade), dune and marram, pond (what stands behind it mirrored in its own ramp), ring, pad,
cattail, blade and clump, SWALLOWS."""
import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'greenwich-boardwalk'
FRAMES, SPEED = 48, 200
META = {"title": "Floating Boardwalk", "category": "nature",
        "description": "A boardwalk floats across a pond to the high pale dunes of Greenwich, Prince Edward Island. Walkers cross it, cattails sway and swallows dip to the water. #pei #dunes #pixelart"}
# the series' dark pair, for pale skies: a clock in deep field green and a date in red clay
TEXT = ('#08342C', '#5C120E')

# The series' ramps, as the opener (red_cliffs_cavendish.py) sets them, and this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # soft blue late-day sky: summer blue (0-2), soft blue (3-4), pale blue (5-6), pearl (7-8), cream (9-10)
    'pe_day': pk.make_ramp(['#4690DA', '#70AEE8', '#9CCAF0', '#C8E0F4', '#EEE8E6', '#FFF0D4']),
    # cream cloud: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'pe_cloud': pk.make_ramp(['#8A9CD4', '#B0BAE4', '#D6D2E8', '#F4E0DE', '#FFF0DA', '#FFFCF0']),
    # pale blue sea: deep (0-2), blue (3-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'pe_sea': pk.make_ramp(['#144E8E', '#2476B4', '#48A0D2', '#82C8E4', '#BCE4EE', '#F8F8EC']),
    # white paint, most of it in shade, foam and sails: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'pe_white': pk.make_ramp(['#4A72B8', '#7E9ED8', '#B2CAEC', '#DCE6F4', '#FFF6E6', '#FFFFF8']),
    # red clay, dry: earth banks and roads: plum (0-1), wine (2-3), red clay (4-5), clay rose (6-7), dusty rose (8-10)
    'pe_clay': pk.make_ramp(['#48183E', '#862C42', '#BA463C', '#DE7054', '#F4A282', '#FFD8BC']),
    # pale beach and dune sand: violet shade (0-2), mauve (3-4), rose (5-6), rose cream (7-8), sunlit (9-10)
    'pe_sand': pk.make_ramp(['#74508E', '#B27C96', '#E0A8A2', '#F6CCB6', '#FFE5CE', '#FFF8EA']),
    # marram grass: blue shade (0-1), sage green (2-4), silver green (5-6), straw (7-8), pale (9-10)
    'pe_marram': pk.make_ramp(['#184A60', '#34706C', '#669E74', '#A6C880', '#DEE4A4', '#FAF8D0']),
    # mint grass: blue shade (0-1), deep mint (2-3), green mint (4-5), mint (6-7), sunlit mint (8-10)
    'pe_grass': pk.make_ramp(['#0E4658', '#147660', '#36AA6E', '#76D28A', '#B8ECA4', '#F2FCC8']),
    # deep green field and potato leaf: blue shade (0-1), deep green (2-3), leaf green (4-6), light leaf (7-8), sunlit (9-10)
    'pe_field': pk.make_ramp(['#0A2A46', '#0E4C4E', '#1A7048', '#3C9A4C', '#86C45C', '#DEEE94']),
    # maple leaf and fern: blue shade (0-1), forest green (2-3), maple green (4-5), fern green (6-7), sunlit (8-10)
    'pe_maple': pk.make_ramp(['#103E52', '#1C6C56', '#42A04C', '#88CE54', '#CEEC78', '#FAFCC4']),
    # strawberries, red paint and red cloth: wine (0-1), dark red (2-3), berry red (4-5), coral (6-7), pale (8-10)
    'pe_berry': pk.make_ramp(['#480C3E', '#8C1444', '#CC1E40', '#F44C4A', '#FF8E80', '#FFD6C6']),
    # blue paint, boats and denim: navy (0-1), royal (2-3), clear blue (4-5), sky blue (6-7), pale (8-10)
    'pe_blue': pk.make_ramp(['#14225C', '#20488E', '#3078BE', '#60A8DE', '#A4D4F2', '#F0F8F4']),
    # yellow paint, boats and cloth: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    # mussel shells, cormorants, roofs and anything blue-black: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
    # fox, fur and hair: ink plum (0-1), dark brown (2-3), russet (4-5), orange (6), apricot (7-8), white fur (9-10)
    'pe_fox': pk.make_ramp(['#2C1234', '#6A2834', '#B24A2C', '#EA7A34', '#FFB87A', '#FFF0DE']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'pe_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # the pond with the dunes in it: deep blue-green (0-2), teal (3-5), blue lilac (6), rose silver (7-8), cream (9-10)
    'pe_greenwich_pond': pk.make_ramp(['#0C2C4A', '#16566E', '#2E8498', '#7FB0C4', '#D2C2CC', '#FAE2CA']),
    # weathered silver planks: ink violet (0-1), slate (2-3), lilac grey (4-5), silver (6-7), pale silver (8), sunlit edge (9-10)
    'pe_greenwich_deck': pk.make_ramp(['#241F4A', '#4C4C78', '#8684AE', '#B4B2CC', '#DAD4DC', '#FFF6E4']),
})
FINE = ('pe_day',)                    # ramps laid in quarter steps; the others in half steps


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


SUN = (0.86, -0.50)                   # toward the sun on the panel (right, down): late in the day on the right, off the panel and a little behind us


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


def sky(T, stops, glow=None, ramp='pe_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='pe_cloud', sun=1, seed=3):
    """A cream cloud low over the sea. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, cream toward the sun (1 right, -1 left) and lilac away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = 0.75 * sun * u - 0.65 * v
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own > 0.42, own > -0.12, own > -0.6], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


# ---- the two versions, each laid by hand

PLAN = {
    True: dict(
        shore=28, v=19.0, h=4.6, sky=[(0, 0.0), (6, 0.75), (14, 2.5), (21, 5.0)],
        cloud=dict(heads=[(22, 10, 2.6), (6, 9.4, 3.4), (17, 8.6, 4), (11, 7.4, 4.6)], base=10),
        left=dict(top=[(-6, 20), (1, 17), (7, 15.6), (12, 16), (17, 18.4), (22, 21.3), (28, 23.4), (36, 27)], edge=[(15, 5), (18, 6), (21, 10), (24, 11), (28, 16)]),
        great=dict(top=[(22, 25.5), (27, 23.6), (31, 20.4), (35, 15.6), (39, 11.4), (43, 9), (48, 7.9), (53, 8.2), (58, 10), (62, 12.6), (68, 16)], edge=[(6, 46), (9, 45.5), (12, 42.5), (16, 43), (20, 39), (24, 34.5), (28, 31)]),
        crown=[(35, 1), (38, 2), (41, 3), (45, 4), (49, 2.6), (53, 3), (57, 2), (60, 1), (63, 1)], cap=[(2, 1), (5, 3), (9, 4), (13, 3), (16, 1)],
        fore=dict(top=[(45, 28), (49, 25.4), (53, 22), (57, 19.4), (61, 18.4), (68, 18.6)], edge=[(18, 60), (20, 59.5), (23, 56), (26, 56), (29, 52)]), 
        tongues=[(50, 18, 4), (59, 23, 3)],
        knoll=[(36, 33), (38, 28.5), (40, 26), (43, 24), (47, 23.6), (51, 25), (56, 26.4), (64, 26)], spit=[(36, 32.4), (40, 33.2), (46, 33), (52, 31.6), (58, 30.4), (64, 29.6)],
        walk=[(26, 66), (18.6, 57), (12, 50), (9.6, 45), (12.6, 40.6), (21, 36.4), (31, 32.8), (43, 29.8)],
        sea=(20, 33, 22), reeds=0),
    False: dict(
        shore=35, v=26.5, h=3.9, sky=[(0, 0.5), (4, 0.9), (14, 1.5), (23, 2.75), (28, 5.5)],
        cloud=dict(heads=[], base=9),
        left=dict(top=[(-6, 25), (0, 22.4), (5, 21), (10, 21.8), (15, 25), (20, 27.8), (27, 30), (35, 33)], edge=[(20, 3), (23, 4), (26, 8), (30, 10), (35, 15)]),
        great=dict(top=[(22, 32.4), (28, 31), (34, 29), (40, 27.4), (45, 25.6), (49, 22), (53, 18.6), (57, 17), (61, 17.2), (68, 20)], edge=[(17, 56), (19, 55), (22, 52), (25, 52), (28, 47), (31, 41), (35, 36)]),
        crown=[(48, 2), (51, 4), (55, 5), (59, 4), (63, 5)], cap=[(0, 2), (3, 4), (7, 4), (11, 3), (14, 1)],
        fore=None,
        tongues=[(56, 23, 3)],
        knoll=[(36, 39), (38, 35.5), (40, 33), (43, 31.2), (47, 30.8), (51, 32), (56, 33.4), (64, 33)], spit=[(36, 38.6), (40, 39.2), (46, 39), (52, 38), (58, 37), (64, 36.2)],
        walk=[(26, 66), (18.6, 58.6), (12, 52.6), (9.6, 48.6), (12.6, 45), (21, 41.6), (31, 38.8), (43, 36.6)],
        sea=(19, 33, 29), reeds=2),
}


# ---- dunes

def dune(T, top, edge, foot, light=0.0, seed=1):
    """A high rounded dune of pale sand. top: its skyline as (column, row) points; edge: (row, column) points of the soft line where the shaded left face turns into the sun; foot: its lowest row."""
    up = curve(top, XX)
    on = (YY >= np.round(up)) & (YY <= foot) & (XX >= top[0][0]) & (XX <= top[-1][0])
    d = XX - curve(edge, YY) + 1.2 * (vn(XX, YY, 5.0, seed) - 0.5)
    down = np.clip((YY - up) / 18.0, 0, 1)
    lit = 8.6 - 1.4 * down - 0.04 * np.clip(d - 4, 0, 14) + 1.1 * (vn(XX * 0.6 - YY * 0.5, YY * 1.1, 6.0, seed + 4) - 0.5)
    dark = 2.4 + 1.5 * down + 0.8 * (vn(XX * 0.5 + YY * 0.4, YY, 5.0, seed + 2) - 0.5)
    s = np.select([d < -1.2, d < 0.2, d < 1.6], [dark, 4.4, 6.0], lit)
    T.put(on, 'pe_sand', whole(s + light, 1))
    return d


def marram(T, top, deep, d, light=0.0, seed=5):
    """Marram grass on a dune's crown: from the skyline down by the rows of deep ((column, rows) points) in uneven tongues, silver green in the sun and blue-green in the shade, with a few single blades standing over the crest."""
    c = np.arange(N)
    up = np.round(curve(top, c)).astype(int)
    xs, ys = zip(*deep)
    for x in c:
        if not xs[0] <= x <= xs[-1]:
            continue
        long = int(round(float(np.interp(x, xs, ys)) * (0.45 + 1.0 * float(vn(x, 0, 1.6, seed)))))
        for j in range(long):
            y = up[x] + j
            if 0 <= y < N:
                sun = d[y, x] > 0
                T.dot(x, y, 'pe_marram', (5.6 if sun else 2.6) + 1.2 * (j == 0) - 1.6 * (j == long - 1 and j > 0) + 1.2 * (float(vn(x, y, 1.5, seed + 1)) - 0.5) + light)
        if _hash(float(x), 1.0, seed) > 0.66:
            T.dot(x, up[x] - 1, 'pe_marram', 5.0 + light if d[max(0, up[x]), x] > 0 else 3.0)


# ---- the boardwalk

class Walk:
    """The boardwalk on the still pond, 2 m wide: its middle line laid by hand on the panel and carried through a small camera to the water in metres (row = v + h x scale, scale in pixels a metre), so that it narrows
    evenly with distance and people can be set on it."""

    def __init__(self, P, wide=2.1, f=64.0):
        self.v, self.h, self.f, self.wide = P['v'], P['h'], f, wide
        pts = P['walk']
        at = np.concatenate([[0], np.cumsum([math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])])])
        q = np.linspace(0, at[-1], 900)
        self.px, self.py = curve(list(zip(at, [p[0] for p in pts])), q), curve(list(zip(at, [p[1] for p in pts])), q)
        self.gx, self.gz = self.metres(self.px, self.py)
        self.m = np.concatenate([[0], np.cumsum(np.hypot(np.diff(self.gx), np.diff(self.gz)))])
        self.run = np.concatenate([[0], np.cumsum(np.hypot(np.diff(self.px), np.diff(self.py)))])          # pixels along it on the panel
        self.span = (float(self.run[self.px.argmin()]), float(np.interp(40.0, self.px[self.px.argmin():], self.run[self.px.argmin():])))
        self.ground = self.lie(XX, YY)

    def metres(self, x, row):
        z = self.f * self.h / np.maximum(0.8, np.asarray(row, float) - self.v)
        return (np.asarray(x, float) - 32) * z / self.f, z

    def lie(self, x, row):
        """For points of the panel: metres from the middle line (right of it positive), metres along it."""
        gx, gz = self.metres(x, row)
        dx, dz = gx[..., None] - self.gx, gz[..., None] - self.gz
        i = np.hypot(dx, dz).argmin(-1)
        tx, tz = np.gradient(self.gx), np.gradient(self.gz)
        side = np.take_along_axis(dx, i[..., None], -1)[..., 0] * tz[i] - np.take_along_axis(dz, i[..., None], -1)[..., 0] * tx[i]
        return np.sign(side) * np.take_along_axis(np.hypot(dx, dz), i[..., None], -1)[..., 0], self.m[i]

    @functools.lru_cache(maxsize=None)
    def mask(self, drop=0):
        """The share of each pixel the deck covers, the deck moved down by `drop` rows."""
        n, c = 4, 0
        for a in range(n):
            for b in range(n):
                y = YY - drop + (b + 0.5) / n - 0.5
                d, _ = self.lie(XX + (a + 0.5) / n - 0.5, y)
                c = c + ((np.abs(d) < self.wide / 2) & (y > self.v + 1))
        return c / n ** 2

    def lay(self, T):
        on = (self.mask() >= 0.5) & (YY >= self.py.min())
        sc = (YY - self.v) / self.h
        below = np.vstack([on[1:], on[-1:]])
        for t, (ramp, s) in enumerate(((None, 0), ('pe_greenwich_deck', 1.6), ('pe_greenwich_pond', 0.4), ('pe_greenwich_pond', 1.2))):
            if t:
                T.put((self.mask(t) >= 0.5) & (YY - t >= self.py.min()) & ~on & (t <= np.round(1.2 + sc / 5)), ramp, s)
        T.put(on, 'pe_greenwich_deck', 6.6)
        d, u = self.ground
        at, k = 0.0, 0
        while at < self.m[-1]:                                               # the planks, each a little lighter or darker than the next, their joints closer together with distance
            i = int(np.searchsorted(self.m, at))
            row, gap = self.py[i], float(np.interp(self.py[i], [40, 50, 63], [2.0, 2.4, 4.0]))
            j = i
            while j < len(self.m) - 1 and math.hypot(self.px[j] - self.px[i], self.py[j] - self.py[i]) < gap:
                j += 1
            here = on & (u >= at) & (u < self.m[j])
            T.step[here] += (0.35, -0.3, 0.1, -0.1)[k % 4]
            if row > 44:
                self.across(T, on, i, -1.5 if row > 52 else -1.0)
            at, k = self.m[j] + 1e-6, k + 1
        right = np.hstack([on[:, 1:], on[:, -1:]])
        T.put(on & ~below & (d < 0), 'pe_greenwich_deck', 4.8)               # the side away from the sun
        T.put(on & (~below | ~right) & (d > 0), 'pe_greenwich_deck', 9.0)    # the thin lit edge toward it
        return on

    def across(self, T, on, i, dark):
        """A joint between two planks: one unbroken line across the way at the point i of the middle line."""
        a, b = max(0, i - 6), min(len(self.m) - 1, i + 6)
        tx, tz = self.gx[b] - self.gx[a], self.gz[b] - self.gz[a]
        n = math.hypot(tx, tz)
        ends = []
        for side in (-1, 1):
            x, z = self.gx[i] + side * tz / n * self.wide * 0.56, self.gz[i] - side * tx / n * self.wide * 0.56
            ends.append((32 + x * self.f / z, self.v + self.f * self.h / z))
        (x0, y0), (x1, y1) = sorted(ends)
        for x in range(int(math.floor(x0)), int(math.ceil(x1)) + 1):
            y = int(math.floor((y0 + y1) / 2 + 0.28 * (y1 - y0) * ((x - x0) / max(1e-6, x1 - x0) - 0.5) + 0.5))      # flatter than it would be, for long unbroken runs
            if 0 <= x < N and 0 <= y < N and on[y, x]:
                T.step[y, x] = 6.6 + dark


@functools.lru_cache(maxsize=None)
def walk(art):
    return Walk(PLAN[art])


# ---- the pond

def pond(T, P, p=0):
    """The still pond: what stands behind it turned over in the water's own colours by its brightness, in broad level bands slipped in pairs of rows and broken by plain water, sinking into deep blue-green toward our feet."""
    im = np.zeros((N, N, 3))
    T.lay(im)
    g = (im @ np.array([0.299, 0.587, 0.114])) / 255
    shore = P['shore']
    for y in range(shore, N):
        d = y - shore
        own = float(np.interp(d, [0, 8, 20, 36], [4.4, 3.6, 2.8, 2.0]))
        k = d // 2
        slip = int(round(1.4 * math.sin(k * 2.3) + 0.7 * math.sin(2 * math.pi * p / BEATS - 1.1 * k)))
        up = max(0, shore - 1 - int(d * 0.92))
        for x in range(N):
            c = min(N - 1, max(0, x + slip))
            b = g[up, c]
            s = own
            near = min(1.0, d / 26.0)
            if b > 0.78:
                s = own + (8.4 - own) * (1 - 0.72 * near)
            elif b > 0.56:
                s = own + (5.2 - own) * (1 - 0.8 * near)
            elif b < 0.42:
                s = own - 1.2 * (1 - near)
            gap = float(vn(x / 9.0 + 0.11 * k, d * 0.9, 1.0, 7))
            if gap < 0.22 + 0.34 * near:
                s = own
            if d > 16 and float(vn(x / 7.0, d / 1.6, 1.0, 12)) > 0.74:
                s = own + 0.9
            T.dot(x, y, 'pe_greenwich_pond', whole(s, 2))


# half widths of a ring by age, each pixel an arc of a flat ellipse, open at both sides
RINGS = [(1.5, 0.5), (3, 1), (4.5, 1.6), (6, 2.1), (7.5, 2.6), (9, 3.0)]


def ring(T, x, y, age):
    """A ring spreading on the pond from (x, y): a pale near arc, a fainter far one, open at the sides."""
    if not 0 <= age < len(RINGS):
        return
    a, b = RINGS[age]
    for q in range(-int(a), int(a) + 1):
        h = b * math.sqrt(max(0.0, 1 - (q / a) ** 2))
        if abs(q) > 0.85 * a and age:
            continue
        for side in (1, -1):
            r, c = int(math.floor(y + side * h + 0.5)), int(x + q)
            if 0 <= c < N and 0 <= r < N and T.names[T.name[r, c]] == 'pe_greenwich_pond':
                T.dot(c, r, 'pe_greenwich_pond', max(T.step[r, c], (7.8 if side > 0 else 6.6) - 0.55 * age))


# lily pads: l lit far edge, m leaf, d its shaded side; a dark row of water goes under each
PADS = {7: ['..lll..', 'lmmmmml', '.dm.dd.'], 5: ['.lll.', 'dm.mm'], 4: ['.ll.', 'dmmd'], 3: ['ll.', 'dmm']}


def pad(T, x, y, wide, light=0.0):
    rows = PADS[wide]
    for q in range(1, wide):
        T.dot(x + q, y + 1, 'pe_greenwich_pond', 0.8)
    T.sprite(rows, x, y, dict(l=('pe_grass', 6.6), m=('pe_grass', 4.6), d=('pe_grass', 2.6)), light=light)


# ---- cattails

def blade(T, x, foot, tall, lean, wide=2, tone=3.6, sway=0.0, bend=2.6, ramp='pe_maple'):
    """One slim leaf from (x, foot), `tall` rows high, its tip carried `lean` columns over; two pixels wide below, lit on the right, one above."""
    for j in range(tall):
        u = j / max(1, tall - 1)
        c = int(math.floor(x + lean * u ** bend + sway * u ** 2 + 0.5))
        T.dot(c, foot - j, ramp, tone + 1.0 * u)
        if wide > 1 and u < 0.62:
            T.dot(c - 1, foot - j, ramp, tone - 1.7)


def cattail(T, x, foot, tall, lean, head=6, sway=0.0):
    """A cattail: a stiff thin stem, a brown sausage head two pixels wide, lit on its right, and a thin tip over it."""
    for j in range(tall):
        u = min(j, tall - 2 - head) / (tall - 1)                              # stiff from the head up
        c, y = int(math.floor(x + lean * u + sway * u ** 2 + 0.5)), foot - j
        if j >= tall - 2:
            T.dot(c, y, 'pe_marram', 6.2)
        elif j >= tall - 2 - head:
            T.dot(c, y, 'pe_fox', 3.3 if j < tall - 3 else 3.9)
            T.dot(c - 1, y, 'pe_fox', 1.6)
        else:
            T.dot(c, y, 'pe_maple', 4.4)


# the clumps, far leaves first. leaves: (column, foot, height, lean, width, tone); tails: (column, foot, height, lean, head)
NEAR_LEFT = dict(
    mass=[(0, 33), (1, 32), (2, 34), (3, 33), (4, 35), (5, 34), (6, 37), (7, 52), (8, 58)],
    leaves=[(1, 63, 40, -3, 2, 2.0), (6, 63, 35, 4, 2, 2.4), (3, 63, 31, 5, 2, 3.0), (4, 64, 25, -5, 2, 3.4), (7, 64, 17, 0, 1, 2.6)],
    tails=[(2, 60, 43, -1, 7), (4, 62, 36, 2, 6), (0, 62, 30, 1, 6)])
NEAR_RIGHT = dict(
    mass=[(57, 62), (58, 59), (59, 54), (60, 50), (61, 51), (62, 47), (63, 48)],
    leaves=[(62, 63, 27, 2, 2, 2.4), (59, 63, 22, -3, 2, 2.8), (61, 63, 30, -1, 2, 3.2), (57, 64, 12, -2, 2, 3.4), (63, 64, 19, -2, 2, 3.8)],
    tails=[(61, 62, 29, 0, 6), (58, 62, 21, -2, 5)])


def clump(T, C, p, late=0.0, down=0):
    """A stand of cattails in a near corner: a dark ragged heart that hides what passes behind it, then single leaves and heads that sway a pixel, one breath a loop."""
    for x, y in C['mass']:
        for r in range(y + down, N):
            T.dot(x, r, 'pe_maple', 1.0 + 0.9 * (_hash(float(x), float(r // 4), 3) > 0.6))
    for i, (x, f, h, lean, w, tone) in enumerate(C['leaves']):
        blade(T, x, f, h - down, lean, w, tone, sway=breeze(p, late + 0.02 * i) * (0.7 + 0.5 * (i % 2)))
    for i, (x, f, h, lean, head) in enumerate(C['tails']):
        cattail(T, x, f, h - down, lean, head, sway=breeze(p, late + 0.05 + 0.03 * i))


def breeze(p, late=0.0):
    """How far a tip is carried, in pixels: one slow breath to the left and back in a loop, at rest round frame 0."""
    u = (p / BEATS - 0.30 - late)
    return -1.5 * math.exp(-(u / 0.13) ** 2)


# ---- walkers

# people by their height in rows, seen from the side as they walk to the right: h hair, s skin, c top, d its shade, k camera or pack, t near leg, q far leg
WALKERS = {
    8: {'one': ['.hh.', '.hs.', '.cc.', 'dccs', 'dcc.', '.tt.', '.tq.', 't..q'], 'two': ['.hh.', '.hs.', '.cc.', 'dcc.', 'dcs.', '.tt.', '.tq.', '.tq.'],
        'look': ['....', '.hh.', '.chs', 'dcck', 'dccs', '.tt.', '.tq.', '.tq.']},
    7: {'one': ['.hh.', '.hs.', '.cc.', 'dccs', '.tt.', '.tq.', 't..q'], 'two': ['.hh.', '.hs.', '.cc.', 'dcs.', '.tt.', '.tq.', '.tq.']},
    6: {'one': ['.hh', '.hs', 'dcc', 'dcs', '.tq', 't.q'], 'two': ['.hh', '.hs', 'dcc', 'dcs', '.tt', '.tq']},
    5: {'one': ['.hs', 'dcc', 'dcc', '.tq', 't.q'], 'two': ['.hs', 'dcc', 'dcc', '.tt', '.tq']},
    4: {'one': ['hs', 'dc', 'dc', 'tq'], 'two': ['hs', 'dc', 'dc', 'tt']},
    3: {'one': ['hs', 'dc', 'tq'], 'two': ['hs', 'dc', 'tt']},
}
# the three who make the round: hair, skin, top, its shade, legs, height in metres
CAST = {
    'camera': dict(h=('pe_fox', 1.6), s=('pe_skin', 7.4), c=('pe_berry', 5.2), d=('pe_berry', 3.2), k=('pe_fox', 0.4), t=('pe_blue', 2.4), q=('pe_blue', 1.4), tall=1.75),
    'parent': dict(h=('pe_fox', 0.8), s=('pe_skin', 4.8), c=('pe_white', 8.6), d=('pe_white', 6.2), t=('pe_blue', 3.0), q=('pe_blue', 1.8), tall=1.75),
    'child': dict(h=('pe_fox', 3.8), s=('pe_skin', 8.0), c=('pe_butter', 6.6), d=('pe_butter', 4.2), t=('pe_berry', 3.2), q=('pe_berry', 2.2), tall=1.3),
}
# each one's whole round as (pose, share of the way from the cattails to the knoll): out from behind the cattails, along the bend and away behind the knoll; nothing is drawn in between
ROUND = {
    'camera': [(-8, -0.02), (-3, 0.24), (7, 0.24), (20, 1.0)],
    'parent': [(-19, -0.02), (6, 1.0)],
    'child': [(-16, -0.02), (9, 1.0)],
}


def at(who, p):
    """Where someone is at pose p: a share of the way, or None while hidden; and whether they stand still."""
    R = ROUND[who]
    for q in (p - BEATS, p, p + BEATS):
        if R[0][0] <= q <= R[-1][0]:
            u = float(np.interp(q, [a for a, _ in R], [b for _, b in R]))
            v = float(np.interp(q - 1, [a for a, _ in R], [b for _, b in R]))
            return u, abs(u - v) < 1e-6
    return None, False


def place(W, u):
    """The point of the walk at a share u of the stretch people use: from its westernmost bend to the knoll."""
    a, z = W.span
    q = a + u * (z - a)
    return float(np.interp(q, W.run, W.px)) - 5.5 * (1 - float(ease(u / 0.22))), float(np.interp(q, W.run, W.py))


def walker(T, W, who, p):
    u, still = at(who, p)
    if u is None:
        return
    x, y = place(W, u)
    C = CAST[who]
    size = int(np.clip(round(C['tall'] * (y - W.v) / W.h), 3, 8))
    pose = 'look' if still and size == 8 and 0 <= (p + 1) % BEATS <= 7 else 'two' if still or p % 2 else 'one'
    rows = WALKERS[size][pose]
    x0, foot = int(math.floor(x + 0.5)) - 1, int(math.floor(y + 0.5)) + (1 if who == 'camera' else 0)
    if x0 > 36 or x0 < 6:
        return                                                               # behind the knoll or the cattails but for a sliver
    T.sprite(rows, x0, foot, {k: v for k, v in C.items() if k != 'tall'})


# ---- swallows

# a barn swallow by pose, flying to the right, with the row its body lies on: b blue-black back, w wing, t the forked tail, r the rust throat, c its cream belly. One long wing shows, the other is short or hidden, so that
# no pose is a cross or an aeroplane
SWALLOWS = {
    'glide': (2, ['..w....', '...w...', 't..bbr.', '.bbbbc.', '..ww...', 'ww.....']),
    'up': (3, ['w......', '.ww....', '..ww...', 't.bbbr.', '.bbbc..', 't......']),
    'down': (1, ['t......', '.bbbbr.', 'tbwwbc.', '..ww...', '..w....', '.w.....']),
    'dip': (3, ['..w....', '..ww...', 't..w...', '.tbbb..', '..cbbr.', '...c...']),
    'turn': (2, ['.....w.', '....ww.', 'wwbbw..', '..bbb..', '.t.t...']),
    'farup': (2, ['w...', '.ww.', '.bbb', 't...']),
    'fardown': (1, ['t...', '.bbb', '.ww.', 'w...']),
}
SWALLOW_INK = dict(b=('pe_mussel', 1.6), w=('pe_mussel', 0.8), t=('pe_mussel', 0.8), r=('pe_clay', 4.6), c=('pe_sand', 8.0))


# each swallow's round: (pose of the loop, column of its breast, its row, drawing, flying left); a pose not listed is off the panel
FLIGHTS = [
    [(0, 33, 40, 'up', 1), (1, 30, 43, 'dip', 1), (2, 27, 46, 'dip', 1), (3, 27, 47, 'turn', 0), (4, 31, 47, 'up', 0), (5, 36, 46, 'down', 0), (6, 41, 45, 'up', 0), (7, 46, 45, 'glide', 0), (8, 51, 44, 'glide', 0), (9, 56, 43, 'up', 0),
     (10, 61, 42, 'down', 0), (11, 66, 41, 'up', 0), (22, 66, 46, 'up', 1), (23, 62, 47, 'glide', 1), (24, 58, 47, 'glide', 1), (25, 54, 46, 'down', 1), (26, 51, 45, 'up', 1), (27, 48, 43, 'down', 1), (28, 45, 42, 'up', 1),
     (29, 42, 41, 'glide', 1), (30, 39, 40, 'glide', 1), (31, 36, 39, 'down', 1)],
    [(10, 66, 51, 'up', 1), (11, 62, 51, 'glide', 1), (12, 58, 50, 'down', 1), (13, 54, 49, 'up', 1), (14, 50, 47, 'dip', 1), (15, 47, 48, 'dip', 1), (16, 43, 47, 'up', 1), (17, 39, 45, 'down', 1), (18, 36, 43, 'up', 1),
     (19, 35, 40, 'turn', 0), (20, 38, 38, 'up', 0), (21, 42, 37, 'down', 0), (22, 46, 37, 'up', 0), (23, 51, 36, 'glide', 0), (24, 56, 35, 'glide', 0), (25, 61, 35, 'up', 0), (26, 66, 34, 'down', 0)],
    [(25, 65, 38, 'farup', 1), (26, 63, 38, 'farup', 1), (27, 61, 38, 'fardown', 1), (28, 59, 37, 'farup', 1), (29, 57, 37, 'farup', 1), (30, 55, 37, 'fardown', 1), (31, 53, 36, 'farup', 1), (0, 51, 36, 'farup', 1),
     (1, 49, 36, 'fardown', 1), (2, 48, 37, 'farup', 1), (3, 48, 38, 'farup', 0), (4, 50, 38, 'fardown', 0), (5, 53, 38, 'farup', 0), (6, 56, 37, 'farup', 0), (7, 59, 37, 'fardown', 0), (8, 62, 36, 'farup', 0), (9, 65, 36, 'farup', 0)],
]
TOUCHES = [(2, 27, 48), (15, 45, 50)]                                      # when and where one touches the pond: (pose, column, row)


def swallow(T, x, y, pose, left, low):
    """A swallow with its breast at (x, y), and under it, `low` rows down, the dark fleck of its image."""
    own, rows = SWALLOWS[pose]
    for q in range(3 if len(rows[0]) > 4 else 2):
        c, r = x - 1 + q, y + low
        if low > 2 and 0 <= c < N and 0 <= r < N and T.names[T.name[r, c]] == 'pe_greenwich_pond':
            T.dot(c, r, 'pe_greenwich_pond', max(0.8, T.step[r, c] - 1.6))
    wide = len(rows[0])
    T.sprite(rows, x - (wide // 2 - 1 if left else wide // 2), y - own + len(rows) - 1, SWALLOW_INK, flip=bool(left))


# ---- the picture

def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    s0 = P['shore']
    sky(T, P['sky'])
    if P['cloud']['heads']:
        cloud(T, P['cloud']['heads'], P['cloud']['base'])
    a, z, r = P['sea']
    T.put((XX >= a) & (XX <= z) & (YY >= r) & (YY < s0), 'pe_sea', 4.0)
    d = dune(T, P['left']['top'], P['left']['edge'], s0 - 1, light=-0.4, seed=3)
    marram(T, P['left']['top'], P['cap'], d, light=-0.4, seed=11)
    d = dune(T, P['great']['top'], P['great']['edge'], s0 - 1)
    marram(T, P['great']['top'], P['crown'], d)
    if P['fore']:
        dune(T, P['fore']['top'], P['fore']['edge'], s0 - 1, light=0.2, seed=8)
    for x, y, w in P['tongues']:                                          # single tufts on the open sand
        for q in range(w):
            T.dot(x + q, y, 'pe_marram', 3.4 if q < w - 1 else 4.6)
            if 0 < q < w - 1 or w == 3 and q == 2:
                T.dot(x + q, y - 1, 'pe_marram', 5.4)
    foot = s0 - 2 - np.round(1.4 * vn(np.arange(N), 0 * np.arange(N), 4.0, 9) + 0.2)   # the green strip along the shore
    for x in range(N):
        for y in range(int(foot[x]), s0):
            T.dot(x, y, 'pe_marram' if y == int(foot[x]) else 'pe_field', (4.4 if y == int(foot[x]) else 2.6) + 0.8 * (_hash(float(x), float(y), 2) - 0.5))
    pond(T, P, p)
    w = walk(art)
    behind = (w.mask(-2) > 0.3) | (w.mask(-1) > 0.3)                          # plain water along the far side, so that the deck stands clear of the pale reflections
    T.step = np.where(behind & (T.name == T.index('pe_greenwich_pond')), np.minimum(T.step, 3.0), T.step)
    w.lay(T)
    for who in ('child', 'parent', 'camera'):
        walker(T, w, who, p)
    up = curve(P['knoll'], XX)                                               # the grassy knoll the walk ends behind
    low = np.round(curve(P['spit'], XX))
    on = (YY >= np.round(up)) & (YY <= low) & (XX >= P['knoll'][0][0])
    n = vn(XX + 0.6 * YY, YY * 1.4, 2.2, 21)
    T.put(on, 'pe_marram', whole(3.4 + 2.0 * (n - 0.4) + 1.4 * (YY - up < 1.2) - 1.0 * (low - YY < 3), 1))
    T.put(on & (YY == low), 'pe_field', 2.0)
    for x, y, k in LILIES:
        pad(T, x, y, k)
    down = s0 - 28 - (2 if not art else 0)
    for q, x, y in TOUCHES:
        ring(T, x, y + down, (p - q) % BEATS)
    for i, way in enumerate(FLIGHTS):
        for q, x, y, pose, left in way:
            if q == p:
                swallow(T, x, y + down, pose, left, 2 + int(min(abs(p - t) if abs(p - t) < 16 else 32 - abs(p - t) for t, *_ in TOUCHES)) if i < 2 else 4)
    clump(T, NEAR_LEFT, p, down=P['reeds'])
    clump(T, NEAR_RIGHT, p, 0.12, down=P['reeds'])
    return T


LILIES = [(46, 62, 7), (40, 60, 5), (49, 57, 5), (53, 60, 3), (45, 58, 3)]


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'walkers')


if __name__ == '__main__':
    skies = {'late day': [(y, pk.shade('pe_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
