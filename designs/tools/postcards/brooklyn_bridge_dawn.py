"""brooklyn-bridge-dawn: the Brooklyn Bridge at sunrise, the opener of the New York series.

The picture. Just after sunrise, seen from a little above the deck beside the near tower. The great granite tower stands right of the middle: its narrow side gold in the sun, its broad face in
mauve shade, two tall pointed arches open to the sky with their inner walls lit. From its top one cable sweeps down and up again to the second tower, small and pale in the haze, over a fan of
three stays and a few hangers. The deck runs between the towers as one line and comes toward us through the arches. The sun lies on the horizon under the cable, with a low invented city beyond.

Something alive. Two early cyclists and a runner on the walkway, gulls wheeling, a stout red and cream tug below.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the tug in full view left of the tower, a cyclist in front of the arches. The tug passes behind the tower and
its wake spreads and fades; the riders and the runner go through the left arch and on over the river, smaller; a glint of amber climbs the cable; the next tug comes in on the left to the same place.

How the loop closes: the tug moves exactly one lap of 64 px; everyone on the walkway has a lap of two loops and a double half a lap away.

The face. The tower stands in the right side column, its cable clear of the date, the clock and date on plain sky. Nothing at x 10-54 above row 28 changes: the glint fades out there.

For the rest of the series.

Text. Day and sunset: TEXT, a wine-brown clock and a harbour-teal date, dark on pale; every pixel behind it has relative luminance TEXT_MIN_LUMA or more, and SAFE gives each ramp's lowest safe
step. Dusk and night: TEXT_DARK, a copper-green clock and a lamplight date, light on dark; TEXT_DARK_MAX_LUMA or less, and SAFE_DARK gives the highest step. Both tables are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). Light comes from low on the left (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); over (one painting on another); poly (a mask); along (a path); inks (a sprite's legend);
- sky, cloud_bars, mist, skyline (the invented far city);
- stone_tower with ARCH, arch and masonry, far_tower, deck, trace (a clean 1 px line), cable (with a travelling glint), hangers;
- river (level bands), dashes (light on water), water (with what stands above mirrored in it);
- TUG and tug (crossing, with wake and reflection), RIDER and RUNNER with LOOKS at three sizes, people (a lap with doubles), GULL, PEOPLE with figure;
- starting points for the others: fall, far_trees, tree, boulders, lamp (the steps a lamp adds), brick_wall (brick or brownstone, with windows);
- uncross (breaks small plus shapes), curve, vn, ease, whole, colours, beat.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'brooklyn-bridge-dawn'
FRAMES, SPEED = 48, 200
META = {"title": "Brooklyn Bridge", "category": "creative",
        "description": "Sunrise through the great stone arches of the Brooklyn Bridge, early cyclists and a runner on the walkway, a little red tug "
                       "chugging by below. #newyork #brooklyn #pixelart"}
# the series' day and sunset pair, dark on pale: a wine-brown clock and a harbour-teal date
TEXT = ('#43102A', '#062C3C')
# the series' dusk and night pair, light on dark: a copper-green clock and a lamplight date
TEXT_DARK = ('#CFF7E4', '#FFCB86')
TEXT_MIN_LUMA, TEXT_DARK_MAX_LUMA = 0.30, 0.095
SAFE = {'ny_sky': 0.7, 'ny_sunset': 1.3, 'ny_dusk': 7.7, 'ny_harbour': 5.0, 'ny_lake': 6.4, 'ny_foam': 2.6, 'ny_mist': 1.9, 'ny_haze': 2.9, 'ny_brownstone':
        7.1, 'ny_brick': 6.7, 'ny_stone': 5.5, 'ny_gorge': 6.4, 'ny_forest': 7.2, 'ny_leaf': 5.1, 'ny_fern': 5.6, 'ny_grass': 4.8, 'ny_wood': 6.4, 'ny_iron':
        8.1, 'ny_steel': 5.5, 'ny_copper': 4.8, 'ny_lamp': 5.2, 'ny_lamplit': 7.0, 'ny_wet': 8.2, 'ny_crust': 4.8, 'ny_tomato': 6.3, 'ny_barn': 7.2, 'ny_white':
        2.2, 'ny_sail': 1.8, 'ny_geranium': 5.4, 'ny_petunia': 4.9, 'ny_marigold': 2.8}
SAFE_DARK = {'ny_sky': None, 'ny_sunset': None, 'ny_dusk': 4.4, 'ny_harbour': 2.0, 'ny_lake': 3.5, 'ny_foam': None, 'ny_mist': None, 'ny_haze': None,
             'ny_brownstone': 4.1, 'ny_brick': 3.4, 'ny_stone': 2.1, 'ny_gorge': 4.0, 'ny_forest': 4.1, 'ny_leaf': 1.9, 'ny_fern': 2.7, 'ny_grass': 1.3,
             'ny_wood': 3.6, 'ny_iron': 5.2, 'ny_steel': 2.8, 'ny_copper': 1.7, 'ny_lamp': 2.6, 'ny_lamplit': 4.4, 'ny_wet': 5.5, 'ny_crust': 2.1, 'ny_tomato':
             2.4, 'ny_barn': 3.5, 'ny_white': None, 'ny_sail': None, 'ny_geranium': 1.9, 'ny_petunia': 1.8, 'ny_marigold': 0.2}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and day sky: harbour blue (0-1), clear blue (2-3), lilac (4), rose (5-6), apricot (7-8), pale gold (9-10)
    'ny_sky': pk.make_ramp(['#6888CA', '#98B0E0', '#CCC0E0', '#F4BCC0', '#FFCC9C', '#FFEEBC']),
    # sunset sky: violet (0-1), orchid (2-3), rose (4-5), coral (6-7), gold (8), pale gold (9-10)
    'ny_sunset': pk.make_ramp(['#8A78C4', '#B890CC', '#E29CBC', '#FBA890', '#FFC67C', '#FFEAA8']),
    # dusk and night sky: ink blue (0-2), indigo (3-4), violet (5-6), orchid (7), rose ember (8-10)
    'ny_dusk': pk.make_ramp(['#0C1236', '#1B2458', '#383C84', '#68549E', '#A868A4', '#E8908C', '#FFC890']),
    # river and harbour water: ink violet (0-2), slate violet (3-4), lilac (5-6), peach (7-8), gold (9-10)
    'ny_harbour': pk.make_ramp(['#262A5C', '#48508E', '#7C7EB8', '#B8A0C4', '#F2B8AC', '#FFE4AC']),
    # lake water: navy (0-2), deep blue (3-5), lake blue (6-7), sky shine (8), white sparkle (9-10)
    'ny_lake': pk.make_ramp(['#0C1C4C', '#143A7C', '#2260A8', '#4A90CC', '#9CCCE8', '#F4FAEC']),
    # falling white water and foam: deep blue-green (0-1), blue (2-4), pale blue (5-6), white (7-8), sunlit white (9-10)
    'ny_foam': pk.make_ramp(['#2C6088', '#5490B4', '#8CBCD4', '#C0DEE8', '#E8F4F0', '#FFFBEA']),
    # mist and far hills: blue (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'ny_mist': pk.make_ramp(['#5474AC', '#8098CC', '#AEB8E0', '#D6CCE4', '#F6DCD4', '#FFF2DC']),
    # pale city haze, far blocks: violet-blue (0-2), lilac (3-5), rose lilac (6-7), peach (8), pale gold (9-10)
    'ny_haze': pk.make_ramp(['#5C64A0', '#8484BC', '#AE9CCC', '#D6AEC8', '#F8C4B4', '#FFE6B8']),
    # brownstone: plum shade (0-2), chocolate (3-4), brownstone (5-6), rosy tan (7-8), sunlit edge (9-10)
    'ny_brownstone': pk.make_ramp(['#2A1638', '#542840', '#844040', '#B4644C', '#E29C6C', '#FFDCA0']),
    # red brick: wine shade (0-2), brick (3-4), red brick (5-6), coral (7-8), sunlit edge (9-10)
    'ny_brick': pk.make_ramp(['#34143E', '#6C2444', '#A83C40', '#D86448', '#F49C68', '#FFDCA2']),
    # pale stone and granite: violet shade (0-2), mauve (3-4), rose stone (5-6), honey (7-8), sunlit cream (9-10)
    'ny_stone': pk.make_ramp(['#3A2C64', '#64487E', '#9A688A', '#D0927E', '#F6C07C', '#FFECB4']),
    # wet dark gorge rock: ink (0-2), slate blue (3-4), blue-green slate (5-6), wet shine (7-8), pale glint (9-10)
    'ny_gorge': pk.make_ramp(['#10183C', '#22345C', '#38587C', '#5494A2', '#98CCB8', '#EEF6CE']),
    # deep upstate forest: blue-black (0-1), pine (2-4), forest green (5-6), sunlit green (7-8), gold edge (9-10)
    'ny_forest': pk.make_ramp(['#0A1C3C', '#0E3C48', '#14604C', '#34884A', '#84B850', '#ECE48C']),
    # new leaf, street trees in June: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'ny_leaf': pk.make_ramp(['#0E3A4C', '#146450', '#2C9048', '#6CBC44', '#BCDC54', '#F8F2A0']),
    # fern and moss: deep teal (0-1), moss shade (2-3), moss (4-5), bright fern (6-8), wet light (9-10)
    'ny_fern': pk.make_ramp(['#0C2C40', '#185044', '#36803C', '#78B03C', '#C4DC5C', '#F6F6AC']),
    # grass and vineyard rows: teal shade (0-2), grass (3-5), bright grass (6-7), sunlit (8-10)
    'ny_grass': pk.make_ramp(['#17465A', '#1E7054', '#42984A', '#86BE4A', '#D0DA62', '#FCF0A4']),
    # weathered wood and planks: violet-brown (0-2), brown (3-4), warm plank (5-6), pale plank (7-8), cream (9-10)
    'ny_wood': pk.make_ramp(['#281844', '#4E2E52', '#844E54', '#B87E5E', '#E8B880', '#FFECBE']),
    # black iron, fire escapes and rails: ink (0-2), blue-violet iron (3-5), worn edge (6-7), warm edge (8-10)
    'ny_iron': pk.make_ramp(['#0E0E2C', '#1E2048', '#363C6C', '#625E90', '#B08894', '#FFD49C']),
    # painted steel and boat hulls: navy (0-2), harbour blue (3-5), pale blue (6-7), warm edge (8-10)
    'ny_steel': pk.make_ramp(['#14204C', '#244678', '#3C72A4', '#78AACC', '#C8D8E6', '#FFF4DA']),
    # copper-green, statue and roofs: deep teal (0-2), verdigris shade (3-4), verdigris (5-6), mint (7-8), sunlit (9-10)
    'ny_copper': pk.make_ramp(['#143854', '#1E6474', '#389488', '#70C0A0', '#B8E2BA', '#FCF6CC']),
    # lamps and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ny_lamp': pk.make_ramp(['#301648', '#782C50', '#C85240', '#F8943C', '#FFD068', '#FFF6D0']),
    # pavement and walls under a lamp: night violet (0-2), plum (3-4), rose-brown (5-6), amber (7-8), cream (9-10)
    'ny_lamplit': pk.make_ramp(['#161640', '#36285C', '#6C3C64', '#B06454', '#F0A458', '#FFE4A4']),
    # wet night pavement: ink (0-2), night blue (3-4), violet sheen (5-6), rose sheen (7-8), lamp shine (9-10)
    'ny_wet': pk.make_ramp(['#0C1032', '#1A2254', '#34387C', '#68509A', '#C4788C', '#FFD08C']),
    # bread, pizza crust and baking: burnt plum (0-1), dark crust (2-3), crust (4-5), gold (6-7), pale crumb (8-10)
    'ny_crust': pk.make_ramp(['#4A1C34', '#8C3C2C', '#CC6C28', '#F0A038', '#FFD070', '#FFF2C4']),
    # tomato red: wine (0-1), deep red (2-3), tomato (4-6), orange-red light (7-8), shine (9-10)
    'ny_tomato': pk.make_ramp(['#4C1038', '#9A1C34', '#DC3028', '#FA5C34', '#FF9C64', '#FFE4C0']),
    # red barn boards: plum (0-2), barn shade (3-4), barn red (5-6), sunlit red (7-8), pale edge (9-10)
    'ny_barn': pk.make_ramp(['#361242', '#70203E', '#AC2E3A', '#D8503C', '#F4905C', '#FFD8A4']),
    # white paint: blue shade (0-2), lilac-blue (3-5), lilac-white (6), warm white (7-10)
    'ny_white': pk.make_ramp(['#4A5C9C', '#7C90C8', '#AEBCE2', '#DCD8E8', '#FCE8D4', '#FFFAE8']),
    # sail cloth: blue-violet shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), sunlit (9-10)
    'ny_sail': pk.make_ramp(['#6468A8', '#9C94CC', '#D0B8D8', '#F4D4CC', '#FFEACC', '#FFFCEC']),
    # pink and red flowers (geranium, rose): wine (0-2), crimson (3-4), geranium (5-6), pink (7-8), blush (9-10)
    'ny_geranium': pk.make_ramp(['#5C1448', '#A81C50', '#E83860', '#FF7488', '#FFB4B8', '#FFE8E0']),
    # violet flowers (lilac, petunia): deep violet (0-2), violet (3-5), lilac (6-7), pale (8-10)
    'ny_petunia': pk.make_ramp(['#3C2480', '#6C40B0', '#9C6CD4', '#C89CE8', '#E8C8F4', '#FFF0FA']),
    # yellow flowers (marigold, sunflower): russet (0-1), orange (2-4), marigold (5-6), yellow (7-8), pale (9-10)
    'ny_marigold': pk.make_ramp(['#8C3428', '#D8641C', '#FA961C', '#FFC42C', '#FFE468', '#FFF8C0']),
})
FINE = ('ny_sky', 'ny_sunset', 'ny_dusk')          # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.94, -0.34)                  # toward the sun: low on the left, beyond the bridge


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



# ---- what is alive. In every sprite the letters j k l m n o p q r s are steps 0 .. 9 of the sprite's own ramp.

def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)




# ---- the sky and the far city

def sky(T, stops, glow=None, ramp='ny_sky'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def cloud_bars(T, bars, ramp='ny_haze'):
    """Long level bars of cloud: (from column, to column, row of the underside, depth, step of the body). Level below, stepped above, tapering at both ends, the underside lit."""
    for i, (a, b, row, deep, step) in enumerate(bars):
        u = (XX - a) / (b - a)
        tall = np.maximum(1, np.round(deep * np.clip(np.sin(math.pi * np.clip(u, 0, 1)) * 1.5, 0, 1) * (0.55 + 0.75 * vn(XX, 0 * XX, 9.0, i))))
        on = (u >= 0) & (u <= 1) & (YY <= row) & (YY > row - tall)
        T.put(on, ramp, whole(step + 1.8 * (YY == row), 2))


def mist(T, puffs, ramp='ny_mist', lit=7.6, seed=0, share=0.9):
    """A low bank of mist laid as steps of its own ramp (never blended, so it cannot go grey): puffs (x, row, half width, half height), far ones first, pale on
    the crest and lilac below, with a ragged edge where every second pair of pixels lets the ground through."""
    for i, (cx, cy, rx, ry) in enumerate(puffs):
        wob = 1 + 0.5 * (vn(XX, 0 * XX, 5.0, seed + i) - 0.5)
        x, y = (XX - cx) / rx, (YY - cy) / (ry * wob)
        r = x * x + y * y
        on = (r <= 0.62) | ((r <= 1) & (vn(XX * 0.35, YY, 1.0, seed + 9 + i) < share * (1.6 - r)))
        T.put(on, ramp, whole(np.clip(lit - 2.2 * ease((y + 0.7) / 1.3), 0, 10), 2))


def skyline(T, blocks, foot, ramp='ny_haze', step=5.0, sun_x=None, edge=1.4):
    """A far city in haze, invented: (from column, width, rows tall, tone added), far ones first. One flat tone a block and a paler edge on the side toward the sun; no windows, no spires, no two
    neighbours alike. sun_x: blocks near that column melt into the glow."""
    for x, w, tall, tone in blocks:
        on = (XX >= x) & (XX < x + w) & (YY > foot - tall) & (YY <= foot)
        near = 0 if sun_x is None else 2.2 * np.exp(-((XX - sun_x) / 9.0) ** 2)
        T.put(on, ramp, whole(step + tone + near + edge * (XX < x + 1), 2))


# ---- the bridge

# a tall pointed arch seen a little from the left, by hand, its head only: s what lies beyond, g the sunlit inner wall on the right, G the same higher up, less bright. The last row repeats down to the deck
ARCH = {7: ['...s...', '..ssG..', '..ssG..', '.sssGg.', '.sssgg.', 'sssssgg'],
        4: ['.s..', '.sG.', '.sg.', 'sssg']}


def arch(x, wide, top, foot):
    """Two masks of one pointed arch of ARCH: what is open, and the inner wall with its tone (0 nothing, 1 lit, 2 less so)."""
    open_, wall = np.zeros((N, N), bool), np.zeros((N, N), int)
    for y in range(top, foot + 1):
        for i, ch in enumerate(ARCH[wide][min(y - top, len(ARCH[wide]) - 1)]):
            if 0 <= x + i < N:
                open_[y, x + i], wall[y, x + i] = ch == 's', ' gG'.index(ch) if ch in 'gG' else 0
    return open_, wall


def masonry(on, x0, top, wide=5, tall=3, seed=0, share=0.45):
    """Big clean blocks: steps to add to a wall's tone, 0 for most blocks and half a step up or down for a share of them; courses out of step, no joints drawn."""
    row = np.floor((YY - top) / tall)
    q = _hash(np.floor((XX - x0 + np.floor(wide / 2) * (row % 2)) / wide), row, seed)
    return np.where(q < share / 2, -0.5, np.where(q > 1 - share / 2, 0.5, 0.0)) * on


