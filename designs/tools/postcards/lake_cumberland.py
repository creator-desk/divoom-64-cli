"""lake-cumberland: Houseboat Morning, for the Kentucky series.

The picture. Sunrise in a wooded cove of Lake Cumberland. Steep banks in new leaf come down on both sides to a pale, broken
shelf of limestone and close behind the boat, with rose-gold haze where the sun will come up and thin mist on the still
water. A big cream and deep teal houseboat with one red stripe lies moored to the right-hand bank: pontoons, a covered front
deck with a rail, a long cabin with a row of unlike windows and one lamp still lit, and an open top deck with a canopy, a
long deck chair and a cool box. Boat and banks hang upside down in the water, in broken rows.

Something alive. A small brown and white dog sits on the front deck, and a fish lives in the cove.

The story, once a loop (48 frames at 200 ms). Frame 0: the dog sits and wags its tail. A fish jumps once, in one clear arc, and
leaves a ring that spreads and fades. The dog stands, trots two steps to the bow, and one soft
ripple runs out from under it; it barks twice at the ring, trots back and sits down again. Meanwhile the boat's reflection slides
a pixel and back, and the mooring line slackens and tightens by a row.

The face. The cove is drawn again, lower and wider, with a smaller boat; the clock and the date sit on open sky, and nothing
at x 10-54 above row 28 changes.

Helpers to copy: bank (a wooded slope of hand-ranked crowns over a limestone shelf), water (the painting above the waterline
turned over along its own ramps), houseboat (a boat kept as ramp and step, so its reflection stays in colour), ring.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lake-cumberland'
FRAMES, SPEED = 48, 200
META = {"title": "Houseboat Morning", "category": "nature",
        "description": "A houseboat lies moored in a wooded cove on Lake Cumberland at sunrise, mist on the water, as a fish jumps "
                       "and a small dog on the deck trots over to look. #kentucky #houseboat #pixelart"}
# the series' day pair, dark on pale: an oak-brown clock and a deep blue date
TEXT = ('#3C1A0A', '#06304A')

# The series' ramps used here (from bluegrass_foals.py), then this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and soft day sky: clear blue (0-2), lilac-blue (3-4), rose and peach (5-7), gold (8), sun (9-10)
    'ky_sky': pk.make_ramp(['#4C74B4', '#86ACDA', '#C4C4E0', '#F4C6BC', '#FFDC9C', '#FFF3CC']),
    # spring trees, mint, tobacco: blue-green shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'ky_leaf': pk.make_ramp(['#10303A', '#1E5646', '#3C7E3E', '#74A83C', '#B8D058', '#F4EE9C']),
    # hazy ridges: near blue (0-2), middle (3-5), far lilac (6-8), rose-gold haze (9-10)
    'ky_hill': pk.make_ramp(['#234A6E', '#42708C', '#6E94AC', '#A0B2C4', '#D8CACC', '#FAE4C4']),
    # limestone and sandstone: violet shade (0-2), warm grey (3-5), buff (6-8), sunlit (9-10)
    'ky_stone': pk.make_ramp(['#2C2844', '#56506A', '#887C82', '#B8A48E', '#E2CCA0', '#FBEEC8']),
    # mist, silver, frost: blue shade (0-3), silver (4-6), white-gold (7-10)
    'ky_mist': pk.make_ramp(['#44587C', '#7488A8', '#A2B4C8', '#CCD4D6', '#F0E6D0', '#FFF8E2']),
    # barrels, dark timber, fences, horses: near black (0-1), dark oak (2-4), amber wood (5-7), honey (8-10)
    'ky_oak': pk.make_ramp(['#1A1220', '#3C2228', '#6E3C2A', '#A86434', '#DC9C54', '#FBDCA0']),
    # lamp and fire light: maroon (0-2), ember (3-5), amber (6-7), gold to cream (8-10)
    'ky_lamp': pk.make_ramp(['#3A1420', '#80301E', '#C8601C', '#F59A2A', '#FFCC60', '#FFF1BC']),
    # trees and hills far back in the cove: hazy blue-green (0-4), sage (5-6), rose-gold haze (7-10)
    'ky_cove_far': pk.make_ramp(['#3A6A78', '#5C8C8C', '#88AE9C', '#B8C8AC', '#E8D8B8', '#FCE8C4']),
    # the wooded banks seen in the water: deep teal (0-3), jade (4-6), pale green (7-10)
    'ky_cove_glass': pk.make_ramp(['#0C2C40', '#154858', '#28686C', '#4C8C7C', '#8CB694', '#CEDCB4']),
    # the boat's cream paint: violet shade (0-3), lilac cream (4-5), cream (6-10)
    'ky_cove_cream': pk.make_ramp(['#4C4868', '#847C9C', '#BCAEBA', '#E8D6C8', '#FBECCE', '#FFF8E4']),
    # its deep teal paint, canopy and glass
    'ky_cove_teal': pk.make_ramp(['#082430', '#0E4450', '#186870', '#349490', '#7CC4B0', '#D4ECCC']),
    # its one red stripe
    'ky_cove_red': pk.make_ramp(['#48142C', '#8A2234', '#D03C2C', '#EE6A44', '#F8A67A', '#FFDCB8']),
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
            im[on] = colours(name, whole(s, 4 if name == 'ky_sky' else 2))[on]


# ---- sky, far hills and wooded banks

def sky(T, P):
    """The sunrise, with no disc: a warm place low in the gap where the cove opens."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, r, up = P['warm']
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.6 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(P['clouds']):
        u = (XX - cx) / half
        y0 = np.round(cy - 0.06 * (XX - cx))
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.7 + 0.6 * vn(XX, 0 * XX, 6, 70 + i))
        on = (np.abs(u) < 1) & (YY <= y0) & (YY > np.round(y0 - body))
        s = np.where(on, s + 0.9 + 1.0 * (YY >= y0), s)
    T.put(YY < N, 'ky_sky', whole(np.clip(s, 0, 9.4), 4))


