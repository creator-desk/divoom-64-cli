"""Northern Nights: a houseboat tied to a granite island under a faint aurora, with a campfire on the rock. Minnesota series.

The picture: a clear night at the end of August in the lake country by the Canadian border. The houseboat lies side on in the still lake, all its windows lit, its bow to the right and one slack line ashore. The island is low rounded shelves of pink-grey granite, black pines and two small birches behind; on the near shelf two friends sit at a fire that lights the rock. One quiet green arc with a hint of rose stands over the pines and comes back in the water as broken teal bands.

Scale: in the art version the boat is 43 px long for 14 m (3 px to the metre), on the face 38 px. The friends sit nearer to us, ten rows further down the panel, at 5 px to the metre: 7 px seated, where a standing adult would be 9.

The story, one a loop: the fire burns low, the friend on the left lays a billet of wood on it, a few sparks fly and it climbs again; the other lifts a mug. One window goes softly dark, somebody walks past the next one and back, and it lights again. The aurora fades a little and returns. The boat and its line never move; only the light in the water sways a pixel.

The face: plain night sky for the clock and date; the aurora climbs the left edge and runs low over the far shore, and nothing moves at columns 10 to 54 above row 28.

Helpers to copy: veil and heavens (a faint aurora over a blue sky), houseboat, ledge with fire_light (granite under firelight), pine with TIP, FLAMES with BURN and HEAT, friend, lake and gleams."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'voyageurs-houseboat-aurora'
FRAMES, SPEED = 48, 200
META = {"title": "Northern Nights", "category": "nature",
        "description": "A lit houseboat lies tied to a granite island in northern Minnesota, friends round a campfire on the rock, black pines and a faint aurora mirrored in the lake. #minnesota #aurora #pixelart"}
TEXT_LIGHT = ('#FFFAEC', '#FFC2DC')          # the series' pair for night: a clock in birch white, a date in fair-light pink

# ramps: shadow .. full light, 11 steps (0-10). These are the series' own, copied from the opener.
pk.register_ramps({
    # pine and spruce, dark and lit: blue ink (0-1), deep pine (2-3), pine (4-5), lit green (6-7), gold green (8-10)
    'mn_pine': pk.make_ramp(['#0C2440', '#124642', '#24693E', '#4F943E', '#9CC252', '#E8E88C']),
    # porch boards, docks, logs: plum (0-1), brown (2-3), pine wood (4-5), honey (6-7), pale (8-10)
    'mn_wood': pk.make_ramp(['#2A1C3C', '#5C3C46', '#966648', '#CC9658', '#F2C884', '#FFEEC6']),
    # lamps, lit windows, what stands in lamplight: night violet (0-1), plum (2-3), russet (4-5), amber (6-7), honey (8), cream (9-10)
    'mn_lamp': pk.make_ramp(['#1C2058', '#55305E', '#B0584A', '#F8A040', '#FFD878', '#FFF9DC']),
    # flame and coals: dark red (0-1), red (2-3), orange (4-6), gold (7-8), white gold (9-10)
    'mn_flame': pk.make_ramp(['#48143C', '#A42A34', '#F05A28', '#FF9A30', '#FFD65C', '#FFFACC']),
    # birch bark: slate marks (0-1), blue grey shade (2-4), pale grey (5-6), birch white (7-8), white (9-10)
    'mn_birch': pk.make_ramp(['#2C3450', '#6A7A9E', '#A6B4CC', '#DCE0E2', '#FBF4E4', '#FFFFF6']),
    # birch and aspen leaf: deep green (0-1), green (2-3), fresh green (4-5), yellow green (6-7), first gold (8-10)
    'mn_birch_leaf': pk.make_ramp(['#164A44', '#2E7844', '#62A842', '#A8CC48', '#F0D858', '#FFF2A8']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'mn_skin': pk.make_ramp(['#381A2E', '#6E3C34', '#A66A46', '#D69A6A', '#F4C69C', '#FFEAD6']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'mn_hair': pk.make_ramp(['#0C0A20', '#26182E', '#4E3038', '#805444', '#B8865E', '#E8C294']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'mn_red_cloth': pk.make_ramp(['#3C1240', '#8A1E40', '#D03C3C', '#F46A4E', '#FFA884', '#FFE2CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'mn_blue_cloth': pk.make_ramp(['#121C4C', '#25447E', '#4474AE', '#7CA8D4', '#BAD6EC', '#F8F8F2']),
    # fair-light teal: ink blue (0-1), deep teal (2-3), teal (4-5), bright teal (6-7), pale (8-10)
    'mn_teal': pk.make_ramp(['#101C50', '#14587C', '#1CA0A4', '#4CDCC8', '#AAF6E0', '#F4FFF8']),
    # roofs, iron, boots, tyres: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'mn_iron': pk.make_ramp(['#0A0E28', '#1E2A46', '#3C4C68', '#70829A', '#B2BEC8', '#F2EEE0']),
    # canvas packs, tents, hats of straw: violet brown (0-1), brown (2-3), tan (4-5), canvas (6-7), cream (8-10)
    'mn_canvas': pk.make_ramp(['#46345A', '#7E5E60', '#B8906A', '#E4C084', '#FBE4B0', '#FFFAE0']),
    # water at night under an aurora: ink (0-1), teal navy (2-3), deep teal (4-5), soft green (6-7), pale green (8-10)
    'mn_aurora_water': pk.make_ramp(['#070F2E', '#0E2E50', '#16566A', '#2E9080', '#84D2A0', '#E4FCD6']),
    # ---- this design's
    # clear night sky with a little blue left in it: ink blue (0-1), deep blue (2-4), blue (5-6), pale (8-10)
    'mn_voyageurs_sky': pk.make_ramp(['#0A1440', '#122663', '#1D4188', '#3468AC', '#78A4CC', '#FFF8E6']),
    # still lake at night: blue black (0-1), ink blue (2-3), deep blue (4-5), slate (6-7), pale (8-10)
    'mn_voyageurs_water': pk.make_ramp(['#060A24', '#0B1740', '#14306A', '#285A90', '#5C9AB4', '#C8E8D8']),
    # lamplight and firelight in that water: blue black (0-1), plum (2-3), russet (4-5), amber (6-7), cream (9-10)
    'mn_voyageurs_gleam': pk.make_ramp(['#0B1740', '#3E2A58', '#9A4C50', '#E88C44', '#FFC868', '#FFF0B8']),
    # granite from night shade into firelight: blue violet (0-2), mauve (3-4), pink (5-6), amber pink (7-8), pale gold (9-10)
    'mn_voyageurs_rock': pk.make_ramp(['#151C46', '#333764', '#625478', '#A8707C', '#EAA078', '#FFDCA0']),
    # the boat's cream paint at night: ink violet (0-1), slate blue (2-3), lilac grey (4-5), warm white (7-8), lamplit cream (9-10)
    'mn_voyageurs_paint': pk.make_ramp(['#141A42', '#3C4A7C', '#7886AC', '#B8BCC8', '#EEDCC0', '#FFF2CC']),
})
FINE = ('mn_voyageurs_sky',)          # ramps laid in quarter steps; the others in half steps
GREEN, ROSE = rgb('#58C894'), rgb('#B87CB4')          # the aurora's two colours, laid thinly over the sky's own blue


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
SUN = (-0.62, -0.78)                  # toward the sun on the panel (right, down): a late-August morning, high on the left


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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


# ---- the aurora and the sky

def veil(hem, tall, much, p, seed):
    """One faint, low arc of northern light at the pose p. hem: its lower edge as hand-laid (column, row) points; tall: the rows it reaches up; much: its strength. Soft on both sides, with a few broad rays;
    a slow wave of brightness walks along it once a loop. Returns the green and the rose light at each pixel, 0 to about 1; both are strongest at pose 0."""
    low = np.interp(XX, *zip(*hem))
    up = (low - YY) / (tall * (0.75 + 0.5 * vn(XX, 0 * XX, 7.0, seed)))
    ray = 0.80 + 0.40 * (vn(XX, 0 * XX, 2.6, seed + 1) - 0.5) + 0.35 * (vn(XX, 0 * XX, 9.0, seed + 2) - 0.5)
    phase = 2 * math.pi * p / BEATS
    walk = 1 + 0.16 * (np.cos(XX / 9.0 - phase) - np.cos(XX / 9.0))
    level = 0.80 + 0.20 * math.cos(phase)
    green = np.where(up < 0, np.clip(1 + up * tall / 2.4, 0, 1), np.exp(-1.9 * np.clip(up, 0, 9)) * np.clip(1.5 - up, 0, 1) ** 0.5)
    rose = np.exp(-((up - 0.95) / 0.42) ** 2)
    return much * ray * walk * level * green, 0.55 * much * ray * walk * level * rose


def heavens(P, p):
    """The sky as a picture, and the aurora's green light in it: a clear night blue, lighter toward the horizon, and the aurora over it in thin steps, its colour never more than half of any pixel. Where the plan says so (the face's clock), it keeps still and plain."""
    step = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    im = colours('mn_voyageurs_sky', whole(step, 4))
    g, r = np.zeros((N, N)), np.zeros((N, N))
    for hem, tall, much, seed in P['veils']:
        a, b = veil(hem, tall, much, p, seed)
        g, r = g + a, r + b
    if P['clear']:
        x0, x1, y0 = P['clear']
        keep = np.maximum(ease((np.maximum(x0 - XX, XX - x1)) / 5.0), ease((YY - y0) / 4.0))
        g, r = g * keep, r * keep
    g, r = whole(np.clip(g, 0, 0.6), 16)[..., None], whole(np.clip(r, 0, 0.3), 16)[..., None]
    im = im * (1 - r) + np.array(ROSE, float) * r
    return im * (1 - g) + np.array(GREEN, float) * g, g[..., 0]


def stars(T, P):
    for x, y, s in P['stars']:
        T.dot(x, y, 'mn_voyageurs_sky', s)


def shore(T, P):
    """The far shore: one low dark line of forest, its crest in hand-laid steps of unlike width."""
    at = [c for c, _ in P['far']]
    top = np.array([r for _, r in P['far']], float)[np.clip(np.searchsorted(at, XX, side='right') - 1, 0, len(at) - 1)]
    T.put((YY >= top) & (YY <= P['horizon']), 'mn_pine', 0.5)


# ---- the houseboat

def houseboat(T, B, p=0):
    """The houseboat side on, its bow to the right, on its waterline row B['water']. From the water up: a dark waterline, a pale foot and a teal band of hull, the deck's edge, the cabin's wall with a band of windows and one door, the flat roof that runs out over
    the open bow, and the roof deck's thin rail. Each of these lies on one row for the whole length. B: left, right, the cabin's first and last column, wall (its rows), windows (first column, width), door (column), posts."""
    x0, x1, c0, c1, w = B['left'], B['right'], *B['cabin'], B['water']
    paint, iron = 'mn_voyageurs_paint', 'mn_iron'

    def row(y, a, b, name, step):
        T.put((YY == y) & (XX >= a) & (XX <= b), name, step)
    row(w, x0 + 1, x1 - 2, iron, 0.2)                              # the waterline
    row(w - 1, x0 + 1, x1, paint, 3.2)                             # the hull: a pale foot and a teal band, the nose rising at the bow
    row(w - 2, x0, x1 + 1, 'mn_teal', 2.8)
    row(w - 2, x1 - 2, x1 + 1, 'mn_teal', 4.4)
    row(w - 1, x1 - 4, x1, paint, 5.0)
    row(w - 3, x0, x1 + 1, paint, 7.0)                             # the deck's edge
    for y in range(3):                                            # the outboard motor at the stern
        row(w - 1 - y, x0 - 2 + (y == 2), x0 - 1, iron, 2.0 + 1.6 * (y == 2))
    top = w - 4 - B['wall']                                       # the roof's row
    for y in range(top + 1, w - 3):
        row(y, c0, c1, paint, 3.4 if y == top + 1 else 5.6)
        row(y, c0, c0, paint, 4.4)
    row(w - 4, c0, c1, paint, 4.2)
    for i, (x, wide) in enumerate(B['windows']):
        lit = glow_of(i, p)
        for y in range(3):
            for c in range(wide):
                T.dot(x + c, top + 2 + y, 'mn_lamp', (8.6 if y == 1 else 7.8 if y else 7.0) * lit + 1.6 * (1 - lit))
        who = PASSING.get(p)
        if who and who[0] == i:                                   # someone walks past inside
            for y in range(1, 3):
                T.dot(x + who[1], top + 2 + y, 'mn_lamp', 3.6)
    d = B['door']
    for y in range(top + 2, w - 3):
        T.dot(d, y, 'mn_teal', 2.4)
        T.dot(d + 1, y, 'mn_teal', 3.2)
    T.dot(d + 1, top + 3, 'mn_lamp', 7.0)
    for x in B['posts']:                                          # the open bow under the roof: a warm lamp on the deck, two posts
        for y in range(top + 1, w - 3):
            T.dot(x, y, paint, 5.4)
    row(w - 3, c1 + 1, x1 + 1, paint, 8.8)
    for c, step in ((c1, 8.2), (c1 - 1, 7.0)):
        T.put((XX == c) & (YY > top) & (YY < w - 3), paint, step)
    T.dot(c1 + 3, top + 1, 'mn_lamp', 9.0)
    row(top, x0, x1, paint, 8.0)
    row(top - 3, x0, B['rail'][-1], paint, 6.2)                    # the rail: a top bar and its posts, nothing between
    for x in B['rail']:
        for y in (top - 2, top - 1):
            T.dot(x, y, paint, 4.6)


def glow_of(i, p):
    """How bright the window i is at the pose p, 0 to 1: one lamp goes softly out and comes on again."""
    if i != DIM:
        return 1.0
    return float(np.interp(p, [0, 7, 11, 21, 25, 32], [1, 1, 0, 0, 1, 1]))

DIM = 1                                                           # the window whose lamp goes out
PASSING = {12: (2, 0), 13: (2, 1), 14: (2, 2), 15: (2, 3), 18: (2, 3), 19: (2, 2), 20: (2, 1), 21: (2, 0)}


# ---- the island

def fire_light(P, p):
    """The steps the fire adds at each place on the rock: a pool wider than deep, its edge rough, that sinks and rises with the flames."""
    x, y = P['fire']
    d = np.hypot((XX - x) / P['reach'], (YY - y + 1) / (0.46 * P['reach'])) + 0.20 * (vn(XX, YY, 3.0, 8) - 0.5)
    return whole((4.2 + 2.2 * HEAT[p]) * np.exp(-(d * 1.2) ** 2), 2)


def ledge(T, top, edge, foot, light, step=2.0, seed=2):
    """One low shelf of granite between three hand-laid (column, row) lines: its flat top from `top` down to `edge`, then its rounded front down to `foot`. The top takes the fire's light, the front a third of it."""
    a, b, c = (np.interp(XX, *zip(*q), left=99, right=99) for q in (top, edge, foot))
    on = (YY >= np.round(a)) & (YY <= np.round(c))
    flat = YY <= np.round(b)
    n = vn(XX / 2.2, YY * 1.2, 1.6, seed)
    s = np.where(flat, step + light, step - 1.1 + 0.34 * light) + np.where(flat & (YY == np.round(b)), 0.8, 0) + 0.5 * (n > 0.72) - 0.6 * (n < 0.26)
    T.put(on, 'mn_voyageurs_rock', np.clip(whole(s, 1), 0, 9))


