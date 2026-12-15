"""painted-hills: the Painted Hills after rain, in the Oregon series.

The picture. A clear gold evening in May, just after rain. One big, soft, rounded hill of clay fills the panel, its flanks folded by gullies, with two lower hills in front
of it and one behind. Their beds run level through the ground, so they bend over every fold: deep red, gold, a little pale straw, and a few torn
black smudges low down. The clay is wet and its colours deep; one gully still shines. Small yellow flowers run up the gullies in thin broken lines. Grey-green
sagebrush and new grass grow along the foot. A dark rain cloud moves off in the upper left corner with a lilac veil of rain under it, and the sun is low on the
right.

Something alive. Two pronghorns graze in the grass. They stay off the clay, where a footprint lasts for years.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: full light, both pronghorns with their heads up. One cloud's soft
shadow slides over the hills from right to left, after the rain, and the bands sink to wine and violet. As it comes, each pronghorn lowers its head to graze, and
lifts it again when the light is back. The loop ends in full light.

The face. Plain evening sky lies behind the clock and the date, with the cloud in the corner beside them and the hills below. Nothing at x 10-54
above row 28 changes.

How the hills are made. A small height model (height, look) is seen from a little above. The clay at a place depends only on its height (bed), each pixel takes the one clay
that covers most of it, and each clay has a ramp of its own, so shade and bed colour never get mixed up. The sky, mist, clay, meadow and
gold ramps and the general helpers are those of gorge_wildflowers.py.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'painted-hills'
FRAMES, SPEED = 48, 200
META = {"title": "Painted Hills", "category": "nature",
        "description": "Red, gold and black bands glow on Oregon's Painted Hills after rain. Yellow flowers line the gullies, a cloud's shadow slides "
                       "across, and two pronghorns graze below. #paintedhills #oregon #pixelart"}
# the series' day pair, dark on pale; every pixel within 2 px of it has at least this relative luminance
TEXT = ('#4C0A2C', '#06325A')
TEXT_MIN_LUMA = 0.35

pk.register_ramps({
    # day to evening sky: clear blue (0-1), soft blue (2-3), pale blue (4-5), cream (6), clear gold (7-8), pale gold (9-10)
    'or_sky': pk.make_ramp(['#4C90CA', '#84BAE2', '#BCDAEA', '#F0E2CC', '#FFD48A', '#FFF0BC']),
    # mist, spray, haze on far hills: blue (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'or_mist': pk.make_ramp(['#44699E', '#6A8EC2', '#94ACD8', '#BEC4E4', '#EADCE0', '#FFF2DA']),
    # red and gold clay hills: wine (0-2), brick (3-4), red-orange (5-6), gold (7-8), straw (9-10)
    'or_clay': pk.make_ramp(['#3A1444', '#782444', '#B6403C', '#DC7A40', '#F2B65A', '#FFE8A4']),
    # meadow and new leaf: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'or_meadow': pk.make_ramp(['#123E4C', '#1C6A4C', '#48983A', '#94BE3A', '#DCDA56', '#FFF2A0']),
    # balsamroot and other gold flowers: brown (0-1), ochre (2-3), gold (4-6), yellow (7-8), pale (9-10)
    'or_gold': pk.make_ramp(['#58302A', '#9C5A1E', '#DC9212', '#FAC41E', '#FFE250', '#FFF6B4']),
    # the hills' gold clay: wine shade (0-2), brown-rose (3-4), ochre (5-6), gold (7-8), pale gold (9-10)
    'or_painted_gold': pk.make_ramp(['#46204C', '#85404C', '#C0743C', '#E8A63C', '#FACC62', '#FFEAA8']),
    # their pale straw clay: violet shade (0-2), rose-tan (3-4), straw (5-8), cream (9-10)
    'or_painted_straw': pk.make_ramp(['#583660', '#946478', '#CA9C7C', '#EACA8C', '#FAE6B2', '#FFF6D8']),
    # their black clay: ink (0-2), plum-black (3-5), lit brown (6-10)
    'or_painted_black': pk.make_ramp(['#1A1238', '#2E1C40', '#482C46', '#68424C', '#8E6256', '#B88C6C']),
    # sagebrush: blue shade (0-2), grey-green (3-6), silver-green (7-8), lit tips (9-10)
    'or_painted_sage': pk.make_ramp(['#1E3A52', '#3A625E', '#648A6A', '#98B482', '#CCD49C', '#F4ECBC']),
    # the rain cloud and its veil: slate blue (0-2), lilac-blue (3-5), lilac (6-7), cream edge (8-10)
    'or_painted_rain': pk.make_ramp(['#465088', '#646CA4', '#8C92C2', '#B4B6DA', '#DCD2E0', '#FFE8C8']),
})
FINE = ('or_sky', 'or_painted_rain')  # ramps laid in quarter steps; the others in half steps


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


def figure(im, rows, x, foot, ink, flip=False):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])

# ---- the hills: a small height model in pixels, seen from TILT above the level

TILT = np.radians(26)
LIGHT = np.array([0.80, -0.36, 0.48])  # toward the sun: right, toward us, up
LIGHT = LIGHT / np.hypot.reduce(LIGHT)
SUB = 4                               # samples a pixel, each way
RED, GOLD, STRAW, BLACK = range(4)
CLAY = ('or_clay', 'or_painted_gold', 'or_painted_straw', 'or_painted_black')


def way_down(ang, start, bend, r):
    """The angle of a gully a part r of the way from the crest to the foot: it bends, and it wanders a little."""
    return ang + bend * (r - start) + 5.0 * np.sin(9.0 * r + 0.06 * ang) * np.clip((r - start) / 0.2, 0, 1)


def height(h, x, y):
    """One hill's height, and how deep in a gully, at ground places (x across, y away from us). h: x, y its middle; tall; wide, deep its half
    axes; tip: how round its crest is; gullies: (angle in degrees, 0 right and 90 toward us, where it starts 0..1, its bend, depth, width)."""
    u, v = (x - h['x']) / h['wide'], (y - h['y']) / h['deep']
    u = u * (1 - h.get('skew', 0) * np.tanh(2.5 * u))       # one flank steeper than the other
    r = np.hypot(u, v)
    a = np.degrees(np.arctan2(-v, u))
    tip = h.get('tip', 0.16)
    cone = 1 - (np.sqrt(r * r + tip * tip) - tip) / (np.sqrt(1 + tip * tip) - tip)
    bell = 0.5 + 0.5 * np.cos(np.pi * np.clip(r, 0, 1))
    z = h['tall'] * np.where(r < 1, 0.5 * cone + 0.5 * bell, -0.2)
    cut = np.zeros_like(z)
    for ang, start, bend, depth, width in h['gullies']:
        off = (a - way_down(ang, start, bend, r) + 180) % 360 - 180
        d = np.abs(np.radians(off)) * r * h['wide'] / width
        c = np.exp(-d ** 1.35) * ease((r - start) / 0.3) * np.clip((1.02 - r) / 0.25, 0, 1)
        cut = np.maximum(cut, c * depth)
    return z - cut, cut


def look(hills, base):
    """What each sample of the panel sees: its hill (-1 none), its place on the ground, its height, gully depth and slope."""
    q = (np.arange(N * SUB) + 0.5) / SUB - 0.5
    sx, sy = np.meshgrid(q, q)
    which = np.full(sx.shape, -1)
    gx, gy, gz, gc, lit = (np.zeros(sx.shape) for _ in range(5))
    best = np.full(sx.shape, 1e9)
    for i, h in enumerate(hills):
        found = np.zeros(sx.shape, bool)
        for y in np.arange(h['y'] - h['deep'], h['y'] + h['deep'] * 0.8, 0.25):
            z = (base - sy - y * np.sin(TILT)) / np.cos(TILT)
            g, c = height(h, sx, y)
            hit = ~found & (g >= z) & (g > 0) & (z > -1)
            found |= hit
            near = hit & (y < best)
            best[near] = y
            which[near], gx[near], gy[near], gz[near], gc[near] = i, sx[near], y, g[near], c[near]
    for i, h in enumerate(hills):
        on = which == i
        x, y, e = gx[on], gy[on], 0.7
        dx = (height(h, x + e, y)[0] - height(h, x - e, y)[0]) / (2 * e)
        dy = (height(h, x, y + e)[0] - height(h, x, y - e)[0]) / (2 * e)
        n = np.sqrt(1 + dx * dx + dy * dy)
        lit[on] = (-dx * LIGHT[0] - dy * LIGHT[1] + LIGHT[2]) / n
    return which, gx, gy, gz, gc, lit


def bed(h, x, y, z):
    """The clay at a place: the index into CLAY. The beds lie level through the ground, so they bend over every fold; each has its own
    width, wanders a little, and thins out where the noise says."""
    level = z + 1.5 * (vn(x + 60, y + 60, 13, 5) - 0.5) + 0.9 * (vn(x + 60, y + 60, 3.6, 6) - 0.5)
    out = np.full(x.shape, h['ground'])
    for i, (clay, mid, half, share) in enumerate(h['beds']):
        if isinstance(share, tuple):                        # a smudge between two columns, torn at its ends and along its edges
            middle, reach = (share[0] + share[1]) / 2, (share[1] - share[0]) / 2
            torn = 0.45 + 1.1 * vn(x + 80, y + 80, 2.6, 20 + i)
            out = np.where(np.abs(level - mid) < half * torn * np.sqrt(np.clip(1 - ((x - middle) / reach) ** 2, 0, 1)), clay, out)
            continue
        there = vn(x * 0.9 + 80, y * 0.5 + 80, 7.0, 20 + i)
        w = half * np.clip((there - (1 - share)) / 0.22 + 0.5, 0, 1) if share < 1 else half * (0.8 + 0.4 * there)
        out = np.where(np.abs(level - mid) < w, clay, out)
    return out


# how the light climbs each clay's ramp: (steps a step of light, steps added)
TONE = {'or_clay': (0.66, 0.5), 'or_painted_gold': (0.94, 0.1), 'or_painted_straw': (0.92, 0.0), 'or_painted_black': (0.7, 1.2)}


def lay_hills(T, hills, base):
    """Paint the hills: one clay to a pixel, the one that covers most of it, and one tone by the light. Returns the ground place and height."""
    which, gx, gy, gz, gc, lit = look(hills, base)

    def pool(v):
        return v.reshape(N, SUB, N, SUB).swapaxes(1, 2).reshape(N, N, -1)
    seen = pool(which >= 0)
    count = np.maximum(1, seen.sum(2))

    def mean(v):
        return (pool(v) * seen).sum(2) / count
    clay = np.zeros(which.shape, int)
    for i, h in enumerate(hills):
        on = which == i
        clay[on] = bed(h, gx[on], gy[on], gz[on])
    votes = np.stack([(pool(clay == i) & seen).sum(2) for i in range(len(CLAY))])
    top = votes.argmax(0)
    ground, light, deep = mean(which.astype(float)), mean(lit), mean(gc)
    on = seen.sum(2) >= SUB * SUB / 2
    grain = 0.9 * (vn(XX, YY * 1.3, 2.3, 51) - 0.5)
    air = np.array([h.get('air', 0.0) for h in hills])[np.clip(np.round(ground).astype(int), 0, len(hills) - 1)]
    s = 1.6 + 6.6 * np.clip(light, 0, 1) ** 0.85 - 0.16 * deep + air + grain
    for i, name in enumerate(CLAY):
        gain, shift = TONE[name]
        T.put(on & (top == i), name, whole(np.clip(s * gain + shift, 0.4, 9.6), 2))
    share = votes[0] / np.maximum(1, votes[0] + votes[1] + votes[2])       # red clay washed over gold: an orange edge between the two
    T.put(on & (top != 3) & (share > 0.3) & (share < 0.7), 'or_clay', whole(np.clip(s * 0.78 + 0.9, 0.4, 9), 2))
    for x in range(1, N - 1):                               # one pixel of clay alone in its row would make a tick: it joins its neighbours
        lone = on[:, x] & (T.name[:, x - 1] == T.name[:, x + 1]) & (T.name[:, x] != T.name[:, x - 1])
        T.step[lone, x], T.name[lone, x] = T.step[lone, x - 1], T.name[lone, x - 1]
    return on, mean(gx), mean(gy), mean(gz), np.where(on, np.round(ground), -1).astype(int)


def flowers(T, hills, base, which, rows, seed=3):
    """Small yellow flowers in thin broken lines up the gullies, and a short trace of wet shine above some of them. rows: (hill, gully, the part
    of the way from the crest to the foot that flowers, the part that shines or None)."""
    rnd = np.random.RandomState(seed)
    marks, wet = {}, []
    for i, g, (r0, r1), shine in rows:
        h = hills[i]
        ang, start, bend = h['gullies'][g][:3]
        for r in np.arange(start, 1.0, 0.012):
            a = np.radians(way_down(ang, start, bend, r))
            x, y = h['x'] + r * h['wide'] * np.cos(a) * (1 + h.get('skew', 0) * np.tanh(2.5 * r * np.cos(a))), h['y'] - r * h['deep'] * np.sin(a)
            z = float(height(h, np.array(x), np.array(y))[0])
            q = int(round(x)), int(round(base - z * np.cos(TILT) - y * np.sin(TILT)))
            if not (0 <= q[0] < N and 0 <= q[1] < N) or which[q[1], q[0]] != i:
                continue
            if r0 <= r <= r1 and q not in marks:
                marks[q] = r
            if shine and shine[0] <= r <= shine[1] and q not in wet:
                wet.append(q)
    for x, y in marks:                                      # a thread of leaves, then blooms in unlike clusters on either side of it
        T.dot(x, y, 'or_painted_sage', 2.5 + rnd.randint(2))
    for (x, y), r in marks.items():                         # few at the top, thick where the gully opens
        if rnd.rand() < 0.45 + 0.5 * r ** 2:
            T.dot(x + rnd.choice([-1, 0, 0]), y, 'or_gold', rnd.choice([6.0, 7.5, 8.5]))
        if r > 0.7 and rnd.rand() < 0.5:
            T.dot(x + 1, y, 'or_gold', rnd.choice([6.5, 8.0]))
    for x, y in wet:
        T.dot(x, y, 'or_painted_rain', 6.0)


def foot(T, line, dark):
    """The grass at the hills' foot: sunlit new grass at its far edge that deepens toward us, in long level drifts."""
    d = YY - np.round(curve(line, XX) + 0.8 * (vn(XX, 0 * XX, 2.2, 41) - 0.5))
    s = 5.6 - 3.2 * np.clip(d / dark, 0, 1) + 2.4 * (vn(XX * 0.28, YY, 1.5, 42) - 0.5)
    T.put(d >= 0, 'or_meadow', whole(np.clip(s, 1.6, 7.6), 2))
    tuft = (d >= 0) & (vn(XX * 0.45, YY, 1.5, 43) > 0.56)
    T.put(tuft, 'or_painted_sage', whole(np.clip(s + 0.6, 2, 8), 2))


