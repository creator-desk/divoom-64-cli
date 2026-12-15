"""wallowa-lake: Wallowa Lake at first light, from the Oregon series.

The picture. Early on a May morning in the flowering meadow at the foot of the lake, looking south up the water. Two smooth, straight, grassy moraines
run in from the sides like the walls of a trough and hold the long lake between them. The Wallowas close its far end: broad, dark-flanked mountains with
snow on their upper halves and fir forest at their feet. The sun comes low from the left, which is east: it gilds the snow and the crest of the right-hand
moraine and leaves the rest in blue and lilac shade. A thin sheet of mist lies on the far water and the peaks are faintly mirrored in the near water.

Something alive. Three loose horses in the grass and flowers: a bay mare by the shore, her buckskin foal beside her and a dapple grey nearer to us.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the bay looks out over the lake, the grey grazes. A fish rises and
small rings spread on the near water. The bay lowers her head and grazes, the grey moves on two steps, the foal nuzzles its mother's flank, tails
flick, and the mist slides a little and thins. Then the grey shifts back, the mist gathers and the bay lifts her head again.

The face. Plain morning sky lies behind the clock and the date. Nothing at x 10-54 above row 28 changes.

The ramps `or_*` and the small painting helpers are those of the series' opener, gorge_wildflowers.py. New here, for others to copy: massif (snowy
mountains from a skyline and hand-laid ribs), moraine (one smooth straight slope down to the water), mirror (slopes and peaks turned over on one ramp),
meadow with drift and plant (flowers), and the horses.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'wallowa-lake'
FRAMES, SPEED = 48, 200
META = {"title": "Wallowa Mountains", "category": "nature",
        "description": "Horses graze a flowering meadow at the foot of Wallowa Lake, a clear lake between two long grassy moraines, as the first sun "
                       "reaches the snowy Wallowa Mountains. #oregon #horses #pixelart"}
TEXT = ('#4C0A2C', '#06325A')          # the series' day pair: a marionberry clock and a lake-blue date

# The series' ramps: those this picture uses, shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # day to evening sky: clear blue (0-1), soft blue (2-3), pale blue (4-5), cream (6), clear gold (7-8), pale gold (9-10)
    'or_sky': pk.make_ramp(['#4C90CA', '#84BAE2', '#BCDAEA', '#F0E2CC', '#FFD48A', '#FFF0BC']),
    # river and lake: deep blue (0-2), lake blue (3-4), clear blue (5-6), silver (7), gold shine (8-10)
    'or_river': pk.make_ramp(['#0E2858', '#18528E', '#3484BE', '#7CB6DA', '#E6D8C0', '#FFE294']),
    # basalt and dark wet rock: blue-violet shade (0-2), slate (3-4), warm grey (5-6), lit brown (7-8), gold (9-10)
    'or_basalt': pk.make_ramp(['#1A1C40', '#33355E', '#565470', '#8A7674', '#C69E76', '#F8D290']),
    # fir, pine and cedar: blue shade (0-2), deep evergreen (3-5), lit needles (6-7), evening gold (8-10)
    'or_fir': pk.make_ramp(['#0A1E38', '#0D3A48', '#185844', '#3E7C3E', '#92A63E', '#F4D468']),
    # meadow and new leaf: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'or_meadow': pk.make_ramp(['#123E4C', '#1C6A4C', '#48983A', '#94BE3A', '#DCDA56', '#FFF2A0']),
    # snow and glacier: blue shade (0-2), ice blue (3-5), lilac-white (6), rose cream (7-8), cream (9-10)
    'or_snow': pk.make_ramp(['#4860A8', '#7896D0', '#AAC6E8', '#DCDEEE', '#FEE4CA', '#FFF8E2']),
    # mist, spray, haze on far hills: blue (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'or_mist': pk.make_ramp(['#44699E', '#6A8EC2', '#94ACD8', '#BEC4E4', '#EADCE0', '#FFF2DA']),
    # sand and dry grass: violet shade (0-2), damp sand (3-4), dry gold (5-7), pale gold (8-10)
    'or_sand': pk.make_ramp(['#54446A', '#886C82', '#BA9880', '#DEC286', '#F4E0A0', '#FFF6D0']),
    # balsamroot and other gold flowers: brown (0-1), ochre (2-3), gold (4-6), yellow (7-8), pale (9-10)
    'or_gold': pk.make_ramp(['#58302A', '#9C5A1E', '#DC9212', '#FAC41E', '#FFE250', '#FFF6B4']),
    # a grassy moraine at first light: blue shade (0-2), cool green (3-4), sage (5-6), gold (7-8), pale gold (9-10)
    'or_wallowa_moraine': pk.make_ramp(['#20406A', '#2F6076', '#4C8474', '#8AA468', '#E2BE66', '#FFE8A4']),
    # paintbrush: plum shade (0-2), brick (3-4), warm orange (5-7), peach tips (8-10)
    'or_wallowa_brush': pk.make_ramp(['#4A2048', '#8E3440', '#D65230', '#FF7E38', '#FFB26A', '#FFE2B0']),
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
SUN = (-0.90, -0.44)                  # toward the sun: low on the left, the east in this view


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


def lay_mist(im, bank, where=None):
    """Lay mist over a picture, only where the mask `where` says."""
    amount, tone = bank
    if where is not None:
        amount = np.where(where, amount, 0)
    im[:] = im * (1 - amount[..., None]) + colours('or_mist', tone) * amount[..., None]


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


# ---- the place

def flecks(on, least):
    """The mask without its patches of fewer than `least` joined pixels."""
    out, seen = on.copy(), np.zeros((N, N), bool)
    for y, x in zip(*np.nonzero(on)):
        if seen[y, x]:
            continue
        patch, todo = [], [(y, x)]
        seen[y, x] = True
        while todo:
            b, a = todo.pop()
            patch.append((b, a))
            for q in ((b + 1, a), (b - 1, a), (b, a + 1), (b, a - 1)):
                if 0 <= q[0] < N and 0 <= q[1] < N and on[q] and not seen[q]:
                    seen[q] = True
                    todo.append(q)
        if len(patch) < least:
            for q in patch:
                out[q] = False
    return out


def massif(T, line, foot, ribs, snow, rock=2.2, lit=8.4, shade=3.0, air=0.0, lean=0.3, seed=0):
    """Snowy mountains from their skyline (column, row) down to row `foot`. ribs: ridges laid by hand from left to right, each a path of (x, row) points from
    the skyline down, wandering and starting at unlike heights; between two ribs lies a gully. The flank that faces the sun is lit and the other is in
    blue shade, with a crisp edge between them. snow: (column, row) points of the line where it gives out; it runs lower down the gullies. lit, shade:
    steps of or_snow; lean: how the beds of rock tilt; rock: step of the bare flanks; air: haze toward the foot, 0..1."""
    top = np.round(np.interp(XX, *zip(*line)) + 0.3 * (vn(XX, 0 * XX, 2.2, seed) - 0.5))
    on = (YY >= top) & (YY <= foot) & (XX >= line[0][0]) & (XX <= line[-1][0])
    left, right = np.full((N, N), -9.0), np.full((N, N), N + 9.0)
    for i, r in enumerate(ribs):
        x = np.interp(YY, [q[1] for q in r], [q[0] for q in r]) + 1.5 * (vn(YY, 0 * YY, 2.6, seed + 7 * i) - 0.5)
        here = YY >= r[0][1]
        left = np.where(here & (x <= XX), np.maximum(left, x), left)
        right = np.where(here & (x > XX), np.minimum(right, x), right)
    f = (XX - left) / np.maximum(1, right - left)
    sunny = f > 0.50 + 0.30 * (vn(XX, YY, 3.0, seed + 3) - 0.5)
    gully = 1 - np.abs(f - 0.5) * 2
    d = YY - top
    melt = np.interp(XX, *zip(*snow)) + 5.0 * (gully - 0.45) + 5.0 * (vn(XX + 0.4 * YY, YY * 0.5, 2.0, seed + 5) - 0.5)
    lies = YY < melt
    bed = (YY + lean * XX + 2.4 * vn(XX, YY, 5.0, seed + 13)) % 4.6 < 1.1                                  # tilted beds break through the lower snow
    lies = lies & ~(bed & (d > 3) & (YY > melt - 5.5) & (vn(XX, YY * 0.7, 2.6, seed + 15) > 0.42))
    crag = (d > 2) & (np.minimum(XX - left, right - XX) < 1.3) & (vn(XX, YY, 2.6, seed + 9) > 0.66)        # rock breaks through along the ribs
    snowy = lies & ~crag
    snowy = on & flecks(snowy & on, 4)
    snowy = on & ~flecks(on & ~snowy, 6)                 # no lone specks: a dark one in a snowfield is an eye
    white = np.where(sunny, lit - 0.07 * d + 0.8 * (d < 1), shade + 1.0 * gully)
    bare = np.where(sunny, rock + 2.2, rock) + 1.0 * (vn(XX + 0.5 * YY, YY * 0.6, 2.4, seed + 11) - 0.5)
    T.put(on, 'or_basalt', whole(np.clip(bare, 0.6, 8), 2))
    T.put(on & snowy, 'or_snow', whole(np.clip(white, 1, 9.6), 2))
    if air:                                              # haze thickens toward the foot: the bare flanks go over to blue mist
        low = on & ~snowy
        T.put(low, 'or_mist', whole(np.clip(air + np.where(sunny, 1.3, 0) + 1.6 * (YY - foot) / 12 + 0.8 * (vn(XX + 0.5 * YY, YY * 0.6, 2.4, seed + 11) - 0.5), 0, 6), 2))


def moraine(T, crest, shore, light, seed=0):
    """One smooth, straight grassy moraine: the slope between its crest and the water's edge, both lines of (column, row). light: (how far down from the
    crest, 0..1, step of or_wallowa_moraine). Broad shallow folds only, so that it stays a smooth wall."""
    top, foot = np.interp(XX, *zip(*crest)), np.interp(XX, *zip(*shore))
    on = (YY >= np.round(top)) & (YY < np.round(foot)) & (XX >= crest[0][0]) & (XX <= crest[-1][0])
    v = (YY - np.round(top)) / np.maximum(1, foot - top)
    fold = vn(XX + 0.9 * YY * np.sign(SUN[0]), 0 * YY, 5.0, seed) - 0.5
    s = np.interp(v + 0.16 * fold, *zip(*light)) + 0.9 * fold
    T.put(on, 'or_wallowa_moraine', whole(np.clip(s, 0.5, 9.5), 2))


def mirror(im, names, lake, far, near):
    """The lake's still surface as steps of or_river: each thing turned over about its own foot (names: the mask of the moraines with the row of their
    foot; all else about row `far`), recoloured by its brightness on the water's own ramp and fainter far off, broken by long level slips."""
    lum = im @ np.array([0.299, 0.587, 0.114])
    slopes, foot = names
    depth = np.clip((YY - far) / max(1, near - far), 0, 1)
    slip = np.round(2.4 * (vn(0 * XX, YY // 2, 1.0, 17) - 0.5) * depth).astype(int)
    xs = np.clip(XX.astype(int) + slip, 0, N - 1)
    own = np.clip(2 * np.round(foot) - 1 - YY, 0, N - 1).astype(int)
    peak = np.clip(2 * far - 1 - YY, 0, N - 1).astype(int)
    land = slopes[own, xs] & (own < YY)
    src = np.where(land, lum[own, xs], lum[peak, xs])
    s = 3.6 + 3.2 * (src - 110) / 120
    s = np.where(land, s - 0.5, s) - 0.5 * depth
    bar = vn(XX * 0.16, YY, 1.1, 23) - 0.5
    return whole(np.clip(s + 0.7 * bar, 1.4, 7.2), 2)


# a far flower by its size: rows of steps added to the drift's own
DABS = [[['a']], [['ab']], [['a.'], ['ba']], [['.a'], ['ab']]]
DAB_INK = {'a': 0.6, 'b': -1.4}


def meadow(T, line, drifts, light, seed=5):
    """The near meadow under its shore line (column, row): fresh grass combed by long level swells. light: (rows below the shore, step of or_meadow). drifts: flowers,
    each dict(ramp, step, at=(x, row), size=(half width, half height), share): a loose lens of small heads with a dark foot."""
    d = YY - np.round(curve(line, XX))
    near = np.clip(d / 20, 0, 1)
    swell = vn(XX * 0.11 + 0.1 * YY, YY * 0.34, 1.0, seed) - 0.5
    blade = vn(XX, YY * 0.45, 1.0, seed + 1) - 0.5
    s = np.interp(d, *zip(*light)) + 2.0 * swell + (0.3 + 0.9 * near) * blade
    T.put(d >= 0, 'or_meadow', whole(np.clip(s, 1, 8), 2))
    marks = []
    for i, b in enumerate(drifts):
        rnd = np.random.RandomState(seed * 100 + i)
        (cx, cy), (rx, ry) = b['at'], b['size']
        for _ in range(int(rx * ry * b['share'] * 3.2)):
            a, r = rnd.uniform(0, 2 * math.pi), math.sqrt(rnd.uniform(0, 1))
            x, y = cx + rx * r * math.cos(a), cy + ry * r * math.sin(a) + 0.08 * (cx - rx)
            if all(abs(x - q[1]) > 1.6 or abs(y - q[0]) > 1.0 for q in marks if q[2] == b['ramp']):
                marks.append((y, x, b['ramp'], b['step'], rnd.randint(4)))
    for y, x, ramp, step, kind in sorted(marks):
        xi, yi = int(round(x)), int(round(y))
        if not (0 <= xi < N and 0 <= yi < N) or d[yi, xi] < 1:
            continue
        rows = DABS[0 if y < b_far(line) else kind]
        for j, (row,) in enumerate(rows):
            for k, ch in enumerate(row):
                if ch != '.' and yi - len(rows) + 1 + j >= 0:
                    T.dot(xi + k, yi - len(rows) + 1 + j, ramp, step + DAB_INK[ch])
        if yi + 1 < N:
            T.dot(xi, yi + 1, 'or_meadow', max(1.0, float(np.interp(yi + 1 - np.interp(xi, *zip(*line)), *zip(*light))) - 1.6))


def b_far(line):
    """Flowers above this row are single pixels."""
    return max(r for _, r in line) + 5


# near flowers by hand: digits are steps of the flower's ramp (n for 9), g a stem. Paintbrush is an upright ragged tuft of bracts, pale at its tips
PLANTS = {
    'brush': ['.8..', '778.', '6776', '.667', '565.', '.4..', '.g..'],
    'brush2': ['.8.', '77.', '678', '566', '.5.', '.g.'],
    'brush3': ['.8', '77', '66', '5.', 'g.'],
    'yarrow': ['.nn.', '8n87', '.76.', '.g..', '.g..'],
    'yarrow2': ['n8.', '787', '.g.'],
    'cup': ['8n', '77', 'g.', 'g.'],
    'cup2': ['.n8', '877', '.6g', '..g'],
}
PLANT_RAMP = {'b': 'or_wallowa_brush', 'y': 'or_snow', 'c': 'or_gold'}


def plant(T, kind, x, foot, flip=False):
    px = {}
    for j, row in enumerate(PLANTS[kind]):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch != '.':
                px[x + i, foot - len(PLANTS[kind]) + 1 + j] = ch
    for a, b in px:                                      # a dark gap round its lower half lifts it off the grass
        for q in ((a + 1, b), (a - 1, b), (a, b + 1)):
            if q not in px:
                T.dot(*q, 'or_meadow', 1.4)
    for (a, b), ch in px.items():
        if ch == 'g':
            T.dot(a, b, 'or_meadow', 5.0)
        else:
            T.dot(a, b, PLANT_RAMP[kind[0]], 9.4 if ch == 'n' else int(ch))


# ---- the horses, by hand, facing right, hooves on the last row

# B coat, L back in the light, l dapple, H head, h muzzle, e ear, C cheek, d eye, m mane, D belly in shade, K near leg, F far leg. Tails are apart.
MARE = {
    'stand': ['..............e.',
              '...........mmHH.',
              '..........mBHHHH',
              '..........mBBHhh',
              '.........mBBB...',
              '.LLLLLLLmBBBB...',
              'LBBBBBBBBBBBB...',
              'BBBBBBBBBBBBB...',
              'BBBBBBBBBBBB....',
              'BBBDDDDDBBB.....',
              'BBF....FBB......',
              '.KF....FKK......',
              '.K.F...F.K......',
              '.K.F...F.K......',
              '.K.F...F.K......'],
    'half': ['..............e..',
             '............mmHH.',
             '.LLLLLLL..mmBHHHH',
             'LBBBBBBBmmBBBB.Hh',
             'BBBBBBBBBBBBB..hh',
             'BBBBBBBBBBBB.....',
             'BBBDDDDDBBB......',
             'BBF....FBB.......',
             '.KF....FKK.......',
             '.K.F...F.K.......',
             '.K.F...F.K.......',
             '.K.F...F.K.......'],
    'graze': ['.LLLLLLL.........',
              'LBBBBBBBLm.......',
              'BBBBBBBBBBmm.....',
              'BBBBBBBBBBBmm.e..',
              'BBBDDDDBBBBBBmme.',
              'BBF....FBB.BBBHH.',
              '.KF....FKK..BHdHH',
              '.K.F...F.K...CHHH',
              '.K.F...F..K..CHH.',
              '.K.F...F..K..CH..',
              '.K.F...F..K..hh..'],
    'step': ['.LLLLLLL.........',
             'LBBBBBBBLm.......',
             'BBBBBBBBBBmm.....',
             'BBBBBBBBBBBmm.e..',
             'BBBDDDDBBBBBBmme.',
             'BBF....FBB.BBBHH.',
             'KF....F..KK.BHdHH',
             'K.F...F...K..CHHH',
             'K..F..F...K..CHH.',
             'K..F.F....K..CH..',
             'K..F.F....K..hh..'],
}
DAPPLES = [(2, 1), (3, 1), (4, 3), (6, 2), (7, 2), (9, 3), (1, 3)]
FOAL = {
    'stand': ['.......e..',
              '......mHH.',
              '.....mBHHh',
              '.....mBB.h',
              '.LLLLBBB..',
              'BBBBBBB...',
              'BBDDBBB...',
              '.KF..FK...',
              '.KF..FK...',
              '.KF..F.K..',
              '.KF..F.K..'],
    'nuzzle': ['..........',
               '........e.',
               '......mHH.',
               '.....mBBHH',
               '.LLLLBBB.h',
               'BBBBBBB...',
               'BBDDBBB...',
               '.KF..FK...',
               '.KF..FK...',
               '.KF..F.K..',
               '.KF..F.K..'],
}
# tails, hung from the rump: (columns behind it, rows below the top of the back)
TAILS = {'hang': [(1, 1), (1, 2), (2, 2), (1, 3), (2, 3), (1, 4), (2, 4), (1, 5), (2, 5), (1, 6), (1, 7)],
         'flick': [(1, 1), (2, 1), (2, 2), (3, 2), (3, 3), (4, 3), (4, 4), (5, 4), (5, 5)],
         'tuft': [(1, 1), (1, 2), (1, 3)], 'whisk': [(1, 0), (2, 0), (2, 1)]}
COAT = {
    'bay': dict(B='#6A3024', L='#D08048', H='#6A3024', h='#2C1A22', m='#24162A', e='#3A1E22', D='#43202A', C='#532630', d='#1E121C', K='#2C1A26', F='#44283A'),
    'buckskin': dict(B='#DCA85C', L='#FFE6A4', H='#E4B468', h='#6A4438', m='#5A3430', e='#8A5A3C', D='#A87444', K='#7A4C3A', F='#5E3C3C'),
    'grey': dict(B='#A2AECA', L='#F4F0EA', l='#CCD4E4', H='#BCC6DC', h='#868EB0', m='#424A74', e='#565E86', D='#6E7AA2', C='#8F9BBE', d='#333A5C', K='#4A5278', F='#383E64'),
}


def horse(rows, coat, x, foot, flip=False, tail='hang', spots=()):
    """One horse as {(column, row): colour}. x: the column of its rump, which stays put whatever its head does; foot: the row of its hooves."""
    side = -1 if flip else 1
    back = foot - len(rows) + 1 + next(j for j, r in enumerate(rows) if 'LL' in r)
    out = {(x - side * a, back + b): COAT[coat]['m'] for a, b in TAILS[tail]}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                out[x + side * i, foot - len(rows) + 1 + j] = COAT[coat][ch]
    for i, j in spots:
        out[x + side * i, back + j] = COAT[coat]['l']
    return out


# what each does at each pose of the loop
BAY = ['stand'] * 9 + ['half'] * 2 + ['graze'] * 14 + ['half'] * 2 + ['stand'] * 5
GREY = [('graze', 0)] * 13 + [('step', 1)] * 2 + [('graze', 2)] * 2 + [('step', 3)] * 2 + [('graze', 4)] * 6 + [('step', 3)] * 2 + [('graze', 2)] * 2 + [('step', 1)] * 2 + [('graze', 0)]
COLT = ['stand'] * 5 + ['nuzzle'] * 6 + ['stand'] * 8 + ['nuzzle'] * 7 + ['stand'] * 6
FLICK = {'bay': (13, 14, 15, 16), 'grey': (4, 5, 6, 21, 22, 23), 'colt': (15, 16, 17, 28, 29)}


def herd(art, p):
    P = PLAN[art]
    tail = lambda who, rest, swing: swing if p in FLICK[who] else rest
    pose, on = GREY[p]
    (bx, bf), (gx, gf), (cx, cf) = P['bay'], P['grey'], P['colt']
    return [(horse(FOAL[COLT[p]], 'buckskin', cx - 2 * (COLT[p] == 'nuzzle'), cf, True, tail('colt', 'tuft', 'whisk')), cf), (horse(MARE[BAY[p]], 'bay', bx, bf, True, tail('bay', 'hang', 'flick')), bf),
            (horse(MARE[pose], 'grey', gx - on, gf, True, tail('grey', 'hang', 'flick'), DAPPLES), gf)]


RING = [(1, 0), (2, 1), (3, 1), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3)]       # half width and half height of a ring as it spreads


def rings(at, p):
    """Two small rings, one after the other, where a fish rose: {(x, row): strength}. Each is two unlike open arcs of a flat ellipse, crisp and 1 px wide,
    that fades as it spreads."""
    out = {}
    for lag in (0, 5):
        t = p - 2 - lag
        if not 0 <= t < len(RING) - (lag > 0) * 2:
            continue
        rx, ry = RING[t]
        for x in range(-rx, rx + 1):
            h = int(round(ry * math.sqrt(max(0, 1 - (x / (rx + 0.05)) ** 2))))
            for side in (-1, 1):
                if rx < 3 or -rx <= x * side < 0.62 * rx:
                    out[at[0] + x, at[1] + side * h] = 1 - t / 10
    return out


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 1.4), (8, 2.6), (16, 4.0), (24, 5.0)], clouds=[],
        massifs=[
            dict(line=[(16, 23), (21, 18), (25, 14.4), (28.6, 12), (32, 12.6), (35, 14.6), (39, 18), (44, 22)], foot=26, snow=[(18, 18.6), (43, 19)], lit=7.8, shade=3.8, air=2.4, seed=4,
                 ribs=[[(28.6, 12), (27, 17), (22, 26)], [(32.4, 13), (33, 18), (36, 26)], [(37, 16), (40, 26)]]),
            dict(line=[(-1, 8), (4, 6.8), (8, 8.6), (13, 8.8), (17, 11.6), (21, 15.6), (25, 20), (29, 25)], foot=26, snow=[(0, 15), (14, 16), (28, 18)], rock=2.2, lean=-0.35, seed=14,
                 ribs=[[(4, 6), (3.4, 12), (1, 26)], [(13, 8.6), (11, 14), (9, 26)], [(17, 11.6), (17.6, 17), (17, 26)]]),
            dict(line=[(33, 25), (37, 20), (41, 15.6), (44, 13.6), (47, 9.4), (50, 6.4), (54, 5.6), (58, 7.6), (61, 7.2), (65, 9)], foot=26, snow=[(33, 18), (48, 16), (64, 15)], rock=2.0, lean=0.4, seed=24,
                 ribs=[[(44, 13), (41, 18), (36, 26)], [(50, 6), (47.4, 11), (46, 17), (42, 26)], [(54, 5.6), (54, 12), (51, 26)], [(61, 7), (61.6, 12), (60, 19), (60, 26)]]),
        ],
        firs=[dict(line=[(12, 25.4), (32, 26.4), (52, 25.4)], tall=3.6, step=1.4, seed=6, gap=1.3)],
        left=dict(crest=[(-1, 15.6), (26, 27)], shore=[(-1, 37), (26, 27.6)], light=[(0, 5.6), (0.10, 3.8), (0.5, 2.6), (1, 1.6)], seed=3),
        right=dict(crest=[(37, 27), (65, 14.4)], shore=[(37, 27.6), (65, 36)], light=[(0, 9.0), (0.10, 8.2), (0.36, 7.0), (0.5, 4.4), (1, 2.6)], seed=8),
        far=27, shore=[(0, 43), (12, 41.8), (26, 41.4), (40, 42.2), (52, 43.6), (64, 43.4)],
        light=[(0, 5.4), (3, 4.6), (9, 3.4), (21, 2.0)],
        drifts=[dict(ramp='or_gold', step=8.8, at=(11, 45), size=(11, 1.4), share=0.5), dict(ramp='or_wallowa_brush', step=6.2, at=(25, 47.2), size=(4.4, 1.5), share=0.9), dict(ramp='or_wallowa_brush', step=6.4, at=(60, 42.6), size=(5, 1.0), share=1.0),
                dict(ramp='or_snow', step=9, at=(23, 44.4), size=(6, 1.0), share=0.6), dict(ramp='or_wallowa_brush', step=6.6, at=(52, 59), size=(5, 1.2), share=0.6),
                dict(ramp='or_gold', step=8.8, at=(34, 57.4), size=(7, 1.2), share=0.8), dict(ramp='or_snow', step=9, at=(32, 61), size=(6, 1.4), share=0.6)],
        plants=[('brush2', 1, 64, False), ('yarrow2', 12, 64, False), ('brush', 25, 64, False), ('cup', 31, 62, False), ('cup2', 34, 64, False), ('yarrow', 39, 64, False), ('brush2', 46, 62, True), ('brush', 50, 65, True), ('yarrow2', 59, 63, False)],
        mist=dict(puffs=[(20, 28.4, 13, 2.2), (34, 28.4, 14, 2.4), (46, 29, 12, 2.2), (28, 31.6, 15, 1.8), (42, 33, 11, 1.2)], strength=0.95, drift=1, seed=5),
        bay=(43, 54), colt=(60, 55), grey=(22, 61), rise=(14, 37)),
    False: dict(
        sky=[(0, 1.2), (12, 2.2), (24, 3.6), (32, 5.0)], clouds=[],
        massifs=[
            dict(line=[(16, 34), (21, 30), (25, 27.4), (28.6, 25.6), (32, 26), (35, 27.4), (39, 30), (44, 33)], foot=36, snow=[(18, 30.4), (43, 31)], lit=7.8, shade=3.8, air=2.4, seed=4,
                 ribs=[[(28.6, 25), (26, 30), (22, 36)], [(32.4, 26), (33.6, 30), (36, 36)], [(37, 28), (40, 36)]]),
            dict(line=[(-1, 18.4), (3, 17.6), (7, 20.6), (10, 24.4), (14, 25.8), (18, 28), (22, 30.6), (28, 35)], foot=36, snow=[(0, 27), (14, 30), (28, 31)], rock=2.2, lean=-0.35, seed=14,
                 ribs=[[(3, 17), (3.6, 22), (1, 36)], [(10, 24), (8, 29), (6, 36)], [(16, 27), (17, 31), (17, 36)]]),
            dict(line=[(34, 35), (38, 31.4), (42, 28.4), (46, 26.4), (50, 25.4), (54, 22.4), (57, 17), (60, 14.6), (65, 16)], foot=36, snow=[(33, 29), (48, 29.4), (56, 29), (64, 26)], rock=2.0, lean=0.4, seed=21,
                 ribs=[[(46, 26), (44, 30), (42, 36)], [(54, 22), (52.6, 28), (50.4, 36)], [(60, 14), (58.8, 20), (57, 27), (56.4, 36)]]),
        ],
        firs=[dict(line=[(12, 35.4), (32, 36.4), (52, 35.4)], tall=3.4, step=1.4, seed=6, gap=1.3)],
        left=dict(crest=[(-1, 27), (26, 37)], shore=[(-1, 44), (26, 37.6)], light=[(0, 5.6), (0.10, 3.8), (0.5, 2.6), (1, 1.6)], seed=3),
        right=dict(crest=[(37, 37), (65, 25)], shore=[(37, 37.6), (65, 43)], light=[(0, 9.0), (0.10, 8.2), (0.36, 7.0), (0.5, 4.4), (1, 2.6)], seed=8),
        far=37, shore=[(0, 48.4), (12, 47.4), (26, 47), (40, 47.8), (52, 48.8), (64, 48.4)],
        light=[(0, 5.4), (3, 4.6), (8, 3.4), (16, 2.0)],
        drifts=[dict(ramp='or_gold', step=8.8, at=(11, 49.6), size=(11, 1.2), share=0.6), dict(ramp='or_wallowa_brush', step=6.2, at=(26, 53.2), size=(3.4, 1.3), share=1.0), dict(ramp='or_wallowa_brush', step=6.4, at=(60, 46.8), size=(5, 0.9), share=1.0),
                dict(ramp='or_snow', step=9, at=(27, 47.6), size=(4, 0.8), share=0.7), dict(ramp='or_wallowa_brush', step=6.6, at=(48, 61), size=(5, 1.0), share=0.6),
                dict(ramp='or_gold', step=8.8, at=(35, 60), size=(7, 1.0), share=0.7)],
        plants=[('brush3', 1, 64, False), ('brush2', 25, 64, False), ('cup', 32, 63, False), ('cup2', 36, 64, False), ('yarrow', 43, 65, False), ('brush2', 51, 64, True), ('yarrow2', 59, 64, False)],
        mist=dict(puffs=[(20, 38.2, 13, 1.9), (34, 38.2, 14, 2.1), (46, 38.8, 12, 1.9), (28, 41, 15, 1.4)], strength=0.95, drift=1, seed=5),
        bay=(43, 58), colt=(60, 59), grey=(22, 62), rise=(12, 44)),
}
_STILL = {}