def far_bank(T, line, step, seed, gold):
    """One hazy wooded hill at the back of the cove: rounded crowns along its top, paler toward its foot."""
    top = np.round(curve(line, XX) - 1.3 * np.abs(np.sin(XX / 2.3 + 2.4 * vn(XX, 0 * XX, 5, seed))))
    d = YY - top
    s = step + 0.28 * np.clip(d, 0, 9) + 1.2 * (d < 1) + 1.5 * (vn(XX, YY * 1.3, 2.2, seed + 3) - 0.5)
    s = s + 1.3 * np.exp(-((XX - gold) / 12) ** 2)
    T.put(d >= 0, 'ky_cove_far', whole(np.clip(s, 0, 9.5), 1))


def crown(T, x, y, r, base, low, high, seed, side):
    """One tree's crown: a ragged dome, the light on the side that faces the gap (side: -1 left, 1 right)."""
    a = np.arctan2(YY - y, XX - x)
    rag = 1 + 0.42 * (vn(5 + 2.6 * np.cos(a), 5 + 2.6 * np.sin(a), 1.0, seed) - 0.5)
    d = np.hypot(XX - x, (YY - y) * np.where(YY < y, 1.15, 0.8)) / (r * rag)
    lit = 0.66 * side * (XX - x) / r - 0.9 * (YY - y) / r
    s = base - 1.5 * ((d > 0.72) & (lit < -0.1)) + 2.2 * lit + 0.9 * (vn(XX, YY, max(1.2, 0.42 * r), seed + 7) - 0.5) * min(1, r / 3)
    T.put(d <= 1, 'ky_leaf', whole(np.clip(s, low, high), 1))