def sage(T, bushes):
    """Round sagebrush, far ones first: (column, foot row, half width, rows, step), each a few overlapping tufts lit on the sun's side."""
    for i, (x, y, rx, tall, step) in enumerate(bushes):
        rnd = np.random.RandomState(60 + i)
        for n in range(3 + int(rx * 1.4)):
            t = rnd.uniform(-1, 1)
            cx, cy, r = x + t * rx * 0.75, y - tall * (0.35 + 0.4 * (1 - t * t) * rnd.uniform(0.4, 1)), max(1.0, tall * rnd.uniform(0.28, 0.42))
            ux, uy = (XX - cx) / (r * 1.25), (YY - cy) / r
            on = (np.hypot(ux, uy) < 1) & (YY <= y)
            s = step + 2.2 * (0.8 * ux - 0.6 * uy) + 0.7 * (rnd.rand() - 0.5) - 1.6 * (YY >= y)
            T.put(on, 'or_painted_sage', whole(np.clip(s, 0.6, 9)))


def rain_cloud(T, puffs):
    """A dark rain cloud moving off: rounded billows, far ones first (column, row, half width, half height, step), each with a pale rim toward
    the sun, cut level below."""
    body, s = np.zeros((N, N), bool), np.zeros((N, N))
    for i, (x, y, rx, ry, step) in enumerate(puffs):
        ux, uy = (XX - x) / rx, (YY - y) / ry
        on = (np.hypot(ux, uy) + 0.2 * (vn(XX + 9, YY + 9, 2.6, 80 + i) - 0.5) < 1) & (uy < 0.6)
        s = np.where(on, step + 1.5 * (0.75 * ux - 0.66 * uy), s)
        body |= on
    out = np.zeros((N + 2, N + 2), bool)
    out[1:-1, 1:-1] = body
    rim = body & ~out[:-2, 2:] & (XX > 1) & (YY > 0)        # only its outer edge looks at the sun
    T.put(body, 'or_painted_rain', whole(np.clip(s, 0.2, 7), 2))
    T.put(rim & (vn(XX, YY, 1.6, 88) > 0.35), 'or_painted_rain', 7.5)


