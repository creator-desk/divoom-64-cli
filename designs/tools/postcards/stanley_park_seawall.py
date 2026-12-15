"""stanley-park-seawall: Stanley Park, the opener of the British Columbia series.

The picture. A long pink evening in May on the seawall round Stanley Park in Vancouver. From a little above, a low wall of
grey-gold granite and the path on top of it sweep in one broad curve from the lower left corner out round a wooded point. Tall
dark cedars and firs stand over the path. On the other side lies the bay, calm and bright, with two freighters at anchor and
slate-blue mountains in layers behind them. The sun has almost reached the far ridge, and its light comes down the water.

Something alive. Two cyclists and a pair of walkers are on the path, all coming round the bend toward us and out at the left.
A great blue heron fishes from a dark rock below the wall.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: one cyclist has come round the bend, the
second is on it, a pair of walkers strolls ahead. The cyclists pass and leave. The heron takes a step along its rock, stabs at the
water, and stands again. On the nearer freighter the bridge lights come on softly and go out again. The dashes of sunlight on the water slip
by whole pixels. Everyone who leaves at the left is followed by look-alikes from behind the point, so the loop closes.

The face. The same view drawn lower, with a tall tree only in the left side column: the clock and the date sit on open evening
sky, and nothing at x 10-54 above row 28 changes.

For the rest of the series.

Text, day and sunset: TEXT, a deep spruce clock and an arbutus-red date, dark on pale. Every pixel behind the text and within
2 px of it has relative luminance TEXT_MIN_LUMA or more; SAFE gives the lowest step of each ramp that does.
Text, dusk and night: TEXT_DARK, a moonlit-blue clock and a blossom-pink date, light on dark. Every such pixel has relative
luminance TEXT_DARK_MAX_LUMA or less; SAFE_DARK gives the highest step. Both tables are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). Light comes from low on the right (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay);
- sky (stops of bc_sky, a warm place, thin lit clouds), sun_disc, ridge (one far mountain range in haze, with snow if wanted);
- conifer (one tall near cedar or fir, uneven boughs that droop) and far_firs (a rank of small ones);
- water (a calm sea that mirrors the evening sky) and light_path (the sun's or a lamp's broken dashes on it);
- boulder (a low rock of flat faces), stones (a wall of fitted granite) and mist with lay_mist (soft lumpy banks);
- Ground (a camera over level ground: metres to panel and back), SHIP sprites, HERON, CYCLIST and WALKERS (people from
  9 down to 3 rows) with person;
- curve, smooth_path, vn, ease, whole, colours, beat.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'stanley-park-seawall'
FRAMES, SPEED = 48, 200
META = {"title": "Stanley Park", "category": "nature",
        "description": "Cyclists and walkers follow the seawall round Stanley Park in Vancouver at sunset, with freighters at anchor "
                       "in the bay and a heron fishing from the rocks. #vancouver #sunset #pixelart"}
# the series' day and sunset pair, dark on pale: a deep spruce clock and an arbutus-red date
TEXT = ('#06332C', '#5E1020')
# the series' dusk and night pair, light on dark: a moonlit-blue clock and a blossom-pink date
TEXT_DARK = ('#DCEEFF', '#FFB9B4')
# the luminance allowed behind each pair for 4.5:1, with a margin
TEXT_MIN_LUMA, TEXT_DARK_MAX_LUMA = 0.31, 0.09
# the lowest step of each ramp that is safe behind TEXT, and the highest that is safe behind TEXT_DARK (None: no step is)
SAFE = {'bc_sky': 1.5, 'bc_dusk': 6.9, 'bc_cedar': 8.0, 'bc_leaf': 5.3, 'bc_mount': 5.4, 'bc_rock': 6.1, 'bc_sea': 5.5,
        'bc_mist': 2.4, 'bc_wood': 6.2, 'bc_lamp': 5.4, 'bc_sand': 3.9, 'bc_bloom': 5.8}
SAFE_DARK = {'bc_sky': None, 'bc_dusk': 3.6, 'bc_cedar': 4.7, 'bc_leaf': 2.0, 'bc_mount': 2.1, 'bc_rock': 3.0, 'bc_sea': 2.6,
             'bc_mist': None, 'bc_wood': 3.2, 'bc_lamp': 2.5, 'bc_sand': 0.8, 'bc_bloom': 2.8}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # evening and soft day sky: slate blue (0-1), periwinkle (2-3), lilac (4), pink (5-6), apricot (7-8), pale gold (9-10)
    'bc_sky': pk.make_ramp(['#5878B4', '#8EA4D2', '#C6B2DA', '#F2B6C6', '#FFC8A2', '#FFEABC']),
    # dusk and night sky: night blue (0-2), violet (3-4), plum (5), rose (6-7), apricot (8), gold (9-10)
    'bc_dusk': pk.make_ramp(['#0E1638', '#1E2E66', '#464890', '#86589A', '#D4788C', '#FFB07A', '#FFE4AE']),
    # cedars and firs: blue shade (0-2), deep cedar green (3-5), lit needles (6-8), low sun on them (9-10)
    'bc_cedar': pk.make_ramp(['#0A1C36', '#0E3442', '#1A504A', '#387656', '#7CA462', '#E0D48C']),
    # meadow, sedge, fern and new leaf: blue-green shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'bc_leaf': pk.make_ramp(['#12363E', '#1C5E4A', '#428A42', '#88B640', '#C8DA5C', '#FAF2A6']),
    # slate mountains: near blue (0-3), middle slate (4-5), far lilac (6-8), rose haze or alpenglow (9-10)
    'bc_mount': pk.make_ramp(['#20304E', '#3A5274', '#627E9E', '#96A6C2', '#CCBED0', '#F8D6CA']),
    # granite and basalt: violet-black (0-2), slate grey (3-4), warm grey (5-6), grey-gold (7-8), sunlit (9-10)
    'bc_rock': pk.make_ramp(['#1C1A36', '#403C5A', '#6E6678', '#A2938E', '#D6C09C', '#FCE8BC']),
    # sea and fjord water: deep (0-2), blue-green (3-4), silver blue (5-6), lilac-rose (7-8), apricot shine (9-10)
    'bc_sea': pk.make_ramp(['#0C2446', '#1A4A6E', '#3C7C98', '#86A8C2', '#DCBCCC', '#FFDEBA']),
    # mist, spray, foam, snow: blue shade (0-2), silver (3-6), rose-white (7-8), warm white (9-10)
    'bc_mist': pk.make_ramp(['#4A5E82', '#7C92B0', '#AEBECE', '#D4DADE', '#F2E4DE', '#FFF6E6']),
    # weathered wood: drift logs, rails, bark: violet-brown (0-2), grey-brown (3-5), silver (6-8), bleached (9-10)
    'bc_wood': pk.make_ramp(['#221A32', '#48343E', '#7C5C54', '#AE8E78', '#DAC2A2', '#FAECD0']),
    # city windows, lamps, lanterns: plum (0-1), rust (2-4), amber (5-6), gold (7-8), cream (9-10)
    'bc_lamp': pk.make_ramp(['#3C1838', '#7C2C3A', '#C45432', '#F4923C', '#FFCA6A', '#FFF2C4']),
    # sand and dry hills: violet shade (0-2), damp rose-brown (3-5), sand (6-8), sunlit (9-10)
    'bc_sand': pk.make_ramp(['#4A3A5C', '#80667A', '#B4948C', '#DEBE9A', '#F6DEB2', '#FFF6DC']),
    # arbutus bark (2-5), flowers and blossom (6-8), petal white (9-10), out of wine shade (0-1)
    'bc_bloom': pk.make_ramp(['#3A1032', '#7C2034', '#C04636', '#EC7E70', '#FAB6BE', '#FFEAEA']),
})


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
            im[on] = colours(name, whole(s, 4 if name in ('bc_sky', 'bc_dusk') else 2))[on]


# ---- sky and far ridges

def sky(T, stops, warm, clouds=(), ramp='bc_sky'):
    """The evening: stops of (row, step of the ramp); warm: (x, row, reach, lift) round the sun; clouds: (x, row, half length,
    depth), long thin drifts lit along their lower edge."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up = warm
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(clouds):
        u = (XX - cx) / half
        y0 = cy - 0.06 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.6 + 0.8 * vn(XX, 0 * XX, 5, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.0 + 1.0 * (YY >= np.round(y0)), s)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.6), 4))


