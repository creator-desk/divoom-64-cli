"""sleeping-dunes-overlook: a great dune drops straight into turquoise Lake Michigan, the opener of the Michigan series on a 64x64 LED panel.

The picture. Late in the day, from the rim of the Sleeping Bear Dunes. One huge clean face of honey sand falls from a grassy rim with a wind-bent tree down to a thin strip of beach; a spur throws violet shade into the hollow behind it and
the sand runs out of the shade in tongues. The lake goes from pale turquoise at the waterline through blue-green to strong blue. Beyond lie a dark wooded bluff with a bare sand nose and low islands on the horizon. Six climbers, 4 and 5 px
tall, stand, crawl and rest on the slope between ragged lines of footprints. A white sail leans far out. Near us, in shade, dune grass and beach peas.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). One climber leaps down the face in long strides, with small puffs of sand, throws up both arms by the water and walks off along the beach. Another crawls the last
steps to the rim, looks out and slides back down sitting. Two more climb two steps up and slip two back. A small cloud's shadow crosses the slope, the shallows glitter softly, the sail slips a little and back. The first climber comes over
the rim again just before the loop closes.

The face. The horizon lies fourteen rows lower and the dune climbs the right column. Nothing at x 10-54 above row 28 changes; the cloud's shadow comes in softly below that.

For the rest of the series.

Text. Pale skies: TEXT, a clock in deep lake blue and a date in dark cherry, dark on pale; every pixel behind it has relative luminance TEXT_MIN_LUMA or more. Dusk and night: TEXT_LIGHT, a clock in pale turquoise and a date in honey,
light on dark; TEXT_LIGHT_MAX_LUMA or less. SAFE and SAFE_LIGHT give each ramp's limit, and both are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). The light comes from the left, over the lake (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); over; poly (a mask); uncross (breaks small plus shapes); inks (a sprite's legend);
- sky, cloud, far_land (islands and a wooded bluff);
- lake (turquoise to deep blue by distance from a hand-laid shore), glitter, sail;
- slope (a steep face of sand), prints, puff, tuft, wind_tree, climber, shade;
- streaks (a mineral-streaked cliff), fall (a broad fall with foam), gleams (lamp light on water), fruit (cherries);
- water, mirror, maple, spruce, house, glow, milky_way, small_boat, gull, person (6, 9 and 13 px), line;
- along, curve, vn, ease, whole, colours, beat."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sleeping-dunes-overlook'
FRAMES, SPEED = 48, 200
META = {"title": "The Great Dunes", "category": "nature",
        "description": "A huge golden dune at Sleeping Bear drops straight into turquoise Lake Michigan: one climber leaps down to the water, others crawl back up, and a sail leans far out. "
                       "#michigan #dunes #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in dark cherry
TEXT = ('#06304C', '#66062C')
# the series' light pair, for dusk and night: a clock in pale turquoise and a date in honey
TEXT_LIGHT = ('#DCFCFF', '#FFD690')
TEXT_MIN_LUMA, TEXT_LIGHT_MAX_LUMA = 0.324, 0.116
SAFE = {'mi_day': 0.8, 'mi_sunset': 3.0, 'mi_dusk': 8.4, 'mi_night': 8.4, 'mi_dawn': 1.0, 'mi_cloud': 0.1, 'mi_lake': 5.4, 'mi_river': 7.6, 'mi_amber': 6.1, 'mi_froth': 1.9, 'mi_sand': 3.2,
        'mi_marram': 4.7, 'mi_cliff': 4.1, 'mi_rust': 5.8, 'mi_copper': 4.8, 'mi_ink': 7.6, 'mi_shoal': 4.0, 'mi_forest': 6.2, 'mi_spruce': 7.4, 'mi_leaf': 4.6, 'mi_cherry': 7.2,
        'mi_white': 1.8, 'mi_red': 7.0, 'mi_wood': 5.4, 'mi_steel': 5.6, 'mi_stone': 6.3, 'mi_lamp': 5.3, 'mi_pink': 6.5, 'mi_aqua': 4.4, 'mi_chrome': 4.2, 'mi_butter': 3.3, 'mi_teal': 4.4,
        'mi_coral': 5.3, 'mi_fur': 7.0, 'mi_crane': 5.1, 'mi_pebble': 5.4, 'mi_bloom': 4.4, 'mi_skin': 5.8, 'mi_denim': 5.8}
SAFE_LIGHT = {'mi_day': None, 'mi_sunset': None, 'mi_dusk': 4.9, 'mi_night': 6.6, 'mi_dawn': None, 'mi_cloud': None, 'mi_lake': 2.3, 'mi_river': 5.9, 'mi_amber': 3.5, 'mi_froth': None,
              'mi_sand': 0.3, 'mi_marram': 2.1, 'mi_cliff': 1.6, 'mi_rust': 2.9, 'mi_copper': 2.1, 'mi_ink': 5.5, 'mi_shoal': 1.1, 'mi_forest': 3.2, 'mi_spruce': 4.5, 'mi_leaf': 1.6,
              'mi_cherry': 3.6, 'mi_white': None, 'mi_red': 3.6, 'mi_wood': 2.6, 'mi_steel': 3.1, 'mi_stone': 3.6, 'mi_lamp': 3.2, 'mi_pink': 3.4, 'mi_aqua': 2.6, 'mi_chrome': 2.3,
              'mi_butter': 1.0, 'mi_teal': 1.9, 'mi_coral': 2.5, 'mi_fur': 4.3, 'mi_crane': 2.6, 'mi_pebble': 2.8, 'mi_bloom': 1.5, 'mi_skin': 3.3, 'mi_denim': 3.1}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear day sky, late afternoon: azure (0-2), soft azure (3-4), pale blue (5-6), pearl (7-8), honey cream (9-10)
    'mi_day': pk.make_ramp(['#3A94E2', '#64B2EE', '#94CEF4', '#C4E4F6', '#F2ECE2', '#FFF0C8']),
    # long northern sunset: blue violet (0-1), lilac (2-3), rose (4-5), coral (6), apricot (7-8), honey gold (9-10)
    'mi_sunset': pk.make_ramp(['#5266CC', '#9484DA', '#E08EC4', '#FF9A94', '#FFC07C', '#FFE9A6']),
    # blue dusk behind neon: night blue (0-1), dusk blue (2-4), violet (5-6), orchid (7-8), rose peach (9-10)
    'mi_dusk': pk.make_ramp(['#0E1650', '#1E2E86', '#3C46B4', '#7A5CC8', '#C878C4', '#FFA8A6']),
    # starry night sky: ink (0-1), night blue (2-4), violet blue (5-6), lilac (7-8), star cream (9-10)
    'mi_night': pk.make_ramp(['#040A26', '#0A1646', '#172C72', '#36489A', '#7C82C8', '#F8F0E0']),
    # dawn sky with mist: lavender blue (0-1), lilac (2-3), mauve rose (4-5), rose (6), peach (7-8), pale gold (9-10)
    'mi_dawn': pk.make_ramp(['#7488D8', '#AAA4E4', '#DEB8DE', '#FCBFC0', '#FFD6A6', '#FFF2C6']),
    # cloud and mist: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'mi_cloud': pk.make_ramp(['#7C9AD8', '#A8BCE8', '#D2D4EE', '#F2E4E2', '#FFF2DC', '#FFFDF2']),
    # Great Lakes water by day: deep blue (0-2), strong blue (3), blue-green (4-5), turquoise (6-7), pale turquoise over sand (8), shine (9-10)
    'mi_lake': pk.make_ramp(['#0C3478', '#1558A6', '#1488BE', '#22B8C4', '#86E0D0', '#F6FCE8']),
    # dark night water and the lights in it: ink (0-2), night blue (3-4), blue (5-6), violet rose (7), amber (8-9), cream (10)
    'mi_river': pk.make_ramp(['#050C2C', '#0C1C50', '#1A3A80', '#6E52A0', '#F2946A', '#FFEBB4']),
    # amber river water: plum brown (0-1), deep russet (2-3), amber red (4-5), amber (6-7), honey shine (8-10)
    'mi_amber': pk.make_ramp(['#30122E', '#6E2430', '#AE4A28', '#E28232', '#FFC060', '#FFEEB8']),
    # cream foam on it: russet shade (0-2), rose tan (3-4), peach (5-6), cream (7-8), white (9-10)
    'mi_froth': pk.make_ramp(['#A65A44', '#D88C64', '#F4B88C', '#FFDCB2', '#FFF0D4', '#FFFDF4']),
    # honey dune sand: violet shade (0-1), mauve (2-3), rose honey (4), honey (5-6), pale honey (7-8), sunlit cream (9-10)
    'mi_sand': pk.make_ramp(['#5C5098', '#9474A6', '#E0A46E', '#F6C070', '#FFDC94', '#FFF4CE']),
    # dune grass: blue shade (0-1), sea green (2-3), silver green (4-5), straw green (6-7), pale straw (8-10)
    'mi_marram': pk.make_ramp(['#0E3C56', '#1C6660', '#4E9A66', '#A0C86C', '#E2E48C', '#FCF8C6']),
    # pale sandstone cliff: violet (0-1), mauve (2-3), rose buff (4-5), buff (6-7), cream (8-10)
    'mi_cliff': pk.make_ramp(['#46346E', '#82588A', '#C88C78', '#F0BA88', '#FFDCAE', '#FFF4DA']),
    # its iron streaks, orange to rust; rusty feathers too: wine (0-1), rust (2-4), orange (5-7), apricot (8-10)
    'mi_rust': pk.make_ramp(['#461436', '#8A2A34', '#CC4C2A', '#F47E34', '#FFB26A', '#FFE2B4']),
    # its copper streaks: deep teal (0-2), copper green (3-5), pale green (6-8), mint (9-10)
    'mi_copper': pk.make_ramp(['#0C3A54', '#14666E', '#2A9C82', '#6CC89A', '#B2E6B8', '#ECFCDC']),
    # its manganese streaks, roofs, glass, dark hair, crows and tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'mi_ink': pk.make_ramp(['#080A24', '#161A46', '#2C366E', '#566AA4', '#98A8D6', '#E2E8F6']),
    # clear green shallows under the cliffs and over sandbars: blue-green (0-2), emerald (3-5), glass green (6-7), pale (8-10)
    'mi_shoal': pk.make_ramp(['#084C74', '#0C7C8C', '#1CAE96', '#62D6A6', '#B4F0C2', '#F4FEE2']),
    # deep broadleaf forest: blue shade (0-1), forest green (2-4), leaf (5-7), sunlit (8-10)
    'mi_forest': pk.make_ramp(['#0A2A4A', '#0E5050', '#1E7C4C', '#52AA4C', '#A0D25C', '#EAF49C']),
    # spruce: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'mi_spruce': pk.make_ramp(['#081C3C', '#0C3A50', '#146058', '#34886A', '#7AB88C', '#CCE8BE']),
    # cherry leaf, lily pads and lawns: teal shade (0-1), green (2-4), fresh leaf (5-7), lime light (8-10)
    'mi_leaf': pk.make_ramp(['#0C4452', '#127452', '#30A44E', '#78CE54', '#C2EA72', '#F6FCBE']),
    # cherry red, geraniums and cloth: wine (0-1), dark cherry (2-3), cherry (4-5), bright red (6), rose (7-8), pale (9-10)
    'mi_cherry': pk.make_ramp(['#440634', '#860C40', '#C8143E', '#F43C4C', '#FF8C8E', '#FFDCD4']),
    # white paint, sails, foam and cranes' light: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'mi_white': pk.make_ramp(['#4474BE', '#78A2DC', '#B0CEEE', '#DCEAF6', '#FFF8E8', '#FFFFFA']),
    # red paint of a lighthouse or a barn: plum (0-1), deep red (2-3), red (4-5), coral red (6-7), sunlit (8-10)
    'mi_red': pk.make_ramp(['#3A1044', '#7C1C48', '#BE2C3A', '#EA5440', '#FF9A72', '#FFDCBA']),
    # weathered wood, docks and planks: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver rose (6-7), sunlit (8-10)
    'mi_wood': pk.make_ramp(['#2A2256', '#564A80', '#9270A0', '#CC9EA4', '#ECCCAE', '#FFF0D2']),
    # steel and glass of towers and bridges: night blue (0-2), steel blue (3-5), pale steel (6-7), sky in it (8-10)
    'mi_steel': pk.make_ramp(['#101C50', '#26427E', '#4674B0', '#7EAAD6', '#BCDAEE', '#F4F6EC']),
    # stone and brick of towers: violet (0-1), plum (2-3), dusty rose (4-5), rosy stone (6-7), warm stone (8-10)
    'mi_stone': pk.make_ramp(['#24184E', '#54306A', '#965070', '#CC8076', '#F0B898', '#FFE6C8']),
    # warm lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'mi_lamp': pk.make_ramp(['#1E1C5C', '#622A6C', '#C2504E', '#FF963A', '#FFD06A', '#FFF8D4']),
    # neon pink: plum dark (0-2), magenta (3-5), neon pink (6-7), pink light (8-9), white heart (10)
    'mi_pink': pk.make_ramp(['#2A0E50', '#6A1678', '#C41E90', '#FF4CAE', '#FF9ED2', '#FFF0F6']),
    # neon aqua: night blue (0-2), deep teal (3-4), aqua (5-7), aqua light (8-9), white heart (10)
    'mi_aqua': pk.make_ramp(['#0A1A54', '#0A4A84', '#069CB4', '#24E0DA', '#94FAEC', '#F2FFFA']),
    # chrome: ink blue (0-1), blue (2-3), sky blue (4-5), silver lilac (6-7), white (8-10)
    'mi_chrome': pk.make_ramp(['#141A4C', '#32509A', '#6C9ADA', '#B6C6F0', '#F0F0FC', '#FFFFFF']),
    # car paint and cloth, butter: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mi_butter': pk.make_ramp(['#6A2A4C', '#BC6044', '#F29E3A', '#FFCC4C', '#FFE890', '#FFFBD8']),
    # car paint and cloth, aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mi_teal': pk.make_ramp(['#12305E', '#14688A', '#26A0AA', '#5ED0C6', '#AEEEDC', '#F2FEF2']),
    # car paint and cloth, coral: wine (0-1), rose red (2-3), coral (4-6), salmon (7-8), shine (9-10)
    'mi_coral': pk.make_ramp(['#4C1448', '#98284E', '#E0524C', '#FF8668', '#FFBA9A', '#FFECDA']),
    # brown fur, horses, moose, bark and hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mi_fur': pk.make_ramp(['#22102E', '#542430', '#8C4230', '#C26C3E', '#EEA870', '#FFE6C4']),
    # crane grey: ink violet (0-1), slate (2-3), blue grey (4-5), dove blue (6-7), pale (8-10)
    'mi_crane': pk.make_ramp(['#1E1E50', '#424A82', '#6E80B4', '#A0B2D8', '#D2DCEE', '#FAFAF4']),
    # wet pebbles and fossil stones: ink blue (0-1), slate violet (2-3), lilac stone (4-5), warm shell (6-7), wet shine (8-10)
    'mi_pebble': pk.make_ramp(['#18204C', '#404684', '#7C74B2', '#C0A0BE', '#ECD0C4', '#FFF8E6']),
    # flowers in lilac and pink, water lilies and cloth: violet (0-2), orchid (3-5), pink lilac (6-7), white (8-10)
    'mi_bloom': pk.make_ramp(['#4A2E88', '#8A4CB8', '#CC72CE', '#F2A4DC', '#FFD8EC', '#FFFCF8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mi_skin': pk.make_ramp(['#36162E', '#6A3234', '#A45A3C', '#DA9062', '#FAC09A', '#FFE8D4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mi_denim': pk.make_ramp(['#121E58', '#224488', '#3A72BA', '#6CA4DE', '#AAD2F2', '#F0F8F6']),
})
FINE = ('mi_day', 'mi_sunset', 'mi_dusk', 'mi_night', 'mi_dawn')          # ramps laid in quarter steps; the others in half steps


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


SUN = (-0.80, -0.60)                  # toward the sun on the panel (right, down): late in the day on the left, over the lake, off the panel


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

def sky(T, stops, glow=None, ramp='mi_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='mi_cloud', sun=-1, seed=3):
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




def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- the dune and the lake

def lake(T, top, line, p=0, on=None, far=(1.8, 1.0), reach=27.0, ramp='mi_lake', seed=4):
    """A Great Lake seen from high above its shore. top: the horizon's row; line: the waterline as (column, row) points; on: where the water lies. Pale turquoise over the sand at the waterline, then turquoise, blue-green
    and strong blue in wandering bands that follow the shore, the same depth in fewer rows far away; reach: how many rows the shallows take near us. far: the steps at the horizon and just below it."""
    pts = along(line)
    size = np.clip((YY - top) / 34.0, 0.10, 1.4)
    d = np.min(np.stack([np.hypot((XX - x) * 0.80, YY - y) for x, y in pts[::4]]), 0) / size
    d = d + 5.0 * (vn(XX / 3.4, YY * 1.1, 2.6, seed) - 0.5) * np.clip(d / 9, 0, 1)
    s = np.interp(d / reach, [0, 0.05, 0.16, 0.34, 0.56, 0.80, 1.1, 1.6], [8.4, 7.6, 6.6, 5.8, 4.8, 3.6, 2.6, far[1]])
    s = np.where(YY <= top + 1, far[0] + 0.6, s)
    s = s + 0.5 * (vn(XX / 9.0, YY * 1.0, 1.0, seed + 3) > 0.74) * (d > 0.5 * reach) * (YY > top + 2)                  # long level swells on the deep water
    T.put((YY >= top) & (True if on is None else on), ramp, whole(s, 2))
    return d


def glitter(T, marks, p, ramp='mi_lake', lift=2.2):
    """Soft light on the water: marks are hand-laid (column, row, length, pose of its height); each swells and fades once a loop over nine poses."""
    for x, y, long, at in marks:
        u = abs((p - at + BEATS / 2) % BEATS - BEATS / 2) / 4.6
        if u < 1:
            for i in range(long):
                if 0 <= x + i < N and T.names[T.name[y, x + i]] == ramp:
                    T.dot(x + i, y, ramp, whole(min(9.4, T.step[y, x + i] + lift * (1 - u * u) * (1 if 0 < i < long - 1 or long < 3 else 0.6)), 2))


def slope(T, on, top, edge, hollows=(), ripples=(), light=0.0, ramp='mi_sand', seed=3):
    """A steep face of clean sand. on: its mask; top: (column, row) the fall lines fan out from, above the rim; edge: the rim and the outline as (column, row) points, where a crisp bright line runs. hollows: (angle from straight down in degrees,
    positive to the left; half width in degrees; first and last distance from `top`; steps taken away on the side that faces from the sun). ripples: soft groups of wind ripples across the fall, (column, row, half width, half height)."""
    x, y = XX - top[0], YY - top[1]
    r, a = np.hypot(x, y), np.degrees(np.arctan2(-x, y))
    s = 5.2 + light + 0.5 * np.round(2.2 * (vn(a / 3.2, r / 30.0, 1.0, seed) - 0.5)) + 0.5 * (vn(a / 1.3, r / 16.0, 1.0, seed + 2) > 0.72)
    for at, half, r0, r1, deep in hollows:
        go = np.clip((r - r0) / (r1 - r0), 0, 1)
        wide = half * (0.35 + 0.65 * go ** 0.7)
        crest = at + wide + 2.6 * np.sin(r / 8.5 + 1.0) + 1.2 * (vn(r, 0 * r, 5.0, seed + 5) - 0.5)          # the sharp edge on the sun's side wanders
        u = (crest - a) / wide
        u = u + 0.34 * (vn(a / 2.2, r / 13.0, 1.0, seed + 6) - 0.5) * np.clip(u * 2, 0, 1)                     # the soft side runs out in tongues of sand
        k = ease((r - r0) / 10.0)
        s = s - deep * k * np.where(u > 0, 1 - ease((u - 0.25) / 1.25), 0) + 1.6 * k * ((u <= 0) & (u > -0.12))
    for cx, cy, w, h in ripples:
        near = np.clip(1.25 - np.hypot((XX - cx) / w, (YY - cy) / h), 0, 1)
        wave = np.sin(2 * math.pi * (r / 3.1 + 0.9 * vn(XX, YY, 6.0, seed + 8)))
        s = s + np.where(near > 0.3, np.where(wave > 0.45, 0.5, np.where(wave < -0.45, -0.5, 0)), 0)
    T.put(on, ramp, whole(s, 2))


def tuft(T, x, foot, blades, ramp='mi_marram', light=0.0):
    """Dune grass: blades (column of the foot from x, columns the tip leans, height, step), hand-set, the ones behind first, all bowing one way; each bends more toward its tip and grows paler."""
    for at, lean, tall, step in blades:
        for j in range(tall):
            u = j / max(1, tall - 1)
            T.dot(math.floor(x + at + lean * u ** 1.8 + 0.5), foot - j, ramp, step + light + 2.6 * u)


# ---- climbers

# h hair, s skin, z skin in shade, c top, d top in shade, t legs or shorts, q the far leg. All face left, down the slope and toward the lake, but the `crawl` poses, which face up it. Poses ending in 4 are for people further away, 4 px tall
CLIMBERS = {
    'stand': ['.hh.', '.sh.', 'zccz', '.cd.', '.tq.'],
    'cheer': ['.hhs', 'ssh.', '.ccs', '.cd.', '.tq.'],
    'leap': ['..hh..', 's.sh.z', '.scccz', '..ttq.', 'tt...q'],
    'land': ['..hh.', '..sh.', '.sccz', '.ttd.', 't..q.'],
    'walk': ['.hh.', '.sh.', 'zccz', '.cd.', 't.q.'],
    'crawl1': ['...hh.', '..chss', '.ccc.s', 'ttds..', 't..q..'],
    'crawl2': ['...hhs', '..chs.', '.ccc..', '.tdss.', 'tt.q..'],
    'stand4': ['.sh.', 'zccz', '.cd.', '.tq.'],
    'cheer4': ['.shz', 'scc.', '.cd.', '.tq.'],
    'leap4': ['..sh.', 's.ccz', '..dt.', 'tt..q'],
    'land4': ['.sh..', 'sccz.', '.dt..', 't..q.'],
    'walk4': ['.sh.', 'zccz', '.cd.', 't.q.'],
    'sit': ['.hh..', '.sh..', '.ccz.', 'ttdz.', 't.qq.'],
    'sit4': ['.sh..', '.ccz.', 'ttdz.', 't.qq.'],
    'climb14': ['.hh', 'ccs', 'cd.', 't.q'],
    'climb24': ['.hh', 'ccs', 'cd.', 'tq.'],
}


def climber(T, x, foot, pose='stand', hair=('mi_fur', 1.0), skin=7.0, top=('mi_coral', 5.0), legs=('mi_denim', 1.6), flip=False, light=0.0, cast=3):
    """A tiny person on the sand, the lowest row on row `foot`, the left column x. cast: the length of the shadow, which falls to the right and a little up the slope, away from the sun."""
    rows = CLIMBERS[pose]
    feet = [i for i, ch in enumerate(rows[-1][::-1] if flip else rows[-1]) if ch != '.']
    if pose.startswith('crawl') and cast:                               # on hands and feet the shadow lies right under the body
        for i in range(1, len(rows)):
            if 0 <= x + i < N and foot + 1 < N and T.names[T.name[foot + 1, x + i]] == 'mi_sand':
                T.dot(x + i, foot + 1, 'mi_sand', min(3.0, T.step[foot + 1, x + i]))
        cast = 0
    for i in range(cast):
        a, b = int(x + feet[-1] + 1 + i), int(foot - (i + 1) // 2)
        for q in ((a, b), (a, b - 1)) if 0 < i < cast - 1 else ((a, b),):
            if 0 <= q[0] < N and 0 <= q[1] < N and T.names[T.name[q[1], q[0]]] == 'mi_sand':
                T.dot(*q, 'mi_sand', min(2.6, T.step[q[1], q[0]]))
    T.sprite(rows, x, foot, dict(h=hair, s=('mi_skin', skin), z=('mi_skin', skin - 1.6), c=top, d=(top[0], top[1] - 1.6), t=legs, q=(legs[0], max(0, legs[1] - 1.0))), flip=flip, light=light)


def prints(T, pts, every=2.2, deep=2.0, seed=1, ramp='mi_sand'):
    """A ragged line of footprints along (column, row) points: single darker pixels, left and right of the line by turns, with gaps that differ."""
    P = along(pts, 60)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    at, i = 0.0, 0
    while at < run[-1]:
        x, y = P[np.searchsorted(run, at)]
        x += 0.7 * (1 if i % 2 else -1)
        a, b = math.floor(x + 0.5), math.floor(y + 0.5)
        if 0 <= a < N and 0 <= b < N and T.names[T.name[b, a]] == ramp:
            T.dot(a, b, ramp, max(2.4, T.step[b, a] - deep))
        at, i = at + every * (0.8 + 0.45 * float(_hash(float(i), 2.0, seed))), i + 1


# a small tree of the dune's rim, bent away from the lake by the wind: g leaf in the sun, G its brightest, d leaf in shade, t bark
WIND_TREE = ['....ggGg.', '..GgggggG', '.gGggdggd', '...dgdddd', '....t.dd.', '...tt....', '..t......', '..t......']
# a far sail that leans from the wind: W in the sun, w in shade, r the hull; one solid triangle, with no mast or boom to see
SAIL = ['..W', '.WW', '.Ww', 'WWw', 'rrrr']


def wind_tree(T, x, foot, flip=False, light=0.0):
    T.sprite(WIND_TREE, x, foot, dict(g=('mi_forest', 4.6), G=('mi_forest', 6.8), d=('mi_forest', 2.2), t=('mi_fur', 2.0)), flip=flip, light=light)


def sail(T, x, foot, p=0, hull=('mi_cherry', 3.4), flip=False):
    """A small white sail far out, the hull on row `foot`, with a short broken reflection."""
    T.sprite(SAIL, x, foot, dict(W=('mi_white', 8.8), w=('mi_white', 5.2), r=hull), flip=flip)
    for a, b, long, s in ((1, 1, 2, 5.0), (0, 2, 2, 6.0), (2, 3, 2, 4.6), (1, 5, 1, 4.6)):
        for i in range(long):
            T.dot(x + a + i, foot + b, 'mi_lake' if b > 1 else 'mi_ink', s if b > 1 else 2.4)


# ---- for the other designs of the series (not in this picture)

def streaks(T, top, foot, marks, x0=0, x1=N, ramp='mi_cliff', tone=6.4, seed=5):
    """A sheer sandstone wall with mineral streaks, sunlit from the left. top, foot: rows as (column, row) points; tone: its sunny step; marks: hand-laid streaks, unlike in width and length, (column at the top, width, share of the
    height where it starts and ends, ramp, step): mi_rust 3 to 6, mi_copper 3 to 6, mi_ink 1 to 3, mi_cliff 8 to 9 for lime. Each wanders, thins downward and frays out. The wall is broken into leaning faces; its foot is darker and undercut."""
    a, z = np.interp(XX, *zip(*top)), np.interp(XX, *zip(*foot))
    v = (YY - a) / np.maximum(z - a, 1)
    on = (XX >= x0) & (XX < x1) & (YY >= np.round(a)) & (YY <= np.round(z))
    face = vn(XX + 2.5 * v, 0 * XX, 6.5, seed)
    s = tone + np.select([face > 0.62, face > 0.36], [0.8, 0.0], -1.8) - 0.8 * (vn(XX / 9.0, YY / 1.6, 1.0, seed + 1) > 0.70)
    T.put(on, ramp, whole(s, 1))
    for i, (x, wide, u0, u1, name, step) in enumerate(marks):
        go = np.clip((v - u0) / (u1 - u0), 0, 1)
        mid = x + 1.6 * (vn(YY, 0 * YY, 9.0, seed + 11 + i) - 0.5)
        half = wide / 2 * (1 - 0.6 * go) + 0.7 * (vn(XX, YY / 5.0, 1.3, seed + 30 + i) - 0.5)
        T.put(on & (v >= u0) & (v <= u1 - 0.12 * vn(XX, 0 * XX, 1.2, seed + i)) & (np.abs(XX - mid) < half), name, whole(step - 0.9 * (face < 0.36) + 0.6 * (face > 0.62), 1))
    T.put(on & (v > 0.90 - 0.05 * vn(XX, 0 * XX, 4.0, seed)), ramp, 1.6)


def gleams(T, x, top, deep=14, warm=9.0, wide=4, p=0, ramp='mi_river', seed=3):
    """The light of one lamp on dark water: level pieces on every second row below `top`, bright and narrow first, then wider, dimmer and further out of line, swaying a pixel in pairs of rows once a loop. Keep two lamps 6 px or more apart."""
    for j in range(0, deep, 2):
        u = j / deep
        long = 1 + int(round((wide - 1) * (0.35 + 0.65 * float(_hash(float(j), float(x), seed))) * (0.5 + 0.5 * u)))
        at = int(round(x - long / 2 + 2.2 * u * (float(_hash(float(j), 7.0 + x, seed)) - 0.5) * 2 + 0.6 * math.sin(2 * math.pi * p / BEATS + j)))
        for i in range(long):
            if 0 <= at + i < N and top + j < N and float(_hash(float(j), x + 3.0, seed)) > 0.12:
                T.dot(at + i, top + j, ramp, whole(warm - 2.6 * u - 0.7 * (i in (0, long - 1) and long > 2), 2))


def fall(T, left, right, lip, foot, p=0, ramp='mi_amber', foam='mi_froth', seed=4):
    """A broad fall. left, right: its edges as columns; lip: the row it breaks at for each column, as (column, row) points; foot: the row it lands on. Threads 1 px wide, each with its own tone and phase, slide down 2 px a pose: the water's own
    colour where the sheet is thin, cream foam in bunches that grow thicker toward the foot."""
    a = np.round(np.interp(XX, *zip(*lip)))
    on = (XX >= left) & (XX <= right) & (YY >= a) & (YY <= foot)
    v = (YY - a) / np.maximum(foot - a, 1)
    phase = np.floor(16 * _hash(XX, 0 * XX, seed))
    run = np.mod(YY - 2 * p + phase, 16) / 16
    white = vn(XX, YY / 14.0, 3.2, seed + 1) + 0.30 * v + 0.16 * (run < 0.45)
    T.put(on, ramp, whole(5.0 + 2.2 * (vn(XX, 0 * XX, 1.6, seed + 2) - 0.3) - 0.8 * v + 0.6 * (run < 0.4), 2))
    T.put(on & (white > 0.80), foam, whole(5.6 + 2.6 * np.clip(white - 0.75, 0, 1) * 2.4, 2))
    T.put(on & (YY == a), ramp, 8.0)


def fruit(T, places, ramp='mi_cherry', leaf='mi_leaf'):
    """Cherries in a near tree: hand-laid (column, row) places, each a pair of 2 px fruit on unlike rows with a lit pixel at the upper left and a dark leaf pixel behind; unlike gaps between pairs."""
    for x, y in places:
        for a, b in ((0, 0), (2, 1)):
            for i, j, s in ((0, 0, 6.6), (1, 0, 4.8), (0, 1, 4.4), (1, 1, 2.8)):
                T.dot(x + a + i, y + b + j, ramp, s)
        T.dot(x + 1, y - 1, leaf, 2.0)


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


def water(T, top, p=0, far=6.0, near=3.0, lift=0.8, ramp='mi_lake', seed=2, on=None):
    """Open water from the row `top`: one ramp from `far` at the horizon to `near` at our feet, with long level swells, closer together far away, that roll one place nearer in a loop. ramp: mi_lake, mi_river, mi_shoal, mi_amber; a sky ramp for still water that holds the sky."""
    q = np.clip(YY - top, 0, None)
    deep = 5.2 * np.log(q / 3.0 + 1)
    wander = 1.5 * (vn(XX / 9.0, YY / 2.2, 1.0, seed) - 0.5) + 0.5 * (vn(XX / 3.0, YY, 1.0, seed + 1) - 0.5)
    roll = np.sin(2 * math.pi * (deep * 0.62 + wander * 0.55 - p / BEATS))
    s = np.interp(q, [0, 4, 14, max(15, N - top)], [far, far - 0.7, (far + near) / 2 - 0.2, near]) + lift * np.where(roll > 0.45, 1, np.where(roll < -0.5, -0.8, 0))
    T.put((YY >= top) if on is None else on, ramp, whole(s, 2))


def mirror(T, src, line_, p=0, deep=12, squash=1.6, ramp='mi_lake', low=1.6, span=5.0, gaps=0.45, seed=3):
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


def glow(x, y, reach=12.0, steps=3.5, flat=1.0, seed=8):
    """The steps a lamp at (x, y) adds at each pixel, for Tones.lay(lift=..., only=(...)): strongest near it, the edge broken by noise; flat=0.45 for a pool on the ground. Paint what stands in lamplight in mi_lamp, 0.6
    to 1.8, and let the glow lift it; a third as strong on a sky ramp."""
    d = np.hypot((XX - x) / reach, (YY - y) / (reach * flat)) + 0.22 * (vn(XX, YY, 3.0, seed) - 0.5)
    return whole(steps * np.exp(-(d * 1.35) ** 2), 2)


def maple(T, clumps, trunk, ramp='mi_leaf', light=0.0, bark=('mi_wood', 4.4, 1.6), seed=2):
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


def spruce(T, x, foot, tall, wide=None, seed=0, light=0.0, sun=1, bare=0.14, ramp='mi_forest'):
    """A narrow spruce: drooping boughs on alternate sides at unlike heights round a hidden stem, lit toward the sun (-1 left, 1 right), a short bare trunk. light=-3 or so at dusk."""
    wide = wide or max(2, tall * 0.44)
    crown = int(round(tall * (1 - bare)))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'mi_wood', max(0.6, 2.4 + light))
            continue
        u = (j + 1) / crown
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                T.dot(x + side * q, y, ramp, whole(3.4 + (1.6 if side == sun else -1.0) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + light, 1))


def house(T, x, foot, front=11, side=12, wall=8, rise=None, paint=('mi_white', 8.4), roof=('mi_ink', 5.0), door=('mi_cherry', 4.4), lit=False, light=0.0):
    """A plain gable house: its gable end, `front` px wide (odd), from column x, faces us in the sun; its long side runs `side` px to the left in shade under a plain roof. wall: the eaves' height; rise: the gable's height
    over them. Trim is the wall's own paint, never green, and windows are whole panes without bars. lit: lamplight in them."""
    rise = rise or front // 2 + 1
    eave, apex, mid = foot - wall + 1, foot - wall + 1 - rise, x + (front - 1) / 2
    half = (YY - apex) * (front / 2 + 0.5) / rise
    T.put((XX >= x - side) & (XX < x) & (YY >= eave) & (YY <= foot), paint[0], whole(paint[1] - 3.2 + light - 1.0 * (YY == eave), 1))
    T.put((XX >= x) & (XX < x + front) & (YY <= foot) & ((YY >= eave) | ((YY >= apex) & (np.abs(XX - mid) < half))), paint[0], paint[1] + light)
    T.put((YY >= apex) & (YY < eave) & (XX <= mid - half + 0.5) & (XX >= mid - half - side), roof[0], whole(roof[1] + light + 0.8 * (YY == apex) - 0.9 * ((YY - apex) % 3 == 2), 1))
    T.put((YY >= apex) & (YY < eave + 1) & (np.abs(np.abs(XX - mid) - half) < 0.75), roof[0], roof[1] - 2.6 + light)
    pane = ('mi_lamp', 7.6) if lit else ('mi_ink', 3.6)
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


