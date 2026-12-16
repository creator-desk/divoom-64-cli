"""red-cliffs-cavendish: red sandstone cliffs over a pale beach late in the day, the opener of the Prince Edward Island series on a 64x64 LED panel.

The picture. A wall of red sandstone some 8 m high runs away from us on the left, laid down in thin level beds and broken by upright faces, undercut at its foot; thick mint and deep green grass with a few daisies hangs
over its edge, and a sandy path comes to it. Below lies a small cove of rose-cream sand with fallen blocks; the water goes from lilac over the red sand to clear blue. A stack of the same rock stands a little offshore
with five small double-crested cormorants on its steps, one with its wings half open to dry. Six bathers: two wade hand in hand, one swims, one floats, one lies on a towel and a child runs. Cream clouds lie low over the sea.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Two small waves run up the sand and slide back, and the sand they wetted dries. The child waits for the second one, runs in, jumps it and wades
back. The drying cormorant folds its wings and opens them again, and two others turn their heads. The shadow of a small cloud slides along the cliff and is gone.

The face. The horizon lies ten rows lower. Nothing at x 10-54 above row 28 changes; the cloud's shadow comes in softly below that.

For the rest of the series.

Text. Pale skies: TEXT, a clock in deep field green and a date in red clay, dark on pale; every pixel behind it has relative luminance TEXT_MIN_LUMA or more. Dusk and night: TEXT_LIGHT, a clock in pale mint and a date in
dusty clay rose, light on dark; TEXT_LIGHT_MAX_LUMA or less. SAFE and SAFE_LIGHT give each ramp's limit, and both are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). The light comes from the right, a little behind us (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); over; poly (a mask); uncross (breaks small plus shapes); inks (a sprite's legend);
- sky, cloud;
- cliff (beds of red rock from hand-laid faces), stack, boulder, turf (grass that hangs over an edge);
- Shore (metres from the water's edge), wash (waves that run up the sand and slide back), beach;
- cormorant, swimmer, ground (metres and scale to pixels);
- field (rows that curve over the land), maple, spruce, house, lantern, glow, milky_way;
- water, mirror, small_boat, gull, person (6, 9 and 13 px), line;
- curve, vn, ease, whole, colours, beat."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'red-cliffs-cavendish'
FRAMES, SPEED = 48, 200
META = {"title": "Red Cliffs", "category": "nature",
        "description": "Late sun on the red sandstone cliffs of Cavendish, Prince Edward Island: small waves run up a pale beach, swimmers splash, and a cormorant dries its wings on a sea stack. "
                       "#pei #beach #pixelart"}
# the series' dark pair, for pale skies: a clock in deep field green and a date in red clay
TEXT = ('#08342C', '#5C120E')
# the series' light pair, for dusk and night: a clock in pale mint and a date in dusty clay rose
TEXT_LIGHT = ('#E4FFEA', '#FFC6A4')
TEXT_MIN_LUMA, TEXT_LIGHT_MAX_LUMA = 0.306, 0.101
SAFE = {'pe_day': 0.8, 'pe_golden': 0.8, 'pe_dusk': 7.2, 'pe_night': 8.3, 'pe_dawn': 0.8, 'pe_cloud': 0.0, 'pe_sea': 4.0, 'pe_shoal': 0.8, 'pe_bay': 6.8, 'pe_pond': 5.4, 'pe_white': 1.7,
        'pe_cliff': 7.4, 'pe_clay': 6.4, 'pe_soil': 8.4, 'pe_sand': 2.6, 'pe_marram': 4.3, 'pe_grass': 4.0, 'pe_field': 6.7, 'pe_maple': 4.4, 'pe_hay': 3.5, 'pe_blossom': 3.2,
        'pe_berry': 6.9, 'pe_blue': 5.6, 'pe_butter': 3.1, 'pe_brick': 7.0, 'pe_wood': 5.1, 'pe_mussel': 7.7, 'pe_lamp': 5.2, 'pe_fox': 5.9, 'pe_skin': 5.6}
SAFE_LIGHT = {'pe_day': None, 'pe_golden': None, 'pe_dusk': 3.5, 'pe_night': 6.3, 'pe_dawn': None, 'pe_cloud': None, 'pe_sea': 0.6, 'pe_shoal': None, 'pe_bay': 4.9, 'pe_pond': 2.6,
              'pe_white': None, 'pe_cliff': 3.7, 'pe_clay': 2.8, 'pe_soil': 5.0, 'pe_sand': None, 'pe_marram': 1.2, 'pe_grass': 1.2, 'pe_field': 3.4, 'pe_maple': 1.6, 'pe_hay': 1.1,
              'pe_blossom': 0.4, 'pe_berry': 3.0, 'pe_blue': 2.7, 'pe_butter': 0.8, 'pe_brick': 3.7, 'pe_wood': 2.1, 'pe_mussel': 5.3, 'pe_lamp': 3.0, 'pe_fox': 3.2, 'pe_skin': 2.9}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # soft blue late-day sky: summer blue (0-2), soft blue (3-4), pale blue (5-6), pearl (7-8), cream (9-10)
    'pe_day': pk.make_ramp(['#4690DA', '#70AEE8', '#9CCAF0', '#C8E0F4', '#EEE8E6', '#FFF0D4']),
    # golden-hour sky: blue (0-1), periwinkle (2-3), rose cream (4-5), apricot (6-7), gold (8), pale gold (9-10)
    'pe_golden': pk.make_ramp(['#5488D8', '#98B0E8', '#E4C8DA', '#FFCCAC', '#FFDA88', '#FFF2BE']),
    # blue-dusk sky: night blue (0-1), dusk blue (2-4), periwinkle (5-6), mallow pink (7-8), rose clay (9-10)
    'pe_dusk': pk.make_ramp(['#121C54', '#223888', '#3E5CB4', '#7680CC', '#CC92C0', '#FFB49E']),
    # starry night sky: ink (0-1), night blue (2-4), violet blue (5-6), lilac (7-8), star cream (9-10)
    'pe_night': pk.make_ramp(['#050A28', '#0C1846', '#1A2E6C', '#3E4C90', '#8884C0', '#F6EEE6']),
    # dawn sky, and the glassy bay under it: blue (0-1), periwinkle (2-3), lilac (4-5), rose (6), peach (7-8), pale gold (9-10)
    'pe_dawn': pk.make_ramp(['#6488D4', '#9CACE6', '#D6BEE2', '#FAC2C8', '#FFD8B2', '#FFF2CE']),
    # cream cloud: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'pe_cloud': pk.make_ramp(['#8A9CD4', '#B0BAE4', '#D6D2E8', '#F4E0DE', '#FFF0DA', '#FFFCF0']),
    # pale blue sea: deep (0-2), blue (3-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'pe_sea': pk.make_ramp(['#144E8E', '#2476B4', '#48A0D2', '#82C8E4', '#BCE4EE', '#F8F8EC']),
    # shallow water over red sand, from the sea to the shore: blue (0-2), blue lilac (3-4), lilac (5-6), rose lilac (7-8), rose (9-10)
    'pe_shoal': pk.make_ramp(['#3E92CC', '#78B2DE', '#A8BAE4', '#CEB2D8', '#EAB0BC', '#FACCBA']),
    # dark calm bay and the light stirred up in it: ink (0-2), blue black (3-4), deep teal (5), glowing blue-green (6-8), mint white (9-10)
    'pe_bay': pk.make_ramp(['#040C24', '#081E42', '#0C3C62', '#108A98', '#38D8C4', '#D8FFE8']),
    # pond water: deep blue-green (0-2), pond blue (3-5), silver green (6-7), sky in it (8-10)
    'pe_pond': pk.make_ramp(['#0E2C4C', '#1A506C', '#347E92', '#6CB0BA', '#B6DADA', '#F8F0DE']),
    # white paint, most of it in shade, foam and sails: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'pe_white': pk.make_ramp(['#4A72B8', '#7E9ED8', '#B2CAEC', '#DCE6F4', '#FFF6E6', '#FFFFF8']),
    # red sandstone: violet plum (0-1), plum (2-3), brick (4-5), red rose (6), rose (7-8), lit edge (9-10)
    'pe_cliff': pk.make_ramp(['#38124C', '#6E2050', '#AA3044', '#DC5046', '#F28472', '#FFC8B0']),
    # red clay, dry: earth banks and roads: plum (0-1), wine (2-3), red clay (4-5), clay rose (6-7), dusty rose (8-10)
    'pe_clay': pk.make_ramp(['#48183E', '#862C42', '#BA463C', '#DE7054', '#F4A282', '#FFD8BC']),
    # red soil in rows, freshly turned: ink plum (0-2), wine (3-4), red brown (5-6), red earth (7-8), sunlit (9-10)
    'pe_soil': pk.make_ramp(['#2A103C', '#561C44', '#84293E', '#B04438', '#D8704C', '#F8B28C']),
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
    # shorn gold field, hay and biscuit: plum (0-1), russet (2-3), honey (4-5), gold (6-7), pale straw (8-10)
    'pe_hay': pk.make_ramp(['#5A3058', '#A05A50', '#DC984C', '#FAC65A', '#FFE28A', '#FFF6CC']),
    # potato blossom, white and mauve: violet (0-2), mauve (3-5), pale mauve (6-7), white (8-10)
    'pe_blossom': pk.make_ramp(['#4E468C', '#8470BC', '#B8A0DE', '#DEC8F2', '#F8ECF6', '#FFFFFA']),
    # strawberries, red paint and red cloth: wine (0-1), dark red (2-3), berry red (4-5), coral (6-7), pale (8-10)
    'pe_berry': pk.make_ramp(['#480C3E', '#8C1444', '#CC1E40', '#F44C4A', '#FF8E80', '#FFD6C6']),
    # blue paint, boats and denim: navy (0-1), royal (2-3), clear blue (4-5), sky blue (6-7), pale (8-10)
    'pe_blue': pk.make_ramp(['#14225C', '#20488E', '#3078BE', '#60A8DE', '#A4D4F2', '#F0F8F4']),
    # yellow paint, boats and cloth: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    # old brick: violet (0-1), plum (2-3), dusty brick (4-5), rosy brick (6-7), sunlit (8-10)
    'pe_brick': pk.make_ramp(['#2E184C', '#5E2C56', '#964450', '#C2685C', '#E89E84', '#FCD6BC']),
    # weathered wood and shingle, boardwalks, posts: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver (6-7), sunlit (8-10)
    'pe_wood': pk.make_ramp(['#2A2452', '#56507C', '#8E74A4', '#CAA4B0', '#E6CEB8', '#FFF0D8']),
    # mussel shells, cormorants, roofs and anything blue-black: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
    # lanterns and lit windows, and whatever stands in their light: night blue (0-1), plum (2-3), brick rose (4), orange (5-6), butter (7-8), cream (9-10)
    'pe_lamp': pk.make_ramp(['#1C1E5A', '#5C2C68', '#BC5450', '#FF983E', '#FFD270', '#FFF6D2']),
    # fox, fur and hair: ink plum (0-1), dark brown (2-3), russet (4-5), orange (6), apricot (7-8), white fur (9-10)
    'pe_fox': pk.make_ramp(['#2C1234', '#6A2834', '#B24A2C', '#EA7A34', '#FFB87A', '#FFF0DE']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'pe_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
})
FINE = ('pe_day', 'pe_golden', 'pe_dusk', 'pe_night', 'pe_dawn')          # ramps laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


# ---- sky and clouds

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


# ---- red rock

# the beds of the sandstone from the turf down: (share of the height where the bed starts, steps lighter or darker, how far it stands out in pixels)
BEDS = [(0.00, -0.4, 0), (0.07, 0.6, 1), (0.13, -1.6, -1), (0.17, 0.5, 1), (0.26, -0.9, 0), (0.29, 0.3, 0), (0.37, -2.0, -1), (0.41, 0.9, 2), (0.51, -0.7, 1), (0.55, 0.2, 1), (0.61, -1.8, -1), (0.65, 0.6, 1), (0.74, -0.5, 0),
        (0.80, 0.1, 0), (0.86, -2.6, -2)]


def cliff(T, faces, right=None, cuts=(), light=0.0, ramp='pe_cliff', beds=BEDS, seed=1, lip=1.4):
    """Low broken sandstone in level beds. faces: hand-laid upright faces from left to right, (first column, row of the edge there, row of the foot there, step: 6 to 7.5 toward the sun, 2.5 to 4 turned away), the last
    entry closing the wall; the edge and foot run straight between them, so the beds draw together with distance. Each face jogs by a pixel from bed to bed and carries the beds a little higher or lower than its
    neighbour. cuts: short upright breaks (column, share from, share to). right=(left end, right end) True where the wall ends in the open: the beds then step in and out. The last bed is the undercut foot."""
    xs = np.array([f[0] for f in faces], float)
    top, foot = np.interp(XX, xs, [f[1] for f in faces]), np.interp(XX, xs, [f[2] for f in faces])
    v = (YY - top + 0.5) / np.maximum(foot - top + 1, 1)
    v = v + 0.020 * (vn(XX, 0 * XX, 9.0, seed) - 0.5) * 2
    starts = np.array([b[0] for b in beds])
    ends = right or (False, False)

    def bed_of(v):
        return np.clip(np.searchsorted(starts, v, side='right') - 1, 0, len(beds) - 1)
    b = bed_of(v)
    jog = np.array([[(-1, 0, 0, 1)[int(4 * _hash(float(i), float(j), seed))] for i in range(len(faces))] for j in range(len(beds))])
    face = np.zeros((N, N), int)
    for i in range(1, len(faces) - 1):
        face[XX >= xs[i] + jog[b, i]] = i
    tilt = np.array([0.05 * (_hash(float(i), 3.0, seed) - 0.5) for i in range(len(faces))])
    v = v + tilt[face]
    b = bed_of(v)
    out = np.array([q[2] for q in beds])[b]
    lo = xs[0] - (out + jog[b, 0] * 0.5 if ends[0] else 0)
    hi = xs[-1] + (out + jog[b, -1] * 0.5 if ends[1] else 0)
    on = (XX >= np.round(lo)) & (XX <= np.round(hi)) & (YY >= np.round(top)) & (YY <= np.round(foot))
    tone = np.array([f[3] for f in faces])[face]
    lift = np.array([q[1] for q in beds])[b]
    s = tone + lift * np.where(tone > 4.5, 1.0, 0.6)
    above = np.vstack([b[:1], b[:-1]])
    s = s + lip * ((b != above) & (out > 0) & (tone > 4) & (vn(XX, YY, 3.0, seed + 5) > 0.22))          # the sun along a bed's upper edge, broken
    s = s + 1.5 * (vn(XX / 13.0 + 3.7 * b, 1.7 * b, 1.0, seed + 8) - 0.5)                                   # each bed changes tone slowly along its length
    T.put(on, ramp, whole(np.clip(s, 0.6, 8.6) + light, 1))
    for x, a, z in cuts:
        for y in range(N):
            if 0 <= x < N and on[y, x] and a <= v[y, x] <= z:
                T.dot(x, y, ramp, max(0.8, T.step[y, x] - 2.6))
                if x + 1 < N and on[y, x + 1] and tone[y, x + 1] > 4:
                    T.dot(x + 1, y, ramp, min(8.6, T.step[y, x + 1] + 0.8))
    return on


# the same rock further off: fewer, thicker beds, so that they stay whole at 1x
FAR_BEDS = [(0.00, -0.2, 0), (0.08, 0.6, 1), (0.15, -1.5, 0), (0.20, 0.5, 1), (0.33, -0.8, 0), (0.38, 0.3, 0), (0.47, -1.9, -1), (0.52, 0.9, 1), (0.64, -0.2, 1), (0.71, -1.3, 0), (0.76, 0.2, 0), (0.86, -2.6, -2)]


def stack(T, left, right, foot, tone=(3.4, 6.6), split=0.42, light=0.0, beds=FAR_BEDS, ramp='pe_cliff', seed=4, sun=1):
    """A sea stack of the same red rock. left, right: its hand-laid outlines as (column, row) points from the top down, one side nearly sheer, the top aslant; foot: the waterline row; split: where the shaded face ends, as a share of
    the width, wandering from bed to bed. A dark wet band and the water's white edge at its foot."""
    a = np.interp(YY, [q[1] for q in left], [q[0] for q in left])
    z = np.interp(YY, [q[1] for q in right], [q[0] for q in right])
    top = np.interp(XX, [left[0][0], right[0][0]], [left[0][1], right[0][1]])
    v = (YY - top) / np.maximum(foot - top, 1)
    b = np.clip(np.searchsorted([q[0] for q in beds], v + 0.02 * (vn(XX, 0 * XX, 4.0, seed) - 0.5), side='right') - 1, 0, len(beds) - 1)
    out = np.clip(np.array([q[2] for q in beds])[b], -1, 1)
    jog = np.array([(-0.6, 0, 0.5)[int(3 * _hash(float(j), 5.0, seed))] for j in range(len(beds))])[b]
    on = (XX >= np.round(a - 0.5 * out)) & (XX <= np.round(z + 0.6 * out)) & (YY >= np.round(top)) & (YY <= foot)
    u = (XX - a) / np.maximum(z - a, 1) + 0.2 * jog + 0.16 * (vn(YY, 0 * YY, 5.0, seed) - 0.5)
    u = u if sun > 0 else 1 - u
    s = np.where(u < split, tone[0], tone[1]) + np.array([q[1] for q in beds])[b] * np.where(u < split, 0.5, 1) + 1.0 * (u > 0.86)
    T.put(on, ramp, whole(np.clip(s, 0.8, 8.4) + light, 1))
    T.put(on & (YY >= foot - 1 - (vn(XX, 0 * XX, 3.0, seed) > 0.6)), ramp, np.where(u < split, 1.4, 2.6) + light)
    T.put(on & (YY == foot) & (vn(XX, 0 * XX, 2.0, seed + 3) > 0.66), 'pe_white', 7.0)
    for x in range(N):
        if on[int(foot), x] or (x and on[int(foot), x - 1]) or (x < N - 1 and on[int(foot), x + 1]):
            if vn(x, 1, 2.2, seed) > 0.42:
                T.dot(x, foot + 1, 'pe_white', 7.0 + light)
    mid = int((left[-1][0] + right[-1][0]) / 2)
    for j, marks in enumerate((((-5, 3), (1, 2)), ((-2, 3), (4, 2)), ((-4, 2), (2, 2)))):   # its broken reflection: short plum-rose pieces close under the foot, as bright as the water round them
        for q, long in marks:
            for x in range(mid + q, mid + q + long):
                if 0 <= x < N and foot + 2 + j < N and T.names[T.name[int(foot) + 2 + j, x]] in ('pe_shoal', 'pe_sea'):
                    y = int(foot) + 2 + j
                    T.dot(x, y, 'pe_shoal', (min(8.4, T.step[y, x] + 1.7) if T.names[T.name[y, x]] == 'pe_shoal' else 5.6) + light)
    return on