def sun_disc(T, x, y, r, ramp='bc_sky'):
    """The sun itself, cut off below by whatever is painted next."""
    T.put(np.hypot(XX - x, YY - y) <= r, ramp, 10)


def ridge(T, line, foot, step, seed, rag=1.0, sun=None, snow=None):
    """One range of far mountains in haze. line: its skyline (column, row), by hand; foot: its last row; step: its tone of
    bc_mount at the crest, two steps paler at the foot; rag: how broken the crest is; sun: the column where its crest is
    warmest; snow: rows of broken snow under the highest crests."""
    top = np.round(np.interp(XX, *zip(*line)) + rag * (vn(XX, 0 * XX, 2.2, seed) - 0.5))
    d = YY - top
    high = min(r for _, r in line)
    on = (d >= 0) & (YY <= foot)
    lean = XX + 0.9 * d                                  # spurs fall away to the left, their right sides in the light
    fold = vn(lean, YY * 0.5, 3.4, seed + 1) - 0.5
    s = step + 1.8 * np.clip((YY - high) / max(1, foot - high), 0, 1) + 1.3 * fold * (d > 0)
    if sun is not None:
        s = s + 1.4 * np.exp(-((XX - sun) / 12) ** 2)
    T.put(on, 'bc_mount', whole(np.clip(s, 0, 10), 2))
    if snow:
        lies = on & (d < snow * np.clip(1.6 - (top - high) / 3, 0, 1) * (0.5 + vn(lean, YY, 2.0, seed + 2)))
        T.put(lies, 'bc_mist', whole(np.where(fold > 0, 8.0, 4.6), 2))


