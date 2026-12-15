"""roaring-fork: Roaring Fork, a design of the Tennessee series.

The picture. An April morning on a rushing stream in the Smokies, looking straight up it. One big mossy log has fallen
across from bank to bank, and a black bear and her two cubs cross it, small under tall dark trunks. Behind them the
stream comes down out of the lit green haze in broken white steps between boulders; in front it drops under the log
over two more. Their whole path runs in front of pale water, so the dark coats show.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. The mother walks on with one cub behind her; the last cub stops to
look at the water. She waits and looks back, it trots to catch up, and they go off behind the trunk into the ferns. The
log lies empty for a moment, then they come out of the ferns at the other end. Frame 0: all three on the log.

The face. The same stream and log, lower, under open haze: trunks in the side columns only, and nothing at x 10-54
above row 28 moves.

The ramps and the painting helpers are the series' own, from its opener (smokies_wildflowers.py); `tn_fork_*` are this
design's: the bears' coats, and bark in wet shade.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'roaring-fork'
FRAMES, SPEED = 48, 200
META = {"title": "Roaring Fork", "category": "nature",
        "description": "A black bear and her two cubs cross a mossy log over a rushing stream in the Smokies, and one "
                       "cub stops to look at the water. #tennessee #bears #pixelart"}
# the series' day pair, dark on pale haze: a hemlock-green clock and a russet date
TEXT = ('#06302E', '#581A08')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # hazy day sky: teal far up (0-2), soft green haze (3-6), green-gold (7-8), sun in haze (9-10)
    'tn_sky': pk.make_ramp(['#2C6480', '#5496A0', '#8CC0A8', '#BCDAA4', '#E2EAAE', '#FFF2C0']),
    # mountain and forest layers: near blue-green (0-2), middle (3-5), far soft green (6-8), sunlit haze (9-10)
    'tn_haze': pk.make_ramp(['#1C4E5E', '#34767A', '#5A9C88', '#8ABE94', '#BAD8A2', '#E6ECBA']),
    # moss: hemlock shade (0-2), moss (3-5), sunlit moss (6-8), glow (9-10)
    'tn_moss': pk.make_ramp(['#0C2E38', '#1C5240', '#447C34', '#82A834', '#C0CC4C', '#F2EC94']),
    # new leaves and ferns: teal shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'tn_leaf': pk.make_ramp(['#0A3440', '#12604E', '#2E9252', '#6EBE54', '#B2DE70', '#EAF6B0']),
    # wet stone: blue shade (0-3), slate (4-5), lichen green (6-7), lit buff (8-10)
    'tn_stone': pk.make_ramp(['#1A2242', '#2E3C66', '#486890', '#6E9E9C', '#ACBC88', '#F0E0AC']),
    # the stream: deep pool (0-2), teal (3-5), aqua (6-7), foam in soft light (8-10)
    'tn_water': pk.make_ramp(['#0C2C4C', '#12566C', '#2A8894', '#66B8B4', '#B0DECC', '#F8F6DC']),
    # the bears' muzzles, and the log's dry wood: plum-brown (0-2), chestnut (3-5), honey (6-7), sunlit (8-10)
    'tn_timber': pk.make_ramp(['#2C1A38', '#5A3038', '#8E5638', '#BE8448', '#E2B470', '#FAE2AC']),
    # a black bear's coat: blue-black (0-3), its lit planes (4-5), the rim of sun (6-8)
    'tn_fork_coat': pk.make_ramp(['#0A0A1C', '#161A34', '#283052', '#4A5C88', '#8296B8']),
    # trunks in wet shade: hemlock black-green (0-3), bark (4-6), its sunny side (7-10)
    'tn_fork_bark': pk.make_ramp(['#0E2836', '#183C46', '#2C5450', '#50705A', '#8A9A6C', '#CCC890']),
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
SUN = (-0.60, -0.80)                  # toward the sun: high on the left, through the haze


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
            im[on] = colours(name, whole(s, 2))[on]


# ---- haze and forest

def haze_sky(T, stops, warm):
    """Lit haze: stops of (row, step of tn_sky); warm: (x, row, reach, lift) where the sun comes through."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up = warm
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.7 * r)) ** 2)
    T.put(YY < N, 'tn_sky', whole(s, 2))


