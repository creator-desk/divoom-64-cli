"""teton-meadow: first sun on the Tetons over a meadow of balsamroot and lupine, the opener of the Wyoming series on a 64x64 LED panel.

The picture. One tall, leaning horn of blue-grey rock with two unlike lower peaks beside it rises straight from a flat meadow, with no foothills. Snow lies aslant in broken couloirs and a small glacier hangs on one
shoulder. The sun is just up, low on the left and behind us: the summits are alpenglow pink, the feet lie in clean blue shade. Below stand an old log barn with a lean-to on each side, a pronghorn, silver sagebrush,
drifts of yellow balsamroot and blue lupine, and large crisp flowers in the near corners.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The pink light slides down the peaks toward the snowfields while the pronghorn grazes; a mountain bluebird flies from one old fence post to
another; a breath of wind crosses the flowers; the pronghorn lifts its head and flares its white rump; the bird flies home and the light softly draws back.

The face. The great peak stands in the right side column, a lower one in the left, and the range dips below the date between them. Nothing at x 10-54 above row 28 changes: the rock there has the sun at all times.

For the rest of the series.

Text. Day: TEXT, a clock in night blue and a date in deep plum, dark on pale; every pixel behind it has relative luminance TEXT_MIN_LUMA or more. Dusk and night: TEXT_DARK, a clock in canvas cream and a date in
campfire amber, light on dark; TEXT_DARK_MAX_LUMA or less. SAFE and SAFE_DARK give each ramp's limit, and both are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). Light comes low from the left and behind us (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); over (one painting on another); poly (a mask); uncross (breaks small plus shapes); inks (a sprite's legend);
- sky (stops and a glow), steam (steam, mist, low cloud);
- Range (sharp mountains with couloirs: peak, glacier, and at, which lets the sun down to a row);
- far_pines, pine, sagebrush; balsamroot, balsam_leaf, lupine, fan, meadow (a whole flat meadow in drifts);
- barn, pronghorn, bluebird, animal (bison, elk, horse, dog), person (small plain people);
- water (level bands), dashes (glints), mirror (what stands above, turned over on the water's own ramp) with slip (its sway);
- log_wall, fire, firelight;
- breath (a breath of wind), curve, vn, ease, whole, colours, beat."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'teton-meadow'
FRAMES, SPEED = 48, 200
META = {"title": "Teton Meadow", "category": "nature",
        "description": "Pink first light slides down the Tetons in Wyoming over a meadow of yellow balsamroot and blue lupine, an old log barn and a grazing pronghorn. "
                       "#wyoming #mountains #pixelart"}
# the series' day pair, dark on pale: a clock in night blue and a date in deep plum
TEXT = ('#0E1C52', '#520C3A')
# the series' dusk and night pair, light on dark: a clock in canvas cream and a date in campfire amber
TEXT_DARK = ('#FFF6E0', '#FFC68C')
TEXT_MIN_LUMA, TEXT_DARK_MAX_LUMA = 0.29, 0.099
# the lowest step of each ramp that is safe behind TEXT, and the highest that is safe behind TEXT_DARK
SAFE = {'wy_dawn': 0.9, 'wy_day': 1.8, 'wy_evening': 2.4, 'wy_night': 8.7, 'wy_cloud': 1.4, 'wy_rock': 5.9, 'wy_alpenglow': 5.8, 'wy_snow': 1.6,
        'wy_pine': 6.9, 'wy_willow': 4.4, 'wy_meadow': 5.5, 'wy_sage': 4.4, 'wy_balsam': 2.5, 'wy_lupine': 5.7, 'wy_canyon': 3.8, 'wy_red': 5.9,
        'wy_travertine': 2.1, 'wy_spring_orange': 4.2, 'wy_spring_blue': 4.7, 'wy_water': 5.0, 'wy_water_evening': 4.6, 'wy_water_night': 7.7,
        'wy_log': 5.9, 'wy_white': 1.8, 'wy_steel': 6.0, 'wy_coat': 6.3, 'wy_fire': 4.5, 'wy_firelit': 6.7, 'wy_night_ground': 7.5, 'wy_skin': 5.5,
        'wy_warm': 5.0, 'wy_cool': 5.6}
SAFE_DARK = {'wy_dawn': None, 'wy_day': None, 'wy_evening': None, 'wy_night': 5.3, 'wy_cloud': None, 'wy_rock': 2.9, 'wy_alpenglow': 1.7,
             'wy_snow': None, 'wy_pine': 4.0, 'wy_willow': 1.6, 'wy_meadow': 2.4, 'wy_sage': 1.3, 'wy_balsam': 0.2, 'wy_lupine': 2.9,
             'wy_canyon': 1.3, 'wy_red': 2.8, 'wy_travertine': None, 'wy_spring_orange': 1.4, 'wy_spring_blue': 1.9, 'wy_water': 2.1,
             'wy_water_evening': 1.2, 'wy_water_night': 4.5, 'wy_log': 3.3, 'wy_white': None, 'wy_steel': 3.4, 'wy_coat': 3.8, 'wy_fire': 2.0,
             'wy_firelit': 4.2, 'wy_night_ground': 4.5, 'wy_skin': 2.9, 'wy_warm': 2.3, 'wy_cool': 3.1}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # dawn sky: clear morning blue (0-2), pale blue (3-4), lilac (5-6), alpenglow pink (7-8), peach cream (9-10)
    'wy_dawn': pk.make_ramp(['#4C84DE', '#78AAF0', '#A6CCF8', '#D2D2F2', '#F8C6D0', '#FFE0BC']),
    # high clear day sky: deep blue (0-1), sky blue (2-4), pale blue (5-6), silver (7-8), cream (9-10)
    'wy_day': pk.make_ramp(['#2E74D0', '#509AE8', '#82BEF6', '#B4DCFA', '#DEEEF8', '#FFF6E2']),
    # evening sky: blue (0-1), periwinkle (2-3), lilac (4-5), rose (6-7), apricot (8), gold (9-10)
    'wy_evening': pk.make_ramp(['#5470CC', '#8488DE', '#B898DA', '#F0A2BC', '#FFBE96', '#FFE0A0']),
    # dusk and night sky: ink blue (0-2), night blue (3-4), blue (5-6), violet (7-8), ember rose (9-10)
    'wy_night': pk.make_ramp(['#08123A', '#12245E', '#244086', '#4C5CAC', '#9478BC', '#F29C94']),
    # cloud, mist and steam: blue shade (0-2), silver blue (3-5), pearl (6-7), rose white (8), warm white (9-10)
    'wy_cloud': pk.make_ramp(['#5C74BC', '#86A0DA', '#B2C2EC', '#DCDAF2', '#FBE4E2', '#FFFAEE']),
    # mountain rock, granite, grey stone, blue-grey: navy shade (0-2), slate blue (3-4), blue grey (5-6), pale (7-8), sunlit (9-10)
    'wy_rock': pk.make_ramp(['#18264E', '#2E4678', '#4E6CA0', '#7C98C2', '#B2C6DC', '#F2EEE6']),
    # the same rock at first or last light: blue shade (0-3), mauve (4-5), rose (6), pink (7-8), peach (9-10)
    'wy_alpenglow': pk.make_ramp(['#20305C', '#465E90', '#7C7CB2', '#D8789E', '#FF9E94', '#FFDCBE']),
    # snow: blue shade (0-2), pale blue (3-4), lilac (5-6), pink (7-8), cream white (9-10)
    'wy_snow': pk.make_ramp(['#4A6CB8', '#7C9EDC', '#B0C6F2', '#E8C6E4', '#FFD6D2', '#FFFAF0']),
    # pine and spruce: ink blue (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'wy_pine': pk.make_ramp(['#0E1C46', '#123C5A', '#1C6258', '#408C56', '#90BC60', '#F0E694']),
    # willow, aspen, reeds: teal shade (0-2), leaf green (3-4), willow (5-6), yellow green (7-8), sunlit (9-10)
    'wy_willow': pk.make_ramp(['#123A56', '#1E6A64', '#4A9C5C', '#8CC458', '#CCE26C', '#FFF6B4']),
    # meadow grass: blue shade (0-1), teal (2-3), green (4-5), fresh green (6-7), sunlit (8-10)
    'wy_meadow': pk.make_ramp(['#14305E', '#17586A', '#2A8660', '#62B054', '#B4D666', '#FAF2A4']),
    # sagebrush and silver leaves: blue shade (0-2), blue green (3-4), silver green (5-7), pale silver (8), sunlit (9-10)
    'wy_sage': pk.make_ramp(['#24406E', '#3E6A88', '#6494A0', '#96BEB4', '#CADECA', '#FFF6DC']),
    # balsamroot yellow: rust heart (0-1), orange (2-3), gold (4-5), yellow (6-7), pale (8-10)
    'wy_balsam': pk.make_ramp(['#8A3A3C', '#D06E24', '#F6A41C', '#FFCC30', '#FFE76C', '#FFFAC8']),
    # lupine blue: indigo (0-1), blue violet (2-3), lupine blue (4-5), light (6-7), pale tip (8-10)
    'wy_lupine': pk.make_ramp(['#221C6C', '#3C34A6', '#5E5CDC', '#8C92F6', '#C2C8FF', '#FAF2FF']),
    # yellow canyon rock and ochre earth: plum shade (0-1), rust rose (2-3), ochre (4-5), canyon yellow (6-7), pale (8-10)
    'wy_canyon': pk.make_ramp(['#5A2C64', '#9C4C62', '#DA8448', '#F8BC50', '#FFDE88', '#FFF6D2']),
    # painted hills and red rock: wine shade (0-1), maroon (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'wy_red': pk.make_ramp(['#3A1A52', '#7A2A58', '#BC4450', '#EA7450', '#FFAA78', '#FFE2BC']),
    # travertine, pale stone, bare sand: blue shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), white (9-10)
    'wy_travertine': pk.make_ramp(['#5A64A6', '#8C8CC6', '#C6AECE', '#F0CEBC', '#FFE8C0', '#FFFBEA']),
    # hot-spring orange: brown red (0-1), rust (2-3), orange (4-5), amber (6-7), yellow (8), pale edge (9-10)
    'wy_spring_orange': pk.make_ramp(['#6A2444', '#B03C34', '#EC6A24', '#FF9C34', '#FFCC5C', '#FFF0B0']),
    # hot-spring water: deep blue heart (0-2), blue (3-4), turquoise (5-6), aqua green (7-8), yellow green edge (9-10)
    'wy_spring_blue': pk.make_ramp(['#0A2A78', '#0C56B4', '#128CD4', '#30C0CC', '#84E4BC', '#F0FAB8']),
    # river and lake by day: deep blue (0-2), blue (3-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'wy_water': pk.make_ramp(['#103068', '#1A5698', '#2C84C4', '#5CB2E0', '#A8DCF2', '#FCFAEE']),
    # river and lake in low sun: deep blue (0-1), blue (2-3), periwinkle (4-5), lilac rose (6-7), peach (8), gold shine (9-10)
    'wy_water_evening': pk.make_ramp(['#203C88', '#3E62B8', '#7886D6', '#C498D2', '#FFB2AA', '#FFE6AC']),
    # river and lake by night: ink (0-2), night blue (3-4), blue (5-6), lilac shine (7-8), fire shine (9-10)
    'wy_water_night': pk.make_ramp(['#08143C', '#122A68', '#244C94', '#5070BC', '#A290CC', '#FFC294']),
    # weathered logs, bark, boards, reins: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'wy_log': pk.make_ramp(['#2A1C4A', '#58345A', '#8E5850', '#C48A60', '#EEC088', '#FFECC4']),
    # canvas and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), canvas cream (7-8), white (9-10)
    'wy_white': pk.make_ramp(['#4C66B0', '#8098D2', '#B6C4EA', '#E6DEEE', '#FFEEDA', '#FFFEF4']),
    # steel, iron pots, tools, tyres: ink (0-2), slate blue (3-4), steel blue (5-6), pale steel (7-8), glint (9-10)
    'wy_steel': pk.make_ramp(['#0E183E', '#243A6C', '#466298', '#7896C2', '#B6CCE2', '#FFF0DA']),
    # animal coats and hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8), cream (9-10)
    'wy_coat': pk.make_ramp(['#1E143A', '#4C2844', '#8A4840', '#C27C4A', '#EAB47C', '#FFECCC']),
    # flames, coals, lamps, lit panes: plum (0-1), red (2-3), orange (4-5), amber (6-7), yellow (8), cream (9-10)
    'wy_fire': pk.make_ramp(['#4A1650', '#A02A50', '#EC5A30', '#FF9E30', '#FFD468', '#FFF8D2']),
    # ground, boards and cloth near a fire by night: night blue (0-1), plum violet (2-3), rose brown (4-5), copper (6), amber (7-8), cream (9-10)
    'wy_firelit': pk.make_ramp(['#101E52', '#322E6E', '#744272', '#C06A54', '#F4A850', '#FFE8A8']),
    # ground, sagebrush and rock by night, no fire: ink (0-1), blue (2-4), slate blue (5-6), silver blue (7-8), starlit (9-10)
    'wy_night_ground': pk.make_ramp(['#08143A', '#163060', '#2A5082', '#4E74A2', '#8AA2C8', '#D6DCF0']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'wy_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'wy_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'wy_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
})
FINE = ('wy_dawn', 'wy_day', 'wy_evening', 'wy_night')          # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.86, -0.51)                  # toward the sun on the panel (right, down): low on the left, off the panel and behind us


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


# ---- sky, cloud and steam

def sky(T, stops, glow=None, ramp='wy_dawn'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or a fire."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def steam(T, puffs, ramp='wy_cloud', light=0.0, seed=3):
    """Steam, mist or low cloud: puffs of (column, row, radius across, radius up, thickness 0 to 1), added into one thickness, from which each pixel takes its tone, so that it thins at the edge and never
    greys. Over dark pines or shaded rock it is pearl, its thin edge silver blue. Keep the puffs unlike and leaning one way; a still bank has a level foot."""
    thick = np.zeros((N, N))
    for x, y, a, b, k in puffs:
        thick += k * np.exp(-((XX - x) / a) ** 2 * 1.4 - ((YY - y) / b) ** 2 * 1.4)
    thick += 0.30 * (vn(XX, YY * 1.3, 3.4, seed) - 0.5) * (thick > 0.1)
    for least, step in ((0.30, 2.6), (0.46, 4.4), (0.64, 6.2), (0.86, 7.8)):
        T.put(thick > least, ramp, step + light)


# ---- mountains

class Range:
    """Mountains kept as a painting in their blue shade (T) and the steps the sun adds at each pixel (sun), so that first light can slide down them along one ramp and never grey."""

    def __init__(self):
        self.T, self.sun = Tones(), np.zeros((N, N))

    def peak(self, outline, faces=(), snow=(), shade=2.0, sun=5.4, seed=1, rough=0.8, ramp='wy_alpenglow', white='wy_snow', air=0.0, foot=N):
        """One sharp mountain, far ones first. outline: its corners (column, row), hand laid, one side steeper, shoulders on different rows. The whole starts as a face toward the sun; faces: (corners, shade step, sun steps)
        for spurs and hollows, each starting at a point on a ridge and widening downward. Every edge jogs a pixel and each face breaks into leaning slabs.
        snow: couloirs, each (line of (column, row), width at the top, width at the foot, gaps as rows left bare), lying aslant; air: steps of haze added toward the row `foot`."""
        on = poly(outline)
        jog = np.round(1.5 * (_hash(np.floor((YY + seed) / 3), 0 * YY, seed) - 0.5))
        tone, light, part = np.full((N, N), float(shade)), np.full((N, N), float(sun)), np.zeros((N, N))
        for i, (pts, s, up) in enumerate(faces):
            f = poly(pts, jog * (1 if i % 2 else -1))
            tone[f], light[f], part[f] = s, up, i + 1
        lean = np.where(_hash(part, 1, seed) > 0.4, 0.9, -0.7)
        slab = np.floor((YY + lean * XX + 20 * _hash(part, 2, seed) + 64) / (4 + np.floor(3 * _hash(part, 0, seed))))
        grain = _hash(part, slab, seed + 3) - 0.5
        haze = air * np.clip((YY - foot + 12) / 12, 0, 1)
        self.T.put(on, ramp, whole(tone + rough * grain + haze, 2))
        self.sun[on] = (light * (1 + 0.28 * grain * (light > 2)))[on]
        for line, w0, w1, bare in snow:
            y0, y1 = line[0][1], line[-1][1]
            u = (YY - y0) / max(1, y1 - y0)
            mid = np.round(np.interp(YY, [q[1] for q in line], [q[0] for q in line]))
            patch = on & (YY >= y0) & (YY <= y1) & (XX >= mid) & (XX < mid + np.maximum(1, np.round(w0 + (w1 - w0) * u))) & ~np.isin(YY, bare)
            dark = light < 2
            self.T.put(patch, white, whole(np.where(dark, 1.6, 2.8) + 0.8 * (XX == mid) - 0.6 * u, 2))
            self.sun[patch] = np.where(dark, 0.8, 5.0)[patch]

    def glacier(self, pts, step=3.6, sun=3.0, cracks=()):
        """A small hanging glacier: a tilted patch, pale above and bluer toward its snout, cracks: short slanting lines (column, row, length)."""
        on = poly(pts) & (self.T.step >= 0)
        top = min(p[1] for p in pts)
        self.T.put(on, 'wy_snow', whole(step - 0.35 * (YY - top), 2))
        self.sun[on] = sun
        for x, y, long in cracks:
            for q in range(long):
                self.T.dot(x + q, y + q // 2, 'wy_snow', 0.4)

    def at(self, line, soft=4.0, lit=None):
        """The painting with the sun down to the row `line` (wandering a little), its edge `soft` rows deep; below it stays the blue shade. lit: a mask that has the sun at all times."""
        edge = line + 2.6 * (vn(XX, 0 * XX, 4.5, 5) - 0.5)
        if lit is not None:
            edge = np.where(lit, 99, edge)
        out = Tones()
        over(out, self.T)
        out.step = np.where(out.step >= 0, np.clip(out.step + whole(self.sun * ease((edge - YY) / soft + 0.5), 2), 0, 9.6), -1)
        return out


# ---- trees, sagebrush and grass

def far_pines(T, line, tall=2.4, step=2.4, seed=1, light=0.0):
    """A far belt of pines: line, its foot as (column, row) points; a closed dark band with a soft uneven top, never single tips."""
    foot = np.round(np.interp(XX, *zip(*line)))
    top = foot - np.round(tall * (0.65 + 0.75 * vn(XX, 0 * XX, 3.4, seed)))
    row = top[0].copy()
    row[1:-1] = np.maximum(row[1:-1], np.minimum(top[0, :-2], top[0, 2:]))                # no tip one column wide
    top = np.broadcast_to(row, (N, N))
    T.put((YY >= top) & (YY <= foot), 'wy_pine', whole(step + light + 0.9 * (YY == top) + 0.8 * (vn(XX, YY, 2.2, seed + 3) - 0.5), 2))


def pine(T, x, foot, tall, wide=None, seed=0, light=0.0, sun=-1, bare=0.14):
    """A narrow lodgepole pine or spruce: drooping boughs on alternate sides at unlike heights round a hidden stem, lit toward the sun (-1 left, 1 right), a short bare trunk. light=-3 or so at dusk."""
    wide = wide or max(2, tall * 0.44)
    crown = int(round(tall * (1 - bare)))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'wy_log', max(0.6, 3.0 + light))
            continue
        u = (j + 1) / crown
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                edge = q >= reach - 0.8
                T.dot(x + side * q, y, 'wy_pine', whole(3.8 + (1.6 if side == sun else -1.0) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + (0.7 if edge and side == sun else 0) + light, 1))


def sagebrush(T, x, foot, wide, tall, light=0.0, seed=0, ramp='wy_sage'):
    """One silver sagebrush: overlapping round tufts, wider than tall, pale at the upper left, dark between the tufts, its lowest row ragged. light=-3 or so in shade."""
    tufts = [(0.0, 0.50, 0.50), (-0.34, 0.36, 0.34), (0.34, 0.34, 0.36), (-0.12, 0.76, 0.32), (0.22, 0.70, 0.28)]
    for i, (u, v, r) in enumerate(tufts):
        cx, cy, rx, ry = x + u * wide, foot + 0.5 - v * tall, max(1.0, r * wide * 0.62), max(0.9, r * tall)
        d = ((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2
        on = (d <= 1.0 + 0.5 * (_hash(XX, YY, seed + i) - 0.5)) & (YY <= foot - (_hash(XX, 0 * XX, seed + 9) > 0.6))
        lit = -0.7 * (XX - cx) / rx - (YY - cy) / ry
        T.put(on, ramp, whole(np.select([lit > 0.55, lit > -0.15], [6.6, 5.0], 3.2) + light, 1))


# ---- flowers

# a balsamroot head, like a small wild sunflower: y petal, p petal in the light, o petal in shade, h orange heart, k its dark edge. Petals are uneven and notched, the heart off the middle
BALSAM = {'open': ['..pp..y..', '.ppy.yyy.', '..pyyyy..', 'ppyhhyyyy', 'pyyhhkyyo', '..yykyy..', '.yyyyyoo.', '.yy.yy.o.', '....oo...'],
          'turned': ['..pp.y.', 'p.pyyyy', '.pyyhky', 'pyyhhyo', '.yyyyoo', '..yo.o.'],
          'small': ['.p.y.', 'pyyyo', '.yhky', 'pyyyo', '..o.y'],
          'tiny': ['.py.', 'pyhy', '.yyo'],
          'bud': ['.p.', 'pyy', '.gg']}
# its broad silver leaves, one way up (flip for the other): L pale side, l the other half, r rib, d shade
BALSAM_LEAF = {'big': ['.......L', '.....LLr', '...LLLrl', '..LLLrll', '.LLLrlll', 'LLLrlll.', 'LLrllld.', 'Lrllld..', '.rldd...', 'r.......'],
               'mid': ['.....LL', '...LLrl', '.LLLrll', 'LLLrll.', 'LLrlld.', '.rldd..', 'r......'],
               'low': ['...LLLLL', '.LLLrrrl', 'LLrrlll.', '.rllld..']}


def balsamroot(T, x, y, kind='open', light=0.0, flip=False):
    """A balsamroot head, its lowest row on row y: kind of BALSAM. The two large ones get a dark line round them, so that petals stay apart from what is behind."""
    if kind in ('open', 'turned'):
        rows = [r[::-1] if flip else r for r in BALSAM[kind]]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        T.dot(x + i + a, y - len(rows) + 1 + j + b, 'wy_meadow', 1.4)
    T.sprite(BALSAM[kind], x, y, dict(y=('wy_balsam', 6.2), p=('wy_balsam', 7.6), o=('wy_balsam', 4.2), h=('wy_balsam', 3.0), k=('wy_balsam', 1.6), g=('wy_sage', 4.6)), flip=flip, light=light)


def balsam_leaf(T, x, y, kind='big', light=0.0, flip=False):
    """One broad arrow-shaped silver leaf of balsamroot, its lowest row on row y."""
    T.sprite(BALSAM_LEAF[kind], x, y, dict(L=('wy_sage', 6.6), l=('wy_sage', 4.4), r=('wy_sage', 7.8), d=('wy_sage', 2.4)), flip=flip, light=light)


# wild lupine spikes, loose whorls on a stem: t pale tip, v blue, w white-lipped bloom, d blue in shade, g stem
LUPINE = {'tall': ['..t..', '..v..', '.tv..', '.vvd.', '..d..', '.vvd.', 'tvvd.', '..d..', 'tvvvd', '.vwdd', '..d..', 'tvvvd', 'vvwvd', '..dd.', '..g..', '..g..'],
          'mid': ['..t.', '.tv.', '.vd.', '..d.', 'tvvd', '.wvd', '..d.', 'tvvd', '.vd.', '..g.'],
          'small': ['.t.', 'tvd', '.d.', 'tvd', 'vwd', '.g.'],
          'tiny': ['t.', 'vd', 'vd']}


def lupine(T, x, foot, size='tall', light=0.0, nod=0, flip=False):
    """A blue wild lupine spike, its lowest row on row foot; nod: columns its upper half leans in the wind."""
    rows = LUPINE[size]
    ink = dict(t=('wy_lupine', 7.6), v=('wy_lupine', 5.2), w=('wy_lupine', 9.0), d=('wy_lupine', 3.2), g=('wy_meadow', 5.0))
    for j, row in enumerate(rows):
        T.sprite([row], x + (nod if j < len(rows) * 0.5 else 0), foot - len(rows) + 1 + j, ink, flip=flip, light=light)


def fan(T, x, y, light=0.0):
    """A lupine's open leaf: seven slim fingers from one point, 7 by 4 px, over dark ground."""
    T.sprite(['..l.L..', '.l.lL.L', 'l.llLL.', '..dld..'], x - 3, y, dict(L=('wy_meadow', 6.4), l=('wy_meadow', 5.0), d=('wy_meadow', 3.4)), light=light)