# blocks fallen from the cliff, the sun on the right: l lit top, m lit face, s shaded face, d its foot
BOULDERS = {7: ['..lll..', '.smmll.', 'ssmmmml', 'dssmmmd'], 5: ['.ll..', 'smmll', 'dssmm'], 4: ['.lll', 'ssmm'], 3: ['.l.', 'smm']}


def boulder(T, x, foot, wide=5, light=0.0, ramp='pe_cliff', flip=False):
    """A block fallen from the cliff, 7, 5, 4 or 3 px wide, its left column x and its lowest row foot; a soft shadow to its left."""
    rows = BOULDERS[wide]
    for q in range(-2, wide - 2):
        if 0 <= x + q < N and 0 <= foot < N - 1:
            n = T.names[T.name[foot + 1, x + q]]
            if n != ramp:
                T.dot(x + q, foot + 1, n, T.step[foot + 1, x + q] - 1.6)
    T.sprite(rows, x, foot, dict(l=(ramp, 7.8), m=(ramp, 6.4), s=(ramp, 4.0), d=(ramp, 2.4)), flip=flip, light=light)


def turf(T, edge, back, light=0.0, ramp='pe_grass', deep='pe_field', seed=4, hang=2.4, blow=None):
    """Grass that runs to a cliff's edge and hangs over it. edge, back: (column, row) points of the near edge and of the skyline or far side. Mint in the sun, deep green in the hollows; a bright broken rim along the edge;
    under it uneven tongues up to `hang` px long. blow: an array of steps the wind adds."""
    c = np.arange(N, dtype=float)
    e = np.interp(c, *zip(*edge), left=99, right=99)
    b = np.interp(c, *zip(*back), left=99, right=99)
    e, b = np.floor(e + 0.5), np.floor(b + 0.5)
    e = np.where((c < edge[0][0] - 0.5) | (c > edge[-1][0] + 0.5), 99, e)
    on = (YY >= b) & (YY < e) & (e < 90)
    u = (YY - b) / np.maximum(e - b, 1)
    n = vn(XX + 1.5 * YY, YY * 2.0, 5.0, seed)
    s = 4.8 + 1.2 * u + 2.4 * (n - 0.5) + light + (blow if blow is not None else 0)
    T.put(on, ramp, whole(s, 1))
    T.put(on & (n < 0.30) & (u < 0.85), deep, whole(4.6 + light + 1.5 * n, 1))
    T.put((YY == e - 1) & on, ramp, whole(7.6 + light + (blow if blow is not None else 0) - 1.4 * (vn(XX, 0 * XX, 1.7, seed + 1) < 0.4), 1))
    for x in range(N):
        if e[x] < 90:
            long = int(round(hang * float(vn(x, 0, 1.9, seed + 2)) ** 1.5 + 0.55))
            for j in range(long):
                T.dot(x, e[x] + j, deep if j == long - 1 and j else ramp, (3.6 if j == long - 1 and j else 4.6) + light)