def veil(im, V):
    """The rain under the cloud: a lilac veil in slanting strands that thins as it falls. It stands still."""
    x0, x1, top, low, strong = V
    fall = np.clip((YY - top) / (low - top), 0, 1)
    u = XX + 0.35 * (YY - top)
    edge = ease((u - x0) / 4) * ease((x1 - u) / 7)
    strand = 0.8 + 0.4 * (vn(u, YY * 0.1, 1.6, 90) - 0.5)
    a = whole(np.where(YY >= top, strong * edge * strand * (1 - 0.65 * fall), 0), 12)[..., None]
    im[:] = im * (1 - a) + colours('or_painted_rain', np.full((N, N), 4.0)) * a


# ---- what is alive

# a pronghorn, by hand, facing right: t tan coat, o its lit back, w white rump, belly and throat, k horn and muzzle, e eye, d far legs, b near legs
PRONGHORN = {
    'up': ['......k...',
           '......ok..',
           '.....oooo.',
           '.....tttmm',
           'woooowt...',
           'wttttwt...',
           '.twwwtt...',
           '.bd..bd...',
           '.bd..bd...'],
    'mid': ['woooook...',
            'wttttoooo.',
            '.twwwttmm.',
            '.bd..bd...',
            '.bd..bd...'],
    'low': ['woooo.....',
            'wttttot...',
            '.twwwttkk.',
            '.bd..bdoo.',
            '.bd..bdtm.'],
}
PRONGHORN_INK = dict(t='#B4602E', o='#EEA458', w='#FFF4E0', k='#241634', m='#3A1E34', d='#4E2C40', b='#8E4E38')