def stone_tower(T, P, ramp='ny_stone'):
    """A granite bridge tower with two pointed arches, its narrow side in the sun and its broad face in warm shade. P: side (first, last column), piers (the three of the broad face, each (first, last
    column, step)), top (the cornice's row), point (the row of the arches' points), deck (the row where they end), foot (its last row), wide (an arch's columns, a key of ARCH), lit (the sunny side's
    step), block (columns and rows of a block). Returns the mask of the open arches."""
    (c, d), piers, top, deck, foot = P['side'], P['piers'], P['top'], P['deck'], P['foot']
    a, b = piers[0][0], piers[-1][1]
    tall = (YY >= top) & (YY <= foot)
    low = np.where(YY > deck + 4, -0.5, 0) + np.where(YY > deck + 12, -0.5, 0)
    for i, (x0, x1, step) in enumerate(piers):             # each pier one tone, carried on over the arch to its right
        x2 = piers[i + 1][0] - 1 if i < 2 else x1
        T.put(tall & (XX >= x0) & (XX <= x2), ramp, step + low)
    T.put(tall & (XX >= a) & (XX <= b), ramp, np.maximum(0.5, T.step + masonry(tall, a, top + 3, *P['block'], seed=P['seed'])))
    T.put(tall & (XX >= c) & (XX <= d), ramp, P['lit'] + 1.6 * low + masonry(tall, c, top + 3, 9, P['block'][1], seed=5, share=0.6))
    T.put(tall & (XX == a), ramp, P['lit'] - 2.0 + 1.6 * low)                       # light that rounds the corner
    holes = np.zeros((N, N), bool)
    for x0, _, _ in piers[1:]:
        gap, wall = arch(x0 - P['wide'], P['wide'], P['point'], deck)
        T.put(wall == 1, ramp, P['lit'] - 0.4)
        T.put(wall == 2, ramp, P['lit'] - 1.8)
        holes |= gap
    # the cornice: a sunlit ledge a column wider than the wall, its shadow below
    for j, (over, s0, s1) in enumerate(((1, 9.4, 7.6), (1, 8.4, 6.0), (0, 6.6, 1.6))):
        T.put((XX >= c - over) & (XX <= b + over) & (YY == top + j), ramp, np.where(XX <= d, s0, s1))
    T.put((XX >= c - 1) & (XX <= b + 1) & (YY >= foot - 2) & (YY <= foot), ramp, np.where(XX <= d, 6.4, piers[1][2] - 1.0) - 0.5 * (YY == foot))     # the footing
    T.step[holes] = -1
    return holes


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


