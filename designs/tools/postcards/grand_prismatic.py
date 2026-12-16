"""grand-prismatic: Grand Prismatic Spring in Yellowstone seen from the overlook hill, for the Wyoming series on a 64x64 LED panel.

The picture. One huge pool fills the width: a deep blue heart, then turquoise, green and a yellow rim, lopsided, its rings of unlike width. Orange and rust runoff spreads from the rim over pale sinter in long ragged
channels that fork and bend down the slope toward us; on the far side there is only a thin ragged edge. Behind it a boardwalk crosses the sinter with seven tiny visitors, whose size tells how big the pool is. Beyond stand
a dark belt of lodgepole pines and low blue hills under a clear sky, and in the art version a few pine tips rise at the foot of the hill we stand on.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Thin veils of steam lie over the pool, tinted by the colour under them. A breath of wind draws them aside, and the blue heart clears and glows
while small ripples run out to the rim; on the boardwalk one visitor stops to take a picture and a child points; then new steam gathers and the visitors stroll back.

The face. The same pool lower on the panel, a little flatter, under an even morning sky. Nothing at x 10-54 above row 28 changes.

Helpers of its own: `Pool` (rings from one hand-laid outline, seen at a slant), `channels` (forking runoff from hand-laid lines), `veil` (steam tinted by what lies beneath), `visitor`."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'grand-prismatic'
FRAMES, SPEED = 48, 200
META = {"title": "Grand Prismatic Spring", "category": "nature",
        "description": "Steam drifts over the giant blue, green and orange hot spring of Yellowstone in Wyoming while tiny visitors stroll along the boardwalk. "
                       "#wyoming #yellowstone #pixelart"}
# the Wyoming series' day pair, dark on pale: a clock in night blue and a date in deep plum
TEXT = ('#0E1C52', '#520C3A')

# The series' ramps (from teton_meadow.py), shadow .. full light, 11 steps (0-10), and two of this design's own.

pk.register_ramps({
    # high clear day sky: deep blue (0-1), sky blue (2-4), pale blue (5-6), silver (7-8), cream (9-10)
    'wy_day': pk.make_ramp(['#2E74D0', '#509AE8', '#82BEF6', '#B4DCFA', '#DEEEF8', '#FFF6E2']),
    # cloud, mist and steam: blue shade (0-2), silver blue (3-5), pearl (6-7), rose white (8), warm white (9-10)
    'wy_cloud': pk.make_ramp(['#5C74BC', '#86A0DA', '#B2C2EC', '#DCDAF2', '#FBE4E2', '#FFFAEE']),
    # mountain rock, granite, grey stone, blue-grey: navy shade (0-2), slate blue (3-4), blue grey (5-6), pale (7-8), sunlit (9-10)
    'wy_rock': pk.make_ramp(['#18264E', '#2E4678', '#4E6CA0', '#7C98C2', '#B2C6DC', '#F2EEE6']),
    # pine and spruce: ink blue (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'wy_pine': pk.make_ramp(['#0E1C46', '#123C5A', '#1C6258', '#408C56', '#90BC60', '#F0E694']),
    # balsamroot yellow: rust heart (0-1), orange (2-3), gold (4-5), yellow (6-7), pale (8-10)
    'wy_balsam': pk.make_ramp(['#8A3A3C', '#D06E24', '#F6A41C', '#FFCC30', '#FFE76C', '#FFFAC8']),
    # travertine, pale stone, bare sand: blue shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), white (9-10)
    'wy_travertine': pk.make_ramp(['#5A64A6', '#8C8CC6', '#C6AECE', '#F0CEBC', '#FFE8C0', '#FFFBEA']),
    # hot-spring orange: brown red (0-1), rust (2-3), orange (4-5), amber (6-7), yellow (8), pale edge (9-10)
    'wy_spring_orange': pk.make_ramp(['#6A2444', '#B03C34', '#EC6A24', '#FF9C34', '#FFCC5C', '#FFF0B0']),
    # hot-spring water: deep blue heart (0-2), blue (3-4), turquoise (5-6), aqua green (7-8), yellow green edge (9-10)
    'wy_spring_blue': pk.make_ramp(['#0A2A78', '#0C56B4', '#128CD4', '#30C0CC', '#84E4BC', '#F0FAB8']),
    # weathered logs, bark, boards, reins: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'wy_log': pk.make_ramp(['#2A1C4A', '#58345A', '#8E5850', '#C48A60', '#EEC088', '#FFECC4']),
    # animal coats and hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8), cream (9-10)
    'wy_coat': pk.make_ramp(['#1E143A', '#4C2844', '#8A4840', '#C27C4A', '#EAB47C', '#FFECCC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'wy_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'wy_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'wy_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # the spring's shallows: turquoise (0-1), jade (2-3), leaf green (4-5), lime (6), yellow rim (7-8), amber (9-10)
    'wy_prismatic_rim': pk.make_ramp(['#1AA4C0', '#22B898', '#5CC86C', '#BEDC50', '#FFDC48', '#FFB034']),
    # steam, by what lies under it: clear blue over the heart (0), aqua (3), mint (5), butter (7), peach over the orange (10)
    'wy_prismatic_steam': pk.make_ramp(['#A4CCFA', '#A8E2F4', '#C6F0DC', '#FAF0C0', '#FFE0C0', '#FFD2B4']),
})
FINE = ('wy_day',)          # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='wy_dawn'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or a fire."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def far_pines(T, line, tall=2.4, step=2.4, seed=1, light=0.0):
    """A far belt of pines: line, its foot as (column, row) points; a closed dark band with a soft uneven top, never single tips."""
    foot = np.round(np.interp(XX, *zip(*line)))
    top = foot - np.round(tall * (0.65 + 0.75 * vn(XX, 0 * XX, 3.4, seed)))
    row = top[0].copy()
    row[1:-1] = np.maximum(row[1:-1], np.minimum(top[0, :-2], top[0, 2:]))                # no tip one column wide
    top = np.broadcast_to(row, (N, N))
    T.put((YY >= top) & (YY <= foot), 'wy_pine', whole(step + light + 0.9 * (YY == top) + 0.8 * (vn(XX, YY, 2.2, seed + 3) - 0.5), 2))


def pine(T, x, foot, tall, wide=None, seed=0, light=0.0, sun=-1, bare=0.14):
    """A narrow lodgepole pine or spruce: drooping boughs on alternate sides at unlike heights round a hidden stem, lit toward the sun (-1 left, 1 right), a short bare trunk. light=-3 or so at dusk."""
    wide = wide or max(2, tall * 0.44)
    crown = int(round(tall * (1 - bare)))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'wy_log', max(0.6, 3.0 + light))
            continue
        u = (j + 1) / crown
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                edge = q >= reach - 0.8
                T.dot(x + side * q, y, 'wy_pine', whole(3.8 + (1.6 if side == sun else -1.0) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + (0.7 if edge and side == sun else 0) + light, 1))


# ---- the spring

def stroke(pts, w0, w1, n=90):
    """A tapering brush along a smooth line through (x, row) points: how deep each pixel lies inside it, in shares of its half width (1 on the line, 0 at the edge, less outside)."""
    P = np.array(pts, float)
    t = np.linspace(0, len(P) - 1, n)
    i = np.clip(np.floor(t).astype(int), 0, len(P) - 2)
    f = (t - i)[:, None]
    m = np.gradient(P, axis=0)
    q = ((2 * f ** 3 - 3 * f ** 2 + 1) * P[i] + (f ** 3 - 2 * f ** 2 + f) * m[i] + (3 * f ** 2 - 2 * f ** 3) * P[i + 1] + (f ** 3 - f ** 2) * m[i + 1])
    best = np.full((N, N), -9.0)
    for k, (x, y) in enumerate(q):
        w = w0 + (w1 - w0) * k / (n - 1)
        best = np.maximum(best, 1 - np.hypot(XX - x, (YY - y) * 1.5) / w)          # flattened: the ground is seen at a slant
    return best


class Pool:
    """The pool as rings inside one hand-laid outline. rim: (degrees, share of the half width) round it, 0 right and 90 toward us; the heart lies off the middle."""

    def __init__(self, at, half, near, far, rim, heart):
        self.x, self.y = at
        u, v = (XX - self.x) / half, (YY - self.y) / np.where(YY > self.y, near, far)
        self.angle = np.degrees(np.arctan2(v, u)) % 360
        a, r = zip(*rim)
        edge = np.interp(self.angle, a + (a[0] + 360,), r + (r[0],))
        jog = 0.6 * vn(XX, YY * 1.7, 8.0, 11) + 0.4 * vn(XX, YY * 1.7, 3.4, 12) - 0.5
        self.out = np.hypot(u, v) / edge                                            # 1 on the rim
        hu, hv = (XX - self.x - heart[0]) / half, (YY - self.y - heart[1]) / np.where(YY > self.y + heart[1], near, far)
        mid = np.hypot(hu, hv) / edge
        k = np.clip(self.out, 0, 1) ** 2
        self.ring = self.out * k + mid * (1 - k) + 0.30 * jog * np.clip(1.15 - self.out, 0, 1)                       # the rings lean from the heart's middle to the rim's


def rings(T, P, glow=0.0, p=0):
    """Lay the rings; glow: 0 to 1, how brightly the cleared heart shines."""
    r = P.ring
    wave = np.zeros((N, N))
    for start, side in ((11, 60), (15, 118), (20, 78)):
        q = 0.50 + 0.065 * (p - start)                                              # a small ripple runs out to the near rim
        if 0.5 <= q <= 1.0:
            wave += (np.abs(P.out - q) < 0.034) * (np.abs(P.angle - side) < 34) * (vn(P.angle / 9, 0 * XX, 1.0, start) > 0.34)
    for least, ramp, step in ((0.0, 'wy_spring_blue', 1.0), (0.34, 'wy_spring_blue', 2.2), (0.54, 'wy_spring_blue', 3.6), (0.69, 'wy_prismatic_rim', 0.4),
                              (0.83, 'wy_prismatic_rim', 2.4), (0.895, 'wy_prismatic_rim', 4.6), (0.945, 'wy_prismatic_rim', 7.4)):
        s = step + 1.7 * wave
        if ramp == 'wy_spring_blue':
            s = s + glow * np.clip(1.35 - 1.6 * r, 0, 1.2)
        T.put((P.out < 1) & (r >= least), ramp, s)


# how far the runoff reaches by direction: (degrees, columns), 90 toward us. Almost nothing on the far side, long tongues down the slope to the left and toward us
REACH = [(0, 9.0), (22, 15.0), (44, 9.0), (62, 15.0), (80, 7.0), (98, 13.0), (112, 8.0), (130, 19.0), (150, 13.0), (168, 12.0), (190, 8.0), (215, 2.6), (262, 1.6), (300, 1.8), (335, 4.0)]


def glints(T, rows, glow):
    """Level dashes of light on the cleared heart: rows of (column, row, length), each rising with the glow."""
    for i, (x, y, long) in enumerate(rows):
        k = float(ease(glow * 1.6 - 0.12 * i))
        for q in range(x, x + long):
            if T.names[T.name[y, q]] == 'wy_spring_blue':
                T.step[y, q] = min(4.8, T.step[y, q] + 2.4 * k)


def channels(T, P, rays, seed=4):
    """The runoff: a mat of rust and orange that ends in long ragged tongues bending down the slope, thin amber streams along it, and hand-laid channels (points, width at the rim, width at the end) that fork."""
    on = P.out >= 1
    d = (P.out - 1) * 24.0
    a, r = zip(*REACH)
    far = np.interp(P.angle, a + (360,), r + (r[0],))
    lie = P.angle + np.where(P.angle < 78, -1.1, 1.1) * d                          # the tongues bend outward as they fall
    tongue = np.clip(1.7 * (0.55 * vn(lie / 7.5 + 40, d / 13, 1.0, seed) + 0.45 * vn(lie / 4.0 + 40, d / 9, 1.0, seed + 1)) - 0.35, 0, 1)
    depth = np.where(on, 1 - d / (far * (0.10 + 1.5 * tongue) + 0.6), -9.0)
    thread = vn(lie / 3.6 + 9, d / 10, 1.0, seed + 2)
    main, bank = np.full((N, N), -9.0), np.full((N, N), -9.0)
    for pts, w0, w1 in rays:                                                       # each stream in its own ragged bank of rust, broad at the rim and worn away down the slope
        main = np.maximum(main, stroke(pts, w0, w1))
        bank = np.maximum(bank, stroke(pts, 2.7 * w0, 0.6 * w1) + 0.9 * (vn(XX, YY * 1.4, 2.4, seed + 5) - 0.5))
    stain = np.where(on, 1 - d / (far * (0.5 + 1.9 * tongue) + 1.5), -9.0)
    T.put(on & (np.maximum(stain, bank + 0.5) > 0.0) & (T.name == T.index('wy_travertine')), 'wy_travertine', np.clip(T.step - 1.2, 3.6, 10))
    T.put(on & ((depth > 0.0) | (bank > 0.12)), 'wy_spring_orange', 2.4 + 1.0 * (thread > 0.6))
    T.put(on & ((depth > 0.36 - 0.5 * (thread - 0.5)) | (bank > 0.42) | (main > 0.2)), 'wy_spring_orange', 4.2)
    T.put(on & ((depth > 0.66 - 0.6 * (thread - 0.5)) | (main > 0.5)), 'wy_spring_orange', 5.4)
    T.put(on & ((depth > 0.5) & (thread > 0.66) | (main > 0.8)), 'wy_spring_orange', 6.8)


# ---- steam

def tint(T):
    """The steam's tint over each pixel, a step of wy_prismatic_steam, from the ramp and step beneath."""
    s = np.full((N, N), 9.0)
    for name, at in (('wy_spring_blue', lambda v: 0.5 * v), ('wy_prismatic_rim', lambda v: 2.6 + 0.6 * v), ('wy_spring_orange', lambda v: 9.6 + 0 * v), ('wy_pine', lambda v: 1.6 + 0 * v),
                     ('wy_rock', lambda v: 0.8 + 0 * v), ('wy_day', lambda v: 1.0 + 0 * v)):
        if name in T.names:
            on = T.name == T.index(name)
            s[on] = at(T.step)[on]
    for _ in range(3):
        q = np.pad(s, 1, mode='edge')
        s = (q[:-2, 1:-1] + q[2:, 1:-1] + q[1:-1, :-2] + q[1:-1, 2:] + 2 * s) / 6
    return np.round(s)