# ---- water and beach

def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


class Shore:
    """A beach and the sea beside it. line: the mean waterline as hand-laid (column, row) points; land: points that close the dry side into a polygon; horizon: its row; eye: the viewer's height in metres. `out` is each pixel's
    distance from the waterline in metres, positive at sea, so that waves and wet sand keep their true size near and far."""

    def __init__(self, line, land, horizon, eye=9.5, flat=1.7, soft=4.0):
        pts = along(line)
        d = np.stack([np.hypot(XX - x, (YY - y) * flat) for x, y in pts[::3]])
        near = d.min(0)
        d = near - soft * ease(near / 10.0) * (np.log(np.exp((near - d) / soft).sum(0)) - np.log(soft * 1.2))     # a soft minimum, so that waves stay round in a bay
        dry = poly(list(map(tuple, pts)) + list(land))
        self.horizon, self.dry = horizon, dry
        self.scale = np.maximum(YY - horizon + 0.5, 0.5) / eye              # pixels to a metre on the ground at each row
        d = np.where(dry, -d, d)
        gy, gx = np.gradient(d)
        self.steep = np.clip(np.hypot(gx, gy), 0.15, 1.25)                  # how fast that distance changes from pixel to pixel, so that a line of foam keeps one width
        self.out = d / self.scale