def crowns(T, line, foot, top, low, seed=0, size=7.0):
    """One hazy layer of woods: rounded crowns along `line`, paler toward the foot (steps top to low of tn_haze)."""
    c = curve(line, XX) - 0.34 * size * np.abs(np.sin(XX / size * math.pi + 2.4 * vn(XX, 0 * XX, 8, seed))) \
        + 1.4 * (vn(XX, 0 * XX, 2.4, seed + 1) - 0.5)
    t = np.round(c)
    d = np.clip((YY - t) / max(1.0, foot - 20.0), 0, 1)
    s = top + (low - top) * d + 1.3 * (vn(XX + 0.5 * YY, YY, 3.4, seed + 2) - 0.5)
    T.put((YY >= t) & (YY <= foot), 'tn_haze', whole(s, 2))


def trunk(T, pts, step, name='tn_haze', seed=0):
    """A trunk in haze: pts (x, row, width), foot last; its sunny side a step lighter, fading at the foot."""
    ys = [q[1] for q in pts]
    cx, w = np.interp(YY, ys, [q[0] for q in pts]), np.interp(YY, ys, [q[2] for q in pts])
    on = (XX >= np.round(cx - w / 2)) & (XX < np.round(cx + w / 2)) & (YY >= ys[0]) & (YY <= ys[-1])
    u = (XX - cx) / w
    s = step - 1.5 * u + 0.9 * (vn(XX * 1.7, YY * 0.35, 1.6, seed) - 0.5) + 1.4 * ease((YY - ys[-1] + 9) / 12)
    T.put(on, name, whole(s, 1))


def shafts(beams):
    """Broad faint shafts of sun, as steps to add: beams (x at row 0, half width, strength); they fall to the right."""
    s = np.zeros((N, N))
    for x, half, strength in beams:
        d = np.abs(XX - (x + 0.62 * YY)) / half
        s = np.maximum(s, strength * ease(1.5 - d))
    return s


# ---- stones, moss, water

def boulder(T, cx, cy, rx, ry, seed=0, moss=0.5, step=3.0, foot=None, square=2.6):
    """A rounded wet stone lit from the sun's side, with moss on its top. moss 0..1; foot: the waterline's row."""
    a = np.arctan2((YY - cy) / ry, (XX - cx) / rx)
    wob = 1 + 0.16 * (vn(3 + 2.2 * np.cos(a), 3 + 2.2 * np.sin(a), 1.0, seed) - 0.5) * 2
    d = (np.abs((XX - cx) / rx) ** square + np.abs((YY - cy) / ry) ** square) ** (1 / square) / wob
    on = d <= 1
    if foot is not None:
        on &= YY <= foot
    nx, ny = (XX - cx) / rx, (YY - cy) / ry
    nz = np.sqrt(np.clip(1.15 - nx ** 2 - ny ** 2, 0.05, 1))
    light = nx * SUN[0] + ny * SUN[1] + 0.35 * nz
    s = step + 2.6 * light + 0.9 * (vn(XX, YY * 1.4, 2.6, seed + 1) - 0.5)
    T.put(on, 'tn_stone', whole(np.clip(s, 0.4, 7.0)))
    top = on & (ny < -1 + 2 * moss + 0.55 * (vn(XX, 0 * YY, 2.6, seed + 2) - 0.5) - 0.25 * nx)
    m = 4.0 + 2.8 * light + 1.5 * (vn(XX, YY, 1.9, seed + 3) - 0.5)
    if moss > 0:
        T.put(top, 'tn_moss', whole(np.clip(m, 1, 8)))
    return on


def curve2(pts, y):
    """A column for every row, through (column, row) points."""
    return curve([(b, a) for a, b in pts], y)