def cable(T, pts, ramp='ny_iron', step=3.0, lift=None, calm=-9):
    """A main cable along hand-laid points; lift: the steps a glint adds along it, a function of 0 (its first point) .. 1, fading out over the four rows below row `calm`; the glint is amber, since a pale one looks like a gap. Returns its pixels."""
    px = trace(pts)
    for i, (x, y) in enumerate(px):
        up = lift(i / len(px)) * min(1, max(0, (y - calm) / 4)) if lift else 0
        T.dot(x, y, 'ny_lamp' if up > 0.8 else ramp, step + up)
    return px


def hangers(T, px, columns, deck, ramp='ny_iron', step=5.5):
    """Upright hangers under a cable's pixels px at hand-set columns, down to the line `deck` (column, row), never crossing it or the cable."""
    for x in columns:
        top = max([y for q, y in px if q == x] or [99])
        for y in range(top + 1, int(round(float(np.interp(x, *zip(*deck)))))):
            T.dot(x, y, ramp, step)


# ---- the river

def river(T, top, bands, ramp='ny_harbour', seed=2):
    """Still water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


def water(T, top, foot, src, ramp='ny_harbour', squash=1.0, dim=0.8, base=4.6, seed=3, broken=True):
    """Still or slow water between two rows or lines (column, row), with the picture above mirrored in it along the water's own ramp, so that green and gold never turn khaki. src: the image
    above, already painted; dim: how much of the mirrored light is kept; base: the step of plain water. Rows slip in pairs, more toward us, where broken is True."""
    a = np.round(curve(top, XX)) if isinstance(top, (list, tuple)) else np.full((N, N), float(top))
    b = np.round(curve(foot, XX)) if isinstance(foot, (list, tuple)) else np.full((N, N), float(foot))
    on = (YY >= a) & (YY <= b)
    d = YY - a
    up = np.clip(a - 1 - d * squash, 0, N - 1).astype(int)
    slip = np.round(1.6 * np.clip(d / 12, 0, 1) * np.sin(np.floor(YY / 2) * 2.4 + seed)) if broken else 0
    col = np.clip(XX + slip, 0, N - 1).astype(int)
    g = (src @ np.array([0.299, 0.587, 0.114]))[up, col] / 255
    s = base + dim * 10 * (g - 0.5) + 0.7 * (vn(XX * 0.22, YY, 1.1, seed) - 0.5)
    T.put(on, ramp, whole(np.clip(s, 0.4, 9.6), 2))
    T.put(on & (d < 1), ramp, whole(np.clip(s - 1.4, 0.4, 9), 2))


def dashes(T, rows, p=0, ramp='ny_harbour'):
    """Level dashes of light lying still on water: rows of (row, [(first column, length), ...], step). Each row swells and dims by under a step once a loop, one row after the other."""
    for i, (y, marks, step) in enumerate(rows):
        lift = 0.9 * math.sin(2 * math.pi * p / BEATS + 1.9 * i)
        for x, long in marks:
            for q in range(x, x + long):
                T.dot(q, y, ramp, step + lift)


# ---- for the rest of the series: starting points, each shown once in the opener's ramp test. Draw your own where one of them is the subject.

def fall(T, p, top, foot, left, right, ramp='ny_foam', light=7.6, seed=0, run=16):
    """Falling water between two edges, each hand-laid (column, row) points from lip to foot: threads one pixel wide of unlike tones, each with its own phase in a run of `run` pixels, sliding 2 px a pose
    (run must divide 64). Blue toward the edges and the foot, the lip brightest; the right edge feathers."""
    a, b = (np.round(np.interp(YY, [r for _, r in e], [x for x, _ in e])) for e in (left, right))
    on = (YY >= top) & (YY <= foot) & (XX >= a) & (XX <= b - (_hash(0 * XX, np.floor(YY / 2), seed) > 0.6))
    u = (XX - a) / np.maximum(1, b - a)
    lane = XX - a
    phase = np.floor(_hash(lane, 0, seed) * run)
    wave = np.cos(2 * math.pi * ((YY - 2 * p + phase) % run) / run)
    s = light + 1.6 * (_hash(lane, 1, seed) - 0.5) + 0.9 * wave - 2.2 * np.abs(u - 0.4) - 1.2 * (YY - top) / max(1, foot - top) + 1.2 * (YY == top)
    T.put(on, ramp, whole(np.clip(s, 1, 9.6), 2))


def far_trees(T, line, tall, step=2.6, seed=0, gap=3.4, ramp='ny_leaf'):
    """A dark line of rounded far trees along a ground line (column, row): one joined mass, its humps unlike in height and width, lit a little on the sun's side."""
    rnd = np.random.RandomState(seed)
    x = line[0][0]
    while x <= line[-1][0]:
        h, w = tall * rnd.uniform(0.6, 1.1), gap * rnd.uniform(0.7, 1.2)
        f = float(np.interp(x, *zip(*line)))
        on = (np.hypot((XX - x) / w, (YY - f) / h) <= 1) & (YY <= np.round(np.interp(XX, *zip(*line)))) & (XX >= line[0][0] - 1) & (XX <= line[-1][0] + 1)
        T.put(on, ramp, whole(np.clip(step + 0.8 * np.sign(SUN[0]) * (XX - x) / w + 0.7 * (YY < f - 0.6 * h), 0.4, 8), 2))
        x += gap * rnd.uniform(0.6, 1.3)