# ---- trees

def conifer(T, x, foot, tall, wide, seed, lit=0.0, droop=0.55, low=0.4, high=7.6):
    """One tall near conifer. x: its stem; foot: its last row; tall: rows; wide: half its width at the foot. Each side has boughs
    of its own, at unlike heights and lengths, that droop and end ragged; they are dark beneath, with the sun on the right.
    droop: how far a bough falls to its tip (cedar 0.7, fir 0.4); lit: steps of light for the whole tree."""
    rnd = np.random.RandomState(seed)
    top = foot - tall
    T.dot(x, top, 'bc_cedar', 3.4 + lit)
    T.dot(x, top + 1, 'bc_cedar', 2.6 + lit)
    boughs = []
    for side in (-1, 1):
        h = 1.6 + 0.8 * (side > 0)
        while h < tall:
            f = h / tall
            boughs.append((h, side, (0.7 + wide * f ** 0.85) * rnd.uniform(0.72, 1.12)))
            h += rnd.uniform(1.7, 2.7) + 1.3 * f
    for h, side, reach in sorted(boughs):                # the lower boughs lie over the ones above them
        thick = 1.5 + 2.0 * h / tall
        n = int(round(reach))
        for i in range(0, n + 1):
            u = i / max(1, n)
            fall = droop * i * (0.6 + 0.5 * u)
            for j in range(int(round(thick * (1 - 0.62 * u) + 0.6))):
                y = top + h + fall + j
                if y > foot:
                    continue
                s = (2.2 if side < 0 else 4.0) + 1.8 * u * (side > 0) + 0.8 * u * (side < 0) - 1.35 * j
                s += 1.3 * (j == 0) * (side > 0) + 0.9 * (_hash(i, h, seed) - 0.5)
                T.dot(x + side * i, y, 'bc_cedar', min(high, max(low, round(s + lit))))


def far_firs(T, line, tall, step, seed, gap=3.2):
    """A rank of small firs along a ground line: one dark mass of overlapping narrow cones, unlike in height and spacing, each
    with a 1 px tip and its sunny side on the right. line: the ground (column, row); tall: rows; gap: pixels between stems."""
    rnd = np.random.RandomState(seed)
    x, end = line[0][0] - 1.0, line[-1][0]
    while x <= end:
        h = tall * rnd.uniform(0.5, 1.12)
        foot = float(np.interp(x, *zip(*line)))
        d = YY - round(foot - h)
        half = 0.35 + 0.24 * d + 0.7 * (_hash(XX > x, YY // 2, seed + round(x)) - 0.4)
        on = (d >= 0) & (YY <= round(foot)) & (np.abs(XX - round(x)) <= np.where(d < 2, 0, half)) & (XX <= end)
        s = step + 1.5 * (XX > round(x)) - 0.5 * (XX < round(x)) + 1.0 * (d < 2) - 0.07 * d + 1.2 * (_hash(XX, YY // 2, seed) - 0.5)
        T.put(on, 'bc_cedar', whole(np.clip(s, 0.4, 7)))
        x += gap * rnd.uniform(0.6, 1.4)


# ---- ground, wall, rock

class Ground:
    """Level ground seen from `eye` metres above it: hor, the horizon's row; f, the lens in pixels; cx, the middle column."""

    def __init__(self, hor, eye, f, cx=32.0):
        self.hor, self.eye, self.f, self.cx = hor, eye, f, cx

    def plan(self, x, row):
        """The place on the ground (across, away), in metres, that the panel shows at (x, row); row below the horizon."""
        z = self.f * self.eye / np.maximum(1e-3, np.asarray(row, float) - self.hor)
        return (np.asarray(x, float) - self.cx) * z / self.f, z

    def panel(self, x, z, y=0.0):
        """The panel's (column, row) of a place in metres, y over the ground."""
        return self.cx + self.f * x / z, self.hor + self.f * (self.eye - y) / z

    def scale(self, row):
        """Pixels to the metre for something standing at a row."""
        return (row - self.hor) / self.eye


def smooth_path(pts, n=400):
    """A smooth line through any points (Catmull-Rom), as an array of n points evenly spaced along it."""
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for t in np.linspace(0, 1, 60, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    out = np.array(out + [p[-1]])
    at = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(out, axis=0).T))])
    s = np.linspace(0, at[-1], n)
    return np.stack([np.interp(s, at, out[:, 0]), np.interp(s, at, out[:, 1])], axis=1)


def stones(x, d, size, seed):
    """The tone of fitted granite, as steps to add: one tone to a stone, courses out of step. x: along the wall and d: down it,
    both in pixels; size: a course's depth at that place."""
    course = np.floor(d / size)
    wide = 1.9 * size
    n = np.floor(x / wide + 0.5 * (course % 2) + 0.35 * _hash(course, 0 * x, seed))
    return 2.0 * (_hash(n, course, seed + 1) - 0.5)


def boulder(T, faces, light=0.0):
    """A low rock of hand-placed flat faces, far ones first: (its corners (x, row), step of bc_rock)."""
    for pts, step in faces:
        on = np.zeros((N, N), bool)
        j = len(pts) - 1
        for i, (xi, yi) in enumerate(pts):
            xj, yj = pts[j]
            with np.errstate(divide='ignore', invalid='ignore'):
                on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / ((yj - yi) or 1e-9) + xi)
            j = i
        T.put(on, 'bc_rock', step + light)


