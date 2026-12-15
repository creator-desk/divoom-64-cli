"""haida-gwaii-beach: Haida Gwaii Shore, in the British Columbia series.

The picture. A pearly morning on a long empty beach on Haida Gwaii at low tide. The beach sweeps away in one curve to a low
dark wooded headland that dissolves in sea mist, with a pale gold break in the cloud over the sea. Rows of surf come in slowly,
the far ones lost in the mist. A big silver drift log lies slanted across the beach, its torn roots at the right. In front of it
lies wet gravel, rounded stones in slate, plum, sand and green-grey, and among them shine eight agates in honey, amber and rose.

Something alive. Two bald eagles on the log, one low on the trunk and looking out to sea, one on the stub of a limb.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: both eagles sit still, the gravel is wet
and the agates glow. A thin sheet of water slides up over the gravel from the left, and each agate it wets lights up in its turn;
it stands a moment and drains back, and they fade to their old glow one after another. The eagle on the stub turns its head,
half opens its wings to settle its feathers, folds them and turns back. One long swell of thicker mist travels along the
headland, and every row of surf moves up to the place of the one in front of it, so the loop closes.

The face. The same shore lower down: the clock and the date sit on open pale cloud, and nothing at x 10-54 above row 28 changes.

How it is made, to copy: `Beach` lays the waterline by hand on the panel and works out every place's distance from it in metres,
for the curve of the beach, the rows of surf (`surf`) and the sheet of water (`sheet`); `gravel` packs rounded stones that grow
toward us; `STONES` are the agates, small sprites lit along ramps of their own; `trunk` and `drift_log` draw the log; `EAGLE` holds the
eagles' hand-drawn poses. The helpers Tones, Ground, smooth_path, vn, ease, whole, colours and beat are the series' own, from its
opener (stanley_park_seawall.py), as is bc_mist. The bc_haida_* ramps belong to this design.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'haida-gwaii-beach'
FRAMES, SPEED = 48, 200
META = {"title": "Haida Gwaii Shore", "category": "nature",
        "description": "Two bald eagles sit on a silver drift log on a long misty beach on Haida Gwaii while a thin sheet of water slides "
                       "over the gravel and the agates in it light up. #eagle #beach #pixelart"}
# the series' day and sunset pair: a deep spruce clock and an arbutus-red date, dark on pale
TEXT = ('#06332C', '#5E1020')

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # mist, spray and foam: blue shade (0-2), silver (3-6), rose-white (7-8), warm white (9-10)
    'bc_mist': pk.make_ramp(['#4A5E82', '#7C92B0', '#AEBECE', '#D4DADE', '#F2E4DE', '#FFF6E6']),
    # a pearly morning sky: grey sea-green cloud (0-2), silver (3-5), pearl (6-7), pale gold (8-10); safe behind TEXT at every step
    'bc_haida_sky': pk.make_ramp(['#7C9CA8', '#94B0B8', '#B2C4C4', '#D2D8CC', '#F2E2B8', '#FFEFC2']),
    # the sea under it: deep sea-green (0-2), green-grey (3-5), silver (6-8), pale gold shine (9-10)
    'bc_haida_sea': pk.make_ramp(['#1C4A54', '#2E6A70', '#548E8E', '#86B0AA', '#BAD0C4', '#F4EED2']),
    # the wooded headland, from near and dark (0-2) to lost in the mist (8-10)
    'bc_haida_far': pk.make_ramp(['#12343A', '#264E50', '#48706E', '#76948F', '#A4B8B2', '#CAD4CC']),
    # sand, damp (0-4) to dry and lit (7-10)
    'bc_haida_sand': pk.make_ramp(['#463C48', '#6A5858', '#8E7664', '#B29676', '#D2B890', '#F0DCB4']),
    # silver drift wood: violet shade (0-2), grey (3-5), silver (6-8), sunlit (9-10)
    'bc_haida_drift': pk.make_ramp(['#2A2636', '#4C4858', '#7C7882', '#ACAAA8', '#D8D6CA', '#FFFAEA']),
    # the quiet stones of the gravel, all of one brightness: slate, plum, buff and green-grey
    'bc_haida_slate': pk.make_ramp(['#2A3042', '#44506A', '#66748C', '#8E9CAE', '#BCC8D0']),
    'bc_haida_plum': pk.make_ramp(['#342A3C', '#54445A', '#78647A', '#A08C9C', '#CCBCC4']),
    'bc_haida_buff': pk.make_ramp(['#3A3038', '#62524E', '#8A7662', '#B29C80', '#DACAAA']),
    'bc_haida_olive': pk.make_ramp(['#26343A', '#42544E', '#647866', '#8CA088', '#BCCAB0']),
    # agates, dull (0-3), clear (4-6), with light through them (7-10): honey, amber and rose
    'bc_haida_honey': pk.make_ramp(['#6E3A1C', '#A8621C', '#E0962A', '#FFC550', '#FFEAA0']),
    'bc_haida_amber': pk.make_ramp(['#6A2418', '#A83E1C', '#E4662A', '#FF9A48', '#FFDC9C']),
    'bc_haida_rose': pk.make_ramp(['#6A2A3A', '#A44A50', '#DC7C70', '#FFB09C', '#FFE4D2']),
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


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour. A step of -1: nothing."""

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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name == 'bc_haida_sky' else 2))[on]