def bank(T, B, shore):
    """A steep wooded slope. B: its skyline (line), the side the light comes from (side), its tones from the gap outward
    (near, far: the columns; light, shade: the steps), then ranks of crowns from the skyline down, each row of trees
    larger, and a broken limestone shelf at the water (ledge: column, rows high)."""
    top = curve(B['line'], XX)
    T.put((YY >= top + 1.5) & (YY < shore) & (XX >= B['span'][0]) & (XX < B['span'][1]), 'ky_leaf', 2)
    trees = []
    r = B['size'][0]
    for rank in range(12):
        y_off = sum(0.95 * (B['size'][0] + 0.25 * k) for k in range(rank))
        r = min(B['size'][1], B['size'][0] + 0.25 * rank)
        x = B['span'][0] - 1 + (rank % 2) * r * 0.9
        while x < B['span'][1] + 2:
            j = _hash(np.float64(round(x * 3)), np.float64(rank), B['seed'])
            y = float(curve(B['line'], x)) + r * 0.8 + y_off + 1.4 * (j - 0.5)
            if y < shore - 1.2:
                trees.append((y, x, r * (0.85 + 0.35 * j), j))
            x += r * (1.35 + 0.4 * j)
    for n, (y, x, r, j) in enumerate(sorted(trees)):
        u = np.clip((x - B['near']) / (B['far'] - B['near']), 0, 1)
        fall = np.clip((y - float(curve(B['line'], x))) / max(6, shore - float(curve(B['line'], x))), 0, 1)
        base = B['light'] + (B['shade'] - B['light']) * u - B['fall'] * fall + 2.2 * (j - 0.5) + 1.3 * (fall < 0.12) * (1 - u)
        crown(T, x, y, r, base, 1, B['high'], B['seed'] + n, B['side'])
    leaf, over = T.name == T.index('ky_leaf'), np.ones((N, N), bool)
    over[1:] = T.name[:-1] == T.index('ky_sky')
    out = np.roll(T.name == T.index('ky_sky'), -B['side'], 1)
    T.step[leaf & (over | out)] = np.maximum(T.step, 4)[leaf & (over | out)]     # no dark speck against the sky
    for x in range(max(0, B['span'][0]), min(N, B['span'][1])):
        if float(curve(B['line'], x)) > shore - 1:
            continue
        high = int(round(float(np.interp(x, *zip(*B['ledge'])))))
        for i in range(high):
            block = _hash(np.float64((x + 2 * i) // 4), np.float64(i), B['seed'])
            t = 7.6 + 0.9 * (i == high - 1) - 1.6 * (i == 0 and high > 1) + 2.4 * (block - 0.5) + B['stone']
            T.dot(x, shore - 1 - i, 'ky_stone', round(t))


# how a ramp looks when it is seen in the water: (its ramp there, share of its step kept, steps taken off)
DEEP = {'ky_sky': ('ky_sky', 1.0, 0.9), 'ky_leaf': ('ky_cove_glass', 0.80, 0.2), 'ky_cove_far': ('ky_cove_far', 0.95, 0.9),
        'ky_stone': ('ky_cove_glass', 0.80, 0.4)}


def water(T, W, shore):
    """Everything above the shore turned over below it along its own ramps, in pairs of rows that slip sideways, further the nearer
    they are; then a few long level gleams of sky, placed by hand: (first column, last column, row, step of ky_sky)."""
    for y in range(shore, N):
        d = y - shore
        slip = W['slip'][min(d // 2, len(W['slip']) - 1)] if d > 1 else 0
        for x in range(N):
            xs, ys = min(N - 1, max(0, x + slip)), shore - 1 - d
            name, kept, off = DEEP[T.names[int(T.name[ys, xs])]]
            if d == 0 and name == 'ky_stone':
                T.dot(x, y, 'ky_cove_glass', 2)
            else:
                T.dot(x, y, name, T.step[ys, xs] * kept - off)
    for x0, x1, y, step in W['gleams']:
        for x in range(x0, x1 + 1):
            T.dot(x, y, 'ky_sky', step)


# ---- mist

def mist(M, p):
    """A thin bank of mist at pose p: how thick it is, in fifths, and its tone as a step of ky_mist. M: its puffs (column, row of
    the middle, half width, half height), its strength, its drift and a seed."""
    u = 2 * math.pi * p / BEATS
    amount, tone = np.zeros((N, N)), np.zeros((N, N))
    for i, (cx, cy, rx, ry) in enumerate(M['puffs']):
        wob = 1 + 0.6 * (vn(XX, 0 * XX, 4.0, M['seed'] + i) - 0.5)
        x, y = (XX - cx) / rx, (YY - cy) / (ry * wob)
        d = np.sqrt(x ** 2 + y ** 2)
        a = np.clip(1.8 * (1 - d), 0, 1)
        tone = np.where(a > amount * 0.8, 8.8 - 1.8 * ease((y + 0.75) / 1.3), tone)
        amount = np.maximum(amount, a)
    thick = M['strength'] * (0.90 + 0.16 * math.cos(u) + 0.12 * np.cos(2 * math.pi * XX / 64 - M['drift'] * u + M['seed']))
    return whole(np.clip(amount * thick, 0, 0.9), 5), whole(tone)


def lay_mist(im, bank_, warm):
    amount, tone = bank_
    c = colours('ky_mist', whole(np.clip(tone + 1.0 * np.exp(-((XX - warm[0]) / warm[1]) ** 2), 0, 9.6), 2))
    im[:] = im * (1 - amount[..., None]) + c * amount[..., None]


# ---- the boat

CREAM, TEAL, RED, LAMP = 'ky_cove_cream', 'ky_cove_teal', 'ky_cove_red', 'ky_lamp'
# the long deck chair on the top deck, facing the sunrise, and the cool box beside it: a, b cloth, f feet, c lid, t box
CHAIR = ['........b...',
         '.......ba...',
         'aaaaaaba.ccc',
         '.f....f..ttt']


def houseboat(H):
    """The boat as {(column, rows above the waterline): (ramp, step)}, bow on the left at column 0, the light on its bow.
    H: its length (long), the front deck's and the stern deck's length (deck, aft), the height of the cabin (cab), where the canopy
    starts (shade), how high it stands (up) and the windows (from the cabin's front: column, width, bottom, height, kind)."""
    P = {}

    def box(x0, x1, y0, y1, name, step):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                P[x, y] = (name, step)
    L = H['long'] - 1
    c0, c1 = H['deck'], L - H['aft']
    # pontoons: rounded ends, a lit top, a dark waterline
    box(1, L - 1, 0, 0, TEAL, 0.4)
    box(0, L, 1, 1, CREAM, 3)
    box(1, L, 2, 2, CREAM, 5)
    box(0, 4, 2, 2, CREAM, 7)
    # the deck beam, with the red stripe along it
    box(0, L, 3, 3, TEAL, 1.6)
    box(0, L, 4, 4, RED, 4.6)
    box(0, 5, 4, 4, RED, 5.6)
    f = 5                                                 # the first row above the deck
    top = f + H['cab']
    # cabin: cream wall, a teal skirting, the eave's shade
    for x in range(c0, c1 + 1):
        s = 8.4 - 1.8 * (x - c0) / (c1 - c0)
        box(x, x, f, top - 1, CREAM, round(s))
        P[x, f] = (TEAL, 3)
        P[x, f + 1] = (TEAL, 4)
        P[x, top - 1] = (CREAM, 4)
    box(c0, c0, f + 2, top - 1, CREAM, 10)
    for x, w, y, h, kind in H['windows']:
        for i in range(w):
            for j in range(h):
                q = (c0 + x + i, f + y + j)
                if kind == 'lamp':
                    P[q] = (LAMP, 9.4 if (i, j) in H['bulb'] else 7.4 if j else 6.4)
                elif kind == 'door':
                    P[q] = (TEAL, 2 if i else 3.4)
                else:
                    P[q] = (TEAL, 1.4 if j < h - 1 else 3.4) if i else (TEAL, 4.6)
    # front and stern posts, and the rail along the bow
    for x in (1, L - 1):
        box(x, x, f, top - 1, CREAM, 7 if x == 1 else 5)
    # the roof: a teal edge under a cream deck
    box(0, L, top, top, TEAL, 2.4)
    box(0, L, top + 1, top + 1, CREAM, 8)
    box(0, 8, top + 1, top + 1, CREAM, 10)
    t = top + 2
    s0 = H['shade']
    # under the canopy a low cream bar, posts, then the canopy itself
    box(s0, L - 3, t, t + 1, CREAM, 6)
    box(s0, s0, t, t + 1, CREAM, 8)
    for x in (s0, L - 3):
        box(x, x, t, t + H['up'] - 1, CREAM, 8 if x == s0 else 6)
    cy = t + H['up']
    box(s0 - 2, L - 1, cy, cy, TEAL, 3.4)
    box(s0 - 1, L - 2, cy + 1, cy + 1, CREAM, 9)
    box(s0 - 2, s0 - 1, cy, cy, TEAL, 5.4)
    for x in H['chairs']:
        for j, row in enumerate(CHAIR):
            for i, ch in enumerate(row):
                if ch != '.':
                    P[x + i, t + 3 - j] = {'a': (LAMP, 5.2), 'b': (LAMP, 6.4), 'f': (CREAM, 1), 'c': (TEAL, 5.6), 't': (TEAL, 3)}[ch]
    return P


def rail(H):
    """The bow rail, in front of nothing: one thin bar below the dog's head, and its uprights below it."""
    P = {}
    for x in range(2, H['deck']):
        P[x, 7] = (CREAM, 3.4)
    for x in (4, H['deck'] - 2):
        for y in range(5, 7):
            P[x, y] = (CREAM, 2.8)
    return P


# ---- the dog and the fish

# Drawn by hand, facing left, feet on the last row. n nose, W white, B brown coat, L coat in the light, E ear, y eye, T tail.
DOG = {
    'sit': ['..LBB..',
            'nWyBE..',
            '.WWBE..',
            '...WBB.',
            '...WBBB',
            '...W.BB'],
    'stand': ['..LBB...',
              'nWyBE...',
              '.WWBELLB',
              '...WBBBB',
              '...W..BB',
              '...W..B.'],
    'step': ['..LBB...',
             'nWyBE...',
             '.WWBELLB',
             '...WBBBB',
             '...W..BB',
             '..W....B'],
    'bark': ['nWLBB...',
             '..yBE...',
             '.WWBELLB',
             '...WBBBB',
             '...W..BB',
             '...W..B.'],
}
# the tail, up and wagging: (column, rows above the feet)
TAIL = {'sit': ([(7, 0), (8, 1), (8, 2)], [(7, 0), (7, 1), (7, 2)]), 'stand': ([(8, 3), (8, 4)], [(8, 3), (7, 4)])}
FUR = {'n': '#1E1620', 'y': '#1E1620', 'W': '#FBF0DC', 'B': '#6E3A26', 'L': '#A8623A', 'E': '#3C2028', 'T': '#6E3A26'}


def dog(pose, x, foot, wag, flip=False):
    """The dog as {(column, row): colour}; x: its left column, foot: the row of its feet."""
    rows, out = DOG[pose], {}
    w = 9
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                out[x + (w - 1 - i if flip else i), foot - len(rows) + 1 + j] = FUR[ch]
    for i, up in TAIL['sit' if pose == 'sit' else 'stand'][wag]:
        out[x + (w - 1 - i if flip else i), foot - up] = FUR['T']
    return out


# facing left: b back, s side, w belly, e eye, f tail fin
FISH = {
    'climb': ['bb....',
              'beb...',
              '.wsb..',
              '..wsbf',
              '....f.'],
    'top': ['.bbb.f',
            'besbf.',
            '.www.f'],
    'dive': ['....f.',
             '..bbsf',
             '.bsw..',
             'besw..',
             'bb....'],
}
SCALE = {'b': '#8CC4CC', 's': '#D4ECE2', 'w': '#FFF6E0', 'e': '#0C1C2C', 'f': '#B4DCDC'}


def ring(im, x, y, t):
    """A ring spreading on the water, as two open arcs that fade: t 0..1."""
    if not 0 <= t <= 1:
        return
    rx = 2.2 + 8.0 * t
    ry = 0.30 * rx
    strong = 0.85 * (1 - t) ** 0.8
    for row in range(N):
        for half in (-1, 1):
            if round(y + half * ry) == row:
                reach = rx * (0.78 if half > 0 else 0.6)
                for c in range(N):
                    u = abs(c - x)
                    if u <= reach:
                        yy = int(round(y + half * ry * math.sqrt(max(0, 1 - (u / rx) ** 2))))
                        for q, colour, a in ((yy, '#FFF6DC', strong), (yy + 1, '#4C7C8C', 0.5 * strong)):
                            if 0 <= q < N and 0 <= c < N:
                                im[q, c] = im[q, c] * (1 - a) + np.array(rgb(colour), float) * a


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 2.0), (9, 3.6), (18, 5.6), (30, 8.0)], warm=(22, 33, 18, 1.2), clouds=[(21, 8, 13, 2.2), (30, 14, 9, 1.6)], shore=37,
        far=[([(0, 27), (14, 26), (26, 24.4), (38, 26), (64, 24)], 5.4, 30), ([(0, 28), (12, 29.6), (22, 32), (32, 30.4), (42, 27), (64, 24)], 3.2, 34)],
        banks=[dict(line=[(0, 13.4), (6, 16), (12, 22), (17, 29.4), (22, 37), (30, 46)], span=(0, 22), side=1, near=20, far=0, light=5.4, shade=3.0, fall=1.4,
                    size=(1.9, 2.8), high=8, seed=11, stone=-0.8, ledge=[(0, 2), (5, 3), (9, 2), (14, 2), (18, 1), (22, 1)]),
               dict(line=[(30, 40), (34, 31), (40, 22), (46, 14), (54, 7), (64, 3)], span=(32, 64), side=-1, near=34, far=66, light=6.2, shade=3.2, fall=2.2,
                    size=(2.0, 3.4), high=9, seed=47, stone=0, ledge=[(32, 1), (38, 2), (50, 3), (56, 4), (60, 3), (64, 4)])],
        water=dict(slip=(0, 1, -1, 1, -2, 1, 2, -2, 1, 3, -2, 2, -3),
                   gleams=[(0, 4, 41, 4.5), (9, 12, 58, 4.5), (0, 3, 61, 4), (58, 63, 43, 4.5), (56, 60, 50, 4.5), (59, 63, 57, 4)]),
        mists=[dict(puffs=[(27, 33.4, 10, 4), (17, 32, 6, 4.4), (12, 35.4, 8, 2), (36, 35, 11, 3), (1, 38.6, 9, 2), (63, 32.6, 5, 4.6), (58, 37.6, 9, 1.8), (3, 41, 9, 1.5), (61, 45, 7, 1.4)], strength=1.0, drift=1, seed=5)],
        boat=dict(long=42, deck=15, aft=3, cab=10, up=6, shade=19, chairs=(3,), bulb=((3, 2),),
                  windows=[(2, 3, 0, 8, 'door'), (7, 6, 4, 4, 'lamp'), (15, 4, 4, 4, 'glass'), (21, 2, 5, 3, 'glass')]),
        at=(13, 49), dog=3, rope=[(55, 45), (58, 45.6), (61, 43.6), (63, 41.6)], fish=(2, 49), ring=(5, 54.0)),
    False: dict(
        sky=[(0, 1.4), (10, 2.4), (20, 4.3), (30, 6.7), (38, 8.2)], warm=(24, 40, 18, 0.9), clouds=[], shore=43,
        far=[([(0, 36), (14, 35), (26, 33.4), (38, 35), (64, 33)], 5.4, 30), ([(0, 35), (12, 36.6), (22, 38.4), (32, 37), (42, 34.4), (64, 32)], 3.2, 34)],
        banks=[dict(line=[(0, 14), (5, 16), (8, 20.6), (9.6, 27), (14, 30), (18, 35.6), (21, 43), (30, 52)], span=(0, 21), side=1, near=19, far=0, light=5.4, shade=3.2, fall=1.4,
                    size=(1.9, 2.7), high=8, seed=11, stone=-0.8, ledge=[(0, 2), (5, 3), (9, 2), (14, 2), (18, 1), (22, 1)]),
               dict(line=[(32, 46), (36, 40), (43, 35), (48, 31.4), (53, 29.6), (54.6, 22), (56.6, 13), (60, 9), (64, 7.6)], span=(34, 64), side=-1, near=34, far=66, light=6.2, shade=3.2, fall=2.2,
                    size=(2.0, 3.0), high=9, seed=47, stone=0, ledge=[(32, 1), (38, 2), (48, 2), (54, 3), (60, 3), (64, 4)])],
        water=dict(slip=(0, 1, -1, 1, -2, 1, 2, -2, 1, 3, -2, 2, -3),
                   gleams=[(0, 4, 47, 4.5), (58, 63, 48, 4.5), (55, 59, 55, 4.5), (60, 63, 60, 4)]),
        mists=[dict(puffs=[(27, 39.2, 10, 3.8), (17, 38, 6, 4.2), (12, 41.2, 8, 1.8), (36, 41, 11, 2.8), (1, 44.8, 9, 1.8), (63, 38.8, 5, 4.4), (57, 43.8, 9, 1.6), (3, 46.6, 9, 1.4), (62, 50.6, 7, 1.3)], strength=1.0, drift=1, seed=5)],
        boat=dict(long=36, deck=14, aft=2, cab=9, up=4, shade=17, chairs=(2,), bulb=((2, 1),),
                  windows=[(2, 2, 0, 7, 'door'), (6, 5, 4, 3, 'lamp'), (13, 3, 4, 3, 'glass'), (17, 1, 4, 3, 'glass')]),
        at=(17, 55), dog=3, rope=[(53, 51), (56, 51.8), (60, 49.8), (63, 47)], fish=(4, 54), ring=(7, 59.0)),
}
# the fish by pose of the loop: (drawing, columns right and rows below its mark)
JUMP = {4: ('climb', 5, 1), 5: ('climb', 4, -3), 6: ('top', 2, -5), 7: ('top', 1, -5), 8: ('dive', -1, -2), 9: ('dive', -1, 2)}
# the dog by pose: (drawing, columns right of its place, turned round)
WALK = ([('sit', 2, 0)] * 7 + [('stand', 2, 0)] * 2 + [('step', 1, 0), ('stand', 0, 0), ('step', -1, 0)] + [('stand', -1, 0)] + [('bark', -1, 0)] * 2
        + [('stand', -1, 0)] * 2 + [('bark', -1, 0)] * 2 + [('stand', -1, 0)] * 3 + [('stand', 0, 1), ('step', 1, 1), ('stand', 2, 1)] + [('stand', 2, 0)] * 2
        + [('sit', 2, 0)] * 5)
