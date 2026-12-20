"""prairie-grain-train: a freight train too long for the picture crosses the stubble under towering cumulus, a child waving from a bicycle at the crossing; the opener of the Saskatchewan series on a 64x64 LED panel.

The picture. A clear September afternoon in Saskatchewan. The wheat is cut, and the stubble runs to the horizon in pale gold rows. A towering cumulus stands over it, cream on its sunny left flank and lilac-blue in shade, with a lower
tower beside it and a flat violet base. Across the middle a long freight train rolls by on a low bank: silver covered hoppers and an oxide boxcar, plain, with no names, marks or numbers. It is longer than the picture: its head is far off
to the right and its end far off to the left. A gravel road runs along the line in front, with a short road to a crossing marked by a plain post with one red lamp and no crossbuck. On the road a child in a helmet has stopped a bicycle,
one foot down, and waves at the train.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The train rolls on to the right the whole time: three cars a loop, each moving exactly into the place of the one ahead, so the loop has no seam. The lamp on the
post blinks slowly while the train passes. The child waves, lowers the arm to the handlebar for a while, and lifts it again.

The face. The clouds stand at the sides and their bases lie low, so the clock has plain sky. Nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m). The eye is 2.2 m above the ground (on a low rise behind the field); a point lies 2.2 x (its px a metre) rows below the horizon. Art: the rail is 6 rows below the horizon, 2.7 px a metre, so a car of
4.6 m above the rail is 13 px and a grown person there would be 4.6 px; the crossing post, its foot on the ties 7 rows down, is 3.5 m and 11 px. The child's wheels touch the road 16 rows down, 7.3 px a metre: the child on the bicycle, 1.35 m to the
top of the helmet, is 10 px, the 20-inch (0.5 m) wheels 4 px rings, the bicycle 10 px long. The face keeps the same eye with everything a little smaller: the rail 5 rows down and cars of 10 px (2.2 px a metre), the child 16 rows
down and 10 px.

For the rest of the series.

Text. Pale skies: TEXT, a clock in deep prairie blue and a date in saskatoon-berry wine, dark on pale. Dusk and night: TEXT_LIGHT, a clock in cream and a date in wheat gold, light on dark. SAFE gives the lowest step of each ramp that
may lie behind the dark pair, SAFE_LIGHT the highest behind the light pair, None where no step may; both are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). The light comes from the left and a little high (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); poly (a mask); uncross (breaks small plus shapes, for still parts only); inks (a sprite's legend);
- sky, cumulus (a towering cloud of lobes, each shaded round its own brow), haze_line (far shelterbelts), along, curve, vn, ease, whole, colours, beat;
- stubble (cut wheat in rows to a vanishing point), field (standing wheat), grass, gravel_road, bank (the railway's bank and rail), shadow (a still cloud shadow on the ground);
- car, consist, train (plain freight cars that loop with no seam), lamp_post, cyclist;
- tested in still scenes only: moon, stars, aspens, spruce, lake, dune, butte, person."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'prairie-grain-train'
FRAMES, SPEED = 48, 200
META = {"title": "The Long Train", "category": "nature",
        "description": "A freight train too long for the picture rolls across the Saskatchewan stubble under towering clouds, while a child on a bicycle waves from the crossing. "
                       "#saskatchewan #train #pixelart"}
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


def stubble(T, on, horizon, vx, light=0.0, eye=2.2, rows=1.4, ramp='sk_wheat', seed=6):
    """Cut wheat to the horizon: straw rows running toward the vanishing point at column vx, `rows` metres apart, laid out on the ground in metres (a point d metres away lies 64 x eye / d rows below the horizon), paler
    and finer far off; where a row's pixel spans more than half a row they merge into one even gold. Near rows show short bright stalks with shaded gaps between, on the same gold ramp."""
    q = np.maximum(YY - horizon, 0.35)
    lat = (XX - vx) * eye / q                                       # metres to the side of the vanishing line
    foot = eye / q                                                  # metres a pixel covers across
    phase = np.mod(lat / rows + 0.35 * (vn(XX, YY, 6.0, seed + 2) - 0.5), 1.0)
    fade = np.clip(1.5 - 2.0 * foot / rows, 0, 1)                   # rows finer than a pixel blend away
    near = np.clip((YY - horizon - 8) / 16, 0, 1)
    grain = vn(XX * 1.0, YY * 2.4, 1.1, seed) - 0.5
    s = 5.6 - 1.0 * near + fade * (1.3 * (phase < 0.34) - 1.1 * (phase > 0.72)) + grain * (0.3 + 0.9 * near)
    T.put(on, ramp, whole(np.clip(s + light, 2.0, 8.2), 2))


