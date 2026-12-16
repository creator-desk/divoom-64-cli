"""yosemite-falls-spring: Yosemite Falls, the opener of the California series.

The picture. A golden evening in May in Yosemite Valley. The creek is in full spring flood: it leaps from a notch in the cliff's
rim in one very tall upper fall, breaks into a short crooked cascade over a wooded shelf, and drops once more in a shorter lower
fall, a little to the right. Silver granite stands round it in big planes, gold where it faces the low sun on the left and
blue-violet where it turns away, with dark water stains and pines on its ledges. Below are a dark band of pines, a fresh green
meadow and one bend of calm river that holds some of the fall's white and the evening's gold. A branch of Pacific dogwood
reaches in from the right; that kind has four to six broad white bracts to a flower, so the flowers here have unlike numbers.

Something alive. Three mule deer graze in the meadow.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the fall at its best, the deer with their
heads down. A gust catches the spray at the foot of the upper fall and carries it to the right over the sunlit wall in one soft
swell, where it thins to nothing. One deer lifts its head, looks, and grazes again; another takes two steps forward and later
shifts back. Two dogwood petals come loose and float down to the grass. The water slides in close tones throughout.

The face. The cliff stands in the left side column, so that the upper fall keeps its full height beside the clock, and its foot
spreads out under the date. The clock and the date sit on plain evening sky, and nothing at x 10-54 above row 28 changes.

For the rest of the series.

Text, day and sunset: TEXT, a jacaranda-violet clock and a cinnamon date, dark on pale. Every pixel behind the text and within
2 px of it has relative luminance TEXT_MIN_LUMA or more; SAFE gives the lowest step of each ramp that does.
Text, dusk and night: TEXT_DARK, a pale gold clock and a lilac date, light on dark. Every such pixel has relative luminance
TEXT_DARK_MAX_LUMA or less; SAFE_DARK gives the highest step. Both tables are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). Light comes from low on the left (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); poly (a mask);
- sky (stops of ca_sky or ca_dusk, a warm place, thin lit clouds), sun_disc and ridge (one far range in haze);
- wall (big flat faces of granite or sandstone with long joints), stain and ledge (its wet streaks and shelves);
- pine (one tall near pine or redwood) and far_pines (a rank of small ones);
- water (a calm surface under an evening sky), light_path (the sun's or a lamp's broken dashes on it), river (a bend by hand);
- fall (falling water between two hand-laid edges), mist with lay_mist (soft lumpy banks), puffs (spray on a gust);
- boulders (rounded desert or granite boulders), house (a painted front with a bay), CAR, WALKER and figure for sprites;
- dogwood (a bough with leaves and the FLOWERS), DEER;
- curve, vn, ease, whole, colours, beat.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'yosemite-falls-spring'
FRAMES, SPEED = 48, 200
META = {"title": "Yosemite Falls", "category": "nature",
        "description": "Yosemite Falls in full spring flood drops down golden granite to a green meadow, where mule deer graze under a "
                       "branch of dogwood in flower. #yosemite #waterfall #pixelart"}
# the series' day and sunset pair, dark on pale: a jacaranda-violet clock and a cinnamon date
TEXT = ('#2C1660', '#581E08')
# the series' dusk and night pair, light on dark: a pale gold clock and a lilac date
TEXT_DARK = ('#FFE9B0', '#D2BEFF')
# the luminance allowed behind each pair: 4.7:1 or better, so that the palette fit leaves 4.5:1
TEXT_MIN_LUMA, TEXT_DARK_MAX_LUMA = 0.34, 0.083
# the lowest step of each ramp that is safe behind TEXT, and the highest that is safe behind TEXT_DARK (None: no step is)
SAFE = {'ca_sky': 1.4, 'ca_dusk': 8.0, 'ca_sea': 5.2, 'ca_granite': 5.5, 'ca_sandstone': 5.5, 'ca_pine': 8.2,
        'ca_meadow': 5.3, 'ca_bark': 7.2, 'ca_mist': 2.3, 'ca_jacaranda': 6.6, 'ca_lamp': 5.7, 'ca_sand': 4.3}
SAFE_DARK = {'ca_sky': None, 'ca_dusk': 3.6, 'ca_sea': 2.0, 'ca_granite': 2.2, 'ca_sandstone': 2.1, 'ca_pine': 4.5,
             'ca_meadow': 1.5, 'ca_bark': 3.5, 'ca_mist': None, 'ca_jacaranda': 3.1, 'ca_lamp': 2.4, 'ca_sand': 0.9}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # day to evening sky: clear Pacific blue (0-1), soft blue (2-4), pale rose (5-6), apricot gold (7-8), cream gold (9-10)
    'ca_sky': pk.make_ramp(['#4F86C4', '#86AEDC', '#BCC8E4', '#E8D4D4', '#FFDCA6', '#FFF2C8']),
    # dusk and night sky: night blue (0-2), Pacific blue (3-4), jacaranda violet (5), rose (6-7), coral (8), apricot (9-10)
    'ca_dusk': pk.make_ramp(['#0C1230', '#1A2A5E', '#34488C', '#6A5CA8', '#B86CA0', '#F48A70', '#FFC878']),
    # Pacific, lake and river: deep blue (0-2), sea blue (3-4), clear aqua (5-6), silver (7-8), gold shine (9-10)
    'ca_sea': pk.make_ramp(['#0C2250', '#155488', '#2F8CB0', '#7CBCD0', '#DCD8DC', '#FFE4AC']),
    # granite: violet shade (0-2), blue-grey (3-4), silver (5-6), warm (7-8), gold in the low sun (9-10)
    'ca_granite': pk.make_ramp(['#28244E', '#474680', '#7A7C9E', '#B0A8B0', '#EEC288', '#FFE4AC']),
    # warm sandstone and desert boulders: plum shade (0-2), rose-brown (3-4), tan-orange (5-6), gold (7-8), cream (9-10)
    'ca_sandstone': pk.make_ramp(['#3C1C48', '#7A3A58', '#B4685A', '#DC9C6C', '#F6CC90', '#FFF0C4']),
    # pines, cedars and redwood leaf: blue shade (0-2), deep green (3-5), lit needles (6-8), low sun on them (9-10)
    'ca_pine': pk.make_ramp(['#0C1A3C', '#10324A', '#1A5048', '#3E7446', '#8EA048', '#F0D47C']),
    # meadow and new leaf: blue-green shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'ca_meadow': pk.make_ramp(['#143A4C', '#1E6450', '#3E9444', '#8CC040', '#D2DC58', '#FFF4A4']),
    # cinnamon bark and wood: wine shade (0-2), cinnamon (3-5), lit bark (6-7), planed wood (8-10)
    'ca_bark': pk.make_ramp(['#2A1238', '#5A2438', '#93402E', '#C46C3C', '#EAA468', '#FFE0A8']),
    # mist, spray, foam, fog: blue-violet shade (0-2), silver blue (3-5), silver (6), cream (7-10)
    'ca_mist': pk.make_ramp(['#5468A0', '#8498C4', '#B4C4DC', '#DCE2EA', '#F8ECDC', '#FFFAEA']),
    # jacaranda, lupin: deep violet (0-2), violet (3-5), bloom (6-7), lilac light (8-10)
    'ca_jacaranda': pk.make_ramp(['#241450', '#45288A', '#6E4CBE', '#9E80DC', '#CDB4F0', '#F8E4F4']),
    # painted walls and warm lamp light: plum (0-1), brick rose (2-4), amber (5-6), gold (7-8), cream (9-10)
    'ca_lamp': pk.make_ramp(['#34183F', '#74304E', '#BC5448', '#F09048', '#FFCC74', '#FFF4CC']),
    # sand and dry grass: violet shade (0-2), damp tan (3-4), dry gold (5-7), pale gold (8-10)
    'ca_sand': pk.make_ramp(['#4A3458', '#846070', '#B89078', '#DCBC84', '#F4DEA4', '#FFF6D4']),
})
FINE = ('ca_sky', 'ca_dusk')          # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.90, -0.44)                  # toward the sun: low on the left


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


# ---- sky and far ridges

def sky(T, stops, warm=None, clouds=(), ramp='ca_sky'):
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


def sun_disc(T, x, y, r, ramp='ca_sky'):
    """The sun itself, cut off below by whatever is painted next."""
    T.put(np.hypot(XX - x, YY - y) <= r, ramp, 10)


def ridge(T, line, foot, step, seed, rag=1.0, ramp='ca_granite', snow=None):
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
        T.put(lies, 'ca_mist', whole(np.where(fold > 0, 8.0, 3.6), 2))


# ---- rock

def wall(T, faces, ramp='ca_granite', light=0.0):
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


def stain(T, x, top, foot, wide, drop, lean=0.0, ramps=('ca_granite', 'ca_sandstone')):
    """A dark streak that seeping water leaves down a wall: it narrows to nothing at its foot."""
    t = (YY - top) / max(1, foot - top)
    on = (t >= 0) & (t <= 1) & (np.abs(XX - x - lean * (YY - top)) <= 0.5 * wide * (1 - 0.8 * t))
    for r in ramps:
        if r in T.names:
            m = on & (T.name == T.names.index(r))
            T.step[m] = np.maximum(0.5, T.step[m] - drop)


def ledge(T, pts, lit, trees=0, seed=1, ramp='ca_granite'):
    """A shelf across a wall along a hand-laid line of (x, row): one lit row over one dark row, with small pines on it."""
    xs = np.arange(int(pts[0][0]), int(pts[-1][0]) + 1)
    for x in xs:
        y = int(round(np.interp(x, *zip(*pts))))
        T.dot(x, y, ramp, lit)
        T.dot(x, y + 1, ramp, max(0.5, lit - 4))
    if trees:
        rnd = np.random.RandomState(seed)
        x = xs[0] + 0.6
        while x < xs[-1]:
            y = int(round(np.interp(x, *zip(*pts))))
            h = int(round(trees * rnd.uniform(0.5, 1.1)))
            for j in range(h):
                T.dot(x, y - j, 'ca_pine', 2.0 if j else 1.4)
                if j < h - 1 and j % 2 == 0:
                    T.dot(x - 1, y - j, 'ca_pine', 4.4)
                    T.dot(x + 1, y - j, 'ca_pine', 1.2)
            x += rnd.choice([1.6, 2.2, 2.8, 5.2])


def boulders(T, rocks, ramp='ca_sandstone', light=0.0):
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


# ---- trees

def pine(T, x, foot, tall, wide, seed, lit=0.0, droop=0.35, bare=0.12, ramp='ca_pine', low=0.4, high=8.0):
    """One tall near conifer. x: its stem; foot: its last row; tall: rows; wide: half its width near the foot; bare: the share of
    bare trunk. Each side has boughs of its own at unlike heights and lengths, dark beneath, with the sun on the left.
    droop: how far a bough falls to its tip (pine 0.35, cedar 0.6)."""
    rnd = np.random.RandomState(seed)
    top = foot - tall
    for j in range(int(tall * (1 - bare)) - 2, tall + 1):
        T.dot(x, top + j, 'ca_bark', 2.6)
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


def far_pines(T, line, tall, step, seed, gap=3.2, ramp='ca_pine'):
    """A rank of small pines along a ground line: one dark mass of overlapping narrow crowns, unlike in height and spacing, each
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