# ---- the cloud's shadow

def shadow(p, gx, gy, gz):
    """How many steps darker each place is at pose p. One soft cloud passes once a loop from right to left, after the rain; the sun is low, so its
    shadow reaches the high ground later."""
    c = 108 - 5.0 * (p - 2)
    u = gx - 0.5 * gz + 0.35 * gy + 7.0 * (vn(gx * 0 + 50, gy + gz + 50, 9.0, 33) - 0.5) - c
    return whole(2.3 * ease((24 - np.abs(u)) / 15), 2)


BEDS = [(RED, 29.2, 0.6, 0.5), (RED, 26.0, 1.0, 0.8), (RED, 21.4, 2.5, 1), (STRAW, 17.6, 0.8, 0.6), (RED, 14.9, 0.6, 0.6), (STRAW, 11.9, 0.8, 0.55), (RED, 9.9, 1.7, 1),
        (BLACK, 12.2, 0.9, (-4, 10)), (BLACK, 8.4, 0.8, (9, 18)), (BLACK, 8.6, 0.75, (36, 47)), (RED, 2.6, 1.7, 1)]


def scene(k, dx=0.0, right=20):
    """The hills at k times their size on the art version."""
    def hill(x, y, tall, wide, deep, ground, beds, gullies, tip=0.16, skew=0.0):
        return dict(x=x * k + dx, y=y * k, tall=tall * k, wide=wide * k, deep=deep * k, ground=ground, tip=tip, skew=skew,
                    beds=[(c, m * k, w * k, tuple(q * k + dx for q in s) if isinstance(s, tuple) else s) for c, m, w, s in beds], gullies=[(a, r, b, d * k, w * k ** 0.5) for a, r, b, d, w in gullies])
    return [hill(24, 0, 32.6, 47, 31, GOLD, BEDS, [(150, .3, 30, 5, 2.6), (130, .10, 16, 6, 2.8), (104, .34, -4, 5, 2.4), (74, .14, -8, 6.5, 2.8),
                                                 (58, .42, -20, 4, 2.2), (40, .16, -26, 6, 2.8), (16, .34, -20, 5, 2.4)], tip=0.16, skew=0.16),
            hill(62, 14, right, 33, 24, GOLD, BEDS, [(150, .2, 14, 4, 2.4), (115, .2, 0, 5, 2.6), (80, .3, -10, 4, 2.4)]),
            hill(57, -17, 14, 25, 17, RED, [(GOLD, 9.2, 0.8, 0.8), (STRAW, 4.8, 0.6, 0.6), (BLACK, 7.2, 0.6, (49, 60))],
                 [(128, .3, 20, 3, 2), (92, .25, 0, 3.4, 2), (60, .35, -16, 3, 2)]),
            hill(0, -19, 10, 22, 14, GOLD, [(RED, 6.2, 1.2, 1), (RED, 2.4, 0.6, 0.7)], [(110, .3, 10, 2.4, 2), (62, .3, -12, 2.6, 2)])]


