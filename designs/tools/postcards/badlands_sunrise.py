"""badlands-sunrise: first sun on the striped spires of the Badlands, the opener of the South Dakota series on a 64x64 LED panel.

The picture. A great butte of knife-edged, fluted ridges stands left of the middle, a second one on the right, and a paler wall far behind. Level beds of rose, cream and lilac run at the same heights from spire to
spire. The sun is just up, low on the left and off the panel: left faces are coral and cream, right faces lie in violet shade. June grass and yellow sweet clover fill the draws. On a near ledge stand a bighorn ewe
and her lamb.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The sunlight slides down the bands from the tips to the grass; the lamb hops along the ledge to its mother, who turns her head to look;
two cliff swallows leave the rock; a breath of wind nods the clover; the lamb goes home and the shade climbs softly back.

The face. The land is lower: the great butte stands in the left side column and the second in the right one, with everything between them below the date. Nothing at x 10-54 above row 28 changes.

For the rest of the series.

Text. Day: TEXT, a clock in night violet and a date in deep wine, dark on pale; every pixel behind it has relative luminance TEXT_MIN_LUMA or more. Dusk and night: TEXT_DARK, a clock in the cream of lit rock and a
date in badlands pink, light on dark; TEXT_DARK_MAX_LUMA or less. SAFE and SAFE_DARK give each ramp's limit, and both are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). Light comes low from the left (LOW_SUN, SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); over (one painting on another); poly (a mask); uncross (breaks small plus shapes); inks (a sprite's legend);
- sky (stops and a glow), thunderhead (a far ragged cloud tower on a level base);
- Land (badlands from crest lines), ribs (flutes their walls), lay_land (paints one, with the sun down to any height, or in haze);
- needle (a granite needle), pine (a narrow tree);
- meadow (grass with clover drifts), sprig (a near sweet clover plant);
- water (level bands), dashes (glints), mirror (what stands above, turned over on the water's own ramp) with slip (its sway);
- swallow, ewe, lamb, animal (bison, mule deer, prairie dog, dog), person (small plain people);
- breath (a breath of wind), curve, vn, ease, whole, colours, beat."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'badlands-sunrise'
FRAMES, SPEED = 48, 200
META = {"title": "Badlands Sunrise", "category": "nature",
        "description": "First sun slides down the striped pink and cream spires of the Badlands in South Dakota, over yellow sweet clover, as a bighorn lamb hops to "
                       "its mother on a ledge. #southdakota #badlands #pixelart"}
# the series' day pair, dark on pale: a clock in night violet and a date in deep wine
TEXT = ('#1C1250', '#520A30')
# the series' dusk and night pair, light on dark: a clock in the cream of lit rock and a date in badlands pink
TEXT_DARK = ('#FFF2DC', '#FFB4A4')
TEXT_MIN_LUMA, TEXT_DARK_MAX_LUMA = 0.29, 0.084
# the lowest step of each ramp that is safe behind TEXT, and the highest that is safe behind TEXT_DARK
SAFE = {'sd_dawn': 1.9, 'sd_day': 0.8, 'sd_evening': 1.7, 'sd_night': 8.5, 'sd_cloud': 2.5, 'sd_rose': 6.0, 'sd_cream': 3.3, 'sd_lilac': 4.8, 'sd_grass': 5.0,
        'sd_prairie': 3.4, 'sd_clover': 2.3, 'sd_pine': 6.8, 'sd_granite': 5.2, 'sd_limestone': 4.2, 'sd_quartzite': 5.7, 'sd_water': 5.2, 'sd_water_evening': 4.5,
        'sd_water_night': 7.9, 'sd_barn': 6.4, 'sd_white': 1.7, 'sd_wood': 5.8, 'sd_steel': 6.1, 'sd_ewe': 5.2, 'sd_hide': 6.3, 'sd_lamp': 4.5, 'sd_lamplit': 6.6,
        'sd_night_ground': 7.9, 'sd_skin': 5.5, 'sd_warm': 4.9, 'sd_cool': 5.9}
SAFE_DARK = {'sd_dawn': None, 'sd_day': None, 'sd_evening': None, 'sd_night': 5.3, 'sd_cloud': None, 'sd_rose': 2.0, 'sd_cream': None, 'sd_lilac': 1.2, 'sd_grass': 1.8,
             'sd_prairie': None, 'sd_clover': None, 'sd_pine': 3.3, 'sd_granite': 2.0, 'sd_limestone': 0.9, 'sd_quartzite': 2.4, 'sd_water': 1.8,
             'sd_water_evening': 0.9, 'sd_water_night': 4.6, 'sd_barn': 2.6, 'sd_white': None, 'sd_wood': 2.8, 'sd_steel': 3.3, 'sd_ewe': 2.2, 'sd_hide': 3.4,
             'sd_lamp': 1.8, 'sd_lamplit': 3.7, 'sd_night_ground': 4.7, 'sd_skin': 2.5, 'sd_warm': 2.0, 'sd_cool': 3.1}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # dawn sky: blue violet (0-2), lilac (3-4), rose (5-6), peach (7-8), pale gold (9-10)
    'sd_dawn': pk.make_ramp(['#5468C8', '#8890E2', '#BCA4E2', '#F2B0C4', '#FFCE9E', '#FFF0B8']),
    # clear June day sky: deep blue (0-2), sky blue (3-4), pale blue (5-6), lilac pearl (7-8), cream (9-10)
    'sd_day': pk.make_ramp(['#4488D8', '#6CAEEC', '#9CCEF6', '#CCE2F8', '#F2E6F0', '#FFF2D4']),
    # long evening sky: violet blue (0-2), mauve (3-4), rose (5-6), apricot (7-8), gold (9-10)
    'sd_evening': pk.make_ramp(['#6474CC', '#9A8EDA', '#D49CCE', '#FAAEA4', '#FFCA7C', '#FFEAA0']),
    # dusk and night sky: ink (0-2), night blue (3-4), blue violet (5-6), violet rose (7-8), ember peach (9-10)
    'sd_night': pk.make_ramp(['#0A1034', '#161E5C', '#2C3488', '#5A50AC', '#A474BC', '#F2A4A4']),
    # thunderheads and haze: violet blue (0-2), lilac (3-4), mauve rose (5-6), peach (7-8), cream (9-10)
    'sd_cloud': pk.make_ramp(['#5A62B0', '#8484CC', '#B4A2DA', '#E8BCD2', '#FFD8C0', '#FFF6E0']),
    # badlands rose beds: violet shade (0-2), plum rose (3-4), coral rose (5-6), coral pink (7-8), sunlit peach (9-10)
    'sd_rose': pk.make_ramp(['#3C2470', '#6C3A8C', '#AC4C88', '#E86C78', '#FF9C88', '#FFD4B0']),
    # badlands cream beds, sand and gravel: violet shade (0-2), mauve (3-4), rose (5-6), peach cream (7-8), cream (9-10)
    'sd_cream': pk.make_ramp(['#544A9C', '#8672BC', '#BE92C2', '#F0B4AE', '#FFDCAE', '#FFF8DA']),
    # badlands lilac beds: deep violet (0-2), violet (3-4), lilac (5-6), rose lilac (7-8), pale (9-10)
    'sd_lilac': pk.make_ramp(['#40327E', '#6650A4', '#9474C4', '#CC9CCE', '#F4C4C8', '#FFECD4']),
    # June grass: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), evening gold green (8-10)
    'sd_grass': pk.make_ramp(['#1C2C64', '#1A5C6C', '#2E905C', '#70BA50', '#BCDC62', '#FAF4A0']),
    # far prairie in haze: blue (0-2), blue green (3-4), sea green (5-6), soft green (7-8), pale gold (9-10)
    'sd_prairie': pk.make_ramp(['#44609C', '#4E86A4', '#66A890', '#9CC884', '#D2E28C', '#FFF2B8']),
    # sweet clover and other yellow flowers: teal green (0-1), leaf green (2-3), gold green (4), gold (5-6), yellow (7-8), pale (9-10)
    'sd_clover': pk.make_ramp(['#1E5C68', '#4C9C54', '#C2D040', '#FCCE30', '#FFE65C', '#FFFAC0']),
    # pine and spruce: ink violet (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'sd_pine': pk.make_ramp(['#141C50', '#16405E', '#206660', '#468E58', '#98BE64', '#F2E494']),
    # Black Hills granite: deep violet (0-2), grey violet (3-4), lilac grey (5-6), rosy stone (7-8), sunlit (9-10)
    'sd_granite': pk.make_ramp(['#2A2860', '#50488C', '#8272B0', '#B89CC6', '#ECC4C4', '#FFEED0']),
    # canyon limestone: blue violet (0-2), mauve (3-4), warm stone (5-6), honey cream (7-8), cream (9-10)
    'sd_limestone': pk.make_ramp(['#3A3A78', '#6C5E9A', '#A884A8', '#DCAE9C', '#FCD69E', '#FFF6D4']),
    # pink quartzite: wine (0-2), plum rose (3-4), pink (5-6), salmon (7-8), pale (9-10)
    'sd_quartzite': pk.make_ramp(['#3A1C5C', '#70326E', '#AE5078', '#E0808A', '#FCB6A6', '#FFE8D2']),
    # lake and river by day: deep blue (0-2), blue (3-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'sd_water': pk.make_ramp(['#143070', '#1E5498', '#3280C0', '#66AEDC', '#AED8F0', '#FAF8EC']),
    # lake and river in low sun: violet blue (0-2), blue violet (3-4), mauve (5-6), rose peach (7-8), gold shine (9-10)
    'sd_water_evening': pk.make_ramp(['#263C86', '#4660B0', '#7E86D0', '#C69CD0', '#FFBC9E', '#FFEAA8']),
    # water by night: ink (0-2), night blue (3-4), blue violet (5-6), lilac shine (7-8), lamp or ember shine (9-10)
    'sd_water_night': pk.make_ramp(['#0A1238', '#162460', '#2C428E', '#5E64B4', '#AC88C4', '#FFC496']),
    # red barn paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'sd_barn': pk.make_ramp(['#420E42', '#841A48', '#C82C40', '#F05844', '#FF9C70', '#FFDEB4']),
    # cream paint and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), cream (7-8), white (9-10)
    'sd_white': pk.make_ramp(['#5468B4', '#8698D4', '#BAC4EC', '#E6E0F2', '#FFF0DE', '#FFFEF4']),
    # wood, bark, posts: plum (0-2), violet brown (3-4), warm brown (5-6), honey (7-8), sunlit (9-10)
    'sd_wood': pk.make_ramp(['#2C1848', '#5C3458', '#945A5C', '#C88C70', '#F0C494', '#FFEEC6']),
    # steel, rails, roofs, tyres: ink (0-2), blue slate (3-4), steel blue (5-6), pale steel (7-8), sunlit (9-10)
    'sd_steel': pk.make_ramp(['#10163E', '#26326C', '#4A5A9C', '#7C90C6', '#B8C4E4', '#FFE8CC']),
    # bighorn sheep, grey-tan: deep violet (0-2), mauve brown (3-4), grey tan (5-6), pale tan (7-8), cream (9-10)
    'sd_ewe': pk.make_ramp(['#2C1A48', '#5E4068', '#946E80', '#C49E94', '#E6C8A8', '#FFF0D2']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),
    # lamps, lit windows, coals: plum (0-1), red rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'sd_lamp': pk.make_ramp(['#401A56', '#94305A', '#E4603C', '#FFA63A', '#FFD870', '#FFF8D4']),
    # ground, boards and walls near a lamp by night: night blue (0-2), plum (3-4), rose brown (5-6), amber (7-8), cream (9-10)
    'sd_lamplit': pk.make_ramp(['#141850', '#3C2C6C', '#7C4272', '#C46C5C', '#F8AC5C', '#FFEAAC']),
    # ground, grass and rock by night, no lamp: ink (0-2), blue (3-4), blue violet (5-6), lilac silver (7-8), starlit (9-10)
    'sd_night_ground': pk.make_ramp(['#0A1238', '#182858', '#2C427C', '#50649E', '#8C92C4', '#D8D0EC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'sd_skin': pk.make_ramp(['#3A1830', '#6E3436', '#A85C3E', '#DC9064', '#FCC09A', '#FFE8D4']),
    # plain warm cloth: wine (0-1), brick (2-4), orange (5-6), apricot (7-8), cream (9-10)
    'sd_warm': pk.make_ramp(['#44163E', '#8C3040', '#D25C3C', '#F69A50', '#FFD290', '#FFF6DE']),
    # plain cool cloth and denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'sd_cool': pk.make_ramp(['#12183E', '#1E3870', '#3666A4', '#669CCE', '#AED2EA', '#FCF6E8']),
})
FINE = ('sd_dawn', 'sd_day', 'sd_evening', 'sd_night')          # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.88, -0.47)                  # toward the sun on the panel (right, down): low on the left, off the panel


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


# ---- sky

def sky(T, stops, glow=None, ramp='sd_dawn'):
    """The sky: stops of (row, step of the ramp); glow: (column, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def thunderhead(T, lobes, base, ramp='sd_cloud', lit=8.0, dark=3.4, sun=-1):
    """A far thunderhead on a level base row: lobes of (column, row, radius across, radius up), back ones first, few, large and unlike. Each is shaded as its own ball, lit on the sun's side (-1 left, 1 right), and
    every lobe away from the sun lies a tone lower."""
    cols = [x for x, _, _, _ in lobes]
    for x, y, a, b in lobes:
        u, v = (XX - x) / a, (YY - y) / b
        on = (u * u + v * v <= 0.98 + 0.55 * (vn(XX, YY, 2.6, 41) - 0.5)) & (YY <= base)        # a little ragged, or it is a ball
        far = (x - min(cols)) / max(1, max(cols) - min(cols))
        far = far if sun < 0 else 1 - far
        ball = 1.25 - np.hypot(u - 0.45 * sun, v + 0.5)          # 1.25 at the brightest spot, high on the sunny side, falling evenly round it
        tone = np.select([ball > 0.62, ball > 0.2, ball > -0.2], [lit, lit - 1.2, (lit + dark) / 2], dark)
        T.put(on, ramp, np.clip(tone - 1.5 * far - 1.0 * (YY >= base), 0, 9.5))


# ---- badlands

LOW_SUN = (-0.80, -0.42, 0.42)        # toward the sun (right, away from us, up): low on the left, off the panel, a little toward us

class Land:
    """Badlands as a small height field seen from a little above. ridges: lists of (column, depth, height) along a crest, in pixels, depth going away from us. The ground falls from every crest at one steep,
    slightly hollow slope and the highest crest wins, so crests are knife edges and the gullies between them are sharp. base: the panel's row at depth 0 and height 0; tilt: rows a pixel of depth goes up; cap: the height at which tops are cut off flat, for a ledge; left: columns the whole land is moved to the left; cast: how far shadows reach.
    Keeps per pixel: seen, height, bed (a share of each bed in view), lit (does the sun reach it), sun and shade (its tones in and out of the sun)."""
    Q = 4

    def __init__(self, ridges, beds, base, steep=4.6, hollow=0.85, rough=1.0, tilt=0.32, deep=64, seed=1, cap=None, left=0, cast=40):
        Q = self.Q
        X, Z = np.meshgrid((np.arange(80 * Q) + 0.5) / Q - 8 + left, (np.arange(deep * 2) + 0.5) / 2)
        wx, wz = (Q_ + 2 * rough * (vn(X, Z, 3.1, seed + i) - 0.5) for Q_, i in ((X, 0), (Z, 7)))
        H = np.zeros_like(X)
        for r in ridges:
            for (x0, z0, h0), (x1, z1, h1) in zip(r, r[1:]):
                t = np.clip(((wx - x0) * (x1 - x0) + (wz - z0) * (z1 - z0)) / ((x1 - x0) ** 2 + (z1 - z0) ** 2 + 1e-9), 0, 1)
                H = np.maximum(H, h0 + t * (h1 - h0) - steep * np.hypot(wx - x0 - t * (x1 - x0), wz - z0 - t * (z1 - z0)) ** hollow)
        if cap:
            H = np.minimum(H, cap + 0.5 * (vn(X, Z, 4.0, seed + 3) - 0.5))
        gz, gx = np.gradient(H, 0.5, 1 / Q)
        sx, sz, sy = LOW_SUN
        face = (-gx * sx - gz * sz + sy) / np.sqrt(gx ** 2 + gz ** 2 + 1)
        J, I = np.mgrid[0:H.shape[0], 0:H.shape[1]]
        flat, top = math.hypot(sx, sz), np.full_like(H, -99.0)
        for d in np.arange(0.75, cast, 0.5):                       # what stands between each spot and the sun
            i = np.clip((I + sx / flat * d * Q).round().astype(int), 0, H.shape[1] - 1)
            j = np.clip((J + sz / flat * d * 2).round().astype(int), 0, H.shape[0] - 1)
            top = np.maximum(top, H[j, i] - sy / flat * d)
        row = base - H[:, 8 * Q:72 * Q] - tilt * Z[:, 8 * Q:72 * Q]
        near, low = np.full((N * Q, N * Q), -1), np.full(N * Q, N * Q * 1.0)
        for j in range(row.shape[0]):                            # nearest first: each column keeps what rises above all before it
            r = np.ceil(row[j] * Q)
            for x in np.nonzero(r < low)[0]:
                near[max(0, int(r[x])):int(low[x]), x] = j
            low = np.minimum(low, r)
        jj, ii = np.maximum(near, 0), np.broadcast_to(np.arange(N * Q) + 8 * Q, near.shape)
        h, f = H[jj, ii], face[jj, ii]
        lit = (f > 0.12) & (top[jj, ii] < h)

        def cells(a):
            return a.reshape(N, Q, N, Q).swapaxes(1, 2).reshape(N, N, Q * Q)

        def mean(a, of):
            return (cells(a) * cells(of)).sum(2) / np.maximum(cells(of).sum(2), 1)

        self.seen = cells(near >= 0).mean(2) >= 0.5
        self.height = mean(h, near >= 0)
        edges = np.cumsum([b[0] for b in beds])
        bed = np.clip(np.searchsorted(edges, h + 0.6 * (vn(ii / 4.0, jj / 2.0, 5, 4) - 0.5)), 0, len(beds) - 1)
        self.bed = np.stack([(cells(bed) == k).sum(2) for k in range(len(beds))]).argmax(0)
        on = cells(lit).mean(2) >= 0.5
        lone = on.copy()
        lone[1:-1] = (on[1:-1] != on[:-2]) & (on[1:-1] != on[2:])
        lone[0] = lone[-1] = False
        self.lit = on ^ lone                                     # no single specks of sun or shade down a face
        self.sun = np.where(on, 5.9 + 3.0 * mean(np.clip(f, 0, 1), lit), 7.2)
        self.shade = 2.0 + 2.2 * mean(np.clip(0.5 - 0.8 * f, 0, 1), ~lit)
        self.beds = beds


def ribs(ridges, every=4.6, drop=2.0, long=7.0, seed=3):
    """The ridges with small side ribs added by a fixed rule, about every `every` pixels on both sides of each crest, unlike in length and fall: this flutes the walls."""
    out, n = list(ridges), 0
    for r in ridges:
        for (x0, z0, h0), (x1, z1, h1) in zip(r, r[1:]):
            far = math.hypot(x1 - x0, z1 - z0)
            for i in range(max(1, int(round(far / every)))):
                n += 1
                a, b, c = (float(_hash(float(n), float(q), seed)) for q in (1, 2, 3))
                t = (i + 0.2 + 0.6 * a) * every / far
                h = h0 + t * (h1 - h0) - 1
                if t > 1 or h <= 6:
                    continue
                x, z = x0 + t * (x1 - x0), z0 + t * (z1 - z0)
                for way in (1, -1):
                    dx, dz = -(z1 - z0) / far * way + 0.5 * (b - 0.5), (x1 - x0) / far * way - 0.35
                    if dz <= 0.45:                               # none on the side turned away from us
                        size = long * (0.6 + 0.8 * (c if way > 0 else 1 - c))
                        out.append([(x, z, h), (x + dx * size, z + dz * size, h - drop * (0.7 + 0.7 * (b if way > 0 else a)) * size)])
    return out


def lay_land(T, L, line=-9.0, soft=4.0, haze=None, where=None, dim=0.0):
    """Paint a Land. line: the height down to which the sun has come (wandering a little), with a rose half-light `soft` rows deep above it; haze: (ramp, sun, shade, how much of the beds' contrast is left)
    paints a far wall in one hazy ramp instead of the beds' own."""
    up = np.clip((L.height + 5.0 * (vn(XX, YY * 0.5, 7.0, 31) - 0.5) - line) / soft, 0, 1) * L.lit
    on = L.seen if where is None else L.seen & where
    for k, (_, ramp, off) in enumerate(L.beds):
        if haze:
            name, sun, shade, part = haze
            T.put(on & (L.bed == k), name, whole(shade + (sun - shade) * up + part * (0.9 if ramp == 'sd_cream' else -0.9 if ramp == 'sd_rose' else 0), 2))
        else:
            T.put(on & (L.bed == k), ramp, whole(L.shade + (L.sun - L.shade) * up + off - dim, 1))


# ---- granite and trees

def needle(T, left, right, split, ramp='sd_granite', lit=7.6, dark=3.0, seed=1, sun=-1):
    """A granite needle or slab: its left and right edges and the line where sun meets shade, each a list of (row, column). Both sides are broken into long leaning facets of one tone each;
    the sunny side (-1 left, 1 right) has a lit rim and the shaded side a cool one. Keep one edge nearly sheer and the tip 2 px wide."""
    a, b, m = (np.round(np.interp(YY, [p[0] for p in q], [p[1] for p in q])) for q in (left, right, split))
    on = (YY >= left[0][0]) & (YY <= left[-1][0]) & (XX >= a) & (XX <= b)
    light = (XX <= m) if sun < 0 else (XX > m)
    lean = XX + 0.22 * YY
    j = np.floor(lean / 3.2)
    facet = _hash(j, np.floor((YY + 7 * _hash(j, 0 * j, seed)) / 11.0), seed + 1)
    s = np.where(light, lit + 1.6 * (facet - 0.5), dark + 1.8 * (facet - 0.5))
    rim = (XX == a) if sun < 0 else (XX == b)
    back = (XX == b) if sun < 0 else (XX == a)
    T.put(on, ramp, whole(np.where(rim, lit + 1.4, np.where(back, dark + 1.2, s)), 1))


def pine(T, x, foot, tall, wide=None, seed=0, light=0.0, sun=-1, bare=0.2):
    """A narrow ponderosa or spruce: short drooping boughs on alternate sides at unlike heights round a hidden stem, lit toward the sun (-1 left, 1 right), a bare trunk below. Under 6 px it is a soft pointed tuft."""
    wide = wide or max(2, tall * 0.42)
    crown = int(round(tall * (1 - bare)))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'sd_wood', 4.0 + light)
            continue
        u = (j + 1) / crown
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                edge = q >= reach - 0.8
                T.dot(x + side * q, y, 'sd_pine', whole(4.0 + (1.5 if side == sun else -0.9) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + (0.6 if edge and side == sun else 0) + light, 1))