def milky_way(T, pts, wide=7.0, ramp='mi_night', seed=12):
    """The Milky Way on a mi_night sky: along the hand-laid (column, row) points, clouds of light with a dark lane off the middle, at most 4.5 steps up; then single stars, denser near it."""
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


def small_boat(T, x, wl, kind='dory', band='mi_denim', paint='mi_butter', flip=False, light=0.0):
    """A small boat, its bow to the right, its lowest row just above the waterline wl: a moored `lobster` boat of 15 px, a `dory` of 10, a `kayak` of 14 (seat a `paddle` person in it). band, paint: the ramps of its stripe and
    hull. Lay one broken dark row of water under it."""
    T.sprite(SMALL_BOATS[kind], x, wl - 1, dict(W=('mi_white', 8.4), w=('mi_white', 5.4), b=(band, 4.4), B=('mi_cherry', 2.4), d=('mi_ink', 2.0), r=(paint, 5.6), R=(paint, 3.2), g=('mi_wood', 4.6)), flip=flip, light=light)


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
    T.sprite(GULL[pose], x, y, dict(W=('mi_white', 9.4), w=('mi_white', 6.4), g=('mi_ink', 7.6), d=('mi_ink', 6.4), K=('mi_ink', 1.0), y=('mi_butter', 5.0), l=('mi_coral', 6.0)), flip=flip, light=light)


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
PEOPLE_INK = [dict(h=('mi_fur', 1.0), s=('mi_skin', 7.0), z=('mi_skin', 5.6), c=('mi_butter', 6.6), d=('mi_butter', 4.6), t=('mi_denim', 2.6), q=('mi_denim', 1.8), u=('mi_white', 7.0)),
              dict(h=('mi_fur', 4.6), s=('mi_skin', 8.2), z=('mi_skin', 6.8), c=('mi_teal', 6.2), d=('mi_teal', 5.2), t=('mi_coral', 3.0), q=('mi_coral', 2.0), u=('mi_wood', 7.0)),
              dict(h=('mi_ink', 0.6), s=('mi_skin', 4.6), z=('mi_skin', 3.4), c=('mi_bloom', 7.6), d=('mi_bloom', 5.0), t=('mi_ink', 4.2), q=('mi_ink', 3.0), u=('mi_cherry', 5.0)),
              dict(h=('mi_wood', 6.6), s=('mi_skin', 7.6), z=('mi_skin', 6.2), c=('mi_cherry', 5.0), d=('mi_cherry', 3.4), t=('mi_wood', 4.0), q=('mi_wood', 3.0), u=('mi_ink', 2.0))]


