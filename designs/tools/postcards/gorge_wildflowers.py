"""gorge-wildflowers: the Columbia Gorge in flower, the opener of the Oregon series.

The picture. A clear gold evening in May on the crest at Rowena, high above the Columbia. The bluff falls steeply from the left across the whole picture,
covered in drifts of violet-blue lupine and shaggy golden balsamroot with grey-green arrow leaves. Below it the old highway swings round its horseshoe on
a wooded bench, with a low stone wall on the outside of the bend. Beyond, the broad river runs away between stepped cliffs of dark basalt, each step a
sheer band over a green slope, and the far bends fade one behind another into lilac-blue haze. The sun is low on the right: it lights the noses of the left
cliffs and lays a gold path on the water.

Something alive. A kestrel hangs in the wind over the road, rust back and tail, blue-grey wings, its head still and looking down.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the kestrel in its place, a small red car at the foot of the
horseshoe. A gust runs up the bluff from right to left as one soft swell of lighter flowers, and the near flowers lean as it passes. The kestrel tilts,
slides back three pixels, drops three, and climbs to its place again. The car follows the loop and is gone behind the trees; another like it comes in
from the right and reaches the first one's place as the loop ends. The gold glints on the river slip by whole pixels throughout, well clear of the bird.

The face. Plain evening sky lies behind the clock and the date; the cliffs stand in the side columns and the gorge lies below. Nothing at x 10-54 above
row 28 changes.

For the rest of the series.

Text, day and sunset: TEXT, a marionberry clock and a lake-blue date, dark on pale. Every pixel behind the text and within 2 px of it has relative
luminance TEXT_MIN_LUMA or more; SAFE gives the lowest step of each ramp that does.
Text, dusk and night: TEXT_DARK, a glacier-mint clock and a peach date, light on dark. Every such pixel has relative luminance TEXT_DARK_MAX_LUMA or
less; SAFE_DARK gives the highest step (None: no step is safe). Both tables are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). Light comes from low on the right (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); poly (a mask); along (a path);
- sky, sun_disc, ridge (a far range in haze), headland (a stepped basalt cliff with wooded slopes), peak (a snowy volcano or range);
- wall (big flat rock faces), boulders, fir (one tall near tree), far_firs (a rank of small ones), oaks (round crowns from above);
- river_reach (a river below its far shore), water (open water under a sky), light_path (the sun's broken dashes);
- mist with lay_mist (soft banks), puffs (spray on a gust), lamp (the steps a lamp adds);
- road (a paved ribbon with a stone wall), car_on with CARS, figure with WALKER, KESTREL;
- bluff (a slope of combed flower drifts), bloom and leaf (near LUPINE, BALSAM and LEAF by hand), uncross (breaks small plus shapes);
- truss (simple steelwork), cart (a plain food cart's front);
- curve, vn, ease, whole, colours, beat, gust.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'gorge-wildflowers'
FRAMES, SPEED = 48, 200
META = {"title": "Columbia Gorge in Flower", "category": "nature",
        "description": "Lupine and golden balsamroot cover a high bluff above the Columbia River. The old road loops below, and a kestrel hangs "
                       "in the wind. #columbiagorge #wildflowers #pixelart"}
# the series' day and sunset pair, dark on pale: a marionberry clock and a lake-blue date
TEXT = ('#4C0A2C', '#06325A')
# the series' dusk and night pair, light on dark: a glacier-mint clock and a peach date
TEXT_DARK = ('#D8F8E6', '#FFC4A4')
TEXT_MIN_LUMA, TEXT_DARK_MAX_LUMA = 0.35, 0.085
SAFE = {'or_sky': 1.1, 'or_dusk': 7.5, 'or_river': 5.4, 'or_crater': 7.3, 'or_basalt': 7.8, 'or_fir': 8.2, 'or_meadow': 5.3, 'or_night_grass': 7.0,
        'or_snow': 2.5, 'or_mist': 3.3, 'or_clay': 6.6, 'or_tan': 5.7, 'or_sand': 4.1, 'or_wood': 7.2, 'or_steel': 6.2, 'or_lamp': 5.8, 'or_rose':
        6.4, 'or_lupine': 6.8, 'or_gold': 4.0}
SAFE_DARK = {'or_sky': None, 'or_dusk': 3.1, 'or_river': 2.0, 'or_crater': 4.0, 'or_basalt': 3.7, 'or_fir': 4.2, 'or_meadow': 1.3, 'or_night_grass':
             2.9, 'or_snow': None, 'or_mist': None, 'or_clay': 2.8, 'or_tan': 2.0, 'or_sand': 0.3, 'or_wood': 3.6, 'or_steel': 2.8, 'or_lamp': 2.7,
             'or_rose': 2.6, 'or_lupine': 2.9, 'or_gold': 0.9}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # day to evening sky: clear blue (0-1), soft blue (2-3), pale blue (4-5), cream (6), clear gold (7-8), pale gold (9-10)
    'or_sky': pk.make_ramp(['#4C90CA', '#84BAE2', '#BCDAEA', '#F0E2CC', '#FFD48A', '#FFF0BC']),
    # dusk and night sky: night blue (0-2), lake blue (3-4), violet (5), dusty rose (6-7), amber (8), pale gold (9-10)
    'or_dusk': pk.make_ramp(['#0A1236', '#143060', '#2E5692', '#706EAE', '#C47A98', '#F49C68', '#FFD88C']),
    # river and lake: deep blue (0-2), lake blue (3-4), clear blue (5-6), silver (7), gold shine (8-10)
    'or_river': pk.make_ramp(['#0E2858', '#18528E', '#3484BE', '#7CB6DA', '#E6D8C0', '#FFE294']),
    # the deep blue of a volcano's lake: ink (0-2), cobalt (3-5), bright blue (6-7), turquoise at the shore (8), shine (9-10)
    'or_crater': pk.make_ramp(['#080E48', '#0C2484', '#1446BE', '#2A7CDC', '#6CC0E4', '#DCF2EC']),
    # basalt and dark wet rock: blue-violet shade (0-2), slate (3-4), warm grey (5-6), lit brown (7-8), gold (9-10)
    'or_basalt': pk.make_ramp(['#1A1C40', '#33355E', '#565470', '#8A7674', '#C69E76', '#F8D290']),
    # fir, pine and cedar: blue shade (0-2), deep evergreen (3-5), lit needles (6-7), evening gold (8-10)
    'or_fir': pk.make_ramp(['#0A1E38', '#0D3A48', '#185844', '#3E7C3E', '#92A63E', '#F4D468']),
    # meadow and new leaf: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'or_meadow': pk.make_ramp(['#123E4C', '#1C6A4C', '#48983A', '#94BE3A', '#DCDA56', '#FFF2A0']),
    # grass and leaves under a lamp at night: blue-green dark (0-2), olive (3-4), old gold (5-7), warm light (8-10)
    'or_night_grass': pk.make_ramp(['#0E2A44', '#1C4E4C', '#566638', '#A4823C', '#ECB25A', '#FFE4A2']),
    # snow and glacier: blue shade (0-2), ice blue (3-5), lilac-white (6), rose cream (7-8), cream (9-10)
    'or_snow': pk.make_ramp(['#4860A8', '#7896D0', '#AAC6E8', '#DCDEEE', '#FEE4CA', '#FFF8E2']),
    # mist, spray, haze on far hills: blue (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'or_mist': pk.make_ramp(['#44699E', '#6A8EC2', '#94ACD8', '#BEC4E4', '#EADCE0', '#FFF2DA']),
    # red and gold clay hills: wine (0-2), brick (3-4), red-orange (5-6), gold (7-8), straw (9-10)
    'or_clay': pk.make_ramp(['#3A1444', '#782444', '#B6403C', '#DC7A40', '#F2B65A', '#FFE8A4']),
    # tan canyon rock: plum shade (0-2), rose-brown (3-4), tan (5-6), gold (7-8), cream (9-10)
    'or_tan': pk.make_ramp(['#3C2450', '#6E445E', '#A66E58', '#D49C62', '#F2CA88', '#FFF0C0']),
    # sand and dry grass: violet shade (0-2), damp sand (3-4), dry gold (5-7), pale gold (8-10)
    'or_sand': pk.make_ramp(['#54446A', '#886C82', '#BA9880', '#DEC286', '#F4E0A0', '#FFF6D0']),
    # weathered wood, bark, rope: violet-brown (0-2), brown (3-5), silver-tan (6-7), sunlit board (8-10)
    'or_wood': pk.make_ramp(['#24183C', '#4C2C46', '#7C4C42', '#AA7A5C', '#D4AE88', '#FAE6BC']),
    # painted steel, boat hulls, carts: navy (0-1), blue-green paint (2-5), sunlit paint (6-7), warm edge (8-10)
    'or_steel': pk.make_ramp(['#141C40', '#22406E', '#38708C', '#68A69E', '#B8D4B4', '#FFF0C0']),
    # lamp and window light: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'or_lamp': pk.make_ramp(['#30183C', '#6C2C4A', '#B4503E', '#EE8E3A', '#FFCA5E', '#FFF4C4']),
    # roses and blossom: wine (0-2), crimson (3-4), rose (5-6), blush (7-8), cream (9-10)
    'or_rose': pk.make_ramp(['#3C0C44', '#80184C', '#C83460', '#EE6E8A', '#FEB4AE', '#FFEEDC']),
    # lupine: ink violet (0-2), violet-blue (3-5), bloom (6-7), lilac tips (8-10)
    'or_lupine': pk.make_ramp(['#1E185A', '#3A309C', '#5E54D0', '#8E82E8', '#C4B4F6', '#F6E8FA']),
    # balsamroot and other gold flowers: brown (0-1), ochre (2-3), gold (4-6), yellow (7-8), pale (9-10)
    'or_gold': pk.make_ramp(['#58302A', '#9C5A1E', '#DC9212', '#FAC41E', '#FFE250', '#FFF6B4']),
})
FINE = ('or_sky', 'or_dusk')          # ramps laid in quarter steps; the others in half steps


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
SUN = (0.90, -0.44)                   # toward the sun: low on the right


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


def sky(T, stops, warm=None, clouds=(), ramp='or_sky'):
    """The sky: stops of (row, step of the ramp); warm: (x, row, reach, lift) round the sun; clouds: (x, row, half length,
    depth), long thin drifts lit along their lower edge."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if warm:
        x, y, r, up = warm
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(clouds):
        u = (XX - cx) / half
        y0 = cy - 0.06 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.6 + 0.8 * vn(XX, 0 * XX, 5, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.2 + 1.2 * (YY >= np.round(y0)), s)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def sun_disc(T, x, y, r, ramp='or_sky'):
    """The sun itself, cut off below by whatever is painted next."""
    T.put(np.hypot(XX - x, YY - y) <= r, ramp, 10)