class Ground:
    """Level ground seen from `eye` metres above it: hor, the horizon's row; f, the lens in pixels; cx, the middle column."""

    def __init__(self, hor, eye, f, cx=32.0):
        self.hor, self.eye, self.f, self.cx = hor, eye, f, cx

    def plan(self, x, row):
        """The place on the ground (across, away), in metres, that the panel shows at (x, row); row below the horizon."""
        z = self.f * self.eye / np.maximum(1e-3, np.asarray(row, float) - self.hor)
        return (np.asarray(x, float) - self.cx) * z / self.f, z

    def scale(self, row):
        """Pixels to the metre for something standing at a row."""
        return (row - self.hor) / self.eye


def smooth_path(pts, n=500):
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


def inside(pts, x=XX, y=YY):
    """The mask of a polygon."""
    on = np.zeros(x.shape, bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > y) != (yj > y)) & (x < (xj - xi) * (y - yi) / (yj - yi) + xi)
        j = i
    return on


# ---- sky and headland

def sky(T, P):
    """Pearly cloud: long level banks, a shade darker beneath, and one pale gold break over the sea. P['sky']: (row, step) stops;
    P['banks']: clouds (x, row, half length, depth, lift); P['gold']: the break (x, row, half length, half depth)."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    gx, gy, rx, ry = P['gold']
    s = s + 3.4 * np.exp(-((XX - gx) / (1.5 * rx)) ** 2 - ((YY - gy) / (2.6 * ry)) ** 2)
    for i, (cx, cy, half, deep, lift) in enumerate(P['banks']):
        u = (XX - cx) / half
        top = cy - deep * np.sqrt(np.clip(1 - u ** 2, 0, 1)) * (0.55 + 0.75 * vn(XX, 0 * XX, 6, 30 + i))
        on = (np.abs(u) < 1) & (YY <= cy) & (YY >= np.round(top)) & (cy - top >= 1.5)
        s = np.where(on, s + lift * (1 - 1.7 * (YY - top) / np.maximum(1, cy - top)), s)
    edge = 0.9 + 0.5 * (vn(XX, YY, 5, 77) - 0.5)
    lens = np.abs((XX - gx) / rx) ** 2 + ((YY - gy - 0.05 * (XX - gx)) / ry) ** 2
    s = np.where(lens < edge, np.maximum(s, 9.5), s)
    T.put(YY < N, 'bc_haida_sky', whole(np.clip(s, 0, 10), 2))


def headland(T, line, foot, step, seed, rag=1.4):
    """One rank of wooded headland. line: its skyline (column, row) by hand, from its tip to the panel's edge; foot: its last
    row; step: its tone of bc_haida_far, paler toward the tip and the water, where the mist is."""
    x0 = line[0][0]
    top = np.interp(XX, *zip(*line), left=99)
    rnd = np.random.RandomState(seed)
    x = x0 + 4.0
    while x < N + 2:                                       # crowns standing a little over the rest, unlike in height and width
        grown = rag * min(1, (x - x0) / 16) * rnd.uniform(0.2, 1.1)
        top = np.minimum(top, np.interp(x, *zip(*line)) - grown + np.abs(XX - x) * rnd.uniform(0.7, 1.1))
        x += rnd.uniform(1.8, 4.6)
    top = np.round(top)
    d = YY - top
    on = (d >= 0) & (YY <= foot)
    s = step + 2.6 * (1 - ease((XX - x0) / 26)) + 2.0 * ease((YY - foot + 4) / 4) + 1.8 * (vn(XX + 0.4 * YY, YY * 0.8, 1.7, seed + 1) - 0.5) + 0.7 * (d < 1)
    T.put(on, 'bc_haida_far', whole(np.clip(s, 0, 9)))


# ---- beach, surf and the sheet of water

class Beach:
    """The beach: its waterline, laid by hand on the panel from near to far, and from it every place's distance inland, in metres
    (negative: out at sea)."""

    def __init__(self, P):
        G = self.G = P['ground']
        self.calm = P['calm']
        e = smooth_path(P['line'])
        at = np.stack(G.plan(e[:, 0], e[:, 1]), axis=1)
        px, self.away = G.plan(XX, np.maximum(YY, G.hor + 0.4))
        far = np.hypot(px[..., None] - at[:, 0], self.away[..., None] - at[:, 1]).min(axis=2)
        ring = list(map(tuple, e)) + [(-60, e[-1][1]), (-60, 90)]
        self.sea = inside(ring) & (YY > G.hor)
        self.land = (YY > G.hor) & ~self.sea
        open_sea = (XX < P['tip']) & (YY < G.hor + 4)          # beyond the headland's tip there is no far shore
        self.sea |= open_sea & (YY > G.hor)
        self.land &= ~open_sea
        self.off = np.where(self.sea, -far, far)
        self.metre = np.clip(np.hypot(*np.gradient(self.off)), 0.02, 40)      # metres to the pixel, straight up the beach


def surf(im, B, p):
    """The rows of surf at pose p: each a long pale roll with a shaded foot, ragged at its near edge. A row moves in to the
    place of the one in front of it in a loop; far ones are thin and lost in the mist."""
    t = p / BEATS
    for i in range(6, -1, -1):
        q = i + 1 - t
        d = 2.2 * q + 1.6 * q ** 2                         # metres from the waterline: closer together as they come in
        wob = 0.8 * (vn(B.away * 0.22, 0 * XX, 3.0, 50 + i) - 0.5)
        u = (-B.off - d - wob) / B.metre                   # pixels out to sea from the row's middle
        near = np.clip((32 - B.away) / 24, 0, 1)
        half = 0.62 + 0.75 * near * (0.6 + 0.8 * vn(B.away, YY, 2.5, 57 + i))
        show = np.clip(1.15 - B.away / 85, 0.2, 1) * (1.0 if i < 6 else min(1.0, 0.2 + 1.2 * t)) * (np.clip(1.6 - 1.6 * t, 0, 1) if i == 0 else 1)
        foam = B.sea & (np.abs(u) <= half)
        foot = B.sea & (u < -half) & (u >= -half - 1.0) & (near > 0.1)
        cx, cy = B.calm                                    # darker water behind the white head of the eagle looking out to sea
        show = show * (1 - 0.8 * (((XX - cx) / 7.5) ** 2 + ((YY - cy) / 3.6) ** 2 < 1))
        a = whole(np.full((N, N), 1.0) * show * (B.away < 52), 4)[..., None]
        im[foot] = (im * (1 - 0.5 * a) + colours('bc_haida_sea', np.full((N, N), 2.0)) * 0.5 * a)[foot]
        im[foam] = (im * (1 - a) + colours('bc_mist', np.where(u > 0.2, 9.4, 8.0)) * a)[foam]


# ---- gravel and agates

def gravel(T, P, seed=6):
    """Rounded stones, packed, growing toward us, each lit from the upper left with a dark gap below it."""
    rnd = np.random.RandomState(seed)
    top, size0, size1 = P['stones']
    pieces = []
    for _ in range(9000):
        y = top + (66 - top) * rnd.uniform() ** 0.85
        x = rnd.uniform(-3, 67)
        r = size0 + (size1 - size0) * (y - top) / (64 - top)
        r *= rnd.uniform(0.72, 1.18)
        if all(((x - a) / (r + c)) ** 2 + ((y - b) / (0.66 * (r + c))) ** 2 > 0.80 for a, b, c, *_ in pieces):
            pieces.append((x, y, r, rnd.uniform(-0.35, 0.35), rnd.randint(0, 10), rnd.uniform(-0.9, 0.9)))
    ragged = top + 1.6 * vn(XX, 0 * XX, 3.2, seed)
    T.put(YY >= ragged, 'bc_haida_slate', 1.4)
    kinds = ['slate', 'slate', 'slate', 'plum', 'plum', 'buff', 'buff', 'olive', 'olive', 'olive']
    for x, y, r, lean, kind, tone in sorted(pieces, key=lambda q: q[1]):
        dx, dy = XX - x, YY - y - lean * (XX - x) * 0.5
        u, v = dx / r, dy / (0.66 * r)
        on = (u ** 2 + v ** 2 <= 1.0) & (YY >= ragged)
        lit = -(0.45 * u + 0.9 * v)
        s = 4.2 + tone + 1.6 * (lit > 0.45) - 1.6 * (lit < -0.5)
        T.put(on, 'bc_haida_' + kinds[kind], whole(s))


# agates: p the pale rim, b the clear stone, h its lit heart, o the side away from the light
STONES = {
    'big': ['.ppb', 'phhb', 'bhho', 'boo.'],
    'long': ['.ppb', 'phho', 'boo.'],
    'round': ['.pp', 'phb', 'bho'],
    'flat': ['pph', 'bho'],
    'small': ['ph', 'bo'],
}
AGATE_STEP = dict(p=7.8, b=4.2, h=6.6, o=2.4)


def agates(im, P, levels):
    """Lay the agates; levels: each one's light, 0 (as it lies) to 1 (wet and shining)."""
    for (kind, hue, x, y), a in zip(P['agates'], levels):
        for j, row in enumerate(STONES[kind]):
            for i, ch in enumerate(row):
                if ch != '.' and 0 <= x + i < N and 0 <= y + j < N:
                    s = AGATE_STEP[ch] + a * dict(p=1.6, b=1.8, h=3.2, o=1.6)[ch]
                    im[y + j, x + i] = colours('bc_haida_' + hue, np.array(s))