def cracks(T, P):
    for pts in P['cracks']:
        for x, y in along(pts, 8):
            x, y = math.floor(x + 0.5), math.floor(y + 0.5)
            if 0 <= x < N and 0 <= y < N and T.name[y, x] == T.index('mn_voyageurs_rock'):
                T.step[y, x] = max(0.4, T.step[y, x] - 2)

# a northern pine, by hand: each bough (share of the height, side, length as a share of the height, its droop in rows)
PINES = [((0.95, 1, 0.05, 0), (0.89, -1, 0.08, 0), (0.82, 1, 0.13, 0), (0.74, 1, 0.20, 1), (0.67, -1, 0.17, 0), (0.56, 1, 0.16, 1), (0.50, -1, 0.25, 1), (0.38, 1, 0.22, 1), (0.30, -1, 0.15, 1)),
         ((0.95, 1, 0.05, 0), (0.89, -1, 0.07, 0), (0.80, 1, 0.14, 0), (0.76, -1, 0.12, 0), (0.70, -1, 0.22, 1), (0.62, 1, 0.13, 0), (0.51, 1, 0.24, 1), (0.45, -1, 0.15, 1), (0.31, -1, 0.21, 1)),
         ((0.95, -1, 0.06, 0), (0.86, 1, 0.16, 0), (0.78, -1, 0.11, 0), (0.66, -1, 0.24, 1), (0.60, 1, 0.20, 0), (0.46, 1, 0.14, 1), (0.40, -1, 0.20, 1))]

