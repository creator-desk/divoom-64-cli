"""cypress-hills-lookout: lodgepole pines on a high bench above endless plains in the Cypress Hills, a cyclist resting at the lookout rail while cloud shadows cross the plains far below; Saskatchewan series on a 64x64 LED panel.

The picture. A clear September morning on a bench of the Cypress Hills in southwest Saskatchewan, the highest ground between the Rockies and Labrador. Tall straight lodgepole pines stand at the left, bare trunks
and narrow crowns of short drooping tufts. Below the bench the hills fall away in a tan swell cut by two winding coulees, a grove of pine along each floor. Beyond, the plains run flat to a far horizon in long level
strips of gold stubble and green, with a few east-west shelterbelts, fading into lilac haze. Cumulus stand in a deep blue sky. In front a plain wooden lookout rail, level, its posts evenly spaced; a teal bicycle leans on it, and the
rider, an adult in a bike helmet, orange jersey and dark shorts, stands at the rail looking out.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Cloud shadows drift slowly across the plains and the hills: two small ones far off move one pixel a pose, two larger ones nearer move two,
each exactly one period a loop, so the loop has no seam. The shadows are soft (a lift of 2.0 steps at the middle, 1.2 on green) and stay within the flash limits. The rider lifts a water bottle, drinks, and lowers it.

The face. The sky is a plain pale band behind the text (sk_day 5.0 on rows 4-25), the clouds stand at the right edge, and the pines at the far left. Nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m). The eye is 3.9 m above the bench, on a rise behind it. Art: the rail top lies 50 rows down and its foot 57, 7.2 px a metre there, so the 1 m rail is 7 px, the rider 13 px from helmet to shoe,
the bicycle 12 px long with 0.7 m wheels as 5 px rings, and the posts stand 16 px (2.2 m) apart. The face keeps the same eye a little further back: rail 6 px, rider 11 px, bicycle 10 px, posts 14 px apart. The plains
are strip farms in bands of even depth on the ground seen in perspective (rows under the horizon go as 1 / distance), so each band is a little narrower than the one in front until they meet at the horizon.

Ramps: those of the series (prairie_grain_train.py) and three of this picture, each listed with its uses: sk_cypress_pine (lodgepoles and coulee groves, deep blue-green to sunlit olive), sk_cypress_gold (stubble and the
hills, violet in shadow to pale gold) and sk_cypress_green (green strips, cool slate in shadow), which cool toward mauve rather than orange under a cloud shadow. Light comes from the left and a little high."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cypress-hills-lookout'
FRAMES, SPEED = 48, 200
META = {"title": "Cypress Hills", "category": "nature",
        "description": "Lodgepole pines stand on a high bench of the Cypress Hills in Saskatchewan, where a cyclist rests at the lookout rail over endless plains as cloud shadows drift across them far below. "
                       "#saskatchewan #cypresshills #pixelart"}
# the series' dark pair, for pale skies: a clock in deep prairie blue and a date in saskatoon-berry wine
TEXT = ('#0A2252', '#5C1236')
# the series' light pair, for dusk and night: a clock in cream and a date in wheat gold
TEXT_LIGHT = ('#FFF6E0', '#FFD47A')
# the lowest step of each ramp safe behind TEXT, and the highest safe behind TEXT_LIGHT (4.55:1 or more); None: no step is
SAFE = {
    'sk_day': 4.9, 'sk_evening': 2.4, 'sk_dusk': 6.4, 'sk_blue': 7.1, 'sk_night': 7.6, 'sk_cumulus': 3.4, 'sk_wheat': 3.8, 'sk_grass': 4.5, 'sk_aspen': 3.8, 'sk_spruce': 7.4, 'sk_sand': 3.2, 'sk_clay': 4.1,
    'sk_lake': 5.3, 'sk_haze': 3.3, 'sk_gravel': 4.2, 'sk_steel': 7.5, 'sk_hopper': 4.4, 'sk_boxcar': 6.9, 'sk_red': 7.2, 'sk_white': 1.7, 'sk_timber': 5.6, 'sk_lamp': 5.3, 'sk_orange': 4.9, 'sk_yellow': 3.0,
    'sk_teal': 4.2, 'sk_denim': 5.7, 'sk_plum': 5.9, 'sk_skin': 5.5, 'sk_fur': 6.8, 'sk_cypress_pine': 7.5, 'sk_cypress_gold': 4.2, 'sk_cypress_green': 5.4}
SAFE_LIGHT = {
    'sk_day': 1.2, 'sk_evening': None, 'sk_dusk': 3.5, 'sk_blue': 3.8, 'sk_night': 5.7, 'sk_cumulus': 0.6, 'sk_wheat': 1.4, 'sk_grass': 1.3, 'sk_aspen': 1.5, 'sk_spruce': 4.6, 'sk_sand': 0.9, 'sk_clay': 1.3,
    'sk_lake': 2.5, 'sk_haze': 0.0, 'sk_gravel': 1.6, 'sk_steel': 5.3, 'sk_hopper': 2.0, 'sk_boxcar': 4.2, 'sk_red': 3.8, 'sk_white': None, 'sk_timber': 2.9, 'sk_lamp': 3.3, 'sk_orange': 2.3, 'sk_yellow': 1.0,
    'sk_teal': 1.8, 'sk_denim': 3.1, 'sk_plum': 3.5, 'sk_skin': 3.2, 'sk_fur': 4.4, 'sk_cypress_pine': 4.4, 'sk_cypress_gold': 1.4, 'sk_cypress_green': 2.1}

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
    # ---- this design's own
    # lodgepole needles: ink (0-1), deep blue green (2-3), pine green (4-5), green (6-7), yellow green (8-9), sunlit (10)
    'sk_cypress_pine': pk.make_ramp(['#0C1A34', '#16404A', '#2C6248', '#558244', '#9AAE58', '#DCDC9A']),
    # stubble and native grass far below, cooling into cloud shadow: violet blue (0-1), mauve (2-3), rose tan (4-5), gold tan (6-7), straw (8-9), pale straw (10)
    'sk_cypress_gold': pk.make_ramp(['#3C3C72', '#7A6482', '#B88A7C', '#E2B26E', '#F6D48E', '#FFF2C8']),
    # green fields far below, cooling into cloud shadow: slate blue (0-1), blue green (2-3), green (4-5), olive (6-7), pale olive (8-9), pale (10)
    'sk_cypress_green': pk.make_ramp(['#2A3C6E', '#3A6266', '#5A8A5A', '#98AC62', '#D2CE8E', '#F6F0C4']),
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



def grass(T, on, base=5.0, ramp='sk_grass', seed=2):
    """Verge or ditch grass on the mask `on`: short leaning streaks in three tones."""
    n = vn((XX + 0.6 * YY) / 1.6, YY * 1.4, 1.0, seed)
    T.put(on, ramp, whole(base + 1.2 * (n > 0.62) - 1.2 * (n < 0.30), 1))



# ---- this design's own

def lodgepole(T, x, foot, tall, crown, reach, light=0.0, seed=0, wide=1):
    """A lodgepole pine: a straight slim trunk (column x, its foot on row `foot`, `tall` rows high), bare below a narrow crown over its top `crown` rows. The crown is short drooping tufts on alternate sides
    at unlike heights over a dark core one pixel either side of the trunk: each tuft is two rows deep, its outer end a row lower than its root, lit on its upper row and toward the sun on the left, never a
    level branch at a right angle to the trunk; `reach` is the longest tuft. Gaps of sky stay between some tufts at the edge."""
    top = foot - tall + 1
    for y in range(top + crown - 3, foot + 1):                              # the bare trunk, lit on the left
        T.dot(x, y, 'sk_fur', (5.8 if wide == 2 else 4.6) + light)
        if wide == 2:
            T.dot(x + 1, y, 'sk_fur', 2.8 + light)
    r = wide - 1
    for j in range(crown - 2):                                             # the dark core behind the tufts
        y = top + j
        T.dot(x - (j > 1), y, 'sk_cypress_pine', 2.8 + light)
        T.dot(x + r + (j > 1), y, 'sk_cypress_pine', 1.6 + light)
        T.dot(x, y, 'sk_cypress_pine', 2.2 + light)
        if r:
            T.dot(x + 1, y, 'sk_cypress_pine', 1.8 + light)
    T.dot(x, top - 1, 'sk_cypress_pine', 4.0 + light)                       # the leader
    y, side, k = top + 1, -1 if seed % 2 else 1, 0
    while y < top + crown - 3:
        u = (y - top) / crown
        grow = min(1.0, u * 3.0)
        h = _hash(float(k), 3.0, seed)
        n = max(1, int(round(reach * grow * (0.7 + 0.45 * h))))
        root = x - 1 if side < 0 else x + r + 1
        for q in range(n):
            cx = root + side * q
            drop = 1 if q >= max(1, n - 2) else 0
            lit = 1.6 if side < 0 else -0.4
            T.dot(cx, y + drop, 'sk_cypress_pine', 5.0 + lit - 0.3 * q * (side > 0) + light)
            T.dot(cx, y + drop + 1, 'sk_cypress_pine', 3.2 + 0.8 * (side < 0) - 0.4 * (side > 0) + light)
        y += 2 if h < 0.6 else 3
        side, k = -side, k + 1
    return top


def fields(T, H, on, cx, near, first=4.0, seed=21, light=0.0):
    """The plains far below, from the horizon at row H to `near` rows under it: strip farms, long level bands of gold stubble and green laid out on the ground at an even spacing and seen in
    perspective, so each band is a little narrower than the one in front of it (the nearest is `first` rows) until they meet at the horizon. Across, the land is cut into square-mile sections that
    narrow toward a vanishing column cx; now and then a section turns a band to the other crop or a paler stubble. Every pixel takes the band at its centre, so each edge is a crisp row; a few short
    dark shelterbelts lie along the near edges of bands, east-west only, so no line ever crosses another."""
    K = 1000.0 * near * (near - first)                                    # rows under the horizon = K / D, the distance D in metres from the nearest band edge outward
    D0 = K / near
    W = K / (near - first) - D0                                           # one band's depth on the ground
    r = YY - H
    D = K / np.maximum(r, 0.5)
    k = np.floor((D - D0) / W + 1e-6)
    X = (XX + 0.5 - cx) * near / np.maximum(r, 0.5)                        # columns as they would lie on the nearest row
    j = np.floor(X / 44.0 + 0.5)
    flip = _hash(k, j, seed) < 0.14
    green = (np.mod(k, 2) == 0) ^ flip
    pale = _hash(k, j, seed + 3) < 0.3
    step = np.where(green, np.where(pale, 5.8, 4.6), np.where(pale, 7.8, 6.8))
    T.put(on & ~green, 'sk_cypress_gold', step + light)
    T.put(on & green, 'sk_cypress_green', step + light)
    last = np.floor((K / np.maximum(r + 1, 0.5) - D0) / W + 1e-6) != k  # the row nearest us in its band
    belt = on & last & (r >= 4) & (_hash(k, j, seed + 7) < 0.22) & (np.mod(X + 22.0, 44.0) > 30) & (XX >= 20)                     # none behind the pine trunks
    T.put(belt, 'sk_cypress_pine', 2.6)


def swell(T, crest, ridges, bottom, base=6.4, ramp='sk_cypress_gold', seed=31, light=0.0, coulees=()):
    """A grassy swell of the foothills: everything under a hand-laid crest line down to the row `bottom`, folded by hand-laid spurs (column on the crest, column at `bottom`) that run down toward us. Between
    two spurs the slope facing the sun on the left (just before the next spur) is gold and the one turned away (just after a spur) is sage, so each spur is a crisp edge of light; a pale rim along the
    crest. coulees: each a winding line of (column, row) points from the crest down, the floor of a coulee one step darker in a cool hollow, with pines standing
    along its lower part, lit on the left."""
    xs = [p[0] for p in crest]
    top = curve(crest, np.clip(XX, xs[0], xs[-1]))
    on = (YY >= np.round(top)) & (YY <= bottom) & (XX >= xs[0]) & (XX <= xs[-1])
    f = np.clip((YY - top) / np.maximum(bottom - top, 1), 0, 1)
    at = np.array([[a + (b - a) * f[y, 0] for a, b in ridges] for y in range(N)])        # each spur's column on each row
    t = np.full((N, N), 0.5)
    for k in range(len(ridges) + 1):
        left = at[:, k - 1][:, None] if k > 0 else np.full((N, 1), -30.0)
        right = at[:, k][:, None] if k < len(ridges) else np.full((N, 1), 94.0)
        inside = (XX >= left) & (XX < right)
        t = np.where(inside, (XX - left) / np.maximum(right - left, 1), t)
    s = base - 1.7 + 2.5 * np.clip(t, 0, 1) ** 1.3 + 1.2 * (YY - top < 1.0) - 0.5 * f
    T.put(on, ramp, whole(s + light, 2))
    for path in coulees:                                                  # a hollow three px wide, darkest on its floor, the grove filling the floor from a third of the way down
        ys = [q[1] for q in path]
        for y in range(int(np.ceil(ys[0])) + 1, int(ys[-1]) + 1):
            xc = curve([(q[1], q[0]) for q in path], y)
            x = int(round(xc))
            g = (y - ys[0]) / max(ys[-1] - ys[0], 1)                                     # 0 at the crest, 1 at the foot
            for dx, step in ((-1, base - 1.6), (0, base - 3.8), (1, base - 2.8), (2, base - 1.4 if g > 0.4 else None)):
                if step is not None and 0 <= x + dx < N and on[y, x + dx]:
                    T.dot(x + dx, y, ramp, step + light)
            if g > 0.12:
                lo = -1 if g > 0.35 else 0
                for dx in range(lo, 2):
                    if 0 <= x + dx < N and on[y, x + dx]:
                        T.dot(x + dx, y, 'sk_cypress_pine', (4.0 if dx == lo else 2.2) + light)
    return on


def crowns(T, edge, bottom, seed=41, light=0.0, pines=(), aspens_=()):
    """The trees on the steep slope below the rim, seen over their tops: a dark blue-green mass under a ragged hand-laid edge, then lodgepole spires (column, top row, height) standing out of it, lit on the left,
    and a few round gold aspen clumps (column, row, radius)."""
    xs = [p[0] for p in edge]
    top = curve(edge, np.clip(XX, xs[0], xs[-1])) + 1.4 * (vn(XX, 0 * XX, 1.7, seed) - 0.5)
    on = (YY >= np.round(top)) & (YY <= bottom) & (XX >= xs[0]) & (XX <= xs[-1])
    n = vn(XX * 1.3, YY * 1.6, 1.6, seed + 1)
    T.put(on, 'sk_cypress_pine', whole(2.0 + 1.2 * (n > 0.6) - 0.6 * (n < 0.3) + light, 2))
    for x, y, r in aspens_:
        d = np.hypot((XX - x) / r, (YY - y) / (0.85 * r)) + 0.25 * (vn(XX, YY, 1.2, seed + 3) - 0.5)
        lit = np.hypot((XX - x + 0.4 * r) / r, (YY - y + 0.5 * r) / r) < 0.75
        T.put(d < 1, 'sk_aspen', whole(np.where(lit, 6.4, 4.6) + light, 1))
    for x, y, tall in pines:
        for j in range(tall):
            half = (j + 1) / tall * 1.4
            for q in range(-int(round(half)), int(round(half)) + 1):
                T.dot(x + q, y + j, 'sk_cypress_pine', 4.6 + light if q < 0 else 3.2 + light if q == 0 else 1.6 + light)


def bench(T, edge, ramp='sk_grass', base=6.4, seed=51, light=0.0):
    """The grassy top of the bench under a hand-laid edge: fescue in leaning streaks of olive straw, a pale lip along the edge, darker toward us."""
    xs = [p[0] for p in edge]
    top = curve(edge, np.clip(XX, xs[0], xs[-1]))
    on = YY >= np.round(top)
    n = vn((XX + 0.5 * YY) / 1.4, YY * 1.5, 1.0, seed)
    s = base + 0.6 * (n > 0.66) - 0.8 * (n < 0.26) - 0.05 * np.clip(YY - top, 0, 12) + 0.6 * (YY - top < 1)
    T.put(on, ramp, whole(s + light, 1))
    return on


def rail(T, x0, x1, top, foot, posts, light=0.0):
    """The wooden lookout rail: one lit top row over one dark row, level for its whole width, resting on posts 2 px wide that stand evenly spaced and stop under the rail, so nothing crosses it."""
    for x in range(x0, x1):
        T.dot(x, top, 'sk_timber', 7.8 + light)
        T.dot(x, top + 1, 'sk_timber', 3.4 + light)
    for p in posts:
        for y in range(top + 2, foot + 1):
            T.dot(p, y, 'sk_timber', 6.0 + light)
            T.dot(p + 1, y, 'sk_timber', 3.0 + light)
    T.dot(x0 - 1, top, 'sk_timber', 6.0 + light)                               # the rail's end, cut square over the first post


# the bicycle, side on, leaning on the rail and facing left: open ring tyres (w), an aqua frame (f lit, F shade), a dark saddle and bar ends (e), a steel stem (k). No maker's name.
BIKE = {
    True: ['............',
           '.eek...ee...',
           '...fffff....',
           '...f...fF...',
           '.wwwf..fwww.',
           'w...wffw...w',
           'w...w.fwF..w',
           'w...w.e....w',
           '.www....www.'],
    False: ['..........',
            '.ek...ee..',
            '..ffffF...',
            '.wwf.fwww.',
            'w..wffw..w',
            'w..w.e...w',
            '.ww....ww.'],
}
BIKE_INK = dict(w=('sk_steel', 1.2), f=('sk_teal', 5.8), F=('sk_teal', 3.6), e=('sk_steel', 1.0), k=('sk_steel', 5.0))

# the cyclist, side on, facing left over the plains: h helmet, i its shade, a hair, s skin, z lit cheek, y skin shade, c jersey, d its shade, t shorts, u shoes, b bottle, q its cap.
RIDER = {                                                                 # seen from the side, facing left: a helmet shell over the brow, a vent, a short point at the back, no brim
    True: {
        'rest': ['.hgv..',
                 'zhhhi.',
                 'zeyy..',
                 '.ycd..',
                 '.ccdd.',
                 '.ccdd.',
                 'sccd..',
                 '.ttt..',
                 '.ttt..',
                 '.sy...',
                 '.sy...',
                 '.sy...',
                 'uu.u..'],
        'lift': ['.hgv..',
                 'zhhhi.',
                 'zeyy..',
                 'qycd..',
                 'bccdd.',
                 'sccdd.',
                 '.ccd..',
                 '.ttt..',
                 '.ttt..',
                 '.sy...',
                 '.sy...',
                 '.sy...',
                 'uu.u..'],
        'drink': ['q.hgv..',
                  'bzhhhi.',
                  'bzeyy..',
                  's.ycd..',
                  '.sccdd.',
                  '..ccdd.',
                  '..ccd..',
                  '..ttt..',
                  '..ttt..',
                  '..sy...',
                  '..sy...',
                  '..sy...',
                  '.uu.u..'],
    },
    False: {
        'rest': ['.gv..',
                 'zhhi.',
                 'zey..',
                 '.cd..',
                 'sccd.',
                 '.cd..',
                 '.tt..',
                 '.tt..',
                 '.sy..',
                 '.sy..',
                 'uu.u.'],
        'lift': ['.gv..',
                 'zhhi.',
                 'zey..',
                 'qcd..',
                 'bcd..',
                 'scd..',
                 '.tt..',
                 '.tt..',
                 '.sy..',
                 '.sy..',
                 'uu.u.'],
        'drink': ['q.gv..',
                  'bzhhi.',
                  'bzey..',
                  's.cd..',
                  '.sccd.',
                  '..cd..',
                  '..tt..',
                  '..tt..',
                  '..sy..',
                  '..sy..',
                  '.uu.u.'],
    },
}
RIDER_INK = dict(g=('sk_denim', 7.0), h=('sk_denim', 5.2), v=('sk_denim', 2.6), i=('sk_denim', 3.2), a=('sk_fur', 1.4), s=('sk_skin', 4.4), z=('sk_skin', 5.8), y=('sk_skin', 3.2), c=('sk_orange', 5.6), d=('sk_orange', 3.4),
                 t=('sk_steel', 1.4), u=('sk_white', 6.4), b=('sk_yellow', 6.6), q=('sk_steel', 2.0), e=('sk_skin', 3.0))


def drink_pose(p):
    """Quiet, then the cyclist lifts the bottle, drinks for a while and lowers it, then quiet again: frame 0 rests at the rail."""
    if 12 <= p < 14 or 20 <= p < 22:
        return 'lift'
    if 14 <= p < 20:
        return 'drink'
    return 'rest'


# shades: the cloud shadows on the plains and the foothills, (centre column at pose 0, centre row, half width, half height, period in px, px a pose). Far ones are small, flat and slow, near ones larger
# and quicker, so they cross in depth; each moves exactly its period in a loop, so the loop has no seam.
PLAN = {
    True: dict(
        sky=[(0, 0.75), (10, 1.75), (20, 3.0), (25, 4.25), (28, 5.75)],
        clouds=[(((44, 8, 7, 4.5, 6.8), (52, 6, 6, 5, 7.2), (37, 11, 5, 3, 6.0), (58, 10, 6, 4, 5.6), (48, 11, 6, 3, 6.2)), 13),
                (((31, 21, 4, 2.4, 6.2), (36, 20, 4, 3, 6.8), (41, 22, 3, 2, 5.6)), 23),
                (((54, 25, 3, 1.6, 6.0), (59, 24, 3.5, 2, 6.6), (64, 25, 3, 1.6, 5.4)), 26),
                (((20, 16, 4, 2.4, 6.4), (25, 15, 4, 3, 7.0), (29, 17, 3, 2, 5.8)), 18)],
        horizon=28, vx=40, near=14, first=4.0,
        swells=[([(-1, 40), (10, 39.5), (22, 41), (34, 40.5), (46, 41.5), (56, 40.5), (65, 41)], [(12, 8), (40, 43), (60, 64)], 53, 6.6,
                 ([(29, 40.5), (28, 43), (30, 47), (29, 53)], [(53, 41), (54, 44), (52.5, 48), (55, 53)]))],
        edge=[(-1, 45), (8, 46), (16, 48), (24, 49), (32, 51), (38, 53)],
        spires=((9, 43, 4), (21, 45, 5), (27, 47, 4), (33, 49, 3)),
        aspen=(),
        bench=[(-1, 49), (8, 50), (18, 52), (30, 53), (64, 54)],
        pines=[(4, 63, 70, 46, 4, 2), (12, 55, 52, 34, 3, 1), (17, 48, 22, 16, 2, 1)],
        rail=(19, 64, 50, 57, (20, 36, 52)), bike=(23, 57), rider=(42, 60),
        shades=((8, 31.5, 7, 1.2, 32, 1), (24, 35.0, 9, 1.8, 32, 1), (6, 44.0, 12, 2.6, 64, 2), (40, 48.0, 14, 3.0, 64, 2)),
    ),
}
PLAN[False] = dict(
    sky=[(0, 2.5), (4, 5.0), (25, 5.0), (30, 3.75), (35, 5.0)],
    clouds=[(((60, 3, 5, 4, 7.2), (63, 9, 6, 5, 5.8), (58, 10, 4, 3.5, 6.6), (62, 15, 5, 3, 5.2)), 17),
            (((-2, 6, 5, 3, 6.8), (2, 9, 4, 2.5, 5.6)), 11),
            ],
    horizon=35, vx=40, near=11, first=3.0,
    swells=[([(-1, 46), (10, 45.5), (22, 46.5), (34, 46), (46, 47), (56, 46), (65, 46.5)], [(12, 8), (38, 41), (54, 57)], 56, 6.4,
             ([(25, 46), (24, 49), (26, 52), (25, 56)], [(59, 46), (60, 49), (58.5, 52), (60, 56)]))],
    edge=[(-1, 48), (8, 49), (16, 51), (24, 52), (30, 54)],
    spires=((8, 47, 3), (18, 49, 4), (25, 51, 3)),
    aspen=(),
    bench=[(-1, 52), (8, 53), (16, 55), (26, 56), (64, 57)],
    pines=[(3, 63, 70, 48, 3, 2), (10, 57, 50, 34, 2, 2)],
    rail=(14, 64, 53, 59, (15, 29, 43, 57)), bike=(32, 59), rider=(47, 61),
    shades=((10, 38.0, 6, 1.0, 32, 1), (28, 41.5, 8, 1.4, 32, 1), (8, 49.0, 11, 2.2, 64, 2), (42, 52.0, 13, 2.6, 64, 2)),
)

GROUND = ('sk_cypress_gold', 'sk_cypress_green')


def shades(P, p):
    """How deep in cloud shadow each pixel lies at pose p, 0 to 1: soft flat ellipses with wandering edges in a periodic column, each moving its own period in a loop."""
    s = np.zeros((N, N))
    for x0, y0, a, b, period, speed in P['shades']:
        u = np.mod(XX - x0 - speed * p + period / 2, period) - period / 2
        d = np.hypot(u / a, (YY - y0) / b) + 0.35 * (vn(np.mod(XX - speed * p, period), YY, 3.0, 61) - 0.5)
        s = np.maximum(s, np.clip((1.0 - d) / 0.45 + 0.5, 0, 1))
    return s


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='sk_day')
    keep_clear = None if art else ~((XX >= 12) & (XX <= 52) & (YY <= 27))
    for i, (lobes, base) in enumerate(P['clouds']):
        cumulus(T, lobes, base, light=-1.2 if art else -2.4, on=keep_clear, seed=3 + 4 * i)
    H = P['horizon']
    plain = YY > H
    fields(T, H, plain, P['vx'], P['near'], P['first'], light=0.0 if art else -0.6)
    T.put(YY == H, 'sk_haze', 6.5)
    far = plain.copy()
    for i, (crest, ridges, bottom, base, coulees) in enumerate(P['swells']):
        far |= swell(T, crest, ridges, bottom, base, seed=31 + i, coulees=coulees, light=0.0 if art else -0.6)
    crowns(T, P['edge'], 63, pines=P['spires'], aspens_=P['aspen'])
    near = bench(T, P['bench'], light=0.0 if art else -1.4)
    for i, (x, foot, tall, crown, reach, wide) in enumerate(P['pines']):
        lodgepole(T, x, foot, tall, crown, reach, seed=7 + 5 * i, wide=wide)
    x0, x1, top, foot, posts = P['rail']
    rail(T, x0, x1, top, foot, posts)
    bx, bfoot = P['bike']
    T.sprite(BIKE[art], bx, bfoot, BIKE_INK)
    uncross(T)                                                                # all of the above stands still
    T.far = far & ~near & ((T.name == T.index('sk_cypress_gold')) | (T.name == T.index('sk_cypress_green')))
    rx, rfoot = P['rider']
    T.sprite(RIDER[art][drink_pose(p)], rx - (drink_pose(p) == 'drink'), rfoot, RIDER_INK)
    T.lift = -shades(P, p) * T.far * np.where(T.name == T.index('sk_cypress_green'), 1.2, 2.0)
    return T


HAZE = np.array(rgb('#C8B4C6'), float)


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    T.lay(im, lift=T.lift, only=GROUND)
    H = PLAN[art]['horizon']
    a = 0.55 * np.clip((H + 10 - YY) / 10, 0, 1) ** 1.4 * (YY > H) * T.far
    im = im * (1 - a[..., None]) + HAZE * a[..., None]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lookout')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    skies = {'cypress hills day': [(y, pk.shade('sk_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