RUN = 1.5                             # how far a wave runs up the sand, in metres


def run_at(t):
    """How far up the sand the water stands, 0 to 1, at the time t (0 to 1) after a wave reached the waterline: up quickly, back slowly."""
    t = np.asarray(t, float) % 1.0
    return np.where(t < 0.34, ease(t / 0.34), 1 - ease((t - 0.34) / 0.60))


def wash(T, S, p, waves=2, sand='pe_sand', shoal='pe_shoal', ramp='pe_sea', foam='pe_white', calm=None, far=6.0, seed=6):
    """The gentle surf of a pale beach at pose p: the sea from the horizon in, the red sand showing through the shallows as lilac and rose, two or three low lines of surf coming in and one sheet of water running up the sand and
    sliding back, the sand dark where it has been and drying again. Each line takes the next one's place `waves` times a loop, so the loop closes by itself. calm: 0 to 1, where the surf is weaker (an array)."""
    q = S.out
    phase = waves * p / BEATS + 0.15
    sea = ~S.dry & (YY >= S.horizon)
    y = np.maximum(YY - S.horizon, 0)
    wander = vn(XX / 7.0, YY / 1.3, 1.0, seed) - 0.5
    roll = np.sin(2 * math.pi * (4.6 * np.log(y / 3.0 + 1) + 0.9 * wander - p / BEATS))
    s = np.interp(y, [0, 3, 7, 12, 24, 46], [6.4, 5.6, 4.0, 2.9, 2.7, 3.0]) + np.where(roll > 0.55, 1.0, np.where(roll < -0.7, -0.7, 0))
    T.put(sea, ramp, whole(s, 2))
    m = q + 0.8 * wander
    T.put(sea & (m < far), shoal, whole(np.interp(m, [0, 0.7, 2.2, 4.0, far], [8.0, 6.4, 4.4, 2.4, 0.6]) + 0.7 * np.where(roll > 0.55, 1, 0), 2))
    strong = 1.0 if calm is None else 1.0 - calm
    for i in range(waves):                                                      # low waves on their way in
        t = (phase + i) % waves / waves
        at = far * 1.2 * (1 - t) ** 1.15 + 0.9 * (vn(XX, YY, 9.0, seed + i) - 0.5)
        d = (q - at) * S.scale
        broken = vn(XX + 17 * i, YY, 4.0, seed + 3) < (0.55 + 0.5 * t) * strong
        T.put(sea & (d > 0) & (d < 1.6) & (t > 0.1) & (t < 0.9), shoal, whole(np.interp(m, [0, 5, far], [6.4, 3.2, 1.2]), 2))      # the front's shade
        T.put(sea & (np.abs(d) < 0.62 * S.steep) & broken & (t > 0.12) & (t < 0.9), foam, whole(6.4 + 2.4 * t, 1))
    up = RUN * strong
    edge = up * run_at(phase) + 0.25 * (vn(XX, YY, 5.0, seed + 9) - 0.5)
    last = np.clip((-q + 0.1) / np.maximum(up, 0.1), 0, 1)                                 # how near the top of the run this sand lies
    wet = S.dry & (-q < up * 1.04)
    since = (phase - (0.34 + 0.60 * (0.5 + 0.5 * (1 - 2 * last)))) % 1.0                  # poses since the water left it, as a share of a wave
    dark = 2.6 * (1 - ease(since / 0.8)) + 0.8
    T.put(wet, sand, whole(np.clip(T.step - dark, 3.6, 9), 2))
    film = S.dry & (-q < edge)
    T.put(film, shoal, whole(8.4 + 0.8 * last, 2))
    T.put(S.dry & (np.abs(-q - edge) * S.scale < 0.62 * S.steep) & (phase % 1.0 < 0.80), foam, 8.6 - 1.4 * float(ease(phase % 1.0)))
    T.put((np.abs(q) * S.scale < 0.55 * S.steep) & (phase % 1.0 > 0.72) & (vn(XX, YY, 3.0, 2) > 0.45), foam, 7.4)


def beach(T, S, light=0.0, ramp='pe_sand', seed=8):
    """Dry pale sand in long soft swells, a little cooler far away."""
    n = vn(XX, YY * 2.6, 9.0, seed)
    T.put(S.dry, ramp, whole(6.3 + light + 0.9 * (n > 0.62) - 0.8 * (n < 0.3) - 0.6 * (S.scale < 2.7), 2))


# ---- cormorants

# feet on the last row. k black, b blue-black back, y the slate bill, w a wing held out, v its drooping tip
CORMORANT = {
    'upright': ['..ky', '.bk.', 'bbk.', '.bb.'],
    'look': ['.yk.', '.bk.', 'bbk.', '.bb.'],
    'tall': ['..ky', '..k.', '.bk.', 'bbk.', '.bb.'],
    'back': ['.yk.', '..k.', '.bk.', 'bbk.', '.bb.'],
    'rest': ['..ky', 'bbk.', '.bb.'],
    'dry': ['....ky', '.w..k.', 'wwwbkw', 'w.vbkv', '...bb.'],
    'half': ['....ky', '....k.', '.wwbkw', '..vbk.', '...bb.'],
    'fold': ['....ky', '...bk.', '..bbk.', '...bb.'],
}
CORMORANT_INK = dict(k=('pe_mussel', 0.8), b=('pe_mussel', 2.4), y=('pe_mussel', 5.0), w=('pe_mussel', 3.4), v=('pe_mussel', 2.4))


def cormorant(T, x, foot, pose='upright', flip=False, light=0.0):
    """A double-crested cormorant beside people of 6 px: 4 px upright, 5 with its neck stretched or its wings out, its feet on row foot: poses of CORMORANT."""
    T.sprite(CORMORANT[pose], x, foot, CORMORANT_INK, flip=flip, light=light)