# ---- grass and clover

def meadow(T, on, sun=0.0, clover=0.52, seed=12, sway=None, plain=None):
    """June grass in soft patches with drifts of yellow sweet clover, where the mask `on` is true. sun: 0 in shade to 1 in full low sun; clover: how rare the drifts are (0.4 many, 0.7 few);
    sway: steps added per pixel (a breeze); plain: a mask that stays quiet, shaded grass, for an animal to stand against."""
    up = 0 if sway is None else sway
    n = vn(XX * 0.5, YY * 1.5, 3.2, seed) + 0.35 * (vn(XX, YY, 1.3, seed + 2) - 0.5)
    T.put(on, 'sd_grass', whole(2.6 + 2.6 * (n - 0.2) + 1.6 * sun - 0.10 * np.maximum(0, YY - 50) + 0.6 * up, 1))
    size = np.clip((YY - 44) / 18, 0.25, 1)                      # drifts far off are smaller and flatter
    c = vn(XX * 0.34 / size ** 0.5, YY * 0.95 / size ** 0.5, 3.0, seed + 13) + 0.75 * (_hash(XX, YY, seed + 3) - 0.5) * 0.42
    drift = on & (c > clover)
    if plain is not None:
        drift &= ~plain
        T.put(on & plain, 'sd_grass', whole(2.0 + 0.8 * sun + 0.8 * (n > 0.62), 1))
    T.put(drift, 'sd_clover', whole(4.2 + 2.4 * np.clip((c - clover) * 5, 0, 1) + 1.3 * sun + up, 1))