def ridge(T, line, foot, step, seed, rag=1.0, ramp='or_basalt', snow=None):
    """One far range in haze. line: its skyline (column, row), by hand; foot: its last row; step: its tone at the crest, two
    steps paler at the foot; rag: how broken the crest is; snow: rows of broken snow under the highest crests."""
    top = np.round(np.interp(XX, *zip(*line)) + rag * (vn(XX, 0 * XX, 3.2, seed) - 0.5))
    d = YY - top
    high = min(r for _, r in line)
    on = (d >= 0) & (YY <= foot)
    lean = XX - 0.9 * d                                  # spurs fall away to the right, their left sides in the light
    fold = vn(lean, YY * 0.5, 3.6, seed + 1) - 0.5
    s = step + 1.8 * np.clip((YY - high) / max(1, foot - high), 0, 1) + 1.8 * fold * (d > 0)
    T.put(on, ramp, whole(np.clip(s, 0, 10), 2))
    if snow:
        lies = on & (d < snow * np.clip(1.6 - (top - high) / 3, 0, 1) * (0.5 + vn(lean, YY, 2.0, seed + 2)))
        T.put(lies, 'or_mist', whole(np.where(fold > 0, 8.0, 3.6), 2))


# ---- the gorge

def headland(T, side, tiers, step, air=0.0, seed=0):
    """One stepped basalt headland that comes in from the panel's side ('left' or 'right') and ends in a nose at the water.
    tiers: from its top to its foot, (kind of the band below this line, (x, row) of the line at the nose, its row at the panel's edge); kind: 'rock'
    for a sheer band, 'wood' for a steep wooded slope, 'grass' for an open one, None for the last line. step: tone of its rock. air: 0 near .. 1 all
    mist; from 0.5 on the whole headland is or_mist."""
    edge = -1.0 if side == 'left' else float(N)
    sunny = (side == 'left') == (SUN[0] > 0)               # its nose looks at the sun
    for i, ((kind, nose, far), (_, low, deep)) in enumerate(zip(tiers, tiers[1:])):
        on = poly([(edge, far), nose, low, (edge, deep)])
        u = (XX - edge) / (nose[0] - edge)                  # 0 at the panel's edge .. 1 at the nose
        top = far + (nose[1] - far) * u
        foot = deep + (low[1] - deep) * np.clip(u, 0, 1)
        v = np.clip((YY - top) / np.maximum(1, foot - top), 0, 1)
        if kind == 'rock':                                  # columns of unlike width, a lit lip over them
            rib = vn(XX + 0.15 * YY, 0 * YY, 1.5, seed + i) - 0.5
            s = step + 2.2 * rib + 1.3 * (v < 0.22) - 1.1 * v + sunny * 3.0 * np.clip(u, 0, 1) ** 2
            name = 'or_basalt'
        else:
            fold = vn(XX * 0.8 + (0.8 if side == 'left' else -0.8) * YY, YY * 0.35, 3.0, seed + 20 + i) - 0.5
            s = step - (0.6 if kind == 'wood' else -1.0) + 2.6 * fold + 0.8 * (v < 0.3) + sunny * 1.8 * np.clip(u, 0, 1) ** 2
            name = 'or_fir' if kind == 'wood' else 'or_meadow'
        if air >= 0.5:                                      # far away every material is the same blue
            name, s = 'or_mist', 10 * air - 5 + 0.30 * (s - step) + 0.9 * (side == 'left') + (0.5 if kind != 'rock' else 0)
        T.put(on, name, whole(np.clip(s, 0.5, 9), 2))
        if kind == 'rock' and air < 0.5:                    # brush spills over the rim of each lower step, and a few firs stand on the top one
            spill = on & (YY - np.round(top) < 2.6 * vn(XX, 0 * XX, 1.7, seed + 40 + i) - (0.6 if i else 1.5)) & (u < 0.94)
            T.put(spill, 'or_fir', whole(np.clip(step - 1.4 + sunny * 1.8 * u ** 2, 1, 8)))