# the top of a tall pine, by hand: narrow, uneven, no level bar across the stem
TIP = ['...k..', '...k..', '..kk..', '...kk.', '..kkk.', '.kkk..', '..kkkk', '.kkkk.']


def pine(T, x, foot, tall, lean, kind, flip=1, step=0.1):
    """A black pine against the sky: a thin stem that leans, ragged flat boughs on alternate sides with sky between them."""
    def stem(h):
        return x + lean * h ** 1.4
    for j in range(tall + 1):
        h = j / tall
        for c in range(2 if tall > 24 and h < 0.45 else 1):
            T.dot(math.floor(stem(h) + c + 0.5), foot - j, 'mn_pine', step)
    for k, (h, side, long, droop) in enumerate(PINES[kind]):
        if tall > 20 and h > 1 - 7 / tall:
            continue
        r = max(1.6, 0.64 * long * tall)
        cx, cy = stem(h) + side * flip * r * 0.62, foot - h * tall + 0.5 * droop
        u, v = (XX - cx) / r, (YY - cy - 0.16 * np.abs(XX - stem(h))) / max(0.9, 0.036 * tall)
        T.put(u ** 2 + v ** 2 + 0.75 * (vn(XX, YY, 1.4, 5 + 3 * k + kind) - 0.5) < 1, 'mn_pine', step)
    if tall > 20:
        T.sprite(TIP, math.floor(stem(1) + 0.5) - (3 if flip > 0 else 2), foot - tall + len(TIP) - 1, dict(k=('mn_pine', step)), flip=flip < 0)