# a sweet clover plant, drawn by hand: slim drooping spikes of yellow on thin branching stems. y yellow, p pale, o gold in shade, g stem, G leaf
SPRIG = {'tall': ['...p....', '...yo...', '..py..p.', '..yo..yo', '...y.py.', '.p.g.yo.', 'py.g.g..', 'yo.gg.p.', '.yog..yo', '..gg.gyo', '.Ggg.g..', '..GggG..', '...gG...'],
         'mid': ['..p...', '..yo..', '.py.p.', '.yo.yo', '..g.y.', 'p.g.g.', 'yo.gg.', '.ogg..', '.Gg.G.', '..gG..'],
         'low': ['.p...', '.yo..', 'py.p.', '.g.yo', '.ggy.', 'Gg.g.', '.gG..']}


def sprig(T, x, foot, size='tall', nod=0, sun=0.0, flip=False):
    """One near sweet clover plant, its lowest row on row foot; nod: columns its upper half leans in a breath of wind (the top rows most). Lay it over dark grass (sd_grass 1 to 2.5)."""
    rows = SPRIG[size]
    ink = dict(y=('sd_clover', 6.2 + 1.2 * sun), p=('sd_clover', 7.8 + 1.2 * sun), o=('sd_clover', 4.6 + 1.2 * sun), g=('sd_grass', 4.6 + 1.2 * sun), G=('sd_grass', 5.6 + 1.2 * sun))
    for j, row in enumerate(rows):
        T.sprite([row], x + (nod if j < len(rows) * 0.3 else int(nod / 2) if j < len(rows) * 0.6 else 0), foot - len(rows) + 1 + j, ink, flip=flip)