SLACK = range(12, 21)                 # the poses with the mooring line a row slacker
RIPPLE = 13                           # the pose when a ripple leaves the bow


def sway(p, d):
    """How far the row d below the waterline has slid in the reflection at pose p: a pixel and back, once a loop, in pairs of rows
    that follow one another."""
    return int(round(0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS - 0.55 * (d // 2)))) * (1 if d // 2 % 2 else -1)


def ripple(im, x, y, t):
    """One soft ripple running out from the bow over the water on its near side, fading: t 0..1."""
    if not 0 <= t < 1:
        return
    r, strong = 3 + 9 * t, 0.85 * (1 - t) ** 0.7
    for c in range(max(0, int(x - r)), x + 2):
        u = (x + 1 - c) / (r + 1)
        q = int(round(y + 0.42 * r * math.sqrt(max(0, 1 - u ** 2))))
        for yy, colour, a in ((q, '#FFF6DC', strong), (q + 1, '#4C7C8C', 0.45 * strong)):
            if y < yy < N:
                im[yy, c] = im[yy, c] * (1 - a) + np.array(rgb(colour), float) * a


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P)
        for line, step, seed in P['far']:
            far_bank(T, line, step, seed, P['warm'][0])
        for B in P['banks']:
            bank(T, B, P['shore'])
        water(T, P['water'], P['shore'])
        _STILL[art] = T
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    H, (x0, row) = P['boat'], P['at']
    im = np.zeros((N, N, 3))
    still(art).lay(im)
    for M in P['mists']:
        lay_mist(im, mist(M, p), (P['warm'][0], 26))
    hull, bar = houseboat(H), rail(H)
    x1, x2, y1, y2 = x0 + 2, x0 + H['deck'], row - 4 - H['cab'], row - 4
    im[y1:y2, x1:x2] = 0.25 * im[y1:y2, x1:x2] + 0.75 * colours('ky_cove_far', np.array(4.6))     # plain haze behind the dog
    pose, dx, flip = WALK[p]
    pet = dog(pose, x0 + P['dog'] + dx, 0, p // 2 % 2, bool(flip))
    pet = {(x, row - 5 + y): c for (x, y), c in pet.items()}
    # the reflection: the boat upside down, deeper along its own ramps, fading and broken with depth
    for (x, up), (name, s) in hull.items():
        y = row + 1 + int(round(up * 0.72))
        d = y - row
        if y >= N:
            continue
        slip = int(round(1.1 * math.sin(d * 1.1 + 0.8 * (d // 2)))) if d > 2 else 0
        xx = x0 + x + slip + (sway(p, d) if d > 1 else 0)
        if d > 2 and vn(np.float64((x0 + x + slip) * 0.45), np.float64(d // 1 * 1.7), 1.6, 3) > 0.80 - 0.02 * d:
            continue
        a = 0.86 - 0.022 * d
        if 0 <= xx < N:
            im[y, xx] = im[y, xx] * (1 - a) + colours(name, np.array(max(0, 0.72 * s - 0.2))) * a
    if 'ring' in P:
        rx, ry = P['ring']
        ring(im, rx, ry, (p - 9) / 10)
    ripple(im, x0, row, (p - RIPPLE) / 9)
    draw = JUMP.get(p)
    if draw:
        rows, fx, fy = FISH[draw[0]], P['fish'][0] + draw[1], P['fish'][1] + draw[2]
        for j, line in enumerate(rows):
            for i, ch in enumerate(line):
                if ch != '.' and 0 <= fx + i < N and fy + j < P['ring'][1] + 1:
                    im[fy + j, fx + i] = rgb(SCALE[ch])
    line = [(x, y + (p in SLACK and 0 < i < len(P['rope']) - 1)) for i, (x, y) in enumerate(P['rope'])]
    for x in range(line[0][0], line[-1][0] + 1):         # the mooring line
        im[int(round(float(curve(line, x)))), x] = colours('ky_oak', np.array(8.4))
    for part in (bar, hull):
        for (x, up), (name, s) in part.items():
            im[row - up, x0 + x] = colours(name, np.array(float(s)))
        if part is bar:
            for (x, y), c in pet.items():
                im[y, x] = rgb(c)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'cove')


if __name__ == '__main__':
    skies = {'sunrise': [(y, pk.shade('ky_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = set(FUR.values()) | set(SCALE.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