def birch(T, x, foot, tall, lean, light):
    """A small birch at the edge of the firelight: a thin white stem, two or three dark marks along it, small loose clumps of leaves on alternate sides of its upper half."""
    for k, (h, dx, r) in enumerate(((1.0, 0.2, 1.5), (0.82, 1.5, 1.5), (0.66, -1.5, 1.4))):
        cx, cy = x + lean * h + dx, foot - h * tall
        n = vn(XX, YY, 1.2, 4 + x + k)
        T.put(np.hypot(XX - cx, YY - cy) / r + 0.8 * (n - 0.5) < 0.95, 'mn_birch_leaf', whole(0.2 + 0.9 * (n > 0.5) + 0.2 * light, 2))
    for j in range(tall - 1):
        T.dot(x + lean * j / tall, foot - j, 'mn_birch', 1.6 if (j * 5 + x) % 7 == 2 else 3.6 + light - 2.6 * j / tall)


# ---- the fire and the people round it

# the flames by hand, from low to high: r and o their edges, y and w the heart; every one stands on the same two logs
FLAMES = {
    'low': ['..o....', '.oyor..'],
    'low2': ['....r..', '.ooyo..'],
    'mid': ['...r...', '..oo...', '..oyo..', '.oywyr.'],
    'mid2': ['....r..', '..roo..', '.royo..', '.oywyo.'],
    'high': ['..r....', '..oo...', '..oyor.', '.oyyoo.', '.oywyo.', 'royWyor'],
    'high2': ['....r..', '...oo..', '.royo..', '.ooyyo.', '.oywyo.', 'roywyor'],
    'top': ['...r...', '...o...', '..oo.r.', '..oyoo.', '.royyo.', '.oywyo.', 'royWyor'],
}
LOGS = ['.......', '.KkkKk.', 'skKkkSs', '.sSS.ss']
# which flames burn at each pose: each is held for two poses, and the fire sinks from pose 4 to 13 and climbs again from 15
BURN = ['top', 'top', 'high', 'high', 'high2', 'high2', 'mid', 'mid', 'mid2', 'mid2', 'low', 'low', 'low2', 'low2', 'low', 'low', 'mid2', 'mid2', 'mid', 'mid', 'high2', 'high2', 'high', 'high', 'top', 'top', 'high2', 'high2', 'high', 'high', 'high2', 'high2']
HEAT = np.interp(np.arange(32), [0, 3, 12, 15, 24, 31], [1, 1, 0, 0, 1, 1])


