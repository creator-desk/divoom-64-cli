"""salt-lake-float: people bob like corks in a very salty prairie lake, one reading a book, an old bathing pavilion on the shore; Saskatchewan on a 64x64 LED panel.

The picture. A bright afternoon at the end of summer on a salt lake in a prairie valley. The water is pale green-blue and so heavy with salt that nobody sinks: the bathers lie on it as if on a mattress, shoulders,
tummies, knees and toes all well out of the water. Nearest us a woman lies back reading, both arms up from the shoulders holding an open book with plain pages tilted toward her face, her knees in one soft rise; a parent sits in the water as if in an invisible chair, a child lying back beside them; further out
an older man with silver hair floats with a hand on his tummy. On the right an old wooden prairie bathing pavilion stands on the beach: a long low building of cream-painted boards under a low dark-red shingled
hip roof with a level ridge, a green fascia board, a small cream cupola on the ridge's middle, a deep shaded verandah with thin posts in seven even bays on a cream balustrade, a lit deck, steps and a short
boardwalk down to the sand. Behind it the valley's far side rolls in straw-gold grass under a big blue sky with small summer clouds, and a
thin white rim of salt runs along the far shore. Plain modern swimsuits, no faces drawn, no lettering anywhere: the book's pages are blank.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Each bather bobs on the slow swell, up a row and down again twice a loop, each at its own time, like corks. Small bars of light slide
slowly right over the water, 1 px every second pose over a 16 px lap. Half-way round the reader turns a page.

The face. The pavilion stands on the right (x 41-62, rows 23-38), the bathers below row 36; the clock and date have plain sky, the clouds stand at the sides. Nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m). The eye is 2.5 m above the water, so a point on the water lies 2.5 x (its px a metre) rows below the far waterline. Art (far waterline row 26): the reader's waterline is row 57,
12.4 px a metre, and she is 21 px from head to toes; the parent and child at row 48, 8.8 px a metre: the parent 9 rows from the water to the top of the head sitting (1 m), the child 10 px (1.2 m); the older man
at row 41, 6 px a metre, 10 px; the pavilion's foot at row 32, 2.4 px a metre, 12 m wide (29 px) and about 6 m to the ridge (14 px). Face (far waterline row 31, the same eye): the reader at row 53, 8.8 px a
metre, 15 px; the parent and child at row 46, 6 px a metre, the parent 6 rows sitting and the child 7 px; the older man at row 41, 4 px a metre, 7 px; the pavilion's foot at row 36, 2 px a metre, 11 m wide (22 px) and 6 m high (12 px).

Ramps: the series' ramps from the opener (prairie_grain_train.py on saskatchewan-g), and two of this design's own: sk_salt_water (the mineral lake: pale jade far off at 6 to 7.75, blue-green near us at 2.4 to
3.6) and sk_salt_shore (salt-crusted beach, with a salt rim at 8.2 to 8.4)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'salt-lake-float'
FRAMES, SPEED = 48, 200
META = {"title": "Salt Lake Float", "category": "nature",
        "description": "Bathers bob like corks on a pale green salt lake in a Saskatchewan valley, one lying back reading a book, beside an old wooden bathing pavilion. "
                       "#saskatchewan #lake #pixelart"}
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


# ---- this design's own ramps
pk.register_ramps({
    # the mineral lake: deep teal (0-1), teal (2-3), jade blue (4-5), pale jade (6-7), mint pearl (8-9), shine (10)
    'sk_salt_water': pk.make_ramp(['#163C66', '#1E6A86', '#2E9AA4', '#6CC4B8', '#B8E4D4', '#F4FCEC']),
    # salt-crusted beach and bank: violet grey (0-1), mauve grey (2-3), buff grey (4-5), pale buff (6-7), salt white (8-9), white (10)
    'sk_salt_shore': pk.make_ramp(['#4E4A7C', '#8C84A0', '#C4B6AA', '#E6D8C2', '#F6F0E2', '#FFFFFA']),
})


# ---- the land and the lake

def far_bank(T, H, hills, light=0.0, seed=4):
    """The valley's far side: rolling hills of straw-gold grass from a skyline through (column, row) points down to the far waterline on row H-1, the farthest rows in haze, darker folds running down the slopes
    toward us, and a thin broken rim of white salt along the waterline."""
    top = np.round(curve(hills, np.clip(XX, hills[0][0], hills[-1][0])))
    on = (YY >= top) & (YY < H)
    depth = YY - top
    fold = vn(XX * 0.7 + 0.5 * YY, YY * 0.4, 3.0, seed)
    s = 6.6 - 0.35 * depth - 1.6 * (fold < 0.34) + 0.8 * (fold > 0.72) + light
    T.put(on, 'sk_grass', whole(np.clip(s, 2.5, 8.0), 2))
    T.put(on & (depth < 1), 'sk_haze', 6.0 + light)
    rim = (YY == H - 1) & (vn(XX, 0 * XX, 2.0, seed + 3) > 0.32)
    T.put(rim, 'sk_salt_shore', 8.4)


def water(T, H, far=7.0, near=3.6):
    """The lake from the far waterline (row H) to our feet: pale jade far off, deeper blue-green near us, on one ramp; returns the step of each pixel, which bathers, glints and reflections are laid against."""
    q = np.clip(YY - H, 0, None)
    s = np.interp(q, [0, 2, 10, 38], [far + 0.75, far, (far + near) / 2 + 0.4, near])
    s = whole(s, 4)
    T.put(YY >= H, 'sk_salt_water', s)
    return np.where(YY >= H, s, 0.0)


def mirror_bank(T, H, base, rows=3):
    """The far bank turned over in the water for a few rows, as darker level dashes on the water's own ramp, broken on alternate rows."""
    for j in range(rows):
        y = H + j
        for x in range(N):
            if (x + 3 * j) % 5 < (4 - j):
                T.dot(x, y, 'sk_salt_water', base[y, x] - 1.0 + 0.3 * j)