def tree(T, x, foot, limbs, crowns, ramp='ny_leaf', step=4.6, seed=0):
    """One near street or park tree. limbs: lines of (x, row, width) points, the trunk first; crowns: (x, row, half width, half height), far ones first, laid by hand at unlike heights with sky between. Every crown is
    a ragged mass of 2 px leaf clumps, lit toward the sun; the whole tree is then shaded as one round form."""
    for path in limbs:
        _, d, w, _ = along([(x + a, foot + b, c) for a, b, c in path])
        T.put(np.abs(d) <= w / 2, 'ny_wood', whole(np.clip(3.4 - 1.6 * np.sign(d) * np.sign(SUN[0]) * (np.abs(d) > 0.2 * w), 1, 8)))
    left, right = min(c[0] - c[2] for c in crowns), max(c[0] + c[2] for c in crowns)
    for i, (a, b, rx, ry) in enumerate(crowns):
        ux, uy = (XX - x - a) / rx, (YY - foot - b) / ry
        on = np.hypot(ux, uy) < 0.82 + 0.7 * (vn(XX, YY, 1.7, seed + i) - 0.5)
        form = (XX - x - (left + right) / 2) / max(1, (right - left) / 2)
        s = step + 1.7 * (ux * SUN[0] + uy * SUN[1]) + 0.9 * form * SUN[0] + 2.2 * (vn(XX, YY, 1.5, seed + 40 + i) - 0.5)
        T.put(on, ramp, whole(np.clip(s, 0.8, 9)))