# ---- water

def water(T, top, bands, ramp='sd_water', seed=2):
    """Calm water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


def dashes(T, rows, p=0, ramp='sd_water', swell=0.9):
    """Level dashes of light lying still on water: rows of (row, [(first column, length), ...], step). Each row swells and dims by `swell` steps once a loop, one row after the other: the water glints."""
    for i, (y, marks, step) in enumerate(rows):
        for j, (x, long) in enumerate(marks):
            lift = swell * math.sin(2 * math.pi * p / BEATS + 1.9 * i + 2.3 * j)
            for q in range(x, x + long):
                T.dot(q, y, ramp, step + lift)


def slip(p, seed=0, reach=1.0):
    """How far each row of a reflection is shifted at pose p: whole pixels, in pairs of rows, each pair swaying once a loop."""
    pair = np.floor(np.arange(N) / 2)
    return np.round(reach * (0.9 * np.sin(pair * 2.4 + seed) + 0.7 * np.sin(2 * math.pi * p / BEATS + pair * 1.7))).astype(int)


def mirror(T, src, line, p=0, deep=20, ramp='sd_water', keep=(), low=1.0, span=6.5, squash=1.0, seed=3, gaps=0.5):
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


# ---- birds, animals and people

# a cliff swallow, 5 to 6 px, heading right: one long wing swept back and a short one. k back, b wing, w pale rump and breast, r rust throat
SWALLOW = {'up': ['bb....', '.bb...', 'wkkkk.', '..kwr.'], 'down': ['..b...', 'wkkkk.', '.bbwr.', 'bb....']}
SWALLOW_INKS = dict(k=('sd_steel', 1.6), b=('sd_steel', 3.0), w=('sd_white', 7.0), r=('sd_hide', 5.0))


def swallow(T, x, y, pose='up', flip=False):
    """A cliff swallow, its lowest row on row y, over plain sky or a pale far wall; pose 'up' or 'down', changed every second or third pose."""
    T.sprite(SWALLOW[pose], x, y, SWALLOW_INKS, flip=flip)


# small animals for a wide scene, facing left; letters j to s are steps 0 to 9 of sd_hide, w white, x eye
ANIMALS = {'bison': ['...mmm......', '..mnnnmm....', '.lnnnnnmlkk.', 'klmnnnmllkkk', 'kklmnmllllkk', 'jklllmkkkkk.', '.jk.lk..k.k.', '.....k..k.k.'],
           'deer': ['.o.o.....', 'xqpo.....', '.qpp.....', '..pppppp.', '..opppppw', '..oppwopw', '..o.n.o.n', '..o.n.o.n', '..m.l.m.l'],
           'prairie dog': ['.qq.', 'xqqo', '.rp.', 'prqo', '.rqo', '.rqp', '.m.mm'],
           'dog': ['.l...k', 'jllmmk', '.lmmm.', '.l..l.']}


def animal(T, kind, x, foot, flip=False, light=0.0):
    """A small bison (12 px), mule deer (9 px), prairie dog on its hind legs (5 by 7 px) or a person's dog (6 px), feet on row foot."""
    T.sprite(ANIMALS[kind], x, foot, inks('sd_hide', light=light, w=('sd_white', 8.0), x=('sd_hide', 0.4)), flip=flip)