def field(T, on, top, ramp='sk_wheat', base=6.0, seed=5):
    """Standing wheat to a level horizon at row `top`: an even pale band far off, then flat tufts that grow toward us, with darker gaps between the near ones."""
    q = np.clip((YY - top) / (N - top), 0.02, 1)
    size = 1.2 + 4.0 * q
    n = vn(XX / size * 1.0, (YY - top) / (0.45 * size), 1.0, seed)
    T.put(on, ramp, whole(base + 1.2 * (1 - q) + (1.3 * (n > 0.62) - 1.8 * (n < 0.22 * q + 0.10)) * np.clip(q * 5, 0.2, 1), 1))


def grass(T, on, base=5.0, ramp='sk_grass', seed=2):
    """Verge or ditch grass on the mask `on`: short leaning streaks in three tones."""
    n = vn((XX + 0.6 * YY) / 1.6, YY * 1.4, 1.0, seed)
    T.put(on, ramp, whole(base + 1.2 * (n > 0.62) - 1.2 * (n < 0.30), 1))


def gravel_road(T, top, bottom, light=0.0, ramp='sk_gravel', seed=8):
    """A gravel road running along the panel from row `top` to `bottom`: a pale crown, two darker wheel tracks one row in from each edge, loose stones as faint specks; grass verges above and below are laid separately."""
    on = (YY >= top) & (YY <= bottom)
    s = 3.8 - 1.0 * ((YY == top + 1) | (YY == bottom - 1)) + 0.6 * (YY == top) - 0.8 * (YY == bottom) + 0.8 * (vn(XX * 1.5, YY * 3, 1.0, seed) > 0.78)
    T.put(on, ramp, whole(s + light, 2))


def bank(T, rail, x0=0, x1=N, light=0.0):
    """The railway's low bank: the near rail as one bright steel row on `rail` with an even dark row under it (the ties in the rail's shadow; even, so a gap between wheels above the bright rail never makes a little
    cross), then ballast sloping to the field over two rows, lit along its top."""
    cols = (XX >= x0) & (XX < x1)
    T.put(cols & (YY == rail), 'sk_steel', 8.2 + light)
    T.put(cols & (YY == rail + 1), 'sk_gravel', 2.6 + light)
    T.put(cols & (YY == rail + 2), 'sk_gravel', whole(5.0 + 1.0 * (vn(XX, YY, 1.2, 5) > 0.55) + light, 2))


# ---- the train

