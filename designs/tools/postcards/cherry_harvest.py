"""cherry-harvest: a cherry picker on an orchard ladder above a blue bay, in the Michigan series on a 64x64 LED panel.

The picture. Late July in the cherry country round Grand Traverse Bay, late in the day, the sun on the left. One near cherry tree fills the right side and hangs its boughs into the picture: a dark heart, layers of drooping leaves lit from
the left, and pairs and threes of cherries on thin stems in front, each cherry 2 or 3 px with one light pixel. A wooden orchard ladder leans into it. On the ladder stands a picker in a white cap, a yellow T-shirt and jeans, a pail at the
hip; on the grass a helper in a straw hat holds a full crate. More full crates stand by, and a robin sits on the rim of one. Behind, rows of orchard trees run down a green hill, closing together, to a band of turquoise and deep blue water with
a low dark far shore.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Twice the picker pulls the bough down, takes a bunch, lowers it into the pail and reaches up again: let go, the bough springs up two rows with the next bunch half
hidden in its leaves, so the next pull shows a whole one and the loop closes. The robin hops along the rim, takes one cherry, flies up into the tree with it and comes back for the next; the heap has settled over the gap by then, and the helper
turns to look. A slow breeze leans each clump of leaves a pixel, once a loop.

The face. The horizon lies fifteen rows lower and the tree climbs the right side; the clock has plain sky. Nothing at x 10-54 above row 28 changes.

Helpers: hill, tree (rows of unlike orchard trees), crown, foliage, leaf (a near tree of drooping leaves), bunch (cherries on stems), bough, ladder, picker, helper, crate, robin. The ramps and Tones, uncross, sky, cloud, glitter and the
small functions come from sleeping_dunes_overlook.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cherry-harvest'
FRAMES, SPEED = 48, 200
META = {"title": "Cherry Harvest", "category": "nature",
        "description": "Cherry time above Grand Traverse Bay: a picker on an orchard ladder fills a bucket from boughs heavy with red fruit, and a robin steals one cherry from a full crate. "
                       "#michigan #cherries #pixelart"}
# the series' pair for pale skies: a clock in deep lake blue and a date in dark cherry
TEXT = ('#06304C', '#66062C')
FINE = ('mi_day',)                    # ramps laid in quarter steps; the others in half steps
SUN = (-0.80, -0.60)                  # toward the sun on the panel (right, down): late in the day, from the left
YY, XX = np.mgrid[0:N, 0:N].astype(float)

# The series' ramps used here, as the opener (sleeping_dunes_overlook.py) sets them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear day sky, late afternoon: azure (0-2), soft azure (3-4), pale blue (5-6), pearl (7-8), honey cream (9-10)
    'mi_day': pk.make_ramp(['#3A94E2', '#64B2EE', '#94CEF4', '#C4E4F6', '#F2ECE2', '#FFF0C8']),
    # cloud and mist: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'mi_cloud': pk.make_ramp(['#7C9AD8', '#A8BCE8', '#D2D4EE', '#F2E4E2', '#FFF2DC', '#FFFDF2']),
    # Great Lakes water by day: deep blue (0-2), strong blue (3), blue-green (4-5), turquoise (6-7), pale turquoise over sand (8), shine (9-10)
    'mi_lake': pk.make_ramp(['#0C3478', '#1558A6', '#1488BE', '#22B8C4', '#86E0D0', '#F6FCE8']),
    # honey dune sand: violet shade (0-1), mauve (2-3), rose honey (4), honey (5-6), pale honey (7-8), sunlit cream (9-10)
    'mi_sand': pk.make_ramp(['#5C5098', '#9474A6', '#E0A46E', '#F6C070', '#FFDC94', '#FFF4CE']),
    # its iron streaks, orange to rust; rusty feathers too: wine (0-1), rust (2-4), orange (5-7), apricot (8-10)
    'mi_rust': pk.make_ramp(['#461436', '#8A2A34', '#CC4C2A', '#F47E34', '#FFB26A', '#FFE2B4']),
    # its manganese streaks, roofs, glass, dark hair, crows and tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'mi_ink': pk.make_ramp(['#080A24', '#161A46', '#2C366E', '#566AA4', '#98A8D6', '#E2E8F6']),
    # deep broadleaf forest: blue shade (0-1), forest green (2-4), leaf (5-7), sunlit (8-10)
    'mi_forest': pk.make_ramp(['#0A2A4A', '#0E5050', '#1E7C4C', '#52AA4C', '#A0D25C', '#EAF49C']),
    # cherry leaf, lily pads and lawns: teal shade (0-1), green (2-4), fresh leaf (5-7), lime light (8-10)
    'mi_leaf': pk.make_ramp(['#0C4452', '#127452', '#30A44E', '#78CE54', '#C2EA72', '#F6FCBE']),
    # cherry red, geraniums and cloth: wine (0-1), dark cherry (2-3), cherry (4-5), bright red (6), rose (7-8), pale (9-10)
    'mi_cherry': pk.make_ramp(['#440634', '#860C40', '#C8143E', '#F43C4C', '#FF8C8E', '#FFDCD4']),
    # white paint, sails, foam and cranes' light: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'mi_white': pk.make_ramp(['#4474BE', '#78A2DC', '#B0CEEE', '#DCEAF6', '#FFF8E8', '#FFFFFA']),
    # weathered wood, docks and planks: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver rose (6-7), sunlit (8-10)
    'mi_wood': pk.make_ramp(['#2A2256', '#564A80', '#9270A0', '#CC9EA4', '#ECCCAE', '#FFF0D2']),
    # steel and glass of towers and bridges: night blue (0-2), steel blue (3-5), pale steel (6-7), sky in it (8-10)
    'mi_steel': pk.make_ramp(['#101C50', '#26427E', '#4674B0', '#7EAAD6', '#BCDAEE', '#F4F6EC']),
    # car paint and cloth, butter: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mi_butter': pk.make_ramp(['#6A2A4C', '#BC6044', '#F29E3A', '#FFCC4C', '#FFE890', '#FFFBD8']),
    # car paint and cloth, aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mi_teal': pk.make_ramp(['#12305E', '#14688A', '#26A0AA', '#5ED0C6', '#AEEEDC', '#F2FEF2']),
    # brown fur, horses, moose, bark and hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mi_fur': pk.make_ramp(['#22102E', '#542430', '#8C4230', '#C26C3E', '#EEA870', '#FFE6C4']),
    # flowers in lilac and pink, water lilies and cloth: violet (0-2), orchid (3-5), pink lilac (6-7), white (8-10)
    'mi_bloom': pk.make_ramp(['#4A2E88', '#8A4CB8', '#CC72CE', '#F2A4DC', '#FFD8EC', '#FFFCF8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mi_skin': pk.make_ramp(['#36162E', '#6A3234', '#A45A3C', '#DA9062', '#FAC09A', '#FFE8D4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mi_denim': pk.make_ramp(['#121E58', '#224488', '#3A72BA', '#6CA4DE', '#AAD2F2', '#F0F8F6']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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


def sky(T, stops, glow=None, ramp='mi_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='mi_cloud', sun=-1, seed=3):
    """A cream cloud low over the sea. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, cream toward the sun (1 right, -1 left) and lilac away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = 0.75 * sun * u - 0.65 * v
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own > 0.42, own > -0.12, own > -0.6], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])

BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


# ---- the orchard on the hill and the bay

def bay(T, top, shore):
    """The bay: deep blue far out, blue-green, then a band of turquoise along the near shore, whose row is a hand-laid line; a few level swells."""
    u = (YY - top) / np.maximum(shore - top, 1)
    s = np.interp(u, [0, 0.12, 0.35, 0.50, 0.62, 0.76, 1.0], [2.2, 1.4, 1.8, 3.0, 4.8, 6.4, 7.4])
    s = s + 0.7 * (vn(XX / 7.0, YY, 1.0, 5) > 0.70) * (u > 0.15) * (u < 0.8)
    T.put((YY >= top) & (YY <= shore), 'mi_lake', whole(s, 2))


def far_shore(T, top, lands):
    """The far side of the bay: low dark wooded land, each piece hand-laid as (first column, last column, rows high), its ends running down to the water."""
    for a, b, high in lands:
        for x in range(a, b + 1):
            up = min(high, 1 + (x - a) // 3, 1 + (b - x) // 3)
            for j in range(up):
                T.dot(x, top - 1 - j, 'mi_forest', 1.4 + 0.8 * (j == up - 1))


def tree(T, x, foot, w, k, light=0.0, plain=()):
    """One orchard tree, its trunk's foot at (x, foot), about w px wide: two or three unlike lobes, no two trees alike (k), lit from the left, its shadow on the grass to the right; no fruit shows in the boxes `plain` (first column, first row, last column, last row), behind the people."""
    r = [float(_hash(float(k), float(i), 5)) for i in range(9)]
    w = w * (0.82 + 0.36 * r[0])
    h = w * (0.78 + 0.34 * r[1])
    if w < 2.6:
        for i in range(max(1, int(round(w)))):
            T.dot(x + i, foot - 1, 'mi_leaf', 3.8 - 1.6 * i)
            T.dot(x + i, foot, 'mi_leaf', 1.8)
        return
    low = foot - 0.16 * h
    T.put((np.hypot((XX - x - 0.55 * w) / (0.75 * w), (YY - foot) / max(0.8, 0.15 * w)) < 1) & (YY >= foot - 0.5), 'mi_leaf', 3.4)
    if w >= 5 and not any(q[0] <= x <= q[2] and q[1] <= foot <= q[3] for q in plain[1:]):
        T.dot(x, foot, 'mi_fur', 2.0)
        T.dot(x, foot - 1, 'mi_fur', 2.0)
    lobes = [(0.0, 0.42, 0.46, 0.42), (-0.22 + 0.1 * r[2], 0.36 + 0.3 * r[3], 0.30, 0.30), (0.20 - 0.1 * r[4], 0.30 + 0.35 * r[5], 0.32, 0.30)]
    on, up = np.zeros((N, N), bool), np.full((N, N), -9.0)
    for a, b, ra, rb in lobes:
        u, v = (XX - x - a * w) / (ra * w), (YY - (low - b * h)) / (rb * h)
        inside = np.hypot(u, v) + 0.30 * (vn(XX, YY, 1.6, k + 2) - 0.5) < 1
        on |= inside
        up = np.where(inside, np.maximum(up, -0.62 * u - 0.72 * v), up)
    up = up + 0.5 * (vn(XX, YY, 1.5, k + 7) - 0.5)
    T.put(on, 'mi_leaf', 1.2 + light + np.select([up > 0.50, up > 0.12, up > -0.30], [3.8, 2.4, 1.0], 0.0))
    if w > 5.0:
        for i in range(int(w * 0.45)):
            a, b = float(_hash(float(i), float(k), 31)), float(_hash(float(i), float(k), 32))
            c, d = int(round(x + (a - 0.5) * 0.8 * w)), int(round(low - (0.12 + 0.7 * b) * h))
            if 0 <= c < N and 0 <= d < N and on[d, c] and not any(q[0] <= c <= q[2] and q[1] <= d <= q[3] for q in plain):
                T.dot(c, d, 'mi_cherry', 4.6)


def hill(T, P):
    """The green hill that falls away to the bay: rows of trees drawn far to near, every row running to one point above the shore, so they close together; mown grass between. P["bare"]: a box (first column, first row, last column, last row) where no tree stands, behind the helper's hat."""
    vx, vy = P['away']
    brow = outline(P['brow'])
    d = np.maximum(YY - vy, 0.5)
    lane = np.mod((XX - vx) / d * P['deep'] / P['gap'] - P['shift'], 1.0)             # 0 at a row of trees, 0.5 in the middle of the grass between
    s = np.where(np.abs(lane - 0.5) < 0.20, 7.6, 6.6) - 0.6 * ease((YY - 30) / 18)
    s = np.where(YY <= brow + 2, 5.0, s)
    T.put(YY >= brow, 'mi_leaf', whole(s, 2))
    trees = []
    for i in range(*P['rows']):
        z = P['first'] + 0.17 * (i % 2)
        for k in range(22):
            x, y = vx + (i + P['shift']) * P['gap'] / z, vy + P['deep'] / z
            if -8 < x < N + 8 and y > brow[0, int(np.clip(x, 0, N - 1))] + 1.2:
                trees.append((y, x, P['wide'] / z, i * 37 + k * 5 + 400))
            z = z * 1.06 + P['step']
    a, b, c, e = P['bare']
    for y, x, w, k in sorted(trees):
        if not (a <= x <= c and b <= y <= e):
            tree(T, int(round(x)), int(round(y)), w, k, light=min(0.0, 0.06 * (w - 6)), plain=P['plain'])


def glitter(T, marks, p, ramp='mi_lake', lift=2.2):
    """Soft light on the water: marks are hand-laid (column, row, length, pose of its height); each swells and fades once a loop over nine poses."""
    for x, y, long, at in marks:
        u = abs((p - at + BEATS / 2) % BEATS - BEATS / 2) / 4.6
        if u < 1:
            for i in range(long):
                if 0 <= x + i < N and T.names[T.name[y, x + i]] == ramp:
                    T.dot(x + i, y, ramp, whole(min(9.4, T.step[y, x + i] + lift * (1 - u * u) * (1 if 0 < i < long - 1 or long < 3 else 0.6)), 2))


def outline(pts):
    """For every column the row of a line through (column, row) points."""
    e = sorted(pts)
    return np.interp(XX, [q[0] for q in e], [q[1] for q in e])


def lawn(T, top):
    """The near grass in the sun: a soft mown tone with a few short slanting strokes, darker toward our feet."""
    on = YY >= top + np.round(1.4 * (vn(XX, 0 * XX, 4.0, 3) - 0.5))
    T.put(on, 'mi_leaf', whole(5.8 - 1.9 * ease((YY - top) / (N - top)) + 0.5 * (vn((XX + 0.6 * YY) / 1.4, YY / 2.2, 1.0, 8) > 0.70) - 0.5 * (vn((XX + 0.6 * YY) / 1.6, YY / 2.4, 1.0, 12) > 0.74), 2))


def shadow(T, marks, deep=1.9):
    """Cast shadows on the grass: hand-laid (column, row, half width, half height), taken down the grass's own ramp."""
    i = T.index('mi_leaf')
    for x, y, a, b in marks:
        on = (np.hypot((XX - x) / a, (YY - y) / b) < 1) & (T.name == i)
        T.step[on] = np.maximum(T.step[on] - deep, 2.0)


# ---- the near tree

LEAVES = (['..11', '.112', '1123', '23..'], ['11..', '211.', '.211', '..32'], ['.11.', '1112', '2233'], ['.11', '112', '112', '.23'], ['..11', '1112', '2233'])


def trunk(T, pts):
    """The cherry's trunk and limbs, hand-laid lines of (column, row, width): warm plum bark, its left edge in the sun, with short level marks."""
    for line_ in pts:
        P = np.array(line_, float)
        n = int(3 * np.abs(np.diff(P[:, :2], axis=0)).sum())
        t = np.linspace(0, len(P) - 1, n)
        for u in t:
            x, y, w = (np.interp(u, range(len(P)), P[:, i]) for i in range(3))
            for j in range(int(round(w))):
                v = j / max(1, round(w) - 1) if w > 1.5 else 0.3
                mark = w > 3 and float(_hash(float(int(round(y))), float(j // 2), 6)) > 0.80 and j < round(w) - 1
                T.dot(math.floor(x - w / 2 + j + 0.5), y, 'mi_fur', (5.2 if v < 0.15 else 3.8 if v < 0.45 + 0.2 * float(vn(y / 3.0, 0, 1.0, 4)) else 2.4) + (0.6 if mark else 0))


def crown(clumps, seed=2, every=2.9):
    """Plan the leaves once: clumps of (column, row, radius across, radius up), the nearest last. Returns the dark heart's mask and, dark to light, (column, row, shape, step, clump) for every leaf."""
    heart, own, who = np.zeros((N, N), bool), np.full((N, N), 0.0), np.full((N, N), -1)
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        on = np.hypot(u, v) + 0.36 * (vn(XX, YY, 2.6, seed + k) - 0.5) < 1
        heart |= on
        own = np.where(on, -0.70 * u - 0.70 * v, own)
        who = np.where(on, k, who)
    out, m = [], int(80 / every)
    for j in range(-2, m):
        for i in range(-2, m):
            a, b, c, d = (float(_hash(float(i), float(j), seed + 40 + q)) for q in range(4))
            x, y = int((i + 0.5 * (j % 2) + 0.8 * (a - 0.5)) * every), int((j + 0.8 * (b - 0.5)) * every)
            if not (0 <= x < N and 0 <= y < N and heart[y, x]) or c < 0.06:
                continue
            s = 3.5 + 3.2 * own[y, x] + 1.2 * (d - 0.5)
            out.append((x, y, int(c * 977) % len(LEAVES), round(max(1.4, min(7.2, s)) * 2) / 2, int(who[y, x])))
    return heart, sorted(out, key=lambda q: (q[3] + 0.4 * q[4] / len(clumps), q[1], q[0]))


def leaf(T, x, y, shape, step):
    for j, row in enumerate(LEAVES[shape]):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(x - 1 + i, y - 1 + j, 'mi_leaf', step + {'1': 0.5, '2': -0.5, '3': -1.5}[ch])


def foliage(T, plan, p, still=None):
    """Lay the planned leaves: each clump leans a pixel to the right while the breeze is in it. still: a mask inside which no leaf may move."""
    heart, leaves = plan
    T.put(heart, 'mi_leaf', whole(0.9 + 1.0 * vn(XX, YY, 2.4, 77), 2))
    for x, y, shape, step, k in leaves:
        go = sway(p, 5 + (k * 5) % 19) if (x + 3 * y) % 3 else 0
        if go and still is not None and still[max(0, y - 1):y + 3, max(0, x - 1):x + 5].any():
            go = 0
        leaf(T, x + go, y, shape, step)


def sway(p, at, long=5):
    """A breeze once a loop: 1 while it passes, from the pose `at`."""
    return 1 if 0 <= (p - at) % BEATS < long else 0


# cherries on their stems, hand-drawn: g stem, A light, B red, C deeper red, D shade
BUNCH = {
    'three': ['..g....', '..gg...', '.g.gg..', '.g..gg.', 'BA..g.B', 'BBD.gAB', 'CCDABCD', '..BBBD.', '..BCCD.'],
    'pair': ['..g..', '.gg..', '.g.g.', 'AB.g.', 'BC.AB', '...BB', '...CD'],
    'big': ['..g...', '..gg..', '.g..g.', '.g...g', 'BAB..g', 'BBCBAB', 'CCDBBC', '...CCD'],
    'two': ['.g..', 'g.g.', 'AB.g', 'CD.AB', '...CD'],
    'far': ['g..', 'BCg', '..B', '..C'],
}
FRUIT = dict(g=('mi_leaf', 7.6), A=('mi_cherry', 8.4), B=('mi_cherry', 5.8), C=('mi_cherry', 4.2), D=('mi_cherry', 2.6))


def bunch(T, x, y, kind, light=0.0, flip=False, back=True):
    """Cherries hanging from (x, y), the top of their stems; back: the leaves round them sink into shade, so that fruit and stems stand out."""
    rows = BUNCH[kind]
    if flip:
        rows = [r.ljust(max(map(len, rows)), '.')[::-1] for r in rows]
    if back:
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                for a, b in ((-1, 0), (1, 0), (0, 1)) if ch in 'ABCD' else ((-1, 0), (1, 0)) if ch == 'g' else ():
                    u, v = x - 2 + i + a, y + j + b
                    if 0 <= u < N and 0 <= v < N and T.names[T.name[v, u]] == 'mi_leaf' and T.step[v, u] < 7.6:
                        T.step[v, u] = min(T.step[v, u], 1.5)
    T.sprite(rows, x - 2, y + len(rows) - 1, FRUIT, light=light)


# ---- ladder, people, crates, robin

def ladder(T, foot, top, wide, narrow, every=4):
    """A wooden orchard ladder leaning into the tree: foot and top are (column, row) of its left rail, the rails closer together at the top; rungs level, a fixed number of rows apart, ending on the rails."""
    (x0, y0), (x1, y1) = foot, top
    for y in range(y0, y1 - 1, -1):
        u = (y0 - y) / (y0 - y1)
        a = math.floor(x0 + (x1 - x0) * u + 0.5)
        b = a + int(round(wide + (narrow - wide) * u))
        if (y0 - y) % every == every - 1:
            for x in range(a + 2, b):
                T.dot(x, y, 'mi_sand', 7.0)
        T.dot(a, y, 'mi_sand', 8.0)
        T.dot(a + 1, y, 'mi_fur', 5.6)
        T.dot(b, y, 'mi_sand', 6.4)
        T.dot(b + 1, y, 'mi_fur', 4.0)


# the picker from the side, facing the tree; C c cap, P its peak, h hair, s skin, z shaded skin, l lit skin, e eye, T t u shirt, J j k jeans, b boots
HEADS = {
    'up': ['.....PP.', '..CcccP.', '.Ccccss.', '.Chsses.', '.hhssss.', '..hsss..', '...zz...'],
    'level': ['..Ccc...', '.CccccP.', '.Ccccc.P', '.hhsess.', '.hhssss.', '..zsss..', '...zz...'],
    'down': ['..Ccc...', '.Ccccc..', '.hCccccP', '.hhssssP', '.hhses..', '..zsss..', '...zz...'],
}
BODY = ['..Ttttu.', '.TTttttu', '.TTttttu', '.Tttttu.', '.Tttttu.', '.Ttttuu.', '..JJjjk.', '..Jjjjk.', '..Jjjjkk', '..Jjj.kk', '..Jj...k', '..Jj..kk', '..Jj..bb', '..bbb...']
SHORT = (3, 9)                        # rows of BODY left out on the face
PICKER = dict(C=('mi_white', 8.6), c=('mi_white', 6.4), P=('mi_white', 2.4), h=('mi_fur', 1.0), s=('mi_skin', 5.2), l=('mi_skin', 6.2), z=('mi_skin', 3.8), e=('mi_fur', 0.0),
              T=('mi_butter', 8.6), t=('mi_butter', 7.0), u=('mi_butter', 4.4), J=('mi_denim', 5.4), j=('mi_denim', 3.8), k=('mi_denim', 2.2), b=('mi_fur', 2.6))
# the near arm as joints from the shoulder: elbow, hand; then the head
ARMS = {'reach': ((4, -3), (7, -8), 'up'), 'take': ((4, -1), (9, -5), 'up'), 'mid': ((4, 2), (7, -1), 'level'), 'low': ((-1, 4), (1, 7), 'down'), 'drop': ((-1, 3), (-3, 6), 'down')}


def limb(T, a, b, name, light, dark):
    """A limb two pixels thick from a to b, its upper left side lit."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1))
    steep = abs(b[1] - a[1]) >= abs(b[0] - a[0])
    for i in range(n + 1):
        x, y = math.floor(a[0] + (b[0] - a[0]) * i / n + 0.5), math.floor(a[1] + (b[1] - a[1]) * i / n + 0.5)
        T.dot(x + steep, y + (not steep), name, dark)
        T.dot(x, y, name, light)


BUCKET = ['..d..', '.d.d.', 'dRrRd', 'WRrRw', 'WWwwd', 'WWwwd', '.Wwd.']


def picker(T, x, y, pose, short=False, held=False):
    """The picker, boots on the rung at row y, x the sprite's left column; a pail hangs at the hip on the near side."""
    body = [r for i, r in enumerate(BODY) if not (short and i in SHORT)]
    up = y - len(body) + 1
    elbow, hand, head = ARMS[pose]
    T.sprite(body, x, y, PICKER)
    limb(T, (x + 6, up + 2), (x + 9, up + 4), 'mi_butter', 5.0, 4.0)                 # the far arm holds the rail
    T.dot(x + 10, up + 4, 'mi_skin', 4.8)
    T.dot(x + 10, up + 5, 'mi_skin', 4.0)
    T.sprite(HEADS[head], x + (1 if head == 'down' else 0), up - 1, PICKER)
    hip = up + len(body) - 8 - (0 if not short else 0)
    T.sprite(BUCKET, x - 3, hip + 6, dict(R=('mi_cherry', 6.4), r=('mi_cherry', 4.0), W=('mi_white', 8.0), w=('mi_white', 5.0), d=('mi_white', 2.4)))
    s = (x + 3, up + 1)
    e, h = (s[0] + elbow[0], s[1] + elbow[1]), (s[0] + hand[0], s[1] + hand[1])
    limb(T, e, h, 'mi_skin', 5.6, 4.2)
    limb(T, s, e, 'mi_butter', 8.6, 5.6)
    T.dot(h[0], h[1], 'mi_skin', 6.2)
    if held and pose == 'drop':
        T.sprite(['BA', 'CD'], h[0] - 1, h[1] + 2, FRUIT)
    elif held:
        bunch(T, h[0] + 1, h[1] + 1, 'two')
    return h


# the helper, three-quarter view, a full crate in both arms: H straw hat, B its band, g hair, l lit and s plain skin, e eye, V v w top, O o crate, R r Q cherries, J j k trousers
HELPER = {
    'look': ['...HHHh...', '..HHHHhh..', '..BBBBBB..', 'HHHHHhhhhh', '..gleses..', '..glssss..', '...lsss...', '....zz....'],
    'bird': ['...HHHh...', '..HHHHhh..', '..BBBBBB..', 'HHHHHhhhhh', '..gglese..', '..gglsss..', '...lsss...', '....zz....'],
}
CRATE_UP = ['..VVvvvw....', '.VVvRrRRQ...', '.VlRRrRrRQr.', '.llOOOOOOOOs', '.VlOoooooool', '..vOOOOOOOO.']
LEGS = ['..Jjjjjk..', '..Jjj.kk..', '..Jj..kk..', '..Jj..kk..', '..Jj..kk..', '..bb..bb..']
HELPER_INK = dict(H=('mi_sand', 8.8), h=('mi_sand', 6.4), B=('mi_bloom', 3.0), g=('mi_fur', 1.0), l=('mi_skin', 7.8), s=('mi_skin', 6.8), z=('mi_skin', 5.0), e=('mi_fur', 1.6),
                  V=('mi_bloom', 8.0), v=('mi_bloom', 6.0), w=('mi_bloom', 4.0), O=('mi_sand', 7.0), o=('mi_sand', 3.4), R=('mi_cherry', 6.2), r=('mi_cherry', 4.2), Q=('mi_cherry', 8.0),
                  J=('mi_steel', 6.0), j=('mi_steel', 4.2), k=('mi_steel', 2.6), b=('mi_fur', 3.4))


def helper(T, x, y, head='look', up=0):
    """The helper on the grass at row y; up: the crate hitched a pixel higher."""
    T.sprite(LEGS, x, y, HELPER_INK)
    T.sprite(CRATE_UP, x, y - len(LEGS) + 1 - 0, HELPER_INK) if not up else T.sprite(CRATE_UP, x, y - len(LEGS), HELPER_INK)
    T.sprite(HELPER[head], x, y - len(LEGS) - len(CRATE_UP) + 1, HELPER_INK)


def crate(T, x, y, w, rows=5, heap=3, seed=0, gap=None):
    """A wooden crate on the grass, its lowest row y: two plain boards with a dark joint, end posts, a shaded end on the right, and a heap of cherries above the rim. gap: the column of the cherry that has been taken."""
    top = y - rows + 1
    for i in range(w):
        for j in range(rows):
            if j == rows // 2:
                T.dot(x + i, top + j, 'mi_fur', 4.4 if i < w - 2 else 2.6)
            elif i >= w - 2:
                T.dot(x + i, top + j, 'mi_fur', 6.6 if j == 0 else 5.0)
            else:
                T.dot(x + i, top + j, 'mi_sand', 7.8 if j == 0 else 6.4 + (1.4 if i == 0 else 0))
    for i in range(1, w - 1):
        u = (i - 0.62 * (w - 1)) / ((0.62 if i < 0.62 * w else 0.42) * w)
        high = max(1, int(round(heap * (1 - u * u) + 0.5 * (_hash(float(i), 1.0, seed) - 0.5))))
        if gap is not None and x + i in (gap, gap + 1):
            high = max(1, high - 1)
        for j in range(high):
            m = i + j // 2 + seed                                                        # each cherry is 2 x 2, the pairs of rows half a cherry out of step
            one, q = float(_hash(float(m // 2), float(j // 2), seed)), m % 2 + 2 * (1 - j % 2)
            T.dot(x + i, top - 1 - j, 'mi_cherry', (6.4, 5.2, 4.8, 3.4)[q] + 2.2 * (one - 0.5) + (1.6 if q == 0 and one > 0.66 else 0) - 1.0 * (i > 0.8 * w))


# the robin, 7 px, facing right: d slate back, k head, r breast, w belly, y bill, e eye ring, l leg
ROBIN = {
    'stand': ['....kk..', '...kkey.', '..ddrr..', '.dddrrr.', 'dd.wrr..', 'd...l...'],
    'peck': ['........', '..dd....', '.ddddkk.', 'dddrrkey', 'd.wrr..y', '...l....'],
    'up': ['.d......', '.dd.....', '..dd.kk.', '..dddkey', 'ddddrrr.', 'd..wrr..'],
    'down': ['........', '.....kk.', '.dddkkey', 'dddddrr.', 'd.ddrr..', '..dd....'],
}
BIRD = dict(d=('mi_ink', 3.8), k=('mi_ink', 1.4), r=('mi_rust', 4.0), w=('mi_white', 7.6), y=('mi_butter', 6.4), e=('mi_white', 8.0), l=('mi_fur', 2.0))


def robin(T, x, y, pose, flip=False, cherry=False):
    """The robin, feet on row y, x its left column; cherry: one in its bill."""
    rows = ROBIN[pose]
    T.sprite(rows, x, y, BIRD, flip=flip)
    if cherry:
        j = next(i for i, r in enumerate(rows) if 'y' in r)
        i = rows[j].rindex('y')
        a = x + (len(rows[j]) - 1 - i - 1 if flip else i + 1)
        b = y - len(rows) + 1 + j
        T.dot(a, b, 'mi_cherry', 6.6)
        T.dot(a, b + 1, 'mi_cherry', 4.6)


# ---- the picture

PLAN = {
    True: dict(
        H=14, sky=[(0, 0.5), (6, 1.0), (9, 2.25), (12, 4.5), (13, 6.0)], cloud=([(7, 8, 2.8), (19, 8.4, 2.2), (12, 6.6, 4.0), (16, 8, 2.6)], 9), far=((0, 15, 2), (20, 44, 1)),
        brow=[(0, 27), (14, 26), (30, 25), (48, 23), (63, 21)], away=(3, 18), deep=30.0, gap=20.0, shift=0.12, rows=(-2, 7), first=1.0, step=0.13, wide=9.0,
        clumps=[(60, 8, 16, 14), (34, -2, 11, 6), (47, 2, 14, 10), (61, 30, 9, 10), (57, 19, 11, 10), (48, 15, 10, 9), (45, 20, 6, 5), (41, 8, 7, 5), (63, 38, 7, 5)],
        trunk=[[(63, 64, 8), (61.5, 58, 6), (61, 50, 5), (61, 40, 5), (62, 28, 4)]],
        ladder=((21, 61), (46, 9), 8, 5), picker=(26, 41), short=False,
        bunches=[(54, 24, 'big', 0), (60, 12, 'three', 0), (29, 4, 'pair', 0), (57, 35, 'three', 1), (51, 4, 'big', 1), (62, 25, 'pair', 0), (60, 1, 'pair', 1), (38, 2, 'pair', 0), (46, 10, 'pair', 0), (53, 14, 'pair', 1), (49, 17, 'pair', 1)],
        tip=(38, 13), helper=(1, 60), crates=((13, 60, 7, 5, 2, 8), (40, 61, 16, 6, 4, 3)), perch=(38, 55), shadows=((12, 60, 8, 2), (35, 61, 10, 1.6)), lawn_top=47,
        bare=(-6, 38, 13, 49), plain=((0, 34, 14, 50), (14, 28, 63, 50)), hops=(38, 40, 41), fly=((45, 49), (48, 45), (51, 40), (54, 35)), glints=((4, 19, 3, 6), (22, 17, 4, 12), (12, 22, 3, 20), (30, 20, 3, 27))),
    False: dict(
        H=29, sky=[(0, 0.8), (6, 1.0), (14, 1.75), (22, 3.0), (26, 5.0), (28, 7.0)], cloud=([(2, 24.4, 2.8), (11, 25, 2.4), (6.5, 23, 3.4)], 25), far=((0, 11, 2), (16, 40, 1)),
        brow=[(0, 39), (14, 38), (30, 37), (48, 36), (63, 35)], away=(3, 32), deep=22.0, gap=17.0, shift=0.12, rows=(-2, 8), first=1.0, step=0.15, wide=7.5,
        clumps=[(62, 1, 11, 7), (66, 13, 11, 9), (60, 9, 7, 5), (61, 23, 10, 8), (60, 33, 12, 7), (46, 33, 10, 4.5), (62, 43, 7, 6)],
        trunk=[[(62, 64, 8), (61.5, 58, 6), (61.5, 50, 5), (61, 40, 4)]],
        ladder=((21, 60), (43, 30), 7, 5), picker=(23, 52), short=True,
        bunches=[(58, 8, 'pair', 0), (62, 2, 'pair', 1), (61, 16, 'three', 0), (54, 20, 'pair', 0), (58, 28, 'pair', 1), (52, 34, 'big', 0), (60, 38, 'three', 1), (62, 29, 'pair', 0), (46, 32, 'pair', 0)],
        tip=(35, 32), helper=(1, 61), crates=((13, 61, 7, 5, 2, 8), (40, 62, 15, 5, 4, 3)), perch=(38, 57), shadows=((12, 61, 8, 1.6), (35, 62, 10, 1.6)), lawn_top=52,
        bare=(-6, 41, 13, 54), plain=((0, 40, 14, 54), (17, 38, 63, 56)), hops=(38, 40, 41), fly=((45, 51), (48, 48), (51, 45), (54, 42)), glints=((4, 33, 3, 6), (20, 31, 4, 12), (10, 35, 3, 20), (28, 34, 3, 27))),
}
TIP = ((-3, 0, 0), (2, -1, 1), (-1, -1, 4), (4, 0, 2), (6, -1, 0))        # the leaves at the end of the bough the picker works on: (column, row, shape)


def arm_at(p):
    """What the picker does at pose p, twice a loop: (arm, a bunch in the hand, bough pulled down)."""
    q = p % 16
    if q < 3 or q >= 12:
        return 'reach', False, True
    return (('take', True, False), ('take', True, False), ('mid', True, False), ('mid', True, False), ('drop', True, False), ('drop', True, False), ('drop', False, False), ('mid', False, False), ('mid', False, False))[q - 3]


def bough(T, x, y, down):
    """The bough end in the picker's hand: pulled down it shows a whole bunch; let go it springs up two rows and the next bunch hangs half hidden in its leaves."""
    y -= 0 if down else 2
    if not down:
        bunch(T, x, y - 2, 'pair', back=False)
    for a, b, shape in TIP:
        leaf(T, x + a, y + b, shape, 4.6 if a < 3 else 3.4)
    if down:
        bunch(T, x, y, 'big', back=False)


def robin_at(P, p):
    """The robin at pose p: (column, row, drawing, flipped, cherry, in the tree's depth), or None while it is hidden in the leaves."""
    y, (a, b, c), F = P['perch'][1], P['hops'], P['fly']
    if p < 5:
        return a, y, 'stand', False, False, False
    if p < 7:
        return b, y, 'stand', False, False, False
    if p < 9:
        return c, y, 'stand', False, False, False
    if p < 11:
        return c, y, 'peck', False, False, False
    if p < 14:
        return c, y, 'stand', False, True, False
    if p < 14 + len(F):
        return F[p - 14] + ('up' if p % 2 == 0 else 'down', False, True, True)
    q = p - (30 - len(F))
    if 0 <= q < len(F):
        return F[len(F) - 1 - q] + ('up' if q % 2 == 0 else 'down', True, False, True)
    if p >= 30:
        return a, y, 'stand', p == 30, False, False
    return None


_STILL = {}


def still_part(art):
    """What never moves behind everything else, painted once: sky, bay, hill, grass, trunk and ladder; and the plan of the leaves."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        cloud(T, *P['cloud'])
        bay(T, P['H'], outline(P['brow']))
        far_shore(T, P['H'], P['far'])
        hill(T, P)
        lawn(T, P['lawn_top'])
        shadow(T, P['shadows'])
        uncross(T)
        _STILL[art] = T, crown(P['clumps'])
    return _STILL[art]


def scene(art, p=0):
    P = PLAN[art]
    back, leaves = still_part(art)
    T = Tones()
    over(T, back)
    glitter(T, P['glints'], p)
    trunk(T, P['trunk'])
    ladder(T, *P['ladder'])
    bird = robin_at(P, p)
    if bird and bird[5]:
        robin(T, *bird[:5])
    foliage(T, leaves, p, None if art else (YY < 28) & (XX >= 10) & (XX <= 54))
    for i, (x, y, kind, flip) in enumerate(P['bunches']):
        go = sway(p, 7 + (i * 7) % 19) if art or y > 28 or x > 57 else 0
        bunch(T, x + go, y, kind, flip=bool(flip))
    arm, held, down = arm_at(p)
    for i, c in enumerate(P['crates']):
        crate(T, *c, gap=P['hops'][2] + 7 if i and 10 <= p < 14 else None)
    picker(T, *P['picker'], arm, P['short'], held)
    bough(T, *P['tip'], down)
    helper(T, *P['helper'], head='bird' if 11 <= p < 20 else 'look')
    if bird and not bird[5]:
        robin(T, *bird[:5])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'orchard')


if __name__ == '__main__':
    skies = {'late day': [(y, pk.shade('mi_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
