"""lobster-boat-dawn: hauling a lobster trap at sunrise, the opener of the Maine series on a 64x64 LED panel.

The picture. A small working lobster boat, white with a teal band and a dark red bottom, lies on deep blue-green water with her bow toward the rising sun. One person in orange oilskin bibs and a blue life jacket leans at
the rail over a yellow wire trap that streams with water; green traps are stacked at the stern. A red, white and teal buoy floats beside the sun's broken gold path, a herring gull stands on the wheelhouse roof and
another flies by. Spruce islands on pink granite, one of them far and blue, stand behind in thin silver fog, under a salt-blue sky that warms through rose to butter yellow.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The trap rests on the rail, dripping, while the fisher reaches in; it goes back over the side with a splash, and its rope runs after it;
rings spread and calm; the rope comes taut, hand over hand, the trap breaks the surface and climbs to the rail again. The swell lifts bow, waterline and buoy twice.

The face. The sea lies eight rows lower, and the second gull hangs on the wind beside the clock. Nothing at x 10-54 above row 28 changes.

For the rest of the series.

Text. Pale skies: TEXT, a clock in deep sea blue and a date in lobster red, dark on pale; every pixel behind it has relative luminance TEXT_MIN_LUMA or more. Dusk and night: TEXT_LIGHT, a clock in warm white and a date
in butter yellow, light on dark; TEXT_LIGHT_MAX_LUMA or less. SAFE and SAFE_LIGHT give each ramp's limit, and both are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). The light comes low from the right, beyond the subject (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); over; poly (a mask); uncross (breaks small plus shapes); inks (a sprite's legend);
- sky, streaks (thin level clouds), fog_band, island and far_island;
- swell (read by boat, buoy, waterline and reflections), sea, gold_path, rings, mirror, drips, splash;
- boat with wheelhouse_ink, trap, fisher, line (ropes), buoy, gull;
- spruce, broadleaf, ledge, surf, glow, milky_way, pads, small_boat, person;
- curve, vn, ease, whole, colours, beat."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lobster-boat-dawn'
FRAMES, SPEED = 48, 200
META = {"title": "Hauling Traps", "category": "nature",
        "description": "At sunrise a lobster boat idles by a striped buoy while its skipper hauls a dripping trap to the rail, gulls waiting, with spruce islands behind, in Maine. "
                       "#maine #lobster #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sea blue and a date in lobster red
TEXT = ('#0C2450', '#5C0A2A')
# the series' light pair, for dusk and night: a clock in warm white and a date in butter yellow
TEXT_LIGHT = ('#FFF8E6', '#FFDA78')
TEXT_MIN_LUMA, TEXT_LIGHT_MAX_LUMA = 0.302, 0.119
SAFE = {'me_morning': 2.4, 'me_sunrise': 1.3, 'me_golden': 1.1, 'me_dusk': 6.7, 'me_night': 8.2, 'me_fog': 0.7, 'me_sea': 5.7, 'me_surf': 4.6, 'me_tidal': 3.5, 'me_lake': 7.4,
        'me_foam': 1.3, 'me_granite': 4.8, 'me_ledge': 7.5, 'me_weed': 5.4, 'me_spruce': 7.8, 'me_leaf': 4.4, 'me_meadow': 5.2, 'me_berry': 6.0, 'me_lily': 5.3, 'me_shingle': 4.8,
        'me_wood': 5.7, 'me_white': 2.3, 'me_red': 6.7, 'me_teal': 5.7, 'me_oilskin': 4.3, 'me_lamp': 5.1, 'me_canvas': 2.4, 'me_moose': 7.1, 'me_gull': 5.4, 'me_skin': 5.6}
SAFE_LIGHT = {'me_morning': None, 'me_sunrise': None, 'me_golden': None, 'me_dusk': 3.5, 'me_night': 6.4, 'me_fog': None, 'me_sea': 3.4, 'me_surf': 2.3, 'me_tidal': 1.2, 'me_lake': 5.4,
              'me_foam': None, 'me_granite': 2.1, 'me_ledge': 5.0, 'me_weed': 3.1, 'me_spruce': 5.5, 'me_leaf': 2.0, 'me_meadow': 2.6, 'me_berry': 3.7, 'me_lily': 2.7, 'me_shingle': 2.2,
              'me_wood': 3.4, 'me_white': 0.1, 'me_red': 3.6, 'me_teal': 3.2, 'me_oilskin': 2.1, 'me_lamp': 3.2, 'me_canvas': None, 'me_moose': 4.8, 'me_gull': 3.5, 'me_skin': 3.3}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # salt-blue morning sky: salt blue (0-2), clear blue (3-4), pale blue (5-6), silver (7-8), cream (9-10)
    'me_morning': pk.make_ramp(['#2F6AB8', '#5592D6', '#86B8EA', '#B6D8F2', '#DDEBF0', '#FFF6E0']),
    # sunrise sky: salt blue (0-2), pale blue (3-4), rose (5-6), peach (7-8), butter yellow (9-10)
    'me_sunrise': pk.make_ramp(['#3F7CC6', '#74AAE2', '#B0CDEC', '#F4C6D0', '#FFCBA2', '#FFE99C']),
    # golden-hour sky: blue (0-1), periwinkle (2-3), rose cream (4-5), apricot (6-7), gold (8), pale gold (9-10)
    'me_golden': pk.make_ramp(['#4C80CC', '#94ACE2', '#E6C4D2', '#FFC298', '#FFD676', '#FFF0AE']),
    # blue-dusk sky: night blue (0-1), dusk blue (2-4), periwinkle (5-6), lilac (7-8), apricot (9-10)
    'me_dusk': pk.make_ramp(['#16245C', '#26408C', '#4566B4', '#7E88CC', '#C49CC8', '#FFC4A4']),
    # night sky and the Milky Way: ink (0-1), night blue (2-4), slate violet (5-6), lilac (7-8), cream (9-10)
    'me_night': pk.make_ramp(['#060C2A', '#0E1C4A', '#20346E', '#48528E', '#9086B8', '#F6E6DA']),
    # silver fog: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'me_fog': pk.make_ramp(['#6C8CC0', '#94AED4', '#B8CAE4', '#D6E0EE', '#F0EEF2', '#FFFAEE']),
    # deep Atlantic water and the sun's path on it: deep blue-green (0-2), blue-green (3-5), pale aqua (6-7), rose (8), butter gold (9-10)
    'me_sea': pk.make_ramp(['#07283F', '#0D4A68', '#20748C', '#62AABA', '#F2C8B2', '#FFE492']),
    # green surf: deep green (0-2), sea green (3-5), light through a wave (6-7), foam (8-10)
    'me_surf': pk.make_ramp(['#0A3A4C', '#126460', '#2A9A80', '#72CCA4', '#BCECCC', '#F8FFF0']),
    # clear tidal water over stone: deep (0-1), teal (2-3), jade (4-5), pale jade (6), stone seen through it (7-8), shine (9-10)
    'me_tidal': pk.make_ramp(['#1C4862', '#2F7C84', '#5CB2A4', '#A2D4B8', '#E4DABA', '#FFF2D6']),
    # calm dark lake water: ink (0-2), blue black (3-4), deep blue (5), lake blue (6-7), silver (8-10)
    'me_lake': pk.make_ramp(['#06142E', '#0C2646', '#164664', '#3A7490', '#8CAEC8', '#F0E4DE']),
    # foam and spray: blue shade (0-2), pale blue (3-4), pale aqua (5-6), white (7-10)
    'me_foam': pk.make_ramp(['#4A7CB0', '#7CAED0', '#ACD4E4', '#D4ECF0', '#F4F8F4', '#FFFFFA']),
    # pink granite: violet shade (0-2), mauve (3-4), rose (5-6), pink granite (7-8), sunlit (9-10)
    'me_granite': pk.make_ramp(['#3A3464', '#6C5486', '#A87896', '#DCA09E', '#F8C8B0', '#FFEAD4']),
    # dark wet ledge rock: ink (0-1), slate blue (2-4), blue grey (5-6), wet shine (7-10)
    'me_ledge': pk.make_ramp(['#101A38', '#232F54', '#3E4A74', '#6670A0', '#9CA2C8', '#E4DCE6']),
    # rockweed gold: plum (0-1), russet (2-3), amber brown (4-5), gold (6-7), pale gold (8-10)
    'me_weed': pk.make_ramp(['#2E2046', '#6A3A38', '#AC6424', '#DC9A22', '#F6CA4C', '#FFF2A4']),
    # spruce: ink blue (0-1), blue spruce (2-3), spruce green (4-5), light green (6-7), sunlit tips (8-10)
    'me_spruce': pk.make_ramp(['#071A34', '#0C3244', '#14504C', '#2C7650', '#74A85C', '#DCDC90']),
    # birch and maple leaf: blue shade (0-1), deep green (2-3), leaf green (4-5), yellow green (6-7), sunlit (8-10)
    'me_leaf': pk.make_ramp(['#0C3A4C', '#1A6C58', '#44A048', '#94CC4C', '#DCEA74', '#FFFAC0']),
    # fern, meadow and blueberry leaf: blue shade (0-1), blue green (2-3), fern green (4-5), fresh green (6-7), sunlit (8-10)
    'me_meadow': pk.make_ramp(['#103250', '#175C5C', '#2E8C5C', '#6CBA68', '#BCDC84', '#FAF4B4']),
    # ripe blueberries, and denim or any blue cloth: ink (0-1), deep blue (2-3), blue (4-5), powder blue (6-8), bloom (9-10)
    'me_berry': pk.make_ramp(['#161C4A', '#2A3A80', '#4860B4', '#7C94D6', '#B4C8EE', '#EEF0FA']),
    # lily pads: deep water green (0-2), pad green (3-5), light green (6-7), shine (8-10)
    'me_lily': pk.make_ramp(['#0C2E48', '#145A5C', '#268A62', '#5EB674', '#A8DC98', '#ECF8CC']),
    # weathered shingle: violet shade (0-2), slate lilac (3-4), silver lilac (5-7), sunlit (8-10)
    'me_shingle': pk.make_ramp(['#2E3060', '#54588C', '#8082B0', '#B0AACA', '#DECED4', '#FFF0DC']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'me_wood': pk.make_ramp(['#2A1C44', '#5C3852', '#94624E', '#C8945C', '#F0C88C', '#FFEECA']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-5), lilac white (6-7), warm white (8-10)
    'me_white': pk.make_ramp(['#3E5CA0', '#6E90C8', '#A4BEE4', '#D2DCF0', '#FFF0DC', '#FFFEF6']),
    # red and coral paint: wine (0-1), dark red (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'me_red': pk.make_ramp(['#3A0E34', '#7C1A3C', '#C42C34', '#F0543E', '#FF9A78', '#FFDCC0']),
    # teal paint of boats and buoys, and green cloth: navy (0-1), deep teal (2-3), teal (4-5), aqua (6-7), pale (8-10)
    'me_teal': pk.make_ramp(['#0A2444', '#0E4C66', '#127C84', '#36AEA4', '#8CDCC8', '#E8FAEC']),
    # oilskins, orange and yellow paint, yellow trap wire, warm cloth: wine (0-1), rust (2-3), orange (4-5), amber (6), yellow (7-8), pale (9-10)
    'me_oilskin': pk.make_ramp(['#4E1A3A', '#A83428', '#EE6A1C', '#FFA81C', '#FFDC48', '#FFF6B0']),
    # lamps and lit windows, and whatever stands in lamplight: night blue (0-1), plum (2), brick rose (3-4), orange (5-6), butter (7-8), cream (9-10)
    'me_lamp': pk.make_ramp(['#1C2258', '#5A3068', '#BC5850', '#FF9C38', '#FFD66C', '#FFF6D0']),
    # sail canvas: violet shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), white (9-10)
    'me_canvas': pk.make_ramp(['#5A5C96', '#8C88B8', '#C4B4CC', '#EED2C4', '#FFEACC', '#FFFBEE']),
    # moose, beaver, dark fur and hair: ink (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'me_moose': pk.make_ramp(['#1A1230', '#3E2438', '#6E4440', '#A46E4E', '#D6A678', '#FAE0B8']),
    # gull and loon, black and white: black (0-1), slate (2-4), back of a gull (5-6), pale grey (7-8), white (9-10)
    'me_gull': pk.make_ramp(['#0A1024', '#2A3450', '#5C6C90', '#98A8C8', '#D4DCEA', '#FFFFFA']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'me_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
})
FINE = ('me_morning', 'me_sunrise', 'me_golden', 'me_dusk', 'me_night')          # ramps laid in quarter steps; the others in half steps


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


SUN = (-0.80, -0.60)                  # toward the sun on the panel (right, down): low on the left, off the panel and behind us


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




# ---- sky, fog and islands

def sky(T, stops, glow=None, ramp='me_sunrise'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def streaks(T, marks, lift=1.0, ramp='me_sunrise'):
    """Thin level clouds lit from below: marks of (first column, row, length); each takes the sky's own ramp `lift` steps further on, its ends a step softer."""
    for x, y, long in marks:
        for q in range(x, x + long):
            if 0 <= q < N and 0 <= y < N:
                T.dot(q, y, ramp, T.step[y, q] + lift * (0.5 if q in (x, x + long - 1) else 1))