def puff(x, y, long, deep, k, seed, lean=0.42):
    """One veil: a long thin cloud leaning up to the right, its ragged texture moving with it."""
    u, v = XX - x, YY - y
    a, b = u * math.cos(lean) - v * math.sin(lean), u * math.sin(lean) + v * math.cos(lean)
    b = b - 1.5 * np.sin(a / 5.0 + seed)
    return k * np.exp(-1.3 * (a / long) ** 2 - 1.3 * (b / deep) ** 2) * (0.20 + 1.45 * vn(a / 3.0 + 50, b + 50, 2.2, seed))


def veil(p, plan):
    """How thick the steam is at pose p. Veils rest over the pool, are drawn off by the wind, and others gather in their places; small plumes climb from the far rim all the time."""
    thick = np.zeros((N, N))
    for i, (x, y, long, deep, k) in enumerate(plan['veils']):
        go, back = float(ease((p - 5 - i) / 10)), float(ease((p - 18 - i) / 12))
        if go < 1:
            thick += puff(x + 26 * go, y - 9 * go, long * (1 + 0.3 * go), deep, k * (1 - float(ease((go - 0.15) / 0.8))), i)
        if back > 0:
            thick += puff(x - 9 * (1 - back), y + 2 * (1 - back), long, deep, k * back, i)
    for i, (x, y, k) in enumerate(plan['plumes']):
        for half in (0, 0.5):
            t = (p / BEATS + i * 0.29 + half) % 1
            thick += puff(x + 11 * t, y - 12 * t, 4 + 5 * t, 2.2 + 1.8 * t, k * math.sin(math.pi * t) ** 0.7, i + 5 + int(2 * half), 0.8)
    return thick


