"""iceberg-alley: a tall arched iceberg off a small painted village at sunrise, the opener of the Newfoundland and Labrador series.

The picture. Just after sunrise, the sun low on the left. One great iceberg stands on a calm blue-green sea: a high peak on the left, a lower broad shoulder on the right, a true arch between them with
peach sky and sea in it. Its planes are big and flat, apricot-white toward the sun, turquoise and cobalt in shade, with a deep blue vein, two threads of meltwater and a turquoise glow under the waterline.
On the right five small wooden houses in white, green, red, yellow and blue stand on a green slope over dark bare rock, one window lit. Two people sit in a small open boat, well clear of the ice.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Quiet; a piece of ice slips from the lip of the arch and drops into the opening with one soft splash; two gulls lift off their
skerry and wheel low over the water; a ring spreads toward us and rocks the boat; a window lights in the red house; the gulls settle, the window dims, and the scar pales back to the tone of the ice.

How the loop closes: the meltwater slides 2 px a pose in a run of 16, so 32 poses are four runs; everything else returns to its place.

The face. The peak stands in the left side column, cut by the panel's edge, and the bridge of the arch passes below the date; clock and date lie on plain sky. Nothing at x 10-54 above row 28 changes.

For the rest of the series.

Text. Day and evening: TEXT, a clock in shaded house red and a date in iceberg cobalt, dark on pale; every pixel behind it has relative luminance TEXT_MIN_LUMA or more. Dusk and night: TEXT_DARK, a clock
in pale ice and a date in house yellow, light on dark; TEXT_DARK_MAX_LUMA or less. SAFE and SAFE_DARK give each ramp's limit, and both are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). Light comes from low on the left (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); over (one painting on another); poly (a mask); along (a path); trace (a thin clean line);
- sky, cloud_bars, fog (silver banks), far_coast;
- sea (level bands), dashes (light on water), mirror (what stands above, turned over on the water's own ramp) with slip (its sway), ring (a spreading ripple);
- berg (planes and veins laid by hand), foot (its glow under water), melt (a thread of water);
- house (a small wooden house seen on its corner), rock (a bare shore with leaning faces and a green top);
- BOAT with boat (it rocks in three parts), GULL in four poses with flight, PEOPLE with PEOPLE_INK;
- uncross (breaks small plus shapes), inks, curve, vn, ease, whole, colours, beat.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'iceberg-alley'
FRAMES, SPEED = 48, 200
META = {"title": "Iceberg Alley", "category": "nature",
        "description": "A tall arched iceberg drifts past a little painted village in Newfoundland at sunrise, meltwater pouring off it, a small boat "
                       "keeping its distance. #newfoundland #iceberg #pixelart"}
# the series' day and evening pair, dark on pale: a clock in the red of a shaded house wall and a date in iceberg cobalt
TEXT = ('#4C0C1E', '#0A2460')
# the series' dusk and night pair, light on dark: a clock in pale ice and a date in house yellow
TEXT_DARK = ('#D6F4FF', '#FFD262')
TEXT_MIN_LUMA, TEXT_DARK_MAX_LUMA = 0.30, 0.095
# the lowest step of each ramp that is safe behind TEXT, and the highest that is safe behind TEXT_DARK
SAFE = {'nl_sky': 0.0, 'nl_evening': 0.2, 'nl_night': 8.3, 'nl_ice': 3.9, 'nl_berg': 0.0, 'nl_glow': 4.5, 'nl_sea': 5.5, 'nl_sea_dusk': 7.2, 'nl_fog': 0.1,
        'nl_rock': 6.9, 'nl_green': 4.9, 'nl_spruce': 7.3, 'nl_red': 6.7, 'nl_yellow': 3.0, 'nl_paint_green': 5.3, 'nl_blue': 5.8, 'nl_white': 1.5, 'nl_wood': 5.8,
        'nl_roof': 7.1, 'nl_lamp': 4.7, 'nl_lamplit': 6.8, 'nl_night_ground': 7.9, 'nl_skin': 5.7, 'nl_wool': 5.2, 'nl_denim': 6.3}
SAFE_DARK = {'nl_sky': None, 'nl_evening': None, 'nl_night': 4.9, 'nl_ice': 0.9, 'nl_berg': None, 'nl_glow': 1.6, 'nl_sea': 2.7, 'nl_sea_dusk': 4.3, 'nl_fog': None,
             'nl_rock': 3.9, 'nl_green': 1.7, 'nl_spruce': 4.2, 'nl_red': 3.0, 'nl_yellow': 0.3, 'nl_paint_green': 2.2, 'nl_blue': 2.9, 'nl_white': None, 'nl_wood': 2.7,
             'nl_roof': 4.3, 'nl_lamp': 2.2, 'nl_lamplit': 4.1, 'nl_night_ground': 5.3, 'nl_skin': 2.8, 'nl_wool': 2.4, 'nl_denim': 3.9}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and clear day sky: cool blue (0-2), ice blue (3-4), pale rose (5-6), peach (7-8), soft gold (9-10)
    'nl_sky': pk.make_ramp(['#6099DA', '#86B6E8', '#BCD8F0', '#F0D6DC', '#FFCCA4', '#FFEAB0']),
    # evening sky: blue (0-2), periwinkle (3-4), rose (5-6), apricot (7-8), gold (9-10)
    'nl_evening': pk.make_ramp(['#6C94D4', '#9CACE0', '#CCB8DC', '#F4B4B4', '#FFC084', '#FFE49C']),
    # dusk and night sky: ink blue (0-2), deep blue (3-4), steel blue (5-6), cold lilac (7-8), rose ember (9-10)
    'nl_night': pk.make_ramp(['#081434', '#10285C', '#1E4484', '#4668A8', '#8C8CC0', '#E4A8A8']),
    # iceberg ice in shade: cobalt (0-2), blue (3), turquoise (4-5), pale aqua (6-7), cold white (8-10)
    'nl_ice': pk.make_ramp(['#163E94', '#1C6CBC', '#2EA4CC', '#7CD0DC', '#C4ECEE', '#F4FCF8']),
    # iceberg ice in low sun: clear blue (0-1), pale blue (2-3), rose (4), apricot (5-6), cream (7-8), warm white (9-10)
    'nl_berg': pk.make_ramp(['#6CA8DC', '#A8C8EC', '#E4CCDC', '#FFD2B4', '#FFEAD0', '#FFFDF6']),
    # ice under water, shallows over sand: deep teal (0-2), teal (3-4), turquoise (5-6), glowing aqua (7-8), pale mint (9-10)
    'nl_glow': pk.make_ramp(['#0C3A60', '#0E6484', '#1498A8', '#3CCCC4', '#90ECD8', '#E0FFF0']),
    # sea by day: deep blue-green (0-2), sea blue-green (3-4), clear teal (5-6), pale aqua (7-8), peach shine (9-10)
    'nl_sea': pk.make_ramp(['#0C2C54', '#124C70', '#237894', '#68AEBC', '#C0DCD8', '#FFE2BC']),
    # sea at dusk and by night: ink (0-2), night blue (3-4), steel (5-6), lilac shine (7-8), rose gold (9-10)
    'nl_sea_dusk': pk.make_ramp(['#081838', '#12305C', '#265284', '#5C7CAC', '#B4A4C4', '#FFCCA8']),
    # fog, silver and not grey: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'nl_fog': pk.make_ramp(['#6C98C4', '#94B8D8', '#B8D2E6', '#D6E6EE', '#ECF2F0', '#FFFAEC']),
    # bare wet rock: ink violet (0-2), slate plum (3-4), warm slate (5-6), rosy stone (7-8), sunlit edge (9-10)
    'nl_rock': pk.make_ramp(['#141C40', '#30345C', '#585478', '#8C7C90', '#CCA89C', '#FFDCB4']),
    # summer green, grass and low heath: deep teal (0-2), green (3-4), fresh green (5-6), yellow-green (7-8), sunlit (9-10)
    'nl_green': pk.make_ramp(['#0E3C50', '#1C6850', '#3C944C', '#80BC50', '#C8DC6C', '#F8F2A8']),
    # spruce: ink teal (0-2), spruce (3-5), light green (6-7), sunlit tips (8-10)
    'nl_spruce': pk.make_ramp(['#0A2440', '#103C4C', '#1C5C54', '#3C8458', '#88B468', '#E4DC94']),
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
    # ground, rock and grass by night, no lamp: ink (0-2), blue (3-5), blue-green (6-7), moonlit silver (8-10)
    'nl_night_ground': pk.make_ramp(['#081430', '#10264C', '#1A4068', '#346888', '#70A0B0', '#C4DCD8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'nl_skin': pk.make_ramp(['#3C1C2C', '#6C3830', '#A45C40', '#D88C60', '#F8BC90', '#FFE4C8']),
    # plain warm cloth, sweaters and oilskin: plum (0-1), rust (2-4), orange ochre (5-6), oat (7-8), cream (9-10)
    'nl_wool': pk.make_ramp(['#3C1C40', '#7C3844', '#C06040', '#E8944C', '#F4CC8C', '#FFF4DC']),
    # plain cool cloth, denim and jackets: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'nl_denim': pk.make_ramp(['#101838', '#1C305C', '#34588C', '#6890B8', '#B0CCDC', '#FCF4E4']),
})
FINE = ('nl_sky', 'nl_evening', 'nl_night')          # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.94, -0.34)                  # toward the sun: low on the left, at the horizon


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


# ---- sky, fog and far land

def sky(T, stops, glow=None, ramp='nl_sky'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def cloud_bars(T, bars, ramp='nl_fog'):
    """Long level bars of cloud: (from column, to column, row of the underside, depth, step of the body). Level below, stepped above, tapering at both ends, the underside lit."""
    for i, (a, b, row, deep, step) in enumerate(bars):
        u = (XX - a) / (b - a)
        tall = np.maximum(1, np.round(deep * np.clip(np.sin(math.pi * np.clip(u, 0, 1)) * 1.5, 0, 1) * (0.55 + 0.75 * vn(XX, 0 * XX, 9.0, i))))
        on = (u >= 0) & (u <= 1) & (YY <= row) & (YY > row - tall)
        T.put(on, ramp, whole(step + 1.4 * (YY == row), 2))


def fog(T, puffs, ramp='nl_fog', lit=8.6, seed=0):
    """A low bank of silver fog laid as steps of its own ramp (never blended, so it cannot go grey): puffs (x, row of the middle, half width, half height), far ones first, pearl on the crest and
    silver blue below, on a level foot. Puffs at least 10 px in half width and unlike in height, or it is cotton wool."""
    for i, (cx, cy, rx, ry) in enumerate(puffs):
        x, y = (XX - cx) / rx, (YY - cy) / (ry * (0.8 + 0.4 * vn(XX, 0 * XX, 5.0, seed + i)))
        on = (x * x + np.where(y < 0, y * y, 0) <= 1) & (y <= 0.9)
        T.put(on, ramp, whole(np.clip(lit - 3.4 * ease((y + 0.75) / 1.5), 0, 10), 1))


def far_coast(T, crest, foot, step=2.0, ramp='nl_fog'):
    """A low far shore in one flat tone: crest (column, row) points, a level foot, its lowest row a step and a half paler in the haze."""
    top = np.round(curve(crest, XX))
    on = (XX >= crest[0][0]) & (XX <= crest[-1][0]) & (YY >= top) & (YY <= foot)
    T.put(on, ramp, step + 1.5 * (YY == foot))


# ---- the sea

def sea(T, top, bands, ramp='nl_sea', seed=2):
    """Calm water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