def river_reach(T, shore, stops, seed=3):
    """The river below its far shore: every pixel under the line `shore` (column, row). stops: (row, step of or_river). Long level bars grow toward us."""
    top = np.interp(XX, *zip(*shore))
    near = np.clip((YY - stops[0][0]) / (stops[-1][0] - stops[0][0]), 0, 1)
    s = np.interp(YY, *zip(*stops)) + (0.6 + 0.8 * near) * (vn(XX * (0.4 - 0.22 * near), YY, 1.15, seed) - 0.5)
    T.put(YY >= np.round(top), 'or_river', whole(np.clip(s, 0, 10), 2))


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


def road(T, path, wall=None, wall_side=1, step=7.6, line=None):
    """An old paved road along a path of (x, row, width): one pale ribbon with a soft shaded verge. wall: (from, to) in pixels along it, the part with a low
    stone wall on its outer side: pale and dark stones by turns over one dark row. line: (from, to), the part near enough to show a
    worn yellow line down its middle. Returns what `along` gives."""
    s, d, w, way = along(path)
    off = d * wall_side                                     # plus toward the wall
    T.put(np.abs(d) <= w / 2, 'or_sand', whole(step - 1.4 * (off < -w / 2 + 0.9) * (w > 1.9), 2))
    if line:
        T.put((np.abs(d) < 0.5) & (s > line[0]) & (s < line[1]) & (np.floor(s / 3) % 2 == 0), 'or_sand', 4.6)
    if wall:
        here = (s > wall[0]) & (s < wall[1])
        T.put(here & (off > w / 2) & (off <= w / 2 + 1.0), 'or_basalt', whole(np.where(np.floor(s / 2.0) % 3 == 0, 5.6, 7.6), 2))
        T.put(here & (off > w / 2 + 1.0) & (off <= w / 2 + 2.0), 'or_fir', 1.6)
    return s, d, w, way


def oaks(T, crowns, ramp='or_fir', seed=0):
    """Small round crowns of oak and brush seen from above, far ones first: (column, foot row, half width, half height, step), lit on the sun's side over a
    dark foot."""
    for i, (x, foot, rx, ry, step) in enumerate(crowns):
        ux, uy = (XX - x) / rx, (YY - foot + ry) / ry
        on = np.hypot(ux, uy) < 0.86 + 0.5 * (vn(XX, YY, 1.6, seed + i) - 0.5)
        s = step + 2.2 * (ux * SUN[0] + uy * SUN[1]) + 1.2 * (vn(XX, YY, 1.5, seed + 30 + i) - 0.5)
        T.put(on & (YY <= foot), ramp, whole(np.clip(s, 1, 8)))


def wall(T, faces, ramp='or_basalt', light=0.0):
    """A cliff of big flat faces, far ones first: dict(pts=corners (x, row), step, lean=columns its joints drift a row,
    fade=steps it loses to its foot, grain=how unlike its slabs are, slab=their width, seed). Each face breaks into long leaning
    slabs of one tone each, with slanting breaks at unlike heights: short or level ones would read as masonry."""
    for i, f in enumerate(faces):
        on = poly(f['pts'])
        rows = [r for _, r in f['pts']]
        y = YY - min(rows)
        seed, wide = f.get('seed', i) * 3 + 11, f.get('slab', 3.4)
        u = (XX - f.get('lean', 0.0) * y) / wide + 0.5 * (vn(XX, YY, 6.0, seed) - 0.5)
        c = np.floor(u)
        v = y + 0.9 * (u - c) * wide * np.where(_hash(c, 2, seed) > 0.5, 1, -1) + 30 * _hash(c, 1, seed)
        long = 8 + 9 * _hash(c, 3, seed)
        n = np.floor(v / long)
        s = f['step'] + light - f.get('fade', 0.6) * np.clip(y / max(1, f.get('deep', 34)), 0, 1.2)
        s = s + f.get('grain', 1.0) * (2.6 * (_hash(c, n, seed + 1) - 0.5) + 0.9 * (v - n * long < 1) * (_hash(c, n, seed + 2) > 0.4))
        T.put(on, ramp, whole(np.clip(s, 0, 10), 2))


def boulders(T, rocks, ramp='or_tan', light=0.0):
    """Rounded boulders, far ones first: (x, row of the middle, half width, half height, lean, step). Each is one smooth solid
    lit from the sun's side, its tones rounded to whole steps, with one slanting crack."""
    for i, (cx, cy, rx, ry, lean, step) in enumerate(rocks):
        x, y = (XX - cx - lean * (YY - cy)) / rx, (YY - cy) / ry
        r = np.abs(x) ** 2.6 + np.abs(y) ** 2.4
        on = r <= 1
        nz = np.sqrt(np.clip(1 - r, 0, 1))
        s = step + light + 2.6 * (x * SUN[0] + y * SUN[1]) + 1.2 * (nz - 0.5) + 0.7 * (vn(XX, YY, 2.6, 40 + i) - 0.5)
        T.put(on, ramp, whole(np.clip(s, 0.4, 10)))
        if rx > 5:
            crack = on & (np.abs(x - 0.25 - 0.35 * y) < 0.5 / rx) & (y > -0.7) & (y < 0.5)
            T.put(crack, ramp, whole(np.clip(s - 2.2, 0.4, 10)))


def fir(T, x, foot, tall, wide, seed, lit=0.0, droop=0.35, bare=0.12, ramp='or_fir', low=0.4, high=8.0):
    """One tall near fir. x: its stem; foot: its last row; tall: rows; wide: half its width near the foot; bare: the share of
    bare trunk. Each side has boughs of its own at unlike heights and lengths, dark beneath, with the sun on the left.
    droop: how far a bough falls to its tip (pine 0.35, cedar 0.6)."""
    rnd = np.random.RandomState(seed)
    top = foot - tall
    for j in range(int(tall * (1 - bare)) - 2, tall + 1):
        T.dot(x, top + j, 'or_wood', 2.6)
        if wide > 4:
            T.dot(x + 1, top + j, ramp, 0.6)
    T.dot(x, top, ramp, 3.0 + lit)
    T.dot(x, top + 1, ramp, 2.6 + lit)
    boughs, end = [], tall * (1 - bare)
    for side in (-1, 1):
        h = 1.6 + 0.8 * (side < 0)
        while h < end:
            f = h / end
            boughs.append((h, side, (0.7 + wide * f ** 0.8) * rnd.uniform(0.62, 1.12)))
            h += rnd.uniform(1.7, 2.7) + 1.3 * f
    for h, side, reach in sorted(boughs):                # the lower boughs lie over the ones above them
        thick = 1.5 + 1.8 * h / tall
        n = int(round(reach))
        for i in range(0, n + 1):
            u = i / max(1, n)
            for j in range(int(round(thick * (1 - 0.62 * u) + 0.6))):
                y = top + h + droop * i * (0.6 + 0.5 * u) + j
                if y > foot:
                    continue
                s = (2.0 if side > 0 else 4.2) + 1.8 * u * (side < 0) + 0.6 * u * (side > 0) - 1.35 * j
                s += 1.3 * (j == 0) * (side < 0) + 0.9 * (_hash(i, h, seed) - 0.5)
                T.dot(x + side * i, y, ramp, min(high, max(low, round(s + lit))))


