"""lupin-road: a country road through lupins down to the sea on a June morning, the opener of the Nova Scotia series.

The picture. Soft sea light, the sun high on the right and off the panel. Two banks of lupins, purple and pink with a few white, stand tall in the near corners and shrink away down both sides of a pale road, which
comes in from the right, rounds a bend and curls downhill to a blue-silver sea. A plain red mailbox stands on a weathered post by the road. Far off, two shingle houses on a low headland, and a thin silver edge of fog.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A small yellow car with an upturned red canoe on its roof is on the bend; it drives down the road, smaller and smaller, and goes out of
sight behind the flowers. A breath of wind bends the near spires one after another, a bee crosses to another spire and comes home, a second one makes a shorter trip, the sea glints, and the car comes round again.

How the loop closes: the car leaves behind the left bank and comes in behind the right one, so there is never a second car; everything else returns to its place.

The face. The horizon lies lower and the ground is pressed together (low); the two tallest spires stand in the side columns, and clock and date lie on plain sky. Nothing at x 10-54 above row 28 changes.

For the rest of the series.

Text. Day and evening: TEXT, a clock in deep lupin violet and a date in mailbox wine, dark on pale; every pixel behind it has relative luminance TEXT_MIN_LUMA or more. Dusk and night: TEXT_DARK, a clock in pale
lupin white and a date in lupin pink, light on dark; TEXT_DARK_MAX_LUMA or less. SAFE and SAFE_DARK give each ramp's limit, and both are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). Light comes from high on the right (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); over (one painting on another); poly (a mask);
- sky, cloud_bars, fog_edge (thin silver fog on water), far_coast, headland (green over a stone foot);
- sea (level bands), dashes (glints on water), mirror (what stands above, turned over on the water's own ramp) with slip (its sway);
- house (a small shingle or painted house on its corner), boat (an inshore fishing boat), gull (four poses), person (small plain people);
- spire, stem and leaf (a near lupin), small_spire (one further off), bank (a whole bank running into the distance), breath (a breath of wind), bee;
- mailbox and CAR (the car in six sizes from the side to far away);
- uncross (breaks small plus shapes), inks, curve, vn, ease, whole, colours, beat."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lupin-road'
FRAMES, SPEED = 48, 200
META = {"title": "Lupin Road", "category": "nature",
        "description": "Purple and pink lupins crowd a country road down to the sea in Nova Scotia: a red mailbox, busy bees, and a small car off to the "
                       "water with a canoe on top. #novascotia #lupins #pixelart"}
# the series' day pair, dark on pale: a clock in deep lupin violet and a date in mailbox wine
TEXT = ('#2C0E58', '#620A2C')
# the series' dusk and night pair, light on dark: a clock in pale lupin white and a date in lupin pink
TEXT_DARK = ('#F6ECFF', '#FFB8D4')
TEXT_MIN_LUMA, TEXT_DARK_MAX_LUMA = 0.32, 0.085
# the lowest step of each ramp that is safe behind TEXT, and the highest that is safe behind TEXT_DARK
SAFE = {'ns_day': 0.0, 'ns_evening': 0.6, 'ns_night': 8.6, 'ns_sea': 5.7, 'ns_sea_dusk': 7.6, 'ns_fog': 0.0, 'ns_lupin': 6.9, 'ns_pink': 5.6, 'ns_meadow': 5.5,
        'ns_spruce': 7.3, 'ns_apple': 4.1, 'ns_mud': 5.6, 'ns_mud_wet': 6.1, 'ns_granite': 5.0, 'ns_shingle': 5.3, 'ns_red': 6.6, 'ns_ochre': 3.6, 'ns_blue': 5.7,
        'ns_white': 1.5, 'ns_wharf': 5.9, 'ns_roof': 7.0, 'ns_lamp': 4.9, 'ns_lamplit': 6.9, 'ns_night_ground': 7.7, 'ns_skin': 5.9, 'ns_wool': 5.2, 'ns_denim': 6.3}
SAFE_DARK = {'ns_day': None, 'ns_evening': None, 'ns_night': 4.8, 'ns_sea': 1.9, 'ns_sea_dusk': 3.9, 'ns_fog': None, 'ns_lupin': 3.4, 'ns_pink': 2.1, 'ns_meadow': 2.0,
             'ns_spruce': 3.7, 'ns_apple': 0.9, 'ns_mud': 1.9, 'ns_mud_wet': 2.9, 'ns_granite': 1.6, 'ns_shingle': 1.9, 'ns_red': 2.4, 'ns_ochre': 0.7, 'ns_blue': 2.5,
             'ns_white': None, 'ns_wharf': 2.6, 'ns_roof': 4.0, 'ns_lamp': 1.9, 'ns_lamplit': 3.9, 'ns_night_ground': 4.6, 'ns_skin': 2.6, 'ns_wool': 2.2,
             'ns_denim': 3.3}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # soft June day sky: sea blue (0-2), pale blue (3-4), silver lilac (5-6), pearl rose (7-8), cream (9-10)
    'ns_day': pk.make_ramp(['#6CA2E2', '#92C0F0', '#BAD8F6', '#DEE4F6', '#F8E4E8', '#FFF2DA']),
    # evening sky: periwinkle (0-2), lilac (3-4), rose (5-6), apricot (7-8), pale gold (9-10)
    'ns_evening': pk.make_ramp(['#7C90DC', '#A8A4E4', '#D6B2DE', '#FAB8B8', '#FFCC90', '#FFEEB4']),
    # dusk and night sky: ink violet (0-2), deep blue violet (3-4), violet (5-6), lupin lilac (7-8), rose ember (9-10)
    'ns_night': pk.make_ramp(['#0C1238', '#1A2264', '#303A90', '#5860B4', '#9484CC', '#E8A8C4']),
    # sea by day: deep blue (0-2), sea blue (3-4), clear blue (5-6), blue silver (7-8), silver shine (9-10)
    'ns_sea': pk.make_ramp(['#123468', '#1C548E', '#347CB4', '#6AA8D0', '#AED0E8', '#F4F6F2']),
    # sea at dusk and by night: ink (0-2), blue violet (3-4), violet (5-6), lilac shine (7-8), apricot shine (9-10)
    'ns_sea_dusk': pk.make_ramp(['#0C1840', '#1C2E6C', '#364E98', '#6C74B8', '#B898C8', '#FFC8A8']),
    # fog and far shores: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'ns_fog': pk.make_ramp(['#7C9CCC', '#9CB8E0', '#BCD0EC', '#D8E4F4', '#EEF0F6', '#FFFCF2']),
    # lupin purple: deep violet (0-2), violet (3-4), lupin purple (5-6), lavender (7-8), pale tip (9-10)
    'ns_lupin': pk.make_ramp(['#281450', '#482490', '#6E3CC4', '#986CE8', '#C8A8F8', '#F6E8FF']),
    # lupin pink: deep plum (0-2), magenta (3-4), lupin pink (5-6), rose (7-8), pale tip (9-10)
    'ns_pink': pk.make_ramp(['#4A1250', '#8C2472', '#D0448E', '#F47CB0', '#FFB4CE', '#FFEAEC']),
    # summer meadow: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), sunlit (8-10)
    'ns_meadow': pk.make_ramp(['#1E2A5C', '#1A5A64', '#2A8C5C', '#68B854', '#B4DA68', '#F6F4A8']),
    # spruce: ink violet (0-1), blue spruce (2-3), spruce (4-5), light green (6-7), sunlit tips (8-10)
    'ns_spruce': pk.make_ramp(['#121C4C', '#143C5C', '#1C605C', '#40885C', '#8CB86C', '#E8E29C']),
    # apple leaf, new and soft: teal (0-2), green (3-4), new leaf (5-6), light leaf (7-8), sunlit (9-10)
    'ns_apple': pk.make_ramp(['#1A4258', '#24785A', '#54AC50', '#98CE5C', '#D2EA88', '#FCFCCC']),
    # red mud, dry, and red rock: plum (0-2), brick (3-4), red earth (5-6), rose clay (7-8), sunlit (9-10)
    'ns_mud': pk.make_ramp(['#4A1C48', '#883A4C', '#BE5E4A', '#E48C62', '#FABC8C', '#FFEACC']),
    # red mud, wet: wine (0-2), red brown (3-4), rose (5-6), sky in it (7-8), shine (9-10)
    'ns_mud_wet': pk.make_ramp(['#38144A', '#6C2850', '#A84A54', '#D4808C', '#E8B8CC', '#F2E8F8']),
    # granite, and a country road: violet shade (0-2), lilac stone (3-5), rosy stone (6-7), sunlit (8-10)
    'ns_granite': pk.make_ramp(['#2C2C64', '#56528E', '#8880B4', '#BCA8CA', '#EACCC8', '#FFF0D8']),
    # weathered shingle: violet (0-2), silver violet (3-5), silver (6-7), sunlit (8-10)
    'ns_shingle': pk.make_ramp(['#2C2858', '#544C80', '#8678A8', '#B4A4C0', '#E4CCCC', '#FFF2DA']),
    # red paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'ns_red': pk.make_ramp(['#440E3E', '#8E1A40', '#D62A3A', '#F85844', '#FFA078', '#FFE2C0']),
    # ochre paint: plum brown (0-1), ochre (2-4), gold ochre (5-6), yellow (7-8), pale (9-10)
    'ns_ochre': pk.make_ramp(['#6C2A40', '#B45A2C', '#E88E28', '#FFBC3C', '#FFDE80', '#FFF8D4']),
    # blue paint: navy (0-2), royal (3-4), clear blue (5-6), sky blue (7-8), sunlit (9-10)
    'ns_blue': pk.make_ramp(['#141C60', '#1C4298', '#2874D0', '#58A8EC', '#A4D6FA', '#F2FAF4']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'ns_white': pk.make_ramp(['#5C76B8', '#8CA6D8', '#BCCEEC', '#E0E8F4', '#FCF2E6', '#FFFEF4']),
    # wharf wood and bark: plum (0-2), violet brown (3-4), warm brown (5-6), driftwood (7-8), sunlit (9-10)
    'ns_wharf': pk.make_ramp(['#2C1844', '#5E3858', '#965E60', '#C69078', '#ECC69C', '#FFEECC']),
    # roofs, iron, tyres: ink violet (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'ns_roof': pk.make_ramp(['#10143C', '#242C64', '#444C90', '#747EB8', '#B0B0D4', '#FFDEC8']),
    # lamplight and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ns_lamp': pk.make_ramp(['#3C1850', '#8E3054', '#E05E38', '#FFA236', '#FFD66C', '#FFF8D2']),
    # ground, boards and walls near a lamp at night: night blue (0-2), plum (3-4), rose brown (5-6), amber (7-8), cream (9-10)
    'ns_lamplit': pk.make_ramp(['#14184C', '#3A2C68', '#78406E', '#C06A5A', '#F6AA58', '#FFE8A8']),
    # ground and grass by night, no lamp: ink (0-2), blue (3-5), sea green (6-7), moonlit silver (8-10)
    'ns_night_ground': pk.make_ramp(['#0A143C', '#142A5C', '#204872', '#3C7090', '#7CAAB0', '#D0E6DC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ns_skin': pk.make_ramp(['#3A182E', '#6C3432', '#A45A3A', '#D88C60', '#FABE98', '#FFE8D4']),
    # plain warm cloth, brown hair: plum (0-1), rust (2-4), orange ochre (5-6), oat (7-8), cream (9-10)
    'ns_wool': pk.make_ramp(['#40183E', '#84303E', '#CA5E3A', '#F0984E', '#FAD28E', '#FFF6DE']),
    # plain cool cloth, denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'ns_denim': pk.make_ramp(['#10163E', '#1C346C', '#34609E', '#6496CA', '#ACCEE8', '#FCF8EA']),
})
FINE = ('ns_day', 'ns_evening', 'ns_night')          # ramps laid in quarter steps; the others in half steps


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


# ---- sky, fog and far land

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


def far_coast(T, crest, foot, step=2.0, ramp='ns_fog'):
    """A low far shore in one flat tone: crest (column, row) points, a level foot, its lowest row a step and a half paler in the haze."""
    top = np.round(curve(crest, XX))
    on = (XX >= crest[0][0]) & (XX <= crest[-1][0]) & (YY >= top) & (YY <= foot)
    T.put(on, ramp, step + 1.5 * (YY == foot))


def headland(T, crest, foot, cliff=2, grass=5.5, stone=4.0, seed=4):
    """A low green headland over a bare stone foot: crest (column, row) points, a level foot row, `cliff` rows of rock broken into leaning faces, its crest lit."""
    top = np.round(curve(crest, XX))
    on = (XX >= crest[0][0]) & (XX <= crest[-1][0]) & (YY >= top) & (YY <= foot)
    T.put(on, 'ns_meadow', whole(grass + 1.0 * (YY == top) - 1.4 * (vn(XX + 2 * YY, YY, 5.0, seed) > 0.6), 2))
    rows = cliff - (vn(XX, 0 * XX, 4.0, seed + 1) > 0.62)
    T.put(on & (YY > foot - rows), 'ns_granite', whole(stone + 2.0 * (vn(XX + 0.6 * YY, 0 * XX, 2.6, seed + 2) > 0.5) - 1.0 * (YY == foot), 2))


# ---- the sea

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


def slip(p, seed=0, reach=1.0):
    """How far each row of a reflection is shifted at pose p: whole pixels, in pairs of rows, each pair swaying once a loop."""
    pair = np.floor(np.arange(N) / 2)
    return np.round(reach * (0.9 * np.sin(pair * 2.4 + seed) + 0.7 * np.sin(2 * math.pi * p / BEATS + pair * 1.7))).astype(int)


def mirror(T, src, line, p=0, deep=20, ramp='ns_sea', keep=(), low=1.0, span=6.5, squash=1.0, seed=3, gaps=0.5):
    """What stands above a waterline turned over in calm water. src: a painting (Tones) of that thing alone; line: its waterline, a row or (column, row) points; deep: the rows after which it is gone.
    Every colour is laid along the water's own ramp by its brightness (from step `low`, `span` steps up), so that it never turns khaki; ramps named in `keep` (house paint) stay themselves, two steps
    darker. Rows slip in pairs, and level pieces of plain water open toward us."""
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


# ---- houses and boats

def house(T, x, base, front, side, tall, pitch, ramp='ns_shingle', light=0.0, windows=(), lit=(), trim=True):
    """A small plain house seen on its corner, the sun on the right: the long side (side columns, in shade) on the left and the gable end (front columns, lit) on the right under one roof of ns_roof.
    x: its left column; base: the row of its foot; tall: rows of wall; pitch: rows of roof. windows, lit: (column from x, rows above the foot, height) of dark and of lamplit panes, one pixel wide: no two
    at one height on one wall, or the house has eyes. In ns_shingle alternate rows are half a step apart, as weathered shingles are. At night: light=-3 to -4.5 and trim=False."""
    top, wide = base - tall + 1, front + side
    half = (front - 1) / 2
    for y in range(top, base + 1):
        for q in range(wide):
            row = 0.5 * ((y - top) % 2) if ramp == 'ns_shingle' else 0
            T.dot(x + q, y, ramp, (3.6 if q < side else 7.4) + light - row - (0.6 if y == base else 0))
        if trim and front and tall > 2:
            T.dot(x + wide - 1, y, 'ns_white', 8.8)
    for k in range(1, pitch + 1):
        cut = int(round(half * k / pitch)) if front else 0
        for q in range(cut if side == 0 else cut // 2, wide - cut):
            inside = q >= side + cut and front
            T.dot(x + q, top - k, ramp if inside else 'ns_roof', (7.6 + light) if inside else (2.8 + light / 4 + (1.2 if k == pitch else 0)))
        if front:
            T.dot(x + wide - cut - 1, top - k, 'ns_roof', 8.2 + light)
    for panes, name, step in ((windows, 'ns_roof', 1.4), (lit, 'ns_lamp', 7.8)):
        for q, up, h in panes:
            for j in range(h):
                T.dot(x + q, base - up - j, name, step)


# a plain inshore fishing boat of our own, heading right: high bow, low open stern, cabin forward. w rail, r hull, d hull in shade, c cabin, g its glass, o roof
BOAT = ['.........ooooo...', '.........cgggc...', '.........ccccc..w', 'w........cccccwwr', 'rwwwwwwwwwwwwwrrd', 'rrrrrrrrrrrrrrrd.', '.ddddddddddddddd.']
BOAT_INKS = dict(w=('ns_white', 8.6), r=('ns_blue', 5.4), d=('ns_blue', 2.4), c=('ns_white', 7.6), g=('ns_roof', 2.0), o=('ns_red', 5.4))


def boat(T, x, y, hull='ns_blue', flip=False, tip=0, water='ns_sea', light=0.0):
    """The fishing boat, its lowest row on row y, with the dark line where it sits and broken pieces of its colours in the water; hull: its paint. It rocks in three parts: tip 1 lifts the bow a row, -1 sinks it."""
    legend = dict(BOAT_INKS, r=(hull, 5.4), d=(hull, 2.4))
    w = len(BOAT[0])
    for j, row in enumerate(BOAT):
        for i, ch in enumerate(row):
            up = tip if i > 11 else -tip if i < 5 else 0
            if ch in legend and y - len(BOAT) + 1 + j - up <= y:
                T.dot(x + (w - 1 - i if flip else i), y - len(BOAT) + 1 + j - up, legend[ch][0], legend[ch][1] + light)
    for i in range(1, w - 1):
        T.dot(x + i, y + 1, water, 0.6)
    for row, a, b, name, step in ((2, 2, 8, hull, 3.6), (2, 10, 14, hull, 3.0), (3, 8, 12, 'ns_white', 3.5), (4, 4, 9, hull, 2.6)):
        for i in range(a, b):
            T.dot(x + (w - 1 - i if flip else i), y + row, name, step + light)


# a gull: standing, then three wing poses. w white, g wing grey, k dark tip, y bill
GULL = {'stand': ['yw...', '.wggk', '.ww..'],
        'up': ['k.....', '.g...k', '.gw.g.', '..wgg.', '..ww..'],
        'mid': ['.gg....', 'k.gwggk', '..ww...'],
        'down': ['...w...', '..gwwg.', '.g...g.', 'k......']}
GULL_INKS = dict(w=('ns_white', 9.0), g=('ns_white', 4.6), k=('ns_roof', 2.4), y=('ns_ochre', 5.0))


def gull(T, x, y, pose='stand', flip=False):
    """A gull, its lowest row on row y: 'stand', or 'up', 'mid' and 'down' in flight, over blue water or a dark shore."""
    T.sprite(GULL[pose], x, y, GULL_INKS, flip=flip)


# small plain people of today: h hair, s skin, c coat, d the coat's shade, t near leg, q far leg
PEOPLE = {'stand': ['hh.', 'hs.', 'dc.', 'dc.', 'sc.', 'qt.', 'qt.', 'qt.'],
          'walk': ['.hh.', '.hs.', '.dc.', '.dcs', '.dc.', '.qt.', 'q.t.', 'q..t'],
          'behind': ['hh', 'hh', 'dc', 'dc', 'dc', 'qt', 'qt', 'qt'],
          'far': ['.h', '.s', 'dc', 'dc', 'qt', 'qt']}
PEOPLE_INK = [dict(h=('ns_roof', 0.8), s=('ns_skin', 8.0), c=('ns_red', 5.6), d=('ns_red', 3.2), t=('ns_denim', 3.8), q=('ns_denim', 2.6)),
              dict(h=('ns_wool', 2.4), s=('ns_skin', 8.6), c=('ns_denim', 6.6), d=('ns_denim', 4.6), t=('ns_roof', 2.6), q=('ns_roof', 1.4)),
              dict(h=('ns_roof', 0.2), s=('ns_skin', 4.4), c=('ns_ochre', 6.6), d=('ns_ochre', 4.2), t=('ns_denim', 3.4), q=('ns_denim', 2.0))]


def person(T, x, y, pose='stand', look=0, flip=False, light=0.0):
    """A small plain person of 6 to 8 px, feet on row y: pose of PEOPLE, look of PEOPLE_INK; light=-3 or so at dusk."""
    T.sprite(PEOPLE[pose], x, y, PEOPLE_INK[look % len(PEOPLE_INK)], flip=flip, light=light)


# ---- lupins

def spire(T, x, foot, tall, wide, hue, lean=0.0, bend=0.0, seed=0, light=0.0, rim=(), rim_from=0):
    """One near lupin: a narrow cone of small blooms in whorls that widen downward, each whorl a shallow upward bow out of step with the next, each bloom with a pale upper petal and a dark gap below it, the side
    away from the sun shaded, the tip pale. x, foot: where the blooms end and the stem begins; tall, wide: the cone; hue: its ramp; lean: columns the tip stands to the right of its foot; bend: columns the wind adds;
    rim: the ramps that take a dark line round it (from row rim_from down), so that it stands clear of the flowers behind."""
    top, out = foot - tall + 1, []
    for y in range(top, foot + 1):
        u = (y - top) / tall                                     # 0 at the tip, 1 at the foot
        half = max(0.4, wide / 2 * min(1.0, 0.12 + 1.25 * u ** 0.72) * (1 - 0.35 * ease((u - 0.86) / 0.14)))
        mid = int(round(x + (lean + bend) * (1 - u) ** 1.35))
        for q in range(-int(half + 1), int(half + 1) + 1):
            side = q / max(half, 1.0)
            rise = int(foot - y) - (1 if abs(side) > 0.55 and half > 2 else 0)        # the outer blooms of a whorl stand a row higher
            j, b = divmod(rise, 3)                                # b: 2 the pale petal, 1 the bloom, 0 the gap under it
            off = _hash(float(j), 0.0, seed)
            reach = half + (0.5 if off > 0.5 else 0.0) * (1 if q > 0 else -1) - (0.8 if b == 0 and half > 1.4 else 0)
            if abs(q) > reach:
                continue
            a = (q + 60 + (j % 2)) % 2
            tone = {2: (7.8, 6.4), 1: (5.2, 6.0), 0: (3.0, 4.4)}[b][a]
            tone += 1.3 * side + 2.6 * (1 - u) ** 2.2 - 0.8 * u + 1.4 * (_hash(float((q + 60 + (j % 2)) // 2), float(j), seed + 1) - 0.5)
            T.dot(mid + q, y, hue, whole(np.clip(tone + light, 0.6, 9.8), 1))
            out.append((y, mid + q))
    if rim:
        on = np.zeros((N + 2, N + 2), bool)
        for y, q in out:
            if 0 <= y < N and 0 <= q < N:
                on[y + 1, q + 1] = True
        dark = (YY >= rim_from) & ((np.roll(on, -1, 1) | np.roll(on, 1, 1) | np.roll(on, 1, 0)) & ~on)[1:-1, 1:-1]
        T.put(dark & np.isin(T.name, [T.index(n) for n in rim]), 'ns_meadow', 1)


def stem(T, x, top, foot, step=5.0):
    """A lupin's stem below its blooms: one pixel wide, two for a near one, its sunny side on the right."""
    for y in range(top, foot + 1):
        T.dot(x, y, 'ns_meadow', step)