# ---- the meadow

def meadow(T, top, seed=5, sway=None, warm=0.0, plain=None, yellow=0.60, blue=0.60, deep=1.0, foot=N + 3):
    """A wide flat meadow from row `top` to the panel's foot: grass in soft patches, and drifts of balsamroot, lupine and silver sagebrush as tufts on a jittered lattice, specks far off and small plants nearer.
    sway: columns of wind at each pixel (0 to 1), which nods the flowers and lightens the grass; warm: steps of low sun on the nearest rows; plain: a mask with no flowers, for an animal or a path;
    yellow, blue: how rare each flower is (0.4 many, 0.7 few); deep: how much darker the ground gets toward us; foot: the row where these flowers end and larger ones, laid by hand, begin."""
    up = np.zeros((N, N)) if sway is None else sway
    u = np.clip((YY - top) / (N - top), 0, 1)
    on = YY >= top
    n = vn(XX * 0.35, YY * 1.1, 3.0, seed) + 0.3 * (vn(XX, YY, 1.5, seed + 2) - 0.5)
    T.put(on, 'wy_meadow', whole(4.6 - 2.0 * deep * u ** 0.8 + 2.0 * (n - 0.5) + 0.8 * up + warm * u, 1))
    y, row = top + 1.0, 0
    while y < foot:
        d = (y - top) / (N - top)
        gap = 1.8 + 5.4 * d
        for i in range(int(N / gap) + 2):
            a, b, c = (float(_hash(float(i), float(row), seed + q)) for q in (11, 12, 13))
            x = (i + 0.5 * (row % 2) + 0.7 * (a - 0.5)) * gap
            r = int(round(y + (b - 0.5) * (0.6 + 1.2 * d)))
            q = int(round(x))
            if not (0 <= q < N and top <= r < N) or (plain is not None and plain[r, q]):
                continue
            gold = float(vn(x * 0.10 / (0.45 + d), y * 0.34 / (0.45 + d) ** 0.7, 1.0, seed + 21))
            cool = float(vn(x * 0.11 / (0.45 + d), y * 0.36 / (0.45 + d) ** 0.7, 1.0, seed + 33))
            lit = round(1.2 * float(up[r, q]) + warm * d + 1.2 * (c - 0.5), 0)
            nod = int(round(float(up[r, q]))) if d > 0.35 else 0
            if gold > yellow and gold - yellow > cool - blue:
                if d < 0.2:
                    T.dot(q, r, 'wy_balsam', 5.4 + lit)
                    if c > 0.4:
                        T.dot(q + 1, r, 'wy_balsam', 4.6 + lit)
                elif d < 0.5:
                    T.sprite(['.p.', 'yyo'] if c > 0.5 else ['py..', '.oyo'], q + nod, r, dict(y=('wy_balsam', 6.0), p=('wy_balsam', 7.4), o=('wy_balsam', 4.0)), light=lit)
                else:
                    T.sprite(['ll.', '.ld'], q, r + 1, dict(l=('wy_sage', 4.6), d=('wy_sage', 3.0)), light=warm * d)
                    balsamroot(T, q + nod, r, 'tiny', lit, c > 0.5)
            elif float(vn(x * 0.09 / (0.45 + d), y * 0.40 / (0.45 + d) ** 0.7, 1.0, seed + 47)) > 0.5 and max(gold - yellow, cool - blue) < -0.04:
                if d < 0.2:
                    T.sprite(['Ll'] if c > 0.4 else ['L'], q, r, dict(L=('wy_sage', 6.4), l=('wy_sage', 5.0)), light=0.6 * lit)
                else:
                    T.sprite(['.Ll', 'Llld', '.dd.'] if c > 0.5 else ['Ll.', 'lLld'], q - 1, r, dict(L=('wy_sage', 6.6), l=('wy_sage', 5.0), d=('wy_sage', 3.4)), light=0.6 * lit)
            elif cool > blue:
                if d < 0.2:
                    T.dot(q, r, 'wy_lupine', 5.2 + lit)
                elif d < 0.4:
                    T.sprite(['v', 'd'], q + nod, r, dict(v=('wy_lupine', 6.0), d=('wy_lupine', 4.0)), light=lit)
                else:
                    lupine(T, q, r + 1, 'tiny' if c > 0.4 else 'small', 0.5 * lit, nod)
        y += 1.2 + 3.0 * d
        row += 1