# ---- water, mist

def water(T, hor, stops, seed, ripple=1.0):
    """A calm sea that mirrors the evening sky: stops of (rows below the horizon, step of bc_sea), broken by long level bars that
    grow toward us."""
    d = YY - hor
    s = np.interp(d, [r for r, _ in stops], [v for _, v in stops])
    near = np.clip(d / 34, 0, 1)
    bar = vn(XX * (0.30 - 0.17 * near), YY, 1.15, seed) - 0.5
    T.put(d >= 0, 'bc_sea', whole(np.clip(s + ripple * (0.9 + 1.0 * near) * bar, 0, 10), 2))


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
    """A bank of mist at pose p: how thick it is, 0..1 in fifths, and its tone as a step of bc_mist. M: its puffs, far to near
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


def lay_mist(im, bank):
    """Lay mist over a picture."""
    amount, tone = bank
    im[:] = im * (1 - amount[..., None]) + colours('bc_mist', tone) * amount[..., None]


# ---- what is alive, and the ships: drawn by hand

# a cyclist riding to the left. h helmet or hair, s skin, c coat, d the coat's shade, t trousers, b the bicycle's frame,
# w a wheel's rim: an open ring with the path showing through it, two dark dots when far off. By the rows of the rider.
CYCLIST = {
    9: [['...hh....', '...sh....', '....ccc..', '.ss.ccd..', '..bbbtt..', '.ww.t.ww.', 'w..wtw..w', 'w..w.w..w', '.ww...ww.'],
        ['...hh....', '...sh....', '....ccc..', '.ss.ccd..', '..bbbtt..', '.ww.t.ww.', 'w..wtw..w', 'w..wtw..w', '.ww...ww.']],
    7: [['...hh....', '..ssccd..', '..bbbtt..', '.ww.t.ww.', 'w..wtw..w', 'w..w.w..w', '.ww...ww.'],
        ['...hh....', '..ssccd..', '..bbbtt..', '.ww.t.ww.', 'w..wtw..w', 'w..wtw..w', '.ww...ww.']],
    5: [['..hh..', '.sccd.', '..btt.', 'ww.tww', 'ww..ww'], ['..hh..', '.sccd.', '..btt.', 'wwt.ww', 'ww..ww']],
    4: [['.h..', '.cc.', 'wctw', 'w..w'], ['.h..', '.cc.', 'wctw', 'w..w']],
    3: [['h.', 'cc', 'ww'], ['h.', 'cc', 'ww']],
}
# two people strolling side by side to the left: h s c d t the one nearer the water; H S C D T the other; w the far leg
WALKERS = {
    9: [['.hh..HH.', '.sh..SH.', '.cc..CC.', 'ccd.CCD.', 'ccd.CCD.', '.cd..CD.', '.tt..TT.', '.t.t.T.T', 'tt.t.T.T'],
        ['.hh..HH.', '.sh..SH.', '.cc..CC.', 'ccd.CCD.', 'ccd.CCD.', '.cd..CD.', '.tt..TT.', '.tt..TT.', '.tt..TT.']],
    7: [['sh..SH', 'cc..CC', 'cd..CD', 'cd..CD', 'tt..TT', 't.t.TT', 't.t.T.'], ['sh..SH', 'cc..CC', 'cd..CD', 'cd..CD', 'tt..TT', 'tt.T.T', 't..T.T']],
    5: [['sh.SH', 'cd.CD', 'cd.CD', 'tt.TT', 't..T.'], ['sh.SH', 'cd.CD', 'cd.CD', 'tt.TT', '.t..T']],
    4: [['h.H', 'c.C', 'c.C', 't.T'], ['h.H', 'c.C', 'c.C', 't.T']],
    3: [['h.H', 'c.C', 't.T'], ['h.H', 'c.C', 't.T']],
}
RIDERS = [dict(h='#FFF2D4', s='#E8A07C', c='#E0403C', d='#A02848', t='#2C3462', b='#F8D070', w='#1C1A3C'),
          dict(h='#3C2438', s='#B87450', c='#F4B63C', d='#B8743C', t='#26506A', b='#3CB0B0', w='#1C1A3C')]
PAIR = dict(h='#4A2430', s='#F2B690', c='#3C8CC0', d='#2C5C94', t='#2A2A50', H='#E0DCD8', S='#C08058', C='#C8567C', D='#8A3660', T='#3E3A5A')

# a great blue heron facing left over the water. B slate back and wing, L its lit plumes, n neck, N the neck's shaded edge,
# H white face, k black crest and eye stripe, y the bill, g near leg, q far leg
HERON = {
    'stand': ['...HH......',
              'yyyHkk.....',
              '....nnk....',
              '.....n.....',
              '....nn.....',
              '...nn......',
              '...nnBBB...',
              '...nLBBBBB.',
              '....LLBBBBB',
              '......g.q..',
              '......g.q..',
              '......g.q..',
              '......g.q..'],
    'step': ['...HH......',
             'yyyHkk.....',
             '....nnk....',
             '.....n.....',
             '....nn.....',
             '...nnBBB...',
             '...nLBBBBB.',
             '....LLBBBBB',
             '......g.q..',
             '.....g..q..',
             '....g...q..',
             '....g...q..'],
    'crouch': ['...HH......',
               'yyyHkk.....',
               '....nnk....',
               '...nnBBB...',
               '...nLBBBBB.',
               '....LLBBBBB',
               '......g.q..',
               '......g.q..',
               '.....g..q..',
               '.....g..q..'],
    'stab': ['......BBB...',
             '....nBBBBBB.',
             '...nnLBBBBBB',
             '..nn.LLg..B.',
             '..n...g.q...',
             '.HHk..g.q...',
             '.HHk.g..q...',
             'y....g..q...',
             'y....g..q...',
             'y...........'],             # its last row is the water below the rock's edge
}
HERON_INK = dict(B='#3A4C7C', L='#7088B8', n='#6C6490', H='#FFF6E8', k='#1E1C38', y='#C4803C', g='#2E2A4A', q='#5E5A80')

# ships at anchor. K dark hull, P rust hull, G deck gear, W white house in the sun, w its shaded end, d its bridge windows,
# f funnel, O hatch covers
SHIP = {
    'mid': ['..f.........',
            '.WWw........',
            '.ddd.......G',
            '.WWw.OO.OOKK',
            'PPPPPPPPPPPP',
            '.PPPPPPPPPP.'],
    'small': ['....W..',
              '....W.K',
              'KKKKKKK',
              '.KKKKK.'],
}
SHIP_INK = dict(K='#34345C', P='#8A4844', G='#5A5A7C', W='#FFF0DC', w='#B4A8C4', d='#5A6488', f='#C86048', O='#7C7290')


def person(im, rows, x, foot, ink):
    """Lay a hand-drawn figure on an image, its last row on row `foot`; returns its pixels."""
    mine = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                mine[q] = ink[ch]
                im[q[1], q[0]] = rgb(ink[ch])
    return mine


# ---- the plan, for the art version and the face

# the heron's rock: flat faces, violet on the left, lit on top and toward the sun
ROCKS = [([(48, 64), (49.6, 61.4), (51.4, 59), (56, 58.4), (60, 60), (64, 61), (66, 64)], 1.6), ([(51, 59.6), (53, 58.4), (58, 58.4), (60, 60.4), (54, 61.2)], 5.4),
         ([(60, 60.4), (63, 61.4), (66, 64), (58, 64)], 3.6)]
PLAN = {
    True: dict(
        ground=Ground(24, 5.4, 70), width=3.7, wall=1.5,
        edge=[(-20, 66), (-6, 63.4), (8, 60.6), (20, 57), (31, 52), (40, 46), (45.6, 40), (46, 36), (41.6, 33.4), (33, 32.2), (22, 31.6)],
        sky=[(0, 2.6), (6, 3.8), (12, 5.6), (18, 7.4), (24, 8.4)], warm=(57, 19, 18, 1.2), sun=(58, 16, 3.5),
        clouds=[(45, 5, 14, 2.4), (54, 9, 11, 1.8), (31, 10, 9, 1.4)],
        ridges=[dict(line=[(0, 17), (14, 13.5), (26, 15.5), (36, 12.4), (42, 14.6), (49, 17.4), (56, 18), (64, 14.5)], foot=24, step=6.2, seed=3, rag=0.7, sun=58),
                dict(line=[(20, 17), (30, 18.4), (41, 17.6), (49, 20.4), (57, 21), (64, 19)], foot=24, step=3.2, seed=8, rag=0.6, sun=62)],
        sea=[(0, 9.2), (4, 8.6), (12, 7.8), (24, 6.8), (40, 5.8)],
        light=dict(x=60, rows=(25, 63), half=(1.2, 5.0), lean=-1.0, seed=4),
        ships=[('mid', 37, 29, True), ('small', 51, 26, False)], lamp=(46, 26),
        start=31, ranks=[([(0, 46), (10, 44), (20, 40), (28, 36.6), (35, 33.8)], 21, 1.4, 41), ([(0, 49), (10, 47), (20, 42.6), (28, 38), (35, 34.2)], 12, 2.2, 44)],
        trees=[dict(x=32, foot=34, tall=14, wide=3.4, seed=5), dict(x=27, foot=36, tall=20, wide=4.2, seed=2), dict(x=20, foot=39, tall=31, wide=5.6, seed=3),
               dict(x=12, foot=42, tall=30, wide=5.4, seed=11), dict(x=24, foot=39, tall=13, wide=3.8, seed=12), dict(x=3, foot=47, tall=50, wide=8.5, seed=7),
               dict(x=16, foot=43, tall=14, wide=4.2, seed=15)],
        heron=(48, 58), rocks=ROCKS),
    False: dict(
        ground=Ground(36, 5.0, 70), width=3.7, wall=1.5,
        edge=[(-20, 67), (-6, 65), (8, 62.8), (20, 60), (31, 56.4), (40, 52.2), (45.6, 47.8), (46, 44.8), (41.6, 42.9), (33, 42), (22, 41.6)],
        sky=[(0, 2.6), (10, 3.6), (20, 5.2), (28, 7.0), (36, 8.4)], warm=(57, 32, 16, 1.0), sun=(58, 29.2, 2.8), clouds=[],
        ridges=[dict(line=[(0, 30), (14, 30), (24, 31), (36, 29.4), (43, 30.6), (50, 32), (57, 32), (64, 29.6)], foot=36, step=6.2, seed=3, rag=1.0, sun=58),
                dict(line=[(20, 32), (30, 32.6), (41, 32), (49, 33.6), (57, 34), (64, 32.6)], foot=36, step=3.2, seed=8, rag=0.6, sun=62)],
        sea=[(0, 9.2), (4, 8.6), (10, 7.8), (18, 6.8), (28, 5.8)],
        light=dict(x=60, rows=(37, 63), half=(1.2, 4.4), lean=-1.0, seed=4),
        ships=[('mid', 37, 40, True), ('small', 51, 38, False)], lamp=(46, 37),
        start=31, ranks=[([(0, 51), (10, 50), (20, 47), (28, 45), (35, 43.2)], 15, 1.4, 41), ([(0, 54), (10, 53), (20, 50), (28, 47), (35, 43.6)], 9, 2.2, 44)],
        trees=[dict(x=31, foot=43, tall=9, wide=3, seed=5), dict(x=26, foot=45, tall=14, wide=3.8, seed=2), dict(x=19, foot=47, tall=18, wide=4.6, seed=3),
               dict(x=12, foot=49, tall=15, wide=4.6, seed=11), dict(x=2, foot=53, tall=42, wide=6.5, seed=7)],
        heron=(48, 61), rocks=[([(x, r + 3) for x, r in pts], s) for pts, s in ROCKS]),
}


class Shore:
    """The seawall: its top edge, laid by hand on the panel from near to far, and from it, in metres, the path on its land side
    and the wall's face down to the water."""

    def __init__(self, P):
        G = P['ground']
        self.G, self.P = G, P
        self.edge = smooth_path(P['edge'])
        self.tip = int(np.argmax(self.edge[:, 0]))         # the sample where the wall turns away from us
        self.at = np.stack(G.plan(self.edge[:, 0], self.edge[:, 1]), axis=1)
        d = np.gradient(self.at, axis=0)
        d /= np.maximum(1e-9, np.hypot(*d.T))[:, None]
        self.inland = np.stack([-d[:, 1], d[:, 0]], axis=1)
        px, pz = G.plan(XX, np.maximum(YY, G.hor + 0.5))
        far = np.hypot(px[..., None] - self.at[:, 0], pz[..., None] - self.at[:, 1])
        self.near = np.argmin(far, axis=2)                 # the nearest sample of the edge, and how far it is, in metres
        self.off = np.min(far, axis=2)
        ring = list(map(tuple, self.edge)) + [(-30, self.edge[-1][1]), (-30, 80)]
        on = np.zeros((N, N), bool)
        j = len(ring) - 1
        for i, (xi, yi) in enumerate(ring):
            xj, yj = ring[j]
            if yi != yj:
                on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
            j = i
        self.land = on
        self.path = on & (self.off <= P['width'])
        e = self.edge[:self.tip + 1]
        self.top = np.interp(XX, e[:, 0], e[:, 1], right=-99)
        self.deep = P['wall'] * G.scale(self.top)
        self.face = ~on & (YY >= self.top - 0.5) & (YY <= np.round(self.top + self.deep)) & (XX <= e[-1][0])

    def lane(self, off):
        """The panel places of a line along the path, `off` metres in from the wall, from the far end to the near one, evenly
        spaced in pixels."""
        q = self.at + off * self.inland
        x, y = self.G.panel(q[:, 0], q[:, 1])
        keep = np.stack([x, y], axis=1)[::-1]
        at = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(keep, axis=0).T))])
        s = np.arange(0, at[-1], 0.25)
        return np.stack([np.interp(s, at, keep[:, 0]), np.interp(s, at, keep[:, 1])], axis=1)