# lupin leaves, drawn by hand: open fans of leaflets from one point, lit toward the sun. Letters as in inks()
LEAF = {'big': ['....p....', '.o..p..r.', '.oo.p.rr.', 'n.oo.rr.q', '.nn.p.qq.', '..nnpqq..', '...n.....'],
        'mid': ['..o.q..', 'n.o.q.r', '.no.rr.', '..nqr..', '...q...'],
        'low': ['.o..r.', '.oo.rr', 'n.oqr.', '.nnq..']}


def leaf(T, x, y, size='big', light=0.0, flip=False):
    """A lupin leaf: an open fan of narrow leaflets, its stalk at (x, y); size: a drawing of LEAF. Lay it over dark ground (ns_meadow 1 to 2.5), where its gaps show."""
    rows = LEAF[size]
    T.sprite(rows, x - len(rows[0]) // 2, y, inks('ns_meadow', light=light), flip=flip)


def small_spire(T, x, foot, tall, wide, hue, light=0.0):
    """A lupin further off, 4 to 12 px tall: a pale tip, a body lit on the right and shaded on the left, one pixel of green below. wide 1, 2 or 3."""
    for j in range(tall):
        u = j / max(1, tall - 1)
        w = 1 if u < 0.34 or wide == 1 else 2 if u < 0.6 or wide == 2 else 3
        for q in range(w):
            T.dot(x - (w - 1) // 2 + q - (1 if w == 2 else 0), foot - tall + 1 + j, hue, whole((8.8 if j == 0 else 6.8 if q == w - 1 else 4.4) - 1.0 * u + (0.5 if (j + q) % 2 else -0.5) + light, 2))
    T.dot(x, foot + 1, 'ns_meadow', 3)


def bank(T, inside, size, gap=(3.0, 3.4), seed=1):
    """A bank of lupins running into the distance: spires on a jittered lattice wherever the mask `inside` is true, far ones first; size(row): how tall they stand there (under 2.2: single dots of colour).
    Colours come in drifts, with a few white ones. gap: columns and rows between neighbours, as a share of their size."""
    y, j = 0.0, 0
    while y < N + 8:
        h = max(1.0, size(y))
        x, i = -3.0 + 2.0 * _hash(float(j), 0.0, seed), 0
        dx = max(1.6, gap[0] * h / 5)
        while x < N + 3:
            q = int(round(x + dx * 0.7 * (_hash(float(i), float(j), seed + 1) - 0.5)))
            r = int(round(y + max(1.0, gap[1] * h / 5) * 0.8 * (_hash(float(i), float(j), seed + 2) - 0.5)))
            if 0 <= q < N and 0 <= r < N and inside[r, q]:
                drift = float(vn(np.array(q / 1.0), np.array(r * 2.2), 9.0, seed + 5)) + 0.35 * (_hash(float(i), float(j), seed + 3) - 0.5)
                white = _hash(float(i), float(j), seed + 7) > 0.96
                hue, light = ('ns_white', -0.5) if white else ('ns_pink', 0.0) if drift > 0.56 else ('ns_lupin', 0.0)
                tall = h * (0.65 + 0.75 * _hash(float(i), float(j), seed + 4))
                if tall < 2.2:
                    T.dot(q, r, hue, 6.2 + light + 1.6 * (_hash(float(i), float(j), seed + 6) - 0.5))
                else:
                    small_spire(T, q, r, int(round(tall)), 1 if tall < 4.2 else 2 if tall < 9 else 3, hue, light)
            x, i = x + dx, i + 1
        y, j = y + max(1.0, gap[1] * h / 5), j + 1


# ---- the picture

def low(y, art):
    """A row of the art version's ground, moved to where it lies on the face, whose horizon is lower."""
    return y if art else 63 - (63 - y) * 30 / 38.0


SHORE = [(0, 31), (8, 32), (16, 33.5), (23, 34.6), (29, 35), (36, 34.8), (44, 33.8), (54, 32.4), (64, 31.4)]         # where the land drops to the sea
# the road, its two edges by hand: in from the right behind the near bank, round the bend, down between the banks, behind the flowers; then its last thin stretch to the shore
ROAD = dict(left=[(16, 66), (16, 61), (16.6, 57.6), (18.6, 54.6), (22, 51.8), (26, 49.2), (29.4, 46.6), (31.4, 44.2), (31.8, 42.4), (30, 41), (26, 40)],
            right=[(26, 38.4), (30, 38.9), (34, 40.2), (35.8, 42.2), (36, 44.6), (35.2, 47), (34.6, 49.4), (36, 51.4), (40, 52.6), (50, 53), (66, 53), (66, 60), (47, 60), (41, 61.6), (38, 66)],
            end=[(24, 38), (24, 36.6), (30, 36.4), (34, 35.4), (36, 33.4), (38.6, 33.4), (36.4, 36.4), (31, 38)])
# the grassy bank by the mailbox: its crest, its foot spilling over the edge of the road, and the blades along that foot (column, row, height, step)
VERGE = [(34, 47.2), (36, 44.6), (38.5, 42), (41, 40), (44, 39.2), (46.5, 38.6), (49, 36.8), (52, 35.6), (56, 35.4), (64, 34)]
VERGE_FOOT = [(66, 34), (66, 54.6), (50, 54.4), (46, 54.6), (42, 53.4), (38, 52.8), (35.4, 51.4), (33.6, 49.6)]
TUFTS = [(33, 49, 2, 3.4), (36, 53, 2, 3.0), (39, 54, 2, 3.0), (42, 54, 2, 3.4), (45, 55, 2, 3.4)]
PLAN = {
    True: dict(
        sky=[(0, 0.0), (9, 1.0), (16, 2.75), (21, 5.25), (26, 8.0)], bars=[(16, 38, 8, 2, 6.5), (33, 54, 13, 2, 7.0)], horizon=25,
        bands=[(25, 8.0), (27, 6.5), (29, 5.0), (32, 4.0)],
        head=[(30, 25), (33, 23.6), (37, 22.4), (43, 21.4), (50, 20.6), (57, 20.4), (64, 19)],
        houses=[dict(x=43, base=22, front=4, side=4, tall=3, pitch=3, windows=[(1, 1, 1)]), dict(x=36, base=23, front=3, side=2, tall=2, pitch=2)],
        fog=[(-2, 24, 2), (22, 40, 2)],
        glints=[(26, [(18, 4), (27, 3)], 9.0), (28, [(15, 3), (22, 5), (33, 3)], 8.0), (30, [(19, 3), (27, 4), (38, 3)], 7.0), (32, [(23, 3), (33, 4)], 6.0)],
        box=(44, 49), sprigs=[(38, 41, 5, 'ns_lupin'), (43, 37, 3, 'ns_pink'), (50, 37, 4, 'ns_lupin')],
        spires=[  # x, last row of blooms, rows of bloom, width, ramp, lean, seed
            (0, 45, 25, 6, 'ns_pink', 1.0, 3), (15, 51, 22, 5, 'ns_pink', 2.0, 5), (7, 47, 41, 7, 'ns_lupin', -1.5, 1), (11, 64, 20, 5, 'white', -1.0, 4), (2, 66, 17, 6, 'ns_lupin', 1.0, 9),
            (54, 48, 21, 5, 'ns_lupin', -2.0, 6), (61, 48, 37, 7, 'ns_pink', 1.0, 2), (50, 63, 15, 5, 'ns_pink', -1.5, 7), (58, 67, 20, 6, 'ns_lupin', -1.0, 10)],
        near=([(-1, 40), (6, 44), (12, 49), (17, 56), (21, 61), (23, 66)], [(38, 66), (41, 62), (45, 56), (48, 51), (53, 48), (58, 43), (65, 40)]),
        leaves=[(5, 54, 'big'), (15, 59, 'mid', -0.5), (6, 63, 'mid', 0.5), (17, 63, 'big', 0.5), (45, 63, 'big', 0.5), (53, 55, 'mid', 0, True), (62, 56, 'big', -0.5), (54, 64, 'mid')],
        bees=[[(11, 23), (16, 18), (21, 25), (20, 34)], [(50, 48), (46, 49), (49, 44), (52, 39)]]),
}
PLAN[False] = dict(
    PLAN[True], sky=[(0, 0.0), (14, 0.75), (23, 2.0), (29, 5.0), (34, 8.0)], bars=[], horizon=33,
    sprigs=[(37, 45, 4, 'ns_lupin'), (47, 41, 3, 'ns_pink'), (51, 42, 4, 'ns_lupin')],
    bands=[(33, 8.0), (35, 6.5), (37, 5.0), (39, 4.0)],
    head=[(30, 33), (33, 31.6), (37, 30.4), (43, 29.6), (50, 29), (57, 28.6), (64, 27)],
    houses=[dict(x=43, base=31, front=4, side=4, tall=3, pitch=3, windows=[(1, 1, 1)]), dict(x=36, base=32, front=3, side=2, tall=2, pitch=2)],
    glints=[(34, [(18, 4), (27, 3)], 9.0), (35, [(15, 3), (23, 5), (34, 3)], 8.0), (37, [(19, 3), (27, 4), (39, 3)], 7.0), (38, [(23, 3), (33, 4)], 6.0)],
    spires=[(0, 50, 24, 5, 'ns_pink', 0.5, 3), (15, 54, 20, 5, 'ns_pink', 2.0, 5), (6, 51, 42, 7, 'ns_lupin', -2.0, 1), (11, 65, 19, 5, 'white', -1.0, 4), (2, 66, 14, 6, 'ns_lupin', 1.0, 9),
            (54, 52, 20, 5, 'ns_lupin', -1.5, 6), (60, 52, 38, 7, 'ns_pink', 1.5, 2), (50, 64, 14, 5, 'ns_pink', -1.5, 7), (58, 67, 17, 6, 'ns_lupin', -1.0, 10)],
    near=([(-1, 46), (6, 49), (12, 53), (17, 58), (21, 63), (23, 66)], [(38, 66), (41, 63), (45, 58), (48, 53), (53, 51), (58, 48), (65, 46)]),
    leaves=[(5, 56, 'big'), (15, 60, 'mid', -0.5), (6, 63, 'mid', 0.5), (17, 63, 'big', 0.5), (45, 63, 'big', 0.5), (53, 57, 'mid', 0, True), (62, 58, 'big', -0.5), (54, 64, 'mid')],
    bees=[[(13, 37), (17, 33), (22, 37), (21, 44)], [(50, 51), (46, 52), (49, 47), (52, 43)]])


def region(pts, art):
    return poly([(x, low(y, art)) for x, y in pts])


def mailbox(T, x, foot):
    """A plain red mailbox on a weathered post, seen a little from its front: the round-topped door on the right in the sun, the long side in half shade, a small pale flag arm up at the back.
    x: the post's left column; foot: the row of its foot."""
    for y in range(foot - 5, foot + 1):
        T.dot(x, y, 'ns_shingle', 3.0)
        T.dot(x + 1, y, 'ns_shingle', 7.0 - 0.8 * (y % 3 == 0))
    rows = ['.ww.......', '.wppppppp.', 'pwpppplqqp', 'rwrrrrkqqq', 'rrrrrrkqqq', 'dddddddkkk']
    T.sprite(rows, x - 5, foot - 5, dict(p=('ns_red', 7.6), l=('ns_red', 8.4), r=('ns_red', 5.0), q=('ns_red', 6.6), d=('ns_red', 2.8), k=('ns_red', 3.0), w=('ns_white', 8.6)))


CAR_INKS = dict(r=('ns_red', 6.0), p=('ns_red', 7.6), d=('ns_red', 3.2), y=('ns_ochre', 6.4), l=('ns_ochre', 8.0), o=('ns_ochre', 4.2), g=('ns_roof', 2.4), b=('ns_blue', 6.4), k=('ns_roof', 0.6), t=('ns_red', 5.0),
                s=('ns_granite', 3.0))
CAR = {'side': ['..ppppppp..', 'prrrrrrrrrp', 'd..s...s..d', '..lllllll..', '.lgggygyyl.', 'yyyyyyyyyyt', 'ooooooooooo', '.kk.....kk.'],
       'turn': ['ppp......', '.rrpppp..', '...rrrrpp', '..llllld.', '.ygylggl.', 'yyyylllll', 'oooyyyyyt', '.k.okk.k.'],
       'back': ['..pp...', '..rrp..', '..drr..', '.lllll.', 'oygggl.', 'oyyyyl.', 'otyyyt.', '.k..k..'],
       'far': ['.pp..', '.rr..', 'lllll', 'ogggl', 'oyyyl', '.k.k.'],
       'farther': ['.pr.', 'llll', 'oggl', 'oyyl'],
       'last': ['.p.', 'lll', 'oyl']}
# the car by pose: drawing, its left column, the row of its wheels; at pose 0 it is on the bend, and it comes round again at the end of the loop
DRIVE = {0: ('side', 25, 58), 1: ('side', 22, 57), 2: ('turn', 21, 56), 3: ('turn', 22, 54), 4: ('back', 24, 52), 5: ('back', 27, 50), 6: ('far', 29, 48), 7: ('far', 31, 46), 8: ('farther', 32, 44), 9: ('farther', 32, 42),
         10: ('last', 31, 41), 27: ('side', 45, 58), 28: ('side', 41, 58), 29: ('side', 37, 58), 30: ('side', 33, 58), 31: ('side', 29, 58)}

RIM = ('ns_meadow', 'ns_lupin', 'ns_pink', 'ns_white', 'ns_granite')
# a bee, 4 px: pale wings over a striped body; it stays level, so it never makes a cross
BEE = ['.ww.', 'kyky', '.yk.']
BEE_INKS = dict(w=('ns_white', 9.4), y=('ns_ochre', 6.6), k=('ns_roof', 0.4))
# the poses in which each bee flies to another spire, and those in which it flies home
HOPS = (((5, 13), (19, 27)), ((11, 17), (21, 26)))
WIND = dict(start=8, cross=11.0, rise=3.0, fall=6.0, reach=2.6)


def breath(p, x):
    """How far the wind bends a spire standing in column x at pose p: one breath a loop, going over the banks from left to right, up quickly and back slowly."""
    t = p - WIND['start'] - WIND['cross'] * x / N
    return WIND['reach'] * (ease(t / WIND['rise']) if t < WIND['rise'] else 1 - ease((t - WIND['rise']) / WIND['fall']))


def bee(T, points, hops, p):
    """A bee at pose p: on its first flower, then along the points of its hand-laid path to the last one, where it feeds, and home again the same way."""
    (a, b), (c, d) = hops
    u = ease((p - a) / (b - a)) if p < c else 1 - ease((p - c) / (d - c))
    at = np.linspace(0, 1, len(points))
    x, y = (float(curve(list(zip(at, [q[i] for q in points])), u)) for i in (0, 1))
    T.sprite(BEE, int(math.floor(x + 0.5)), int(math.floor(y + 0.5)), BEE_INKS, flip=bool(c <= p < d))


_STILL = {}


def still(art):
    """What never moves: (sky, sea, land, road and the flowers behind the car), (the flowers it goes behind), (the near leaves)."""
    if art in _STILL:
        return _STILL[art]
    P, A, B, C_ = PLAN[art], Tones(), Tones(), Tones()
    sky(A, P['sky'])
    cloud_bars(A, P['bars'])
    h = P['horizon']
    sea(A, h, P['bands'])
    headland(A, P['head'], h + 1, grass=4.5)
    for q in P['houses']:
        house(A, **q)
    fog_edge(A, h, P['fog'])
    shore = np.round(low(curve(SHORE, XX), art))
    land = YY >= shore
    s = 5.2 + 1.2 * (vn(XX * 0.5, YY, 5.0, 3) - 0.5) - 0.16 * (YY - shore)
    A.put(land, 'ns_meadow', whole(s + 1.6 * (YY == shore), 2))
    road = region(ROAD['left'] + ROAD['right'], art)
    end = region(ROAD['end'], art)
    worn = vn(XX * 0.35, YY, 3.0, 8)
    A.put(road, 'ns_granite', whole(6.1 + 0.9 * (worn > 0.6) - 0.6 * (worn < 0.3), 2))
    A.put(road & ~np.roll(road, 1, 0) | road & ~np.roll(road, 1, 1), 'ns_granite', 4.5)
    shade = YY > low(60.5, art) - 2.2 * vn(XX, 0 * XX, 3.0, 5) - 0.16 * np.maximum(0, XX - 30)
    A.put(road & shade, 'ns_granite', 3.0)
    A.put(end, 'ns_granite', 7.5)
    road = road | end
    near = np.zeros((N, N), bool)
    for d in range(-1, 2):
        near |= np.roll(road, d, 1)
    size = (lambda y: (y - low(34, art)) * 0.36 + 1.2)
    free = land & ~near & (YY >= shore + 1) & (YY < low(55, art))
    rise = 0 if art else 1.6                                  # the mailbox is as tall on the face, so its bank stands a little higher there
    crest = np.round(low(curve(VERGE, XX), art) - rise)
    verge = region(VERGE + VERGE_FOOT, art) | land & (XX >= 38) & (YY >= crest) & (YY < low(48, art))
    bank(A, free & ~verge & ~((XX > 31) & (XX < 40) & (YY > low(38, art)) | (XX > 38) & (XX < 51) & (YY > crest - 2)), size, seed=1)
    down = np.maximum(0, YY - crest)                         # light on the crest and the sunny side, violet green on the flank by the road, with folds slanting down between them
    s = 4.9 - 0.08 * down - 0.9 * ease((38 + 0.9 * down - XX) / 10 + 0.5) + 1.3 * (vn(XX * 0.5 + YY * 0.45, YY * 0.8 - XX * 0.3, 2.4, 12) - 0.5)
    A.put(verge, 'ns_meadow', whole(np.where(down <= 0, 6.6, np.where(down == 1, 5.6, s)), 1))
    for x, y, tall, hue in P['sprigs']:
        small_spire(A, x, y, tall, 1 if tall < 5 else 2, hue)
    for x, y, tall, step in TUFTS:                           # single blades where it spills over the edge of the road
        for q in range(tall):
            A.dot(x - (q == 2), int(round(low(y, art))) - q, 'ns_meadow', step + 0.8 * q)
    mailbox(A, P['box'][0], int(round(low(P['box'][1], art))))
    front = free & (XX < 29) & (YY >= low(42, art)) & (YY < low(50, art))
    bank(C_, front, size, seed=21 if art else 33)
    uncross(A)
    _STILL[art] = A, B, C_
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, B, C_ = still(art)
    T = Tones()
    over(T, A)
    dashes(T, P['glints'], p)
    if p in DRIVE:
        name, x, y = DRIVE[p]
        T.sprite(CAR[name], x, int(round(low(y, art))), CAR_INKS)
    over(T, C_)
    NL, NR = P['near']
    edge = np.where(XX < 32, curve(NL, XX), curve(NR, XX)) + 2 * (vn(XX, 0 * XX, 1.8, 6) - 0.5)
    under = (YY >= edge) & ((XX <= NL[-1][0]) | (XX >= NR[0][0]))
    T.put(under, 'ns_meadow', whole(np.clip(2.6 - 0.08 * (YY - edge) + 0.8 * (vn(XX, YY, 4.0, 9) > 0.6), 1, 5), 1))
    flowers = sorted(P['spires'], key=lambda q: q[1])
    far = [q for q in flowers if q[1] < low(55, art)]
    for group in (far, flowers[len(far):]):
        for x, foot, tall, wide, hue, lean, seed in group:
            stem(T, x, foot, 63, 4.0)
            white = hue == 'white'                           # a white lupin is the purple one's palest steps
            spire(T, x, foot, tall, wide, 'ns_lupin' if white else hue, lean, breath(p, x), seed, 2.0 if white else 0.0, RIM, P['horizon'] + 5)
        for fan in (P['leaves'] if group is far else ()):
            leaf(T, *fan)
    for points, hops in zip(P['bees'], HOPS):
        bee(T, points, hops, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lupins')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}),
                        (TEXT_DARK, {n: range(round(v * 10) + 1) for n, v in SAFE_DARK.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.6
    skies = {'June morning': [(y, pk.shade('ns_day', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