# ---- the drift log

def trunk(T, a, b, ra, rb, seed):
    """A bleached trunk from a to b (column, row), ra and rb its half thickness: lit above, dark beneath, with long cracks."""
    (xa, ya), (xb, yb) = a, b
    ln = math.hypot(xb - xa, yb - ya)
    ux, uy = (xb - xa) / ln, (yb - ya) / ln
    s = (XX - xa) * ux + (YY - ya) * uy
    d = (YY - ya) * ux - (XX - xa) * uy
    r = ra + (rb - ra) * np.clip(s / ln, 0, 1)
    ragged = 1.6 * (vn(0 * XX, d, 1.2, seed) - 0.5)
    on = (s >= ragged) & (s <= ln) & (np.abs(d) <= r)
    v = d / r
    tone = np.interp(v, [-1, -0.45, 0.1, 0.5, 1], [9.2, 8.2, 6.4, 4.2, 2.0])
    grain = vn(s * 0.16, d * 1.1, 1.0, seed + 1)
    tone = tone - 2.4 * ((grain > 0.66) & (v > -0.6)) + 0.8 * (grain < 0.22)
    T.put(on, 'bc_haida_drift', whole(tone))
    end = on & (s < ragged + 1.4)
    T.put(end, 'bc_haida_drift', whole(5.4 - 2 * v))