def far_firs(T, line, tall, step, seed, gap=3.2, ramp='or_fir'):
    """A rank of small firs along a ground line: one dark mass of overlapping narrow crowns, unlike in height and spacing, each
    with a 1 px tip and its sunny side on the left. line: the ground (column, row); tall: rows; gap: pixels between stems."""
    rnd = np.random.RandomState(seed)
    x, end = line[0][0] - 1.0, line[-1][0]
    while x <= end:
        h = tall * rnd.uniform(0.55, 1.12)
        foot = float(np.interp(x, *zip(*line)))
        d = YY - round(foot - h)
        half = 0.35 + 0.22 * d + 0.7 * (_hash(XX > x, YY // 2, seed + round(x)) - 0.4)
        on = (d >= 0) & (YY <= np.round(np.interp(XX, *zip(*line)))) & (np.abs(XX - round(x)) <= np.where(d < 2, 0, half)) & (XX <= end)
        s = step + 1.6 * (XX < round(x)) - 0.6 * (XX > round(x)) + 1.0 * (d < 2) - 0.09 * d + 1.0 * (_hash(XX, YY // 2, seed) - 0.5)
        T.put(on, ramp, whole(np.clip(s, 0.4, 8)))
        x += gap * rnd.uniform(0.6, 1.4)


def water(T, hor, stops, seed, ripple=1.0, ramp='or_river'):
    """Calm water below a horizon row: stops of (rows below it, step of the ramp), broken by long level bars that grow
    toward us."""
    d = YY - hor
    s = np.interp(d, [r for r, _ in stops], [v for _, v in stops])
    near = np.clip(d / 34, 0, 1)
    bar = vn(XX * (0.30 - 0.17 * near), YY, 1.15, seed) - 0.5
    T.put(d >= 0, ramp, whole(np.clip(s + ripple * (0.9 + 1.0 * near) * bar, 0, 10), 2))


def light_path(P, p):
    """The light's broken dashes on the water at pose p: {(x, row): strength 0..1}. P: the light's column (x), its rows
    (top, foot), its half width at both (half), a seed. Dashes lie on every second row, far ones touching; each slips a whole
    pixel out and back once a loop and brightens once, at a time of its own."""
    out = {}
    top, foot = P['rows']
    for r in range(top, foot + 1):
        t = (r - top) / max(1, foot - top)
        if r > top + 2 and (r - top) % 2:
            continue
        half = P['half'][0] + (P['half'][1] - P['half'][0]) * t
        h = float(_hash(r, 1, P['seed']))
        slip = int(round(1.3 * math.sin(2 * math.pi * (p / BEATS + h))))
        bright = 0.5 + 0.5 * math.sin(2 * math.pi * (p / BEATS + 0.37 * r))
        for n in range(3 if t > 0.3 else 1):
            q = (n - 1) * 0.9 * half if t > 0.3 else 0.0
            w = half * (0.95 if t <= 0.3 else 0.30 + 0.34 * float(_hash(r, n, P['seed'] + 1)))
            if t > 0.3 and float(_hash(r, n, P['seed'] + 2)) < 0.24:
                continue
            c = P['x'] + P.get('lean', 0) * t + q + 1.4 * (h - 0.5) + slip
            for x in range(int(round(c - w)), int(round(c + w)) + 1):
                if 0 <= x < N and 0 <= r < N:
                    out[x, r] = (0.72 + 0.28 * round(2 * bright) / 2) * (1 - 0.35 * t)
    return out


def mist(M, p):
    """A bank of mist at pose p: how thick it is, 0..1 in fifths, and its tone as a step of or_mist. M: its puffs, far to near
    (column, row of the middle, half width, half height), its strength, which way its thicker part drifts (drift) and a
    seed. One long swell of thicker mist travels along it once a loop."""
    u = 2 * math.pi * p / BEATS
    amount, tone = np.zeros((N, N)), np.zeros((N, N))
    for i, (cx, cy, rx, ry) in enumerate(M['puffs']):
        wob = 1 + 0.5 * (vn(XX, 0 * XX, 4.0, M['seed'] + i) - 0.5)
        x, y = (XX - cx) / rx, (YY - cy) / (ry * wob)
        a = np.clip(1.9 * (1 - np.sqrt(x ** 2 + y ** 2)), 0, 1) * np.where(y > 0, 1 - 0.35 * np.clip(y, 0, 1), 1)
        tone = np.where(a > amount * 0.8, 8.8 - 2.6 * ease((y + 0.75) / 1.1), tone)
        amount = np.maximum(amount, a)
    thick = M['strength'] * (0.94 + 0.12 * np.cos(2 * math.pi * XX / 64 - M['drift'] * u + M['seed']))
    return whole(np.clip(amount * thick, 0, 0.92), 5), whole(tone)


def puffs(G, p):
    """Spray carried off on one gust at pose p, as (amount, tone) for lay_mist. G: where it starts (x, y), how far it goes (dx, dy), the
    poses it starts and ends (when), its half width at both (size), its strength and a seed. Three unlike puffs leave one after
    another, spread as they go and thin to nothing."""
    amount, tone = np.zeros((N, N)), np.full((N, N), 7.0)
    for i, (lag, off, big) in enumerate(((0.0, 0.0, 1.0), (0.10, 2.6, 0.8), (0.20, -2.2, 0.72))):
        t = ((p - G['when'][0]) / (G['when'][1] - G['when'][0]) - lag) / (1 - 0.20)
        if not 0 < t < 1:
            continue
        cx, cy = G['at'][0] + G['go'][0] * ease(t * 0.9) / 0.972, G['at'][1] + G['go'][1] * t + off
        r = big * (G['size'][0] + (G['size'][1] - G['size'][0]) * t)
        wob = 1 + 0.9 * (vn(XX - cx + 40, YY - cy + 40, 3.4, G['seed'] + i) - 0.5)
        x, y = (XX - cx) / (1.25 * r * wob), (YY - cy) / (r * wob)
        a = np.clip(1.6 * (1 - np.sqrt(x ** 2 + y ** 2)), 0, 1) * min(1, 4 * t) * (1 - t) ** 0.8
        tone = np.where(a > amount, 9.2 - 1.8 * ease((y + 0.6) / 1.2), tone)
        amount = np.maximum(amount, a)
    return whole(np.clip(amount * G['strength'], 0, 0.9), 10), whole(tone)


def lay_mist(im, bank, where=None):
    """Lay mist over a picture, only where the mask `where` says."""
    amount, tone = bank
    if where is not None:
        amount = np.where(where, amount, 0)
    im[:] = im * (1 - amount[..., None]) + colours('or_mist', tone) * amount[..., None]


# ---- flowers

# a far flower of a drift, by its size: rows of steps added to the drift's own, from its tip down
TUFTS = {'or_lupine': [['a', 'c'], ['a.', 'bc', 'cd'], ['.a', 'ab', 'bc', 'cd']],
         'or_gold': [['a'], ['ab'], ['.a.', 'abc'], ['ab.', 'bca']]}
TUFT_INK = {'a': 1.8, 'b': 0.5, 'c': -1.0, 'd': -2.4}


def bluff(T, line, bands, seed=5, dark=34):
    """A steep flowering shoulder under a hand-laid skyline (column, row): sunlit grass at its rim that sinks to blue-green shade `dark` rows below it, so that
    near flowers stand out there. bands: drifts of flowers from far to near, each a dict with its ramp, step, rows below the skyline at the left
    and the right edge (at), half depth (deep), the columns it spans (x) and how much of it the flowers cover (share). A drift is many tufts on a
    jittered lattice, thick along lines combed by the wind, small at the rim and larger toward us. Returns the depth below the skyline."""
    rim = curve(line, XX)
    d = YY - np.round(rim)
    run, across = XX + 0.7 * YY, YY - rim
    comb = vn(run * 0.24, across, 1.35, seed) - 0.5
    s = 6.2 - 4.6 * np.clip(d / dark, 0, 1) ** 0.7 + 1.8 * comb
    T.put(d >= 0, 'or_meadow', whole(np.clip(s, 1.2, 8), 2))
    marks = []
    for i, b in enumerate(bands):
        rnd = np.random.RandomState(seed * 100 + i)
        x0, x1 = b['x']
        x = x0
        while x < x1:
            y0 = float(curve(line, min(max(x, 0), N - 1)))
            u = (x - x0) / (x1 - x0)
            mid = b['at'][0] + (b['at'][1] - b['at'][0]) * x / N + 2.4 * (float(vn(x, 0, 7.0, seed + 30 + i)) - 0.5)
            deep = b['deep'] * (0.35 + 0.65 * math.sin(math.pi * min(1, max(0, u)))) * (0.6 + 0.8 * float(vn(x, 9, 5.0, seed + 50 + i)))
            y = -deep
            while y <= deep:
                px, py = x + rnd.uniform(-0.7, 0.7), mid + y + rnd.uniform(-0.6, 0.6)
                thick = float(vn((px + 0.7 * (y0 + py)) * 0.3, py * 1.1, 1.4, seed + 7 * i))
                if thick > 1 - b['share'] and py >= 0.2:
                    size = 0 if py < 5 else 1 if py < 13 else 2
                    marks.append((y0 + py, px, b['ramp'], size, b['step'] - 1.3 * y / max(1, deep) + rnd.uniform(-0.7, 0.7), rnd.randint(2)))
                y += 1.25 + 0.05 * max(0, mid)
            x += 1.35 + 0.035 * max(0, mid)
    for y, x, ramp, size, step, turn in sorted(marks):
        rows = TUFTS[ramp][size + (turn if size == 2 and ramp == 'or_gold' else 0)]
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                if ch != '.':
                    T.dot(round(x) + k, round(y) - len(rows) + 1 + j, ramp, round(2 * min(9, max(1.4, step + TUFT_INK[ch]))) / 2)
    return d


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


# lupine, by hand: a tapering spike of small buds, pale at its tip and dark between its whorls. 1 .. 9 the step of or_lupine, g stem
LUPINE = {
    'tall': ['..9..',
             '..8..',
             '.89..',
             '.678.',
             '.4786',
             '35678',
             '.3476',
             '45687',
             '24576',
             '35467',
             '.2354',
             '..3g.',
             '..g..',
             '..g..'],
    'lean': ['...9.',
             '..88.',
             '..79.',
             '.578.',
             '.3687',
             '.4576',
             '35486',
             '24575',
             '.3464',
             '..g3.',
             '..g..'],
    'short': ['.9..',
              '.88.',
              '567.',
              '3587',
              '4675',
              '2464',
              '.3g.',
              '..g.'],
    'bud': ['.8.',
            '.7.',
            '56.',
            '367',
            '245',
            '.g.'],
}
# balsamroot, by hand: a shaggy yellow sun of many petals seen at a tilt, its heart a flat gold button. 2 .. 8 the step of or_gold, 9 or n its step 9
BALSAM = {
    'big': ['..7..8...',
            '.77.888.n',
            '.677888nn',
            '6675448nn',
            '.66433588',
            '5665447.8',
            '.5.66.77.',
            '...5..6..'],
    'side': ['...8.8..',
             '.7788899',
             '67755888',
             '.665447.',
             '56.6.677',
             '..5..6..'],
    'small': ['.7.88.',
              '778489',
              '.65478',
              '5.66.7',
              '..5...'],
    'nod': ['..788.',
            '.67889',
            '5664.8',
            '.5.36.'],
}
LEAF = {'up': ['...7.', '..67.', '.5677', '.456.', '.355.', '3.4..', '..3..'],           # arrow leaves, grey-green
        'side': ['....56', '.45677', '344566', '.3.3..'],
        'low': ['..6..', '.567.', '4566.', '34.5.']}


def bloom(T, kind, x, foot, flip=False, light=0.0, nod=0):
    """One near flower with its last row at `foot`: a lupine spike or a balsamroot head, with a soft dark rim where it lies on other flowers. nod: how
    many pixels the wind leans its upper half."""
    table, ramp = (LUPINE, 'or_lupine') if kind in LUPINE else (BALSAM, 'or_gold')
    rows = table[kind]
    px = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch != '.':
                px[x + i + (nod if j < len(rows) * (0.55 if ramp == 'or_lupine' else 1) else 0), foot - len(rows) + 1 + j] = ch
    for a, b in px:
        for q in ((a + 1, b), (a - 1, b), (a, b + 1)):
            if q not in px and 0 <= q[0] < N and 0 <= q[1] < N and T.step[q[1], q[0]] >= 0 and T.names[T.name[q[1], q[0]]] in ('or_lupine', 'or_gold', 'or_meadow'):
                T.dot(*q, 'or_meadow', 1.8)
    for (a, b), ch in px.items():
        if ch == 'g':
            T.dot(a, b, 'or_meadow', 4.4)
        else:
            T.dot(a, b, ramp, (9 if ch == 'n' else int(ch)) + light)


def leaf(T, kind, x, foot, flip=False):
    for j, row in enumerate(LEAF[kind]):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch != '.':
                T.dot(x + i, foot - len(LEAF[kind]) + 1 + j, 'or_gorge_leaf', int(ch))


# ---- what is alive, and the car

# the kestrel, by hand, seen from the side and a little above, facing right into the wind and looking down. Every pose has the same short tapered body, round head
# and fanned tail; only its wings beat, always raised, broad at the body and swept back to a point, the near one larger.
# d dark wing end and bill, b blue-grey wing, p its pale trailing edge, f far wing, R rust back, o lit rust, r rust in shade, c buff breast, h blue-grey crown,
# w pale cheek, k dark mark and tail band, t pale tail tip
_BODY = ['...pbbbRhwkh',
         '....oRRRwwcd',
         '..r.oRRcc...',
         '.kRrRrc.....',
         'tkRRr.......',
         '.tkk........',
         '..t.........']
KESTREL = {
    'up': ['d...........',
           'ddb....d....',
           'dbbb...dd...',
           '.bbbbb.fd...',
           '.pbbbbbff...',
           '..pbbbbfRhh.'] + _BODY,
    'mid': ['............',
            '.......dd...',
            'dd.....dd...',
            'ddbbb..fd...',
            '.bbbbbbff...',
            '..pbbbbfRhh.'] + _BODY,
    'bank': ['.d..........',
             '.ddb..d.....',
             '..bbb.dd....',
             '..bbbb.fd...',
             '..pbbbbff...',
             '..pbbbbfRhh.'] + _BODY,
}
KESTREL_INK = dict(d='#1C2044', b='#40548C', p='#C4D4E8', f='#2E3C70', R='#C85A28', o='#F48C40', r='#8E3430', h='#5C78A8', w='#FFF4DE', c='#F6CC98', k='#181428', t='#FFF0D4')
# a plain small car of no make, seen from above: level, steep and far away. b body, l lit body, g glass, k tyres and shade
CARS = {'level': ['.ggl.', 'bbbbl', 'kbbbk'], 'steep': ['.gg', 'bbl', 'bbl', 'kkk'], 'far': ['gl', 'bb']}
CAR_INK = dict(b='#B83440', l='#F48868', g='#2C3A66', k='#241C3C')
# one walker, for the series: h hair, s skin, c coat, d the coat's shade, t near leg, q far leg; and one seen from behind
WALKER = [['.hh', '.sh', '.cc', 'ccd', 'scd', '.tt', '.t.q', 't..q'], ['.hh', '.sh', '.cc', '.cd', '.cd', '.tq', '.tq', '.tq'],
          ['hh', 'hh', 'dc', 'dc', 'dc', 'tq', 'tq']]


def figure(im, rows, x, foot, ink, flip=False):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


def car_on(im, way, at):
    """The car `at` pixels along a road, the drawing chosen by the way it heads and by the road's width there."""
    s, x, y, w = way
    if not 0 <= at <= s[-1]:
        return
    i = int(np.searchsorted(s, at).clip(1, len(s) - 2))
    dx, dy = x[min(i + 8, len(s) - 1)] - x[max(i - 8, 0)], y[min(i + 8, len(s) - 1)] - y[max(i - 8, 0)]
    rows = CARS['far' if w[i] < 1.9 else 'level' if abs(dx) > 0.9 * abs(dy) else 'steep']
    figure(im, rows, int(round(x[i] - len(rows[0]) / 2 + 0.4)), int(round(y[i] + 0.2 * w[i])), CAR_INK, flip=dx < 0)


# ---- for the rest of the series

def peak(T, line, foot, spurs, step=6.5, seed=0, rock=0.3, sun=1.8, ramp='or_snow'):
    """One snowy volcano or a short range. line: its skyline (column, row) by hand; foot: the row where haze or forest takes over; spurs: (top column, top
    row, foot column, foot row), leaning ridges that start at unlike heights: the snow is warm on their sunny side and blue on the other. rock: how much bare
    basalt shows low on the shaded sides. sun: steps between the two sides."""
    top = np.round(np.interp(XX, *zip(*line)) + 0.7 * (vn(XX, 0 * XX, 2.6, seed) - 0.5))
    on = (YY >= top) & (YY <= foot) & (XX >= line[0][0]) & (XX <= line[-1][0])
    near, side = np.full((N, N), 99.0), np.zeros((N, N))
    for x0, y0, x1, y1 in spurs:
        t = (YY - y0) / max(1, y1 - y0)
        off = XX - (x0 + (x1 - x0) * np.clip(t, 0, 1)) - 1.4 * (vn(YY, 0 * YY, 3.0, seed + int(x0)) - 0.5)
        take = (t >= 0) & (np.abs(off) < near)
        near, side = np.where(take, np.abs(off), near), np.where(take, off, side)
    lit = np.clip(side * np.sign(SUN[0]) / 1.5, -1, 1) * np.clip(1.4 - near / 14, 0.3, 1)
    high = min(r for _, r in line)
    down = np.clip((YY - high) / max(1, foot - high), 0, 1)
    s = step + sun * lit + 1.2 * (vn(XX + 0.6 * YY, YY * 0.6, 2.4, seed + 3) - 0.5)
    T.put(on, ramp, whole(np.clip(s, 1, 9.6), 2))
    bare = on & (vn(XX + 0.5 * YY, YY, 2.2, seed + 5) > 1.15 - rock * 1.2 * down + 0.12 * lit)
    T.put(bare, 'or_basalt', whole(np.clip(3.6 + 1.6 * lit, 1, 8), 2))


def truss(T, x0, x1, top, foot, bay, step=4.4, ramp='or_steel'):
    """A side-on steel truss: two level chords, an upright at each panel and one brace per panel, all leaning the same way on each half, that meet the
    uprights only at their ends, so nothing crosses."""
    for x in range(x0, x1 + 1):
        T.dot(x, top, ramp, step + 2.2)
        T.dot(x, foot, ramp, step - 0.6)
        T.dot(x, foot + 1, ramp, step - 3)
    edges = list(range(x0, x1 + 1, bay))
    for i, a in enumerate(edges):
        for y in range(top + 1, foot):
            T.dot(a, y, ramp, step)
        if i + 1 < len(edges):
            up = a + bay / 2 < (x0 + x1) / 2
            for y in range(top + 1, foot):
                t = (y - top) / (foot - top)
                T.dot(a + bay * ((1 - t) if up else t), y, ramp, step - 1.4)


def cart(T, x, foot, wide, paint=('or_steel', 5.0), awning=('or_clay', 5.4), glow=8.0):
    """A plain food cart's front, no lettering: painted wall, one long lit window under a slanted awning, a counter, a shaded wheel at one side."""
    ramp, s = paint
    tall = max(11, int(wide * 0.62))
    top = foot - tall
    box = (XX >= x) & (XX < x + wide)
    T.put(box & (YY > top) & (YY < foot), ramp, s)
    T.put(box & (YY == top + 1), ramp, s + 2.4)
    T.put((XX >= x + wide - 1) & (XX < x + wide) & (YY > top + 1) & (YY < foot), ramp, s - 2)
    T.put(box & (YY == foot - 1), ramp, s - 2.6)
    a, b = x + 2, x + wide - 5
    T.put((XX >= a) & (XX <= b) & (YY >= top + 4) & (YY <= top + 7), 'or_lamp', whole(glow - 1.2 * (YY == top + 4) - 1.0 * (XX > b - 2)))
    for j in range(2):                                      # the awning, a row wider below, with a lit top row
        T.put((XX >= a - j) & (XX <= b + 1 + j) & (YY == top + 3 + j), awning[0], awning[1] + 1.6 - 2.2 * j)
    T.put((XX >= a - 1) & (XX <= b + 1) & (YY == top + 8), 'or_wood', 8)
    T.put((np.abs(XX - x - 3.5) < 2) & (YY >= foot - 1) & (YY <= foot + 1) & ((np.abs(XX - x - 3.5) < 1) | (YY < foot + 1)), 'or_wood', 0.8)


def lamp(x, y, reach, up, flat=0.5):
    """The steps one lamp adds round (x, y), for Tones.lay(lift=): bright for a third of its reach, then fading; flat: the pool's height over its width
    (1 for a glow on a wall, 0.4 for ground). Lay it on or_sand, or_basalt, or_wood, or_tan, or_night_grass or or_rose, never on the sky or on or_meadow, which turns lime."""
    r = np.hypot((XX - x) / reach, (YY - y) / (reach * flat))
    return whole(up * (1 - ease((r - 0.2) / 0.8)), 2)


pk.register_ramps({'or_gorge_leaf': pk.make_ramp(['#1A3C50', '#2C5C58', '#4C7E64', '#7EA67E', '#B8CC98', '#F0EEBC'])})

PLAN = {
    True: dict(
        sky=[(0, 1.6), (6, 3.6), (12, 6.2), (18, 8.6)], warm=(46, 17, 18, 1.2), clouds=[],
        ridges=[dict(line=[(20, 15), (27, 14), (33, 15.6), (40, 14.4), (47, 13), (54, 14)], foot=22, step=6.4, seed=3, rag=0.6, ramp='or_mist'),
                dict(line=[(20, 16), (30, 16.4), (36, 18), (42, 17.6), (50, 15.6), (56, 16)], foot=22, step=4.8, seed=5, rag=0.6, ramp='or_mist')],
        lands=[
            dict(side='left', air=0.72, step=5, seed=4, tiers=[('rock', (34, 13.4), 10), ('wood', (34.6, 16), 14), (None, (38.5, 20.4), 24)]),
            dict(side='right', air=0.60, step=4, seed=6, tiers=[('rock', (47, 11), 7), ('wood', (46.4, 14), 12), ('rock', (43.6, 17), 18), ('wood', (43.4, 18.4), 20), (None, (40.5, 21.6), 27)]),
            dict(side='left', air=0.0, step=5.2, seed=8, tiers=[('rock', (20, 8.6), 4), ('wood', (21, 13.4), 11), ('rock', (25, 16), 17), ('wood', (25.6, 19), 22), (None, (33, 23.6), 32)]),
            dict(side='right', air=0.0, step=3.0, seed=10, tiers=[('rock', (55, 7), 4), ('wood', (54.4, 12), 11), ('rock', (51, 15.4), 17), ('wood', (50.4, 19), 22), (None, (44.6, 24), 29)]),
        ],
        shore=[(0, 23), (33, 20.5), (40, 20), (44, 21), (64, 24)], water=[(20, 9.0), (24, 7.4), (30, 6.2), (34, 5.0), (39, 3.6)],
        glints=[(24, 25, 3), (26, 22, 5), (26, 28, 1), (28, 19, 2), (28, 24, 4), (30, 21, 6), (31, 17, 2), (32, 25, 2), (33, 20, 4), (33, 27, 1), (35, 23, 5), (37, 26, 2)],
        bench=[(0, 42), (24, 40.4), (30, 39), (36, 37.6), (42, 36), (47, 35), (52, 35.8), (58, 35.2), (64, 34)],
        road=[(65, 37.4, 1.2), (58, 37.8, 1.3), (53, 39.2, 1.5), (54.6, 41, 1.8), (59.6, 43.6, 2.2), (60, 47.6, 2.8), (54, 50.8, 3.2), (46, 50.8, 3.2), (39.6, 47.8, 2.8), (39, 44, 2.2), (43, 41, 1.8), (47, 39, 1.5), (46, 37.2, 1.2), (42, 36.6, 1.0)],
        wall=(14, 50), line=(18, 42),
        bluff=[(0, 25), (8, 27), (17, 32.6), (27, 41), (38, 49.6), (50, 55), (64, 58)],
        bands=[dict(ramp='or_gold', step=6.8, at=(0.8, 0.8), deep=1.6, x=(-2, 34), share=0.66), dict(ramp='or_lupine', step=6.4, at=(5.4, 3.0), deep=2.8, x=(-6, 60), share=0.74),
               dict(ramp='or_gold', step=6.2, at=(11.4, 6), deep=2.0, x=(-8, 46), share=0.6), dict(ramp='or_lupine', step=5.4, at=(18, 8), deep=2.8, x=(4, 66), share=0.6),
               dict(ramp='or_gold', step=5.6, at=(25, 10.6), deep=1.6, x=(18, 66), share=0.5)],
        hide=[(41, 38.4, 2.4, 2.4, 3.6)], oaks=[(50, 45, 3, 2.4, 4.4), (54, 47.6, 2.6, 2.2, 4.0), (46, 47.4, 2.8, 2.0, 4.2), (34, 43, 3, 2.4, 3.6), (63, 43, 2.4, 2.4, 4.0), (30, 41, 2.4, 2, 3.2), (64, 53, 4, 3, 3.6)],
        leaves=[('up', 6, 54, False), ('low', 15, 53, True), ('up', 14, 63, False), ('side', 20, 62, False), ('low', 30, 63, False)],
        blooms=[('bud', 12, 43, False), ('small', 19, 47, False), ('short', 4, 45, False), ('short', 26, 53, True), ('tall', 1, 57, False), ('lean', 12, 57, True), ('big', 4, 62, False),
                ('side', 18, 57, False), ('tall', 27, 64, False), ('lean', 16, 66, False), ('nod', 34, 59, False), ('big', 34, 66, False), ('short', 45, 63, False)],
        bird=(36, 34), car=38),
    False: dict(
        sky=[(0, 1.2), (10, 2.0), (18, 3.3), (24, 5.0), (30, 8.2)], warm=None, clouds=[],
        ridges=[dict(line=[(8, 29), (18, 27.6), (26, 28.6), (33, 29.6), (40, 28.4), (47, 27.2), (56, 28)], foot=34, step=6.4, seed=3, rag=0.6, ramp='or_mist'),
                dict(line=[(8, 30), (26, 30), (33, 31.4), (42, 31.2), (50, 29.6), (56, 30)], foot=34, step=4.8, seed=5, rag=0.6, ramp='or_mist')],
        lands=[
            dict(side='left', air=0.72, step=5, seed=4, tiers=[('rock', (30, 28), 26), ('wood', (30.6, 30), 29), (None, (36, 32.4), 35)]),
            dict(side='right', air=0.60, step=4, seed=6, tiers=[('rock', (47, 28), 26), ('wood', (46.4, 30), 29), (None, (40.5, 33.4), 38)]),
            dict(side='left', air=0.0, step=5.2, seed=8, tiers=[('rock', (8, 20), 16), ('wood', (9, 25.6), 23), ('rock', (16.4, 29), 29), ('wood', (17, 31.6), 33), (None, (27, 35.4), 41)]),
            dict(side='right', air=0.0, step=3.0, seed=10, tiers=[('rock', (57, 18), 15), ('wood', (56.4, 23.6), 22), ('rock', (53, 28.6), 28), ('wood', (52.4, 31.4), 33), (None, (45, 35.6), 39)]),
        ],
        shore=[(0, 34), (33, 32.4), (40, 32), (44, 33), (64, 36)], water=[(32, 9.0), (35, 7.4), (39, 6.2), (42, 5.2), (46, 3.8)],
        glints=[(36, 24, 4), (36, 18, 2), (38, 21, 6), (38, 28, 1), (40, 19, 3), (40, 25, 2), (41, 22, 1), (42, 24, 5), (43, 20, 2), (44, 23, 3), (45, 27, 1)],
        bench=[(0, 48), (24, 48), (30, 46.8), (36, 45.4), (42, 44), (47, 43), (52, 43.8), (58, 43.2), (64, 42)],
        road=[(65, 45.2, 1.2), (58, 45.6, 1.3), (53, 46.8, 1.5), (54.6, 48.4, 1.8), (59.6, 50.4, 2.2), (60, 53.6, 2.6), (54, 56.4, 3.0), (46, 56.4, 3.0), (39.6, 53.8, 2.6), (39, 50.8, 2.2), (43, 48.4, 1.8), (47, 46.6, 1.5), (46, 45.2, 1.2), (42, 44.8, 1.0)],
        wall=(14, 49), line=(18, 41),
        bluff=[(0, 34), (8, 36), (17, 41), (27, 48.6), (38, 55.4), (50, 60), (64, 62.4)],
        bands=[dict(ramp='or_gold', step=6.8, at=(0.8, 0.8), deep=1.6, x=(-2, 34), share=0.66), dict(ramp='or_lupine', step=6.4, at=(5.0, 2.6), deep=2.4, x=(-6, 60), share=0.74),
               dict(ramp='or_gold', step=6.2, at=(10, 6), deep=1.8, x=(-8, 46), share=0.6), dict(ramp='or_lupine', step=5.4, at=(16, 8), deep=2.4, x=(4, 66), share=0.6)],
        hide=[(41, 46.6, 2.4, 2.4, 3.6)], oaks=[(50, 52, 3, 2.2, 4.4), (54, 54, 2.6, 2.0, 4.0), (46, 54, 2.8, 2.0, 4.2), (34, 50.4, 3, 2.4, 3.6), (63, 51, 2.4, 2.4, 4.0), (30, 49, 2.4, 2, 3.2), (64, 59, 4, 3, 3.6)],
        leaves=[('up', 12, 62, False), ('low', 8, 53, True), ('side', 19, 63, False)],
        blooms=[('bud', 12, 50, False), ('short', 4, 53, False), ('small', 19, 54, False), ('tall', 0, 63, False), ('short', 25, 60, True), ('lean', 12, 64, True), ('big', 5, 63, False),
                ('side', 18, 61, False), ('lean', 27, 66, False), ('nod', 34, 63, False)],
        bird=(36, 41), car=37),
}
_STILL = {}


CAR_STEP = 2.2                        # pixels a pose


def gust(p, x):
    """How strong the one gust is at column x at pose p, 0..1: a soft swell that runs up the bluff from the right to the left, once a loop."""
    return np.cos(np.clip((x - 88 + 6.0 * (p - 3)) / 22, -1, 1) * math.pi / 2) ** 2


def hang():
    """The kestrel's loop: (pixels right, rows down, its drawing) at each pose. It hangs on quick wings; when the gust comes it tilts, slides back
    and drops, then climbs to its place."""
    slide = {9: (0, 0), 10: (-1, 0), 11: (-2, 1), 12: (-3, 1), 13: (-3, 2), 14: (-3, 3), 15: (-3, 3), 16: (-3, 3), 17: (-3, 2), 18: (-3, 2), 19: (-2, 1), 20: (-2, 1), 21: (-1, 0), 22: (-1, 0)}
    return [slide.get(p, (0, 0)) + ('bank' if 9 <= p <= 14 else 'up' if p // 2 % 2 == 0 else 'mid',) for p in range(BEATS)]


HANG = hang()


_NEAR = {}


def near_bird(art):
    """The pixels within 3 px of any place the kestrel takes in the loop: no light on the water there."""
    if art not in _NEAR:
        on = np.zeros((N, N), bool)
        for dx, dy, pose in HANG:
            rows = KESTREL[pose]
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    if ch != '.':
                        on |= np.hypot(XX - PLAN[art]['bird'][0] - dx - i, YY - PLAN[art]['bird'][1] - dy + len(rows) - 1 - j) <= 3.2
        _NEAR[art] = on
    return _NEAR[art]


def sparkle(glints, p):
    """The sun broken on the river at pose p: {(x, row): step of or_river}. glints: dashes of unlike lengths laid by hand as (row, column, length). Each slips one
    whole pixel out and back once a loop, and brightens once, at a time of its own."""
    out = {}
    for i, (r, x, long) in enumerate(glints):
        u = p / BEATS + 0.37 * i
        slip = int(round(0.8 * math.sin(2 * math.pi * u)))
        for q in range(x + slip, x + slip + long):
            out[q, r] = 8.6 + round(1.2 * (0.5 + 0.5 * math.sin(2 * math.pi * (u + 0.2)))  * 2) / 2
    return out


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    A, B, F = Tones(), Tones(), Tones()
    sky(A, P['sky'], P['warm'], P['clouds'])
    for r in P['ridges']:
        ridge(A, **r)
    river_reach(A, P['shore'], P['water'])
    calm = near_bird(art) & (A.name == A.index('or_river'))
    A.step[calm] = np.minimum(A.step[calm], 7.0)             # plain silver water round the bird, no gold
    for h in P['lands']:
        headland(A, **h)
    top = np.round(curve(P['bench'], XX))
    d = YY - top
    B.put(d >= 0, 'or_fir', whole(np.clip(6.2 + 1.8 * (vn(XX * 0.5, YY, 2.0, 12) - 0.5) - 0.08 * d, 1, 8), 2))
    B.put((d >= 0) & (d < 1), 'or_basalt', 3)
    way = road(B, P['road'], wall=P['wall'], wall_side=-1, line=P['line'])[3]
    oaks(B, P['oaks'])
    bluff(F, P['bluff'], P['bands'], dark=34 if art else 24)
    E = Tones()                                             # crowns the car passes behind
    oaks(E, P['hide'])
    _STILL[art] = A, B, F, E, way
    return _STILL[art]


_BLOOMS = {}


def flowers(art, nod):
    """The bluff with its near flowers, each leaning as `nod` says."""
    if (art, nod) not in _BLOOMS:
        P, F = PLAN[art], still(art)[2]
        G = Tones()
        G.step, G.name, G.names = F.step.copy(), F.name.copy(), list(F.names)
        for q in P['leaves']:
            leaf(G, *q)
        for q, lean in zip(P['blooms'], nod):
            bloom(G, *q, nod=lean)
        uncross(G, 9)
        _BLOOMS[art, nod] = G
    return _BLOOMS[art, nod]


def frame_at(p, art):
    P = PLAN[art]
    A, B, _, E, way = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    for (x, r), a in sparkle(P['glints'], p).items():
        if A.names[A.name[r, x]] == 'or_river' and not near_bird(art)[r, x]:
            im[r, x] = colours('or_river', np.array(a))
    B.lay(im)
    for at in (P['car'] + CAR_STEP * p, P['car'] + CAR_STEP * (p - BEATS)):       # the next car reaches the first one's place as the loop ends
        car_on(im, way, at)
    E.lay(im)
    breeze = gust(p, XX)
    nod = tuple(-1 if gust(p, q[1] + 2.0) > 0.5 else 0 for q in P['blooms'])
    flowers(art, nod).lay(im, 1.2 * breeze)
    dx, dy, pose = HANG[p]
    figure(im, KESTREL[pose], P['bird'][0] + dx, P['bird'][1] + dy, KESTREL_INK)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'bluff')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}),
                        (TEXT_DARK, {n: range(round(v * 10) + 1) for n, v in SAFE_DARK.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.6
    skies = {'evening': [(y, pk.shade('or_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = set(KESTREL_INK.values()) | set(CAR_INK.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