def still(art):
    """Everything that never moves: the picture as an image, the mask of the lake, and the meadow over it."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    A, G = Tones(), Tones()
    sky(A, P['sky'], None, P['clouds'])
    for m in P['massifs']:
        massif(A, **m)
    for f in P['firs']:
        far_firs(A, **f)
        A.put((YY <= f['line'][0][1]) & (YY > np.interp(XX, *zip(*f['line'])) - 0.5 * f['tall']) & (XX >= f['line'][0][0]) & (XX <= f['line'][-1][0]), 'or_fir', f['step'])
    for s in ('left', 'right'):
        moraine(A, **P[s])
    im = np.zeros((N, N, 3))
    A.lay(im)
    foot = np.where(XX < 32, np.interp(XX, *zip(*P['left']['shore'])), np.interp(XX, *zip(*P['right']['shore'])))
    slopes = A.name == A.names.index('or_wallowa_moraine')
    lake = (YY >= P['far']) & ~slopes
    W = Tones()
    W.put(lake, 'or_river', mirror(im, (slopes, foot), lake, P['far'], min(r for _, r in P['shore'])))
    W.lay(im)
    meadow(G, P['shore'], P['drifts'], P['light'])
    _STILL[art] = im, lake & (G.step < 0), G
    for q in P['plants']:
        plant(G, *q)
    uncross(G, 9)
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    base, lake, G = still(art)
    im = base.copy()
    for (x, r), a in rings(P['rise'], p).items():
        if 0 <= x < N and 0 <= r < N and lake[r, x]:
            im[r, x] = im[r, x] * (1 - a) + colours('or_river', np.array(6.2)) * a
    u = 2 * math.pi * p / BEATS
    amount, tone = mist(P['mist'], p)
    wisp = 0.62 + 0.9 * (vn((XX - round(1.6 * math.sin(u))) * 0.22, YY, 1.0, 31) - 0.3)                # long level strands with water between
    amount = np.clip(amount * wisp, 0, 1) * (0.84 + 0.16 * math.cos(u))
    on = flecks((amount > 0.2) & (YY >= P['far'] - 1), 5)             # thin mist is blue and thick mist is cream: one ramp, so it never greys
    im[on] = colours('or_mist', whole(np.clip(1.6 + (tone - 0.8) * amount, 0, 9), 2))[on]
    G.lay(im)
    for px, foot in herd(art, p):
        cols = [x for (x, r) in px if r == foot]
        for x in range(min(cols) - 1, max(cols) + 5):       # its shade on the grass, thrown away from the sun
            for r in (foot, foot + 1):
                if 0 <= x < N and r < N and (x + r) % 3 and (r == foot) | (x > min(cols) + 2):
                    im[r, x] = colours('or_meadow', np.array(1.0))
        for (x, r), c in px.items():
            if 0 <= x < N and 0 <= r < N:
                im[r, x] = rgb(c)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'wallowa')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('or_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {c for coat in COAT.values() for c in coat.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