# ---- the barn

# an old log barn seen a little from its left: R roof in the low sun, r its worn edge, e the dark under the eaves, L l courses of logs, S s the same on the lean-tos, d the open door and the loft hatch
BARN = ['....rrrrrr........',
        '...RRRRRRer.......',
        '...RRRRReLLr......',
        '..RRRRRRelllr.....',
        '..RRRRReLddLLr....',
        '..RRRRRelddllr....',
        '.RRRRReLLLLLLLr...',
        'rrrrrrellllllllrrr',
        '.SSSSSeLdddLLLeSSr',
        '.ssssseldddllless.',
        '.SSSSSeLdddLLLeSS.',
        '.ssssseldddllless.']
BARN_INKS = dict(R=('wy_log', 6.0), r=('wy_log', 8.0), e=('wy_log', 1.2), L=('wy_log', 5.2), l=('wy_log', 3.4), S=('wy_log', 4.2), s=('wy_log', 2.6), d=('wy_log', 0.2))


def barn(T, x, foot, light=0.0):
    """The old log barn, 18 by 12 px, its lowest row on row foot: a steep gable with a lower lean-to roof on each side."""
    T.sprite(BARN, x, foot, BARN_INKS, light=light)


# ---- animals and a bird

# the pronghorn facing right: b back in the light, t tan, u tan in shade, w white, k horn, e ear, x eye, m muzzle, n near leg, f far leg. Its neck and head are drawn whole for each pose
PRONG_BODY = ['.bbbbbbt..', 'wtttttttt.', 'wwttttttt.', 'wwtttttuw.', '.uwwwwwu..', '.n.f..n.f.', '.n.f..n.f.', '.n.f..n.f.']
PRONG_HEAD = {  # each drawing: rows, its first column, how many rows its last one lies below the body's first
    'up': (['..k...', '..kk..', '..k...', '.ettt.', '..txtm', '..wttm', '.tww..', 'bttt..', 'ttww..'], 6, 1),
    'mid': (['....k.', '....kk', '.t.ek.', 'ttttt.', 'twwtxt', 'ttttmm', '.ww...'], 7, 3),
    'low': (['tt....', 'ttt...', 'twtk..', '.wtekk', '..ttk.', '..ttx.', '...tt.', '...mm.'], 7, 7)}