# small plain people of today: h hair, s skin, c coat, d the coat's shade, t near leg, q far leg
PEOPLE = {'stand': ['hh.', 'hs.', 'dc.', 'dc.', 'sc.', 'qt.', 'qt.', 'qt.'], 'walk': ['.hh.', '.hs.', '.dc.', '.dcs', '.dc.', '.qt.', 'q.t.', 'q..t'],
          'behind': ['hh', 'hh', 'dc', 'dc', 'dc', 'qt', 'qt', 'qt'], 'far': ['.h', '.s', 'dc', 'dc', 'qt', 'qt'], 'sit': ['hh..', 'hs..', 'dc..', 'dcs.', 'dqtt', '...t']}
PEOPLE_INK = [dict(h=('sd_hide', 0.8), s=('sd_skin', 8.0), c=('sd_warm', 4.6), d=('sd_warm', 2.8), t=('sd_cool', 3.8), q=('sd_cool', 2.6)),
              dict(h=('sd_hide', 4.4), s=('sd_skin', 8.6), c=('sd_cool', 6.4), d=('sd_cool', 4.6), t=('sd_hide', 3.2), q=('sd_hide', 2.0)),
              dict(h=('sd_hide', 0.2), s=('sd_skin', 4.4), c=('sd_clover', 5.8), d=('sd_clover', 4.0), t=('sd_cool', 3.2), q=('sd_cool', 2.0))]