def steamed(im, T, thick):
    """Lay the steam over the picture im in six even strengths, so that the pool always shows through."""
    a = np.zeros((N, N))
    for least, k in ((0.16, 0.10), (0.26, 0.20), (0.38, 0.31), (0.52, 0.42), (0.68, 0.53), (0.95, 0.66)):
        a[thick > least] = k
    c = colours('wy_prismatic_steam', tint(T))
    dark = np.isin(T.name, [T.index('wy_pine'), T.index('wy_rock')])
    c[dark] = colours('wy_cloud', np.full((N, N), 6.4))[dark]                      # over the dark pines it is pearl, and shows best
    pale = T.name == T.index('wy_travertine')
    c[pale] = colours('wy_cloud', np.full((N, N), 8.0))[pale]
    return im * (1 - a[..., None]) + c * a[..., None]


# ---- the boardwalk and its visitors

# h hair, s skin, c coat, t legs, a a hand, k a camera
VISITOR = {'photo': ['hsk', 'cca', 'cc.', 'tt.'], 'child': ['hs', 'cc', 'tt'], 'point': ['hs.s', 'ccc.', 'tt..'],
           'still': ['hs', 'cc', 'cc', 'tt'], 'step': ['hs', 'cc', 'cc', 't.'], 'pass': ['hs', 'cc', 'cc', '.t']}