def stroke(T, pts, r0, r1, lit, dark):
    """One root or limb along hand-placed points, r0 to r1 thick (half), lit on its upper left and dark on its lower right."""
    path = smooth_path(pts, 60)
    for i, (x, y) in enumerate(path):
        r = r0 + (r1 - r0) * i / 59
        near = (XX - x) ** 2 + (YY - y) ** 2 <= max(0.5, r) ** 2
        side = ((XX - x) * 0.6 + (YY - y) * 0.8) / max(0.6, r)
        T.put(near, 'bc_haida_drift', whole(lit + (dark - lit) * np.clip(side * 0.8 + 0.4, 0, 1)))


def drift_log(T, P):
    L = P['log']
    flare = L['flare']                                     # the torn root end: it flares out of the trunk in one piece, its grain
    on = inside(flare)                                     # fanning out into roots of unlike length, dark hollows between them
    x0, y0 = L['heart']
    ang, out = np.arctan2(YY - y0, XX - x0), np.hypot(XX - x0, YY - y0)
    groove = vn(ang * 5.2, 0 * XX, 1.0, 18)
    tone = np.interp(ang, [-1.2, -0.3, 0.1, 0.5, 1.2], [8.4, 7.4, 4.6, 3.4, 2.8]) + 4.0 * (groove - 0.5) + 1.2 * (vn(out * 0.3, ang * 9, 1.0, 19) - 0.5)
    T.put(on, 'bc_haida_drift', whole(np.clip(tone, 0.6, 9)))
    edge = on & ~np.roll(on, 1, 0)
    T.put(edge, 'bc_haida_drift', np.minimum(9, np.maximum(T.step, 3) + 1.8))
    T.put(on & ~np.roll(on, -1, 0), 'bc_haida_drift', 1.6)
    for (xa, ya), (xb, yb), dark in L['clefts']:           # deep clefts between the roots, each with a lit lip above it
        for x in range(xa, xb + 1):
            y = round(ya + (yb - ya) * (x - xa) / (xb - xa))
            if on[y, x]:
                T.dot(x, y, 'bc_haida_drift', dark)
                if on[y - 1, x]:
                    T.dot(x, y - 1, 'bc_haida_drift', max(T.step[y - 1, x], 7.0))
    trunk(T, *L['trunk'], seed=3)
    stroke(T, *L['stub'])