def person(T, x, y, pose='stand', look=0, flip=False, light=0.0):
    """A small plain person of 6 to 8 px, feet on row y: pose of PEOPLE, look of PEOPLE_INK; light=-2 or so at dusk."""
    T.sprite(PEOPLE[pose], x, y, PEOPLE_INK[look % len(PEOPLE_INK)], flip=flip, light=light)


# the ewe, 13 px from nose to rump, sunny side left: h horn, H its shade, e ear, t b coat, s coat in shade, w white, x eye, n nose, l near leg, d far leg, f hoof
EWE_BODY = ['..ttbbbbbb..', '..ttbbbbbbbw', '..tbbbbbbbww', '...tsbbbssww', '...ls.wws.lw', '...l.d.d..l.', '...l.d.d..l.', '...f.f.f..f.']
EWE_HEAD = {  # each drawing: rows, its first column, its last row above the body's first
    'left': (['...hhh...', '.eth..H..', 'ttttt....', 'txttt....', 'nwttt....', '..tttt...'], -1),
    'down': (['...hhh...', '.eth..H..', 'ttttt....', 'txttt....', 'nwttt....', '..tttt...'], -1),
    'back': (['..hhh....', '.H..hte..', '...ttttt.', '...tttxt.', '...tttwn.', '..ttss...'], 0)}
LAMB = {
    'stand': ['.e.....', 'txt....', 'nttbbbw', '..tbbbw', '..l..l.', '..l..l.'],
    'hop': ['.e.....', 'txt....', 'nttbbbw', '.ltbbbw', 'l....l.', '......l'],
    'look': ['.e.....', 'txt....', 'ntt....', '..tbbbw', '..bbbbw', '..l..l.', '..l..l.']}
EWE_INKS = dict(h=('sd_ewe', 9.0), H=('sd_ewe', 7.0), e=('sd_ewe', 5.4), t=('sd_ewe', 7.0), b=('sd_ewe', 6.2), s=('sd_ewe', 4.8), w=('sd_white', 8.8), x=('sd_ewe', 0.4), n=('sd_ewe', 3.4),
                l=('sd_ewe', 5.2), d=('sd_ewe', 3.4), f=('sd_ewe', 1.6))


def ewe(T, x, foot, head='left', light=0.0):
    """The bighorn ewe, 13 px, facing left, hooves on row foot; head: a drawing of EWE_HEAD."""
    rows, at = EWE_HEAD[head]
    T.sprite(EWE_BODY, x, foot, EWE_INKS, light=light)
    T.sprite(rows, x + at, foot - len(EWE_BODY) + 1, EWE_INKS, light=light)


def lamb(T, x, foot, pose='stand', flip=False, light=0.0):
    """The lamb, 7 px, hooves on row foot."""
    T.sprite(LAMB[pose], x, foot, dict(EWE_INKS, b=('sd_ewe', 7.4), t=('sd_ewe', 8.0), l=('sd_ewe', 6.0), n=('sd_ewe', 5.0)), flip=flip, light=light)


# ---- the picture

BEDS = [(4, 'sd_lilac', -0.4), (2.5, 'sd_rose', -0.3), (3, 'sd_cream', -0.8), (3, 'sd_rose', 0), (2, 'sd_lilac', 0), (3, 'sd_cream', -0.4), (3.5, 'sd_rose', -0.2), (3.5, 'sd_cream', -0.2), (3, 'sd_rose', 0),
        (2, 'sd_lilac', 0.3), (3.5, 'sd_cream', 0), (3, 'sd_rose', 0.2), (4, 'sd_cream', 0), (3, 'sd_rose', 0.2), (30, 'sd_cream', 0)]