# ---- water and mist

def water(T, hor, stops, seed, ripple=1.0, ramp='ca_sea'):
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


def river(T, left, right, stops, bank=1.6, seed=3):
    """A bend of calm river across a meadow, between two banks laid by hand as {row: column}-like lists of (row, column). stops:
    (row, step of ca_sea). The far bank is a dark cut 1 px deep, the near one a pale lip. Returns the water's mask."""
    a = np.round(np.interp(YY, *zip(*left)))
    b = np.round(np.interp(YY, *zip(*right)))
    on = (XX >= a) & (XX <= b) & (YY >= left[0][0])
    s = np.interp(YY, *zip(*stops)) + 1.1 * (vn(XX * 0.22, YY, 1.2, seed) - 0.5)
    T.put(on, 'ca_sea', whole(s, 2))
    up = np.roll(on, 1, 0)
    up[:int(left[0][0]) + 1] = True                      # no bank where it comes out from under the trees
    down = np.roll(on, -1, 0)
    down[-1] = True
    T.put(on & ~up, 'ca_meadow', bank)                   # the cut bank, in shade, on the far side
    T.put(~on & up & (YY > left[0][0]), 'ca_meadow', 8.0)         # the lit lip on the near side
    return on


def fall(T, left, right, p, seed, tone=7.6, lace=0.0, run=2):
    """Falling water between two edges laid by hand from lip to foot, (row, column) lists, at pose p. Threads of unlike fixed tones run
    down it, and soft plumes slide along them `run` rows a pose; its sunny left side is cream, its right side lilac-blue.
    lace: how much its right edge frays."""
    a, b = np.interp(YY, *zip(*left)), np.interp(YY, *zip(*right))
    y = np.mod(YY - run * p, 2 * BEATS)                  # the plumes repeat every 64 rows, which is one loop at 2 rows a pose
    u = (XX - a) / np.maximum(1, b - a)
    plume = np.zeros((N, N))
    for q, w in ((0, 1 - y / (2 * BEATS)), (2 * BEATS, y / (2 * BEATS))):
        plume += w * vn(XX * 1.35 + 0.1 * YY, y - q, 4.6, seed)
    thread = _hash(np.round(XX - np.round(a)), 0, seed + 5) - 0.5
    edge = b - lace * np.round(1.6 * vn(0 * XX, np.mod(YY - run * p, 2 * BEATS) // 2, 1.6, seed + 2))
    on = (YY >= left[0][0]) & (YY <= left[-1][0]) & (XX >= np.round(a)) & (XX <= np.round(edge))
    s = tone + 2.2 * thread + 5.2 * (plume - 0.5) - 2.6 * np.clip(u - 0.6, 0, 0.4) / 0.4 + 1.5 * (YY == left[0][0])
    T.put(on, 'ca_mist', whole(np.clip(s, 3.4, 9.6), 2))
    return on


def mist(M, p):
    """A bank of mist at pose p: how thick it is, 0..1 in fifths, and its tone as a step of ca_mist. M: its puffs, far to near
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
    im[:] = im * (1 - amount[..., None]) + colours('ca_mist', tone) * amount[..., None]


# ---- a street, for the towns

# a small parked car of no make, facing left, the sun on its left: b body, l lit body, d its shade, g glass, p pale glass, k tyre, h hub, y lamp, r tail lamp
CAR = ['.....llbbbb.....',
       '....pg.bgggd....',
       '...pgg.bgggbd...',
       '.lllllbbbbbbbbd.',
       'ylbbbbbbbbbbbbdr',
       'dbkkbbbbbbbkkddd',
       '..khk.....khk...',
       '...k.......k....']
# one person walking left: h hair, s skin, c coat, d the coat's shade, t near leg, q far leg
WALKER = [['.hh', '.sh', '.cc', 'ccd', 'scd', '.tt', '.t.q', 't..q'], ['.hh', '.sh', '.cc', '.cd', '.cd', '.tq', '.tq', '.tq']]


def house(T, x, foot, wide, tall, paint, trim=9.0, side=1):
    """One narrow painted front, flat to us, between x and x + wide: a bay of two tall lights to one side, a smaller window, a door
    at the other side of the foot and a cornice. paint: (ramp, step)."""
    ramp, s = paint
    top = foot - tall
    T.put((XX >= x) & (XX < x + wide) & (YY > top) & (YY <= foot), ramp, s)
    T.put((XX >= x + wide - 1) & (XX < x + wide) & (YY > top) & (YY <= foot), ramp, s - 2)
    T.put((XX >= x) & (XX < x + wide) & (YY > top) & (YY <= top + 1), 'ca_mist', trim)
    T.put((XX >= x) & (XX < x + wide) & (YY == top + 2), ramp, s - 2.6)
    bay = x + 1 if side > 0 else x + wide - 6
    for floor in range(2):
        y = top + 5 + floor * 9
        if y + 5 > foot - 1:
            break
        T.put((XX >= bay) & (XX < bay + 5) & (YY >= y - 1) & (YY <= y + 5), ramp, s + 1.4)
        T.put((XX == bay + 4) & (YY >= y - 1) & (YY <= y + 5), ramp, s - 1)
        T.put((XX >= bay + 1) & (XX < bay + 4) & (YY >= y) & (YY <= y + 3), 'ca_lamp' if floor else 'ca_sea', 8.0 if floor else 3.4)
        T.put((XX == bay + 1) & (YY >= y) & (YY <= y + 3), 'ca_lamp' if floor else 'ca_sea', 9.4 if floor else 6.0)
    door = x + wide - 4 if side > 0 else x + 1
    T.put((XX >= door) & (XX < door + 2) & (YY > foot - 6) & (YY <= foot), 'ca_bark', 2.4)
    T.put((XX >= door) & (XX < door + 2) & (YY == foot - 5), 'ca_lamp', 7.6)


# ---- what is alive, and the flowers: drawn by hand

# mule deer facing left, by size: b coat, l its lit back, d its shaded belly, e the big ears, m pale muzzle, k black nose, r pale rump, t dark tail tip,
# f near leg, q far leg
DEER = {
    10: dict(graze=['......llll.',
                    '....llbbbbr',
                    '...bbbbbbbr',
                    '..bbbbbbddt',
                    '.ebb.fdd.f.',
                    'eeb..f.q.fq',
                    '.bb..f.q.fq',
                    'km...f.q.fq'],
             half=['......llll.',
                   '....llbbbbr',
                   '.e.bbbbbbbr',
                   '.eebbbbbddt',
                   '.bb..fdd.f.',
                   'mbb..f.q.fq',
                   'k....f.q.fq',
                   '.....f.q.fq'],
             look=['.e.e.......',
                   '.eee.......',
                   'mbb........',
                   'kbb........',
                   '..bbllllll.',
                   '..bbbbbbbbr',
                   '...bbbbbbbr',
                   '...bbbbbddt',
                   '....fdd.ff.',
                   '....f.q.f.q',
                   '....f.q.f.q',
                   '....f.q.f.q']),
    8: dict(graze=['....llll.',
                   '..llbbbbr',
                   '..bbbbbbr',
                   '.ebb.dd.t',
                   'ebb.f.q.f',
                   'mb..f.q.f',
                   'k...f.q.f'],
            step=['....llll.',
                  '..llbbbbr',
                  '..bbbbbbr',
                  '.ebb.dd.t',
                  'ebb.f..qf',
                  'mb.f..q.f',
                  'k..f..q.f']),
    6: dict(graze=['..llll.',
                   '.lbbbbr',
                   'ebbbbbr',
                   'eb.f.dq',
                   'm..f..q']),
}
DEER_INK = dict(b='#8C6454', l='#B88C6C', d='#5E4250', e='#6E4C50', m='#E4CDB8', k='#2E2036', r='#F6E6D0', t='#4A3244', f='#5E4248', q='#7A5E5C')

# dogwood flowers, each turned its own way, of four to six unlike bracts: w cream in the light, c cream turned away, v lilac shade, g the heart's
# green, y its gold
FLOWERS = [
    ['.ww...',               # 0 open toward the left and above
     'wwwvww',
     '.vgyww',
     'ccygv.',
     'ccvccc',
     '...cc.'],
    ['..www.',               # 1 open to the right
     'ww.ww.',
     'wwvyww',
     '.cgyvw',
     'cccvc.',
     '.cc...'],
    ['.ww.ww',               # 2 seen from a little below
     '.wwvww',
     'wvgyv.',
     'ccvccc',
     '.cc.c.'],
    ['ww.w.',                # 3 half turned away
     'wwvww',
     '.gyww',
     'ccvc.',
     '.cc..'],
    ['.ww..',                # 4 small
     'wwgww',
     'cvycc',
     '.cc..'],
    ['.ww.',                 # 5 opening
     'wwyw',
     'cvgc',
     '.cc.'],
]
FLOWER_INK = dict(w='#FFFBEA', c='#EADFDC', v='#AFA3CC', g='#8CA83C', y='#D8B83C')
PETAL_INK = [dict(a='#FFF6E2', b='#CBBEDA'), dict(a='#EADFDC', b='#FFF6E2')]


def figure(im, rows, x, foot, ink):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


def dogwood(T, boughs, leaves):
    """A dogwood branch: boughs, each a hand-laid line (x, row, half thickness); leaves: (x, row, dx, drow, step), each one pointed oval from its stalk to
    its tip, its sunny half a step and a half lighter."""
    for x, y, dx, dy, step in leaves:
        long = math.hypot(dx, dy)
        u = ((XX - x) * dx + (YY - y) * dy) / long ** 2
        v = ((XX - x) * dy - (YY - y) * dx) / long
        on = (u >= -0.05) & (u <= 1.05) & (np.abs(v) <= 0.34 * long * np.sin(np.pi * np.clip(0.08 + 0.9 * u, 0, 1)) + 0.15)
        T.put(on, 'ca_meadow', whole(np.clip(step - 1.2 + 1.6 * (v * dx > 0) - 0.8 * (u > 0.8), 1, 8)))
    for line in boughs:
        for (x0, y0, r0), (x1, y1, r1) in zip(line, line[1:]):
            n = int(3 * max(abs(x1 - x0), abs(y1 - y0))) + 1
            for i in range(n + 1):
                t = i / n
                x, y, r = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r0 + (r1 - r0) * t
                T.dot(x, y, 'ca_bark', 3.8)
                if r > 0.6:
                    T.dot(x, round(y) + 1, 'ca_bark', 1.0)


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 1.4), (4, 3.0), (9, 5.6), (15, 7.8)], warm=(0, 11, 20, 1.0), clouds=[],
        ridges=[],
        faces=[
            # the left walls: the outer buttress looks at the sun, the next plane half away, the last one, beside the fall, right away from it
            dict(pts=[(-1, 11), (2, 8.4), (5, 9), (8, 7), (10.6, 8), (12, 64), (-1, 64)], step=7.4, lean=0.10, fade=2.0, seed=1),
            dict(pts=[(9.5, 8), (12, 4.6), (15, 3.4), (18, 4.4), (20, 64), (10, 64)], step=4.0, lean=-0.06, fade=0.8, seed=2, slab=4),
            dict(pts=[(17.4, 4.4), (20, 4.8), (22, 7), (25, 9), (27, 10), (28, 64), (18, 64)], step=2.2, lean=0.10, fade=0.2, seed=3, grain=0.7, slab=3),
            # the right walls: a low shoulder beyond, a turned corner, and one great sunlit prow in two planes
            dict(pts=[(51, 7), (54, 6), (57, 8.6), (60, 11), (65, 13), (65, 64), (48, 64)], step=6.4, lean=-0.12, fade=1.6, seed=5, slab=4),
            dict(pts=[(43, 1.4), (46, 3), (49, 4), (52, 8), (54, 20), (57, 64), (45, 64)], step=3.0, lean=0.14, fade=0.0, seed=6, grain=0.8, slab=3),
            dict(pts=[(34, 3), (37, 1.4), (40, 0.4), (43.6, 1.4), (45, 12), (48.6, 24), (50, 64), (36, 64)], step=9.0, lean=0.12, fade=1.8, seed=7, slab=4),
            dict(pts=[(26.5, 10), (28.4, 9.4), (30, 6.4), (32, 5.6), (34, 3), (36, 2.4), (36.6, 14), (40, 26), (41, 64), (26.5, 64)], step=8.0, lean=0.05, fade=1.6, seed=14, slab=3.2),
        ],
        low=[
            # the wooded shelf and the lower wall: shade on the left of the gorge, sun on its right
            dict(pts=[(-1, 38.6), (9, 36.4), (17, 34), (24, 33.4), (28, 34.6), (31, 38), (33, 64), (-1, 64)], step=3.4, lean=0.3, fade=0.6, seed=8, slab=4),
            dict(pts=[(38, 37), (46, 35.4), (53, 33.6), (65, 32), (65, 64), (40, 64)], step=6.0, lean=-0.3, fade=2.6, seed=9, slab=4, deep=16),
            dict(pts=[(29, 36.6), (34, 35.4), (39, 37), (42.4, 64), (31, 64)], step=1.8, lean=0.1, fade=0.4, seed=10, grain=0.6),
        ],
        stains=[(31.6, 8, 33, 2.4, 3.4, 0.02), (34.4, 12, 27, 1.2, 1.8, 0.05), (42, 3, 19, 1.6, 2.2, 0.08), (58.5, 13, 26, 1.6, 2.0, 0.0), (4, 12, 25, 1.6, 2.2, 0.08)],
        ledges=[([(0, 24), (4, 22), (9, 23.4)], 7.4, 2.6, 3), ([(37, 29), (40, 27.6), (42, 25)], 9.4, 0, 4), ([(44, 22), (47, 20.6)], 9.4, 0, 4), ([(53, 25), (58, 22.4), (64, 23.4)], 7.4, 3, 5)],
        shelf=[([(0, 38.4), (9, 36.4), (17, 34), (24, 33.4)], 5, 2.6, 11), ([(39, 36.4), (46, 35.4), (53, 33.6), (64, 32)], 6.4, 3.0, 12)],
        upper=([(10, 25.6), (16, 25.4), (22, 24.8), (28, 24.0), (34, 23.6)], [(10, 27.4), (16, 28.4), (22, 29.4), (28, 30.6), (34, 31)]),
        middle=[([(35, 26.6), (37, 28)], [(35, 30.4), (37, 31.4)]), ([(37, 30), (38, 30.6)], [(37, 34), (38, 34)]), ([(39, 32), (40, 33)], [(39, 35.4), (40, 36.4)])],
        lower=([(41, 35.6), (45, 35.4), (50, 34.6)], [(41, 38), (45, 39.4), (50, 41)]),
        base=dict(puffs=[(25, 33.4, 4.6, 2.8), (30, 33.6, 4, 2.4)], strength=0.7, drift=1, seed=3),
        foot=dict(puffs=[(34, 49.4, 4.6, 2.2), (41, 49.8, 4.6, 2.0)], strength=0.75, drift=1, seed=6),
        gust=dict(at=(30, 28), go=(20, -4), when=(4, 25), size=(4.0, 8.5), strength=1.1, seed=2),
        ranks=[([(0, 48), (12, 48), (22, 49), (29, 50)], 11, 2.2, 21), ([(43, 50), (48, 49), (64, 49)], 14, 2.0, 22), ([(0, 50), (12, 50), (24, 51), (28, 51)], 7, 3.0, 23), ([(44, 51), (64, 51)], 10, 2.4, 24)],
        trees=[dict(x=3, foot=51, tall=25, wide=4.6, seed=5), dict(x=13, foot=51, tall=17, wide=3.6, seed=8), dict(x=20, foot=51, tall=11, wide=3.0, seed=9),
               dict(x=62, foot=51, tall=27, wide=5, seed=25, lit=-1), dict(x=55, foot=51, tall=21, wide=4.6, seed=28, lit=-1), dict(x=48, foot=51, tall=16, wide=3.8, seed=29, lit=-0.6)],
        meadow=50,
        left=[(50, 33), (52, 29), (54, 22), (56, 20.5), (58, 23), (60, 28), (63, 33)], right=[(50, 41), (52, 37), (54, 31), (56, 32), (58, 37), (60, 44), (63, 54)],
        sea=[(50, 7.4), (54, 6.4), (63, 4.0)], mirror=(36, 51, 54), light=dict(x=23, rows=(51, 62), half=(0.6, 3.0), lean=17, seed=4),
        boughs=[[(64, 35, 1), (58, 37.6, 1), (52, 40.6, 0.5), (46, 43.6, 0.4), (44, 44.6, 0.3)], [(59, 37.2, 0.5), (54, 32.6, 0.3)], [(55, 39, 0.5), (53, 43.4, 0.3)], [(64, 39, 0.5), (61, 42, 0.3)]],
        leaves=[(47, 43, -4, -2, 6), (44, 44.6, -3, 2, 6.6), (53, 46, -4, 1.4, 5.4), (51, 33, -4, 0, 6.6), (54, 42, 4, 2, 4.6), (61, 36.4, 2.4, -4, 6), (56, 34.4, 1, -3.8, 6.6)],
        flowers=[(0, 57, 32), (1, 46, 37), (2, 49, 29), (3, 59, 41), (4, 41, 42), (5, 52, 43)],
        petals=[(45, 44, -11, 14, 12), (43, 47, -5, 13, 17)],
        deer=[(6, 55, 54, 'far'), (8, 44, 59, 'step'), (10, 5, 62, 'look')]),
    False: dict(
        sky=[(0, 1.35), (10, 1.75), (20, 3.2), (27, 5.4), (34, 8.0)], warm=None, clouds=[],
        ridges=[dict(line=[(14, 33), (24, 32), (31, 34), (38, 31.4), (45, 33), (52, 30.6), (58, 31.4), (64, 34)], foot=46, step=4.0, seed=3, rag=0.8)],
        faces=[
            dict(pts=[(30, 37), (33, 35.4), (36, 37), (40, 41), (44, 43), (46, 64), (28, 64)], step=3.6, lean=0.3, fade=0.0, seed=16, grain=0.8),
            dict(pts=[(20, 33), (23, 31.4), (27, 32.4), (30, 35), (33, 36), (34, 41), (36, 64), (20, 64)], step=6.6, lean=0.2, fade=1.0, seed=15, slab=3),
            dict(pts=[(-1, 2), (1, 1), (3, 3.4), (4, 6), (5, 64), (-1, 64)], step=2.4, lean=0.05, fade=0.2, seed=3, grain=0.7, slab=3),
            dict(pts=[(10, 2), (12, 1.4), (14, 4), (14.6, 10), (15.6, 11), (15.8, 24), (17, 27), (18.4, 28), (19, 32), (22, 34), (23, 64), (10, 64)], step=3.0, lean=0.1, fade=0.0, seed=6, grain=0.8, slab=3),
            dict(pts=[(4, 6), (6.6, 5.6), (7.6, 3), (9, 2.4), (10, 0.6), (12, 1.2), (12.6, 8), (12.2, 14), (13.6, 20), (14.4, 28), (17, 33), (18, 64), (4, 64)], step=8.7, lean=0.07, fade=1.6, seed=7, slab=3.2),
        ],
        low=[
            dict(pts=[(-1, 37), (5, 36), (10, 39), (13, 42), (14, 64), (-1, 64)], step=3.4, lean=0.3, fade=0.6, seed=8, slab=4),
            dict(pts=[(18, 37.6), (24, 39), (30, 41), (36, 44), (38, 64), (20, 64)], step=6.0, lean=-0.3, fade=2.6, seed=9, slab=4, deep=16),
            dict(pts=[(9, 38.6), (14, 37.4), (19, 39), (21.4, 64), (12, 64)], step=1.8, lean=0.1, fade=0.4, seed=10, grain=0.6),
        ],
        stains=[(9.4, 6, 34, 1.8, 3.2, 0.03), (12, 4, 15, 1.2, 1.8, 0.02)],
        ledges=[],
        shelf=[([(0, 37), (3, 36)], 5, 2.4, 11), ([(19, 38), (24, 39), (30, 41)], 6.4, 0, 12)],
        upper=([(5, 4.2), (14, 3.8), (24, 3.2), (30, 3.0), (36, 3.0)], [(5, 6), (14, 7), (24, 8), (30, 9.4), (36, 10)]),
        middle=[([(37, 5.6), (39, 7)], [(37, 9.4), (39, 10.4)]), ([(39, 9), (40, 9.6)], [(39, 13), (40, 13)]), ([(41, 11), (42, 12)], [(41, 14.4), (42, 15.4)])],
        lower=([(43, 14.6), (47, 14.4), (51, 13.6)], [(43, 17), (47, 18.4), (51, 20)]),
        base=dict(puffs=[(4, 35.4, 4.4, 2.8), (9, 35.6, 4, 2.4)], strength=0.7, drift=1, seed=3),
        foot=dict(puffs=[(13, 50.4, 4.6, 2.2), (20, 50.8, 4.6, 2.0)], strength=0.75, drift=1, seed=6),
        gust=dict(at=(9, 32), go=(17, -1), when=(4, 25), size=(3.6, 7.0), strength=1.1, seed=2),
        ranks=[([(0, 50), (8, 51)], 8, 2.2, 21), ([(23, 51), (30, 50), (64, 50)], 12, 2.0, 22), ([(0, 52), (9, 52)], 5, 3.0, 23), ([(24, 52), (64, 52)], 9, 2.4, 24)],
        trees=[dict(x=62, foot=52, tall=25, wide=4.8, seed=5, lit=-1), dict(x=55, foot=52, tall=21, wide=4.4, seed=28, lit=-1), dict(x=48, foot=52, tall=17, wide=3.8, seed=29, lit=-0.6), dict(x=40, foot=52, tall=12, wide=3, seed=9)],
        meadow=51,
        left=[(51, 13), (53, 15), (55, 19), (57, 22), (59, 21), (61, 18), (63, 14)], right=[(51, 20), (53, 24), (55, 30), (57, 34), (59, 36), (61, 36), (63, 35)],
        sea=[(51, 7.4), (55, 6.4), (63, 4.0)], mirror=(17, 52, 55), light=dict(x=26, rows=(52, 63), half=(0.6, 2.6), lean=0, seed=4),
        boughs=[[(64, 36, 1), (60, 38, 1), (54, 41, 0.5), (48, 44, 0.4), (46, 45, 0.3)], [(61, 37.5, 0.5), (56, 33, 0.3)], [(57, 39.5, 0.5), (55, 43.4, 0.3)], [(64, 40, 0.5), (62, 42, 0.3)]],
        leaves=[(49, 43.4, -4, -2, 6), (47, 45, -4, 1, 6.6), (55, 46, -4, 1.4, 5.4), (54, 33, -4, 0, 6.6), (56, 42, 4, 2, 4.6), (62, 37, 2, -4, 6)],
        flowers=[(0, 58, 33), (1, 48, 37), (2, 51, 30), (3, 60, 42), (5, 54, 43)],
        petals=[(47, 44, -4, 15, 12), (49, 47, -5, 14, 17)],
        deer=[(6, 35, 54, 'far'), (8, 49, 59, 'step'), (10, 2, 62, 'look')]),
}
# the stories of the deer: (from this pose on, its drawing, pixels to the right of its place)
TALES = {'look': [(0, 'graze', 0), (11, 'half', 0), (12, 'look', 0), (21, 'half', 0), (22, 'graze', 0)],
         'step': [(0, 'graze', 0), (5, 'step', -1), (7, 'graze', -1), (9, 'step', -2), (11, 'graze', -2), (25, 'step', -1), (27, 'graze', 0)],
         'far': [(0, 'graze', 0)]}

_STILL = {}


def still(art):
    """The parts that never change: A the view behind the falls, B what stands in front of them, the river's mask."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    A, B = Tones(), Tones()
    sky(A, P['sky'], P['warm'], P['clouds'])
    for r in P['ridges']:
        ridge(A, **r)
    wall(A, P['faces'])
    for s in P['stains']:
        stain(A, *s)
    for pts, lit, trees, seed in P['ledges']:
        ledge(A, pts, lit, trees, seed)
    wall(A, P['low'])
    for pts, lit, trees, seed in P['shelf']:
        ledge(A, pts, lit, trees, seed)
    for line, tall, step, seed in P['ranks']:
        far_pines(B, line, tall, step, seed)
    for t in P['trees']:
        pine(B, **t)
    m = P['meadow']
    s = 5.4 + 1.5 * np.clip((YY - m) / 5, 0, 1) - 2.2 * np.clip((YY - m - 6) / 7, 0, 1) + 2.0 * (vn(XX * 0.35, YY, 1.7, 31) - 0.5) - 1.6 * np.clip((XX - 34) / 30, 0, 1)
    B.put(YY >= m, 'ca_meadow', whole(np.clip(s, 2.5, 8), 2))
    wet = river(B, P['left'], P['right'], P['sea'])
    D = Tones()
    dogwood(D, P['boughs'], P['leaves'])
    _STILL[art] = A, B, D, wet
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, B, D, wet = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    W = Tones()
    fall(W, *P['upper'], p, 1, lace=0.8)
    for i, (a, b) in enumerate(P['middle']):
        fall(W, a, b, p, 4 + i, tone=7.4)
    fall(W, *P['lower'], p, 9)
    W.lay(im)
    lay_mist(im, mist(P['base'], p))
    lay_mist(im, puffs(P['gust'], p), None if art else (XX < 10) | (YY >= 28))
    B.lay(im)
    lay_mist(im, mist(P['foot'], p), (YY < P['meadow']) | wet)
    cx, top, foot = P['mirror']
    for r in range(top, foot + 1):                       # the fall's white in the river, then the evening's gold
        slip = int(round(math.sin(2 * math.pi * (p / BEATS + 0.31 * r))))
        for x in range(cx - 2 + slip, cx + 2 + slip):
            if wet[r, x] and (r - top) % 2 == 0:
                im[r, x] = colours('ca_mist', np.array(8.0))
    for (x, r), a in light_path(P['light'], p).items():
        if wet[r, x] and wet[r - 1, x] and r > P['light']['rows'][0] + 3:
            im[r, x] = colours('ca_sea', np.array(8.4 + 1.6 * a))
    for i, (x, y, dx, dy, begin) in enumerate(P['petals']):
        t = (p - begin) / 11
        if 0 <= t <= 1:
            q = x + dx * t + 1.6 * math.sin(5.5 * t + i), y + dy * t
            figure(im, ['ab'] if (p + i) % 4 < 2 else ['a', 'b'], int(round(q[0])), int(round(q[1])), PETAL_INK[i])
    for kind, x, row, tale in P['deer']:
        _, pose, dx = [q for q in TALES[tale] if q[0] <= p][-1]
        for r, a, b in ((row, 2, kind + 3), (row + 1, 4, kind + 5)):         # its long shadow on the grass, away from the sun
            if r < N:
                im[r, x + a:x + b] *= (0.62, 0.74, 0.80)
        figure(im, DEER[kind][pose], x + dx, row, DEER_INK)
    D.lay(im)
    for n, x, y in P['flowers']:
        figure(im, FLOWERS[n], x, y + len(FLOWERS[n]) - 1, FLOWER_INK)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'falls')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items()}),
                        (TEXT_DARK, {n: range(round(v * 10) + 1) for n, v in SAFE_DARK.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.6
    skies = {'evening': [(y, pk.shade('ca_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {c for ink in [DEER_INK, FLOWER_INK] + PETAL_INK for c in ink.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