def fire(T, P, p):
    x, y = P['fire']
    T.sprite(LOGS, x - 3, y + 2, dict(k=('mn_flame', 1.0), K=('mn_flame', 3.0 + HEAT[p]), s=('mn_voyageurs_rock', 3.0), S=('mn_voyageurs_rock', 6.6 + HEAT[p])))
    T.sprite(FLAMES[BURN[p]], x - 3, y, dict(r=('mn_flame', 3.4), o=('mn_flame', 5.4), y=('mn_flame', 7.6), w=('mn_flame', 9.0), W=('mn_flame', 9.8)))
    for t, dx, dy in SPARKS:
        if p == t:
            T.dot(x + dx, y - dy, 'mn_flame', 7.4 - 0.22 * dy)

SPARKS = [(14, 1, 4), (15, 2, 6), (16, 2, 9), (17, 4, 12), (15, -1, 5), (16, -2, 8), (17, -2, 11), (18, -4, 14), (18, 5, 15), (17, 1, 7), (18, 1, 10)]

# two friends seated on logs; as drawn they face right, the fire in front of them. The letters: h hair, s skin, S skin in firelight, c and C the jacket and its lit edge, t and T the legs, u boots, l the log, m a mug, w a billet of wood
SIT = {
    'rest': ['.hhh..', '.hsS..', '..sS..', '.ccC..', 'cccCsS', 'cttttT', 'lll.tU'],
    'mug': ['.hhh..', '.hsS..', '..sSmm', '.ccCmm', 'cccC..', 'cttttT', 'lll.tU'],
    'reach': ['..hhh...', '..hsS...', '...sS...', '.cccCSww', 'cccCCS..', 'cttttT..', 'lll.tU..'],
    'back': ['..hhh...', '..hsS...', '...sS...', '.cccC...', 'cccCCS..', 'cttttT..', 'lll.tU..'],
    'put': ['.........', '...hhh...', '...hsS...', '.cccsS...', 'ccccCCSww', 'cttttT...', 'lll.tU...'],
}