# ---- the eagles, drawn by hand: W white, w its shade, e eye, y bill, o the bill's hook and the feet, B brown, L its lit
# edge, D dark brown, K the darkest feathers, T the white tail, t its shade. All face left.
EAGLE = {
    'sea': ['..WWW....',
            'yyeWWw...',
            'o.WWWw...',
            '..WwWBD..',
            '.LBBBBDD.',
            '.LBBDBDD.',
            '.LBBDBBDK',
            '..BBBDBDK',
            '..BBBDDKK',
            '...Bo.TTt',
            '...oo..Tt'],
    'still': ['..WWW....',
              'yyeWWw...',
              'o.WWWw...',
              '.LwWwBD..',
              '.LBBBBDD.',
              '.LBBDBBD.',
              '..BBDBBDK',
              '..BBBDBDK',
              '...BBDDKK',
              '...Bo.TTt',
              '...oo..Tt'],
    'back': ['...WWW...',
             '..wWWeyy.',
             '..wWWW.o.',
             '.LwWwBD..',
             '.LBBBBDD.',
             '.LBBDBBD.',
             '..BBDBBDK',
             '..BBBDBDK',
             '...BBDDKK',
             '...Bo.TTt',
             '...oo..Tt'],
    'lift': ['...WWW.....',
             '..wWWeyy.K.',
             '..wWWW.oKDK',
             '..LwWwDDBDK',
             '.KLBBBBBDDK',
             'KDLBBDBDDK.',
             'KD.BBDBDDK.',
             '.K.BBBDDK..',
             '...BBDD....',
             '...Bo.TTt..',
             '...oo..Tt..'],
    'open': ['...WWW......KK.',
             '.yyeWWw...KKDK.',
             '.o.WWWw.KKDBDK.',
             '...WwWBDBBDBDK.',
             '.KDLBBBBBDBDDK.',
             '.KDLBBDBDBDDK..',
             'KDDLBBDDBDDK...',
             'KD.LBBDDDKK....',
             'K...BBDD.K.....',
             '....Bo.TTt.....',
             '....oo..Tt.....'],
}
# how far each pose's feet stand from its left edge
FEET = dict(sea=3, still=3, back=3, lift=3, open=4)
EAGLE_INK = dict(W='#FFFDF2', w='#C6CCD6', e='#1C1620', y='#FFC02C', o='#E08A1C', B='#58402F', L='#8A6444', D='#3E2B2A', K='#261C26',
                 T='#FFFDF2', t='#BAC2CE')