def boulders(T, rocks, ramp='ny_gorge', light=0.0):
    """Worn boulders, far ones first: (x, row of the middle, half width, half height, lean, step). Squarish rounded solids lit from the sun's side, one tone to a plane, with a slanting crack in
    the larger ones."""
    for i, (cx, cy, rx, ry, lean, step) in enumerate(rocks):
        x, y = (XX - cx - lean * (YY - cy)) / rx, (YY - cy) / ry
        r = np.abs(x) ** 2.8 + np.abs(y) ** 2.6
        on = r <= 0.94 + 0.14 * vn(XX, YY, 2.0, i)
        s = step + light + np.where(x * SUN[0] + y * SUN[1] * 1.6 > 0.42, 2.0, np.where(x * SUN[0] + y * SUN[1] > -0.12, 0.4, -1.8)) + 0.8 * (vn(XX, YY, 2.4, 40 + i) > 0.62)
        T.put(on, ramp, whole(np.clip(s, 0.4, 9.6)))
        if rx > 5:
            T.put(on & (np.abs(x - 0.2 - 0.4 * y) < 0.5 / rx) & (y > -0.75) & (y < 0.4), ramp, whole(np.clip(s - 2.2, 0.4, 9)))


def lamp(x, y, reach, up, flat=0.5):
    """The steps one lamp or floodlight adds round (x, y), for Tones.lay(lift=): bright for a fifth of its reach, then fading; flat: the pool's height over its width (1 on a wall, 0.4 on the ground).
    Lay it on ny_lamplit, ny_wet, ny_wood, ny_brick, ny_brownstone, ny_stone or ny_white, never on the sky or on the greens, which turn lime."""
    r = np.hypot((XX - x) / reach, (YY - y) / (reach * flat))
    return whole(up * (1 - ease((r - 0.2) / 0.8)), 2)