def friend(T, who, pose, x, foot, p, flip=False):
    """One of the people, 7 rows from hair to boots when seated (about 1.35 m)."""
    rows = SIT[pose]
    wide = max(len(r) for r in rows)
    ink = dict(FOLK[who], l=('mn_wood', 1.6), m=('mn_birch', 4.4), w=('mn_wood', 7.4))
    f = 1.2 * HEAT[p] - 1.2
    ink = {k: (n, s + (f if k in 'SCTU' else 0)) for k, (n, s) in ink.items()}
    T.sprite([r.ljust(wide, '.') for r in rows], x - (wide - 6 if flip else 0), foot, ink, flip=flip)

FOLK = {
    'anna': dict(h=('mn_hair', 5.0), s=('mn_skin', 5.0), S=('mn_skin', 8.0), c=('mn_red_cloth', 2.8), C=('mn_red_cloth', 6.0), t=('mn_blue_cloth', 1.6), T=('mn_blue_cloth', 4.6), u=('mn_iron', 0.6), U=('mn_iron', 4.0)),
    'sam': dict(h=('mn_hair', 1.6), s=('mn_skin', 2.8), S=('mn_skin', 5.4), c=('mn_teal', 2.4), C=('mn_teal', 5.4), t=('mn_wood', 2.4), T=('mn_wood', 5.4), u=('mn_iron', 0.6), U=('mn_iron', 4.0)),
}
# who does what: the friend on the left lays a log on at pose 12, the one on the right lifts a mug at pose 24
PUTS = {10: 'reach', 11: 'reach', 12: 'put', 13: 'put', 14: 'back'}


# ---- the still lake

