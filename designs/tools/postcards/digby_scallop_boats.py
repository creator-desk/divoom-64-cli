"""digby-scallop-boats: a fleet of bright scallop boats at the wharf in Digby, Nova Scotia, at blue hour.

The picture. Four stout working boats of no real model lie side by side, their high round bows toward us and a little to the left: white, turquoise, red and yellow, each a little nearer than the last. Each has a
white wheelhouse with one wide dark window, a lamp on its front edge, a leaning pole and a steel frame aft like an upside-down U. Behind them a dark timber wharf and a low hill with a few lit windows, under the last
rose and lilac of the evening. The lamps, three gold and one green, lay long broken columns of light on violet-blue water, and a harbour seal's round silver head looks up between two of them.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The seal looks at us, one way, then the other, and slips under, her eyes last; one ring spreads and bends the lights it crosses. The lamp and the window of
the white boat come on, a gull settles on her roof, rests and flies off, and the lamp goes out. The boats sink by a row and rise again, one after another, and the seal comes up where she was.

The face. The same boats smaller and lower, the hill highest at the left, so that the clock and the date lie on plain dusk sky; the two poles that stand higher are in the side columns. Nothing at x 10-54 above
row 28 changes.

No crosses: the poles lean and carry nothing, the frames have no bar across them, and the wharf's edge breaks off beside each pole and frame (frame_at).

Parts to reuse: boat (any size, in any paint, with its own lamplight), COLUMN and lights (lamp columns and hull colours on the water), ring (an opening ring that bends them), SEAL, GULL."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'digby-scallop-boats'
FRAMES, SPEED = 48, 200
META = {"title": "Digby Scallop Boats", "category": "nature",
        "description": "Bright scallop boats lie side by side at the wharf in Digby, Nova Scotia, at blue hour: deck lamps laying long lights on the water, a gull, and "
                       "a harbour seal looking up. #novascotia #harbour #pixelart"}
# the series' dusk and night pair, light on dark: a clock in pale lupin white and a date in lupin pink
TEXT_DARK = ('#F6ECFF', '#FFB8D4')
TEXT_DARK_MAX_LUMA = 0.085

# the series' ramps used here, as the opener (lupin_road.py) sets them, and this design's own: shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # dusk and night sky: ink violet (0-2), deep blue violet (3-4), violet (5-6), lupin lilac (7-8), rose ember (9-10)
    'ns_night': pk.make_ramp(['#0C1238', '#1A2264', '#303A90', '#5860B4', '#9484CC', '#E8A8C4']),
    # sea at dusk and by night: ink (0-2), blue violet (3-4), violet (5-6), lilac shine (7-8), apricot shine (9-10)
    'ns_sea_dusk': pk.make_ramp(['#0C1840', '#1C2E6C', '#364E98', '#6C74B8', '#B898C8', '#FFC8A8']),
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
    # turquoise paint: deep teal (0-2), teal (3-4), turquoise (5-6), light (7-8), lamplit (9-10)
    'ns_digby_teal': pk.make_ramp(['#10285C', '#12567E', '#1C94A0', '#3CCCBC', '#98ECC8', '#F4FCD8']),
    # white paint at dusk: blue violet (0-2), periwinkle (3-5), pale lilac (6-7), lamplit cream (8-10)
    'ns_digby_white': pk.make_ramp(['#2C3480', '#5462B0', '#8E98D4', '#C6C8EC', '#F6E6DC', '#FFF8DC']),
    # a green lamp and its light on the water: deep sea green (0-3), green (4-6), pale (7-10)
    'ns_digby_green': pk.make_ramp(['#14305C', '#146470', '#1EA87C', '#58DC88', '#B4F8A8', '#F4FFDC']),
    # warm lamplight on the water: violet (0-2), plum rose (3-4), amber (5-7), cream (8-10)
    'ns_digby_gleam': pk.make_ramp(['#28306C', '#6C4080', '#C8646C', '#F89C4C', '#FFD070', '#FFF4C0']),
    # a steel frame at dusk: navy (0-2), slate blue (3-5), pale steel (6-8), lamplit (9-10)
    'ns_digby_steel': pk.make_ramp(['#20265C', '#3C4684', '#6A76B4', '#9CA8D4', '#D4D4E8', '#FFF0DC']),
    # a seal's silver coat at dusk: navy (0-1), slate (2-3), blue grey (4-5), silver (6-7), pale muzzle (8-10)
    'ns_digby_seal': pk.make_ramp(['#141A40', '#36447A', '#6478A4', '#94A6C4', '#CCD2E0', '#FFF6E4']),
})
FINE = ('ns_night',)                     # laid in quarter steps; the others in half steps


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


# ---- the picture

# sky: stops of (row, step of ns_night); hill: its crest; wharf: the row of its deck and its foot.
# boats: x the first column, stem the row of the keel's foot at the stem, w the width, h the height of the bow, hull its paint, pane how many columns of its window are lit, lean the mast's slant,
# mast its height above the roof. Left to right each lies a little nearer to us and is drawn over the one before.
PLAN = {
    True: dict(
        sky=[(0, 1.5), (5, 3.0), (9, 5.0), (12, 7.0), (15, 9.0), (18, 10)],
        hill=[(-1, 14), (10, 14.6), (22, 16), (34, 17.6), (46, 19), (56, 19.6), (64, 19)], wharf=(23, 40),
        stars=[(7, 4, 7.5), (20, 7, 6.5), (38, 2, 7.5), (51, 5, 8.0), (60, 9, 6.5)],
        town=[(14, 18, 7.0), (30, 20, 7.5), (41, 21, 7.0), (44, 22, 6.0), (52, 21, 7.0), (62, 22, 6.5)],
        bands=[(36, 5.0), (46, 4.5), (52, 4.0), (57, 3.5), (61, 3.0)],
        boats=[dict(x=-6, stem=43, w=23, h=15, hull='ns_digby_white', mast=9, lean=2),
               dict(x=9, stem=45, w=23, h=15, hull='ns_digby_teal', tall=0.66, pane=3, mast=13, lean=3),
               dict(x=25, stem=48, w=23, h=16, hull='ns_red', mast=11, lean=-3),
               dict(x=42, stem=51, w=24, h=16, hull='ns_ochre', tall=0.5, mast=14, lean=3)],
        seal=(21, 60)),
    False: dict(
        sky=[(0, 1.25), (12, 2.5), (20, 4.0), (24, 4.75), (25, 6.0), (27, 8.5), (29, 10)],
        hill=[(-1, 24), (10, 25), (20, 26.4), (34, 28), (46, 29.4), (56, 30), (64, 29.4)], wharf=(33, 46),
        stars=[(4, 5, 7.0), (9, 14, 6.5), (59, 3, 7.5), (54, 11, 6.5)],
        town=[(21, 29, 7.0), (35, 31, 7.5), (40, 32, 6.0), (50, 31, 7.0), (62, 32, 6.5)],
        bands=[(40, 5.0), (50, 4.5), (55, 4.0), (59, 3.5), (62, 3.0)],
        boats=[dict(x=-6, stem=47, w=20, h=12, hull='ns_digby_white', mast=7, lean=2),
               dict(x=9, stem=49, w=20, h=12, hull='ns_digby_teal', tall=0.66, pane=3, mast=0, lean=3),
               dict(x=25, stem=51, w=20, h=12, hull='ns_red', mast=0, lean=-3),
               dict(x=41, stem=53, w=23, h=13, hull='ns_ochre', tall=0.5, mast=18, lean=3)],
        seal=(21, 61)),
}
PAINT = {'ns_digby_white': (3.0, 6.0), 'ns_digby_teal': (2.6, 5.2), 'ns_red': (2.4, 4.8), 'ns_ochre': (2.4, 5.6)}
LAMPS = ['ns_lamp', 'ns_digby_green', 'ns_lamp', 'ns_lamp']
GLEAM = ['ns_digby_gleam', 'ns_digby_green', 'ns_digby_gleam', 'ns_digby_gleam']


def boat(T, x, stem, w, h, hull, mast, lean, tall=0.56, pane=0, lamp='ns_lamp', glow=1.0, dip=0):
    """A stout working boat of no real model, seen from a little to one side of her bow: the far bow in shade on the left, the near side on the right, a white wheelhouse with one wide dark window running round its
    corner, a lamp on its front edge, one leaning pole, and aft a steel frame, an upside-down U. pane: how many columns of the window, at its back end, are lit; glow: 0 to 1, how bright the lamp is;
    dip: rows she has sunk. Returns the place of the lamp."""
    y0 = stem - h + dip                                         # the row of the rail at the stem; the waterline does not move
    P, B = Tones(), Tones()
    cut = round(0.30 * w)                                       # the stem's column
    u = XX - x
    k = np.clip((YY - y0) / h, 0, 1)                            # 0 at the rail, 1 at the water
    rail = np.round(np.where(u <= cut, y0 + 0.26 * h * np.clip((cut - 1 - u) / cut, 0, 1) ** 1.5, y0 + 0.40 * h * np.clip((u - cut - 1) / (w - cut), 0, 1) ** 0.75))
    far, near = PAINT[hull]
    edge = np.round(0.20 * w * k ** 1.7)                        # the bows flare: narrow at the water, wide at the rail
    front = cut + np.round(0.13 * w * k ** 1.2)                 # and the stem slants back as it goes down
    low = np.round(np.where(u <= front, stem - 0.12 * h * np.clip((front - u) / cut, 0, 1), stem - 0.22 * h * np.clip((u - front) / (w - cut), 0, 1)))
    on = (u >= edge) & (u < w) & (YY >= rail) & (YY <= low)
    c0, c1, c2 = x + round(0.36 * w), x + round(0.49 * w), x + round(0.73 * w)          # the wheelhouse: its front, its corner, its back
    tall = round(tall * h)
    base = y0 + 2
    roof = base - tall
    f0, f1, ft = x + round(0.83 * w), x + round(1.06 * w), roof - 2
    for q in range(f0 + 1, f1):
        B.dot(q, ft, 'ns_digby_steel', 7.0)
    for y in range(ft + 1, base + 6):
        B.dot(f0, y, 'ns_digby_steel', 5.0)
        B.dot(f1, y, 'ns_digby_steel', 6.0)
    for i in range(mast):
        B.dot(c2 - 2 + lean * i / max(1, mast - 1), roof - 1 - i, 'ns_wharf', 4.0 if i < mast - 2 else 6.5)
    for y in range(roof, base + 7):
        for q in range(c0, c2 + 1):
            B.dot(q, y, 'ns_digby_white', 6.2 if q >= c1 else 3.4)
    for y in range(roof + 2, roof + (5 if h > 14 else 4)):
        for q in range(c0, c2):
            B.dot(q, y, 'ns_roof', 1.0)
            if q >= c2 - pane:
                B.dot(q, y, 'ns_lamp', 7.4 if y > roof + 2 else 6.4)
    trim = 'ns_blue' if hull == 'ns_digby_white' else hull
    for q in range(c0 - 1, c2 + 1):
        B.dot(q, roof, trim, near if q >= c1 else far)
    lx, ly = c0 - 1, roof - 1
    fall = np.exp(-((XX - lx) / 6.5) ** 2 - ((YY - ly) / 9.0) ** 2)       # the lamp's light on her own paint
    B.step = np.where((B.step >= 0) & ~np.isin(B.name, [B.index('ns_lamp'), B.index('ns_roof')]), np.minimum(9.5, B.step + 2.6 * glow * fall), B.step)
    over(T, B, YY <= rail)
    s = np.where(u <= front, far - 0.6 * (k > 0.6), near + 0.5 * (k < 0.4) - 0.8 * (k > 0.7))
    P.put(on, hull, whole(s, 2))
    P.put(on & (YY <= rail), 'ns_digby_white', np.where(u <= front, 4.4, 7.0))
    P.step = np.where(P.step >= 0, np.minimum(9.5, P.step + 3.0 * glow * np.exp(-((XX - lx) / 8.0) ** 2 - ((YY - ly) / 12.0) ** 2)), P.step)
    stripe = rail + round(0.27 * h)
    P.put(on & (YY == stripe), hull, np.where(u <= front, far - 1.0, near - 1.6))
    P.put(on & (YY >= low - 1), 'ns_roof', np.where(u <= front, 0.4, 1.4))
    over(T, P)
    return lx, ly


# the light a lamp lays on the water below it, by hand from the hull down: (columns from the lamp, length, step) pieces for each row; the rows with none are plain water
COLUMN = [[(-2, 6, 3.5)], [(-1, 4, 7.5)], [(0, 3, 8.5), (-3, 2, 3.5)], [(-1, 3, 7.5)], [(1, 4, 3.5)], [(0, 3, 8.0)], [(-1, 4, 7.0)], [], [(-2, 3, 3.5), (1, 2, 7.0)], [(0, 3, 7.5)], [(2, 3, 3.0)],
          [(-1, 3, 6.5)], [], [(0, 4, 6.5)], [(-2, 2, 3.0)], [(0, 2, 6.0)], [], [(1, 3, 5.5)], [(-1, 2, 3.0)], [(0, 3, 5.0)], [], [(0, 2, 4.5)], [], [(1, 2, 4.0)]]
# a hull's own colour in the water under it: (columns from the stem, length) by row
COLOUR = [[(-5, 15)], [(-4, 5), (3, 9)], [(-3, 12)], [(2, 8)], [(-4, 4), (4, 4)], [(5, 5)], [(-2, 3)], [(3, 3)]]


def slip(p, seed=0, reach=1.0):
    """How far each row of a reflection is shifted at pose p: whole pixels, in pairs of rows, each pair swaying once a loop."""
    pair = np.floor(np.arange(N) / 2)
    return np.round(reach * (0.5 * np.sin(pair * 2.4 + seed) + 0.8 * np.sin(2 * math.pi * p / BEATS + pair * 1.7))).astype(int)


def lights(T, P, lamps, p, glows):
    """What the boats and their lamps lay on the water."""
    sl = slip(p)
    x0, y0 = P['seal']
    calm = np.hypot((XX - x0 - 3.5) / (4.5 + CLEAR), (YY - y0 + 3) / (3.5 + CLEAR)) < 1        # no light reaches the plain water round the seal
    for b, (lx, _), ramp, glow in zip(P['boats'], lamps, GLEAM, glows):
        stem = b['x'] + round(0.40 * b['w'])
        far, near = PAINT[b['hull']]
        for j, marks in enumerate(COLOUR):
            y = b['stem'] + 1 + j
            for a, n in marks:
                for q in range(stem + a, stem + a + n):
                    c = q + (sl[y] if j > 1 else 0) if y < N else -1
                    if 0 <= c < N and not calm[y, c] and T.names[T.name[y, c]] == 'ns_sea_dusk':
                        T.dot(c, y, b['hull'], (far if q < stem else near) - 1.4 - 0.22 * j)
        for j, marks in enumerate(COLUMN):
            y = b['stem'] + 1 + j
            if y >= N or glow <= 0:
                continue
            for a, n, st in marks:
                c, away = lx + a + sl[y], -1 if lx < x0 else 1
                if st <= 4 and calm[y, max(0, c):c + n].any():
                    continue
                while calm[y, max(0, c):c + n].any():               # a bright piece makes way for her, whole
                    c += away
                for q in range(c, c + n):
                    T.dot(q, y, ramp, 2 + (st - 2) * glow)


# a harbour seal's head, 8 px wide, round and silver grey, looking at us, to the left and to the right: the outline and the freckles stay, the eyes and the muzzle move.
# s coat, g its lilac rim from the lamps, f freckle, d shade, e eye, n nose, m pale muzzle
SEAL = {'us': ['..gggg..', '.ssfsss.', 'sfssssfs', 'sesssses', 'ssmnnmss', 'smmmmmms', '.dmmmmd.'],
        'left': ['..gggg..', '.ssfsss.', 'sfssssfs', 'sesssess', 'smnnmsss', 'mmmmmmss', '.mmmmsd.'],
        'right': ['..gggg..', '.ssfsss.', 'sfssssfs', 'ssessses', 'sssmnnms', 'ssmmmmmm', '.dsmmmm.']}
SEAL_INKS = dict(g=('ns_sea_dusk', 7.6), s=('ns_digby_seal', 5.0), d=('ns_digby_seal', 3.2), f=('ns_digby_seal', 3.4), e=('ns_digby_seal', 0.0), n=('ns_digby_seal', 0.0), m=('ns_digby_seal', 8.0))
# the water closing round her neck, a little wider than the head: {rows below her chin: pieces of (columns from her, length, step)}; dark only under the chin
NECK = {0: [(-2, 2, 6.5), (8, 2, 6.5)], 1: [(1, 6, 1.8), (-1, 2, 6.5), (7, 2, 6.5)], 2: [(0, 7, 5.0)]}
CLEAR = 3                                                   # columns of plain water kept free on both sides of her
# the story, in poses of the loop: how many rows of her are under water (her eyes go last); where she looks; the ring she leaves; the white boat's lamp; the gull; which boat dips when
UNDER = {8: 2, 9: 3, 27: 3, 28: 1}
GONE = range(10, 27)
LOOK = {2: 'left', 3: 'left', 4: 'left', 5: 'right', 6: 'right', 7: 'right'}
RING = (10, 20)
LIT = {11: 0.35, 12: 0.7, 24: 0.7, 25: 0.35, **{q: 1.0 for q in range(13, 24)}}
DIPS = [range(6, 9), range(2, 5), range(12, 15), range(19, 22)]
# a gull: k dark tip, g wing grey, w white, y bill; then (drawing, columns and rows from its perch) by pose
GULL = {'up': ['k......', '.gg....', '..ggk..', '..wwwwy', '.www...'], 'mid': ['...k...', '..wwwwy', '.wwgg..', '..gg...', '.k.....'], 'stand': ['...wwy', '.ggwww', 'kggww.', '...y..']}
GULL_INKS = dict(w=('ns_white', 7.4), g=('ns_white', 3.4), k=('ns_roof', 2.0), y=('ns_ochre', 5.0))
VISIT = {13: ('mid', -5, -7), 14: ('up', -2, -3), **{q: ('stand', 0, 0) for q in range(15, 22)}, 22: ('up', -2, -3), 23: ('mid', -5, -6)}


def ring(p, x, y):
    """The ring she leaves, as two fields: its crest, 0 to 1 (near and far arcs, open at both sides), and the columns by which it bends the lights it crosses."""
    if not RING[0] <= p < RING[1]:
        return np.zeros((N, N)), np.zeros((N, N), int)
    t = p - RING[0]
    a = 3.5 + 1.75 * t
    b = 0.34 * a
    reach = b * np.sqrt(np.clip(1 - ((XX - x) / a) ** 2, 0, 1))
    crest = (np.abs(XX - x) < 0.9 * a) & ((YY == np.round(y + reach)) | (YY == np.round(y - reach)))
    near = np.abs(np.hypot((XX - x) / a, (YY - y) / b) - 1) < 1.2 / b
    return crest * (1 - ease((t - 5) / 5)), np.where(near, np.where((YY.astype(int) % 2) == 0, 1, -1), 0) * (t < 8)


def seal(T, x, y, p):
    """The seal's head, her chin on row y; she sinks straight down."""
    rows = SEAL[LOOK.get(p, 'us')]
    for j, marks in NECK.items():
        for a, n, step in marks:
            for q in range(x + a, x + a + n):
                T.dot(q, y + j, 'ns_sea_dusk', step)
    T.sprite(rows[:len(rows) - UNDER.get(p, 0)], x, y, SEAL_INKS)