PRONG_INKS = dict(b=('wy_coat', 7.6), t=('wy_coat', 6.2), u=('wy_coat', 4.8), w=('wy_white', 8.8), k=('wy_coat', 0.4), e=('wy_coat', 5.0), x=('wy_coat', 0.2), m=('wy_coat', 2.0), n=('wy_coat', 5.4), f=('wy_coat', 3.6))


def pronghorn(T, x, foot, head='up', flash=0, flip=False, light=0.0):
    """A pronghorn, 12 px long, facing right, hooves on row foot; head: 'up', 'mid' or 'low' (grazing); flash=1 raises the white hairs of its rump. Give it a plain pale patch of sagebrush or grass."""
    rows, at, down = PRONG_HEAD[head]
    top, wide = foot - len(PRONG_BODY) + 1, 12
    T.sprite(PRONG_BODY, x + (2 if flip else 0), foot, PRONG_INKS, flip=flip, light=light)
    T.sprite(rows, x + (wide - at - len(rows[0]) if flip else at), top + down, PRONG_INKS, flip=flip, light=light)
    if flash:
        for q, r in ((0, 0), (-1, 1), (-1, 2), (2, 2), (-1, 3)):
            T.dot(x + (wide - 1 - q if flip else q), top + r, 'wy_white', 9.4)