def car(kind, long, tall, paint, every=3):
    """One plain freight car as a little picture: a list of rows (top first, the last on the row above the rail), each a list of (ramp, step) or None. kind 'hopper': a covered grain hopper with outside posts, sloping
    sheets in shade, outlet bays and a truck at each end; 'boxcar': a ribbed boxcar with a sliding door off the middle. The sun is on the left and a little behind, so the roof and the left end are lit and the side is in
    half light. Its last column is the open gap to the next car, with the coupler in it. Posts and ribs stand every `every` columns, the train's step a pose, so that a car shows the same pattern from pose to pose. No marks,
    names or numbers."""
    rows = [[None] * long for _ in range(tall)]
    body = long - 1
    wheels = tall - 2                                                      # the wheels' upper row
    under = tall - 3                                                       # the trucks' side frames, the bays and the sill
    low = tall - 4                                                         # the side's last row

    def at(r, c, v):
        if 0 <= r < tall and 0 <= c < long:
            rows[r][c] = v
    for c in range(body):
        lit_end, far_end = c == 0, c == body - 1
        post = c % every == 1 and not (lit_end or far_end)
        if kind == 'hopper':
            if not (lit_end or far_end):
                at(0, c, (paint, 8.6))                                     # the rounded roof in sun
            for r in range(1, low):
                s = 5.6 if r == 1 else (3.2 if r == low - 1 else 4.0)
                at(r, c, (paint, 7.2 if lit_end else 2.6 if far_end else s - 0.9 * post))
            if 3 <= c <= body - 4:                                          # the sloping end sheets leave the corners open over the trucks
                at(low, c, (paint, 2.2))
        else:
            at(0, c, (paint, 7.6))
            for r in range(1, low + 1):
                s = 5.2 if r == 1 else (3.4 if r == low else 4.2)
                at(r, c, (paint, 6.8 if lit_end else 2.4 if far_end else s - 0.8 * post))
            at(under, c, ('sk_steel', 1.8))                                  # the sill and underframe in shade
    if kind == 'boxcar':                                                   # the sliding door: a plainer panel, its left edge dark
        d0 = body // 2 - 1
        for r in range(1, low + 1):
            for c in range(d0, d0 + 6):
                at(r, c, (paint, 1.8 if c == d0 else 5.0 if r == 1 else 4.6))
    if kind == 'hopper':                                                   # three outlet bays between the trucks, each narrowing, light between them
        span = body - 20
        for i in range(3):
            b0 = 10 + round(i * span / 3)
            w = max(3, round(span / 3) - 2)
            for c in range(b0, b0 + w):
                at(under, c, (paint, 1.4))
            for c in range(b0 + 1, b0 + w - 1):
                at(wheels, c, (paint, 1.0))
    for t in (1, body - 8):
        for c in range(t, t + 7):
            at(under, c, ('sk_steel', 1.6))                                 # the truck's side frame
        for c, top, foot in ((t, 1.0, None), (t + 1, 3.6, 1.0), (t + 2, 1.0, None), (t + 4, 1.0, None), (t + 5, 3.6, 1.0), (t + 6, 1.0, None)):
            at(wheels, c, ('sk_steel', top))                                # two round wheels, a hub pixel each
            at(wheels + 1, c, ('sk_steel', foot) if foot is not None else None)
    at(under, body, ('sk_steel', 1.0))                                      # the coupler
    return rows