COATS = {'red': ('wy_warm', 3.8), 'yellow': ('wy_balsam', 6.4), 'blue': ('wy_cool', 4.0), 'white': ('wy_cloud', 9.6), 'orange': ('wy_warm', 5.6), 'green': ('wy_pine', 5.2)}


def visitor(T, x, foot, look, pose='still', flip=False):
    """A visitor of 3 or 4 rows with the feet on row `foot`: look (coat, hair step, skin step, legs)."""
    coat, hair, skin, legs = look
    rows = VISITOR[pose]
    T.sprite(rows, x - (len(rows[0]) - 2 if flip else 0), foot, {'h': ('wy_coat', hair), 's': ('wy_skin', skin), 'c': COATS[coat], 't': ('wy_cool', legs), 'a': ('wy_skin', skin), 'k': ('wy_rock', 0.6)}, flip=flip)


LOOKS = [('red', 1.0, 8.0, 2.2), ('yellow', 3.4, 8.4, 2.6), ('blue', 0.4, 4.4, 1.0), ('white', 2.0, 7.4, 2.8), ('orange', 0.4, 5.2, 1.6), ('green', 4.2, 8.6, 2.0), ('yellow', 1.0, 7.8, 3.4)]


def walk(p, home, far, out, back):
    """Where a stroller is at pose p: from `home` to `far` from pose `out` on, one column a pose, and home again from pose `back` on. Returns (column, moving, facing left)."""
    n = abs(far - home)
    d = 1 if far > home else -1
    if out <= p < out + n:
        return home + d * (p - out), True, d < 0
    if back <= p < back + n:
        return far - d * (p - back), True, d > 0
    if out + n <= p < back:
        return far, False, d < 0
    return home, False, d < 0