def stream(P, p):
    """The stream at pose p, seen straight up its course: dark pools, and white chutes that slide toward us. Threads
    and dashes run along lines that fan out from far to near. P['chutes'], far to near: (left, right, lip's row, height,
    spread at the foot, tone, rows slid per pose, rows the lip drops from left to right)."""
    T = Tones()
    xl, xr = curve2(P['left'], YY), curve2(P['right'], YY)
    on = (XX >= np.round(xl)) & (XX <= np.round(xr)) & (YY >= P['head'])
    u = (XX - xl) / np.maximum(1, xr - xl)
    near = np.clip((YY - P['head']) / (N - P['head']), 0, 1)
    pair = np.floor(YY / 2)
    s = 2.2 + 4.4 * (1 - near) ** 2 + 1.1 * (vn(XX * (0.5 - 0.25 * near) + 9 * _hash(0 * XX, pair, 4), pair, 1.0, 5) - 0.5)
    s = s + 0.6 * np.sin(XX * 0.5 + 2.1 * pair + 2 * math.pi * p / BEATS)
    for i, (a, b, lip, h, spread, tone, speed, tilt) in enumerate(P['chutes']):
        top = np.round(lip + tilt * (XX - a) / (b - a) + 2.4 * (vn(XX, 0 * XX, 3.2, 80 + i) - 0.5))
        v = (YY - top) / h
        half = spread * ease(v) + 1.1 * (vn(0 * XX + a, YY, 1.9, 50 + i) - 0.5)
        wet = (XX >= np.round(a - half)) & (XX <= np.round(b + half))
        along = (XX - (a - half)) / np.maximum(1, b - a + 2 * half)      # 0..1 across the chute, fanning with it
        n = max(2.0, (b - a) / 1.5)
        thread = vn(along * n, 0 * XX + 5 * i, 1.0, 30 + i)
        phase = 16 * vn(along * n, 0 * XX, 1.3, 40 + i)
        dash = 0.5 + 0.5 * np.cos(2 * math.pi * (YY - speed * p + phase) / 16)
        f = tone + 1.2 * np.abs(2 * np.clip(v, 0, 1) - 0.9) ** 2 + 2.6 * (thread - 0.5) + 2.0 * (dash - 0.5)
        s = np.where(wet & (v >= 0) & (v < 1), f, s)
        reach = 1.4 + 2.6 * vn(XX, 0 * XX, 2.4, 20 + i)                  # foam where it lands, thinning on the pool
        d = YY - top - h
        s = np.where(wet & (d >= 0) & (d < reach), np.maximum(s, 8.8 - 1.5 * d), s)
        s = np.where(wet & (YY == top - 1) & (vn(XX, 0 * XX, 3.0, 60 + i) > 0.42), 6.4 - 2.0 * near, s)      # the smooth tongue above the lip
    T.put(on, 'tn_water', whole(np.clip(s, 0.8, 9.8), 2))
    return T


def slope(T, side, line, edge, seed=0, base=3.2):
    """A mossy bank on one side ('left' or 'right'): its top along `line`, its foot along the stream's `edge`."""
    top = np.round(curve(line, XX) + 1.4 * (vn(XX, 0 * XX, 2.4, seed) - 0.5))
    e = np.round(curve2(edge, YY) + 2.0 * (vn(0 * XX, YY, 2.4, seed + 4) - 0.5))
    on = (YY >= top) & ((XX < e) if side == 'left' else (XX > e))
    depth = YY - top
    s = base + 1.6 * ease(1 - depth / 5) + 2.6 * (vn(XX * 0.8, YY * 1.3, 2.7, seed + 2) - 0.5) - 1.4 * ease(depth / 26)
    T.put(on, 'tn_moss', whole(np.clip(s, 0.6, 6.5)))
    inner = on & (~np.roll(on, -1, 0))
    T.put(inner, 'tn_moss', 0.8)


def top_row(P, x):
    """The row of the log's walking line at column x."""
    return np.round(curve(P['log'], x)).astype(int)


def log(T, P):
    """The fallen log: thick at the right, thinner toward the left, lit moss along its top, wet bark showing in
    patches below, moss hanging from its dark underside in uneven tufts."""
    top = top_row(P, XX) - (vn(XX, 0 * XX, 3.1, 12) > 0.70)
    th = np.interp(XX[0], [0, N - 1], P['girth'])[None, :] + 1.6 * (vn(XX, 0 * XX, 4.2, 13) - 0.5)
    drip = 3.2 * np.maximum(0, vn(XX, 0 * XX, 1.7, 14) - 0.60) / 0.4
    v = (YY - top) / th
    on = (v >= 0) & (YY <= np.round(top + th + drip))
    bark = 4.2 - 3.6 * v + 1.4 * (vn(XX * 0.35, YY * 1.3, 1.5, 15) - 0.5)
    T.put(on, 'tn_timber', whole(np.clip(bark, 0.2, 5)))
    skirt = 0.40 + 0.75 * (vn(XX, 0 * XX, 3.4, 16) - 0.3)
    s = 7.6 - 5.4 * v + 1.6 * (vn(XX, YY, 2.2, 17) - 0.5)
    T.put(on & (v < skirt), 'tn_moss', whole(np.clip(s, 1.4, 8)))
    T.put(on & (v > 1), 'tn_moss', whole(2.4 - 1.2 * (v - 1)))
    return on