def consist(art):
    """The repeating set of cars, which is the train's lap: a car moves exactly into the place of the one ahead each loop. Returns [(car picture, its first column in the set)] and the set's length."""
    kinds, tall = PLAN[art]['cars']
    lap = sum(n for _, n in kinds)
    cars = [car(k, n, tall, 'sk_hopper' if k == 'hopper' else 'sk_boxcar', lap // BEATS) for k, n in kinds]
    out, x = [], 0
    for c in cars:
        out.append((c, x))
        x += len(c[0])
    return out, x


def train(T, rail, p, art, light=0.0):
    """The train at pose p, its wheels on the row above `rail`, rolling right: the set slides len/BEATS px a pose and repeats, so pose BEATS is pose 0 again."""
    cars, lap = consist(art)
    shift = p * lap // BEATS
    for pic, x0 in cars:
        tall = len(pic)
        for k in (-2, -1, 0, 1):
            x = x0 + shift + k * lap
            if x > N or x + len(pic[0]) < 0:
                continue
            for r, row in enumerate(pic):
                for c, v in enumerate(row):
                    if v is not None:
                        T.dot(x + c, rail - tall + r, v[0], v[1] + light)


def lamp_post(T, x, foot, tall, lit, rail=None):
    """A plain crossing post: a 1 px grey post, a dark backplate and one red lamp facing us, lit or dark; no crossbuck, no sign. From two rows above the rail down, the post is in shade, darker than the rail it stands
    in front of and the stubble beside it, so post and rail never make a cross."""
    for y in range(foot - tall + 3, foot + 1):
        T.dot(x, y, 'sk_timber', 3.6 if (rail is not None and y >= rail - 2) or y == foot else 6.4)
    T.sprite(['kKk', 'KrK', 'kKk'], x - 1, foot - tall + 2, dict(k=('sk_steel', 2.0), K=('sk_steel', 1.0), r=('sk_red', 8.6 if lit else 2.4)))
    if lit:
        T.dot(x, foot - tall + 1, 'sk_red', 7.0)


# the child on a bicycle, side on, facing right toward the crossing, head turned to the train; letters: h helmet, i helmet shade, a hair, s skin, c jacket, d jacket shade, t trousers, u shoe, f frame, w tyre, g grip,
# e seat. 12 x 10 px: open 4 px rings for wheels, an open frame, one foot down on the road, the near arm raised to the side of the helmet, never over it.
CYCLIST = {
    'wave': ['ss..........',
             'sdd..hhh....',
             '.dcchhhhi...',
             '..ccaays....',
             '...cccsd....',
             '..ecccddg...',
             '.ww.ftfffww.',
             'w..wf.t.fw.w',
             'w..w.ft..w.w',
             '.ww...uu.ww.'],
    'wave2': ['.ss.........',
              '.sdd.hhh....',
              '..dchhhhi...',
              '..ccaays....',
              '...cccsd....',
              '..ecccddg...',
              '.ww.ftfffww.',
              'w..wf.t.fw.w',
              'w..w.ft..w.w',
              '.ww...uu.ww.'],
    'rest': ['............',
             '.....hhh....',
             '....hhhhi...',
             '...caays....',
             '...cccsd....',
             '..ecccddg...',
             '.ww.ftfffww.',
             'w..wf.t.fw.w',
             'w..w.ft..w.w',
             '.ww...uu.ww.'],
}
WEAR = dict(h=('sk_yellow', 6.4), i=('sk_yellow', 3.4), a=('sk_fur', 2.4), s=('sk_skin', 6.6), y=('sk_skin', 4.2), c=('sk_teal', 5.2), d=('sk_teal', 3.0), t=('sk_denim', 2.2), u=('sk_steel', 1.6),
            f=('sk_red', 5.4), w=('sk_steel', 1.0), g=('sk_steel', 2.0), e=('sk_steel', 1.6))


def cyclist(T, x, foot, pose, art, light=0.0):
    T.sprite(CYCLIST[pose], x, foot, WEAR, light=light)


# ---- tested in still scenes only (p=0, no motion checked), for the series' other designs

def moon(T, x, y, r=4.4, ramp='sk_night', halo=2.0, seed=5):
    """A full moon at (x, y): a cream disc on the night's own ramp, a few flat grey-blue seas grouped to its upper left, and a halo that lifts the sky round it by up to `halo` steps over about three radii.
    Give the radius a fraction (4.4, not 4.0), or the disc keeps a stray pixel at top and bottom."""
    d = np.hypot(XX - x, YY - y)
    sky_ = (T.name == T.index(ramp)) & (d >= r)
    T.step = np.where(sky_, np.clip(T.step + whole(halo * np.exp(-((d - r) / (1.4 * r)) ** 2), 4), 0, 9), T.step)
    sea = vn(XX - x + 9, YY - y + 9, 1.6, seed) > 0.60
    T.put(d < r, ramp, np.where(sea & (XX - x < 0.6 * r) & (YY - y < 0.4 * r), 8.4, 9.8))


def stars(T, ramp='sk_night', count=40, below=None, seed=9):
    """Single stars on a night sky, at least 2 px apart, two strengths; none below the row `below` or off the sky's own ramp."""
    here, put = T.name == T.index(ramp), []
    for i in range(count * 3):
        x, y = int(64 * _hash(float(i), 1.0, seed)), int(64 * _hash(float(i), 2.0, seed))
        if here[y, x] and (below is None or y < below) and all(abs(x - a) > 2 or abs(y - b) > 2 for a, b in put):
            put.append((x, y))
            T.dot(x, y, ramp, 8.0 + 1.4 * (i % 3 == 0))
        if len(put) >= count:
            break


def spruce(T, x, foot, tall, wide=None, seed=0, light=0.0, sun=-1, bare=0.14, ramp='sk_spruce'):
    """A narrow spruce: drooping boughs on alternate sides at unlike heights round a hidden stem, lit toward the sun (-1 left, 1 right), a short bare trunk. light=-3 or so at dusk."""
    wide = wide or max(2, tall * 0.44)
    crown = int(round(tall * (1 - bare)))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'sk_fur', max(0.6, 2.4 + light))
            continue
        u = (j + 1) / crown
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                T.dot(x + side * q, y, ramp, whole(3.4 + (1.6 if side == sun else -1.0) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + light, 1))


def aspens(T, trunks, crown, light=0.0, seed=4):
    """A stand of aspens in autumn: white trunks (column, foot, height) with dark knots on alternate sides, then ragged gold leaf clumps over the band of rows `crown` (top, bottom), with 2 to 4 px of white stem
    showing between clumps. No bright level row behind a near trunk, which makes a cross."""
    for i, (x, foot, tall) in enumerate(trunks):
        for y in range(foot - tall, foot + 1):
            T.dot(x, y, 'sk_white', 6.8 + light)
            if (y + 3 * i) % 5 == 0:
                T.dot(x + (1 if (y // 5 + i) % 2 else 0), y, 'sk_fur', 1.6 + light)
    top, bottom = crown
    n = vn(XX, YY * 1.3, 2.2, seed)
    lit = vn(XX + 2, YY - 2, 2.2, seed)
    on = (YY >= top + 3 * vn(XX, 0 * XX, 4.0, seed + 1)) & (YY <= bottom - 2 * vn(XX, 0 * XX, 3.0, seed + 2)) & (n > 0.36)
    T.put(on, 'sk_aspen', whole(np.where(lit > n, 7.2, 4.8) + 1.2 * (n > 0.7) + light, 1))


def lake(T, top, far=7.0, near=3.0, ramp='sk_lake', bars=((1, 4, 20, 1.2), (3, 30, 50, 1.0), (6, 10, 26, 0.8)), on=None):
    """A prairie lake from the row `top`: one ramp from `far` at the far shore to `near` at our feet, then a few level bars of light (rows below top, column from, column to, steps) broken at their ends."""
    q = np.clip(YY - top, 0, None)
    s = np.interp(q, [0, 3, 12, max(13, N - top)], [far, far - 0.6, (far + near) / 2, near])
    here = (YY >= top) if on is None else on
    T.put(here, ramp, whole(s, 2))
    for r, a, b, up in bars:
        y = top + r
        for x in range(a, b):
            if 0 <= y < N and here[y, x] and not (x in (a, b - 1) and (x + r) % 2):
                T.dot(x, y, ramp, whole(s[y, x] + up, 2))


def dune(T, crest, foot, lit=6.6, shade=2.4, ramp='sk_sand', seed=7):
    """A dune: a smooth crest line through (column, row) points; its sunlit back slopes down to the left of the crest in one gradient, the slip face to the right in shade, both down to the row `foot`. Ripples are soft
    and slanting, never level streaks."""
    xs = [p[0] for p in crest]
    top = curve(crest, np.clip(XX, xs[0], xs[-1]))
    peak = xs[int(np.argmin([p[1] for p in crest]))]
    on = (YY >= np.round(top)) & (YY <= foot) & (XX >= xs[0]) & (XX <= xs[-1])
    rip = 0.6 * (np.mod(YY - 0.3 * XX + 2 * vn(XX, YY, 4.0, seed), 3.0) < 0.8)
    s = np.where(XX <= peak, lit - 1.6 * np.clip((YY - top) / 10, 0, 1) - rip, shade + 0.6 * np.clip((YY - top) / 8, 0, 1))
    T.put(on, ramp, whole(s, 2))


def butte(T, steps_, foot, ramp='sk_clay', beds=(3, 5, 4, 6), seed=3):
    """A pale clay butte: steps_ are (row, left column, right column) from the top down, set by hand; a flat cap, sheer sides, a lit left face and a shaded right third, level beds that dip one row across, counted
    from the cap down (unlike depths), and a spreading foot down to the row `foot`."""
    rows_ = [r for r, _, _ in steps_]
    left = np.interp(YY, rows_, [a for _, a, _ in steps_])
    right = np.interp(YY, rows_, [b for _, _, b in steps_])
    on = (YY >= rows_[0]) & (YY <= foot) & (XX >= np.round(left)) & (XX <= np.round(right))
    depth = YY - rows_[0] + 0.06 * (XX - left)
    edges = np.cumsum(beds)
    bed = np.searchsorted(edges, np.mod(depth, edges[-1]))
    shade_ = XX > left + 0.66 * (right - left)
    s = np.where(shade_, 3.0, 6.8) - 0.6 * (bed % 2) - 0.5 * (vn(XX, YY, 2.0, seed) > 0.7)
    T.put(on, ramp, whole(s, 2))


PEOPLE = {
    6: {'stand': ['.hh.', '.hs.', 'zcds', '.cd.', '.tq.', '.tq.'], 'walk': ['.hh.', '.hs.', '.cds', 'zcd.', '.tq.', 't..q']},
    9: {'stand': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', 'z.cc.s', '.ttqq.', '.tt.q.', '.uu.u.'], 'walk': ['.hhhh.', '.hses.', '.hsss.', '.cccd.', 'zcccds', '..ccd.', '.ttqq.', '.t..q.', 'uu..uu']},
}
PEOPLE_INK = [dict(h=('sk_fur', 1.0), s=('sk_skin', 7.0), z=('sk_skin', 5.6), c=('sk_yellow', 6.6), d=('sk_yellow', 4.6), t=('sk_denim', 2.6), q=('sk_denim', 1.8), u=('sk_white', 7.0)),
              dict(h=('sk_fur', 4.6), s=('sk_skin', 8.2), z=('sk_skin', 6.8), c=('sk_teal', 6.2), d=('sk_teal', 5.2), t=('sk_orange', 3.0), q=('sk_orange', 2.0), u=('sk_timber', 7.0)),
              dict(h=('sk_steel', 0.6), s=('sk_skin', 4.6), z=('sk_skin', 3.4), c=('sk_plum', 7.6), d=('sk_plum', 5.0), t=('sk_steel', 4.2), q=('sk_steel', 3.0), u=('sk_red', 5.0))]


def person(T, x, y, tall=9, pose='stand', look=0, flip=False, light=0.0):
    """A small plain modern person from Alberta's opener, the feet on row y: 6 or 9 px, standing or walking, in one of three looks; at 9 px one soft eye. light=-2 or so at dusk."""
    ink = PEOPLE_INK[look % len(PEOPLE_INK)]
    T.sprite(PEOPLE[tall][pose], x, y, dict(ink, e=('sk_fur', 0.8 if ink['s'][1] > 5 else 0.0)), flip=flip, light=light)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.0), (10, 1.25), (20, 2.5), (30, 4.0), (38, 5.75)],
        clouds=(((-5, 25, 8, 4, 5.4), (2, 21, 9, 6, 6.6), (10, 24, 7, 4, 6.0)), 28,
                ((47, 0, 9, 7, 7.4), (38, 5, 8, 6, 7.8), (54, 8, 9, 7, 5.4), (42, 12, 10, 8, 7.0), (31, 18, 8, 6, 7.4), (56, 18, 9, 7, 4.6), (45, 21, 10, 7, 5.8),
                 (63, 23, 7, 7, 3.6), (26, 25, 9, 5, 6.4), (37, 25, 9, 5, 5.4), (51, 26, 10, 5, 4.2)), 29),
        horizon=38, rail=44, vx=52, road=(49, 53), verge=(47, 48), near=54,
        crossing=((42, 48), (60, 48), (55, 44), (48, 44)), post=(44, 45, 11),
        shade=((54, 30), (64, 52)), rider=(12, 54), cars=((('hopper', 44), ('boxcar', 40), ('hopper', 44)), 13),
    ),
}
PLAN[False] = dict(
    sky=[(0, 3.0), (4, 5.0), (24, 5.0), (32, 4.75), (38, 5.5), (44, 6.5)],
    clouds=(((3, 6, 5, 5, 7.4), (-1, 13, 7, 6, 6.4), (6, 16, 4.5, 4.5, 7.0), (0, 22, 7, 6, 5.8), (6, 27, 6, 4, 6.6), (1, 31, 9, 4.5, 5.6), (14, 33, 8, 3.5, 5.2)), 35,
            ((60, 2, 5, 5, 7.2), (63, 9, 6, 6, 5.6), (58, 13, 4.5, 5, 6.8), (62, 19, 6, 6, 4.6), (57, 24, 5, 4.5, 6.2), (63, 27, 6, 5, 4.2), (53, 31, 8, 4, 5.4), (62, 32, 6, 4, 3.8)), 36),
    horizon=40, rail=45, vx=52, road=(51, 56), verge=(49, 50), near=57,
    crossing=((43, 49), (59, 49), (55, 46), (49, 46)), post=(45, 46, 8),
    shade=((57, 30), (64, 50)), rider=(12, 56), cars=((('hopper', 33), ('boxcar', 30), ('hopper', 33)), 10),
)

GROUND = ('sk_wheat', 'sk_grass', 'sk_gravel')


def shadow(edge, top, deep=2.2, soft=3.0, seed=11):
    """A cloud's shadow lying over the near stubble: the steps it takes away from the ground's own ramps, from the row `top` down, its sunny edge a soft wandering line through (column, row) points, so the
    field darkens along its own ramp to copper and never greys."""
    line_ = curve(edge, YY) + 3.0 * (vn(YY, 0 * YY, 4.0, seed) - 0.5)
    inside = np.clip((line_ - XX) / soft + 0.5, 0, 1) * np.clip((YY - top) / 2.0, 0, 1)
    return -deep * inside


LAMP = 4                              # poses the lamp is lit, then dark, then lit again: 2.4 s a blink


def wave_pose(p):
    """The child's arm: up and waving (two hand places, two poses each) round the loop's join, so frame 0 shows the wave; in the middle of the loop the hand rests on the handlebar."""
    if 10 <= p < 26:
        return 'rest'
    return 'wave2' if (p // 2) % 2 else 'wave'


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='sk_day')
    keep_clear = None if art else ~((XX >= 12) & (XX <= 52) & (YY <= 27))
    left, lb, right, rb = P['clouds']
    cumulus(T, left, lb, light=-1.2 if art else -2.4, on=keep_clear, seed=3)
    cumulus(T, right, rb, light=-1.2 if art else -2.4, on=keep_clear, seed=7)
    H, R = P['horizon'], P['rail']
    haze_line(T, H - 1, ((-4, 10, 2), (22, 30, 1.5)))
    T.put((YY > H) & (YY < R), 'sk_wheat', 2.5)                               # the far fields under the cars, in the train's shadow: one even step, so posts and gaps never make a cross
    bank(T, R)
    a, b = P['verge']
    grass(T, (YY >= a) & (YY <= b), 4.4)
    top, bottom = P['road']
    gravel_road(T, top, bottom, light=-0.6)
    T.put(YY == bottom + 1, 'sk_grass', whole(4.0 + 1.0 * (vn(XX, YY, 1.3, 3) > 0.6), 1))
    stubble(T, YY >= P['near'] + 1, H, P['vx'], light=-1.2)
    T.put(poly(P['crossing']), 'sk_gravel', whole(5.6 - 1.0 * (vn(XX, YY, 1.0, 9) > 0.7), 2))
    uncross(T)                                                          # the land and the clouds stand still, so this is safe here
    train(T, R, p, art)
    x, foot, tall = P['post']
    lamp_post(T, x, foot, tall, (p // LAMP) % 2 == 0, rail=R)
    x, foot = P['rider']
    cyclist(T, x, foot, wave_pose(p), art)
    T.lift = shadow(P['shade'], P['near'])
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    T.lay(im, lift=T.lift, only=GROUND)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'long train')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('sk_')}
    skies = {'prairie day': [(y, pk.shade('sk_day', s)) for y, s in PLAN[False]['sky'][:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