def brick_wall(T, x0, x1, top, foot, windows=(), ramp='ny_brick', step=4.0, seed=0, lit='ny_lamp'):
    """A brick front: a tone to each 4 x 2 px brick, courses shifted, no joints drawn; a stone course on top and a shaded foot. windows: (column, row, wide, tall, step of the light or None for a dark
    one); every one gets a pale sill, a shaded head and one slanting tone, never a cross of bars. Give them unlike sizes, heights and gaps, so that no two make eyes."""
    on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot)
    row = np.floor((YY - top) / 2)
    b = np.floor((XX + 2 * (row % 2)) / 4)
    T.put(on, ramp, whole(step + 1.5 * (_hash(b, row, seed) - 0.5) - 0.8 * np.clip((YY - foot + 5) / 5, 0, 1), 2))
    T.put(on & (YY < top + 1), 'ny_stone', step + 1.6)
    for x, y, w, h, s in windows:
        hole = (XX >= x) & (XX < x + w) & (YY >= y) & (YY < y + h)
        if s is None:
            T.put(hole, 'ny_iron', whole(1.6 + 1.4 * (XX - x + YY - y < 0.5 * (w + h) - 1)))
        else:
            T.put(hole, lit, whole(s - 1.2 * (YY == y) - 0.8 * (XX - x + y - YY > 0.4 * w)))
        T.put((XX >= x - 1) & (XX <= x + w) & (YY == y + h), 'ny_stone', step + 1.2)


# ---- what is alive, all drawn by hand

# a small stout tug heading right, plain red and cream: r hull red, R its lit rail, d hull in shade, c cream, C cream in shade, w glass, f funnel, F its lit side, b black, y brass mast
TUG = ['...........y.....',
       '...........y.....',
       '.........ccccc...',
       '.....bb..cwwwC...',
       '.....Ff..cwwwC...',
       '.....Ff.cccccCC..',
       '.b...Ff.ccccccC.b',
       'RRR.ccccccccccCRR',
       'rrRRRRRRRRRRRRRrr',
       '.rrrrrrrrrrrrrrr.',
       '.dddddddddddddd..']
TUG_INKS = dict(r=('ny_tomato', 3.4), R=('ny_tomato', 6.0), d=('ny_tomato', 1.2), c=('ny_white', 8.4), C=('ny_white', 4.4), w=('ny_iron', 2.4), f=('ny_tomato', 3.0), F=('ny_tomato', 6.4),
                b=('ny_iron', 1.0), y=('ny_iron', 3.0))

# early riders and a runner heading left, at three sizes: h helmet or hair, s skin, c coat, d coat in shade, t legs, k tyres, o light through the wheel
RIDER = {'near': [['...hh.....',
                   '..shh.....',
                   '...cccc...',
                   '..scccd...',
                   '..k.ttt...',
                   'jkj.t.jkj.',
                   'kokktkkok.',
                   'jkj...jkj.'],
                  ['...hh.....',
                   '..shh.....',
                   '...cccc...',
                   '..scccd...',
                   '..k..tt...',
                   'jkj..tjkj.',
                   'kokkktkok.',
                   'jkj...jkj.']],
         'mid': [['..h..', '.sc..', '..cc.', 'kt.tk'], ['..h..', '.sc..', '..cc.', 'k.ttk']],
         'far': [['h', 'c', 'k']] * 2}
RUNNER = {'near': [['..hh.',
                    '..sh.',
                    '.ccc.',
                    's.ccs',
                    '..tt.',
                    '.t..t',
                    '.t...'],
                   ['..hh.',
                    '..sh.',
                    '..cc.',
                    '..cs.',
                    '..tt.',
                    '..tt.',
                    '...t.']],
          'mid': [['.h.', '.c.', '.cs', '.tt', 't..'], ['.h.', '.c.', 'sc.', '.t.', '.t.']],
          'far': [['h', 'c', 't']] * 2}
LOOKS = [dict(h=('ny_marigold', 7.4), s=('ny_wood', 7.0), c=('ny_tomato', 4.6), d=('ny_tomato', 2.6), t=('ny_iron', 1.4), k=('ny_iron', 0.6), j=('ny_wood', 4.4), o=('ny_wood', 6.4)),
         dict(h=('ny_white', 8.0), s=('ny_wood', 5.4), c=('ny_copper', 5.4), d=('ny_copper', 3.0), t=('ny_iron', 1.4), k=('ny_iron', 0.6), j=('ny_wood', 4.4), o=('ny_wood', 6.4)),
         dict(h=('ny_iron', 0.8), s=('ny_wood', 7.4), c=('ny_marigold', 6.4), d=('ny_marigold', 3.4), t=('ny_steel', 2.0), k=('ny_iron', 0.6), j=('ny_wood', 4.4), o=('ny_wood', 6.4))]

# a gull wheeling, in four poses: w white, g grey of the wing, k dark wingtip
GULL = [['k......k', '.gw...g.', '..gwwg..', '...ww...'],
        ['.gw..wg.', 'k..gww.k', '....w...'],
        ['..gw.wg.', '.k.gww.k', 'k...w...'],
        ['.gw..wg.', 'k..gww.k', '....w...']]
GULL_INKS = dict(w=('ny_white', 8.6), g=('ny_white', 5.0), k=('ny_iron', 2.8))

# small plain people of today: h hair, s skin, c coat, d the coat's shade, t near leg, q far leg. Standing, walking, seen from behind, pointing
PEOPLE = {'stand': ['.hh', '.sh', '.cd', '.cd', '.cs', '.tq', '.tq', '.tq'],
          'walk': ['.hh.', '.sh.', '.cd.', 'scd.', '.cd.', '.tq.', '.t.q', 't..q'],
          'behind': ['hh', 'hh', 'dc', 'dc', 'dc', 'tq', 'tq', 'tq'],
          'far': ['h.', 's.', 'cd', 'cd', 'tq', 'tq']}
PEOPLE_INK = [dict(h='#3C2430', s='#D8946C', c='#3C88A0', d='#28587C', t='#2C3458', q='#444C70'), dict(h='#7C4630', s='#F0B48C', c='#D86848', d='#98404C', t='#3C4468', q='#54587C'),
              dict(h='#241C30', s='#8C5440', c='#E8C478', d='#B48454', t='#40344C', q='#5C4C60')]