def frond(T, x, y, dx, dy, droop, tone, leaf):
    """One fern frond from its root (x, y): an arch out to dx that rises dy and droops at its tip. The rib is lit, and
    leaflets hang from it, shorter toward the tip, on every second column."""
    n = int(4 * max(abs(dx), abs(dy))) + 1
    path = []
    for i in range(n + 1):
        t = i / n
        q = (round(x + dx * t ** 1.15), round(y + dy * math.sin(min(1, t * 1.2) * math.pi / 2) + droop * t ** 3))
        if not path or q != path[-1][:2]:
            path.append((*q, t))
    for i, (a, b, t) in enumerate(path):
        for j in range(1, 1 + round(leaf * (1 - 0.7 * t)) - i % 2):
            T.dot(a, b + j, 'tn_leaf', tone - 1.2 - 0.7 * j)
    for a, b, t in path:
        T.dot(a, b, 'tn_leaf', tone + 1.6 * t)


def fern(T, x, y, size, fronds, tone=5.0):
    """A clump with a dark heart: fronds (dx, dy, droop) in shares of `size`, back to front."""
    r = 0.42 * size
    T.put(((XX - x) / (1.25 * r)) ** 2 + ((YY - y + 0.5 * r) / r) ** 2 + 0.5 * vn(XX, YY, 1.6, x) < 1.2, 'tn_leaf', 1.4)
    for i, (dx, dy, droop) in enumerate(fronds):
        frond(T, x, y, dx * size, dy * size, droop * size, tone - 1.4 + 1.8 * i / max(1, len(fronds) - 1),
              1.0 + 0.16 * size)


def bough(T, x, y, dx, dy, depth, seed=0, name='tn_moss', tone=3.0):
    """A hemlock bough reaching in from the panel's edge: flat ragged needles hanging under a thin limb, lit on top."""
    for i in range(abs(dx) + 1):
        t = i / abs(dx)
        a, b = x + (i if dx > 0 else -i), y + dy * t ** 1.3 + 2.2 * (float(vn(i, 1, 2.6, seed + 9)) - 0.5)
        hang = depth * (1 - t) ** 0.6 * (0.15 + 1.5 * float(vn(i, seed, 1.5, seed))) + 1
        for j in range(int(round(hang))):
            lit = 1.8 * (j == 0) * (float(vn(i, 3, 1.9, seed + 5)) > 0.35)
            T.dot(a, b + j, name, tone + lit - 1.6 * j / max(1, depth))


# ---- the bears, facing left; the near end of the log is a row lower, so each fore half stands a row up

COAT = {'k': ('tn_fork_coat', 1.0), 'b': ('tn_fork_coat', 2.8), 'c': ('tn_fork_coat', 4.8), 'r': ('tn_fork_coat', 8.0),
        'd': ('tn_fork_coat', 0.2), 't': ('tn_timber', 7.4), 'T': ('tn_timber', 5.4)}