# ---- people

# h hair, s skin, z skin in shade, c swimwear, t towel, r the lighter water round a floating body
SWIMMERS = {
    'wade': ['.hh.', '.hs.', 'sccs', 'sccs', '.cc.', '.s.s'],
    'child': ['.hh.', '.hs.', 'sccs', '.cc.', '.s.s'],
    'run1': ['..hh.', '..hs.', 'zccss', '.cc..', '.szs.', 's...s'],
    'run2': ['..hh.', '..hs.', '.ccs.', 'zcc..', '..ss.', '..z..'],
    'walk1': ['.hh.', '.hs.', 'sccs', 'zccs', '.cc.', '.s.z'],
    'walk2': ['.hh.', '.hs.', 'zccs', 'sccz', '.cc.', '.zs.'],
    'jump': ['s...s', '.hhs.', '.hsc.', '..cc.', '.ss.s', 's....'],
    'stand': ['.hh.', '.hs.', 'sccs', 'zccs', '.cc.', '.zs.', '.zs.'],
    'float': ['..r.s.rr.ss.', 'rhhssccss..r', 'rhsssccssssr', '..r..s.rrr..'],
    'towel': ['....hh....', '..tthssccs', '.ttzsccsst', 'tttttttt..'],
    'bust': ['.hh.', '.hs.', 'zccs'],
}


def swimmer(T, x, foot, pose='wade', hair=('pe_fox', 1.0), skin=7.4, suit=('pe_berry', 5.2), flip=False, light=0.0, towel=('pe_bay', 7.2)):
    """A small bather, its last row on row foot: pose of SWIMMERS; hair, suit and towel as (ramp, step), skin a step of pe_skin."""
    T.sprite(SWIMMERS[pose], x, foot, dict(h=hair, s=('pe_skin', skin), z=('pe_skin', skin - 1.8), c=suit, t=towel, r=('pe_white', 5.0)), flip=flip, light=light)


# ---- for the other designs of the series (not in this picture)

def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


def water(T, top, p=0, far=6.0, near=3.0, lift=0.8, ramp='pe_sea', seed=2, on=None):
    """Open water from the row `top`: one ramp from `far` at the horizon to `near` at our feet, with long level swells, closer together far away, that roll one place nearer in a loop. ramp: pe_sea, pe_bay, pe_pond."""
    q = np.clip(YY - top, 0, None)
    deep = 5.2 * np.log(q / 3.0 + 1)
    wander = 1.5 * (vn(XX / 9.0, YY / 2.2, 1.0, seed) - 0.5) + 0.5 * (vn(XX / 3.0, YY, 1.0, seed + 1) - 0.5)
    roll = np.sin(2 * math.pi * (deep * 0.62 + wander * 0.55 - p / BEATS))
    s = np.interp(q, [0, 4, 14, max(15, N - top)], [far, far - 0.7, (far + near) / 2 - 0.2, near]) + lift * np.where(roll > 0.45, 1, np.where(roll < -0.5, -0.8, 0))
    T.put((YY >= top) if on is None else on, ramp, whole(s, 2))