def water(T, P):
    s = np.full((N, N), float(P['bands'][0][1]))
    for row, step in P['bands'][1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, 2) > 0.55), step, s)
    T.put(YY >= P['wharf'][1] - 4, 'ns_sea_dusk', s)


def background(P):
    T = Tones()
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    T.put(YY < N, 'ns_night', whole(s, 4))
    crest = np.round(curve(P['hill'], XX) + 0.8 * (vn(XX, 0 * XX, 2.6, 5) - 0.5))
    for x, y, step in P['stars']:
        T.dot(x, y, 'ns_night', step)
    T.put(YY >= crest, 'ns_night', 3.5)
    T.put(YY >= crest + 3, 'ns_night', 2.5)
    for x, y, step in P['town']:
        T.dot(x, y, 'ns_lamp', step)
    deck, foot = P['wharf']
    water(T, P)
    T.put((YY >= deck) & (YY <= foot), 'ns_wharf', 0.4)
    T.put(YY == deck, 'ns_wharf', 4.4)
    T.put(YY == deck + 1, 'ns_wharf', 1.8)
    for i, q in enumerate((1, 5, 8, 13, 17, 20, 24, 29, 32, 36, 40, 45, 48, 52, 57, 61)):
        T.put((XX == q) & (YY > deck + 1) & (YY <= foot), 'ns_wharf', 2.0 if i % 3 else 2.8)
    return T