BUTTE = [[(3, 36, 14), (7, 35, 24), (9, 34, 19), (12, 33, 31), (14.5, 32, 26), (17, 31, 38), (19.5, 30, 34), (23, 29, 50), (26, 29, 41), (29, 29, 45), (32, 30, 36), (36, 31, 37), (39, 32, 28), (43, 33, 25), (48, 35, 12)],
         [(23, 29, 50), (22, 25, 40), (21, 22, 41), (20, 19, 29), (19, 16, 26), (18, 12, 11), (17, 9, 2)], [(17, 31, 38), (14, 26, 27), (13, 23, 28), (11, 19, 16), (10, 15, 5)],
         [(12, 33, 31), (8, 28, 20), (6, 25, 21), (3, 20, 9)], [(7, 35, 24), (2, 31, 14), (-2, 27, 5)], [(29, 29, 45), (29, 25, 35), (30, 21, 36), (29, 17, 22), (28, 13, 19), (27, 9, 3)],
         [(21, 22, 41), (24.5, 18, 28), (24, 14, 17), (23, 10, 3)], [(36, 31, 37), (37, 27, 28), (38, 23, 29), (38, 19, 16), (37, 15, 5)], [(30, 21, 36), (33, 18, 21), (33, 14, 9)], [(43, 33, 25), (45, 28, 17), (46, 23, 7)],
         [(19, 16, 26), (15, 12, 17), (13, 9, 5)], [(29, 17, 22), (33, 12, 14), (35, 9, 3)], [(38, 19, 16), (42, 15, 9), (44, 12, 2)], [(11, 19, 16), (6, 15, 9), (4, 12, 2)], [(46, 23, 9), (49, 19, 3)], [(24, 14, 17), (26, 10, 9), (28, 7, 1)]]
SECOND = [[(53, 47, 12), (57, 46, 20), (59, 45, 18), (62, 44, 31), (64.5, 44, 25), (67, 44, 29), (73, 45, 25)], [(62, 44, 31), (61, 39, 21), (60, 35, 21), (58, 30, 8), (57, 26, 2)], [(67, 44, 29), (67, 39, 19), (66, 34, 17), (65, 30, 4)],
          [(73, 45, 25), (71, 38, 16), (70, 32, 4)]]
LEFT = [[(-8, 46, 20), (-3, 44, 24), (0, 44, 17), (4, 45, 12)], [(-3, 44, 24), (-3, 38, 14), (-1, 33, 4)]]
FAR = [[(-8, 30, 12), (-2, 30, 17), (3, 30, 13), (8, 30, 19), (15, 30, 14), (25, 30, 15), (34, 30, 14), (39, 30, 18), (42, 30, 15), (45, 30, 22), (48, 30, 17), (51, 30, 19), (55, 30, 14), (62, 30, 18), (72, 30, 13)],
       [(45, 30, 22), (44, 25, 14), (43, 21, 6)], [(39, 30, 18), (38, 25, 9)], [(51, 30, 19), (51, 25, 9)], [(8, 30, 19), (7, 25, 10)]]
# the face's land is lower: the great butte stands in the left side column, its long shoulder stays below the date, and the second butte climbs in the right side column
FACE_BUTTE = [[(-9, 34, 26), (-5, 33, 31), (-2, 32, 28), (1, 31, 36), (4, 30, 44), (6.5, 30, 34), (9, 30, 33), (11, 31, 24), (14, 32, 20), (17, 32, 22.5), (20, 32, 17), (24, 32, 21.5), (27, 33, 16), (31, 33, 18), (35, 34, 11), (40, 36, 5)],
              [(4, 30, 44), (4.5, 25, 34), (4, 21, 34), (3.5, 17, 21), (4, 13, 17), (3, 9, 3)], [(9, 30, 33), (10, 25, 22), (11, 21, 21.5), (11, 17, 13), (12, 12, 10), (12, 9, 2)], [(17, 32, 22.5), (17, 26, 16), (18, 21, 16), (18, 16, 9), (19, 11, 2)],
              [(24, 32, 21.5), (25, 26, 15), (25, 21, 14.5), (26, 16, 8), (26, 11, 2)], [(31, 33, 18), (32, 27, 12), (33, 22, 10), (33, 17, 2)], [(1, 31, 36), (-2, 25, 24), (-3, 20, 20), (-4, 14, 6)]]
FACE_SECOND = [[(43, 46, 8), (47, 45, 13), (50, 44, 11), (53, 44, 17), (56, 43, 24), (59.5, 43, 32), (62, 43, 25), (65, 43, 28), (72, 44, 26)], [(59.5, 43, 32), (58.5, 38, 22), (58, 34, 21), (56, 29, 11), (55, 25, 2)],
               [(65, 43, 28), (64.5, 38, 20), (63, 33, 19), (62, 29, 4)], [(53, 44, 17), (52, 38, 11), (50, 33, 3)], [(72, 44, 26), (69, 37, 16), (67, 32, 4)]]
FACE_FAR = [[(-8, 30, 8), (20, 30, 9), (28, 30, 11), (33, 30, 9), (37, 30, 13), (40, 30, 10), (43, 30, 15), (46, 30, 11), (49, 30, 13.5), (54, 30, 10), (72, 30, 8)], [(43, 30, 15), (42, 25, 8)], [(37, 30, 13), (36, 25, 6)], [(49, 30, 13.5), (49, 25, 6)]]
PLAN = {
    True: dict(sky=[(0, 0.25), (10, 1.75), (20, 4.25), (28, 6.5), (36, 8.5)], glow=(-4, 30, 26, 2.0, 0.55), land=BUTTE + SECOND + LEFT, base=59, clover=0.55, left=3, cast=40, far=FAR, far_base=51, birds=[(14, [(33, 20), (44, 11), (54, 8), (68, 4)], 4), (18, [(35, 24), (46, 17), (56, 11), (68, 9)], 4)],
               ewe=(37, 51), lamb=(57, 51),
               sprigs=[(1, 64, 'tall'), (9, 66, 'mid'), (15, 63, 'mid', True), (23, 66, 'tall'), (31, 65, 'low'), (37, 67, 'mid', True), (45, 66, 'low'), (51, 67, 'tall', True), (59, 65, 'mid')]),
}
PLAN[False] = dict(PLAN[True], sky=[(0, 2.0), (12, 2.75), (22, 4.5), (28, 6.0), (35, 8.5)], glow=(-4, 33, 22, 1.6, 0.4), land=FACE_BUTTE + FACE_SECOND, left=0, cast=7, far=FACE_FAR, birds=[(14, [(27, 33), (38, 31), (50, 33), (68, 33)], 4), (19, [(27, 35), (38, 32), (50, 33), (68, 33)], 4)])
# the near ledge: a low wall of the same beds, its top cut off flat
LEDGE = [[(32, 8, 7), (35, 9, 12), (45, 9, 13), (56, 10, 14), (72, 10, 14)], [(34, 9, 12), (32, 5, 5), (31, 3, 1)], [(40, 9, 12), (41, 4, 7), (40, 1, 1)], [(45, 9, 13), (44, 6, 5), (44, 4, 1)], [(53, 9, 13), (51, 4, 8), (50, 1, 1)],
         [(56, 10, 14), (57, 6, 6), (57, 4, 1)], [(64, 10, 14), (63, 4, 8), (62, 1, 1)]]