def eagle(im, pose, x, foot, flip=False):
    """Lay an eagle with its feet at column x, its last row on row `foot`; flip: facing right."""
    rows = EAGLE[pose]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in EAGLE_INK:
                q = x + (FEET[pose] - i if flip else i - FEET[pose]), foot - len(rows) + 1 + j
                if 0 <= q[0] < N and 0 <= q[1] < N:
                    im[q[1], q[0]] = rgb(EAGLE_INK[ch])


# ---- the plan, for the art version and the face

# the drift log as it lies in the art version; the face has it lower down
LOG = dict(
    trunk=((4, 47.6), (50, 39.4), 2.1, 3.2),
    under=[(5, 49), (30, 46), (48, 43), (63, 45), (62, 48), (40, 49), (12, 51.4)], heart=(45, 41.4),
    flare=[(44, 38.4), (49, 36.4), (51.6, 33.6), (52.4, 30.4), (54.6, 29.6), (55, 33), (57, 33.6), (60, 31.4), (62, 32), (60, 35.6), (58.6, 37),
           (63.6, 38), (63.6, 40), (59, 40.4), (60.6, 43.6), (62, 47), (59.6, 47), (56.4, 43.8), (55, 45), (54.4, 48.6), (52, 48.4), (50.6, 45), (44, 45.4)],
    clefts=[((50, 38), (57, 34), 3.0), ((49, 41), (60, 37), 1.4), ((51, 43), (59, 41), 2.0), ((54, 44), (60, 45), 1.2)],
    stub=([(35.4, 42), (37, 37.4), (39.6, 32.6)], 1.6, 1.0, 8.6, 3.6))


def lower(log, d):
    """The same log d rows further down."""
    def down(pts):
        return [(x, y + d) for x, y in pts]
    (a, b, ra, rb), (pts, *rest) = log['trunk'], log['stub']
    clefts = [((xa, round(ya + d)), (xb, round(yb + d)), dark) for (xa, ya), (xb, yb), dark in log['clefts']]
    return dict(clefts=clefts, trunk=(*down([a, b]), ra, rb), under=down(log['under']), heart=down([log['heart']])[0], flare=down(log['flare']), stub=(down(pts), *rest))