def person(T, x, y, tall=9, pose='stand', look=0, flip=False, light=0.0, **wear):
    """A small plain modern person, the feet on row y: tall 6, 9 or 13 px, a pose of PEOPLE for that height (stand, walk, sit; back at 9, hold at 13, paddle in a life jacket at 6), a look of PEOPLE_INK; wear: other
    colours, each letter=(ramp, step). At 13 px the face has two soft eyes, at 9 px one, at 6 px none. light=-2 or so at dusk."""
    skin = PEOPLE_INK[look % len(PEOPLE_INK)]['s']
    T.sprite(PEOPLE[tall][pose], x, y, dict(PEOPLE_INK[look % len(PEOPLE_INK)], e=('mi_fur', 0.8 if skin[1] > 5 else 0.0), v=('mi_butter', 4.6), **wear), flip=flip, light=light)


# ---- the picture

# far land: the low islands (first column, last column, rows above the horizon by thirds) and the wooded bluff whose bare sand nose meets the water
WHITE = dict(top=('mi_white', 8.4), legs=('mi_denim', 3.0), skin=6.4, hair=('mi_fur', 2.0))
ORCHID = dict(top=('mi_bloom', 3.2), legs=('mi_ink', 1.8), skin=7.8, hair=('mi_fur', 4.4))
GREEN = dict(top=('mi_leaf', 3.6), legs=('mi_ink', 1.8), skin=6.8, hair=('mi_fur', 1.0))
BLUE = dict(top=('mi_denim', 3.6), legs=('mi_ink', 1.4), skin=5.4, hair=('mi_ink', 0.6))
# the near tuft: short dark blades close together at its foot, then long pale ones apart
TUFT = [(i, 0.8, 3 + (i * 5) % 4, 0.6) for i in range(0, 15)] + [(0, 2, 6, 2.0), (2, 4, 10, 2.6), (5, 5, 12, 3.0), (7, 3, 9, 1.8), (9, 5, 15, 3.2), (12, 3, 11, 2.2), (14, 2, 13, 3.0)]
PLAN = {
    True: dict(H=14, sky=[(0, 0.0), (5, 0.25), (9, 1.5), (12, 4.0), (13, 5.75)], isles=((3, 13), (17, 21)), bluff=(28, 14),
               edge=[(70, 9), (63, 8.5), (56, 9.5), (50, 11.5), (46, 14.5), (38, 22.5), (30, 31), (21, 40.5), (13, 48), (6, 52.5), (-3, 55)],
               shore=[(29, 31.5), (24, 35), (17, 40), (9, 44.6), (-4, 49)], top=(57, -12), near=[(66, 37), (58, 41), (50, 46), (43, 53), (37, 59), (33, 65)],
               cloud=([(23, 7, 2.4), (12, 7.2, 2.2), (16, 5.6, 3.7), (20, 6.6, 2.8)], 8), hollow=(6, 15, 28, 84, 3.2), ripples=((30, 47, 8, 5), (55, 23, 6, 4)), sail=(11, 22), tree=(54, 8), glints=((20, 32, 3, 4), (9, 38, 4, 9), (14, 35, 2, 14), (3, 43, 3, 20), (25, 29, 3, 25), (2, 36, 4, 29)),
               tufts=((48, 63, TUFT),), peas=((46, 61), (51, 57), (44, 63)),
               tracks=(([(48, 16), (43, 24), (37, 32), (28, 41), (19, 49), (10, 54)], 2.2, 1), ([(54, 14), (54, 22), (51, 31), (49, 40)], 2.3, 4)),
               run=[(47, 12), (43, 17), (39, 21), (36, 25), (32, 29), (28, 33), (25, 37), (21, 41), (17, 45), (14, 48), (11, 50), (8, 52)], beach=(6, 51), crawl=((53, 23), (51, 13)),
               others=((37, 38, 'climb14', BLUE), (50, 37, 'sit4', WHITE), (21, 57, 'crawl1', ORCHID), (29, 52, 'climb14', GREEN))),
}
PLAN[False] = dict(
    PLAN[True], H=28, sky=[(0, 0.8), (6, 1.0), (14, 1.75), (22, 3.0), (25, 5.0), (27, 7.0)], isles=((2, 10), (14, 18)), bluff=(34, 28),
    edge=[(70, 14), (63, 15), (59, 17), (56, 21), (53, 26), (49, 31), (42, 38), (33, 47), (24, 54), (14, 59.5), (5, 62.5), (-4, 64)], shore=[(33, 46), (27, 49.5), (19, 53.5), (9, 57), (-4, 60)],
    top=(62, -4), near=[(66, 51), (58, 54), (51, 58), (46, 62), (42, 67)], cloud=([(3, 23, 2.6), (12, 23.5, 2), (7, 22, 3.6)], 24), hollow=(9, 15, 34, 80, 3.0), ripples=((34, 57, 6, 3), (59, 34, 4, 4)), sail=(9, 36), tree=(57, 16),
    glints=((22, 47, 3, 4), (10, 51, 4, 9), (15, 49, 2, 14), (2, 55, 3, 20), (27, 44, 3, 25), (3, 48, 4, 29)), tufts=((54, 66, TUFT),), peas=((51, 62),),
    tracks=(([(54, 30), (47, 39), (40, 47), (30, 55), (20, 61)], 2.2, 1), ([(60, 20), (60, 30), (57, 41), (55, 47)], 2.3, 4)),
    run=[(55, 20), (55, 24), (55, 28), (51, 34), (47, 36), (43, 40), (38, 44), (33, 48), (28, 52), (23, 55), (18, 58), (13, 60)], beach=(10, 60), crawl=((58, 37), (58, 24)),
    others=((43, 47, 'climb14', BLUE), (52, 46, 'sit4', WHITE), (28, 62, 'crawl1', ORCHID), (37, 59, 'climb14', GREEN)))