_STILL = {}


def frame_at(p, art):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = background(P)
    W = Tones()                                             # the water with its lights, then the ring bends it
    over(W, _STILL[art])
    glows = [LIT.get(p, 0.0), 1.0, 1.0, 1.0]
    fleet = Tones()
    lamps = [boat(fleet, lamp=LAMPS[i], glow=glows[i], dip=int(p in DIPS[i]), **dict(b, pane=3 if i == 0 and glows[0] > 0.6 else b.get('pane', 0))) for i, b in enumerate(P['boats'])]
    lights(W, P, lamps, p, glows)
    x, y = P['seal']
    crest, bend = ring(p, x + 3.5, y)
    wet = YY > P['boats'][1]['stem'] + 2
    col = np.clip(XX.astype(int) + np.where(wet, bend, 0), 0, N - 1)
    W.step, W.name = np.take_along_axis(W.step, col, 1), np.take_along_axis(W.name, col, 1)
    W.step = np.where(wet & (crest > 0.1), np.minimum(9, W.step + 2.6 * crest), W.step)
    if RING[0] <= p < RING[1]:
        uncross(W)                                          # bent lights may leave a small plus
    if p not in GONE:
        seal(W, x, y, p)
    T = W
    thin = np.isin(fleet.name, [fleet.index('ns_digby_steel'), fleet.index('ns_wharf')]) & (fleet.step >= 0)
    beside = np.roll(thin, 1, 1) | np.roll(thin, -1, 1)          # the wharf's edge breaks off beside each pole and frame, or the two make a cross
    T.step = np.where(beside & (YY >= P['wharf'][0]) & (YY <= P['wharf'][0] + 1), 0.4, T.step)
    over(T, fleet)
    for (x, y), ramp, glow in zip(lamps, LAMPS, glows):
        for dx, dy, st in ((0, 0, 9.2), (1, 0, 9.2), (0, 1, 7.4), (1, 1, 7.4)):
            T.dot(x + dx, y + dy, ramp if glow else 'ns_roof', 1 + (st - 1) * glow if glow else 5.0)
    if p in VISIT:
        name, dx, dy = VISIT[p]
        b = P['boats'][0]
        T.sprite(GULL[name], lamps[0][0] + 2 + dx, lamps[0][1] + dy, GULL_INKS, flip=p >= 22)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'boats')


if __name__ == '__main__':
    skies = {'blue hour': [(y, pk.shade('ns_night', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)