def glints(T, base, p, H, avoid, seed=21):
    """Small bars of light on the water, 1 to 4 px on every second row, a step or so above the water round them, sliding right 1 px every second pose over a 16 px lap, so the loop closes; none within 3 px of a bather."""
    shift = p // 2
    for y in range(H + 3, N, 2):
        row_seed = int(64 * _hash(float(y), 1.0, seed))
        for x in range(N):
            u = (x - shift - row_seed) % 16
            ln = 1 + int(3 * _hash(float(y), 2.0, seed))
            if u < ln and not avoid[y, x]:
                T.dot(x, y, 'sk_salt_water', base[y, x] + 1.0 + 0.4 * (y < H + 12))


# ---- the shore and the pavilion

def beach(T, pts, H, seed=5):
    """The near shore on the right: a strip of salt-crusted beach whose waterline runs through hand-laid (column, row) points from the far bank to the panel's right edge, a pale salt rim at the water,
    and a grass bank behind it up to the far hills."""
    edge = np.round(curve(pts, np.clip(XX, pts[0][0], pts[-1][0])))
    right = XX >= pts[0][0]
    sand = right & (YY <= edge) & (YY >= edge - 3 - np.round(1.2 * (XX - pts[0][0]) / 36.0)) & (YY >= H - 1)
    T.put(sand, 'sk_salt_shore', whole(6.2 + 0.8 * (vn(XX, YY, 1.4, seed) > 0.66) - 0.8 * (vn(XX, YY, 2.0, seed + 1) < 0.25), 2))
    T.put(right & (YY == edge), 'sk_salt_shore', 8.2)
    bank_ = right & (YY < edge) & ~sand & (YY >= H - 2) & (T.name == T.index('sk_salt_water'))
    T.put(bank_, 'sk_grass', whole(5.4 - 1.0 * (vn(XX * 0.8, YY * 1.5, 1.8, seed + 8) > 0.62), 2))
    return edge