def figure(im, rows, x, foot, ink, flip=False):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.5), (8, 1.75), (15, 4.0), (21, 6.0), (27, 8.0)], glow=(17, 27, 20, 1.8, 0.55), sun=(17.5, 25.6, 3.3), horizon=29,
        bars=[(-9, 13, 8, 1, 2.6), (-3, 19, 11, 1, 3.4), (6, 25, 16, 1, 5.0)],
        blocks=[(0, 3, 5, 0), (10, 3, 3, .5), (13, 4, 2, .5), (20, 3, 4, 0), (23, 4, 3, .5), (27, 4, 6, 0), (38, 3, 4, 0), (41, 4, 7, 0), (49, 3, 4, .5), (52, 5, 6, 0), (61, 3, 5, 0)],
        tower=dict(side=(30, 33), piers=((34, 38, 4.6), (46, 49, 4.0), (57, 61, 3.0)), top=3, point=10, deck=37, foot=57, wide=7, lit=8.2, block=(5, 4), seed=3),
        far=dict(side=(3, 3), piers=((4, 4), (6, 6), (8, 8)), top=20, deck=30, foot=33),
        cable=[(29, 5), (26, 12), (22.6, 18), (19, 23), (15.4, 26.4), (12.4, 26.4), (10, 23.6), (8, 20)], 
        walk=[(3, 30), (48, 36), (64, 38.4)], edge=[(3, 30.6), (38, 38), (64, 44.4)], under=[(3, 31.4), (38, 41.6), (64, 50)],
        hang=(13,), stays=((6, 9), (3, 19), (2, 19)),
        bands=[(30, 8.0), (32, 7.0), (35, 6.0), (39, 5.0), (43, 4.0), (49, 3.0), (57, 2.0)],
        path=[(31, [(13, 9)], 9.6), (33, [(12, 5), (19, 4)], 9.4), (35, [(14, 7)], 9.2), (37, [(11, 3), (17, 5)], 8.8), (39, [(13, 4), (20, 3)], 8.4), (42, [(15, 5)], 8)],
        tug=(6, 54), gulls=[(8, 13.6, 4, 1.5, 17), (15, 6.6, 4, 1.4, 0)]),
    False: dict(
        sky=[(0, 0.25), (5, 0.75), (14, 1.25), (22, 2.25), (28, 3.75), (34, 5.75), (39, 7.5)], glow=(22, 39, 22, 1.5, 0.45), sun=(22.5, 36.6, 3.3), horizon=40,
        bars=[(48, 70, 8, 1, 3.0), (-8, 11, 24, 1, 4.6), (10, 34, 29, 1, 6.0)],
        blocks=[(0, 3, 5, 0), (9, 3, 3, .5), (12, 4, 4, 0), (17, 3, 2, .5), (27, 4, 3, .5), (31, 3, 5, 0), (34, 5, 3, .5), (39, 3, 6, 0), (42, 5, 4, 0), (52, 3, 5, 0), (55, 4, 3, .5), (59, 4, 6, 0)],
        tower=dict(side=(47, 48), piers=((49, 51, 4.6), (56, 57, 4.0), (62, 63, 3.0)), top=14, point=19, deck=45, foot=60, wide=4, lit=8.2, block=(4, 4), seed=3),
        far=dict(side=(3, 3), piers=((4, 4), (6, 6), (8, 8)), top=31, deck=41, foot=44),
        cable=[(48, 15.6), (46.8, 20), (45.2, 25), (42.6, 29), (38.5, 33), (33, 36.3), (26, 38.4), (19, 38.8), (14, 37), (10.5, 34.4), (8, 31)],
        walk=[(3, 41), (56, 45.4), (64, 46.4)], edge=[(3, 41.6), (51, 47), (64, 50)], under=[(3, 42.4), (51, 50), (64, 54)],
        hang=(17, 21, 25, 29, 33, 37, 41), stays=(),
        bands=[(41, 7.0), (43, 6.0), (45, 4.5), (48, 3.5), (52, 2.5), (58, 1.5)],
        path=[(42, [(17, 10)], 9.6), (44, [(16, 6), (24, 4)], 9.4), (46, [(19, 7)], 9.0), (48, [(22, 5)], 8.6), (50, [(27, 3)], 8)],
        tug=(6, 58), gulls=[(29.6, 30, 1.6, 0.8, 4)]),
}
_STILL = {}


def far_tower(T, P):
    """The second tower across the river, pale in the haze: the same shape in three tones, its sunny side one column wide."""
    (c, d), piers, top, deck, foot = P['side'], P['piers'], P['top'], P['deck'], P['foot']
    b = piers[-1][1]
    T.put((XX >= c) & (XX <= b) & (YY >= top) & (YY <= foot), 'ny_haze', 3.0)
    for (x, _), (y, _) in zip(piers, piers[1:]):
        T.step[(XX > x) & (XX < y) & (YY >= top + 4) & (YY < deck)] = -1
    T.put((XX >= c) & (XX <= d) & (YY >= top) & (YY <= foot), 'ny_haze', 8.4)
    T.put((XX >= c) & (XX <= b) & (YY == top), 'ny_haze', np.where(XX <= d, 9, 6.0))


def lines(art):
    return tuple(np.round(np.interp(XX, *zip(*PLAN[art][k]))) for k in ('walk', 'edge', 'under'))


def deck(T, art, on):
    """The deck inside the mask `on`: planks of the walkway in the sun, a bright near edge, the truss under it in shade with a lighter lower chord."""
    walk, edge, under = lines(art)
    T.put(on & (YY >= walk) & (YY <= edge), 'ny_wood', np.where(YY == walk, 5.0, np.where(YY == edge, 9.0, np.where((YY - walk) / np.maximum(1, edge - walk) < 0.5, 6.0, 7.0))))
    T.put(on & (YY > edge) & (YY <= under), 'ny_iron', np.where((YY == under) & (under - edge > 2), 4.0, 2.0))