MOTHER = {
    'stand': ['...rr..........',
             '..rccr..rrrr...',
             '.tbbbbrrccccrr.',
             'ttTbbbccbbbbbcr',
             'dttbbbbbbbbbbbc',
             '..kbbbbbbbbbbbb',
             '...kbbbbbbbbbbb',
             '....bbbkkkbbbbk',
             '....bbkkk.kbbkk',
             '....bb.kk..bbkk',
             '...bbb.kk.bbbkk'],
    'a': ['...rr..........',
         '..rccr..rrrr...',
         '.tbbbbrrccccrr.',
         'ttTbbbccbbbbbcr',
         'dttbbbbbbbbbbbc',
         '..kbbbbbbbbbbbb',
         '...kbbbbbbbbbbb',
         '....bbbkkkbbbbk',
         '...bbbkkkkbbbkk',
         '..bbb..kkbbb.kk',
         '..bb....kbb..kk'],
    'b': ['...rr..........',
         '..rccr..rrrr...',
         '.tbbbbrrccccrr.',
         'ttTbbbccbbbbbcr',
         'dttbbbbbbbbbbbc',
         '..kbbbbbbbbbbbb',
         '...kbbbbbbbbbbb',
         '....bbbkkkbbbbk',
         '....kbbbkkkbbbk',
         '....kkbb..kkbbb',
         '....kkbb..kkbbb'],
    'back': ['...c.cc........',
             '..rccccttt.....',
             '..rbbbbbtd.....',
             '..cbbbbb.rrrr..',
             '...bbbbbrccccrr',
             '...cbbbcbbbbbcr',
             '..kbbbbbbbbbbbc',
             '...kbbbbbbbbbbb',
             '....bbbkkkbbbbk',
             '....bbkkk.kbbkk',
             '....bb.kk..bbkk',
             '...bbb.kk.bbbkk'],
}
CUB = {
    'stand': ['..rr....',
             'rbccb...',
             'tbbbbrr.',
             'dtbbbccr',
             '.kbbbbbc',
             '..bbbbbb',
             '..bbkkbb',
             '.bb.k.bb'],
    'a': ['..rr....',
         'rbccb...',
         'tbbbbrr.',
         'dtbbbccr',
         '.kbbbbbc',
         '..bbbbbb',
         '.bbkkbbk',
         '.b..kb.k'],
    'b': ['..rr....',
         'rbccb...',
         'tbbbbrr.',
         'dtbbbccr',
         '.kbbbbbc',
         '..bbbbbb',
         '..kbbkbb',
         '..kb.kbb'],
    'look': ['.....rrr.',
             '...rrcccr',
             '.rrcbbbbb',
             '.ccbbbbbb',
             'rcbbbbkbb',
             'bbbbbk.bb',
             'tbbbb..bb',
             'dtb......'],
}


def walk(stops, p):
    """The column at pose p from stops {pose: column}, held before the first and evenly stepped between."""
    ks = sorted(stops)
    return int(round(np.interp(p, ks, [stops[k] for k in ks])))


def bears_at(p):
    """The three at pose p: (sprites, pose, left column), farthest along first; none once it is behind cover."""
    out = []
    step = 'ab'[p % 2]
    if p <= 14:
        pose = 'stand' if p < 3 or p in (5, 9) else 'back' if 5 < p < 9 else step
        out.append((MOTHER, pose, walk({2: 18, 4: 10, 9: 10, 14: -10}, p)))
    if p >= 22:
        out.append((MOTHER, step, walk({22: 58, 32: 18}, p)))
    if p <= 17:
        pose = 'stand' if p < 3 or 4 < p < 10 else step
        out.append((CUB, pose, walk({2: 34, 4: 27, 9: 27, 17: -5}, p)))
    if p >= 26:
        out.append((CUB, step, walk({26: 58, 32: 34}, p)))
    if p <= 20:
        pose = 'stand' if p < 2 or p == 8 else 'look' if p < 8 else step
        out.append((CUB, pose, walk({8: 44, 10: 37, 20: -3}, p)))
    if p >= 28:
        out.append((CUB, step, walk({28: 60, 32: 44}, p)))
    return out


def bear(T, P, sprites, pose, x):
    """Stand one bear on the log: its feet a row into the moss, its fore half a row up where the log climbs. Nothing
    of it shows past the first leaf of the cover at either end (P['clear'], the open columns of each row)."""
    rows = sprites[pose]
    big = len(rows[0]) > 10
    foot = int(top_row(P, np.array([x + 0.7 * len(rows[0])]))[0]) + (pose == 'look')     # its nose over the edge
    seen = []
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            a, b = x + i, foot - len(rows) + 1 + j - (big and i < 8)
            if ch in COAT and P['clear'][b][0] < a < P['clear'][b][1]:
                seen.append((a, b, ch))
    if len(seen) >= (24 if big else 12):                # a smaller scrap would read as litter in the ferns
        for a, b, ch in seen:
            T.dot(a, b, *COAT[ch])


# ---- the plan