PLAN = {
    True: dict(
        ground=Ground(25, 3.0, 60),
        line=[(-24, 66), (-16, 58), (-7, 50), (4, 43), (17, 37), (31, 32.4), (43, 29.6), (50, 28.2), (51.6, 27.4), (46, 26.9), (34, 26.5), (20, 26.1)],
        sky=[(0, 0.6), (7, 2.0), (14, 4.0), (25, 6.2)], gold=(15, 12, 13, 1.7),
        banks=[(40, 6, 24, 4, 1.3), (8, 8, 16, 3, 1.0), (56, 13, 18, 3.4, 1.2)],
        ranks=[dict(line=[(15, 24), (22, 22.4), (32, 20.6), (42, 18.8), (54, 18.4), (64, 17.6)], foot=25, step=3.4, seed=5, rag=1.5),
               dict(line=[(37, 25), (42, 21.6), (48, 18.4), (54, 15), (59, 13), (64, 12)], foot=26, step=1.4, seed=9, rag=2.4)],
        mist=dict(puffs=[(19, 23.6, 13, 3.0), (32, 24.6, 10, 2.2), (47, 25, 11, 2.4), (60, 24, 11, 2.6), (54, 20.2, 19, 1.5)], strength=0.84, seed=3),
        stones=(49.0, 1.2, 3.7),
        agates=[('big', 'honey', 17, 57), ('long', 'rose', 33, 55), ('big', 'amber', 45, 59), ('round', 'honey', 54, 53), ('round', 'amber', 7, 53),
                ('flat', 'honey', 23, 52), ('small', 'amber', 40, 52), ('round', 'rose', 28, 60)],
        log=LOG,
        calm=(16, 33), tip=19, tide=[(50, 33), (51, 42), (53, 51), (55, 56), (58, 58.4), (61, 60), (64, 61)], tongue=60,
        eagles=((17, 42), (39, 32))),
    False: dict(
        ground=Ground(35, 2.3, 60),
        line=[(-24, 70), (-16, 63), (-7, 55.4), (4, 49), (17, 43.8), (31, 40.6), (43, 38.6), (50, 37.6), (51.6, 37.0), (46, 36.7), (34, 36.4), (20, 36.1)],
        sky=[(0, 0), (9, 1.0), (20, 2.8), (28, 4.8), (35, 6.2)], gold=(12, 29.6, 11, 1.4),
        banks=[(64, 10, 15, 3, 1.0), (0, 15, 13, 3, 0.9)],
        ranks=[dict(line=[(15, 34), (22, 33.2), (32, 32), (42, 31), (54, 30), (64, 29)], foot=35, step=3.4, seed=5, rag=1.2),
               dict(line=[(38, 35), (44, 33), (50, 31.2), (55, 28.6), (59, 25.4), (64, 23.4)], foot=36, step=1.4, seed=9, rag=1.8)],
        mist=dict(puffs=[(19, 33.8, 13, 2.6), (32, 34.8, 10, 2.0), (47, 35, 11, 2.2), (60, 34.4, 11, 2.4), (57, 31.4, 13, 1.3)], strength=0.84, seed=3),
        stones=(54.4, 1.2, 3.2),
        agates=[('big', 'honey', 16, 59), ('round', 'rose', 31, 58), ('big', 'amber', 43, 60), ('round', 'honey', 54, 58), ('round', 'amber', 6, 57),
                ('flat', 'honey', 24, 56), ('small', 'amber', 39, 56), ('flat', 'rose', 27, 62)],
        log=lower(LOG, 5.6), calm=(16, 39), tip=19, tide=[(54, 32), (55, 41), (57, 52), (59, 58), (61, 60), (64, 61)], tongue=62,
        eagles=((17, 48), (39, 38))),
}


# the story of the eagle on the stub: (from this pose on, its pose)
STORY = [(0, 'still'), (6, 'back'), (10, 'lift'), (12, 'open'), (17, 'lift'), (19, 'back'), (23, 'still')]


def reach(p):
    """How far up the gravel the sheet of water stands at pose p, 0..1: up slowly, a moment still, and back."""
    return float(ease((p - 3) / 11.0) if p < 16 else ease((29 - p) / 12.0))


_STILL = {}


def still(art):
    """The parts that never change: (the sky, the headland, the shore, the log), each as Tones, and the beach's measure."""
    if art not in _STILL:
        P = PLAN[art]
        B = Beach(P)
        S, H, T, L = Tones(), Tones(), Tones(), Tones()
        sky(S, P)
        for r in P['ranks']:
            headland(H, **r)
        hor = P['ground'].hor
        d = YY - hor
        gx, _, rx, _ = P['gold']
        sea = np.interp(d, [0, 1, 4, 10, 24], [7.0, 6.2, 5.2, 4.2, 3.2]) + 1.4 * (vn(XX * 0.13, YY, 1.0, 21) - 0.5)
        sea = sea + 1.8 * np.exp(-((XX - gx) / (0.8 * rx)) ** 2) * np.clip(1 - d / 9, 0, 1) * (vn(XX * 0.2, YY, 1.0, 22) > 0.45)
        T.put(B.sea | (YY == hor), 'bc_haida_sea', whole(np.clip(sea, 0, 10)))
        sand = 3.0 + 2.6 * ease((B.off - 1.5) / 7) + 1.0 * ease((B.away - 14) / 40) + 1.3 * (vn(XX * 0.22, YY, 1.6, 23) - 0.5)
        T.put(B.land, 'bc_haida_sand', whole(np.clip(sand, 0, 9)))
        wet = B.land & (B.off < 1.5 + 1.2 * vn(XX * 0.4, YY, 2, 24))
        T.put(wet, 'bc_haida_sea', whole(np.clip(5.6 + 1.2 * (vn(XX * 0.2, YY, 1.2, 25) - 0.5), 0, 9)))
        under = B.land & inside(P['log']['under'])           # the log's shade on the sand
        T.step[under] -= 2.2
        gravel(T, P)
        drift_log(L, P)
        _STILL[art] = S, H, T, L, B
    return _STILL[art]