def dashes(T, rows, p=0, ramp='nl_sea'):
    """Level dashes of light lying still on water: rows of (row, [(first column, length), ...], step). Each row swells and dims by under a step once a loop, one row after the other."""
    for i, (y, marks, step) in enumerate(rows):
        lift = 0.9 * math.sin(2 * math.pi * p / BEATS + 1.9 * i)
        for x, long in marks:
            for q in range(x, x + long):
                T.dot(q, y, ramp, step + lift)


def slip(p, seed=0, reach=1.0):
    """How far each row of a reflection is shifted at pose p: whole pixels, in pairs of rows, more toward us, each pair swaying once a loop."""
    pair = np.floor(np.arange(N) / 2)
    return np.round(reach * (0.9 * np.sin(pair * 2.4 + seed) + 0.7 * np.sin(2 * math.pi * p / BEATS + pair * 1.7))).astype(int)


def mirror(T, src, line, p=0, deep=20, ramp='nl_sea', keep=(), low=1.0, span=6.5, squash=1.0, seed=3, gaps=0.5):
    """What stands above a waterline turned over in calm water. src: a painting (Tones) of that thing alone; line: its waterline, a row or (column, row) points; deep: the rows after which it is gone.
    Every colour is laid along the water's own ramp by its brightness (from step `low`, `span` steps up), so that ice and gold never turn khaki; ramps named in `keep` (house paint) stay themselves,
    two steps darker. Rows slip in pairs, and level pieces of plain water open toward us."""
    im = np.zeros((N, N, 3))
    src.lay(im)
    g = (im @ np.array([0.299, 0.587, 0.114])) / 255
    sl = slip(p, seed)
    edge = np.round(np.interp(XX[0], *zip(*line))) if isinstance(line, (list, tuple)) else np.full(N, float(line))
    for y in range(N):
        for x in range(N):
            d = y - int(edge[x])
            if not 0 <= d < deep:
                continue
            c = min(N - 1, max(0, x + (int(sl[y]) if d > 1 else 0)))
            up = int(edge[c]) - 1 - int(d * squash)
            if up < 0 or src.step[up, c] < 0:
                continue
            u = d / deep
            if _hash(float((x + 3 * (y // 2 % 5)) // 5), float(y), seed) < gaps * (u * 1.5 - 0.1):
                continue
            name = src.names[src.name[up, c]]
            if name in keep:
                T.dot(x, y, name, src.step[up, c] - 2.0 - 1.0 * u)
            else:
                at = T.step[y, x] if T.step[y, x] >= 0 else 3
                T.dot(x, y, ramp, whole(at + (low + span * g[up, c] - at) * (1 - u ** 1.6), 2))


# ---- the iceberg

def berg(T, B):
    """The iceberg: flat planes laid by hand, B['planes'] a list of (ramp, step, corners), inside B['outline'] and outside B['arch']; then its veins, B['veins'] of (points, step), one pixel wide. Returns its mask."""
    body = poly(B['outline']) & ~poly(B['arch'])
    T.put(body, 'nl_ice', 4)
    for ramp, step, pts in B['planes']:
        T.put(body & poly(pts), ramp, step)
    for pts, step in B['veins']:
        for x, y in trace(pts, False):
            if body[min(N - 1, max(0, y)), min(N - 1, max(0, x))]:
                T.dot(x, y, 'nl_ice', step)
    return body


def foot(T, B, line, deep=4, spread=2):
    """The glowing foot of a berg under the water: under each of its legs a ragged shelf a little wider than the ice, brightest at the waterline and gone after `deep` rows."""
    wet = (poly(B['outline']) & ~poly(B['arch']))[line - 1]
    for d in range(deep):
        reach = spread - 0.7 * d
        for x in range(N):
            near = min([abs(x - q) for q in range(N) if wet[q]])
            if near <= reach + 1.6 * (_hash(float(x // 3), float(d), 7) - 0.5) and (d < 2 or _hash(float(x // 4), float(d), 9) > 0.3 * (d - 1)):
                T.dot(x, line + d, 'nl_glow', 7.8 - 1.2 * d - 0.5 * near)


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


def melt(T, path, p, wide=1, phase=0, run=16, top=8.4):
    """A thread of meltwater along hand-laid (column, row) points: bright beads sliding down it 2 px a pose in a run of `run` pixels, one tone paler than blue between them, so that it never breaks; `wide` 2 gives it a
    second, cooler column on the right."""
    for i, (x, y) in enumerate(trace(path, False)):
        w = math.cos(2 * math.pi * ((i - 2 * p + phase) % run) / run)
        T.dot(x, y, 'nl_ice', top + 1.3 * w)
        if wide > 1 and i > 2:
            T.dot(x + 1, y, 'nl_ice', top - 2.4 + 1.2 * w)


# ---- the village

def house(T, x, base, front, side, tall, pitch, ramp, light=0.0, windows=(), lit=(), trim=True):
    """A small plain wooden house seen on its corner, the sun on the left: the gable end (front columns wide, lit) and the long side (side columns, in shade) under one pitched roof of nl_roof.
    x: its left column; base: the row of its foot; tall: rows of wall; pitch: rows of roof. windows, lit: (column from x, rows above the foot, height) of dark and of lamplit panes, one pixel wide. Put no
    two at one height on one wall, or the house has eyes. side=0 gives a gable end alone, front=0 a long side alone. At night: light=-3 to -4.5 and trim=False."""
    top = base - tall + 1
    half = (front - 1) / 2
    for y in range(top, base + 1):
        for q in range(front + side):
            T.dot(x + q, y, ramp, (7.2 if q < front else 4.0) + light - (0.8 if y == base else 0) + (0.6 if 0 < q < front and y == top and tall > 3 else 0))
        if trim and front and tall > 2:
            T.dot(x, y, 'nl_white', 8.6)
    for k in range(1, pitch + 1):
        cut = int(round(half * k / pitch)) if front else 0
        for q in range(cut, front + side + (1 if side else 0) - (cut if side == 0 else cut // 2)):
            inside = q < front - cut
            T.dot(x + q, top - k, ramp if inside else 'nl_roof', (7.6 + light) if inside else (2.6 + (0.8 if k == pitch else 0)))
        if front:
            T.dot(x + cut - (1 if k == 1 else 0), top - k, 'nl_roof', 6.6)          # the sunlit edge of the roof
            T.dot(x + cut, top - k, 'nl_roof', 6.6)
    for panes, name, step in ((windows, 'nl_roof', 1.6), (lit, 'nl_lamp', 7.8)):
        for q, up, h in panes:
            for j in range(h):
                T.dot(x + q, base - up - j, name, step)


def rock(T, crest, foot_, faces, ramp='nl_rock', step=2.4, grass=0):
    """A low bare rocky shore: crest and foot_ (column, row) lines; faces: hand-laid cuts (column at the crest, column at the foot, step of the face to the right of it), so that every plane leans; a lit rim on the
    crest, a dark wet row at the water, and `grass` rows of green on top with a ragged hem."""
    top, low = np.round(np.interp(XX, *zip(*crest))), np.round(np.interp(XX, *zip(*foot_)))
    on = (XX >= crest[0][0]) & (XX <= crest[-1][0]) & (YY >= top) & (YY <= low)
    u = np.clip((YY - top) / np.maximum(1, low - top), 0, 1)
    s = np.full((N, N), step)
    for a, b, tone in faces:
        s = np.where(XX >= a + (b - a) * u, tone, s)
    ledge = np.abs(((YY - 0.35 * XX) % 5) - 2) < 0.5                      # tilted joints, half a step
    T.put(on, ramp, whole(s - 0.8 * ledge + 2.4 * (YY == top), 2))
    T.put(on & (YY >= low), ramp, 0.6)
    if grass:
        hem = grass + (vn(XX, 0 * XX, 2.2, 4) > 0.5)
        T.put(on & (YY < top + hem) & (YY < low - 1), 'nl_green', whole(np.clip(5.0 + 2.0 * (YY == top) - 0.6 * (YY - top), 2.0, 8), 2))


# ---- what is alive, all drawn by hand

# an open boat heading left with two people sitting in it: w pale rail, r hull, d hull in shade, k outboard; a and c jackets, h hair, f face
BOAT = {'hull': ['w...........', 'wwwwwwwwwwwk', '.rrrrrrrrrrk', '..ddddddddd.'],
        'crew': ['...hh...nn..', '...fh...gn..', '..aaa..ccc..', '..aaa..ccc..']}
BOAT_INKS = dict(w=('nl_white', 8.6), r=('nl_yellow', 5.6), d=('nl_yellow', 2.0), k=('nl_roof', 1.0), a=('nl_red', 5.0), c=('nl_denim', 6.0), h=('nl_roof', 0.6), n=('nl_wool', 1.6),
                 f=('nl_skin', 8.0), g=('nl_skin', 5.4))


def boat(T, x, y, tip=0):
    """The open boat with its two people, its lowest row on row y, its broken reflection below. It rocks in three parts, so that the hull stays one line: tip 1 lifts the bow a row and sinks the stern one, -1 the other way."""
    def dy(i):
        return (-tip if i < 4 else tip if i > 7 else 0)
    for rows, base in ((BOAT['crew'], y - 2), (BOAT['hull'], y)):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in BOAT_INKS and base - len(rows) + 1 + j + dy(i) <= y:
                    T.dot(x + i, base - len(rows) + 1 + j + dy(i), *BOAT_INKS[ch])
    for i in range(1, 11):                                   # the dark line where it sits in the water, then the hull in pieces
        T.dot(x + i, y + 1 + min(0, dy(i)), 'nl_sea', 0.4)
    for row, a, b, name, step in ((2, 2, 8, 'nl_yellow', 3.6), (2, 9, 11, 'nl_yellow', 3.0), (3, 4, 6, 'nl_red', 3.0), (3, 8, 10, 'nl_denim', 4.0), (4, 3, 8, 'nl_sea', 5.0)):
        for i in range(a, b):
            T.dot(x + i + (tip if row > 2 else 0), y + row, name, step)


# a gull: standing, then three wing poses. w white, g wing grey, k dark tip, y bill
GULL = {'stand': ['yw...', '.wggk', '.ww..'],
        'up': ['k.....', '.g...k', '.gw.g.', '..wgg.', '..ww..'],
        'mid': ['.gg....', 'k.gwggk', '..ww...'],
        'down': ['...w...', '..gwwg.', '.g...g.', 'k......']}
GULL_INKS = dict(w=('nl_white', 9.0), g=('nl_white', 5.4), k=('nl_roof', 2.4), y=('nl_yellow', 2.6))

# small plain people of today: h hair, s skin, c coat, d the coat's shade, t near leg, q far leg
PEOPLE = {'stand': ['.hh', '.sh', '.cd', '.cd', '.cs', '.tq', '.tq', '.tq'],
          'walk': ['.hh.', '.sh.', '.cd.', 'scd.', '.cd.', '.tq.', '.t.q', 't..q'],
          'behind': ['hh', 'hh', 'dc', 'dc', 'dc', 'tq', 'tq', 'tq'],
          'far': ['h.', 's.', 'cd', 'cd', 'tq', 'tq']}
PEOPLE_INK = [dict(h=('nl_roof', 0.8), s=('nl_skin', 8.0), c=('nl_red', 5.6), d=('nl_red', 3.2), t=('nl_denim', 2.6), q=('nl_denim', 3.8)),
              dict(h=('nl_wool', 2.4), s=('nl_skin', 8.6), c=('nl_denim', 6.6), d=('nl_denim', 4.6), t=('nl_roof', 1.4), q=('nl_roof', 2.6)),
              dict(h=('nl_roof', 0.2), s=('nl_skin', 4.4), c=('nl_wool', 6.6), d=('nl_wool', 4.6), t=('nl_denim', 2.0), q=('nl_denim', 3.4))]


def ring(T, x, y, r, wide, strength, flat=0.36, ramp='nl_sea'):
    """One spreading ripple on the sea: two open arcs of a flattened ellipse, the near one longer than the far one, its own water lifted by `strength` steps. Only pixels of `ramp` take it."""
    if r < 1:
        return
    i = T.index(ramp)
    for t in np.linspace(0, 2 * math.pi, int(16 * r) + 8, endpoint=False):
        a = (t / math.pi) % 2
        if not (0.16 < a < 0.84 or 1.28 < a < 1.62):
            continue
        q, w = int(math.floor(x + r * math.cos(t) + 0.5)), int(math.floor(y + r * flat * math.sin(t) + 0.5))
        if 0 <= q < N and 0 <= w < N and T.name[w, q] == i:
            wide[w, q] = strength


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.0), (10, 1.25), (19, 2.75), (25, 4.5), (30, 6.5), (36, 8.0)], glow=(2, 34, 17, 1.6, 0.7), sun=(1.5, 32.5, 3.3), horizon=36,
        bars=[(38, 58, 8, 2, 4.0), (49, 70, 11, 1, 5.0), (-9, 8, 12, 2, 5.0)], coast=[(40, 35), (46, 33.6), (54, 32), (60, 32.4), (64, 31.6)],
        bands=[(37, 7.0), (39, 5.5), (42, 4.0), (45, 3.0), (49, 2.0), (55, 1.0)],
        line=42,
        berg=dict(
            outline=[(4.6, 42), (5, 38), (7, 35), (7, 30), (9.4, 27), (9, 22), (12, 19), (13, 13), (16, 10), (17, 5), (20, 2), (22, 1.6), (23.4, 5), (26, 9), (27, 13), (31, 15), (33, 19), (37, 19.6), (39, 17), (42, 16),
                     (46, 17.6), (49, 20), (50, 26), (52, 32), (52, 42)],
            arch=[(20, 43), (20, 37), (22, 32), (24, 28), (28, 25), (31, 24.5), (34, 27), (36, 32), (37, 37), (38, 43)],
            planes=[('nl_berg', 9.5, [(16, 0), (16, 10), (18, 14), (21, 8), (22, 0)]),                  # the summit, in the sun
                    ('nl_berg', 8, [(10, 10), (16, 10), (18, 14), (17, 21), (12, 19)]),
                    ('nl_ice', 8.5, [(8, 19), (12, 19), (17, 21), (15, 28), (9, 27)]),                   # a cool plane among the warm ones
                    ('nl_berg', 9.5, [(5, 27), (9, 27), (15, 28), (12, 34), (5, 37.4)]),
                    ('nl_berg', 7, [(12, 34), (15, 28), (18, 31), (16, 43), (10, 43)]),
                    ('nl_ice', 8.5, [(3, 38.4), (12, 34), (10, 43), (3, 43)]),
                    ('nl_ice', 6.5, [(22, 0), (21, 8), (18, 14), (22, 18), (28, 15), (27, 9), (24, 3)]),      # the peak's shaded side
                    ('nl_ice', 5, [(18, 14), (22, 18), (21, 27), (18, 31), (15, 28), (17, 21)]),
                    ('nl_ice', 4, [(22, 18), (28, 14.5), (32, 15), (31, 24.5), (28, 25), (24, 28), (21, 27)]),
                    ('nl_ice', 2, [(21, 27), (24.5, 28), (22, 32), (20.5, 37), (21, 43), (16, 43), (18, 31)]),
                    ('nl_ice', 8, [(31, 14), (33, 18), (37, 18), (40, 15), (38, 22.6), (33, 22)]),             # the top of the bridge
                    ('nl_ice', 3.5, [(31, 18), (33, 22), (38, 22.6), (36, 28), (34, 27), (31, 25)]),
                    ('nl_berg', 9.5, [(38, 16), (42, 15), (47, 17), (44, 20), (41, 21), (39, 29), (36, 28), (38, 22)]),      # the shoulder, in the sun
                    ('nl_berg', 7.5, [(34, 26), (36, 28), (39, 29), (41, 36), (41, 43), (37, 43), (36, 32)]),
                    ('nl_ice', 5.5, [(41, 21), (44, 20), (47, 17), (49, 20), (46, 30), (43, 32), (39, 29)]),
                    ('nl_ice', 3.5, [(39, 29), (43, 32), (46, 30), (47, 43), (41, 43), (41, 36)]),
                    ('nl_ice', 2, [(48.6, 19), (50, 26), (53, 32), (53, 43), (47, 43), (46, 30)])],
            veins=[([(27, 12), (25, 18), (26, 26)], 1.0), ([(8, 30), (14, 34)], 5.0)]),
        melts=[([(19, 15), (20, 20), (19, 28), (18, 33), (18, 42)], 2, 5), ([(45, 21), (44, 28), (45, 33), (45, 41)], 1, 0)],
        drop=(23, 25), ring=(25, 43), boat=(25, 58), rocks=[(3, 58), (5, 56), (9, 57), (13, 56), (16, 56), (19, 58)],
        gulls=[[(4, 55), (3, 51), (8, 47), (17, 46), (27, 45), (33, 47), (27, 49), (17, 48), (8, 48), (3, 51), (4, 55)], [(13, 55), (16, 51), (13, 47), (6, 46), (3, 48), (8, 51), (13, 55)]],
        village=(0, 0)),
    False: dict(
        sky=[(0, 0.0), (12, 0.5), (24, 1.75), (31, 4.0), (37, 6.5), (43, 8.0)], glow=(1, 41, 15, 1.5, 0.7), sun=(0.5, 39.5, 3.3), horizon=43,
        bars=[(48, 72, 27, 2, 5.0)], coast=[(10, 41.6), (17, 40.8), (22, 41.8), (30, 42), (38, 42), (46, 40.6), (54, 39), (60, 39.4), (64, 38.6)],
        bands=[(44, 6.5), (45, 5.0), (48, 3.5), (51, 2.5), (55, 1.5), (60, 1.0)],
        line=48,
        berg=dict(
            outline=[(-3, 48), (-3, 17), (2, 14.4), (4, 10), (7, 6.6), (9.6, 6.4), (11, 9), (13, 12), (13.6, 17), (15, 21), (15.4, 25), (19, 27.4), (25, 28.4), (29, 28.4), (32, 27.4), (37, 28), (40.6, 30), (41.4, 35),
                     (43.6, 40), (43.6, 48)],
            arch=[(13, 49), (13, 43), (14.6, 38), (16, 34), (18, 32), (21, 32), (23, 34.4), (25.6, 36.4), (26.8, 40.6), (28.6, 43.6), (29, 49)],
            planes=[('nl_berg', 9.5, [(0, 4), (3, 14), (5, 19), (8, 12), (9, 4)]),
                    ('nl_berg', 8, [(-4, 12), (3, 13), (5, 19), (4, 27), (-4, 24)]),
                    ('nl_ice', 8.5, [(-4, 24), (4, 27), (3, 34), (-4, 32)]),
                    ('nl_berg', 9.5, [(-4, 32), (3, 34), (2, 49), (-4, 49)]),
                    ('nl_berg', 7, [(3, 34), (4, 30), (8, 34), (7, 49), (2, 49)]),
                    ('nl_ice', 6.5, [(9, 4), (8, 12), (5, 19), (9, 23), (14, 20), (14, 12), (11, 5)]),
                    ('nl_ice', 5, [(5, 19), (9, 23), (9.6, 31), (8, 35), (4, 30), (4, 25)]),
                    ('nl_ice', 4, [(9, 23), (14, 19.6), (16, 25), (20, 27), (22, 36.4), (18, 38), (15, 41), (9.6, 33)]),
                    ('nl_ice', 2, [(9, 32), (15.6, 41), (14, 45), (14, 49), (7, 49), (8, 35)]),
                    ('nl_ice', 8, [(18, 26), (22, 31), (27, 31.4), (31, 27), (25, 27)]),
                    ('nl_ice', 3.5, [(20, 30), (22, 31), (27, 31.4), (27, 38), (22, 37)]),
                    ('nl_berg', 9.5, [(28, 28.4), (33, 26), (38, 28), (35, 31), (32, 33), (31, 40), (27, 37.6), (26.6, 31.4)]),
                    ('nl_ice', 7, [(22, 34), (25, 34), (29, 37), (32.6, 40.6), (33, 49), (25, 49), (24, 41)]),
                    ('nl_ice', 5.5, [(32, 33), (35, 31), (38, 27.6), (41, 30), (38, 39), (35, 41), (31, 40)]),
                    ('nl_ice', 3.5, [(32.6, 40.6), (35, 41), (38, 39), (39, 49), (33, 49)]),
                    ('nl_ice', 2, [(41, 29.6), (42, 35), (45, 40), (45, 49), (39, 49), (38, 39)])],
            veins=[([(14, 21), (15, 28), (17, 37)], 1.0), ([(0, 36), (4, 38)], 5.0)]),
        melts=[([(8, 28), (10, 33), (9, 38), (9, 48)], 2, 5), ([(36, 32), (36, 38), (37, 42), (37, 47)], 1, 0)],
        drop=(17, 31), ring=(20, 49), boat=(24, 60), rocks=[(2, 61), (4, 59), (8, 60), (12, 59), (15, 59), (18, 61)],
        gulls=[[(3, 58), (3, 54), (8, 50), (17, 49), (27, 48), (33, 50), (27, 51), (17, 51), (8, 51), (3, 54), (3, 58)], [(12, 58), (15, 54), (12, 50), (5, 49), (2, 51), (7, 54), (12, 58)]],
        village=(0, 4)),
}
# the village, the same in both versions: houses on a green slope over bare rock, two ranks with a clear row of grass between them
HEADLAND = dict(crest=[(40, 51), (43, 48.6), (45, 44), (49, 42), (56, 41), (64, 39.6)], foot_=[(40, 51), (44, 53), (54, 54), (64, 55)], faces=[(43, 41, 4), (47, 44, 2.5), (51, 49, 4), (55, 53, 2), (60, 57, 3.5)], grass=7)
HOUSES = [dict(x=57, base=40, front=4, side=5, tall=4, pitch=3, ramp='nl_paint_green', windows=[(6, 1, 2)]),
          dict(x=47, base=42, front=4, side=4, tall=4, pitch=3, ramp='nl_white', lit=[(2, 1, 2)]),
          dict(x=60, base=48, front=4, side=5, tall=4, pitch=3, ramp='nl_blue', windows=[(2, 1, 2)]),
          dict(x=51, base=47, front=4, side=4, tall=4, pitch=3, ramp='nl_yellow', windows=[(6, 1, 2)]),
          dict(x=43, base=49, front=4, side=3, tall=4, pitch=3, ramp='nl_red')]
GLEAMS = [(54, 42, 47, 'nl_red', 3.4), (55, 46, 49, 'nl_red', 2.2), (56, 43, 46, 'nl_red', 3.0), (58, 44, 47, 'nl_red', 2.4), (55, 51, 53, 'nl_yellow', 2.4), (56, 52, 57, 'nl_yellow', 3.6), (57, 54, 58, 'nl_yellow', 2.0),
          (59, 52, 55, 'nl_yellow', 3.0), (61, 54, 56, 'nl_yellow', 2.0), (57, 61, 64, 'nl_blue', 5.0), (58, 60, 63, 'nl_blue', 3.4), (60, 61, 64, 'nl_blue', 4.2)]
WINDOW = (48, 46)                                          # the pane that lights: its column and upper row, in the red house's shaded side
# the steps of that pane's light by pose: plum, rust, amber, and back before the loop ends
GLIMMER = dict(zip(range(14, 32), (1.5, 3, 5, 6.5, 8, 8, 8, 8, 8, 8, 8, 8, 8, 7, 5.5, 4, 2.5, 1)))
PIECE = ['sss.', 'spppp', '.pnn']                           # the piece of ice that slips off
FALL = {5: 0, 6: 1, 7: 3, 8: 7, 9: 12}                     # how far down it is, by pose
SPLASH = {10: ['..s..', '.srs.', 'srqrs'], 11: ['..s....', '..ss..s', '.srrss.', 'srqqqrs'], 12: ['...s....', 's...r.s.', '..rqr...', 'rqqpqqrr'], 13: ['...r..r.', '.r.q....', 'rqppqqqr'], 14: ['...q..q.', 'qpqqpqpq'],
          15: ['.p.pp..p'], 16: ['..o..o..']}
ROCKING = {23: 1, 24: 1, 25: -1, 26: -1, 27: 1, 28: -1}
_STILL = {}


def moved(plan, dy):
    """A plan's headland or house set dy rows lower."""
    out = dict(plan)
    for k in ('crest', 'foot_'):
        if k in out:
            out[k] = [(x, y + dy) for x, y in out[k]]
    if 'base' in out:
        out['base'] += dy
    return out


def still(art):
    """What never moves: (sky and sea, the berg, the village)."""
    if art in _STILL:
        return _STILL[art]
    P, A, B, H = PLAN[art], Tones(), Tones(), Tones()
    sky(A, P['sky'], P['glow'])
    cloud_bars(A, P['bars'])
    x, y, r = P['sun']
    A.put(np.hypot(XX - x, YY - y) <= r, 'nl_sky', 10)
    far_coast(A, P['coast'], P['horizon'])
    sea(A, P['horizon'] + 1, P['bands'])
    berg(B, P['berg'])
    dy = P['village'][1]
    rock(H, **moved(HEADLAND, dy))
    for h in HOUSES:
        house(H, **moved(h, dy))
    _STILL[art] = A, B, H
    return _STILL[art]


def flight(points, u):
    """Where a gull is at u (0 .. 1) of its hand-laid round trip, in whole pixels."""
    P = np.array(points, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = ease(u) * 0.5 * at[-1] + u * 0.5 * at[-1]
    return int(round(float(curve(list(zip(at, P[:, 0])), s)))), int(round(float(curve(list(zip(at, P[:, 1])), s))))


def gulls(T, art, p):
    """Two gulls on the skerry: the splash lifts them, they wheel low over the water and settle where they stood."""
    for i, (points, start, end) in enumerate(zip(PLAN[art]['gulls'], (11, 15), (30, 25))):
        if start <= p < end:
            x, y = flight(points, (p - start + 1) / (end - start + 1))
            x1, _ = flight(points, (p - start + 2) / (end - start + 1))
            T.sprite(GULL[('up', 'mid', 'down', 'mid')[(p + i) // 2 % 4]], x, y, GULL_INKS, flip=x1 < x)
        else:
            T.sprite(GULL['stand'], points[0][0] - 1, points[0][1], GULL_INKS, flip=True)


def frame_at(p, art):
    P = PLAN[art]
    A, B, H = still(art)
    T = Tones()
    over(T, A)
    mirror(T, B, P['line'], p, 17, low=0.6, span=5.6)
    dy = P['village'][1]
    sl = slip(p, 2)
    for row, a, b, name, step in GLEAMS:                   # the painted houses in the water: level pieces in their own colours, swaying a pixel
        for q in range(a, b):
            if row + dy < N:
                T.dot(q + sl[row + dy], row + dy, name, step)
    x, y = P['ring']
    up = np.zeros((N, N))
    for start, strength in ((11, 2.4), (15, 1.5)):
        if p >= start:
            r = 2.5 + 3.0 * (p - start)
            ring(T, x, y, r, up, strength * max(0.0, 1 - r / 60))
    T.step = np.where(up > 0, np.minimum(9, T.step + up), T.step)
    foot(T, P['berg'], P['line'])
    over(T, B)
    for path, wide, phase in P['melts']:
        melt(T, path, p, wide, phase)
        a, b = path[-1]
        for q, step in ((-1, 8.5), (0, 9.5), (1, 9.5), (2, 8.5)):     # white water where it lands
            T.dot(a + q, b + (q in (-1, 2)), 'nl_glow', step - 0.8 * ((p // 2 + q) % 2))
    a, b = P['drop']
    if p in FALL or p < 5:
        T.sprite(PIECE, a, b + 2 + FALL.get(p, 0), inks('nl_ice', light=-1.5 if p < 5 else -0.5 if p < 7 else 0.5))
    if 6 <= p:                                             # the scar it leaves, paling back to the face's own tone
        T.sprite(['mm..', '.mm.', '..m.'], a, b + 2, inks('nl_ice', light=-1.2 + 2.2 * ease((p - 10) / 18)))
    if p in SPLASH:
        rows = SPLASH[p]
        T.sprite(rows, x - len(rows[0]) // 2, y, inks('nl_ice', light=1.0))
    over(T, H)
    if p in GLIMMER:
        for j in (0, 1):
            T.dot(WINDOW[0], WINDOW[1] + dy + j, 'nl_lamp', GLIMMER[p])
    else:
        for j in (0, 1):
            T.dot(WINDOW[0], WINDOW[1] + dy + j, 'nl_red', 1.0)
    R = P['rocks']
    rock(T, R, [(R[0][0], R[0][1]), (R[-1][0], R[-1][1])], [(R[1][0] + 3, R[1][0], 4.5), (R[3][0], R[3][0] - 2, 2)])
    boat(T, *P['boat'], ROCKING.get(p, 0))
    gulls(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'berg')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}),
                        (TEXT_DARK, {n: range(round(v * 10) + 1) for n, v in SAFE_DARK.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.6
    skies = {'sunrise': [(y, pk.shade('nl_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