CLUMP = [(-.95, -.45, .6), (.95, -.5, .6), (-.6, -.85, .5), (.7, -.8, .5), (-.2, -1.0, .2), (.35, -1.0, .35)]
SPRAY = [(-.9, -.1, .7), (.95, 0, .6), (.2, -.5, .9)]
PLAN = {
    True: dict(
        sky=[(0, 3.4), (12, 5.0), (24, 6.4), (40, 6.6)], warm=(35, 12, 17, 1.8),
        far=[(0, 8), (14, 12), (26, 17), (36, 18), (48, 12), (64, 7)], mid=[(0, 12), (14, 17), (24, 22), (40, 23), (50, 16), (64, 11)],
        trunks=[(14, 2.2, 4.8, 28), (21, 1.4, 6.0, 26), (41, 1.5, 6.2, 26), (47, 2.6, 4.4, 28)],
        dark=[(54, 3.6, 2.4, 30), (10, 2.6, 2.6, 30)],
        near=(2.5, 8.0, 44),
        beams=[(2, 5, 1.0), (20, 6, 1.3)],
        head=18, left=[(39, 18), (34, 21), (28, 25), (15, 29), (6, 33), (1, 40), (-3, 64)],
        right=[(42, 18), (42, 21), (45, 25), (53, 28), (59, 33), (62, 40), (67, 64)],
        chutes=[(36, 40, 18, 3, 1, 7.4, 1, 0), (37, 43, 21, 6, 1, 7.2, 1, 1), (30, 37, 24, 5, 1, 7.6, 1, -1),
                (35, 52, 27, 14, 5, 7.4, 1, 2), (15, 34, 30, 11, 5, 7.5, 1, -2),
                (6, 18, 50, 5, 1, 7.4, 2, 1), (27, 43, 49, 6, 2, 7.6, 2, 1), (50, 57, 51, 5, 1, 7.0, 2, 1),
                (14, 33, 59, 6, 2, 8.0, 2, 1), (43, 56, 60, 6, 2, 7.0, 2, 1)],
        banks=[(0, 21), (12, 23), (26, 21), (35, 18), (41, 16), (46, 16), (54, 19), (64, 18)],
        back=[(25, 26.5, 4.4, 3, 1, .6, 3.0), (48, 25.5, 4.4, 3.4, 2, .6, 3.0), (33, 20.5, 2.6, 2, 4, .6, 3.0), (36, 27.6, 3.2, 2, 9, .5, 3.0), (57, 31, 5, 3.6, 6, .6, 3.0)],
        stones=[(23, 52, 5, 4.6, 3, .55, 2.6), (47, 53, 4.4, 4.4, 5, .55, 2.6), (3, 57, 8, 7, 6, .5, 2.2),
                (61, 58, 8, 8, 7, .5, 2.2), (38, 61, 5, 4, 8, .4, 2.4)],
        log=[(0, 37.5), (20, 39), (40, 40.6), (64, 42.4)], girth=(6.0, 8.6),
        boughs=[(63, -1, -23, 8, 5, 1), (63, 8, -13, 6, 5, 2), (0, 0, 19, 8, 5, 3)],
        cover=[(64, 38, 6, 10, 21, .75, 3.0)],
        ferns=[(5, 43, 9, CLUMP, 5.4), (60, 41, 9.5, CLUMP, 5.4), (29, 46, 4, SPRAY, 5.2)],
    ),
    False: dict(
        sky=[(0, 3.3), (10, 4.1), (24, 5.5), (36, 6.5)], warm=(33, 18, 22, 1.2),
        far=[(0, 22), (14, 29), (26, 31), (40, 31), (50, 29), (64, 21)], mid=[(0, 25), (12, 31), (26, 34), (40, 34), (52, 31), (64, 24)],
        trunks=[(9, 1.6, 5.4, 36), (54.6, 1.5, 6.0, 36)], dark=[(58, 3.2, 2.4, 40)],
        near=(2.4, 7.0, 50),
        beams=[(-6, 5, 0.8), (14, 7, 0.8)],
        head=30, left=[(39, 30), (35, 32), (30, 35), (15, 37), (6, 41), (1, 48), (-3, 64)],
        right=[(42, 30), (42, 32), (45, 35), (53, 36), (59, 41), (62, 48), (67, 64)],
        chutes=[(36, 40, 30, 2, 1, 7.4, 1, 0), (37, 43, 32, 4, 1, 7.2, 1, 1), (30, 37, 34, 4, 1, 7.6, 1, -1),
                (35, 52, 36, 14, 5, 7.4, 1, 2), (14, 34, 39, 11, 5, 7.5, 1, -2),
                (7, 20, 56, 6, 1, 7.4, 2, 1), (29, 43, 55, 5, 2, 7.6, 2, 1), (49, 56, 57, 6, 1, 7.4, 2, 1)],
        banks=[(0, 33), (12, 34), (26, 32), (35, 30), (41, 28), (46, 28), (54, 30), (64, 29)],
        back=[(26, 35, 4.2, 2.6, 1, .6, 3.0), (48, 34.4, 4.2, 2.8, 2, .6, 3.0), (57, 39, 5, 3.4, 6, .6, 3.0)],
        stones=[(24, 59, 5, 4.4, 3, .55, 2.6), (47, 60, 4, 4, 5, .55, 2.6), (3, 62, 8, 6, 6, .5, 2.2),
                (62, 62, 7, 7, 7, .5, 2.2)],
        log=[(0, 45), (20, 46.5), (40, 48.1), (64, 49.9)], girth=(5.4, 7.6),
        boughs=[(63, 0, -7, 2, 5, 1), (63, 8, -8, 3, 5, 2)],
        cover=[(64, 46, 6, 10, 21, .75, 3.0)],
        ferns=[(5, 51, 9, CLUMP, 5.4), (60, 49, 9.5, CLUMP, 5.4), (29, 53, 4, SPRAY, 5.2)],
    ),
}
_STILL = {}