# a mountain bluebird, 6 to 7 px, facing right: b back, B wing, p pale breast, k bill and eye
BLUEBIRD = {'sit': ['..bb.', '..bbk', '.bbp.', 'Bbpp.', 'Bb...', 'B....'],
            'look': ['.bb..', 'kbb..', '.bbp.', 'Bbpp.', 'Bb...', 'B....'],
            'rise': ['BB.....', '.BB.bb.', '..bbbbk', 'BBbpp..'],
            'glide': ['....bb.', 'BBbbbbk', '..Bpp..', '.BB....', 'BB.....']}
BLUEBIRD_INKS = dict(b=('wy_day', 3.0), B=('wy_day', 0.6), p=('wy_white', 7.0), k=('wy_steel', 0.6))


def bluebird(T, x, y, pose='sit', flip=False, light=0.0):
    """A mountain bluebird, its lowest row on row y: 'sit', 'look', and in flight 'rise' and 'glide'. Over shaded green, never over lupines or sky."""
    T.sprite(BLUEBIRD[pose], x, y, BLUEBIRD_INKS, flip=flip, light=light)


# ---- water

def water(T, top, bands, ramp='wy_water', seed=2):
    """Calm water in broad level bands: bands of (first row, step). Each edge between two bands is broken into long level dashes over two rows."""
    s = np.full((N, N), float(bands[0][1]))
    for row, step in bands[1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, seed) > 0.55), step, s)
    T.put(YY >= top, ramp, s)


