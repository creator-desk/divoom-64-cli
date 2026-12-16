"""portland-roses: big garden roses on a hillside above Portland at dusk, for the Oregon series.

The picture. The last rose and violet light lies low behind the city and the sky above it is already deep blue. We stand at the edge of a near bed: seven or
eight big roses, red, pink, peach and cream, from a tight bud to a full bloom, over dark glossy leaves. Behind them the garden steps down the hill to the
right in terraces held by low basalt walls, with rows of rose bushes as bands of softer colour. Beyond the last wall a dark belt of firs, then the river
winding away between plain towers with a few warm windows, two simple bridges across it and their lights in the water. A snowy mountain stands far
off, small and faint.

Something alive. A gardener in a straw sun hat and an apron works on the lowest terrace with a lantern, which pools amber light on the wall, the path and
the blooms near it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: she stands by a bush, the lantern in her hand. She leans, bends to
a bloom, snips it, straightens, turns and lays it in the basket beside her, and the lantern's pool sways with her. Two petals drift down past the near
roses, a moth goes round the lantern, and a few far windows come on and go off slowly. A bud on the bush opens in the place of the bloom that was cut, and
the one in the basket settles among the others, so the loop ends as it began.

The face. Plain deep blue sky lies behind the clock and the date; the glow, the city and the garden lie below row 26. Nothing at x 10-54 above row 28
changes.

Text: the series' dusk and night pair (TEXT), light on dark.

Helpers worth copying: ROSES with `rose` (garden roses of 3 to 12 px, drawn by hand), `leafage` (glossy rose leaves), `hedge` (a row of bushes in bloom),
`terrace` (a low basalt wall and its path), `towers`, `bridge`, `lamplight` (a hand lamp's pool, that moves with it).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'portland-roses'
FRAMES, SPEED = 48, 200
META = {"title": "Portland Roses", "category": "nature",
        "description": "Big garden roses bloom on a hillside above Portland at dusk. A gardener cuts one by lantern light, and the city's "
                       "windows and bridges glow below. #portland #roses #pixelart"}
TEXT = ('#D8F8E6', '#FFC4A4')         # the series' dusk and night pair: a glacier-mint clock and a peach date
SKY_MAX = 3.1                         # the highest step of or_dusk that may lie behind the text

pk.register_ramps({
    # dusk and night sky: night blue (0-2), lake blue (3-4), violet (5), dusty rose (6-7), amber (8), pale gold (9-10)
    'or_dusk': pk.make_ramp(['#0A1236', '#143060', '#2E5692', '#706EAE', '#C47A98', '#F49C68', '#FFD88C']),
    # basalt and dark wet rock: blue-violet shade (0-2), slate (3-4), warm grey (5-6), lit brown (7-8), gold (9-10)
    'or_basalt': pk.make_ramp(['#1A1C40', '#33355E', '#565470', '#8A7674', '#C69E76', '#F8D290']),
    # fir, pine and cedar: blue shade (0-2), deep evergreen (3-5), lit needles (6-7), evening gold (8-10)
    'or_fir': pk.make_ramp(['#0A1E38', '#0D3A48', '#185844', '#3E7C3E', '#92A63E', '#F4D468']),
    # lamp and window light: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'or_lamp': pk.make_ramp(['#30183C', '#6C2C4A', '#B4503E', '#EE8E3A', '#FFCA5E', '#FFF4C4']),
    # roses and blossom: wine (0-2), crimson (3-4), rose (5-6), blush (7-8), cream (9-10)
    'or_rose': pk.make_ramp(['#3C0C44', '#80184C', '#C83460', '#EE6E8A', '#FEB4AE', '#FFEEDC']),
    # this design's own. A true red garden rose: wine shadow (0-2), red (3-6), coral rim (7-8), lamplit edge (9-10)
    'or_roses_red': pk.make_ramp(['#2A0834', '#640E3A', '#A81A3C', '#DC3A42', '#FA7A5C', '#FFC8A0']),
    # a peach rose: plum fold (0-2), terracotta (3-5), peach (6-8), cream rim (9-10)
    'or_roses_peach': pk.make_ramp(['#4E1A48', '#90384E', '#CE6450', '#F2986A', '#FFCA98', '#FFF0D0']),
    # a cream rose: violet fold (0-2), rose-tan (3-5), cream (6-10)
    'or_roses_cream': pk.make_ramp(['#5C3462', '#986682', '#CC9C92', '#ECCAA6', '#FAE6C2', '#FFF8E4']),
    # the city and the hills in dusk: ink blue (0-2), violet (3-5), mauve (6-7), rose to peach (8-10)
    'or_roses_city': pk.make_ramp(['#121A46', '#242C6A', '#443F86', '#78609E', '#BC84A4', '#F6B69A']),
    # a far snowy mountain in dusk, kept close to the sky: violet (0-3), lilac (4-6), rose-white (7-10)
    'or_roses_far': pk.make_ramp(['#5C5C9E', '#746CAC', '#8C80B8', '#AE96C0', '#D2ACC2', '#ECCAD0']),
    # lamplight in the river: violet water (0-3), rose (4-5), peach (6-7), amber cream (8-10)
    'or_roses_glint': pk.make_ramp(['#443F86', '#6A5C9E', '#A0709C', '#D88C8C', '#F8B878', '#FFE4A8']),
    # a garden path: violet shade (0-3), mauve (4-5), clay (6), amber lamplight (7-10)
    'or_roses_path': pk.make_ramp(['#2C2C5E', '#4C427A', '#7A5E86', '#B4847C', '#EEBA80', '#FFE8B4']),
})
FINE = ('or_dusk',)                   # ramps laid in quarter steps; the others in half steps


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


def lamp(x, y, reach, up, flat=0.5):
    """The steps one lamp adds round (x, y), for Tones.lay(lift=): bright for a third of its reach, then fading; flat: the pool's height over its width
    (1 for a glow on a wall, 0.4 for ground). Lay it on or_sand, or_basalt, or_wood, or_tan, or_night_grass or or_rose, never on the sky or on or_meadow, which turns lime."""
    r = np.hypot((XX - x) / reach, (YY - y) / (reach * flat))
    return whole(up * (1 - ease((r - 0.2) / 0.8)), 2)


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


# ---- roses, drawn by hand. Letters from the dark heart out to the sunlit rim: k heart, m crease, n shade, p petal, r light, t rim; g, h, j: the green cup
ROSES = {
    # wide open, seen nearly from the front: a folded heart, three cupped petals round it, five broad ones outside
    'open': ['....tttr....',
             '..ttrrpmtt..',
             '.trppnnmrrt.',
             '.rpnmrrrmprt',
             'mnmrrkmmtmpr',
             'trmtkmrkpmpp',
             'rpmpkrpmpmnm',
             'rpnmpmmrmnpt',
             '.ppnmrrmnprr',
             '.nrpnmmnprr.',
             '...rrpmppr..',
             '....nn.nn...'],
    # wide open and turned to the upper right: the cup sits high on the right, the near petals fall to the lower left
    'turned': ['....tttrtt..',
               '..trrmnnprt.',
               '.trpmprrpnrt',
               '.rpmrrnkrmpr',
               'mnpmrnkmrmpt',
               'rrnmpkmrrnpr',
               'trpnnmrrmnr.',
               'rppnnmmnpmn.',
               '.rrppnnpprr.',
               '..nrrpmrrp..',
               '....nn.n....'],
    # opening wide, one fold running from its heart out to the rim
    'broad': ['...ttrrt...',
              '.ttrmmnrrt.',
              '.trmrrmmnrt',
              'trpmrkrmmpr',
              'rpnmkrrmppt',
              'mpnmrrmmrpr',
              'rmnnmmnrrpm',
              'trrpnnprrmr',
              '.rtrrmrrrp.',
              '..nprmppn..'],
    # half open, turned to the left
    'half': ['...ttrr..',
             '.trmmnrt.',
             'trmnrrprt',
             'rpmrkmrpr',
             'rpnkmrnpt',
             'trpmmnppr',
             '.prrnnrp.',
             '..nppmn..'],
    # a younger one with a tight heart
    'young': ['..trrt..',
              '.trmkmr.',
              'trmrmnpt',
              'rpnmrnpr',
              'rrpnnppr',
              '.prrnpn.',
              '..nppn..'],
    # buds: closed, and just showing
    'bud': ['..t.', '.trp', '.rpn', 'trpn', 'rpnm', 'gpng', 'hggj', '.hj.'],
    'tip': ['.t.', 'trp', 'rpn', 'gnj', 'hgj', '.j.'],
}
INK = 'kmnprt'
# how each rose is coloured: its ramp and the steps of k, m, n, p, r, t
PAINT = {'red': ('or_roses_red', (0.2, 1.4, 2.8, 4.2, 5.8, 7.2)), 'crimson': ('or_rose', (0.2, 1.4, 2.8, 4.0, 5.2, 6.6)),
         'pink': ('or_rose', (1.8, 3.4, 4.8, 6.0, 7.1, 8.4)), 'peach': ('or_roses_peach', (1.2, 2.8, 4.6, 6.0, 7.4, 9.0)),
         'cream': ('or_roses_cream', (1.2, 2.8, 4.8, 6.6, 8.0, 9.4))}
GREEN = {'g': 4.0, 'h': 5.5, 'j': 2.0}


def rose(T, kind, x, y, paint, flip=False, light=0.0):
    """A rose with its middle at (x, row). kind: a drawing in ROSES; paint: a colour in PAINT; light: steps added."""
    rows = ROSES[kind]
    ramp, steps = PAINT[paint]
    x0, y0 = int(round(x - len(rows[0]) / 2)), int(round(y - len(rows) / 2))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch in INK:
                T.dot(x0 + i, y0 + j, ramp, steps[INK.index(ch)] + light)
            elif ch in GREEN:
                T.dot(x0 + i, y0 + j, 'or_fir', GREEN[ch] + light)


# glossy rose leaves by hand: a pointed oval with a lit half (c), a gleam (d), a shaded half (b) and a dark edge under it (a)
LEAVES = [['..cd.', '.ccdc', 'bbccb', '.abb.', '..a..'],
          ['.cd..', 'ccdc.', 'bcccc', '.abbb', '..aa.'],
          ['..c..', '.cdc.', '.cdb.', 'bccb.', '.bba.', '..a..'],
          ['.ccd.', 'bccdc', 'abbcb', '.aab.'],
          ['.cc.', 'bcdc', 'abbc', '.aa.']]
# near leaves, each with its pale rib: pointing up and out, lying level, and hanging
SPRAYS = {'up': ['....dd', '..ccdc', '.ccdcb', 'bcdcb.', 'adbb..', 'aa....'], 'level': ['.bccc..', 'bddddcc', 'abbbbdd', '.aabb..'],
          'down': ['dc....', 'cdcc..', 'bcdcc.', '.bbdcc', '..abbd', '....aa']}
LEAF_INK = {'a': -2.2, 'b': -0.2, 'c': 1.3, 'd': 2.9}


def leafage(T, line, seed, step=2.2):
    """The dark leaves of a near bed under its upper edge `line` (column, row): deep shade first, then many leaves on a jittered lattice, the upper ones lighter."""
    top = curve(line, XX)
    T.put(YY >= top + 1.5, 'or_fir', whole(0.3 + 0.5 * vn(XX, YY, 3, seed), 2))
    rnd = np.random.RandomState(seed)
    marks = []
    y = 0.0
    while y < N:
        x = -3 + 2.8 * (round(y / 3.8) % 2)
        while x < N + 3:
            px, py = x + rnd.uniform(-1.3, 1.3), y + rnd.uniform(-1.2, 1.2)
            marks.append((float(curve(line, min(max(px, 0), N - 1))) + py, px, rnd.randint(len(LEAVES)), rnd.randint(2), rnd.uniform(-0.6, 0.6), py))
            x += 5.6
        y += 3.8
    for y, x, k, flip, off, deep in sorted(marks):
        s = step + off + 0.9 * max(0, 1 - deep / 8)
        for j, row in enumerate(LEAVES[k]):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch != '.':
                    T.dot(x - 2 + i, y + j, 'or_fir', s + LEAF_INK[ch])


BLOSSOM = [['rt', 'nr'], ['tr', 'rn'], ['rtr', 'npr'], ['.rt', 'rnr', 'np.'], ['tr.', 'rnt', '.pn']]


def hedge(T, line, tall, paint, seed, step=2.2, every=3.0, big=2, fade=0.0, soft=2.5):
    """A row of rose bushes whose foot follows `line`: lumpy dark crowns `tall` rows high, then blooms of 2 or 3 px in unlike places. paint: the colours they take
    by turns; big: how many of the drawings in BLOSSOM may be used; fade: steps taken off far blooms."""
    rnd = np.random.RandomState(seed)
    foot = curve(line, XX)
    x0, x1 = line[0][0], line[-1][0]
    lump = tall * (0.72 + 0.42 * vn(XX, 0 * XX, 3.6, seed))
    end = np.clip(np.minimum((XX - x0) / soft, (x1 - XX) / soft) + 0.35, 0, 1) ** 0.6
    on = (YY <= foot) & (YY > foot - lump * end) & (XX >= x0) & (XX <= x1)
    up = (foot - YY) / tall
    T.put(on, 'or_fir', whole(np.clip(step - 1.3 + 2.0 * up + 1.6 * (vn(XX, YY, 1.6, seed + 1) - 0.5), 0.4, 6), 2))
    x, n = x0 + 1.0, 0
    while paint and x < x1 - 1:
        i = int(np.clip(round(x), 0, N - 1))
        high = float((lump * end)[0, i])
        rows = BLOSSOM[rnd.randint(big)]
        y = float(foot[0, i]) - high * rnd.uniform(0.35, 1.0)
        ramp, steps = PAINT[paint[n % len(paint)]]
        for j, row in enumerate(rows):
            for k, ch in enumerate(row):
                if ch in INK:
                    T.dot(round(x) + k, round(y) + j, ramp, steps[INK.index(ch)] - fade)
        x += every * rnd.uniform(0.6, 1.3)
        n += 1


def terrace(T, cap, high, floor, seed):
    """One terrace below a wall: cap: the wall's upper edge (column, row), ending at its nose; high: rows of basalt; floor: rows of path under it.
    Stones are 3 to 5 px long, courses out of step, one tone each."""
    top = np.round(curve(cap, XX))
    d = YY - top
    nose = cap[-1][0]
    on = (XX <= nose) & (XX >= cap[0][0])
    T.put(on & (d >= high) & (d < high + floor), 'or_roses_path', whole(3.6 - 0.16 * (d - high) + 1.0 * (vn(XX * 0.5, YY * 1.4, 2.4, seed) - 0.5), 2))
    for r in range(high):
        x, rnd = cap[0][0] - 2, np.random.RandomState(seed * 10 + r)
        while x <= nose:
            w = rnd.randint(3, 6)
            s = (6.0 if r == 0 else 3.6 - 0.5 * r) + rnd.uniform(-0.6, 0.6)
            T.put(on & (d == r) & (XX >= x) & (XX < x + w), 'or_basalt', round(2 * s) / 2)
            if r:
                T.put(on & (d == r) & (XX == x), 'or_basalt', 1.2)
            x += w
    T.put(on & (d >= 0) & (d < high) & (XX > nose - 1), 'or_basalt', 2.0)


def towers(T, blocks, foot):
    """The city: plain blocks (x0, x1, top, step, columns of rose light on the side toward the glow, +right or -left), far ones first; foot: their last row."""
    for x0, x1, top, step, lit in blocks:
        on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot)
        T.put(on, 'or_roses_city', np.clip(step + 0.06 * (YY - top), 0, 9))
        side = (XX > x1 - lit) if lit > 0 else (XX < x0 - lit)
        T.put(on & side, 'or_roses_city', step + 3.4)
        T.put(on & (YY == top), 'or_roses_city', step + 1.2)
        T.put(on & (YY == top) & side, 'or_roses_city', step + 4.4)


def river(T, banks, stops):
    """The river winding away: banks: (row, left bank, right bank), far to near; stops: (row, step of or_dusk), the low sky turned over in it."""
    rows = [b[0] for b in banks]
    left, right = np.interp(YY, rows, [b[1] for b in banks]), np.interp(YY, rows, [b[2] for b in banks])
    bar = vn(XX * 0.16, YY, 1.1, 8) - 0.5
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops]) + 1.5 * bar
    on = (YY >= rows[0]) & (YY <= rows[-1]) & (XX >= left) & (XX <= right)
    T.put(on, 'or_dusk', whole(np.clip(s, 3.2, 8), 2))
    return on


def bridge(T, b):
    """A bridge seen from the hill, plain and dark. b: its deck from (x0, row) to (x1, row), piers (columns) with their depth, and one arch (x0, x1, rise): above the
    deck when rise is positive, below it when negative."""
    (x0, y0), (x1, y1) = b['deck']
    deck = np.round(y0 + (y1 - y0) * (XX - x0) / (x1 - x0))
    on = (XX >= x0) & (XX <= x1)
    step = b.get('step', 0.6)
    for a0, a1, rise in b['arches']:
        u = (XX - a0) / (a1 - a0)
        line = np.round(deck - rise * 4 * u * (1 - u))
        prev = np.round(deck - rise * 4 * (u - 1 / (a1 - a0)) * (1 - u + 1 / (a1 - a0)))
        inside = (XX >= a0) & (XX <= a1)
        T.put(inside & ((YY == line) | ((YY > np.minimum(line, prev)) & (YY < np.maximum(line, prev)))), 'or_roses_city', step)
        for h in b.get('hangers', ()):
            T.put(inside & (XX == h) & (YY > line) & (YY < deck), 'or_roses_city', step + 1.6)
    for x, deep in b['piers']:
        T.put((XX >= x) & (XX < x + b.get('thick', 1)) & (YY > deck) & (YY <= deck + deep), 'or_roses_city', step)
    T.put(on & (YY == deck), 'or_roses_city', step)
    return deck


# ---- the gardener: h hat, i its shade, r hair, s skin, c shirt, d its shade, a apron, e its shade, t trousers, q their shade, b boots, g glove
GARDENER = {
    'stand': ['..hhhh...', '.ihhhhhh.', 'iihhhhhhh', '..rrsss..', '..rrss...', '..dccc...', '.dccaac..', '.dccaaa..', '.dccaaa..', '..deaaa..', '..qeaat..', '..qt.tt..', '..bb.bbb.'],
    'lean': ['....hhhh..', '...ihhhhh.', '..iihhhhhh', '...rrsss..', '...rrss...', '..dcccc...', '..dccaac..', '.dccaaa...', '.dccaaa...', '..deaaa...', '..qeaat...', '..qt.tt...', '..bb.bbb..'],
    'bend': ['.......hhh..', '......hhhhh.', '...cciihhhhh', '..dcccrrss..', '.dccccaas...', '.dccaaa.....', '.ddeaaa.....', '..qeaat.....', '..qt.tt.....', '..qt.tt.....', '..bb.bbb....'],
    'turn': ['...hhhh..', '.hhhhhhi.', 'hhhhhhhii', '..sssrr..', '...ssrr..', '...cccd..', '..caaccd.', '..aaaccd.', '..aaaccd.', '..aaaed..', '..taaeq..', '..tt.tq..', '.bbb.bb..'],
}
GARDENER_INK = dict(h='#F4D48C', i='#B47C58', r='#5A2C34', s='#E8A078', c='#3E8C9C', d='#225478', a='#F6E2C4', e='#B4889C', t='#4A4886', q='#2A2C62', b='#2A1E44', g='#E8A078')
# the lantern: its ring, dark top and foot, amber glass with a cream flame
LANTERN = ['.k.', 'kkk', 'yfy', 'yfy', 'kkk']
LANTERN_INK = dict(k='#4A2440', y='#FFB848', f='#FFF6D0')


def acts():
    """The gardener's poses round the loop: (drawing, the lantern's place from her feet (x, rows up), her free arm as pixels, the cut rose's place or None)."""
    stand = ('stand', (-3, 9), ((7, 6), (8, 5)), None)
    look = ('lean', (-2, 9), ((8, 7), (9, 6), (10, 5)), None)
    bend = ('bend', (-1, 7), ((9, 5), (10, 4), (11, 4)), None)
    cut = ('bend', (-1, 7), ((9, 5), (10, 5), (11, 5)), (12, 6))
    rise = ('lean', (-2, 9), ((8, 7), (9, 7), (10, 7)), (11, 8))
    hold = ('stand', (-3, 9), ((7, 7), (8, 7)), (9, 8))
    turn = ('turn', (-4, 9), ((1, 6), (0, 5)), (-2, 5))
    lay = ('turn', (-4, 9), ((1, 5), (0, 4)), (-2, 3))
    rest = ('turn', (-4, 9), ((1, 5), (1, 4)), None)
    out = [stand] * 6 + [look] * 2 + [bend] * 4 + [cut] * 2 + [rise] * 2 + [hold] * 3 + [turn] * 2 + [lay] * 3 + [rest] * 2
    return out + [stand] * (BEATS - len(out))