def lake(T, P, p, green):
    """The lake below the horizon: blue black, deeper toward us, with the light of the sky near the far shore. The aurora stands in it upside down about the horizon, as paler broken bands on every second row. green: the aurora's light in the sky."""
    hz = P['horizon']
    sway = np.round(0.9 * np.sin(2 * math.pi * p / BEATS + YY // 2 * 1.9)).astype(int)
    u = np.clip((YY - hz) / (N - hz), 0, 1)
    n = vn((XX + sway) / 7.0, YY * 1.1, 1.0, 4)
    on = YY > hz
    T.put(on, 'mn_voyageurs_water', whole(4.0 - 2.4 * u + 0.5 * (n > 0.7) - 0.5 * (n < 0.24), 2))
    src = np.clip(2 * hz + 1 - YY, 0, N - 1).astype(int)
    soft = np.stack([np.convolve(np.pad(r, 2, mode='edge'), np.ones(5) / 5, mode='valid') for r in green])
    g = soft[src, np.clip(XX.astype(int) + sway, 0, N - 1)]
    piece = vn((XX + sway) / 6.0, YY * 1.7, 1.0, 9)
    main = (YY - hz).astype(int) % 2 == 0
    B = P['boat']
    g = np.where((YY < B['water']) & (XX > B['left']) & (XX < B['right'] + 2), 0, g)          # plain water behind the open bow, or its post and a level light make a cross
    T.put(on & main & (g > 0.10) & (piece > 0.30), 'mn_aurora_water', whole(np.clip(2.2 + 8.0 * g, 0, 6.6), 2))
    T.put(on & ~main & (g > 0.16) & (piece > 0.62), 'mn_aurora_water', whole(np.clip(1.6 + 5.0 * g, 0, 4.4), 2))


def gleams(T, P, p):
    """Hull and lamps in the water under the boat, then the fire's light at the rock's foot: level pieces on every second row, laid by hand, swaying a pixel in pairs of rows."""
    B = P['boat']
    w, x0, x1 = B['water'], B['left'], B['right']
    for j in range(1, 11):
        a = x0 + 1 + int(3 * _hash(float(j), 1.0, 3)) * (j > 2)
        b = x1 - 1 - int(4 * _hash(float(j), 2.0, 3)) * (j > 2)
        on = (YY == w + j) & (XX >= a) & (XX <= b) & (vn(XX / 5.0, YY * 1.7, 1.0, 12) > 0.04 + 0.075 * j)
        T.put(on, 'mn_voyageurs_water', 0.6)
    for i, (x, wide) in enumerate(B['windows']):
        lit = glow_of(i, p)
        for j in range(2, P['deep'], 4 if wide < 4 else 2):
            k = int(_hash(float(j), float(x), 6) * 3)
            at = x + (k - 1) * (j > 2) + int(round(0.7 * math.sin(2 * math.pi * p / BEATS + j // 2 * 1.9)))
            long = max(1, wide - (j in (2, 8)) - (j > 6) - (j > 8) - (j > 10))
            s = 6.8 - 0.30 * max(0, j - 4)
            for c in range(long):
                if lit > 0.05:
                    T.dot(at + c, w + j, 'mn_voyageurs_gleam', 1 + (s - 1) * lit - 0.8 * (c == long - 1))
    for y, a, b, s in P['shine']:
        sh = int(round(0.7 * math.sin(2 * math.pi * p / BEATS + y // 2 * 1.9)))
        for x in range(a, b + 1):
            if x + sh < N:
                if T.name[y, x + sh] in (T.index('mn_voyageurs_water'), T.index('mn_aurora_water')):
                    T.dot(x + sh, y, 'mn_voyageurs_gleam', s - 2.4 * (1 - HEAT[p]) - 0.8 * (x in (a, b)))


# ---- the two versions

def lower(P, d, **other):
    """The plan P with everything but the sky `d` rows further down, and `other` entries in place of its own."""
    def line(q):
        return tuple((x, y + d) for x, y in q)
    Q = dict(P, horizon=P['horizon'] + d, rope=line(P['rope']), cracks=tuple(map(line, P['cracks'])), fire=line([P['fire']])[0], left=line([P['left']])[0], right=line([P['right']])[0],
             ledges=tuple((line(i), line(j), line(k), s) for i, j, k, s in P['ledges']), shine=tuple((y + d, i, j, s) for y, i, j, s in P['shine'] if y + d < N))
    return dict(Q, **other)


PLAN = {
    True: dict(
        sky=[(0, 2.4), (12, 3.5), (24, 5.0), (34, 6.6)], horizon=33, clear=None,
        veils=((((0, 22), (14, 16), (32, 13), (48, 14), (63, 19)), 12, 0.60, 3), (((0, 28), (20, 25), (44, 25), (63, 28)), 6, 0.20, 8)),
        stars=((4, 4, 8.6), (13, 8, 6.8), (21, 2, 9.4), (27, 20, 6.8), (7, 25, 7.4), (35, 5, 8.0), (44, 1, 6.6), (17, 20, 8.2), (2, 14, 7.0), (61, 3, 7.4), (41, 21, 8.8)),
        far=((0, 31), (5, 30), (9, 31), (16, 32), (24, 31), (31, 32), (38, 31), (43, 30)),
        boat=dict(left=2, right=44, cabin=(6, 35), wall=7, water=43, windows=((8, 5), (15, 3), (23, 3), (28, 6)), door=19, posts=(42,), rail=(2, 9, 16, 23, 30, 37, 44)),
        rope=((46, 41), (47, 42), (49, 42), (51, 41)), deep=13,
        pines=((51, 41, 14, -1, 2, 1), (62, 40, 21, 1, 1, 1), (53, 40, 24, 1, 0, 1), (59, 41, 35, -1.5, 1, -1), (56, 41, 18, -1, 2, -1)), birches=((58, 45, 8, 0), (61, 47, 12, 1)),
        ledges=((((46, 45), (49, 42), (55, 40), (63, 39)), ((46, 45), (51, 45), (63, 45)), ((46, 46), (63, 49)), 2.2),
                (((36, 53), (41, 49), (50, 46), (63, 45)), ((36, 53), (46, 54), (63, 54)), ((36, 54), (46, 57), (63, 58)), 2.4),
                (((29, 57), (36, 55), (44, 55), (54, 55), (63, 56)), ((29, 57), (40, 57), (63, 58)), ((29, 58), (42, 59), (63, 60)), 2.0)),
        cracks=(((46, 48), (44, 51), (45, 54)), ((58, 55), (56, 58)), ((37, 56), (38, 58))),
        fire=(50, 52), reach=15.0, left=(41, 53), right=(55, 53),
        shine=((54, 33, 34, 5.0), (56, 29, 32, 5.6), (58, 25, 27, 5.0), (60, 45, 55, 6.4), (62, 48, 54, 5.6), (63, 45, 47, 4.0)),
    ),
}
PLAN[False] = lower(
    PLAN[True], 5, clear=(10, 54, 28), sky=[(0, 2.2), (8, 2.8), (22, 4.4), (30, 5.6), (39, 6.6)],
    veils=((((0, 13), (3, 21), (7, 28), (12, 32), (26, 34), (48, 34), (63, 31)), 13, 0.62, 3),),
    stars=((3, 4, 8.6), (9, 10, 6.8), (21, 1, 8.6), (14, 26, 7.2), (36, 2, 6.8), (50, 4, 9.4), (12, 17, 6.4), (61, 5, 7.4), (49, 16, 7.4), (40, 29, 7.0)),
    far=((0, 36), (5, 35), (9, 36), (16, 37), (24, 36), (31, 37), (38, 36), (43, 35)),
    boat=dict(left=3, right=40, cabin=(7, 32), wall=7, water=48, windows=((9, 4), (15, 3), (22, 3), (27, 4)), door=19, posts=(38,), rail=(3, 9, 15, 21, 27, 33, 39)),
    rope=((42, 46), (43, 47), (47, 47), (49, 46)), deep=13,
    pines=((51, 46, 14, -1, 2, 1), (62, 45, 24, 1, 1, 1), (53, 45, 21, 1, 0, 1), (59, 46, 37, -1, 1, -1), (56, 46, 17, -1, 2, -1)), birches=((58, 50, 8, 0), (61, 52, 12, 1)))


def scene(art, p=0):
    """One pose: the sky as a picture, then everything that stands over the water as Tones, then the lake."""
    P = PLAN[art]
    im, green = heavens(P, p)
    S = Tones()
    stars(S, P)
    shore(S, P)
    S.lay(im)
    T = Tones()
    lake(T, P, p, green)
    gleams(T, P, p)
    houseboat(T, P['boat'], p)
    light = fire_light(P, p)
    for x, foot, tall, lean, kind, flip in P['pines']:
        pine(T, x, foot, tall, lean, kind, flip)
    for k, (top, edge, foot, step) in enumerate(P['ledges']):
        ledge(T, top, edge, foot, light, step, 2 + k)
        if k == 0:
            for b in P['birches']:
                birch(T, *b, 1.0 + 1.8 * HEAT[p])
    cracks(T, P)
    for x, y in along(P['rope'], 16):
        T.dot(math.floor(x + 0.5), math.floor(y + 0.5), 'mn_canvas', 3.8)
    friend(T, 'anna', PUTS.get(p, 'rest'), *P['left'], p)
    friend(T, 'sam', 'mug' if 23 <= p <= 27 else 'rest', *P['right'], p, flip=True)
    fire(T, P, p)
    T.lay(im)
    return im, T


def frame_at(p, art):
    return scene(art, p)[0]


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'nights')

if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('mn_voyageurs_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