def dashes(T, rows, p=0, ramp='wy_water', swell=0.9):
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


def mirror(T, src, line, p=0, deep=20, ramp='wy_water', keep=(), low=1.0, span=6.5, squash=1.0, seed=3, gaps=0.5):
    """What stands above a waterline turned over in calm water. src: a painting (Tones) of that thing alone; line: its waterline, a row or (column, row) points; deep: the rows after which it is gone.
    Every colour is laid along the water's own ramp by its brightness (from step `low`, `span` steps up), so that it never turns khaki; ramps named in `keep` (house paint, a tent) stay themselves, two steps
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


# ---- logs, stones' light and fire

def log_wall(T, x0, x1, top, foot, light=0.0, deep=2, seed=1, ramp='wy_log'):
    """A wall of squared logs from column x0 to x1 and row top to foot: each course `deep` rows of wood, lit on its upper row, over one dark row of chinking, every log of two or three tones along its length; the ends stand
    out by turns at the corners. Leave the door to one side."""
    k, part = np.divmod(YY - top, deep + 1)
    on = (YY >= top) & (YY <= foot) & (XX >= x0 + (k % 2)) & (XX <= x1 - ((k + 1) % 2))
    tone = 4.6 + 1.0 * (part == 0) + 1.4 * (_hash(np.floor((XX + 5 * k) / 9), k, seed) - 0.5)
    T.put(on, ramp, whole(np.where(part == deep, 2.0, tone) + light, 1))


# a small camp fire: r red, o orange, a amber, y yellow, c cream; two drawings by turns
FLAMES = [['..o..', '.oa..', '.ayo.', 'rayao', 'oycya', '.ayo.'], ['...o.', '..ao.', '.oya.', 'raayr', 'oyyca', '.oya.']]


def fire(T, x, foot, p=0):
    """A small camp fire, 5 by 6 px, uneven tongues over two crossing logs laid flat; changed on the shared beat."""
    for q in range(-1, 6):
        T.dot(x + q, foot + 1 - (q > 3), 'wy_log', 1.6 + (q % 3 == 0))
    T.sprite(FLAMES[p // 2 % 2], x, foot, dict(r=('wy_fire', 2.6), o=('wy_fire', 4.4), a=('wy_fire', 6.2), y=('wy_fire', 7.8), c=('wy_fire', 9.4)))


def firelight(x, y, reach=16.0, steps=5.0, flat=0.45):
    """The steps a fire at (x, y) adds at each pixel, for Tones.lay(lift=..., only=('wy_firelit', ...)): a soft pool, flatter than wide on the ground (flat), in half steps."""
    return whole(steps * np.exp(-((XX - x) / reach) ** 2 - ((YY - y) / (flat * reach)) ** 2), 2)


# ---- small animals and people

# small animals for a wide scene, facing left; letters j to s are steps 0 to 9 of wy_coat, w white, x eye
ANIMALS = {'bison': ['...mmm......', '..mnnnmm....', '.lnnnnnmlkk.', 'klmnnnmllkkk', 'kklmnmllllkk', 'jklllmkkkkk.', '.jk.lk..k.k.', '.....k..k.k.'],
           'elk': ['m..m.......', '.mm........', '.lml.......', 'kkl........', '.kll.......', '..lkoooooo.', '..loooooooq', '...noooonnq', '...n.m..n.m', '...n.m..n.m', '...m.l..m.l'],
           'elk grazing': ['...oooooo..', '.lkoooooooq', 'kll.oooonnq', 'kl.n.m..n.m', 'kk.n.m..n.m', '...m.l..m.l'],
           'horse': ['.kl.........', 'kmml........', 'mmmkl.......', 'm.mmkmmmmm..', '..mmmmmmmmkk', '..mmmmmmmm.k', '...mllllmm.k', '...m.l..m.l.', '...m.l..m.l.', '...k.k..k.k.'],
           'dog': ['.l...k', 'jllmmk', '.lmmm.', '.l..l.']}


def animal(T, kind, x, foot, flip=False, light=0.0):
    """A small bison (12 px), elk with its head up or grazing (11 px), horse (12 px) or a person's dog (6 px), feet on row foot. light moves the coat along wy_coat: -2 a black horse, 2 a buckskin."""
    T.sprite(ANIMALS[kind], x, foot, inks('wy_coat', w=('wy_white', 8.0), x=('wy_coat', 0.4)), flip=flip, light=light)


# small plain people of today: h hair, s skin, c coat, d the coat's shade, t near leg, q far leg
PEOPLE = {'stand': ['hh.', 'hs.', 'dc.', 'dc.', 'sc.', 'qt.', 'qt.', 'qt.'], 'walk': ['.hh.', '.hs.', '.dc.', '.dcs', '.dc.', '.qt.', 'q.t.', 'q..t'],
          'behind': ['hh', 'hh', 'dc', 'dc', 'dc', 'qt', 'qt', 'qt'], 'far': ['.h', '.s', 'dc', 'dc', 'qt', 'qt'], 'sit': ['hh..', 'hs..', 'dc..', 'dcs.', 'dqtt', '...t']}
PEOPLE_INK = [dict(h=('wy_coat', 0.8), s=('wy_skin', 8.0), c=('wy_warm', 4.6), d=('wy_warm', 2.8), t=('wy_cool', 3.8), q=('wy_cool', 2.6)),
              dict(h=('wy_coat', 4.4), s=('wy_skin', 8.6), c=('wy_cool', 6.4), d=('wy_cool', 4.6), t=('wy_coat', 3.2), q=('wy_coat', 2.0)),
              dict(h=('wy_coat', 0.2), s=('wy_skin', 4.4), c=('wy_sage', 6.4), d=('wy_sage', 4.4), t=('wy_cool', 3.2), q=('wy_cool', 2.0))]