# who is on the path: (what, which look, the pose it sets out, metres in from the wall, pixels a pose near us). They go in an
# order in which no one ever catches anyone up: two cyclists, then a pair of walkers who are gone before the next cyclist.
CYCLE_LANE, WALK_LANE = 2.3, 1.5
PARTY = [('ride', 0, 0, CYCLE_LANE, 3.0), ('ride', 1, 8, CYCLE_LANE, 3.0), ('walk', 0, 12, WALK_LANE, 2.0)]
FIRST = 13                             # the pose of that order which is frame 0


def people(S, p):
    """Everyone on the path at pose p, far to near: (rows of the sprite, x, foot row, colours, whether round the bend)."""
    out = []
    for what, look, begin, off, pace in PARTY:
        lane = S.lane(off)
        bend = int(np.argmax(lane[:, 0]))
        t = (p + FIRST - begin) % BEATS
        while True:
            i = float(np.argmax(lane[:, 0] >= S.P['start']))      # quarter pixels along the lane, from behind the trees
            for _ in range(t):
                i += 4 * pace * min(1.0, 0.30 + S.G.scale(lane[min(int(i), len(lane) - 1), 1]) / 6)
            if i >= len(lane) - 1 or (i > bend and lane[int(i), 0] < -6):
                break
            x, y = lane[int(i)]
            high = 1.85 * S.G.scale(y) + 0.8
            poses = CYCLIST if what == 'ride' else WALKERS
            rows = poses[min(poses, key=lambda n: abs(n - high))][t % 2]
            if i < bend - 4:
                rows = [r[::-1] for r in rows]
            out.append((rows, int(round(x - len(rows[0]) / 2)), int(round(y)), RIDERS[look] if what == 'ride' else PAIR, i < bend))
            t += BEATS
    return sorted(out, key=lambda q: q[2])