PLAN = {
    True: dict(sky=[(0, 1.6), (8, 3.2), (16, 5.6), (26, 8.0)], base=39, hills=scene(1.0),
               ridges=[dict(line=[(0, 30), (20, 28), (44, 25), (52, 22.6), (58, 24), (64, 22)], foot=44, step=3.6, seed=3, rag=0.8, ramp='or_mist')],
               cloud=[(17, 1, 5, 3.6, 4.0), (11, 2, 7, 5, 3.4), (3, 2, 9, 5, 2.8), (14, 5, 4.4, 3, 2.6), (7, 7, 8, 3.8, 1.6), (-1, 9, 8, 4, 0.8)], veil=(-6, 17, 7, 30, 0.62),
               flowers=[(0, 1, (.48, 1), (.30, .36)), (0, 3, (.42, 1), None), (0, 5, (.62, 1), None), (0, 2, (.76, 1), None), (0, 4, (.66, 1), None), (2, 0, (.5, 1), None), (2, 1, (.45, 1), None), (3, 1, (.4, 1), None)],
               foot=[(0, 50), (16, 49), (34, 50), (50, 52), (64, 51)], dark=13,
               sage=[(3, 54, 4, 4, 5), (47, 54, 3, 3, 5.4), (61, 57, 5, 5, 4.8), (10, 64, 7, 6, 4.2), (50, 65, 5, 5, 4.2)],
               herd=[(16, 60, True, (15, 27)), (33, 62, True, (12, 25))]),
    False: dict(sky=[(0, 1.1), (14, 1.4), (22, 2.1), (28, 3.8), (34, 6.2), (40, 7.6)], base=50.2, hills=scene(0.76, 6, 23),
                ridges=[dict(line=[(0, 40), (20, 38), (44, 37), (52, 34.6), (58, 36), (64, 34)], foot=50, step=3.6, seed=3, rag=0.8, ramp='or_mist')],
                cloud=[(11, 3, 4, 3.4, 4.0), (6, 3, 6, 4.6, 3.4), (0, 4, 8, 5, 2.8), (9, 7, 4, 3, 2.6), (4, 9, 6, 3.6, 1.6), (-2, 11, 7, 4, 0.8)], veil=(-6, 13, 9, 38, 0.62),
                flowers=[(0, 1, (.48, 1), (.30, .36)), (0, 3, (.42, 1), None), (0, 5, (.62, 1), None), (0, 2, (.76, 1), None), (0, 4, (.66, 1), None), (2, 0, (.5, 1), None), (2, 1, (.45, 1), None), (3, 1, (.4, 1), None)],
                foot=[(0, 54), (16, 52.6), (34, 53), (50, 55), (64, 54.4)], dark=10,
                sage=[(3, 58, 4, 4, 5), (61, 61, 5, 5, 4.8), (6, 65, 6, 5, 4.2), (52, 65, 5, 4, 4.2)],
                herd=[(16, 62, True, (15, 27)), (33, 63, True, (12, 25))]),
}
_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        A, B, F = Tones(), Tones(), Tones()
        A.put(YY < N, 'or_sky', whole(np.interp(YY, *zip(*P['sky'])), 4))
        rain_cloud(A, P['cloud'])
        R = Tones()
        for r in P['ridges']:
            ridge(R, **r)
        on, gx, gy, gz, which = lay_hills(B, P['hills'], P['base'])
        flowers(B, P['hills'], P['base'], which, P['flowers'])
        uncross(B, 9)
        foot(F, P['foot'], P['dark'])
        sage(F, P['sage'])
        uncross(F, 9)
        low = F.step >= 0                                   # the grass is level ground in front of the hills
        gx, gz = np.where(low, XX, gx), np.where(low, 0, gz)
        gy = np.where(low, (P['base'] - YY) / np.sin(TILT), gy)
        _STILL[art] = A, R, B, F, gx, gy, gz
    return _STILL[art]


def head(p, turns):
    """How a pronghorn holds its head at pose p: up in the sun, grazing while the shade is on it, up again as the light comes back."""
    down, up = turns
    return 'up' if p < down or p >= up else 'mid' if p == down or p == up - 1 else 'low'


def frame_at(p, art):
    P = PLAN[art]
    A, R, B, F, gx, gy, gz = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    veil(im, P['veil'])
    R.lay(im)
    dim = -shadow(p, gx, gy, gz)
    B.lay(im, dim)
    F.lay(im, dim)
    for x, y, flip, turns in P['herd']:
        figure(im, PRONGHORN[head(p, turns)], x, y, PRONGHORN_INK, flip)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'shade')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('or_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=set(PRONGHORN_INK.values()))
    near = film(False)[0][4:25, 17:46] / 255.0               # columns 19-43 and rows 6-22 hold the digits
    lum = np.where(near <= 0.04045, near / 12.92, ((near + 0.055) / 1.055) ** 2.4) @ np.array([0.2126, 0.7152, 0.0722])
    assert lum.min() >= TEXT_MIN_LUMA, lum.min()
    print(f'darkest pixel near the text: {lum.min():.3f}')
    pk.finish(problems, code)