def person(T, x, y, pose='stand', look=0, flip=False, light=0.0):
    """A small plain person of 6 to 8 px, feet on row y: pose of PEOPLE, look of PEOPLE_INK; light=-2 or so at dusk."""
    T.sprite(PEOPLE[pose], x, y, PEOPLE_INK[look % len(PEOPLE_INK)], flip=flip, light=light)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.0), (10, 1.25), (20, 2.75), (30, 4.5), (37, 6.5)], foot=38,
        peaks=[
            # the blunt double peak on the left
            dict(outline=[(-2, 40), (-2, 21), (1, 20), (3, 18), (5, 17.4), (7, 15), (9, 13), (11, 13.6), (12, 16), (14, 16.4), (15, 19), (17, 21), (19, 25), (22, 28), (25, 33), (30, 40)], seed=4, shade=2.2, sun=5.0,
                 faces=[([(11, 12), (34, 12), (34, 40), (15, 40), (16, 33), (13, 28), (13, 22), (10, 18)], 1.2, 0.8),
                        ([(3, 18), (6, 23), (5, 29), (8, 40), (0, 40), (2, 30), (1, 24)], 1.4, 1.2), ([(15, 21), (19, 28), (24, 40), (19, 40), (17, 30)], 2.2, 3.4)],
                 snow=[([(8, 16), (6, 22), (3, 28)], 1, 2, (20,)), ([(12, 20), (14, 26), (17, 33)], 1, 2, (24, 30)), ([(11, 27), (9, 34)], 1, 1, ())]),
            # the saw-edged one on the right, running off the panel
            dict(outline=[(42, 40), (46, 33), (48, 28), (50, 26), (52, 22), (53, 22.6), (55, 18), (56, 18.4), (58, 14.6), (60, 14), (61, 17), (63, 18), (66, 23), (66, 40)], seed=9, shade=2.2, sun=5.0,
                 faces=[([(60.4, 12), (70, 12), (70, 40), (57, 40), (59, 32), (57, 26), (60, 20)], 1.2, 0.8), ([(52, 22), (54, 28), (53, 34), (55, 40), (49, 40), (51, 32)], 1.4, 1.2)],
                 snow=[([(57, 19), (55, 25), (51, 31)], 1, 2, (23,)), ([(61, 22), (62, 28), (60, 34)], 1, 2, (26,))]),
            # the great one: a leaning horn, its left side stepped, its right side sheer down to a shoulder
            dict(outline=[(11, 40), (15, 36), (18, 33), (20, 29), (22, 28), (23, 24), (26, 21), (27, 17), (30, 15.4), (30.6, 11), (33, 9), (34, 5), (36, 3.6), (37, 1.4), (39.4, 1.4), (40.4, 5), (42, 7), (42.4, 11), (45, 14), (45.4, 18),
                          (48, 20), (50, 21), (51, 25), (54, 29), (56, 34), (60, 40)], seed=2, shade=2.6, sun=5.6, rough=1.3,
                 faces=[([(39.4, 0), (70, 0), (70, 40), (40, 40), (42, 33), (39, 27), (41, 21), (38, 15), (39.4, 9)], 1.2, 0.9),
                        ([(34, 8), (36, 14), (33, 20), (35, 27), (32, 33), (34, 40), (25, 40), (28, 32), (27, 26), (31, 19), (31.6, 13)], 1.6, 2.2),
                        ([(26, 21), (27, 27), (23, 34), (25, 40), (16, 40), (21, 33)], 1.5, 1.4),
                        ([(44, 14), (46, 20), (49, 25), (48, 31), (52, 40), (45, 40), (45, 30), (43, 22)], 2.6, 3.6),
                        ([(37, 28), (41, 34), (42, 40), (35, 40), (36, 34)], 1.7, 1.8), ([(23, 31), (26, 36), (25, 40), (20, 40)], 3.0, 4.0), ([(50, 27), (54, 33), (57, 40), (52, 40)], 2.4, 3.0)],
                 snow=[([(36, 7), (34, 13), (31, 20), (27, 27)], 1, 2, (11, 18)), ([(38, 17), (36, 24), (33, 31)], 1, 3, (22,)), ([(42, 11), (42, 18), (41, 25)], 1, 1, (15,)), ([(24, 25), (21, 33)], 1, 2, ()), ([(30, 31), (27, 37)], 1, 2, (34,))]),
        ],
        ice=dict(pts=[(46, 24), (50, 26), (54, 31), (53, 34), (50, 32), (47, 29)], cracks=[(48, 27, 2), (50, 30, 3)]),
        barn=(42, 47), prong=(8, 54), posts=[(29, 57, 8), (39, 58, 7)], sage=[(61, 49, 8, 4, 1), (2, 46, 7, 4, 2)],
        light=[(0, 22), (2, 22), (12, 33), (17, 33), (30, 22), (32, 22)]),
}
PLAN[False] = dict(
    PLAN[True], sky=[(0, 1.0), (12, 2.0), (22, 3.5), (30, 5.25), (40, 7.0)], foot=42, barn=(40, 50), prong=(9, 57), posts=[(28, 59, 8), (37, 60, 8)], sage=[(61, 52, 8, 4, 1), (2, 48, 7, 4, 2), (50, 56, 7, 5, 4)],
    peaks=[
        dict(outline=[(-2, 44), (-2, 25), (1, 24), (3, 21), (5, 19), (7, 18.6), (8, 21), (10, 22), (11, 25), (14, 28), (16, 32), (20, 36), (26, 44)], seed=4, shade=2.2, sun=5.0,
             faces=[([(7, 17), (30, 17), (30, 44), (10, 44), (11, 37), (8, 32), (9, 26), (6, 22)], 1.2, 0.8), ([(1, 24), (4, 31), (2, 37), (5, 44), (-2, 44), (-1, 32)], 1.4, 1.2)],
             snow=[([(4, 23), (2, 29), (0, 34)], 1, 2, (26,)), ([(9, 27), (11, 33), (14, 39)], 1, 2, (31,))]),
        dict(outline=[(10, 44), (16, 39), (19, 35), (22, 34), (24, 31), (26, 30.6), (28, 29), (30, 31), (32, 31.6), (35, 35), (39, 38), (44, 44)], seed=9, shade=2.4, sun=4.6, air=0.6, foot=42,
             faces=[([(28.6, 28), (48, 28), (48, 44), (29, 44), (30, 38), (27, 34)], 1.5, 0.8)], snow=[([(26, 32), (24, 37)], 1, 2, ()), ([(30, 34), (33, 39)], 1, 1, ())]),
        dict(outline=[(26, 44), (31, 40), (34, 38), (37, 34), (40, 32), (42, 28), (44.6, 26), (46.6, 21), (48, 17), (50, 14.6), (51, 10), (53, 8), (54, 4.6), (55.4, 3.4), (56, 1.4), (58.6, 1.4), (59.6, 5), (61, 8), (61.4, 12),
                      (64, 15), (66, 17), (66, 44)], seed=2, shade=2.6, sun=5.6, rough=1.3,
             faces=[([(58.8, 0), (70, 0), (70, 44), (57, 44), (60, 36), (57, 30), (59, 23), (56.6, 16), (58, 9)], 1.2, 0.9),
                    ([(53, 9), (54.6, 16), (51, 22), (53, 30), (49, 37), (51, 44), (41, 44), (45, 35), (44, 30), (49, 21), (50.6, 14)], 1.6, 2.2),
                    ([(42, 29), (43, 36), (39, 44), (30, 44), (37, 38)], 1.5, 1.4), ([(63, 15), (65, 24), (64, 34), (66, 44), (61, 44), (61, 34), (60, 24)], 2.6, 3.6),
                    ([(54, 32), (58, 38), (59, 44), (52, 44)], 1.7, 1.8), ([(41, 35), (44, 40), (43, 44), (37, 44)], 3.0, 4.0)],
             snow=[([(55, 7), (53, 14), (49, 22), (45, 30)], 1, 2, (12, 20)), ([(57, 18), (55, 27), (51, 35)], 1, 3, (25,)), ([(61, 11), (61, 19), (60, 27)], 1, 1, (17,)), ([(41, 32), (37, 40)], 1, 2, ())]),
    ],
    ice=dict(pts=[(61, 27), (66, 30), (66, 36), (63, 34)], cracks=[(63, 31, 3)]),
    light=[(0, 30), (2, 30), (12, 36.5), (17, 36.5), (30, 30), (32, 30)])