def mirror(T, src, line_, p=0, deep=12, squash=1.6, ramp='pe_sea', low=1.6, span=5.0, gaps=0.45, seed=3):
    """What stands at the water, turned over in it. src: its own painting (Tones); line_: the waterline row; every colour goes on the water's own ramp by its brightness, rows sway in pairs, and plain water opens between
    level pieces toward us."""
    im = np.zeros((N, N, 3))
    src.lay(im)
    g = (im @ np.array([0.299, 0.587, 0.114])) / 255
    for d in range(1, deep):
        y, u, up = line_ + d, d / deep, line_ - 1 - int(d * squash)
        if not (0 <= y < N and up >= 0):
            continue
        sway = int(round(1.2 * math.sin((d // 2) * 2.1) + 0.8 * math.sin(2 * math.pi * 2 * p / BEATS - 1.2 * (d // 2))))
        for x in range(N):
            c = min(N - 1, max(0, x + sway))
            if src.step[up, c] >= 0 and float(vn(x / 4.0, d * 1.7, 1.0, seed)) >= gaps * (u + 0.8):
                T.dot(x, y, ramp, whole(T.step[y, x] + (low + span * g[up, c] - T.step[y, x]) * (1 - 0.8 * u ** 1.5), 2))


def field(T, top, crop=('pe_field', 5.6), soil=('pe_soil', 5.0), vanish=20.0, bend=14.0, rows=1.25, light=0.0, seed=5, on=None):
    """A field in rows that curve over the land, from the row `top` (a number, or an array of one row for each column) to our feet. vanish: the column the rows run to; bend: how many columns they swing before they get
    there; rows: how many to each unit of width, 1 to 1.6. Crop in clumps, lit on its right and dark at its foot, soil between; far away, where a row would be under 3 px, one quiet tone with a few level marks."""
    d = np.maximum(YY - top, 0) + 1.5
    u = (XX - vanish - bend * np.exp(-d / 11.0) * d / 6.0) / d * 3.0 * rows
    f, k = np.mod(u, 1.0), np.floor(u)
    wide = d / (3.0 * rows)
    clump = vn(k * 7.0 + f, 22 * np.log(d), 2.0, seed)
    s = np.select([f < 0.16, f < 0.62], [crop[1] - 2.2, crop[1] + 1.6 * (clump - 0.4)], crop[1] + 1.4 + 1.2 * (clump - 0.5))
    here = (YY >= top) if on is None else on & (YY >= top)
    T.put(here, crop[0], whole(s + light, 1))
    T.put(here & (f > 0.80) & (wide >= 3), soil[0], whole(soil[1] + light + 1.6 * (f > 0.9), 1))
    T.put(here & (wide < 3), crop[0], whole(crop[1] + 0.2 + light + 1.4 * (vn(XX / 5.0, YY, 1.2, seed + 1) > 0.6), 1))


def glow(x, y, reach=12.0, steps=3.5, flat=1.0, seed=8):
    """The steps a lamp at (x, y) adds at each pixel, for Tones.lay(lift=..., only=(...)): strongest near it, the edge broken by noise; flat=0.45 for a pool on the ground. Paint what stands in lamplight in pe_lamp, 0.6
    to 1.8, and let the glow lift it; a third as strong on a sky ramp."""
    d = np.hypot((XX - x) / reach, (YY - y) / (reach * flat)) + 0.22 * (vn(XX, YY, 3.0, seed) - 0.5)
    return whole(steps * np.exp(-(d * 1.35) ** 2), 2)


# paper lanterns by width: t wire loop, l lit heart, m paper, d its shaded rim
LANTERNS = {3: ['.t.', 'mlm', 'mld', '.d.'], 5: ['..t..', '.mmm.', 'mllmm', 'mllmd', 'dmmmd', '.ddd.']}


def lantern(T, x, y, wide=3, ramp='pe_lamp', light=0.0):
    """A round paper lantern, 3 or 5 px wide, hung from (x, y), lit from inside. ramp: pe_lamp for cream, pe_berry or pe_blossom for coloured paper. Hang them at uneven gaps on a `line` or a `curve`, never over a post (a cross)."""
    rows = LANTERNS[wide]
    T.sprite(rows, x - wide // 2, y + len(rows) - 1, dict(t=('pe_mussel', 2.0), l=('pe_lamp', 9.4), m=(ramp, 7.2 + light), d=(ramp, 5.4 + light)))


def maple(T, clumps, trunk, ramp='pe_maple', light=0.0, bark=('pe_wood', 4.4, 1.6), seed=2):
    """A broad maple: clumps of leaf (column, row, radius across, radius up) laid by hand, few, large and unlike, far ones first; each has a pale lobed crown toward the sun and a dark foot. trunk: (column, row, width)
    from the foot up, bark as (ramp, sunny step, shaded step); its top ends inside the leaves."""
    for x, y, w in trunk:
        for i in range(w):
            T.dot(x + i, y, bark[0], (bark[1] if i == w - 1 else bark[2]) + light)
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        r = np.hypot(u, v) + 0.34 * (vn(XX, YY, 1.7, seed + k) - 0.5)
        own = 0.6 * u - 0.85 * v + 0.5 * (vn(XX, YY, 2.2, seed + 20 + k) - 0.5)
        T.put(r < 1, ramp, whole(4.0 + light + np.select([own > 0.5, own > 0.0, own > -0.5], [3.0, 1.4, -0.4], -2.0), 1))


def spruce(T, x, foot, tall, wide=None, seed=0, light=0.0, sun=1, bare=0.14, ramp='pe_field'):
    """A narrow spruce: drooping boughs on alternate sides at unlike heights round a hidden stem, lit toward the sun (-1 left, 1 right), a short bare trunk. light=-3 or so at dusk."""
    wide = wide or max(2, tall * 0.44)
    crown = int(round(tall * (1 - bare)))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'pe_wood', max(0.6, 2.4 + light))
            continue
        u = (j + 1) / crown
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                T.dot(x + side * q, y, ramp, whole(3.4 + (1.6 if side == sun else -1.0) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + light, 1))


def house(T, x, foot, front=11, side=12, wall=8, rise=None, paint=('pe_white', 8.4), roof=('pe_mussel', 5.0), door=('pe_berry', 4.4), lit=False, light=0.0):
    """A plain gable house: its gable end, `front` px wide (odd), from column x, faces us in the sun; its long side runs `side` px to the left in shade under a plain roof. wall: the eaves' height; rise: the gable's height
    over them. Trim is the wall's own paint, never green, and windows are whole panes without bars. lit: lamplight in them."""
    rise = rise or front // 2 + 1
    eave, apex, mid = foot - wall + 1, foot - wall + 1 - rise, x + (front - 1) / 2
    half = (YY - apex) * (front / 2 + 0.5) / rise
    T.put((XX >= x - side) & (XX < x) & (YY >= eave) & (YY <= foot), paint[0], whole(paint[1] - 3.2 + light - 1.0 * (YY == eave), 1))
    T.put((XX >= x) & (XX < x + front) & (YY <= foot) & ((YY >= eave) | ((YY >= apex) & (np.abs(XX - mid) < half))), paint[0], paint[1] + light)
    T.put((YY >= apex) & (YY < eave) & (XX <= mid - half + 0.5) & (XX >= mid - half - side), roof[0], whole(roof[1] + light + 0.8 * (YY == apex) - 0.9 * ((YY - apex) % 3 == 2), 1))
    T.put((YY >= apex) & (YY < eave + 1) & (np.abs(np.abs(XX - mid) - half) < 0.75), roof[0], roof[1] - 2.6 + light)
    pane = ('pe_lamp', 7.6) if lit else ('pe_mussel', 3.6)
    def window(a, b, w, h):
        for i in range(w):
            for j in range(h):
                T.dot(a + i, b + j, pane[0], pane[1] + (0.9 if i == w - 1 else 0))
    for i in range(2):
        for j in range(min(5, wall - 2)):
            T.dot(x + front - 4 + i, foot - j, door[0], door[1] + light + (i == 1))
    window(x + 2, eave + 1, 2, 3)
    if rise >= 5:
        window(int(mid), eave - 3, 1 + front % 2, 2)
    for a in range(x - side + 2, x - 2, 5):
        window(a, eave + 2, 2, 3)


def milky_way(T, pts, wide=7.0, ramp='pe_night', seed=12):
    """The Milky Way on a pe_night sky: along the hand-laid (column, row) points, clouds of light with a dark lane off the middle, at most 4.5 steps up; then single stars, denser near it."""
    xs, _ = zip(*pts)
    d = (YY - curve(pts, np.clip(XX, xs[0], xs[-1]))) / wide
    band = np.exp(-(d * 1.2) ** 2) * (0.55 + 0.9 * vn(XX + YY * 0.4, YY, 6.0, seed)) - 0.55 * np.exp(-((d - 0.15) / 0.22) ** 2) * (vn(XX, YY, 5.0, seed + 1) > 0.42)
    here = T.name == T.index(ramp)
    T.step = np.where(here, np.clip(T.step + whole(4.5 * np.clip(band, 0, 1), 2), 0, 8), T.step)
    for i in range(70):
        x, y = int(64 * _hash(float(i), 3.0, seed)), int(64 * _hash(float(i), 4.0, seed))
        if here[y, x] and (abs(d[y, x]) < 1.3 or i % 3 == 0):
            T.dot(x, y, ramp, 8.0 + 1.6 * (i % 4 == 0))


# small boats for the middle distance: W white, w white in shade, b band, B bottom, d dark glass, r paint, R its shade, g gunwale
SMALL_BOATS = {
    'lobster': ['......WWWW.....', '......wdwd.....', '......wdwww..WW', 'WWWWWWwwwwwWWb.', 'bbbbbbbbbbbbw..', 'wwwwwwwwwwww...', 'BBBBBBBBBBB....'],
    'dory': ['.........g', 'gg.....ggr', 'rgggggggr.', '.rrrrrrr..', '..RRRRR...'],
    'kayak': ['.....ggg......', 'rrrrrrrrrrrrrr', '..RRRRRRRRRR..'],
}


def small_boat(T, x, wl, kind='dory', band='pe_blue', paint='pe_butter', flip=False, light=0.0):
    """A small boat, its bow to the right, its lowest row just above the waterline wl: a moored `lobster` boat of 15 px, a `dory` of 10, a `kayak` of 14 (seat a `paddle` person in it). band, paint: the ramps of its stripe and
    hull. Lay one broken dark row of water under it."""
    T.sprite(SMALL_BOATS[kind], x, wl - 1, dict(W=('pe_white', 8.4), w=('pe_white', 5.4), b=(band, 4.4), B=('pe_berry', 2.4), d=('pe_mussel', 2.0), r=(paint, 5.6), R=(paint, 3.2), g=('pe_wood', 4.6)), flip=flip, light=light)


# gulls: W white, w white in shade, g grey back, d grey in shade, K black tip, y bill, l leg
GULL = {
    'rest': ['.WW.....', 'yWW.....', '.WWgg...', '..WgggdK', '..wwwww.', '...l.l..'],
    'glide': ['Kd...........', '.dgg.........', '..dggg...ggg.', '....ggWggggdK', '..yWWWWWw...K', '....wwww.....'],
    'up': ['..K......KK..', '..dg....dgK..', '...gg..ggg...', '...ggWggg....', '.yWWWWWww....', '...wwww......'],
    'down': ['.............', '.............', '....gg.ggg...', '..dgggWgggg..', '.KdyWWWWWwgK.', '.K..wwww..KK.'],
    'far': ['g...g', '.gWg.'],
}


def gull(T, x, y, pose='glide', flip=False, light=0.0):
    """A gull: `rest`, 8 px, its feet on row y; `glide`, `up` and `down`, 13 px, in flight, facing left unless flipped; `far`, 5 px."""
    T.sprite(GULL[pose], x, y, dict(W=('pe_white', 9.4), w=('pe_white', 6.4), g=('pe_mussel', 7.6), d=('pe_mussel', 6.4), K=('pe_mussel', 1.0), y=('pe_butter', 5.0), l=('pe_brick', 6.0)), flip=flip, light=light)


# plain people by height: h hair, s skin, z skin in shade, e eye, c top, d its shade, t near leg, q far leg, u shoe, v life jacket
PEOPLE = {
    6: {'stand': ['.hh.', '.hs.', 'zcds', '.cd.', '.tq.', '.tq.'], 'walk': ['.hh.', '.hs.', '.cds', 'zcd.', '.tq.', 't..q'], 'sit': ['hh..', 'hs..', 'cds.', 'cttt', '...t'], 'paddle': ['.hh.', '.hs.', 'zvvs', '.vv.']},
    9: {'stand': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.'], 'walk': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', '..ccd.', '.ttqq.', '.t..q.', 'uu..uu'],
        'sit': ['.hhhh..', '.hses..', '.hsss..', '.cccd..', '.cccss.', '.ccttt.', '.ttttt.', '....uu.'], 'back': ['.hhhh.', '.hhhh.', '..zs..', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.']},
    13: {'stand': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', 'zcccccds', 'zcccccds', 's.cccd.s', '..ttqq..', '..tt.q..', '..uu.uu.'],
         'walk': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', 'zcccccds', 'zccccds.', '..cccd..', '..ttqq..', '.tt..qq.', '.uu...uu'],
         'hold': ['..hhhh..', '.hhhhhh.', '.hssssh.', '.sesses.', '.ssssss.', '..ssss..', '.cccccd.', '.ccccccs', '.cccczss', '..cccd..', '..ttqq..', '..tt.q..', '..uu.uu.'],
         'sit': ['..hhhh...', '.hhhhhh..', '.hssssh..', '.sesses..', '.ssssss..', '..ssss...', '.cccccd..', '.cccccss.', '.ccctttt.', '.tttttqq.', '......uu.']},
}
PEOPLE_INK = [dict(h=('pe_fox', 1.0), s=('pe_skin', 7.0), z=('pe_skin', 5.6), c=('pe_butter', 6.6), d=('pe_butter', 4.6), t=('pe_blue', 2.6), q=('pe_blue', 1.8), u=('pe_white', 7.0)),
              dict(h=('pe_fox', 4.6), s=('pe_skin', 8.2), z=('pe_skin', 6.8), c=('pe_bay', 6.2), d=('pe_bay', 5.2), t=('pe_brick', 3.0), q=('pe_brick', 2.0), u=('pe_wood', 7.0)),
              dict(h=('pe_mussel', 0.6), s=('pe_skin', 4.6), z=('pe_skin', 3.4), c=('pe_blossom', 7.6), d=('pe_blossom', 5.0), t=('pe_mussel', 4.2), q=('pe_mussel', 3.0), u=('pe_berry', 5.0)),
              dict(h=('pe_wood', 6.6), s=('pe_skin', 7.6), z=('pe_skin', 6.2), c=('pe_berry', 5.0), d=('pe_berry', 3.4), t=('pe_wood', 4.0), q=('pe_wood', 3.0), u=('pe_mussel', 2.0))]


def person(T, x, y, tall=9, pose='stand', look=0, flip=False, light=0.0, **wear):
    """A small plain modern person, the feet on row y: tall 6, 9 or 13 px, a pose of PEOPLE for that height (stand, walk, sit; back at 9, hold at 13, paddle in a life jacket at 6), a look of PEOPLE_INK; wear: other
    colours, each letter=(ramp, step). At 13 px the face has two soft eyes, at 9 px one, at 6 px none. light=-2 or so at dusk."""
    skin = PEOPLE_INK[look % len(PEOPLE_INK)]['s']
    T.sprite(PEOPLE[tall][pose], x, y, dict(PEOPLE_INK[look % len(PEOPLE_INK)], e=('pe_fox', 0.8 if skin[1] > 5 else 0.0), v=('pe_butter', 4.6), **wear), flip=flip, light=light)


# ---- the picture

PLAN = {
    True: dict(H=18, k=1.0, kx=1.0, sky=[(0, 0.0), (6, 0.75), (12, 2.5), (17, 5.5)], cloud=[(46, 15, 5), (56, 13, 7), (63, 15, 5), (38, 16, 3), (51, 15, 4)], stack=(55, 49), tall=1.2),
    False: dict(H=28, k=0.78, kx=0.88, sky=[(0, 0.5), (4, 0.9), (14, 1.5), (23, 2.75), (27, 6.0)], cloud=[(62, 24, 5), (50, 27, 3), (56, 26, 4), (44, 28, 2)], stack=(55, 57), tall=1.1),
}
EYE = 9.5


def ground(P, x, s, h=0.0):
    """Where a point lies on the panel: x a column of the art version, s the pixels to a metre there, h metres above the beach."""
    return x * P['kx'], P['H'] + (EYE - h) * s * P['k']


def wall(P, faces):
    return [(g[0] * P['kx'], ground(P, 0, g[1], g[3])[1], ground(P, 0, g[1], 0)[1], g[2]) for g in faces]


# hand-laid faces: (column, pixels to a metre, step, height in metres)
HEADLAND = [(12, 3.1, 2.4, 8.0), (18, 2.95, 3.6, 8.1), (22, 2.8, 5.2, 7.5), (27, 2.7, 6.4, 7.9), (34, 2.6, 5.6, 8.1), (36, 2.55, 7.0, 7.6), (41, 2.45, 7.0, 7.3)]
BUTTRESS = [(-2, 5.0, 4.6, 8.1), (6, 4.85, 5.6, 7.9), (10, 4.7, 7.0, 8.2), (16, 4.45, 7.0, 7.9)]
# the stack: its outlines in (column, row) from the middle of its foot, at 3.6 px to a metre
STACK_LEFT = [(-4, -20), (-4, -16), (-7, -15), (-7, -10), (-10, -9), (-10, -6), (-9, -3), (-10, 0)]
STACK_RIGHT = [(7, -20), (7, -17), (6, -13), (6, -9), (5, -5), (6, -2), (7, 0)]
STEPS = [(-10, -8, -9), (-7, -5, -15), (-4, -1, -20), (0, 7, -18)]         # its level steps: first and last column, row of the rock's top


DAISIES = [(2, 4.7, 9.6), (6, 4.6, 9.3), (11, 4.5, 8.7), (4, 4.75, 8.6), (9, 4.65, 8.4)]


def child_at(p):
    """The running child at pose p: column and pixels to a metre (art version), pose of SWIMMERS, which way it faces."""
    a, b = (27.0, 4.65), (38.0, 4.6)
    if p < 6 or p >= 27:
        return a + ('stand', False)
    if p < 13:
        t = (p - 5) / 8.0
        return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 'run1' if p % 2 else 'run2', False
    if p < 16:
        return b[0] + (p - 13), b[1], 'jump', False
    if p < 19:
        return b[0] + 2, b[1], 'wade', False
    t = 1 - (p - 18) / 9.0
    return a[0] + (b[0] + 2 - a[0]) * t, a[1] + (b[1] - a[1]) * t, 'walk1' if p % 2 else 'walk2', True


def shade(p, first=4, last=26):
    """The steps a small cloud's shadow takes from the cliff and its grass as it slides along them, softly, between the poses `first` and `last`; nothing before and after."""
    u = (p - first) / (last - first)
    if not 0 < u < 1:
        return 0 * XX
    x = -22 + 92 * u
    return -1.7 * np.exp(-((XX + 0.35 * YY - 10 - x) / 13.0) ** 2) * (XX < 46)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    H, k = P['H'], P['kx']
    sky(T, P['sky'])
    cloud(T, P['cloud'], H - 1)
    def g(x, s, h=0.0): return ground(P, x, s, h)
    def spot(x, s): return tuple(int(math.floor(q + 0.5)) for q in ground(P, x, s))
    line = [g(*q) for q in ((47, 5.8), (44, 4.9), (39, 4.2), (34, 3.6), (31, 3.2), (32, 2.95), (35, 2.8), (38, 2.7), (40, 2.62))]
    S = Shore(line, [g(38, 2.2), g(-9, 2.2), (-9, 90), (line[0][0], 90)], H)
    T.put(S.dry, 'pe_sand', 7)
    beach(T, S)
    wash(T, S, p, calm=np.clip((XX - 34 * k) / (8 * k), 0, 1) * (YY < g(0, 3.9)[1]))
    far = wall(P, HEADLAND)
    cliff(T, far, beds=FAR_BEDS, right=(False, True), cuts=((int(30 * k), 0.20, 0.38), (int(38 * k), 0.52, 0.71), (int(24 * k), 0.71, 0.86)), seed=2)
    for a, b, w in ((39, 2.62, 5), (44, 2.72, 4), (37, 2.85, 4), (48, 2.62, 3)):          # the point's broken ledges run out to sea
        boulder(T, int(a * k), int(g(0, b)[1]), w, light=-0.6)
    turf(T, [(a, b) for a, b, _, _ in far], [g(0, 2.6, 10.5), g(22, 2.6, 9.8), g(30, 2.5, 9.0), g(42, 2.4, 8.2)], seed=5, hang=1.6)
    for i in range(14):                                                                   # the sandy path to the edge
        u = i / 13
        x, y = g(19 + 9 * u + 1.2 * math.sin(5 * u), 2.65, 9.9 - 2.0 * u)
        for q in range(1 + (u > 0.45)):
            if T.names[T.name[min(N - 1, int(y)), int(x) + q]] in ('pe_grass', 'pe_field'):
                T.dot(int(x) + q, int(y), 'pe_clay', 7.6)
    near = wall(P, BUTTRESS)
    cliff(T, near, right=(False, True), cuts=((4, 0.17, 0.26), (8, 0.41, 0.61), (int(13 * k), 0.65, 0.80), (int(14 * k), 0.17, 0.37)), seed=3)
    turf(T, [(a, b) for a, b, _, _ in near], [g(-2, 4.5, 11.5), g(8, 4.5, 10.6), g(14, 4.4, 9.2), g(16, 4.45, 8.3)], hang=3.2)
    for x, b, h in DAISIES:
        x, y = (int(q) for q in g(x, b, h))
        for a, c, s in ((0, 0, 9.0), (1, 0, 7.6), (0, 1, 6.6)):
            T.dot(x + a, y + c, 'pe_white', s)
        T.dot(x + 1, y + 1, 'pe_butter', 6.0)
    for x, b, w in ((15, 4.65, 7), (19, 3.45, 5), (24, 3.3, 3)):
        boulder(T, int(x * k), int(g(0, b)[1]), w)
    sx, sy = P['stack']
    z = P['tall']
    was = T.step.copy(), T.name.copy()
    stack(T, [(sx + a, sy + b * z) for a, b in STACK_LEFT], [(sx + a, sy + b * z) for a, b in STACK_RIGHT], sy, tone=(3.2, 6.2))
    rock = T.index('pe_cliff')
    level = [sy + int(round(b * z)) for _, _, b in STEPS]
    for (a, b, _), y in zip(STEPS, level):                                                # cut the steps the birds stand on
        for x in range(sx + a - (a == -10), min(N, sx + b + 1 + (b == 7))):
            T.step[:y, x], T.name[:y, x] = was[0][:y, x], was[1][:y, x]
            if a <= x - sx <= b and T.name[y, x] != rock:
                T.dot(x, y, 'pe_cliff', 4.0 if a < -4 else 6.6)
    for x, y, g_, s_ in ((-4, level[2], 'pe_grass', 6.4), (-3, level[2], 'pe_grass', 4.4), (0, level[3], 'pe_grass', 6.0), (4, level[3], 'pe_grass', 6.4), (5, level[3], 'pe_grass', 7.4), (-5, level[1], 'pe_grass', 4.4)):
        T.dot(sx + x, y, g_, s_)
    cormorant(T, sx - 5, level[2] - 1, 'half' if p in (12, 13, 26, 27) else 'fold' if 14 <= p <= 25 else 'dry')
    cormorant(T, sx + 1, level[3] - 1, 'look' if 4 <= p <= 9 else 'upright', flip=True)
    cormorant(T, sx + 5, level[3] - 1, 'tall', flip=True)
    cormorant(T, sx - 9, level[1] - 1, 'back' if 17 <= p <= 22 else 'tall', flip=True)
    cormorant(T, sx - 12, level[0] - 1, 'rest', flip=True)
    heave = math.sin(2 * math.pi * (2 * p / BEATS))
    x, y = spot(35, 3.65)                                                                 # two wade hand in hand
    swimmer(T, x, y, 'wade', suit=('pe_bay', 6.4), skin=6.4)
    swimmer(T, x + 4, y, 'child', hair=('pe_fox', 4.0), suit=('pe_butter', 6.0), skin=8.2)
    x, y = spot(45.5, 4.5)
    swimmer(T, x, y + (heave > 0), 'float', suit=('pe_butter', 6.6))
    x, y = spot(45, 3.7)
    swimmer(T, x, y + (heave < -0.3), 'bust', suit=('pe_berry', 6.0), hair=('pe_mussel', 1.0), skin=5.4)
    x, y = spot(19, 3.8)
    swimmer(T, x, y, 'towel', suit=('pe_berry', 5.0), hair=('pe_fox', 1.4), skin=5.6)
    x, b, pose, back = child_at(p)
    x, y = spot(x, b)
    swimmer(T, x, y - (pose == 'jump'), pose, suit=('pe_berry', 5.4), skin=4.4, flip=back)
    uncross(T)
    lit = shade(p) * (1 if art else np.clip((YY - 27) / 4, 0, 1))                          # on the face nothing above row 28 changes
    T.step = np.where(np.isin(T.name, [T.index(n) for n in ('pe_cliff', 'pe_grass', 'pe_field')]) & (T.step > 0), np.maximum(T.step + lit, 0.8), T.step)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'shore')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('pe_')}
    skies = {'late day': [(y, pk.shade('pe_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
