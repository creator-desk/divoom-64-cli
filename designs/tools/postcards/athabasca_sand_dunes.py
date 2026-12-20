"""athabasca-sand-dunes: great pale dunes run down to the cold blue water of Lake Athabasca, dark spruce half buried in the sand, a canoe pulled up on the beach and two small walkers leaving footprints; Saskatchewan's
place of the week on a 64x64 LED panel.

The picture. A clear, cool September day on the south shore of Lake Athabasca, in the far north of Saskatchewan. The lake runs to a low blue far shore under a very large sky, with one modest cumulus over the water. On
the right a great dune of pale sand sweeps down to the lake: its long flank, lit from the left, rises from a concave foot at the water through a soft shoulder to its summit at the panel's edge, and a sharp crest divides it from the
slip face in violet-rose shade. Spruce stand half buried in its lower flank, only their dark narrow tops showing above the sand. A red canoe is pulled up on the beach along the water, side on, its high bow toward the dune and its
low stern away from it. Two walkers in plain modern clothes stroll along the dry beach in front of it, leaving footprints, and pass behind a near shoulder of sand.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The walkers keep walking: they come in from the left and walk behind the near shoulder; each walks into the place of the one ahead, so the
two looks alternate and the loop has no seam. Each print is pressed dark as a foot leaves it and slowly fills with blown sand. Sand smokes off the summit's crest down the slip face, ripples slide along the lake and a
gull circles once over the water.

The face. The lake and the dune lie low, the dune climbs only in the right column, and the clock has plain sky. Nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m). We stand on a dune about 7 m above the beach, so a point on the beach lies (px a metre) x 7 rows below the lake's horizon. Art: horizon 28; the walkers' feet are 30 rows down, 4.3 px a
metre, so they are 7 px; the canoe's keel touches the sand 22 rows down, 3.1 px a metre, so the 5 m canoe is 16 px (17 with its raised bow); the spruce stand 9 to 14 rows down, 1.3 to 2 px a metre, so the 4.5 to 8 m
they show above the sand come to 8 to 14 px; the gull (1.3 m across) is 8 px, about 11 m from us and 6 m over the shore. The face keeps the same sprites with the eye at 6.3 m: horizon 36, the walkers 26 rows
down (7 px, exact), the canoe 19 rows down (3.0 px a metre: 15 px would be exact, it is drawn 17), the spruce 6 to 10 px."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'athabasca-sand-dunes'
FRAMES, SPEED = 48, 200
META = {"title": "Athabasca Sand Dunes", "category": "nature",
        "description": "Great pale sand dunes run down to the cold blue water of Lake Athabasca in northern Saskatchewan, half burying the spruce, while two walkers stroll past a canoe pulled up on the beach. "
                       "#saskatchewan #dunes #pixelart"}
# the series' dark pair, for pale skies: a clock in deep prairie blue and a date in saskatoon-berry wine
TEXT = ('#0A2252', '#5C1236')
# the series' light pair, for dusk and night: a clock in cream and a date in wheat gold
TEXT_LIGHT = ('#FFF6E0', '#FFD47A')
# the lowest step of each ramp safe behind TEXT, and the highest safe behind TEXT_LIGHT (4.55:1 or more); None: no step is
SAFE = {
    'sk_day': 4.9, 'sk_evening': 2.4, 'sk_dusk': 6.4, 'sk_blue': 7.1, 'sk_night': 7.6, 'sk_cumulus': 3.4, 'sk_wheat': 3.8, 'sk_grass': 4.5, 'sk_aspen': 3.8, 'sk_spruce': 7.4, 'sk_sand': 3.2, 'sk_clay': 4.1,
    'sk_lake': 5.3, 'sk_haze': 3.3, 'sk_gravel': 4.2, 'sk_steel': 7.5, 'sk_hopper': 4.4, 'sk_boxcar': 6.9, 'sk_red': 7.2, 'sk_white': 1.7, 'sk_timber': 5.6, 'sk_lamp': 5.3, 'sk_orange': 4.9, 'sk_yellow': 3.0,
    'sk_teal': 4.2, 'sk_denim': 5.7, 'sk_plum': 5.9, 'sk_skin': 5.5, 'sk_fur': 6.8}
SAFE_LIGHT = {
    'sk_day': 1.2, 'sk_evening': None, 'sk_dusk': 3.5, 'sk_blue': 3.8, 'sk_night': 5.7, 'sk_cumulus': 0.6, 'sk_wheat': 1.4, 'sk_grass': 1.3, 'sk_aspen': 1.5, 'sk_spruce': 4.6, 'sk_sand': 0.9, 'sk_clay': 1.3,
    'sk_lake': 2.5, 'sk_haze': 0.0, 'sk_gravel': 1.6, 'sk_steel': 5.3, 'sk_hopper': 2.0, 'sk_boxcar': 4.2, 'sk_red': 3.8, 'sk_white': None, 'sk_timber': 2.9, 'sk_lamp': 3.3, 'sk_orange': 2.3, 'sk_yellow': 1.0,
    'sk_teal': 1.8, 'sk_denim': 3.1, 'sk_plum': 3.5, 'sk_skin': 3.2, 'sk_fur': 4.4}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # ---- skies and clouds
    # clear prairie day: deep blue (0-1), blue (2-3), azure (4-5), pale blue (6-7), pearl (8), warm haze at the horizon (9-10)
    'sk_day': pk.make_ramp(['#1A46A8', '#2A66C6', '#4A8ADC', '#82B2EA', '#C4DAEE', '#FFE8C8']),
    # golden evening: blue (0-1), periwinkle (2-3), rose (4-5), peach (6-7), gold (8-9), pale gold (10)
    'sk_evening': pk.make_ramp(['#4A70C8', '#8C8ED6', '#D898BE', '#FFB080', '#FFCC64', '#FFF0B0']),
    # peach-to-violet dusk: indigo (0-1), violet (2-3), mauve (4-5), rose (6-7), peach (8-9), pale peach (10)
    'sk_dusk': pk.make_ramp(['#1E1E5C', '#4C3488', '#8E4E9C', '#D86E94', '#FFA486', '#FFDCB4']),
    # blue hour: night blue (0-1), royal blue (2-3), violet blue (4-5), lilac (6-7), lilac rose (8-9), peach (10)
    'sk_blue': pk.make_ramp(['#0C1A4E', '#183C90', '#3E5CB8', '#7C80CC', '#C49ACA', '#FFC6A6']),
    # night with a full moon: ink (0-1), deep blue (2-3), moonlit blue (4-5), blue (6-7), silver blue (8-9), moon cream (10)
    'sk_night': pk.make_ramp(['#060C2C', '#0E2052', '#1E3C7C', '#3C64A8', '#8CA8D4', '#FFF6DC']),
    # towering cumulus: blue violet shade (0-1), lilac (2-3), pale lilac (4-5), rose pearl (6-7), cream (8-9), white gold (10)
    'sk_cumulus': pk.make_ramp(['#464C8E', '#7676A8', '#A8A4C4', '#D8C8D0', '#FFE4CC', '#FFF8EA']),
    # ---- land
    # ripe wheat and stubble gold: plum (0-1), copper (2-3), amber (4-5), gold (6-7), straw (8-9), pale straw (10)
    'sk_wheat': pk.make_ramp(['#5A2E50', '#9C5844', '#D48E40', '#F2BC52', '#FCDC8C', '#FFF4CE']),
    # prairie grass, ditches and verges: teal shade (0-1), green (2-3), sage (4-5), olive straw (6-7), straw (8-9), pale (10)
    'sk_grass': pk.make_ramp(['#1E4E5A', '#3E7650', '#7E9A5A', '#BCB46A', '#E6D490', '#FFF2C4']),
    # aspen gold: plum brown shade (0-1), olive (2-3), amber (4-5), gold (6-7), lemon (8-9), pale (10)
    'sk_aspen': pk.make_ramp(['#463650', '#6E6A3C', '#C49A2E', '#F2C830', '#FFE66A', '#FFF8C4']),
    # spruce: ink (0-1), blue green (2-3), spruce (4-5), green (6-7), pale needles (8-9), sunlit (10)
    'sk_spruce': pk.make_ramp(['#081A36', '#0E3A4A', '#1C5E52', '#3A8664', '#80B484', '#CCE6AA']),
    # dune sand: violet shade (0-1), rose (2-3), tan rose (4-5), gold sand (6-7), pale (8-9), cream (10)
    'sk_sand': pk.make_ramp(['#4A3C74', '#9C6E8E', '#D49E92', '#F2C894', '#FFE6BE', '#FFF8E4']),
    # pale badlands clay: violet (0-1), mauve (2-3), rose tan (4-5), buff (6-7), cream (8-9), pale (10)
    'sk_clay': pk.make_ramp(['#463C6C', '#7E6488', '#B48E92', '#DEBC9E', '#F6DEBE', '#FFF6E2']),
    # prairie lake blue: deep blue (0-1), blue (2-3), lake blue (4-5), sky blue (6-7), silver (8-9), shine (10)
    'sk_lake': pk.make_ramp(['#0E2E6A', '#1C5498', '#3C80C0', '#78AED8', '#BCD6E8', '#FFF6E4']),
    # far land and shelterbelts in haze: blue (0-1), hazy blue (2-3), lilac (4-5), lilac rose (6-7), peach (8-9), pale (10)
    'sk_haze': pk.make_ramp(['#3E5C9A', '#6C84B8', '#9EA2C8', '#C8B4C6', '#EEC8B8', '#FFE4CC']),
    # gravel roads and ballast: violet shade (0-1), mauve grey (2-3), taupe (4-5), sand grey (6-7), pale (8-9), sunlit (10)
    'sk_gravel': pk.make_ramp(['#3C3460', '#6C6282', '#A0928E', '#C8B8A2', '#E8D8BC', '#FFF2D8']),
    # ---- what people build
    # steel, rails, wheels, tyres: ink (0-1), blue black (2-3), slate (4-5), blue grey (6-7), sheen (8-9), pale (10)
    'sk_steel': pk.make_ramp(['#0A0C22', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    # silver grain car, steel bins: indigo (0-1), slate violet (2-3), grey blue (4-5), silver (6-7), pale silver (8-9), bright (10)
    'sk_hopper': pk.make_ramp(['#2C2E5A', '#545A86', '#8890AE', '#B8BCC8', '#DEDCD8', '#FFF8EC']),
    # oxide freight car: ink plum (0-1), brown (2-3), oxide (4-5), dusty oxide (6-7), peach (8-9), pale (10)
    'sk_boxcar': pk.make_ramp(['#2A1436', '#5A2A3A', '#8E4436', '#BA6E50', '#E4A684', '#FFDCC0']),
    # red: barn paint, a lamp's lens, red cloth: plum (0-1), deep red (2-3), red (4-5), bright red (6-7), coral (8-9), pale (10)
    'sk_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    # white paint: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-7), warm white (8-9), white (10)
    'sk_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    # weathered wood, posts, crossing planks: ink violet (0-1), slate (2-3), mauve silver (4-5), warm silver (6-7), silver straw (8-9), sunlit (10)
    'sk_timber': pk.make_ramp(['#24204A', '#4C4470', '#7E7090', '#B09C9C', '#DCC6AE', '#FFF0D4']),
    # lamps, headlamps, lit windows: night violet (0-1), plum (2-3), brick rose (4-5), orange (6-7), honey (8-9), cream (10)
    'sk_lamp': pk.make_ramp(['#1A1E58', '#5A2A66', '#B84E50', '#FF963E', '#FFD06C', '#FFF8D8']),
    # ---- cloth, people and animals
    # orange cloth: wine (0-1), red (2-3), orange (4-5), apricot (6-7), pale apricot (8-9), pale (10)
    'sk_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    # yellow cloth and paint: plum brown (0-1), amber (2-3), yellow (4-5), sun (6-7), butter (8-9), pale (10)
    'sk_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    # aqua cloth: navy teal (0-1), teal (2-3), aqua (4-5), pale aqua (6-7), mint (8-9), shine (10)
    'sk_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky (6-7), pale (8-9), white (10)
    'sk_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-9), white (10)
    'sk_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'sk_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # fur, hair, bark, dark animals: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'sk_fur': pk.make_ramp(['#1C1030', '#4A2636', '#804438', '#B87048', '#EAAE78', '#FFEACC']),
})
FINE = ('sk_day', 'sk_evening', 'sk_dusk', 'sk_blue', 'sk_night')                    # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.80, -0.60)                  # toward the sun on the panel (right, down): on the left and a little high, off the panel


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


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- sky and clouds

def sky(T, stops, glow=None, ramp='sk_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or the moon."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cumulus(T, lobes, base, light=0.0, ramp='sk_cumulus', on=None, seed=3):
    """A towering cumulus. lobes: hand-laid (column, row, radius across, radius up, step), few, large and unlike, painted far to near; each is its own ball shaded in five flat tones round its brow at the upper left,
    with a slightly knobbed edge, and `step` lowers the lobes away from the sun. No deep clefts on the sunny side: short dark ones make a brain. The last rows above `base` fall into a flat violet shade with a ragged
    end, cut level on `base`. on: where it may lie (a mask), so that it never covers the clock on a face."""
    k = T.index(ramp)
    cloud = np.zeros((N, N), bool)
    for i, (x, y, a, b, step) in enumerate(lobes):
        u, v = (XX - x) / a, (YY - y) / b
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.07 * np.sin(5 * turn + 1.7 * i + seed) - 0.05 * np.sin(9 * turn + 2.9 * i)
        face = np.hypot(u + 0.42, v + 0.60)
        tone = np.select([face < 0.48, face < 0.82, face < 1.12, face < 1.42], [2.0, 1.0, -0.5, -2.0], -2.5)
        here = (d < 1) & (YY <= base)
        if on is not None:
            here &= on
        T.put(here, ramp, whole(np.clip(step + tone + light, 0.5, 9.6), 2))
        cloud |= here
    first = base - 2 - np.round(1.6 * vn(XX, 0 * XX, 6.0, seed + 12))
    shade_ = cloud & (YY >= first)
    T.step = np.where(shade_, np.where(YY == first, 3.0, 2.0) + light, T.step)
    T.name = np.where(shade_, k, T.name)


# ---- the land

def haze_line(T, row, bumps, ramp='sk_haze', step=4.0, seed=4):
    """The far horizon: a level hazy line on `row`, with far shelterbelts as low soft bumps (column from, column to, height)."""
    T.put((YY >= row) & (YY <= row + 1), ramp, step + 0.5 * (YY - row))
    for a, b, h in bumps:
        top = row - h * np.sin(np.clip((XX - a) / (b - a), 0, 1) * np.pi) ** 0.6 - 0.8 * (vn(XX, 0 * XX, 1.6, seed) - 0.5)
        T.put((XX >= a) & (XX <= b) & (YY >= np.round(top)) & (YY < row), ramp, step - 1.0 + 0.5 * (YY - row + h))



def spruce_top(T, x, sand, show, slope, full=None, sun=-1, light=0.0, seed=0, wide=None, ramp='sk_spruce'):
    """A spruce half buried in a dune: only its top stands above the sand, whose surface crosses the stem on row `sand` and climbs `slope` rows a column with the dune (negative: rising to the right), so the
    uphill boughs are swallowed sooner than the downhill ones. Drooping boughs on alternate sides at unlike heights round the stem (the opener's spruce, with the lower half and the trunk under the sand), lit
    toward the sun; `show` is the rows above the sand at the stem."""
    full = full or int(round(show * 1.9))
    wide = wide or max(3.0, full * 0.36)
    was = T.step.copy(), T.name.copy()
    for j in range(show + 4):
        y = sand - show + 1 + j
        u = (j + 1) / full
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                T.dot(x + side * q, y, ramp, whole(3.4 + (1.6 if side == sun else -1.0) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + light, 1))
    under = YY > sand + slope * (XX - x)
    T.step, T.name = np.where(under, was[0], T.step), np.where(under, was[1], T.name)
    for i in range(1, int(show * 0.7) + 1):                              # its shadow on the sand, away from the sun along the slope, thinning
        for dy in ((0, 1) if i < show * 0.4 else (0,)):
            c, r = x + 1 + i, int(np.floor(sand + slope * (1 + i) + 0.5)) + dy
            if 0 <= c < N and 0 <= r < N and T.name[r, c] == T.index('sk_sand'):
                T.step[r, c] = max(0.0, T.step[r, c] - 1.0)


def great_dune(T, top, ridge, x0, lit=7.0, shade=1.8, folds=(), seed=7):
    """The great dune: `top` its outline against the lake and the sky through (column, row) points, from its concave foot at the water to the summit and off the panel; `ridge` its sharp crest through (row,
    column) points from the summit down toward us. Left of the crest the long flank faces the sun, brightest near the crest and in one smooth gradient away from it, with soft slanting ripples; a 1 px pale lip
    runs along the crest; folds: long soft troughs down the flank through (row, column) points; right of it the slip face lies in violet-rose shade, a little lighter further from the crest. Returns the dune's mask and the crest's column on every row."""
    xs = [p[0] for p in top]
    out = curve(top, np.clip(XX, xs[0], xs[-1]))
    on = (XX >= xs[0]) & (YY >= np.round(out))
    rows_ = [p[0] for p in ridge]
    cx = curve(ridge, np.clip(YY, rows_[0], rows_[-1]))
    down = np.clip((YY - out) / 26, 0, 1)
    rip = 0.6 * (np.mod(YY - 0.26 * XX + 2.2 * vn(XX, YY, 5.0, seed), 3.2) < 0.85)
    face = lit - 1.6 * np.clip((cx - XX) / 26, 0, 1) - 0.7 * down - rip * (0.4 + 0.6 * down)
    lee = shade + 0.9 * np.clip((XX - cx) / 9, 0, 1) + 0.5 * down - 0.4 * (vn(XX * 0.7, YY * 1.6, 3.0, seed + 2) > 0.62)
    for fold in folds:                                                  # a long soft fold down the flank: a shaded trough with its lit lip on the sun's side
        fr = [q[0] for q in fold]
        fx = curve(fold, np.clip(YY, fr[0], fr[-1]))
        along_ = (YY >= fr[0]) & (YY <= fr[-1])
        face = face - along_ * (1.3 * np.exp(-((XX - fx - 1.5) / 2.2) ** 2) - 0.5 * np.exp(-((XX - fx + 1.0) / 1.0) ** 2))
    s = np.where(XX < cx, face, lee)
    s = np.where((XX >= cx - 1) & (XX < cx), lit + 1.0, s)
    T.put(on, 'sk_sand', whole(s, 2))
    return on, cx


def far_shore(T, row, x1, bumps, step=1.4, seed=4):
    """The far north shore of the lake: a low blue band of forest on the horizon from the left edge to column x1, with the low granite hills behind it as soft bumps (column from, column to, height)."""
    T.put((YY == row) & (XX <= x1), 'sk_haze', step)
    T.put((YY == row - 1) & (XX <= x1 - 2) & (vn(XX, 0 * XX, 2.0, seed) > 0.32), 'sk_haze', step + 0.5)
    for a, b, h in bumps:
        top = row - 1 - h * np.sin(np.clip((XX - a) / (b - a), 0, 1) * np.pi) ** 0.7
        T.put((XX >= a) & (XX <= b) & (YY >= np.round(top)) & (YY < row - 1), 'sk_haze', step + 1.0)


def water(T, top, bottom, far, near, ripples, p):
    """The lake from the row `top` to `bottom`: cold blue, silver far off and deep blue near us, one smooth ramp. ripples: long soft bars (row, first column, length, lift, period), each sliding right by one
    pixel a pose and repeating every `period` columns, so that it is where it began after BEATS poses; a bar's end pixels are softer."""
    q = np.clip((YY - top) / max(1, bottom - top), 0, 1)
    s = far + (near - far) * q ** 0.8
    on = (YY >= top) & (YY <= bottom)
    T.put(on, 'sk_lake', whole(s, 2))
    for row, a, n, up, per in ripples:
        for i in range(n):
            x = (a + i + p * per // BEATS) % per
            for k in range(0, N, per):
                c = x + k
                if 0 <= c < N:
                    soft = 0.5 if i in (0, n - 1) else 1.0
                    T.dot(c, row, 'sk_lake', whole(T.step[row, c] + up * soft, 2) if T.name[row, c] == T.index('sk_lake') else T.step[row, c])


def beach(T, water_row, x1, light=0.0, seed=12):
    """The beach under the lake from the row `water_row`: a broken foam line on the water's edge, two rows of damp sand that mirror a little of the sky, then dry sand with low ripples."""
    T.put((YY == water_row) & (XX <= x1) & (vn(XX * 1.4, 0 * XX, 1.2, seed) > 0.30), 'sk_lake', 8.4)
    T.put((YY >= water_row + 1) & (YY <= water_row + 2) & (XX <= x1), 'sk_sand', whole(4.4 + 0.6 * (YY == water_row + 2) + light, 2))
    dry = (YY >= water_row + 3) & (XX <= x1)
    rip = 0.5 * (np.mod(YY + 0.18 * XX + 2.0 * vn(XX, YY, 5.0, seed), 3.0) < 0.8)
    T.put(dry, 'sk_sand', whole(6.4 - rip - 0.6 * np.clip((YY - water_row - 3) / 12, 0, 1) + light, 2))


def shoulder(T, pts, light=0.0, seed=9):
    """A near shoulder of sand in the corner: its crest through (column, row) points, lit along the crest on the sun's side and turning into shade toward the right and down."""
    xs = [p[0] for p in pts]
    out = curve(pts, np.clip(XX, xs[0], xs[-1]))
    on = (XX >= xs[0]) & (YY >= np.round(out))
    turn = np.clip((XX - xs[0]) / (xs[-1] - xs[0]), 0, 1)
    s = 6.6 - 3.4 * turn ** 1.3 - 0.8 * np.clip((YY - out) / 10, 0, 1) - 0.4 * (vn(XX, YY * 1.5, 3.0, seed) > 0.66)
    s = np.where(YY == np.round(out), s + 1.0, s)
    T.put(on, 'sk_sand', whole(s + light, 2))
    return on


# ---- the canoe, the walkers and the gull

# a canoe pulled up on the beach, side on: the high bow on the right, the low stern on the left toward the water, the near rail bright, one dark row of its inside, two rows of hull and its shadow on the sand; no name
CANOE = ['................a',
         '..............aar',
         'a...........arrrh',
         'riiiiiiiiiiirhhhh',
         'hhhhhhhhhhhhhhhhd',
         '.ddddddddddddddd.',
         '..ooooooooooooo..']
CANOE_INK = dict(a=('sk_red', 6.6), r=('sk_red', 7.6), i=('sk_red', 1.4), h=('sk_red', 4.6), d=('sk_red', 2.8), o=('sk_sand', 3.4))

# a walker from the side, 7 rows, facing right: hair, a lit cheek, a coloured jacket two rows deep with a small pack, trousers, shoes; two strides and a passing pose
WALK = {'stride': ['.hh.',
                   '.hsy',
                   'pcc.',
                   'pcdz',
                   '.tq.',
                   't..q',
                   'u..u'],
        'pass': ['.hh.',
                 '.hsy',
                 'pcc.',
                 'pcd.',
                 '.zq.',
                 '.tq.',
                 '.uu.']}
LOOKS = [dict(h=('sk_fur', 1.4), s=('sk_skin', 7.0), y=('sk_skin', 5.8), z=('sk_skin', 6.4), c=('sk_teal', 5.4), d=('sk_teal', 3.4), p=('sk_orange', 4.4), t=('sk_denim', 2.2), q=('sk_denim', 1.4),
              u=('sk_steel', 1.2)),
         dict(h=('sk_fur', 3.2), s=('sk_skin', 4.6), y=('sk_skin', 3.6), z=('sk_skin', 4.2), c=('sk_yellow', 6.0), d=('sk_yellow', 3.6), p=('sk_denim', 3.0), t=('sk_steel', 3.6), q=('sk_steel', 2.4),
              u=('sk_steel', 1.0))]

# a gull circling, seen from the side and a little below: a long near wing trailing back to a grey tip, the far wing raised behind the shoulder (or nearly level), a small body, a white head and a yellow bill
GULL = {'glide': ['....wwk.',
                  '...ww...',
                  'kwwbbey.'],
        'level': ['......kw',
                  'kwww.ww.',
                  '..wwbbey']}
GULL_INK = dict(w=('sk_white', 8.0), k=('sk_steel', 6.2), b=('sk_white', 5.8), e=('sk_white', 9.0), y=('sk_yellow', 6.6))


def walkers(P, p):
    """Where each walker is at pose p: (column, look, pose). They walk right along the beach, LAP columns a loop, SPACE apart, coming in from the left edge and passing behind the near shoulder; with two looks
    and the line walking two places a loop, each look is back in its place after BEATS poses."""
    lap, first = P['lap'], P['enter']
    space = lap // 2
    out = []
    for i in range(-2, 4):
        out.append((first + p * lap // BEATS + i * space, i % 2, 'stride' if p % 2 == 0 else 'pass'))
    return out


def prints(T, P, p):
    """Footprints along the walkers' line: one every 3 columns on two rows by turns (left and right foot), pressed dark as a walker's foot leaves it and filling with blown sand as it ages, so each print fades
    over the half loop until the next walker presses it again."""
    lap, foot = P['lap'], P['foot']
    space = lap // 2
    lead = P['enter'] + p * lap / BEATS
    for c in range(0, N):
        if (c % 3) != 0:
            continue
        behind = (lead + 1 - c) % space                                   # columns of walking since the last walker's back foot left this print
        row = foot + (1 if (c // 3) % 2 else 0)
        if T.name[row, c] != T.index('sk_sand') or T.step[row, c] < 5.0:
            continue
        fresh = 1.0 - behind / space
        T.dot(c, row, 'sk_sand', whole(T.step[row, c] - 3.2 * fresh, 2))


def gull_at(P, p):
    cx, cy, rx, ry = P['gull']
    a = 2 * np.pi * p / BEATS
    x, y = cx + rx * np.cos(a), cy + ry * np.sin(a)
    going_right = np.sin(a) < 0                                            # the near half of the circle is the lower one
    pose = 'level' if (p // 4) % 4 == 3 else 'glide'
    return int(np.floor(x + 0.5)), int(np.floor(y + 0.5)), pose, not going_right


LIFE = 8                              # poses a puff of blown sand lives; BEATS is a whole number of lives


def blown(T, P, p, still=None):
    """Sand smoking over the crest: puffs leave the sharp crest at a few hand-set rows (row, first pose), each every LIFE poses, and drift down the slip face with the wind (to the right and a little down),
    swelling and thinning as they go. Each lifts the slip face's shade along the sand's own ramp (so it never greys), most where it is thickest. A puff born at pose LIFE - k is the one shown at pose -k,
    so the loop has no seam. still: where nothing may change (the face's clock)."""
    rows_ = [q[0] for q in P['ridge']]
    lift = np.zeros((N, N))
    for row, first in P['blow']:
        x0 = float(curve(P['ridge'], np.clip(np.array([float(row)]), rows_[0], rows_[-1]))[0])
        for born in range(-LIFE, BEATS + LIFE, LIFE):
            age = p - born - first
            if not 0 <= age < LIFE:
                continue
            x, y, r = x0 + 1.0 + 1.3 * age, row + 0.45 * age, 1.1 + 0.28 * age
            lift += 3.4 * (1 - age / LIFE) ** 0.8 * np.exp(-((XX - x) / (1.5 * r)) ** 2 - ((YY - y) / r) ** 2)
    rows_x = curve(P['ridge'], np.clip(YY, rows_[0], rows_[-1]))
    here = (T.name == T.index('sk_sand')) & (XX >= rows_x) & (lift > 0.25)
    if still is not None:
        here &= ~still
    T.step = np.where(here, np.clip(T.step + whole(np.minimum(lift, 3.6), 2), 0, 6.2), T.step)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.0), (10, 1.25), (20, 2.5), (27, 4.25)],
        cloud=(((-3, 19, 8, 6, 6.2), (6, 13, 8, 8, 7.4), (15, 17, 7, 6, 6.8), (23, 22, 6, 4, 5.6), (2, 24, 9, 4, 5.4), (13, 24, 9, 4, 5.2)), 26),
        horizon=28, shore=(40, ((-4, 9, 1.5), (24, 38, 2.0))), water=46, lake=(6.0, 2.2),
        ripples=((31, 3, 9, 0.8, 32), (33, 14, 6, 0.8, 32), (36, 22, 10, 1.0, 32), (39, 6, 7, -0.7, 32), (42, 26, 8, 1.0, 32), (44, 10, 11, -0.8, 32)),
        dune=[(14, 46), (22, 45), (28, 43), (33, 40), (38, 36.5), (43, 34), (47, 32.5), (51, 30), (55, 26), (59, 22.5), (62, 21), (64, 20.5)],
        ridge=[(20.5, 64), (25, 60.5), (30, 57.5), (35, 54), (40, 50), (45, 46.5), (50, 44.5), (56, 44), (64, 45)],
        folds=([(33, 47), (38, 43), (44, 40), (50, 39)],),
        spruce=((35, 42, 9, 0), (40, 40, 14, 3), (46, 37, 8, 6)), slope=-0.55,
        canoe=(3, 50), foot=58, lap=48, enter=-12,
        near=[(36, 64), (40, 59), (44, 53), (48, 50), (54, 48), (64, 47)],
        shade=((49, 4), (64, 30)),
        gull=(14, 35, 7, 2.5), blow=((22, 0), (26, 3), (30, 6), (34, 2)),
    ),
}
PLAN[False] = dict(
    sky=[(0, 3.0), (4, 5.0), (25, 5.0), (30, 4.25), (35, 4.25)],
    cloud=(((-2, 10, 5, 5, 7.0), (2, 17, 6, 6, 6.2), (-1, 24, 6, 5, 6.6), (5, 29, 6, 4, 5.6), (0, 32, 8, 3.5, 5.2)), 34),
    horizon=36, shore=(46, ((-4, 8, 1.0), (26, 40, 1.5))), water=52, lake=(5.0, 1.6),
    ripples=((39, 4, 7, 0.8, 32), (41, 16, 5, 0.8, 32), (44, 24, 8, 1.0, 32), (47, 6, 6, -0.7, 32), (50, 12, 9, -0.8, 32)),
    dune=[(26, 52), (34, 50.5), (40, 48), (45, 45), (50, 42), (54, 38), (57, 33), (60, 28.5), (62, 26.5), (64, 26)],
    ridge=[(26, 64), (31, 61), (36, 57.5), (41, 54), (46, 51), (52, 49.5), (64, 50)],
    folds=([(42, 52), (46, 49), (52, 47)],),
    spruce=((41, 50, 6, 0), (45, 47, 10, 3), (50, 44, 6, 6)), slope=-0.6,
    canoe=(3, 55), foot=62, lap=48, enter=-12,
    near=[(38, 64), (42, 61), (46, 58), (52, 56), (64, 55)],
    shade=((53, 44), (64, 52)),
    gull=(17, 43, 6, 2.0), blow=((29, 0), (33, 5), (37, 2)),
)


def shadow(edge, top, deep=2.2, soft=3.0, seed=11):
    """A cloud's shadow lying over the near beach (the opener's): the steps it takes away from the sand's own ramp from the row `top` down, its sunny edge a soft wandering line through (row, column) points,
    so the sand darkens along its own ramp to rose and violet and never greys."""
    line_ = curve(edge, YY) + 3.0 * (vn(YY, 0 * YY, 4.0, seed) - 0.5)
    inside = np.clip((line_ - XX) / soft + 0.5, 0, 1) * np.clip((YY - top) / 2.0, 0, 1)
    return -deep * inside


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='sk_day')
    lobes, base = P['cloud']
    cumulus(T, lobes, base, light=-1.2 if art else -2.4, on=None if art else XX < 12, seed=5)
    H, W = P['horizon'], P['water']
    x1, bumps = P['shore']
    far_shore(T, H - 1, x1, bumps)
    water(T, H, W - 1, *P['lake'], P['ripples'], p)
    beach(T, W, N - 1, light=-0.2 if art else -0.7)
    great_dune(T, P['dune'], P['ridge'], 0, lit=6.8 if art else 6.2, folds=P['folds'])
    for x, sand, show, seed in P['spruce']:
        spruce_top(T, x, sand, show, P['slope'], seed=seed)
    x, foot = P['canoe']
    T.sprite(CANOE, x, foot, CANOE_INK)
    uncross(T)                                                          # the land, the dune and the boat stand still, so this is safe here
    blown(T, P, p, still=None if art else (XX >= 10) & (XX <= 54) & (YY < 28))
    prints(T, P, p)
    xs = [q[0] for q in P['near']]
    cover = (XX >= xs[0]) & (YY >= np.round(curve(P['near'], np.clip(XX, xs[0], xs[-1]))))
    for wx, look, pose in walkers(P, p):
        rows = WALK[pose]
        cells = [(wx + i, P['foot'] - len(rows) + 1 + j) for j, r in enumerate(rows) for i, ch in enumerate(r) if ch != '.']
        if sum(1 for x, y in cells if 0 <= x < N and not cover[y, x]) >= 0.5 * len(cells):     # a walker half behind the shoulder is gone: no stray hair over its crest
            T.sprite(rows, wx, P['foot'], LOOKS[look])
    shoulder(T, P['near'])
    gx, gy, pose, flip = gull_at(P, p)
    T.sprite(GULL[pose], gx - 4, gy + 1, GULL_INK, flip=flip)
    T.lift = shadow(P['shade'], W + 3, deep=2.2 if art else 2.6)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    T.lay(im, lift=T.lift, only=('sk_sand',))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dunes')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    skies = {'lake day': [(y, pk.shade('sk_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