def fog_band(T, row, x0, x1, deep=2, light=0.0, seed=3, ramp='me_fog'):
    """A thin silver band of fog at an island's foot, from column x0 to x1, its lowest row on `row`: level, thickest low down, its ends and its top ragged. Never a wash."""
    for x in range(x0, x1 + 1):
        u = min(x - x0, x1 - x) / 5.0
        tall = min(deep, int(round(deep * min(1, u) + 1.1 * (float(vn(x, 0, 3.6, seed)) - 0.5))))
        for j in range(tall):
            T.dot(x, row - j, ramp, (6.0 if j == 0 else 7.5) + light)


def island(T, foot, trees, rock, light=0.0, ramp='me_spruce', stone='me_granite', haze=None, sun=1, seed=1):
    """A low spruce island. foot: the waterline row; trees: hand-laid (column, height above the foot, half width), unlike heights, pointed crowns that widen downward and run together; rock: (column, height) points
    of the granite along the shore, highest at the ends. haze=(ramp, step): a far island in one flat tone instead."""
    shore = np.round(np.interp(np.arange(N), [r[0] for r in rock], [r[1] for r in rock], left=0, right=0)).astype(int)
    for k, (x, tall, half) in enumerate(trees):
        for j in range(tall):
            for side in (-1, 1):
                part = (j + (1 if side > 0 else 0) + k) % 3                             # drooping boughs, out of step on the two sides
                reach = 0 if j < 2 else int(round(half * (j / (tall - 1)) ** 0.9 * (0.62, 0.86, 1.15)[part] + 0.15))
                for q in range(0, reach + 1):
                    edge = q == reach and q > 0
                    step = 2.6 + (1.0 if side == sun else -0.9) * (q > 0) + (1.8 if edge and side == sun and part else 0) - 0.9 * j / tall
                    if haze:
                        T.dot(x + side * q, foot - tall + j, haze[0], haze[1])
                    else:
                        T.dot(x + side * q, foot - tall + j, ramp, whole(step + light, 1))
    for x in range(N):
        for j in range(shore[x]):
            top = j == shore[x] - 1
            crack = _hash(float(x // 3), float(j), seed) < 0.3
            if haze:
                T.dot(x, foot - 1 - j, haze[0], haze[1] + 0.5)
            else:
                T.dot(x, foot - 1 - j, stone, (6.6 if top else 4.6) - (1.8 if crack else 0) + light)


def far_island(T, foot, outline, name='me_morning', step=1.8, seed=4):
    """A far island in one flat blue: outline, hand-laid (column, height) points of its low wooded back; its top is ragged by a single pixel, so it never reads as a row of towers."""
    tall = np.interp(np.arange(N), [a for a, _ in outline], [b for _, b in outline], left=0, right=0)
    for x in range(N):
        for j in range(int(round(tall[x] + (0.9 * float(_hash(float(x // 2), 1.0, seed)) - 0.3 if tall[x] > 1 else 0)))):
            T.dot(x, foot - 1 - j, name, step)


# ---- water

def swell(p, x=0.0, cycles=2, wave=46.0):
    """The slow swell at pose p in column x, -1 to 1. Boat, buoy, waterline and reflections all read it, so they rock together."""
    return np.sin(2 * math.pi * cycles * p / BEATS - 2 * math.pi * np.asarray(x, float) / wave)


def sea(T, top, p=0, far=5.0, near=1.4, lift=0.8, ramp='me_sea', seed=2, on=None):
    """Open water from the horizon `top`: one ramp from `far` to `near`, with long low swells that draw together toward the horizon and roll one place nearer in a loop."""
    q = np.clip(YY - top, 0, None)
    deep = 5.2 * np.log(q / 3.0 + 1)
    wander = 1.5 * (vn(XX / 9.0, YY / 2.2, 1.0, seed) - 0.5) + 0.5 * (vn(XX / 3.0, YY, 1.0, seed + 1) - 0.5)
    roll = np.sin(2 * math.pi * (deep * 0.62 + wander * 0.55 - p / BEATS))
    s = np.interp(q, [0, 3, 12, N - top], [far, far - 0.9, (far + near) / 2 - 0.3, near]) + lift * np.where(roll > 0.45, 1, np.where(roll < -0.5, -0.8, 0))
    T.put((YY >= top) if on is None else on, ramp, whole(s, 2))


def gold_path(T, x, rows, p=0, ramp='me_sea', only=('me_sea',)):
    """The sun's broken path on the water below column x. rows: hand-laid (row, [(first column from x, length), ...], step); each dash swells and dims by a step once a loop, one after another."""
    for i, (y, marks, step) in enumerate(rows):
        for j, (a, long) in enumerate(marks):
            up = (0.7 if step > 8 else 0.4) * math.sin(2 * math.pi * (p / BEATS + 0.31 * i + 0.43 * j))
            for q in range(x + a, x + a + long):
                if 0 <= q < N and 0 <= y < N and T.names[T.name[y, q]] in only:
                    T.dot(q, y, ramp, whole(step + up if step > 8 else min(6.5, step + up), 2))


def rings(T, x, y, age, ramp='me_sea', light=3.4):
    """Rings on the water round (x, y), `age` poses after something went in: one or two near and far arcs, open at the sides, that widen and fade over 9 poses."""
    for lag in (0, 3):
        t = age - lag
        if not 0 <= t <= 7:
            continue
        a, b = 3.0 + 1.6 * t, 1.0 + 0.42 * t
        for q in range(-int(a), int(a) + 1):
            if abs(q) > 0.86 * a or _hash(float(q + 30), float(lag), 5) < 0.12 * t:
                continue
            for side in (-1, 1):
                r, c = int(math.floor(y + side * b * math.sqrt(1 - (q / a) ** 2) + 0.5)), x + q
                if 0 <= c < N and 0 <= r < N and T.names[T.name[r, c]] == ramp:
                    T.dot(c, r, ramp, min(6.8, whole(T.step[r, c] + light * (1 - t / 9.0) * (1 if side > 0 else 0.6), 2)))


def mirror(T, src, line, p=0, deep=12, squash=1.6, ramp='me_sea', low=1.6, span=5.0, gaps=0.45, keep=(), seed=3):
    """What floats, turned over in the water in front of it. src: its own painting (Tones); line: the waterline row; every colour goes on the water's own ramp by its brightness, so it never turns khaki, and the
    ramps in `keep` stay themselves, darker; rows sway in pairs with the swell, and plain water opens between level pieces toward us."""
    im = np.zeros((N, N, 3))
    src.lay(im)
    g = (im @ np.array([0.299, 0.587, 0.114])) / 255
    for d in range(1, deep):
        y, u = line + d, d / deep
        up = line - 1 - int(d * squash)
        if not (0 <= y < N and up >= 0):
            continue
        sl = int(round(1.2 * math.sin((d // 2) * 2.1) + 0.8 * float(swell(p, 9.0 * (d // 2)))))
        for x in range(N):
            c = min(N - 1, max(0, x + sl))
            if src.step[up, c] < 0 or float(vn(x / 4.0, d * 1.7, 1.0, seed)) < gaps * (u + 0.8):
                continue
            name = src.names[src.name[up, c]]
            if name in keep:
                T.dot(x, y, name, src.step[up, c] - 1.2 - u)
            else:
                T.dot(x, y, ramp, whole(T.step[y, x] + (low + span * g[up, c] - T.step[y, x]) * (1 - 0.8 * u ** 1.5), 2))


# ---- the lobster boat

def boat(T, x0, wl, tilt=0.0, light=0.0):
    """The lobster boat, 42 px long, bow to the right, seen from its hauling side. x0: the stern's column; wl: the waterline row; tilt: -1 to 1, how far the swell lifts the bow (under a pixel; the level
    rail and everything that stands on it stay on their rows, so nothing looks snapped). The hull runs one row under the water: lay the water over it afterwards."""
    c = np.arange(42)
    rise = -0.75 * tilt * (c - 22) / 19.0
    sheer = curve([(0, -8.0), (12, -8.0), (25, -8.3), (31, -9.8), (37, -12.2), (41, -14.5)], c)
    rail = np.floor(np.where(c < 26, -8.0, sheer + rise) + 0.5).astype(int)
    W = wheelhouse_ink(light)
    T.sprite(WHEELHOUSE, x0 + 22, wl - 9, W)
    for i in range(42):
        for y in range(rail[i], 2):
            stem = 41 - 4.2 * (max(0, y + 14.6) / 15.0) ** 1.4                               # the raked bow
            if i > stem + 0.3:
                continue
            j = y - rail[i]
            edge = i > stem - 1.0
            if y >= -2:
                T.dot(x0 + i, wl + y, 'me_red', (2.4 if i < 36 else 3.2) - 0.8 * (i < 2) + light)
            elif j == 0:
                T.dot(x0 + i, wl + y, 'me_white', (8.4 if i < 37 else 9.2) + light)
            elif j <= 2 and i >= 2:
                T.dot(x0 + i, wl + y, 'me_teal', (4.2 if j == 1 else 3.2) + 0.8 * (i > 34) + light)
            else:
                s = 5.6 - 0.8 * (y == -3) + 0.7 * (i > 33) + 0.8 * edge
                T.dot(x0 + i, wl + y, 'me_white', (s if i > 1 else 3.6) + light)


# the wheelhouse from just behind its open back, its lowest row on the rail: r roof, e its sunlit edge, s its underside, d the dark inside, n wheel and seat, p post, w side wall, v its shade, g glass, h light in the glass,
# f front wall, t top of the cuddy, u its side, k the cuddy's window, m mast, l lamp
WHEELHOUSE = [
    '....l............',
    '....m............',
    '...eerrrrrrre....',
    '.eerrrrrrrrrrr...',
    '..sssssssssssv...',
    '..pddddwgghwff...',
    '..pddddwghgwgf...',
    '..pddddwhggwggf..',
    '..pddndwwwwwwgf..',
    '..pdnndwwwwwwwttt',
    '..pdnndwwwwwwwuut',
    '..pdnndwwwwwwwuuu',
    '..pddddvvvvvvvuuu',
    '..pddddvvvvvvvvvv']


def wheelhouse_ink(light=0.0):
    return {k: (r, s + light) for k, (r, s) in dict(
        e=('me_white', 9.4), r=('me_white', 7.2), s=('me_teal', 2.4), d=('me_berry', 0.8), n=('me_berry', 2.6), p=('me_white', 8.2), w=('me_white', 5.6), v=('me_white', 4.6), g=('me_lake', 4.4), h=('me_lake', 7.6),
        f=('me_white', 6.6), t=('me_white', 6.4), u=('me_white', 5.4), k=('me_lake', 4.0), m=('me_gull', 2.4), l=('me_lamp', 8.0)).items()}


# a wire trap of yellow mesh: o frame, y bright top edge, m mesh, k the dark inside, t its top seen from above, b the bait bag and rope
TRAP = ['.tttttttt', 'yyyyyyyyy', 'kmkmkmkmk', 'mkmkmkbkm', 'kmkmkbkmk', 'ooooooooo']
TRAP_INK = dict(y=('me_oilskin', 8.6), o=('me_oilskin', 7.0), t=('me_oilskin', 6.2), m=('me_weed', 5.6), k=('me_spruce', 2.0), b=('me_oilskin', 4.4))
# the same in green wire, for those stacked at the stern
STACKED_INK = dict(TRAP_INK, y=('me_lily', 7.4), o=('me_lily', 6.0), t=('me_lily', 5.0), m=('me_lily', 4.0), k=('me_spruce', 1.0), b=('me_lily', 4.0))


def trap(T, x, y, ink=None, flip=False, light=0.0, below=None):
    """A wire lobster trap, 9 x 6 px, its top left corner at (x, y). below: the first row hidden by the water."""
    rows = TRAP if below is None else TRAP[:max(0, below - y)]
    T.sprite(rows, x, y + len(rows) - 1, ink or TRAP_INK, flip=flip, light=light)


# the fisher, facing right, from the cap to the rail: c cap, b its peak, h hair, s skin, v life jacket, y its pale trim, w sleeve, u sleeve in shade, o oilskin bibs, d bibs in shade
FISHER = {
    'haul': ['...hhh......', '..hhhhs.....', '..hhsss.....', '...hss......', '.vvvy.......', 'vvvvyww.....', 'vvvoywwwss..', 'vvoooouwwss.', 'ooooo.......', 'ooooo.......', 'dooo........'],
    'reach': ['............', '....hhh.....', '...hhhhs....', '...hhsss....', '..vvyss.....', '.vvvyww.....', 'vvvvywwwu...', 'vvvooowwwss.', 'ooooo..uwws.', 'ooooo...us..', 'dooo........'],
    'push': ['....hhh.....', '...hhhhs....', '...hhsss....', '....hss.....', '..vvvy......', '.vvvvywwwss.', 'vvvvywwwwwss', 'vvooo.......', 'ooooo.......', 'ooooo.......', 'dooo........'],
    'high': ['..hhh.......', '.hhhhs......', '.hhsss..ss..', '..hss..wss..', '.vvvywww....', 'vvvvywww....', 'vvvooywwss..', 'ooooo..uss..', '.oooo.......', 'ooooo.......', 'dooo........'],
    'low': ['..hhh.......', '.hhhhs......', '.hhsss......', '..hss..ss...', '.vvvywwss...', 'vvvvyww.....', 'vvvoyuww....', 'ooooo.uwss..', '.oooo..uss..', 'ooooo.......', 'dooo........'],
    'stand': ['..hhh.......', '.hhhhs......', '.hhsss......', '..hss.......', '.vvvy.......', 'vvvvyw......', 'vvvoyww.....', 'ooooouwwss..', '.oooo..ss...', 'ooooo.......', 'dooo........'],
}
FISHER_INK = dict(c=('me_berry', 2.0), b=('me_berry', 1.0), h=('me_moose', 2.0), s=('me_skin', 6.4), v=('me_berry', 3.6), y=('me_fog', 9.0), w=('me_white', 7.4), u=('me_white', 4.6), o=('me_oilskin', 4.6), d=('me_oilskin', 3.4))


def fisher(T, x, rail, pose='haul', light=0.0):
    """The person at the rail in orange oilskin bibs and a blue life jacket, 13 px tall with the legs behind the rail: pose of FISHER, the first column of the sprite at x, its last row just above the row `rail`."""
    T.sprite(FISHER[pose], x, rail - 1, FISHER_INK, light=light)


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, an antenna, a rod."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


def drips(T, x, top, foot, p, strong=1.0, seed=1, wide=9):
    """Sea water streaming off something `wide` px across, from the row `top` to the water at `foot`: threads of unlike strength that slide 2 px a pose and thin out as `strong` falls."""
    for i, start in ((0, 1), (2, 6), (3, 2), (5, 4), (6, 7), (8, 3)):
        if i >= wide or float(_hash(float(i), 1.0, seed)) > strong:
            continue
        for y in range(top, foot):
            k = (y - 2 * p + start) % 8
            if k < (5 if strong > 0.7 else 3) and T.step[y, x + i] >= 0:
                pale = T.names[T.name[y, x + i]] == 'me_white'                       # blue on a pale hull, white over anything dark
                T.dot(x + i, y, 'me_foam', (2.8, 2.0, 1.4, 1.0, 1.0)[k] if pale else (5.0, 6.0, 7.0, 8.0, 9.0)[k])


def splash(T, x, y, age):
    """The splash of something heavy going in at (x, y), over 6 poses: a low white foot and drops thrown up and out unevenly, falling back."""
    foot = {0: 5, 1: 7, 2: 7, 3: 6, 4: 4, 5: 3}
    if age not in foot:
        return
    for q in range(-foot[age], foot[age] + 1):
        tall = (1.8, 2.6, 2.2, 1.4, 0.8, 0.6)[age] * (1 - abs(q) / (foot[age] + 1)) + 0.8 * float(_hash(float(q), float(age // 2), 7))
        for j in range(int(round(tall))):
            T.dot(x + q, y - j, 'me_foam', 8.6 - 1.2 * (j == 0) - 0.5 * age)
    for i, (vx, vy) in enumerate(((-2.2, 3.4), (-1.1, 4.6), (0.4, 3.9), (1.5, 5.0), (2.6, 3.0))):
        t = age + 0.6
        h = vy * t - 1.35 * t * t
        if h > 1:
            T.dot(x + vx * t, y - h, 'me_foam', 8.4 - 0.5 * age)


# ---- buoy and gulls

BUOY = ['...k...', '...k...', '...k...', '..rRr..', '.rRRrr.', '.rRRrr.', '.wWWww.', '.wWWww.', '.tTTtt.', '.tTTtt.', '.wWWww.', '..rrr..']


def buoy(T, x, foot, lean=0, light=0.0, rows=None):
    """A striped lobster buoy, 5 px wide and 9 tall with its short stick, the waterline on row `foot`; lean: whole columns its top leans with the swell."""
    ink = dict(k=('me_wood', 3.0), r=('me_red', 3.4), R=('me_red', 5.0), w=('me_white', 5.6), W=('me_white', 8.6), t=('me_teal', 3.2), T=('me_teal', 5.0))
    rows = rows or BUOY
    for j, row in enumerate(rows):
        up = len(rows) - 1 - j
        off = int(round(lean * up / len(rows)))
        for i, ch in enumerate(row):
            if ch in ink:
                T.dot(x + i + off, foot - up, ink[ch][0], ink[ch][1] + light)


# herring gulls: W white, w white in shade, g grey back, d grey in shade, k black tip, y bill, l leg
GULL = {
    'rest': ['.WW.....', 'yWW.....', '.WWgg...', '..WgggdK', '..wwwww.', '...l.l..'],
    'look': ['..WWy...', '..WW....', '.WWgg...', '..WgggdK', '..wwwww.', '...l.l..'],
    'glide': ['Kd...........', '.dgg.........', '..dggg...ggg.', '....ggWggggdK', '..yWWWWWw...K', '....wwww.....'],
    'up': ['..K......KK..', '..dg....dgK..', '...gg..ggg...', '...ggWggg....', '.yWWWWWww....', '...wwww......'],
    'down': ['.............', '.............', '....gg.ggg...', '..dgggWgggg..', '.KdyWWWWWwgK.', '.K..wwww..KK.'],
    'hang': ['K........', 'dg.......', '.gg......', '..ggWg...', '.yWWWwg..', '...ww.gd.', '.......dK'],
    'lift': ['..K......', '..dg.....', '...g...K.', '...gWggd.', '.yWWWwg..', '...ww....', '.........'],
}
GULL_INK = dict(W=('me_gull', 9.6), w=('me_gull', 7.4), g=('me_gull', 6.0), d=('me_gull', 4.8), K=('me_gull', 0.8), y=('me_oilskin', 6.2), l=('me_skin', 7.0))


def gull(T, x, y, pose='glide', flip=False, light=0.0):
    """A herring gull: `rest` and `look`, 8 px, feet on row y; `glide`, `up` and `down`, 13 px, in flight, facing left unless flipped; `hang` and `lift`, 9 px, hanging on the wind."""
    T.sprite(GULL[pose], x, y, GULL_INK, flip=flip, light=light)


# ---- for the other designs of the series (not in this picture)

def spruce(T, x, foot, tall, wide=None, seed=0, light=0.0, sun=1, bare=0.14):
    """A narrow black spruce: drooping boughs on alternate sides at unlike heights round a hidden stem, lit toward the sun (-1 left, 1 right), a short bare trunk. light=-3 or so at dusk."""
    wide = wide or max(2, tall * 0.44)
    crown = int(round(tall * (1 - bare)))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'me_wood', max(0.6, 3.0 + light))
            continue
        u = (j + 1) / crown
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                edge = q >= reach - 0.8
                T.dot(x + side * q, y, 'me_spruce', whole(3.8 + (1.6 if side == sun else -1.0) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + (0.7 if edge and side == sun else 0) + light, 1))


def broadleaf(T, clumps, trunk, ramp='me_leaf', light=0.0, bark=('me_canvas', 7.0, 3.0), seed=2):
    """A birch or maple: clumps of leaf (column, row, radius across, radius up) laid by hand, far ones first, each paler toward the sun with a dark foot; trunk: (column, row, width) from the foot up, its bark as
    (ramp, sunny step, shaded step): me_canvas for birch, me_wood for maple. Leave 2 to 4 px of trunk showing between clumps."""
    for x, y, w in trunk:
        for i in range(w):
            T.dot(x + i, y, bark[0], (bark[1] if i == w - 1 else bark[2]) - (2.5 if (x * 3 + y) % 5 == 0 and i == 0 else 0) + light)
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        d = np.hypot(u, v) + 0.6 * (_hash(XX, YY, seed + k) - 0.5) * (np.hypot(u, v) > 0.55)
        own = 0.55 * u - 0.85 * v
        T.put(d < 1, ramp, whole(4.2 + light + np.select([own > 0.45, own > -0.35], [2.2, 0.4], -1.6), 1))


def ledge(T, crest, foot, cracks=(), ramp='me_granite', light=0.0, lean=0.35, seed=5):
    """A granite or wet rock ledge: crest, hand-laid (column, row) corners joined by straight lines with hard steps; below it flat tilted planes, the top one lit, each lower one a tone down, broken by the slanting
    cracks (column, row, length). foot: the row, or (column, row) points, where it ends. ramp me_granite above the tide, me_ledge where it is wet."""
    xs, ys = zip(*crest)
    top = np.round(np.interp(XX, xs, ys, left=99, right=99))
    low = np.interp(XX, *zip(*foot)) if isinstance(foot, (list, tuple)) else foot
    on = (YY >= top) & (YY <= low)
    d = YY - top
    slab = np.floor((XX + lean * YY * 2) / 7.0 + 0.8 * vn(XX, YY, 6.0, seed))
    face = _hash(slab, np.floor((d + 0.3 * XX) / 5.0), seed)
    T.put(on, ramp, whole(np.where(d < 1, 7.6, np.where(d < 3, 6.4, 5.2 - 0.14 * d)) + 1.6 * (face - 0.5) * (d > 0) + light, 1))
    for x, y, long in cracks:
        for j in range(long):
            c, r = int(round(x - lean * j)), y + j
            if 0 <= c < N and 0 <= r < N and on[r, c]:
                T.dot(c, r, ramp, 1.6 + light)


def surf(T, line, p=0, deep=2.0, ramp='me_surf', foam='me_foam', seed=6):
    """Surf along the foot of a rock: line, its waterline as (column, row) points. A white edge of uneven depth that climbs and falls back with the swell, a paler green lip under it, and broken foam drifting off."""
    foot = np.interp(XX, *zip(*line), left=-99, right=-99)
    up = deep * (0.5 + 0.5 * swell(p, XX, 2, 23.0)) + 1.2 * (vn(XX, 0 * XX, 2.6, seed) - 0.5)
    q = YY - foot
    T.put((q > 1) & (q < 5) & (vn(XX + 2, YY * 2.2, 2.4, seed + 1) > 0.62), foam, 5.6)
    T.put((q >= 0) & (q < 1.6), ramp, 7.0)
    T.put((q < 1) & (q > -up), foam, whole(8.6 - 1.6 * (q > -0.5), 1))


def glow(x, y, reach=12.0, steps=3.5, flat=1.0, seed=8):
    """The steps a lamp at (x, y) adds at each pixel, for Tones.lay(lift=..., only=(...)): strongest near it, the edge broken by noise. Use it on me_lamp 0.6 to 1.8 for ground and walls near the lamp (flat=0.45 on
    ground), and a third as strong on a sky ramp."""
    d = np.hypot((XX - x) / reach, (YY - y) / (reach * flat)) + 0.22 * (vn(XX, YY, 3.0, seed) - 0.5)
    return whole(steps * np.exp(-(d * 1.35) ** 2), 2)


def milky_way(T, pts, wide=7.0, ramp='me_night', seed=12):
    """The Milky Way on a me_night sky: along the hand-laid (column, row) points, clouds of light with a dark lane off the middle, at most 4.5 steps up; then single stars, denser near it, never two together."""
    xs, ys = zip(*pts)
    mid = curve(pts, np.clip(XX, xs[0], xs[-1]))
    d = (YY - mid) / wide
    cloud = np.exp(-(d * 1.2) ** 2) * (0.55 + 0.9 * vn(XX + YY * 0.4, YY, 6.0, seed)) - 0.55 * np.exp(-((d - 0.15) / 0.22) ** 2) * (vn(XX, YY, 5.0, seed + 1) > 0.42)
    sky_ = T.name == T.index(ramp)
    T.step = np.where(sky_, np.clip(T.step + whole(4.5 * np.clip(cloud, 0, 1), 2), 0, 8), T.step)
    for i in range(70):
        x, y = int(64 * _hash(float(i), 3.0, seed)), int(64 * _hash(float(i), 4.0, seed))
        if sky_[y, x] and (abs(d[y, x]) < 1.3 or i % 3 == 0):
            T.dot(x, y, ramp, 8.0 + 1.6 * (i % 4 == 0))


def pads(T, marks, light=0.0):
    """Lily pads lying flat: marks of (column, row, half width): a level leaf with a notch, a pale far edge and a dark row of water under it; a white flower on every third one that is 3 px or wider."""
    for i, (x, y, h) in enumerate(marks):
        for q in range(-h, h + 1):
            T.dot(x + q, y + 1, 'me_lake', 1.0)
            if q != (h // 2 if i % 2 else -(h // 2)):
                T.dot(x + q, y, 'me_lily', 4.6 + light + (q > 0))
            if h > 1 and abs(q) < h:
                T.dot(x + q, y - 1, 'me_lily', 6.4 + light)
        if h > 2 and i % 3 == 0:
            for a, b, s in ((-1, -2, 7.5), (0, -2, 9.6), (0, -3, 9.6), (1, -3, 8.6)):
                T.dot(x + a, y + b, 'me_white', s)


# small boats for the middle distance: W white, w white in shade, b band, B bottom, d dark glass, r red, R red in shade, g gunwale
SMALL_BOATS = {
    'lobster': ['......WWWW.....', '......wdwd.....', '......wdwww..WW', 'WWWWWWwwwwwWWb.', 'bbbbbbbbbbbbw..', 'wwwwwwwwwwww...', 'BBBBBBBBBBB....'],
    'dory': ['g........gg', 'ggggggggg..', '.rrrrrrrr..', '..RRRRRR...'],
    'canoe': ['gg...........gg', '.ggggggggggggg.', '..rrrrrrrrrrr..', '...RRRRRRRRR...'],
    'kayak': ['.....ggg......', 'rrrrrrrrrrrrrr', '..RRRRRRRRRR..'],
}


def small_boat(T, x, wl, kind='lobster', band='me_teal', paint='me_red', flip=False, light=0.0):
    """A small boat, its lowest row just above the waterline wl: a moored `lobster` boat of 15 px, a `dory`, a `canoe` or a `kayak`. band, paint: the ramp of its stripe and of its hull. Put one broken dark row of
    water under it and mirror it."""
    T.sprite(SMALL_BOATS[kind], x, wl - 1, dict(W=('me_white', 8.4), w=('me_white', 5.4), b=(band, 4.4), B=('me_red', 2.4), d=('me_lake', 3.0), r=(paint, 5.0), R=(paint, 3.0), g=('me_wood', 6.4)), flip=flip, light=light)


# small plain people: h hair, s skin, c coat, d the coat's shade, v life jacket, t near leg, q far leg
PEOPLE = {
    'stand': ['.hh.', '.hs.', '.cd.', '.ccs', '.cd.', '.tq.', '.tq.', '.tq.'], 'walk': ['.hh.', '.hs.', '.cd.', '.cds', '.cd.', '.tq.', 't..q', 't..q'],
    'behind': ['hh', 'hh', 'cd', 'cd', 'cd', 'tq', 'tq', 'tq'], 'sit': ['hh..', 'hs..', 'cc..', 'cds.', 'cttt', '...t'], 'paddle': ['.hh.', '.hs.', '.vvs', '.vv.'], 'leap': ['.s...s', '.chhc.', '..hs..', '..cd..', '..tqq.', '.t...q']}
PEOPLE_INK = [dict(h=('me_moose', 1.0), s=('me_skin', 7.0), c=('me_oilskin', 4.4), d=('me_oilskin', 3.2), t=('me_berry', 3.0), q=('me_berry', 2.0), v=('me_oilskin', 7.0)),
              dict(h=('me_moose', 5.0), s=('me_skin', 8.2), c=('me_teal', 5.2), d=('me_teal', 3.6), t=('me_moose', 3.2), q=('me_moose', 2.2), v=('me_red', 5.0)),
              dict(h=('me_moose', 0.2), s=('me_skin', 4.2), c=('me_lily', 6.4), d=('me_lily', 4.4), t=('me_berry', 4.0), q=('me_berry', 3.0), v=('me_oilskin', 5.0))]


def person(T, x, y, pose='stand', look=0, flip=False, light=0.0):
    """A small plain person, feet on row y: pose of PEOPLE (stand, walk, behind, sit, paddle in a life jacket, leap), look of PEOPLE_INK; light=-2 or so at dusk."""
    T.sprite(PEOPLE[pose], x, y, PEOPLE_INK[look % len(PEOPLE_INK)], flip=flip, light=light)


# ---- the picture

PLAN = {
    True: dict(sky=[(0, 0.75), (8, 2.0), (16, 3.5), (22, 5.5), (27, 7.5), (32, 9.0)], top=32, wl=48, x0=1, sun=(56, 28), buoy=(46, 59)),
    False: dict(sky=[(0, 1.0), (4, 1.5), (14, 2.0), (24, 3.0), (31, 5.0), (36, 7.5), (40, 9.0)], top=40, wl=56, x0=1, sun=(56, 36), buoy=(46, 60)),
}


# the story, pose by pose. The trap: the columns it has moved along the rail and the row of its top above the waterline; None: it is under water
def trap_at(p):
    if p <= 10 or p == 31:
        return 0, -14
    return {11: (0, -12), 12: (0, -7), 13: (0, -1), 26: (0, -2), 27: (0, -5), 28: (0, -8), 29: (0, -11), 30: (0, -13)}.get(p)


def pose_at(p):
    if 3 <= p <= 8:
        return 'reach'
    if 11 <= p <= 13:
        return 'push'
    if 14 <= p <= 20:
        return 'stand'
    if 21 <= p <= 30:
        return 'high' if (p - 21) // 2 % 2 == 0 else 'low'
    return 'haul'


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    top, wl, x0 = P['top'], P['wl'], P['x0']
    sx, sy = P['sun']
    sky(T, P['sky'], glow=(sx, sy, 15, 1.2, 0.5))
    T.put(np.hypot(XX - sx, YY - sy) < 3.6, 'me_sunrise', 10)
    T.put(np.hypot(XX - sx, YY - sy) < 2.7, 'me_lamp', 10)
    if art:
        streaks(T, [(30, 17, 13), (35, 18, 17), (0, 14, 9), (3, 15, 13)], 1.25)
    far_island(T, top, [(14, 0), (17, 1.6), (22, 2.6), (29, 2.2), (33, 1.4)])
    island(T, top, [(38, 5, 2), (41, 8, 2), (44, 7, 2), (47, 5, 2), (49, 3, 1)], [(35, 0), (37, 1), (43, 1), (49, 2), (52, 1), (53, 0)], light=0.8)
    island(T, top + 1, [(0, 13, 3), (3, 10, 3), (6, 12, 3), (9, 8, 2), (12, 5, 2)], [(0, 3), (7, 2), (11, 3), (15, 2), (17, 0)])
    sea(T, top, p)
    fog_band(T, top - 1, 17, 32, 1)
    fog_band(T, top - 1, 41, 50, 1)
    fog_band(T, top, 43, 57, 1)
    gold_path(T, sx, [(top + r, m, v) for r, m, v in PATH], p)
    S = Tones()
    for a, b in ((1, -14), (0, -19)):
        trap(S, x0 + a, wl + b, STACKED_INK)
    boat(S, x0, wl, float(swell(p, 24)))
    line(S, x0 + 24, wl - 20, x0 + 22, wl - 30, 'me_gull', 6.4)
    at, rail, pose = trap_at(p), wl - 8, pose_at(p)
    tx = x0 + 14
    block = (x0 + 22, wl - 18)
    if at and at[1] <= -13:
        trap(S, tx + at[0], wl + at[1])
    fisher(S, x0 + 8, rail, pose)
    mirror(T, S, wl, p)
    over(T, S)
    heave = int(round(0.5 + 0.5 * float(swell(p, 10))))
    sea(T, top, p, on=(YY >= wl + heave) & (YY <= wl + 1) & (S.step >= 0))
    in_at = (tx + 4, wl + 3)                                        # where the trap goes in and comes up
    if 13 <= p <= 25:
        rings(T, *in_at, p - 14)
    if 14 <= p <= 20:                                               # the rope runs out after it over the rail
        bend = (0, 1, 0, -1, 0, 1, 0)[p - 14]
        line(T, x0 + 21, rail - 1, x0 + 19 + bend, rail + 4, 'me_oilskin', 5.0)
        line(T, x0 + 19 + bend, rail + 4, *in_at, 'me_oilskin', 5.0)
    if 21 <= p <= 29:                                               # and comes up taut through the fisher's hands to the hauler
        hand = (x0 + 18, wl - 15 if pose == 'high' else wl - 13)
        line(T, block[0], block[1] + 1, *hand, 'me_oilskin', 5.0)
        line(T, *hand, in_at[0], in_at[1] if at is None else wl + at[1], 'me_oilskin', 5.0)
        fisher(T, x0 + 8, rail, pose)
    if at and at[1] > -13:
        trap(T, tx + at[0], wl + at[1], below=wl + 4)
        if p == 11:
            fisher(T, x0 + 8, rail, pose)
    wet = {26: 1, 27: 1, 28: 1, 29: 1, 30: 1, 31: 1, 0: 0.9, 1: 0.8, 2: 0.6, 3: 0.5, 4: 0.4, 5: 0.3, 6: 0.2, 7: 0.15}.get(p, 0)
    if wet and at:
        drips(T, tx, wl + at[1] + 6, wl + 3, p, wet)
    splash(T, *in_at, p - 13)
    splash(T, *in_at, p - 24 if p in (26, 27, 28) else -1)
    for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)):                   # the hauler's block beside the wheelhouse
        T.dot(block[0] + a, block[1] + b, 'me_gull', 7.6 - 2.4 * (a == b))
    bx, by = P['buoy']
    lean = float(swell(p, bx))
    for i, (a, b, long, name, step) in enumerate(BUOY_MIRROR):     # its colours, broken up in the water, and a little of its rope
        for q in range(long):
            T.dot(bx + a + q + int(round(0.8 * lean * (i % 2))), by + b, name, step)
    buoy(T, bx, by, int(round(1.4 * lean)))
    gull(T, x0 + 27, wl - 21, 'look' if 15 <= p <= 19 else 'rest')
    if art:                                                         # one gull glides past, 3 px a pose: 96 px, one loop
        x = (15 - 3 * p + 14) % 96 - 14
        if -9 < x < 60:                                             # never a scrap of wing at the panel's edge
            gull(T, x, 7 + int(round(1.6 * math.sin(2 * math.pi * p / BEATS))), {6: 'up', 7: 'down', 18: 'up', 19: 'down', 20: 'up', 21: 'down'}.get(p, 'glide'))
    else:                                                           # beside the clock one hangs on the wind
        gull(T, 55, 17 + int(round(1.5 * math.sin(2 * math.pi * p / BEATS))), {12: 'lift', 13: 'lift'}.get(p, 'hang'), flip=False)
    return T


# the buoy in the water: (columns from its left edge, rows below it, length, ramp, step)
BUOY_MIRROR = [(1, 1, 5, 'me_sea', 1.0), (-3, 1, 3, 'me_oilskin', 4.0), (2, 2, 4, 'me_teal', 4.4), (-5, 2, 2, 'me_oilskin', 3.4), (1, 3, 3, 'me_white', 4.4), (3, 4, 3, 'me_red', 3.6)]

# the sun's path: (rows below the horizon, [(first column from the sun, length), ...], step)
PATH = [(0, [(-3, 6)], 9.5), (1, [(-6, 4), (0, 5)], 9.0), (2, [(-2, 7)], 9.5), (4, [(-5, 6), (3, 3)], 9.0), (6, [(-1, 6)], 9.5), (7, [(-6, 3)], 6.4), (8, [(-3, 5), (4, 4)], 9.0), (10, [(-4, 7)], 9.5), (12, [(0, 7)], 9.0),
        (13, [(-6, 4)], 6.4), (15, [(-4, 8)], 9.5), (17, [(-1, 4), (5, 3)], 9.2), (19, [(-5, 7)], 9.0), (21, [(0, 7)], 9.0), (23, [(-6, 5), (2, 4)], 9.0), (26, [(-3, 8)], 9.0), (29, [(1, 6)], 9.2), (30, [(-7, 5)], 6.4)]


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harbour')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('me_')}
    skies = {'sunrise': [(y, pk.shade('me_sunrise', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