# the near corners by hand, far to near: (what, column, lowest row, kind, flipped). Leaves first, then the spikes and heads over them
NEAR = [('leaf', 11, 66, 'big', False), ('leaf', -3, 59, 'mid', True), ('leaf', 2, 68, 'mid', False), ('leaf', 45, 66, 'big', True), ('leaf', 59, 65, 'mid', False), ('leaf', 53, 69, 'mid', True),
        ('fan', 33, 64, '', False), ('fan', 42, 62, '', False),
        ('lupine', 23, 64, 'tall', False), ('lupine', 18, 67, 'mid', False), ('lupine', 43, 64, 'tall', True), ('lupine', 33, 66, 'small', False), ('lupine', 28, 66, 'small', True),
        ('head', -3, 57, 'open', False), ('head', 4, 64, 'open', False), ('head', -4, 66, 'turned', True), ('head', 55, 59, 'open', True), ('head', 50, 65, 'turned', True), ('head', 60, 65, 'small', False)]
WIND = dict(start=13, cross=9.0, rise=2.5, fall=4.5)


def breath(p, x):
    """A breath of wind at pose p in column x, 0 to 1: one a loop, from left to right, up quickly and back slowly."""
    t = p - WIND['start'] - WIND['cross'] * np.asarray(x, float) / N
    return np.where(t < WIND['rise'], ease(t / WIND['rise']), 1 - ease((t - WIND['rise']) / WIND['fall']))


_RANGE = {}


def mountains(art):
    if art not in _RANGE:
        R = Range()
        for q in PLAN[art]['peaks']:
            R.peak(**q)
        ice = PLAN[art]['ice']
        R.glacier(ice['pts'], cracks=ice['cracks'])
        _RANGE[art] = R
    return _RANGE[art]


def near(T, p, light=0.0):
    for what, x, y, kind, flip in NEAR:
        nod = int(round(float(breath(p, x))))
        if what == 'leaf':
            balsam_leaf(T, x, y, kind, light, flip)
        elif what == 'fan':
            fan(T, x, y, light)
        elif what == 'lupine':
            lupine(T, x, y, kind, light, nod, flip)
        else:
            balsamroot(T, x + nod, y, kind, light, flip)


# what the pronghorn does: the pose from which each drawing holds, and the poses in which its rump flares
HEADS = [(0, 'up'), (5, 'mid'), (6, 'low'), (16, 'mid'), (17, 'up')]
FLARE = (19, 20, 23, 24)


# the bluebird by pose: (drawing, columns and rows from its perch on the left post, facing left); it crosses to the other post, looks about and flies home
BIRD = {7: ('rise', 1, -2, False), 8: ('glide', 4, -4, False), 9: ('rise', 5, -3, False), 24: ('rise', 5, -3, True), 25: ('glide', 3, -4, True), 26: ('rise', 1, -2, True)}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    over(T, mountains(art).at(float(np.interp(p, *zip(*P['light']))), lit=None if art else (YY < 28) & (XX > 9) & (XX < 55)))
    f = P['foot']
    x, y = P['prong']
    plain = (XX > x - 2) & (XX < x + 13) & (YY > y - 15 + 5 * (XX < x + 5)) & (YY < y + 2)
    (a, b, h), (c, d, g) = P['posts']
    plain |= (XX > a - 4) & (XX < c + 4) & (YY > b - h - 7) & (YY <= b - h + 2) | (np.abs(XX - a - 0.5) < 4) & (YY > b - h) & (YY <= b) | (np.abs(XX - c - 0.5) < 4) & (YY > d - g) & (YY <= d)
    meadow(T, f, sway=np.round(breath(p, XX)), warm=0.8, plain=plain, yellow=0.46, blue=0.49, foot=60)
    T.put((XX > x - 4) & (XX < x + 24 + 8 * (vn(0 * XX, YY, 2.0, 6) - 0.5)) & (np.abs(YY - y + 10 - 0.1 * (XX - x)) < 5.4 + 5 * (vn(XX, 0 * XX, 4.0, 8) - 0.5)) & (YY > f + 1) & np.isin(T.name, [T.index('wy_meadow')]), 'wy_meadow', whole(5.6 + 1.6 * (vn(XX * 0.5, YY, 2.6, 3) - 0.5), 1))
    far_pines(T, [(0, f + 1), (20, f), (40, f + 1), (63, f)], 2.6)
    barn(T, *P['barn'])
    for q, r, wide, tall, s in P['sage']:
        sagebrush(T, q, r, wide, tall, -0.6, s)
    pronghorn(T, x, y, [h for q, h in HEADS if p >= q][-1], int(p in FLARE))
    for q, r, tall in P['posts']:
        T.put((XX >= q) & (XX <= q + 1) & (YY <= r) & (YY > r - tall + (XX > q)), 'wy_log', 6.4 - 2.6 * (XX > q))
    T.put((YY >= 59 + 2.5 * np.sin(XX / 10.2 + 2.4)), 'wy_meadow', whole(1.4 + 0.9 * (vn(XX, YY, 2.2, 7) > 0.55), 1))
    near(T, p)
    pose, dx, dy, left = BIRD.get(p) or (('look' if p in (3, 4) else 'sit', -1, 0, False) if p < 24 and p < 7 or p > 26 else ('look' if p in (15, 16) else 'sit', c - a - 2, d - g - b + h, p > 19))
    uncross(T)
    bluebird(T, a + dx, b - h + dy, pose, left)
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
    assert set(SAFE) == set(SAFE_DARK) == {n for n in pk.paint_kit.RAMPS if n.startswith('wy_')}
    skies = {'sunrise': [(y, pk.shade('wy_dawn', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