def pavilion(T, cx, foot, bays, bay, open_rows, roof_rows, cupola):
    """An old wooden prairie bathing pavilion on the beach, the same on both sides of its middle: a long low building of cream-painted boards under a low dark-red shingled hip roof with a level ridge, a green
    fascia board, and a small cream cupola with its own red cap on the middle of the ridge (no finial, no flag). Along the front a deep shaded verandah: thin cream posts every `bay` columns stand on a solid cream
    balustrade band and stop there (no post runs through it, so nothing makes a cross), the shaded boarded wall behind them; below, a lit deck edge on a dark skirt, and from the open middle bay two steps and a
    short boardwalk down to the sand. Light from the left: the roof's left end is lit, its right end in shade. Returns the mask it covers."""
    W = bays * bay + 1
    x0 = cx - W // 2
    x1 = x0 + W - 1
    posts = [x0 + i * bay for i in range(bays + 1)]
    m0, m1 = x0 + (bays // 2) * bay, x0 + (bays // 2 + 1) * bay      # the middle bay's posts
    mid = (x0 + x1) / 2
    before = T.name.copy()
    deck = foot - 1
    bal = (deck - 2, deck - 1)
    top_open = bal[0] - open_rows
    eave = top_open - 1
    fascia = eave - 1
    for x in range(x0 - 1, x1 + 2):
        T.dot(x, foot, 'sk_timber', 2.2 if x % 2 else 1.6)              # the skirt under the deck
        T.dot(x, deck, 'sk_timber', 7.4 if x < mid else 6.6)            # the deck's lit edge
    for x in range(m0, m1 + 1):                                         # steps from the middle bay, then a short boardwalk on the sand
        T.dot(x, foot, 'sk_timber', 6.2)
        T.dot(x, foot + 1, 'sk_timber', 5.0 if x in (m0, m1) else 6.6)
        T.dot(x, foot + 2, 'sk_timber', 4.2 if x in (m0, m1) else 5.8)
    for x in range(x0, x1 + 1):                                         # the balustrade: solid cream boards, open in the middle bay
        if m0 < x < m1:
            T.dot(x, bal[0], 'sk_timber', 1.6)
            T.dot(x, bal[1], 'sk_timber', 2.2)
            continue
        T.dot(x, bal[0], 'sk_white', 6.8 if x < mid else 6.0)
        T.dot(x, bal[1], 'sk_white', 4.8 if x < mid else 4.2)
    for y in range(top_open, bal[0]):                                   # the verandah: deep shade under the roof, the boarded wall behind in cool shade lower down
        for x in range(x0, x1 + 1):
            low = y >= top_open + open_rows // 2
            T.dot(x, y, 'sk_white', 2.6) if low and not (m0 < x < m1) else T.dot(x, y, 'sk_timber', 0.9 if not low else 1.6)
    for x in posts:                                                     # thin painted posts on the balustrade; the middle bay's two frame the doorway down to the deck
        for y in range(top_open, deck if x in (m0, m1) else bal[0]):
            T.dot(x, y, 'sk_white', 6.4 if x < mid else 5.4)
    for x in range(x0, x1 + 1):
        T.dot(x, eave, 'sk_timber', 0.6)
    for x in range(x0 - 1, x1 + 2):
        T.dot(x, fascia, 'sk_spruce', 4.2 if x < mid else 3.4)          # the green fascia board
    for j in range(roof_rows):                                         # the hip roof, 2 px in a row on both sides, a level ridge
        y = fascia - 1 - j
        a, b = x0 - 1 + 2 * j, x1 + 1 - 2 * j
        for x in range(a, b + 1):
            s = 4.2 if x - a < 2 else 1.6 if b - x < 2 else 2.8 - 0.5 * (j % 2)
            T.dot(x, y, 'sk_red', s + (0.8 if j == roof_rows - 1 else 0))
    w, h = cupola                                                       # the cupola: a small cream box on the ridge's middle, its own red cap 1 px wider each side
    ridge = fascia - roof_rows
    c0, c1 = int(np.ceil(mid - w / 2 + 0.5)), int(np.floor(mid + w / 2 - 0.5))
    for y in range(ridge - h + 1, ridge + 1):
        for x in range(c0, c1 + 1):
            T.dot(x, y, 'sk_white', 6.8 if x < mid else 5.0)
    for x in range(c0 - 1, c1 + 2):
        T.dot(x, ridge - h, 'sk_red', 3.8 if x < mid else 2.2)
    return T.name != before


# ---- the bathers

# Side views, lying back or sitting in the water as if in a chair, floating high: the shoulders, tummy, knees and toes are all out of the water. Letters: h hair, H hair's lit edge, s skin, z skin in shade,
# c swimsuit, d swimsuit in shade, b the book's cover, p a page, q a page in shade, w the pale waterline (a step above the water round it), k the dark water under the body (a step below).
# The reader (art, 21 px from head to toes): head propped up, an open book with plain pages tilted toward her face, held up by both arms from the shoulders, knees in one soft rise.
_READER_BODY = ['.hhh...zs............',
                'hhhsszs..............',
                'hhssscccccccc..sss...',
                'hhzzsddddddddzzzzzzzs',
                'wwwwwwwwwwwwwwwwwwwww',
                '.k.kk.kkkk.kkk..k.k.k']
READER = {
    'read': ['........ppb..........',
             '.........ppb.........',
             '........zsqpb........'] + _READER_BODY,
    'lift': ['........p............',
             '........qpb..........',
             '.........ppb.........',
             '........zsqpb........'] + _READER_BODY,
    'over': ['........ppb..........',
             '.........qpb.........',
             '........zsqpb........'] + _READER_BODY,
}
# the reader on the face, 15 px
_READER_S_BODY = ['.hhzs..........',
                  'hhsscccccc.sss.',
                  'hhzsddddddzzzzs',
                  'wwwwwwwwwwwwwww',
                  '.k.kk.kkk.k.k.k']
READER_S = {
    'read': ['.....ppb.......', '....zsqpb......'] + _READER_S_BODY,
    'lift': ['.....p.........', '.....qpb.......', '....zsqpb......'] + _READER_S_BODY,
    'over': ['.....qpb.......', '....zsqpb......'] + _READER_S_BODY,
}
# the older man, 14 px (art): silver hair, a hand resting on a round tummy well out of the water
ELDER = ['.hh..ccccs....',
         'hzss.cccccc.s.',
         'hzsssdddddzzzs',
         'wwwwwwwwwwwwww',
         'k.kk.kkk.kk.k.']
ELDER_S = ['.h........',
           'hzs.cccc.s',
           'hssdddddzs',
           'wwwwwwwwww',
           'k.kk.k.k.k']
# the older man far out, 7 px (face)
ELDER_XS = ['hs...s.',
            'hzccdzs',
            'wwwwwww',
            '.k.k.kk']
# a parent sitting in the water as if in a chair (art, 9 rows above the water): head, shoulders, a hand on the knee, thighs level on the water, the toes out in front
SITTER_L = ['.hhh.......',
            'hhhss......',
            'hhszs......',
            '.hss.......',
            '..cc.......',
            '.cccs......',
            '.ccds......',
            '.dcdssssz..',
            '..ddzzzz..s',
            'wwwwwwwwwww',
            '.k.kk.kk.k.']
# the same on the face, 6 rows above the water
SITTER = ['.hh......',
          'hhs......',
          '.cc......',
          '.ccs..s..',
          '.dcszzz.s',
          'wwwwwwwww',
          '.kk.k.kk.']
# a child lying back beside the parent, 10 px (art) and 7 px (face)
CHILD_L = ['.hh....ss.',
           'hhsscccz.s',
           'hzzsdddzzs',
           'wwwwwwwwww',
           'k.kk.k.k.k']
CHILD = ['hhs..s.',
         'hzcczzs',
         'wwwwwww',
         '.k.k.k.']

LOOKS = {
    'reader': dict(h=('sk_fur', 1.0), H=('sk_fur', 3.4), s=('sk_skin', 5.2), z=('sk_skin', 4.2), c=('sk_orange', 5.4), d=('sk_orange', 3.6),
                   b=('sk_denim', 2.6), p=('sk_white', 8.8), q=('sk_white', 4.8)),
    'elder': dict(h=('sk_white', 5.8), s=('sk_skin', 2.8), z=('sk_skin', 1.8), c=('sk_plum', 5.6), d=('sk_plum', 3.6)),
    'parent': dict(h=('sk_fur', 4.4), s=('sk_skin', 8.2), z=('sk_skin', 7.0), c=('sk_denim', 3.6), d=('sk_denim', 2.4)),
    'child': dict(h=('sk_fur', 2.0), s=('sk_skin', 6.8), z=('sk_skin', 5.6), c=('sk_yellow', 6.4), d=('sk_yellow', 4.6)),
}


def bather(T, rows, x0, foot, look, base, flip=False):
    """A bather from a sprite whose last row ('k') lies on row `foot`; w and k take their tone from the water under them."""
    ink = LOOKS[look]
    for j, row in enumerate(rows):
        y = foot - len(rows) + 1 + j
        for i, ch in enumerate(row[::-1] if flip else row):
            x = x0 + i
            if not (0 <= x < N and 0 <= y < N) or ch == '.':
                continue
            if ch == 'w':
                T.dot(x, y, 'sk_salt_water', base[y, x] + 1.6)
            elif ch == 'k':
                T.dot(x, y, 'sk_salt_water', base[y, x] - 1.4)
            else:
                T.dot(x, y, ink[ch][0], ink[ch][1])


def bob(p, phase):
    """A bather's rise on the slow swell: up a row for about half of each 16-pose swell, at its own phase; 0 at rest."""
    return -1 if np.sin(2 * np.pi * (p + phase) / 16.0) > 0.15 else 0


def page(p):
    """The reader turns one page half-way round the loop: lifted, over, then reading again."""
    return 'lift' if 16 <= p < 18 else 'over' if 18 <= p < 20 else 'read'


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.0), (12, 2.75), (22, 4.25), (26, 5.5)],
        clouds=(((6, 19, 5, 3, 6.0), (12, 18, 4, 3.5, 6.8), (17, 20, 5, 2.5, 5.6)), 21,
                ((33, 13, 5, 3.5, 6.0), (39, 9, 6, 6, 7.2), (45, 10, 5, 5, 6.6), (50, 13, 5, 3.5, 5.4)), 16),
        H=26, hills=[(0, 19), (10, 20), (22, 22), (32, 23), (44, 21), (56, 20), (64, 20)], water=(7.0, 3.2),
        beach=[(28, 26), (36, 30), (46, 33), (64, 35)],
        pav=(48, 32, 7, 4, 4, 4, (5, 2)),
        people=[('elder', ELDER_S, 9, 42, 'elder', 10), ('sitter', SITTER_L, 31, 49, 'parent', 0), ('child', CHILD_L, 43, 49, 'child', 5), ('reader', READER, 5, 58, 'reader', 3)],
    ),
    False: dict(
        sky=[(0, 3.0), (4, 5.0), (25, 5.0), (31, 5.25)],
        clouds=(((2, 8, 5, 4, 6.6), (-2, 13, 6, 4, 5.8), (6, 15, 4, 3, 6.0)), 17,
                ((61, 6, 5, 4, 6.8), (58, 12, 5, 4, 6.0), (64, 15, 6, 4, 5.2)), 18),
        H=31, hills=[(0, 26), (12, 27), (26, 29), (38, 29), (50, 27), (64, 26)], water=(5.6, 2.4),
        beach=[(34, 31), (42, 34), (52, 36), (64, 38)],
        pav=(52, 36, 7, 3, 3, 3, (4, 1)),
        people=[('elder', ELDER_XS, 9, 42, 'elder', 10), ('sitter', SITTER, 30, 47, 'parent', 0), ('child', CHILD, 39, 47, 'child', 5), ('reader', READER_S, 6, 54, 'reader', 3)],
    ),
}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='sk_day')
    keep_clear = None if art else ~((XX >= 12) & (XX <= 52) & (YY <= 27))
    left, lb, right, rb = P['clouds']
    cumulus(T, left, lb, light=-1.0 if art else -2.0, on=keep_clear, seed=3)
    cumulus(T, right, rb, light=-1.0 if art else -2.0, on=keep_clear, seed=7)
    H = P['H']
    far_bank(T, H, P['hills'])
    base = water(T, H, *P['water'])
    mirror_bank(T, H, base)
    beach(T, P['beach'], H)
    cx, foot, bays, bay, open_rows, roof_rows, cupola = P['pav']
    on = pavilion(T, cx, foot, bays, bay, open_rows, roof_rows, cupola)
    uncross(T)                                                          # the land, the lake and the pavilion stand still
    near = on.copy()
    for _, rows, x, foot_, _, _ in P['people']:
        rows = rows['read'] if isinstance(rows, dict) else rows
        near[max(0, foot_ - len(rows) - 2):foot_ + 3, max(0, x - 3):x + len(rows[0]) + 3] = True
    glints(T, base, p, H, near | (T.name != T.index('sk_salt_water')))
    for who, rows, x, foot_, look, phase in P['people']:
        if who == 'reader':
            rows = rows[page(p)]
        bather(T, rows, x, foot_ + bob(p, phase), look, base)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'salt lake')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    skies = {'salt lake day': [(y, pk.shade('sk_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