def still(art):
    """The layers that never move: (the woods behind, what stands in the stream, the log, what stands before the bears)."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    B = Tones()
    haze_sky(B, P['sky'], P['warm'])
    crowns(B, P['far'], 46, 6.0, 7.2, 2, 8)
    crowns(B, P['mid'], 46, 3.6, 6.0, 7, 6)
    for i, (x, w, step, foot) in enumerate(P['trunks']):
        trunk(B, [(x, -1, w), (x + 0.6, foot * 0.6, w * 1.05), (x + 0.2, foot, w * 1.4)], step - 1.0, seed=i)
    for i, (x, w, step, foot) in enumerate(P['dark']):
        trunk(B, [(x, -1, w), (x - 0.4, foot * 0.6, w * 1.1), (x, foot, w * 1.6)], step, 'tn_fork_bark', seed=9 + i)
    slope(B, 'left', P['banks'], P['left'], 3)
    slope(B, 'right', P['banks'], P['right'], 5)
    R = Tones()
    for c in P['back'] + P['stones']:
        boulder(R, *c)
    L = Tones()
    P['on'] = log(L, P)
    F = Tones()
    x, w, foot = P['near']
    trunk(F, [(x, -1, w), (x + 0.3, foot * 0.6, w), (x - 0.5, foot, w * 1.5)], 2.6, 'tn_fork_bark', seed=6)
    for c in P['boughs']:
        bough(F, *c)
    for c in P['cover']:
        boulder(F, *c)
    for c in P['ferns']:
        fern(F, *c)
    for _ in range(2):                                  # no pinholes in the leaves
        pad = np.pad(F.step >= 0, 1, mode='edge').astype(int)
        F.put((F.step < 0) & (pad[:-2, 1:-1] + pad[2:, 1:-1] + pad[1:-1, :-2] + pad[1:-1, 2:] >= 3) & (YY > 28), 'tn_leaf', 1.6)
    ends = [np.nonzero(F.step[y] >= 0)[0] for y in range(N)]
    P['clear'] = [(max(e[e < 16], default=-1), min(e[e > 48], default=N)) for e in ends]
    _STILL[art] = B, R, L, F
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    B, R, L, F = still(art)
    im = np.zeros((N, N, 3))
    beam = shafts(P['beams'])
    B.lay(im, beam)
    W = stream(P, p)
    shade = np.zeros((N, N))                            # the log's shadow on the water under it
    for d, v in ((1, 4.0), (2, 4.0), (3, 2.6), (4, 1.4)):
        shade = np.maximum(shade, v * np.roll(P['on'], d, 0))
    W.lay(im, -shade)
    R.lay(im)
    L.lay(im)
    A = Tones()
    for who in bears_at(p):
        bear(A, P, *who)
    A.lay(im)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'bears')


if __name__ == '__main__':
    skies = {'haze': [(y, pk.shade('tn_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