# the heron's story: (from this pose on, its pose, pixels to the right of its place)
FISHING = [(0, 'stand', 0), (9, 'step', 0), (10, 'stand', -1), (13, 'crouch', -1), (15, 'stab', -1), (17, 'crouch', -1), (18, 'stand', -1),
           (25, 'step', -1), (26, 'stand', 0)]


_STILL = {}


def still(art):
    """The parts that never change: the view with the path, and the trees that stand over it."""
    if art not in _STILL:
        P = PLAN[art]
        S = Shore(P)
        A, B = Tones(), Tones()
        sky(A, P['sky'], P['warm'], P['clouds'])
        sun_disc(A, *P['sun'])
        for r in P['ridges']:
            ridge(A, **r)
        water(A, P['ground'].hor, P['sea'], 21)
        A.put(YY == P['ground'].hor, 'bc_sea', 9.6)
        shade = YY - (S.top + S.deep)                      # the wood's and the wall's shade on the water under them
        under = ~S.land & ~S.face & (shade > 0) & (XX < P['edge'][6][0] + 1)
        dark = under & (shade < (2.5 + 0.8 * S.deep) * (0.6 + 0.8 * vn(XX * 0.35, YY, 1.2, 5)))
        A.put(dark, 'bc_sea', whole(np.clip(2.6 + 0.45 * shade, 2, 5), 2))
        s = 1.5 + 5 * vn(XX, YY, 3, 9)                     # the wood's floor: fern and shade
        A.put(S.land, 'bc_cedar', whole(np.clip(s * 0.5, 0.4, 4)))
        verge = S.land & (S.off > P['width']) & (S.off < P['width'] + 2.2)
        A.put(verge, 'bc_leaf', whole(np.clip(4.6 - 1.2 * (S.off - P['width']) + 2.4 * (vn(XX, YY, 1.5, 10) - 0.4), 1.6, 7)))
        sun = np.clip((XX - 4) / 50, 0, 1)
        A.put(S.path, 'bc_rock', whole(6.6 + 1.2 * sun - 0.9 * (S.off > P['width'] * 0.5), 2))
        A.put(S.path & (S.off < np.maximum(0.45, 0.8 / S.G.scale(np.maximum(YY, S.G.hor + 1)))), 'bc_rock', 9.0)
        d = YY - S.top
        size = np.maximum(1.5, S.deep / 3)
        A.put(S.face, 'bc_rock', whole(np.clip(4.4 + 1.4 * sun + stones(XX, d, size, 31) - 1.2 * (d > 0.75 * S.deep), 1.5, 8)))
        B.name[:] = -1
        for line, tall, step, seed in P['ranks']:
            far_firs(B, line, tall, step, seed)
        for t in P['trees']:
            conifer(B, **t)
        C = Tones()
        boulder(C, P['rocks'])
        tree = B.name >= 0                                 # no lone specks of water between the boughs
        beside = sum(np.roll(tree, q, a).astype(int) for q, a in ((1, 0), (-1, 0), (1, 1), (-1, 1)))
        B.put(~tree & ((beside >= 3) | ((YY >= P['ground'].hor) & (YY < 46) & (XX < 10))
                       | ((XX < 2) & (YY < 44) & (YY > max(P['trees'], key=lambda t: t['tall'])['foot'] - max(t['tall'] for t in P['trees']) + 9))), 'bc_cedar', 2)
        _STILL[art] = S, A, B, C
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    S, A, B, C = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    sea = A.name == A.index('bc_sea')
    for (x, y), a in light_path(P['light'], p).items():
        if sea[y, x] and not (x <= P['heron'][0] + 10 and y >= P['heron'][1] - 12):      # calm water behind the heron
            im[y, x] = colours('bc_sky', np.array(8.2 + 1.6 * a))
    for kind, x, foot, flip in P['ships']:
        rows = [r[::-1] if flip else r for r in SHIP[kind]]
        person(im, rows, x, foot, SHIP_INK)
    glow = ease(min((p - 11) / 5, (30 - p) / 5))         # the bridge lights of the nearer freighter, and their light on the water
    x, y = P['lamp']
    for dx, dy, most in ((-1, 0, 1.0), (0, 0, 1.0), (1, 0, 1.0), (0, 4, 0.8), (-1, 4, 0.8), (1, 6, 0.6), (0, 6, 0.6), (-1, 8, 0.4)):
        c = colours('bc_lamp', np.array(7.6 if dy == 0 else 7.0))
        if dy == 0 or sea[y + dy, x + dx]:
            im[y + dy, x + dx] += (c - im[y + dy, x + dx]) * most * round(4 * float(glow)) / 4
    folk = people(S, p)
    for rows, x, foot, ink, far in folk:
        if far:
            person(im, rows, x, foot, ink)
    B.lay(im)
    C.lay(im)
    hx, hy = P['heron']
    _, pose, dx = [q for q in FISHING if q[0] <= p][-1]
    if pose == 'stab' or p in (17, 18):                  # the ring its bill leaves on the water
        for x, y in ((hx - 4, hy + 1), (hx - 3, hy + 1), (hx - 1, hy + 2), (hx, hy + 2), (hx + 1, hy + 1)):
            im[y, x] = colours('bc_mist', np.array(8.0))
    person(im, HERON[pose], hx + dx, hy + (pose == 'stab'), HERON_INK)
    for rows, x, foot, ink, far in folk:
        if not far:
            if foot + 1 < N:                             # a soft shadow on the path, toward us and to the left
                for i in range(max(0, x - 1), min(N, x + len(rows[0]) - 1)):
                    if S.path[foot + 1, i]:
                        im[foot + 1, i] *= (0.80, 0.78, 0.86)
            person(im, rows, x, foot, ink)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'seawall')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items()}),
                        (TEXT_DARK, {n: range(round(v * 10) + 1) for n, v in SAFE_DARK.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.5
    skies = {'evening': [(y, pk.shade('bc_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {c for ink in RIDERS + [PAIR, HERON_INK, SHIP_INK] for c in ink.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