def still(art):
    """What never moves: (what lies behind the tug, the tower with open arches, the deck on this side of it)."""
    if art in _STILL:
        return _STILL[art]
    P, A = PLAN[art], Tones()
    sky(A, P['sky'], P['glow'])
    cloud_bars(A, P['bars'])
    x, y, r = P['sun']
    A.put(np.hypot(XX - x, YY - y) <= r, 'ny_sky', 10)
    skyline(A, P['blocks'], P['horizon'], sun_x=x)
    river(A, P['horizon'] + 1, P['bands'])
    F = Tones()
    far_tower(F, P['far'])
    over(A, F)
    W = P['tower']
    c, b, foot = W['side'][0], W['piers'][-1][1], W['foot']
    for y in range(foot + 1, N):                           # the tower in the water: gold under its side, plum under its face, the rows slipped in pairs
        d = y - foot
        slip = (0, 0, 1, 1, -1, -1, 1, 1)[d % 8]
        for x in range(c - 1, b + 2):
            lit = x <= W['side'][1]
            A.dot(x + slip, y, 'ny_harbour', (7.6 if lit else 1.8) - (0.2 if lit else 0) * d + (0 if d > 1 else -0.8))
    B, C = Tones(), Tones()
    stone_tower(B, W)
    front = W['piers'][0][1]
    deck(C, art, XX > front)
    _STILL[art] = A, B, C
    return _STILL[art]


def tug(T, art, p):
    """The tug crosses to the right, 2 px a pose, and goes behind the tower; its double comes in on the left and stands in its place when the loop ends. Its wake spreads behind it and fades with age."""
    x0, foot = PLAN[art]['tug']
    x = (x0 + 18 + 2 * p) % 64 - 18
    wide = len(TUG[0])
    for j, (row, step) in enumerate(((1, 0.6), (2, 2.2), (3, 1.6))):        # its broken reflection
        for i in range(wide - 2 * j):
            if row == 1 or (3 < i < 13 if row == 2 else i in (2, 3, 4, 5, 8, 9)):
                T.dot(x + j + i, foot + row, 'ny_harbour' if row == 1 else 'ny_tomato', step)
    for q in range(PLAN[art]['tower']['side'][0] - 1):                                # the wake: each column lights once as the stern passes and fades
        age = x + 1 - q
        for lap in (age, age + 64):
            if 0 <= lap < 22:
                for side, sink in ((0, 0.0), (1, 0.16)):
                    if (q + side * 2) % 5 < 5 - lap // 6:
                        T.dot(q, foot - 1 + side * 2 + sink * lap, 'ny_harbour', 9.0 - 0.16 * lap)
    T.sprite(TUG, x, foot, TUG_INKS)
    for i, (dx, dy) in enumerate(((0, 0), (1, 0), (-1, 1), (0, 1), (2, 1), (-3, 1))):  # the soft bow wave
        T.dot(x + wide - 1 + dx, foot + dy, 'ny_foam', 8.6 - 0.5 * i)


def people(art, p):
    """Who is on the walkway at pose p: (drawing, size, column, look, beyond the tower?). Everyone rides or runs toward the far shore: along the near deck, through the left arch, and on over the river,
    smaller. A lap is two loops long and each has a double half a lap away, so the loop closes."""
    out = []
    W = PLAN[art]['tower']
    for who, look, at, speed in ((RIDER, 0, 5, 2), (RUNNER, 2, 23, 1), (RIDER, 1, -6, 2)):
        for q in ((p + at) % 64, (p + at + 32) % 64):
            x = N - speed * q
            pose = q % 2
            if x > W['piers'][0][0] - 12:
                out.append((who['near'][pose], x, look, False))
            else:
                t = q - (N - W['piers'][0][0] + 12) / speed - 1
                left = 64 - (N - W['piers'][0][0] + 12) / speed - 1
                u = t / left
                x = W['side'][0] - 1 - (W['side'][0] - 11) * (1 - (1 - u) ** 1.6)
                if t >= 0:
                    out.append((who['mid' if u < 0.42 else 'far'][int(t) // 2 % 2], int(round(x)), look, True))
    return out


def frame_at(p, art):
    P = PLAN[art]
    A, B, C = still(art)
    T = Tones()
    over(T, A)
    dashes(T, P['path'], p)
    boat = Tones()
    tug(boat, art, p)
    over(T, boat, (XX < P['tower']['side'][0]) | (YY < P['tower']['foot']))      # it passes behind the tower
    walk, edge, _ = lines(art)
    W = P['tower']
    deck(T, art, (XX < W['side'][0]) & (XX > P['far']['piers'][-1][1]))
    for rows, y0 in P['stays']:                            # the fan of stays from the tower's top, one column out every so many rows, each drawn only where it stands clear of the next one
        for y in range(y0, int(round(float(np.interp(W['side'][0] - (y0 - W['top']) / rows, *zip(*P['walk']))))) + 2):
            x = W['side'][0] - 1 - (y - W['top'] - 4) // rows
            if y < walk[y, x]:
                T.dot(x, y, 'ny_haze', 2.0)
    glint = (p - 3) / 24
    px = cable(T, P['cable'], step=2.4, lift=lambda u: 5.0 * np.exp(-(((1 - u) * 1.25 - 0.3 - glint) / 0.09) ** 2) if 0 <= glint <= 1 else 0, calm=-9 if art else 28)
    hangers(T, px, P['hang'], P['walk'], 'ny_haze', 2.0)
    crowd = people(art, p)
    for rows, x, look, far in crowd:
        if far:
            T.sprite(rows, x, int(round(float(np.interp(x + 1, *zip(*P['walk']))))) + (1 if len(rows) > 3 else 0), LOOKS[look])
    over(T, B)
    over(T, C)
    D = Tones()
    for rows, x, look, far in crowd:
        if not far:
            D.sprite(rows, x, int(round(float(np.interp(x + 4, *zip(*P['walk']))))) + 2, LOOKS[look])
    over(T, D, XX > W['piers'][0][1])
    for x, y, rx, ry, at in P['gulls']:
        a = 2 * math.pi * (p + at) / BEATS
        T.sprite(GULL[(p + at) // 2 % 4], int(round(x + rx * math.cos(a))) - 3, int(round(y + ry * math.sin(a))) + 2, GULL_INKS, flip=math.sin(a) > 0)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bridge')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}),
                        (TEXT_DARK, {n: range(round(v * 10) + 1) for n, v in SAFE_DARK.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.6
    skies = {'sunrise': [(y, pk.shade('ny_sky', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