ACTS = acts()
CUT, OPENS = 12, 24                    # the poses at which the bloom is cut and a bud in its place begins to open
SMALL = ['.rt', 'rnr', 'pr.']          # the rose she cuts, as it grows and in her hand


def sprite(im, rows, x, foot, ink, flip=False):
    """A hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


def small_rose(im, x, y, paint='pink', rows=SMALL, light=0.0):
    ramp, steps = PAINT[paint]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in INK and 0 <= x + i < N and 0 <= y + j < N:
                im[y + j, x + i] = colours(ramp, np.array(steps[INK.index(ch)] + light))


PLAN = {
    True: dict(
        sky=[(0, 1.6), (4, 2.6), (8, 4.2), (11, 5.6), (13, 6.5), (15, 7.3), (17, 8.0)],
        mount=dict(top=(52, 10), feet=(44, 61), foot=16),
        hills=[(0, 14), (10, 13.6), (20, 15), (30, 16), (46, 16.6), (54, 16), (64, 14.4)],
        towers=[(19, 22, 11, 2.6, 1), (27, 29, 11, 2.8, 1), (34, 37, 14, 3.0, 1), (59, 61, 14, 3.0, -1),
                (13, 17, 13, 1.6, 2), (22, 26, 8, 1.4, 2), (30, 33, 13, 1.8, 1), (62, 66, 11, 1.8, -2)],
        roofs=[(8, 18, 19, 1.0, 1), (19, 28, 18, 0.7, 2), (29, 35, 18, 1.2, 1), (12, 24, 23, 0.8, 1), (60, 66, 18, 0.8, -1)], foot=20,
        windows=[(23, 11), (23, 15), (24, 15), (14, 16), (15, 16), (31, 16), (63, 14), (64, 14), (63, 19), (21, 21), (26, 21), (31, 21), (64, 22), (20, 13), (14, 25), (19, 26), (11, 22)],
        blinks=[(24, 12, 2), (15, 19, 9), (32, 20, 15), (63, 17, 5), (22, 25, 12)],
        river=[(17, 47, 49), (18, 44, 48), (20, 40, 49), (22, 36, 56), (26, 27, 61), (30, 21, 66), (37, 16, 66)], water=[(17, 6.6), (21, 6.4), (26, 5.6), (32, 4.6)],
        bridges=[dict(deck=((34, 20.6), (60, 20)), arches=[], piers=[(40, 2), (46, 2), (52, 2)], step=2.0),
                 dict(deck=((23, 27.4), (66, 25.4)), arches=[(36, 57, 5.4)], piers=[(36, 3), (56, 3)], hangers=(41, 46, 51), step=0.4, thick=2)],
        lights=[[(37, 20), (46, 20), (55, 20)], [(30, 26), (41, 25), (51, 25), (61, 24)]],
        firs=[(18, 36), (34, 37), (48, 37.6), (64, 37)], fir_tall=6,
        garden=[dict(hedge=dict(line=[(-2, 26), (10, 26.2), (19, 28)], tall=6, paint=('pink', 'crimson', 'pink'), seed=3, every=2.5, fade=1.2),
                     wall=dict(cap=[(-2, 27), (10, 27.2), (20, 29)], high=3, floor=5, seed=2)),
                dict(hedge=dict(line=[(-2, 34), (14, 34.4), (29, 37)], tall=5.5, paint=('peach', 'cream', 'peach', 'red'), seed=6, every=2.8, big=4, fade=0.7),
                     wall=dict(cap=[(-2, 35), (14, 35.4), (30, 38)], high=3, floor=9, seed=4))],
        ground=[(26, 41), (40, 41.4), (54, 42.4), (60, 46), (64, 52)],
        bush=dict(line=[(46, 43), (59, 44)], tall=8, paint=(), seed=9, step=3.0, soft=5),
        blooms=[(52, 36, 'crimson', 4), (56, 39, 'crimson', 0), (53, 40, 'crimson', 1)],
        who=(37, 43), basket=(28, 43),
        bed=[(0, 38), (9, 41), (20, 43.4), (34, 45.4), (48, 46), (64, 45)],
        roses=[('tip', 1.5, 35, 'red', 0), ('bud', 14, 39, 'pink', 1), ('bud', 57, 46, 'peach', 0), ('half', 31, 48, 'cream', 0), ('broad', 5.5, 43, 'peach', 0),
               ('open', 18, 48, 'red', 0), ('turned', 41, 51, 'pink', 1), ('half', 54, 53, 'red', 1), ('broad', 6, 57, 'crimson', 1), ('turned', 25, 60, 'peach', 0), ('open', 46, 63, 'cream', 1),
               ('turned', 61, 60, 'pink', 0)],
        leaves=[('up', 22, 41, True), ('level', 9, 49, False), ('down', 12, 53, False), ('up', 13, 59, False), ('level', 34, 52, True), ('down', 33, 55, False), ('up', 36, 59, True), ('level', 47, 55, False),
                ('up', 50, 45, False), ('down', 59, 48, False), ('up', 52, 57, True), ('level', 18, 55, True), ('down', 18, 60, False), ('up', 32, 43, False), ('level', 8, 46, False)],
        petals=[(24, 44, 14, 'red'), (47, 47, 19, 'pink')]),
    False: dict(
        sky=[(0, 1.2), (10, 1.9), (20, 2.6), (24, 3.0), (26, 4.0), (28, 5.4), (30, 6.5), (32, 7.4), (34, 8.0)],
        mount=dict(top=(52, 27), feet=(44, 61), foot=32),
        hills=[(0, 29.4), (10, 29), (20, 30.6), (30, 32), (46, 32.6), (54, 32), (64, 30)],
        towers=[(19, 22, 28, 2.6, 1), (27, 29, 28, 2.8, 1), (34, 37, 30, 3.0, 1), (59, 61, 30, 3.0, -1),
                (13, 17, 29, 1.6, 2), (22, 26, 25, 1.4, 2), (30, 33, 30, 1.8, 1), (62, 66, 27, 1.8, -2)],
        roofs=[(8, 18, 34, 1.0, 1), (19, 28, 33, 0.7, 2), (29, 35, 33, 1.2, 1), (12, 24, 37, 0.8, 1), (60, 66, 33, 0.8, -1)], foot=35,
        windows=[(23, 28), (23, 31), (24, 31), (14, 31), (15, 31), (31, 32), (63, 30), (64, 30), (63, 34), (21, 35), (26, 35), (31, 35), (20, 30), (14, 39), (19, 39)],
        blinks=[(24, 29, 2), (15, 34, 9), (32, 34, 15), (62, 32, 5), (22, 38, 12)],
        river=[(33, 45, 48), (34, 41, 48), (36, 36, 56), (39, 27, 61), (42, 21, 66), (48, 16, 66)], water=[(33, 6.6), (36, 6.4), (39, 5.6), (44, 4.6)],
        bridges=[dict(deck=((34, 34), (60, 34)), arches=[], piers=[(40, 1)], step=2.0),
                 dict(deck=((23, 40.4), (66, 38.6)), arches=[(44, 63, 3.2)], piers=[(34, 2), (44, 2), (62, 2)], hangers=(49, 54, 58), step=0.4, thick=2)],
        lights=[[(37, 34), (46, 34), (55, 34)], [(29, 39), (39, 39), (51, 38), (60, 38)]],
        firs=[(18, 46.5), (34, 47), (48, 47), (64, 46)], fir_tall=4.6,
        garden=[dict(hedge=dict(line=[(-2, 37), (10, 37.2), (18, 39)], tall=5, paint=('pink', 'crimson', 'pink'), seed=3, every=2.5, fade=1.2),
                     wall=dict(cap=[(-2, 38), (10, 38.2), (19, 40)], high=2, floor=5, seed=2)),
                dict(hedge=dict(line=[(-2, 43), (14, 43.4), (28, 46)], tall=4.6, paint=('peach', 'cream', 'peach', 'red'), seed=6, every=2.8, big=4, fade=0.7),
                     wall=dict(cap=[(-2, 44), (14, 44.4), (29, 47)], high=3, floor=9, seed=4))],
        ground=[(26, 50), (40, 50.4), (54, 51.4), (60, 55), (64, 60)],
        bush=dict(line=[(46, 52), (59, 53)], tall=8, paint=(), seed=9, step=3.0, soft=5),
        blooms=[(52, 45, 'crimson', 4), (56, 48, 'crimson', 0), (53, 49, 'crimson', 1)],
        who=(37, 52), basket=(28, 52),
        bed=[(0, 47), (9, 49), (20, 51.4), (34, 54), (48, 55), (64, 53)],
        roses=[('tip', 1.5, 43, 'red', 0), ('bud', 14, 48, 'pink', 1), ('bud', 58, 54, 'peach', 0), ('half', 29, 58, 'cream', 0), ('broad', 5.5, 51, 'peach', 0),
               ('open', 18, 57, 'red', 0), ('turned', 41, 60, 'pink', 1), ('broad', 54, 61, 'red', 1), ('open', 6, 62, 'crimson', 1), ('young', 63, 59, 'pink', 0)],
        leaves=[('up', 22, 50, True), ('level', 9, 57, False), ('level', 34, 60, True), ('up', 33, 52, False), ('up', 49, 53, False), ('down', 59, 56, False), ('level', 22, 62, False), ('level', 30, 61, False), ('up', 46, 56, False),
                ('down', 47, 60, False), ('level', 8, 53, False), ('up', 10, 55, True)],
        petals=[(24, 52, 14, 'red'), (47, 55, 19, 'pink')]),
}


def lamplight(at, up=3.4, reach=17.0):
    """The steps the lantern at (x, row) adds: one soft pool, flatter than it is wide."""
    return lamp(at[0], at[1] + 2, reach, up, flat=0.72)


_STILL = {}


def still(art):
    """The parts that never move: the view, the garden with its gardener's place, and the near bed."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    A, B, F = Tones(), Tones(), Tones()
    A.put(YY < N, 'or_dusk', whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), 4))
    m = P['mount']
    (tx, ty), (f0, f1) = m['top'], m['feet']
    side = np.where(XX < tx, (tx - XX) / (tx - f0), (XX - tx) / (f1 - tx))
    line = ty + (m['foot'] - ty) * np.clip(side, 0, 1) ** 0.75 + 0.5 * (vn(XX, 0 * XX, 2.0, 4) - 0.5)
    on = (YY >= np.round(line)) & (YY <= m['foot'] + 2) & (XX > f0) & (XX < f1)
    A.put(on, 'or_roses_far', np.where(XX + np.array([0, 0, 1, 0, -1, 0, 1])[(YY - round(ty)).astype(int) % 7] < tx, 7.6, 4.4))
    top = curve(P['hills'], XX) + 0.8 * (vn(XX, 0 * XX, 3.0, 12) - 0.5)
    A.put(YY >= np.round(top), 'or_roses_city', whole(np.clip(4.0 - 0.28 * (YY - top), 1.4, 5), 2))
    towers(A, P['towers'], P['foot'])
    towers(A, P['roofs'], P['foot'] + 6)
    wet = river(A, P['river'], P['water'])
    for b in P['bridges']:
        bridge(A, b)
    far_firs(B, P['firs'], P['fir_tall'], 1.6, 5, gap=2.6)
    g = curve(P['firs'], XX)
    B.put((YY >= g) & (XX >= P['firs'][0][0]), 'or_fir', 0.9)
    for t in P['garden']:
        hedge(B, **t['hedge'])
        terrace(B, **t['wall'])
    low = curve(P['ground'], XX)
    on = (YY >= np.round(low)) & (XX >= P['ground'][0][0])
    B.put(on, 'or_roses_path', whole(3.4 + 1.0 * (vn(XX * 0.5, YY * 1.4, 2.4, 31) - 0.5), 2))
    hedge(B, **P['bush'])
    for x, y, paint, k in P['blooms']:
        for j, row in enumerate(BLOSSOM[k]):
            for i, ch in enumerate(row):
                if ch in INK:
                    B.dot(x + i, y + j, PAINT[paint][0], PAINT[paint][1][INK.index(ch)])
    leafage(F, P['bed'], 11)
    for kind, x, y, flip in P['leaves']:
        for j, row in enumerate(SPRAYS[kind]):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch != '.':
                    F.dot(x + i, y + j, 'or_fir', 2.8 + LEAF_INK[ch])
    uncross(F, 9)
    for kind, x, y, paint, flip in P['roses']:
        rose(F, kind, x, y, paint, bool(flip))
    _STILL[art] = A, B, F, wet
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, B, F, wet = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    for x, y in P['windows']:
        if 0 <= x < N:
            im[y, x] = colours('or_lamp', np.array(6.6))
    for x, y, start in P['blinks']:                       # a far window warms through rose, stays lit and goes out again
        u = (p - start) % BEATS
        a = min(1, u / 4) if u < 14 else max(0, 1 - (u - 14) / 4)
        if a > 0:
            im[y, x] = colours('or_lamp', np.array(2.6 + 4.0 * round(4 * a) / 4))
    for n, row in enumerate(P['lights']):
        for i, (x, y) in enumerate(row):
            im[y, x] = colours('or_lamp', np.array((6.4, 8.0)[n]))
            for j, (dx, dy) in enumerate((((0, 2),), ((0, 3), (0, 4), (1, 6), (1, 7), (1, 8), (0, 10)))[n]):     # its light in the water, in short pieces
                q = y + dy, x + dx
                if q[0] < N and 0 <= q[1] < N and wet[q]:
                    soft = 0.5 + 0.5 * math.sin(2 * math.pi * (p / BEATS + 0.31 * i + 0.2 * dx))
                    im[q] = colours('or_roses_glint', np.array(round(2 * (6.8 - 0.35 * dy + 1.4 * soft)) / 2))
    name, (lx, ly), arm, held = ACTS[p]
    wx, foot = P['who']
    at = wx + lx, foot - ly
    glow = lamplight((at[0], at[1] + 2))
    B.lay(im, glow, only=('or_fir', 'or_basalt', 'or_roses_path', 'or_rose', 'or_roses_red', 'or_roses_peach', 'or_roses_cream'))
    # the bloom she cuts, on its bush: a bud opens in its place later
    bx, by = wx + 12, foot - 6
    grown = 3 if p < CUT else 0 if p < OPENS else min(3, 1 + (p - OPENS) // 3)
    if grown:
        small_rose(im, bx, by - 1, 'pink', [None, ['...', '.n.', '.p.'], ['...', '.r.', 'np.'], SMALL][grown])
    # the moth: twice round the lantern in a loop, passing behind her
    u = 2 * math.pi * (2 * p / BEATS) + 4.9
    mx, my = round(at[0] + 5.6 * math.cos(u)), round(at[1] + 0.5 + 4.2 * math.sin(u))
    im[my, mx] = rgb('#FFF2D8')
    im[my - 1 + p % 2, mx - (1 if math.sin(u) > 0 else -1)] = rgb('#D8A890')
    # the basket
    kx, ky = P['basket']
    sprite(im, ['.qqqq..', 'q....q.', '.......', '.......', '.......', '.......'], kx, ky, dict(q='#8A5044'))
    small_rose(im, kx + 1, ky - 4, 'cream', ['rt', 'nr'])
    small_rose(im, kx + 3, ky - 4, 'pink', ['trt', 'nrp'])
    sprite(im, ['lololl', 'molomo', '.momo.'], kx, ky, dict(l='#F6C47C', o='#C4844C', m='#7A4440'))
    sprite(im, GARDENER[name], wx, foot, GARDENER_INK)
    for i, (x, up) in enumerate(arm):
        im[foot - up, wx + x] = rgb(GARDENER_INK['g' if i == len(arm) - 1 else 'c'])
    if held:
        small_rose(im, wx + held[0], foot - held[1] - 1, 'pink', ['rt', 'nr'])
    # her arm to the lantern, the lantern, and its moth
    side = {'stand': (2, 6), 'lean': (2, 7), 'bend': (1, 6), 'turn': (2, 6)}[name]
    for i in range(1, 3):
        x = round(side[0] + (lx + 1 - side[0]) * i / 2.0)
        im[foot - ly, wx + x] = rgb(GARDENER_INK['g' if i == 2 else 'd'])
    sprite(im, LANTERN, at[0], at[1] + len(LANTERN), LANTERN_INK)
    F.lay(im, 0.8 * glow)
    for x, y, start, paint in P['petals']:
        u = p - start
        if 0 <= u < 11:
            px, py = round(x + 1.8 * math.sin(0.7 * u)), round(y + 1.8 * u)
            if py < N:
                im[py, px] = colours(PAINT[paint][0], np.array(8.0))
                im[py, px + 1] = colours(PAINT[paint][0], np.array(6.0))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'garden')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('or_dusk', s)) for y, s in PLAN[False]['sky'] if y <= 25]}
    keep = set(GARDENER_INK.values()) | set(LANTERN_INK.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