def outline(pts):
    """For every column the row of a line through (column, row) points."""
    e = sorted(pts)
    return np.interp(XX, [q[0] for q in e], [q[1] for q in e])


def far_land(T, H, isles, bluff):
    """Low blue islands on the horizon and, nearer, a dark wooded bluff whose bare sand nose meets the water."""
    for a, b in isles:
        for x in range(a, b + 1):
            T.dot(x, H - 1, 'mi_lake', 2.6)
    x0, x1 = bluff[0], N
    for x in range(x0, x1):
        u = x - x0
        tall = min(4, 1 + u // 2)
        for j in range(tall):
            sand = u < 4 and j <= u - (0 if j else 0)
            T.dot(x, H - j, *(('mi_sand', 7.0 - 0.8 * j) if sand else ('mi_forest', 1.6 + (j == tall - 1))))


def puff(T, x, y, age):
    """A little sand thrown up by a landing, gone after three poses."""
    for a, b, s, last in ((1, 0, 9.4, 3), (2, -1, 9.0, 2), (3, 0, 8.6, 2), (0, 1, 8.6, 3), (4, -1, 8.4, 1)):
        x1, y1 = int(x + a + age // 2), int(y + b)
        if age < last and 0 <= x1 < N and 0 <= y1 < N and T.names[T.name[y1, x1]] == 'mi_sand':
            T.dot(x1, y1, 'mi_sand', s - 0.6 * age)


RUNNER = dict(top=('mi_cherry', 5.2), legs=('mi_denim', 1.0), skin=5.8, hair=('mi_fur', 1.0))
CRAWLER = dict(top=('mi_teal', 4.6), legs=('mi_ink', 1.5), skin=4.4, hair=('mi_ink', 0.4))
GO, WATER, OFF = 3, 14, 24              # the runner leaves the rim, reaches the water's edge and has walked off the panel


def runner_at(P, p):
    """The runner at pose p: (left column, foot row, pose, off the ground), or None while away round the back of the dune."""
    run, (bx, by), rim = P['run'], P['beach'], P['run'][0]
    if p >= 29 or p < GO:
        return rim[0], rim[1] + (3 if p == 29 else 1 if p == 30 else 0), 'stand', False
    if p < WATER:
        i = p - GO + 1
        return run[i] + (('leap' if i < 6 else 'leap4', True) if (p - GO) % 2 == 0 else ('land' if i < 6 else 'land4', False))
    if p < 18:
        return bx, by, 'cheer4' if p in (15, 16) else 'stand4', False
    if p < OFF:
        q = p - 17
        return bx - int(2.5 * q), by + q // 3, 'walk4' if q % 2 else 'stand4', False
    return None


def crawler_at(P, p):
    """The other climber: crawls the last steps to the rim, looks out with both arms up and slides back down sitting."""
    (x0, y0), (x1, y1) = P['crawl']
    up, down = ease((p - 6) / 12.0) if 6 <= p < 18 else 1.0 if p >= 18 else 0.0, np.clip((p - 22) / 6.0, 0, 1)
    u = up * (1 - down)
    x, y = int(round(x0 + (x1 - x0) * u)), int(round(y0 + (y1 - y0) * u))
    if 18 <= p < 22:
        return x, y, 'cheer' if p in (19, 20) else 'stand'
    if 22 <= p < 28:
        return x, y, 'sit'
    return x, y, 'crawl1' if not 6 <= p < 18 or p % 2 else 'crawl2'


def people(T, P, p, top):
    """The climbers at pose p, the farthest first."""
    for way, every, seed in P['tracks']:
        prints(T, way, every, seed=seed)
    for i in range(2, WATER - GO, 2):                                   # the runner's own tracks, smoothed away again by the wind
        x, y = P['run'][i][0] + 2, P['run'][i][1]
        age = p - (GO + i - 1)
        if 0 < age < 13:
            for a, b in ((0, 0), (1, 1)):
                if T.names[T.name[min(N - 1, y + b), x + a]] == 'mi_sand':
                    T.dot(x + a, y + b, 'mi_sand', whole(T.step[min(N - 1, y + b), x + a] - 2.4 * (1 - age / 13), 2))
            puff(T, x, y, age - 1)
    u = (p >= 9) + (p >= 11) - (p >= 25) - (p >= 26)                     # two steps up, then two back
    for x, y, pose, look in P['others']:
        step = u if pose.startswith('c') else 0
        if pose == 'crawl1' and step == 1 or pose == 'climb14' and p in (9, 10, 25):
            pose = pose.replace('1', '2', 1)
        climber(T, x + step, y - step, pose, **look)
    climber(T, *crawler_at(P, p), **CRAWLER)
    at = runner_at(P, p)
    if at:
        x, y, pose, air = at
        if p >= 29:                                                     # coming up from behind the rim
            A = Tones()
            climber(A, x, y, pose, cast=0, **RUNNER)
            over(T, A, YY <= P['run'][0][1])
        else:
            climber(T, x, y - air, pose, cast=0 if air or x < 2 else 3, **RUNNER)
            if air:
                for q in range(3):
                    if 0 <= x + 4 + q < N and T.names[T.name[y + 1, x + 4 + q]] == 'mi_sand':
                        T.dot(x + 4 + q, y + 1, 'mi_sand', 2.6)


def shade(p, first=13, last=31):
    """The steps a small cloud's shadow takes away as it slides in from the lake, over the slope and off, softly, between the poses `first` and `last`."""
    u = (p - first) / (last - first)
    if not 0 < u < 1:
        return 0 * XX
    x = -30 + 128 * u
    return -1.9 * np.exp(-(np.abs((XX + 0.55 * (YY - 36) - x) / 14.0)) ** 2.6) * (0.8 + 0.4 * vn(XX, YY, 9.0, 2))


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    H = P['H']
    sky(T, P['sky'])
    cloud(T, *P['cloud'])
    top = outline(P['edge'])
    dune = YY >= np.floor(top + 0.5)
    lake(T, H, P['shore'])
    far_land(T, H, P['isles'], P['bluff'])
    shore = np.floor(outline(P['shore']) + 0.5)
    strip = (YY >= shore) & (XX <= P['shore'][0][0]) & ~dune
    T.put(strip, 'mi_sand', 7.8)
    T.put(strip & (YY == shore), 'mi_white', 8.4)
    T.put(strip & (YY == shore + 1), 'mi_sand', 4.6)
    slope(T, dune, P['top'], P['edge'], hollows=(P['hollow'],), ripples=P['ripples'])
    T.put(dune & (YY < np.floor(top + 0.5) + 1) & (XX < 48), 'mi_sand', 8.6)
    for x in range(22, 31):                                             # low brush along the toe
        if vn(x, 0, 2.6, 7) > 0.45:
            T.dot(x, top[0, x] + 0.5, 'mi_marram', 2.4)
    near = np.floor(outline(P['near']) + 0.5 + 1.2 * (vn(XX, 0 * XX, 5.0, 3) - 0.5))
    T.put((YY >= near) & (XX > 30), 'mi_sand', whole(1.5 + 1.1 * vn(XX + YY, YY * 2, 5.0, 6), 2))
    T.put((YY == near) & (XX > 30), 'mi_sand', 4.4)
    for x in range(48, N):                                              # dark grass along the rim
        tall = int(2.6 * float(vn(x, 3, 2.3, 5)) ** 1.4 + 0.3)
        for j in range(tall):
            T.dot(x, top[0, x] - 0.5 - j, 'mi_marram', 2.0 + 1.4 * j)
    glitter(T, P['glints'], p)
    people(T, P, p, top)
    sail(T, P['sail'][0] + int(round(2 * math.sin(2 * math.pi * p / BEATS))), P['sail'][1], p)
    wind_tree(T, *P['tree'])
    for x, foot, blades in P['tufts']:
        tuft(T, x, foot, blades)
    for x, y in P['peas']:
        for a, b, s in ((0, 0, 6.4), (1, 0, 4.4), (0, -1, 8.0)):
            T.dot(x + a, y + b, 'mi_bloom', s)
    uncross(T)
    dim = shade(p) * (1 if art else np.clip((YY - 28) / 4, 0, 1))       # on the face nothing above row 28 changes
    for n, much in (('mi_sand', 1.0), ('mi_marram', 0.8), ('mi_lake', 0.35)):
        on = (T.name == T.index(n)) & (T.step > 0)
        T.step[on] = np.minimum(T.step, np.maximum(T.step + much * dim, 1.4))[on]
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
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('mi_')}
    skies = {'late day': [(y, pk.shade('mi_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