def people(T, p, plan):
    foot = lambda x: int(np.round(np.interp(x, *zip(*plan['walk'])))) - 1
    for i, (home, far, out, back) in plan['strollers']:
        x, moving, left = walk(p, home, far, out, back)
        pose = ('step', 'pass')[p % 2] if moving else 'still'
        if i == 0 and not moving and out < p < back:
            pose, left = 'photo', True                                              # stops to take a picture
        visitor(T, x, foot(x), LOOKS[i], pose, left)
    for i, x, pose, left in plan['standing']:
        if pose == 'child' and 13 <= p <= 19:
            pose = 'point'
        visitor(T, x, foot(x), LOOKS[i], pose, left)


def boardwalk(T, line):
    y = np.round(np.interp(XX, *zip(*line)))
    T.put(YY == y, 'wy_travertine', 9.4)
    T.put(YY == y + 1, 'wy_log', 1.6 + 1.6 * ((XX % 5) > 0))


# ---- the picture

RIM = [(0, 1.02), (12, 1.05), (28, 1.06), (44, 0.98), (60, 0.93), (78, 0.97), (100, 1.07), (122, 1.10), (142, 1.03), (160, 0.96), (180, 0.93), (200, 0.98), (222, 1.06), (246, 1.04), (268, 0.95), (290, 0.94), (315, 0.99), (340, 1.00)]
PLAN = {
    True: dict(
        sky=[(0, 1.25), (8, 4.0)], hills=[(0, 5), (9, 3), (18, 4), (30, 6), (41, 5), (52, 2), (63, 3)], pines=[(0, 11), (20, 10), (44, 11), (63, 10)], tall=3.8,
        pool=dict(at=(31, 34), half=27.0, near=13.5, far=12.0, heart=(-5, 1.0)), walk=[(0, 19), (12, 18), (34, 17), (50, 18), (63, 20)],
        rays=[([(9, 42), (5, 47), (2, 51), (-4, 55)], 2.2, 1.4), ([(5, 47), (8, 53), (5, 59), (8, 67)], 1.7, 1.0), ([(20, 47), (18, 53), (22, 59), (19, 67)], 2.2, 1.0), ([(47, 52), (53, 55), (54, 61)], 1.3, 0.6), ([(28, 48), (30, 52), (28, 55)], 1.6, 0.6),
              ([(37, 47), (36, 52), (38, 56), (36, 61)], 1.8, 0.6), ([(45, 46), (48, 51), (46, 56), (50, 61), (49, 67)], 2.2, 1.0), ([(54, 43), (59, 48), (66, 51)], 2.0, 1.3), ([(5, 34), (1, 35), (-4, 38)], 1.6, 1.2)],
        veils=[(21, 33, 12, 4.4, 0.92), (45, 29, 14, 4.2, 1.0), (33, 41, 12, 3.0, 0.76), (11, 42, 8, 3.0, 0.72)], plumes=[(40, 20, 2.1), (49, 21, 1.8)],
        glints=[(19, 31, 3), (27, 33, 7), (22, 37, 4), (34, 39, 2)], tips=[(59, 69, 17, 2), (64, 70, 13, 5), (53, 70, 10, 3)],
        strollers=[(0, (37, 43, 3, 23)), (4, (57, 68, 4, 18)), (2, (8, 15, 6, 22))],
        standing=[(3, 24, 'still', False), (6, 27, 'child', False), (5, 31, 'still', True), (1, 48, 'still', True)]),
}
PLAN[False] = dict(
    PLAN[True], sky=[(0, 2.0), (12, 3.0), (24, 4.75), (28, 5.5)], hills=[(0, 23), (9, 22), (20, 25), (33, 25), (46, 24), (56, 20), (63, 21)], pines=[(0, 30), (20, 29), (44, 30), (63, 29)], tall=3.4,
    pool=dict(at=(31, 49), half=27.0, near=10.5, far=10.0, heart=(-5, 0.8)), walk=[(0, 37), (12, 36), (34, 35), (50, 36), (63, 38)],
    rays=[([(9, 55), (4, 58), (2, 66)], 1.8, 1.3), ([(20, 57), (17, 61), (20, 67)], 1.7, 0.9), ([(44, 56), (48, 60), (46, 67)], 1.7, 0.9), ([(54, 54), (59, 57), (66, 59)], 1.8, 1.2), ([(5, 48), (1, 49), (-4, 51)], 1.5, 1.2)],
    veils=[(21, 48, 12, 4.0, 0.92), (45, 44, 14, 3.8, 1.0), (34, 54, 12, 2.6, 0.76), (11, 55, 8, 2.6, 0.72)], plumes=[(40, 39, 2.1), (50, 40, 1.8)], glints=[(19, 46, 3), (27, 48, 7), (22, 51, 4), (35, 52, 2)], tips=[])