def mist(im, P, p):
    """Sea mist along the headland: lumpy puffs, with one long swell of thicker mist passing along it in a loop."""
    M = P['mist']
    amount = np.zeros((N, N))
    for i, (cx, cy, rx, ry) in enumerate(M['puffs']):
        wob = 1 + 0.6 * (vn(XX, 0 * XX, 4.0, M['seed'] + i) - 0.5)
        r = np.sqrt(((XX - cx) / rx) ** 2 + ((YY - cy) / (ry * wob)) ** 2)
        amount = np.maximum(amount, np.clip(1.7 * (1 - r), 0, 1))
    swell = 0.78 + 0.36 * np.cos(2 * math.pi * (XX / 64 + p / BEATS))
    a = whole(np.clip(amount * M['strength'] * swell, 0, 0.84), 6)[..., None]
    im[:] = im * (1 - a) + colours('bc_haida_sky', np.full((N, N), 6.6)) * a


def sheet(im, P, B, p):
    """The thin sheet of water over the gravel at pose p; returns the mask of what it covers."""
    q = reach(p)
    far = np.interp(YY, *zip(*P['tide'])) + 2.4 * (vn(YY, 0 * YY, 2.7, 62) - 0.5)                  # how far along each row the water comes at its highest
    late = np.clip(1.2 * q - 0.2 * np.clip((P['tongue'] - YY) / 8, 0, 1) ** 2, 0, 1)
    front = np.round(-8 + (far + 8) * late)
    over = (B.land | (YY > 50)) & (YY >= P['tide'][0][0]) & (XX <= front)
    if q <= 0:
        return over & False
    a = np.where(XX > front - 4, 0.24, 0.38)
    line = vn(XX * 0.16 + 0.1 * YY, YY + 0.15 * XX, 1.15, 64) > 0.70
    tone = np.where(line, 8.6, 6.0)
    a = np.where(line, 0.62, a)
    mix = colours('bc_haida_sea', tone)
    im[over] = (im * (1 - a[..., None]) + mix * a[..., None])[over]
    dry = ~over & (YY >= P['tide'][0][0])
    lip = over & (np.roll(dry, -1, 1) | np.roll(dry, 1, 0) | np.roll(dry, -1, 0)) & (XX < N - 1) & (YY < N - 1)
    im[lip] = colours('bc_mist', np.select([vn(XX, YY, 2.2, 66) > 0.45, vn(XX, YY, 2.2, 66) > 0.22], [9.4, 7.4], 5.4) if p < 17 else np.full((N, N), 5.4))[lip]
    return over


def levels(P, B):
    """The light of each agate at every pose: it rises when the water reaches it and fades slowly after the water has left."""
    out = np.zeros((BEATS, len(P['agates'])))
    for j, (_, _, x, y) in enumerate(P['agates']):
        wet = np.array([sheet(np.zeros((N, N, 3)), P, B, p)[y + 1, x + 1] for p in range(BEATS)])
        if wet.any():
            first, last = np.flatnonzero(wet)[[0, -1]]
            for p in range(BEATS):
                out[p, j] = whole(min(ease((p - first + 1) / 3), ease((last + 5 - p) / 5)), 4)
    return out


_GLOW = {}


def frame_at(p, art):
    P = PLAN[art]
    S, H, T, L, B = still(art)
    if art not in _GLOW:
        _GLOW[art] = levels(P, B)
    im = np.zeros((N, N, 3))
    S.lay(im)
    H.lay(im)
    T.lay(im)
    surf(im, B, p)
    mist(im, P, p)
    sheet(im, P, B, p)
    agates(im, P, _GLOW[art][p])
    L.lay(im)
    (ax, ay), (bx, by) = P['eagles']
    eagle(im, 'sea', ax, ay)
    eagle(im, [v for q, v in STORY if q <= p][-1], bx, by, True)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'shore')


if __name__ == '__main__':
    skies = {'cloud': [(y, pk.shade('bc_haida_sky', s)) for y, s in PLAN[False]['sky']]}
    keep = set(EAGLE_INK.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