LEDGE_BEDS = [(2.4, 'sd_lilac', 0), (2.2, 'sd_rose', 0.2), (1.6, 'sd_cream', -0.3), (1.4, 'sd_rose', 0.3), (30, 'sd_cream', 0.3)]
QUIET = [(30, 50), (34, 44), (64, 40), (64, 51), (30, 55)]        # grass that stays plain and shaded, behind the animals


_LAND = {}


def lands(art):
    if art not in _LAND:
        P = PLAN[art]
        _LAND[art] = Land(ribs(P['land']), BEDS, P['base'], left=P['left'], cast=P['cast']), Land(ribs(P['far'], 4.0, 2.0, 5.0), BEDS, P['far_base'], steep=4.2), \
            Land(LEDGE, LEDGE_BEDS, 63.6, steep=5.0, cap=9.0, seed=5)
    return _LAND[art]


# the sunlight: the height down to which it has come at each turning point of the loop, as (pose, height); it slides from the tips to the grass, stays, and the shade climbs softly back
LIGHT = [(0, 10.0), (2, 10.0), (12, -9.0), (18, -9.0), (30, 10.0), (32, 10.0)]
# the lamb by pose: (drawing, columns from its own place, rows off the ledge, facing right); it hops to its mother's side, stands there, and goes home
HOPS = {4: ('look', 0, 0, False), 5: ('look', 0, 0, False), 6: ('hop', -2, 1, False), 7: ('stand', -3, 0, False), 8: ('hop', -5, 1, False), 9: ('stand', -6, 0, False),
        **{q: ('look' if q in (12, 13, 14) else 'stand', -6, 0, False) for q in range(10, 20)},
        20: ('stand', -6, 0, True), 21: ('hop', -4, 1, True), 22: ('stand', -3, 0, True), 23: ('hop', -1, 1, True), 24: ('stand', 0, 0, True), 25: ('stand', 0, 0, True)}
WATCH = range(5, 17)                  # the poses in which the ewe looks round at her lamb
WIND = dict(start=13, cross=9.0, rise=2.5, fall=5.0)


def breath(p, x):
    """A breath of wind at pose p in column x, 0 to 1: one a loop, from left to right, up quickly and back slowly."""
    t = p - WIND['start'] - WIND['cross'] * np.asarray(x, float) / N
    return np.where(t < WIND['rise'], ease(t / WIND['rise']), 1 - ease((t - WIND['rise']) / WIND['fall']))


def swallows(T, art, p):
    """Two cliff swallows leave the shaded wall of the great butte one after the other and fly off the panel on the right."""
    for start, path, step in PLAN[art]['birds']:
        q = p - start
        if 0 <= q and q * step <= N - 4 - path[0][0]:        # gone once only a scrap of it would show
            x = path[0][0] + q * step
            swallow(T, x, int(round(float(curve(path, x)))), 'up' if q // 2 % 2 == 0 else 'down')


def scene(art, p=0, line=None):
    P = PLAN[art]
    L, F, W = lands(art)
    line = float(np.interp(p, *zip(*LIGHT))) if line is None else line
    sun = float(ease((6 - line) / 13))
    T = Tones()
    sky(T, P['sky'], P['glow'])
    lay_land(T, F, 11, haze=('sd_cloud', 7.4, 4.4, 0.6))
    swallows(T, art, p)
    cover = 46 * ease((XX - 30) / 5) * ease((YY - 36.5 + 0.28 * (XX - 34) - 4 * (vn(XX, YY, 5.0, 17) - 0.5)) / 6) - 20       # the rock behind the animals keeps its violet shade all morning
    lay_land(T, L, np.maximum(line, cover))
    ground = L.seen & (YY >= 43.5 + 3.5 * vn(XX, 0 * XX, 4.2, 14)) & (L.height < 2.6 + 6.0 * (vn(XX, 0 * XX, 4.6, 9) - 0.45)) | (YY >= P['base'])
    meadow(T, ground, sun, P['clover'], plain=poly(QUIET), sway=np.round(breath(p, XX)))
    if art:                                                      # one small plus of grass in the clover loses its left arm
        T.step[53, 17], T.name[53, 17] = T.step[52, 17], T.name[52, 17]
    lay_land(T, W, 1.5 - 8 * sun, soft=3.0, where=W.height > 0.8)
    near = YY >= 59.5 - 1.6 * vn(XX, 0 * XX, 4.0, 6)
    T.put(near, 'sd_grass', whole(1.4 + 0.9 * (vn(XX, YY, 2.2, 7) > 0.55) + 0.9 * sun, 1))
    for x, foot, size, *flip in P['sprigs']:
        sprig(T, x, foot, size, int(round(1.4 * float(breath(p, x)))), sun, bool(flip))
    ewe(T, *P['ewe'], 'back' if p in WATCH else 'left', 0.3 * sun)
    pose, dx, up, right = HOPS.get(p, ('stand', 0, 0, False))
    lamb(T, P['lamb'][0] + dx, P['lamb'][1] - up, pose, right, 0.3 * sun)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sunrise')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_DARK, {n: range(round(v * 10) + 1) for n, v in SAFE_DARK.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == set(SAFE_DARK) == {n for n in pk.paint_kit.RAMPS if n.startswith('sd_')}
    skies = {'sunrise': [(y, pk.shade('sd_dawn', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