_STILL = {}


def ground(art):
    """Everything behind the pool that never changes."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='wy_day')
    crest = np.round(np.interp(XX, *zip(*P['hills'])) - 1.0 * (vn(XX, 0 * XX, 6.0, 3) - 0.5))
    foot = np.interp(XX, *zip(*P['pines']))
    T.put(YY >= crest, 'wy_rock', whole(5.0 + 0.8 * (YY == crest) - 0.9 * (vn(XX + YY, YY, 4.0, 5) > 0.5), 1))
    far = np.clip((YY - foot) / 10, 0, 1)
    T.put(YY >= foot, 'wy_travertine', whole(4.3 + 1.6 * far + 1.6 * (vn(XX / 2.4, YY, 2.6, 8) - 0.5), 1))
    far_pines(T, P['pines'], P['tall'], 2.6, seed=9)
    boardwalk(T, P['walk'])
    _STILL[art] = T
    return T


def scene(art, p=0):
    P = PLAN[art]
    B = ground(art)
    T = Tones()
    T.step, T.name, T.names = B.step.copy(), B.name.copy(), list(B.names)
    pool = Pool(**P['pool'], rim=RIM)
    channels(T, pool, P['rays'])
    boardwalk(T, P['walk'])
    glow = float(ease((p - 8) / 6) - ease((p - 19) / 9))
    rings(T, pool, glow, p)
    glints(T, P['glints'], glow)
    return T


def frame_at(p, art):
    P = PLAN[art]
    T = scene(art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    thick = veil(p, P)
    if not art:
        thick = thick * np.where(YY < 29, np.clip((XX - 55) / 4, 0, 1), 1) * (YY > 18)            # nothing moves beside the clock
    im = steamed(im, T, thick)
    over = Tones()
    for x, foot, tall, seed in P['tips']:
        pine(over, x, foot, tall, seed=seed, light=-1.2)
    people(over, p, P)
    over.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'spring')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('wy_day', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
