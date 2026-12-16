"""pizza-slice-window: A Slice to Go, a pizza window at night, for the New York series.

The picture. We stand at a small pizza window on a dark street. A huge New York slice, its crust folded up a little so that its sides rise, is held by the crust over a fluted white paper plate:
gold cheese with browned blisters, broken streaks of tomato, six unlike rounds of pepperoni, two basil leaves, a thread of oily shine. Its tip droops, and molten cheese hangs in three sagging
strands from its cut side to the plate. Behind the glass a steel deck oven glows, and a pizza maker in white with a plain cap holds a long wooden peel with a pie on it. White boxes are stacked
beside the oven, two plain shakers stand on the counter, and one small lamp lights the blue-violet tiles of the street wall. There is no name, price or writing anywhere.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, so 32 poses). Frame 0: the slice in the air, three strands stretched. It rises further, the strands thin, the one by the
tip gives way and draws back to its two ends; the slice settles on the plate with its tip over the edge, rests, and is lifted again to where it began. Meanwhile the peel slides the pie to the back
of the oven and out again, the oven's glow swells once and steam climbs.

The face. The window lies lower, the slice is a little smaller, flatter and turned more level, and the clock and date stand on plain dark tiles. Nothing at x 10-54 above row 28 changes.

How it is made. The slice is one small solid (`shape`, `skin`, `solid`): `shape` places every point of its skin, folded, drooping and raised; `skin` says what lies there (cheese, tomato, pepperoni
placed by hand in `ROUNDS`, basil in `LEAVES`); `solid` adds the cut sides and the rolled rim, looks at it from a `View`, and gives each pixel whole to the material that covers most of it, in whole
ramp steps. So a lifted slice is the same slice. `strands` are laid by hand from the cut side to the plate. The hand is two sprites: `BACK` behind the crust, `THUMB` (a finger and the thumb) over it.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pizza-slice-window'
FRAMES, SPEED = 48, 200
META = {"title": "A Slice to Go", "category": "creative",
        "description": "A pizza window at night: a huge folded slice lifts off its paper plate, the cheese stretches, and the oven glows behind. "
                       "#newyork #pizza #pixelart"}
# the series' dusk and night pair (brooklyn_bridge_dawn.py), light on dark: a copper-green clock and a lamplight date
TEXT = ('#CFF7E4', '#FFCB86')

pk.register_ramps({
    # the series' ramps (brooklyn_bridge_dawn.py)
    # dusk and night sky: ink blue (0-2), indigo (3-4), violet (5-6), orchid (7), rose ember (8-10)
    'ny_dusk': pk.make_ramp(['#0C1236', '#1B2458', '#383C84', '#68549E', '#A868A4', '#E8908C', '#FFC890']),
    # weathered wood and planks: violet-brown (0-2), brown (3-4), warm plank (5-6), pale plank (7-8), cream (9-10)
    'ny_wood': pk.make_ramp(['#281844', '#4E2E52', '#844E54', '#B87E5E', '#E8B880', '#FFECBE']),
    # black iron, fire escapes and rails: ink (0-2), blue-violet iron (3-5), worn edge (6-7), warm edge (8-10)
    'ny_iron': pk.make_ramp(['#0E0E2C', '#1E2048', '#363C6C', '#625E90', '#B08894', '#FFD49C']),
    # copper-green, statue and roofs: deep teal (0-2), verdigris shade (3-4), verdigris (5-6), mint (7-8), sunlit (9-10)
    'ny_copper': pk.make_ramp(['#143854', '#1E6474', '#389488', '#70C0A0', '#B8E2BA', '#FCF6CC']),
    # lamps and lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ny_lamp': pk.make_ramp(['#301648', '#782C50', '#C85240', '#F8943C', '#FFD068', '#FFF6D0']),
    # pavement and walls under a lamp: night violet (0-2), plum (3-4), rose-brown (5-6), amber (7-8), cream (9-10)
    'ny_lamplit': pk.make_ramp(['#161640', '#36285C', '#6C3C64', '#B06454', '#F0A458', '#FFE4A4']),
    # bread, pizza crust and baking: burnt plum (0-1), dark crust (2-3), crust (4-5), gold (6-7), pale crumb (8-10)
    'ny_crust': pk.make_ramp(['#4A1C34', '#8C3C2C', '#CC6C28', '#F0A038', '#FFD070', '#FFF2C4']),
    # tomato red: wine (0-1), deep red (2-3), tomato (4-6), orange-red light (7-8), shine (9-10)
    'ny_tomato': pk.make_ramp(['#4C1038', '#9A1C34', '#DC3028', '#FA5C34', '#FF9C64', '#FFE4C0']),
    # white paint: blue shade (0-2), lilac-blue (3-5), lilac-white (6), warm white (7-10)
    'ny_white': pk.make_ramp(['#4A5C9C', '#7C90C8', '#AEBCE2', '#DCD8E8', '#FCE8D4', '#FFFAE8']),
    # new leaf, street trees in June: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'ny_leaf': pk.make_ramp(['#0E3A4C', '#146450', '#2C9048', '#6CBC44', '#BCDC54', '#F8F2A0']),
    # this design's own. Melted cheese: browned (0-2), orange gold (3-4), gold (5-6), yellow (7-8), oily shine (9-10)
    'ny_pizza_cheese': pk.make_ramp(['#8A3414', '#CC6A14', '#F49C1C', '#FFC434', '#FFE278', '#FFF8D4']),
    # pepperoni: wine (0-2), deep red (3-5), red (6-7), oily edge (8-10)
    'ny_pizza_pepperoni': pk.make_ramp(['#4A0E24', '#7E1622', '#B02A22', '#D4482C', '#F4824A', '#FFC890']),
    # skin: plum shade (0-2), brown (3-4), tan (5-7), light (8-10)
    'ny_pizza_skin': pk.make_ramp(['#4A2042', '#7C3E4C', '#AC6254', '#D28C70', '#ECB898', '#FFE2CA']),
})
FINE = ('ny_dusk',)          # ramps laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


# ---- the slice: a small solid, seen from above and in front, laid in panel pixels (X right, Y away from us, Z up)

SUB = 5                                                          # samples to a pixel's side
MATS = ['ny_crust', 'ny_pizza_cheese', 'ny_tomato', 'ny_pizza_pepperoni', 'ny_leaf']
CRUST, CHEESE, SAUCE, PEPPERONI, BASIL = range(5)
# pepperoni by hand: (how far from the crust 0 .. 1, how far across in pixels, radius, how stretched, turn)
ROUNDS = [(0.20, 5.6, 3.7, 1.00, 0.0), (0.27, -5.4, 3.5, 0.86, 0.5), (0.42, 1.2, 3.6, 0.94, 1.0), (0.585, -4.3, 3.0, 1.0, 0.0), (0.635, 3.7, 2.9, 0.88, 0.8), (0.79, -0.4, 2.5, 0.92, 0.2)]
LEAVES = [(0.315, 8.6, 3.0, 1.35, 0.7), (0.53, -0.9, 2.5, 1.1, -0.5)]


class View:
    """Where the slice lies: its panel place, how steeply we look down (degrees), its size, the way it points (degrees) how high it is lifted (1: 13 pixels at the crust) and how steeply its far side stands up."""

    def __init__(self, x, y, down, size, turn, high, far):
        self.x, self.y, self.size, self.turn, self.high, self.far = x, y, size, math.radians(turn), high, far
        self.s, self.c = math.sin(math.radians(down)), math.cos(math.radians(down))

    def at(self, X, Y, Z):
        return self.x + self.size * X, self.y - self.size * (Y * self.s + Z * self.c)

    def near(self, Y, Z):
        return Z * self.s - Y * self.c


LONG, WIDE, NEAR, BACK_SET = 38.0, 17.5, 0.55, 16.5   # the slice's length, half its width at the crust, how steeply its near side stands up, where its crust lies


def shape(view, t, v, lift):
    """The place of the slice's top skin t from the crust (0) to the tip (1) and v pixels across (minus toward us), held `lift` (0 .. 1) off the plate."""
    a, TURN = t * LONG, view.turn
    far = np.where(v > 0, view.far, NEAR)                            # the fold: the far side stands up steeply, the near one a little
    fold = np.hypot(v, 2.2) - 2.2
    side = v * np.sqrt(1 - 0.45 * far ** 2)
    up = 0.9 + far * fold * (0.75 + 0.25 * (1 - t))
    up = up + lift * view.high * (13.0 * (1 - t) ** 1.15 + 4.0)              # raised by the crust, the tip last
    up = up - (5.6 + 0.5 * lift) * np.clip((t - 0.66) / 0.34, 0, 1) ** 2 + lift * 1.6 * np.sin(math.pi * t)
    a = a - 2.2 * lift - 1.4 * np.clip((t - 0.66) / 0.34, 0, 1) ** 2
    a = a - BACK_SET
    return a * math.cos(TURN) - side * math.sin(TURN), a * math.sin(TURN) + side * math.cos(TURN), up


def spot(u, v, rows):
    """How far each place lies from the middle of the nearest round: (distance as a share of its radius, which one)."""
    best, who = np.full(u.shape, 9.0), np.zeros(u.shape, int)
    for i, (t, c, r, squash, turn) in enumerate(rows):
        dx, dy = u - t * LONG, v - c
        d = np.hypot(dx * math.cos(turn) + dy * math.sin(turn), (dy * math.cos(turn) - dx * math.sin(turn)) / squash) / r
        who, best = np.where(d < best, i, who), np.minimum(best, d)
    return best, who


def skin(t, v):
    """What lies at each place of the top: (material, step), before the light."""
    u = t * LONG
    mat = np.full(u.shape, CHEESE)
    step = 6.3 + 1.7 * (vn(u, v + 40, 4.2, 3) - 0.5) + 0.9 * (vn(u, v + 40, 2.0, 5) - 0.5)
    brown = vn(u + 3, v + 40, 2.5, 8)                            # blisters, a browned middle in a soft ring
    step = np.where(brown > 0.76, 3.0, np.where(brown > 0.67, 4.8, step))
    red = ((vn(u * 0.55, v + 40, 2.4, 21) > 0.78) & ((v < 6) | (u > 20))) | (u < 2.2 + 3.0 * vn(v + 40, 0 * v, 2.6, 2))
    mat, step = np.where(red, SAUCE, mat), np.where(red, 5.4 - 1.2 * (u < 3.4), step)
    d, who = spot(u, v, ROUNDS)
    on = d < 1
    tone = 5.6 + 1.2 * (vn(u + 9, v + 40, 1.5, 31) - 0.5)
    tone = np.where(d > 0.74, 3.4, tone)
    mat, step = np.where(on, PEPPERONI, mat), np.where(on, tone, step)
    step = np.where(~on & (d < 1.22) & (mat == CHEESE), step - 1.2, step)          # a moat of shade round each
    for i, (a, c, r, squash, turn) in enumerate(LEAVES):
        dx, dy = u - a * LONG, v - c
        p, q = dx * math.cos(turn) + dy * math.sin(turn), dy * math.cos(turn) - dx * math.sin(turn)
        leaf = np.abs(q) < squash * np.clip(1 - (p / r) ** 2, 0, 1)
        mat, step = np.where(leaf, BASIL, mat), np.where(leaf, np.where(np.abs(q) < 0.34, 7.4, 5.0 - 1.4 * (q < 0)), step)
    return mat, step


def solid(view, lift):
    """The slice as a painting."""
    P = []
    t, s = np.meshgrid(np.linspace(0.06, 1, 420), np.linspace(-1, 1, 320), indexing='ij')
    v = s * WIDE * (1 - t) * (1 + 0.05 * (vn(t * LONG, s * 0 + (s > 0) * 9, 3.0, 6) - 0.5))
    X, Y, Z = shape(view, t, v, lift)
    mat, step = skin(t, v)
    steep = np.gradient(Z, axis=1) / (np.hypot(np.gradient(X, axis=1), np.gradient(Y, axis=1)) + 1e-6)
    light = np.where(v > 0, 0.5 - 0.6 * (steep > 0.6), 0.4)         # the far side is a little turned from the lamp
    step = step + light * (mat != BASIL) - 0.9 * np.exp(-(v / 1.2) ** 2) * (t < 0.6)      # a soft crease
    shine = np.exp(-(((v - 2.6 - 0.10 * (t * LONG - 14)) / 0.8) ** 2)) * (vn(t * LONG, 0 * t, 3.0, 14) > 0.5) * (t < 0.75)
    step = np.where((mat == CHEESE), step + 2.4 * shine, step)
    P.append((X, Y, Z, mat, step))
    for sign in (-1, 1):                                        # the cut sides: cheese over pale crumb over a browned foot
        t, d = np.meshgrid(np.linspace(0.04, 1, 420), np.linspace(0, 1, 24), indexing='ij')
        v = sign * WIDE * (1 - t)
        X, Y, Z = shape(view, t, v, lift)
        deep = 2.5 - 0.9 * t
        drip = 0.34 + 0.3 * (vn(t * LONG, 0 * t, 2.4, 17) > 0.55)
        mat = np.where(d < drip, CHEESE, CRUST)
        P.append((X, Y, Z - d * deep, mat, np.where(d < drip, 5.2, np.where(d < 0.74, 7.6, 3.6))))
    c, a = np.meshgrid(np.linspace(-1, 1, 420), np.linspace(0, 2 * math.pi, 90), indexing='ij')          # the rim: a fat uneven roll
    v = c * WIDE * 1.03
    fat = 2.7 + 0.9 * (vn(v + 40, 0 * v, 4.4, 12) - 0.5)
    bow = -2.3 * (1 - c ** 2) + 1.0
    X, Y, Z = shape(view, (bow + fat * np.cos(a)) / LONG, v, lift)
    Z = Z + fat * (0.35 + np.sin(a) * 0.95)
    char = vn(v + 40, a * 2.2, 2.2, 41)
    step = 4.8 + 1.9 * np.sin(a + 0.5) + 1.2 * (char - 0.5) - 2.8 * (char > 0.70) + 0.8 * (vn(v + 40, a * 2, 2.6, 44) > 0.68)
    P.append((X, Y, Z, np.full(v.shape, CRUST), step))
    X, Y, Z, mat, step = (np.concatenate([np.ravel(p[i]) for p in P]) for i in range(5))
    sx, sy = view.at(X, Y, Z)
    i, j = np.floor((sx + 0.5) * SUB).astype(int), np.floor((sy + 0.5) * SUB).astype(int)
    ok = (i >= 0) & (i < N * SUB) & (j >= 0) & (j < N * SUB)
    i, j, mat, step, near = i[ok], j[ok], mat[ok].astype(int), step[ok], view.near(Y, Z)[ok]
    order = np.argsort(near, kind='stable')
    M, V = np.full((N * SUB, N * SUB), -1), np.zeros((N * SUB, N * SUB))
    M[j[order], i[order]], V[j[order], i[order]] = mat[order], step[order]
    M = M.reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, -1)
    V = V.reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, -1)
    T = Tones()
    count = np.stack([(M == m).sum(2) for m in range(5)], 2)
    full = count.sum(2) >= SUB * SUB * 0.5
    top = count.argmax(2)
    for m, name in enumerate(MATS):
        on = full & (top == m)
        tone = np.where(M == m, V, 0).sum(2) / np.maximum(1, count[..., m])
        T.put(on, name, whole(np.clip(tone, 0, 10)))
    return T


# ---- the plate, the strands, the hand

def plate(T, P):
    """A white paper plate: a fluted rim, a flat middle, its shade on the counter."""
    x, y, r, down = P['plate']
    s = math.sin(math.radians(down))
    X, Y = XX - x, (y - YY) / s
    d, a = np.hypot(X, Y), np.arctan2(Y, X)
    T.put(np.hypot(X - 2, (y + 3 - YY) / s) < r + 1, 'ny_wood', 0.8)
    T.put(np.hypot(X, (y + 1.6 - YY) / s) < r, 'ny_white', 2.4)
    T.put(d < r, 'ny_white', whole(7.4 + 0.9 * np.sin(a * 30) * (d > 0.8 * r) - 1.2 * (X > 0.35 * r), 2))
    T.put(d < 0.81 * r, 'ny_white', np.where(Y > 0, 5.4, 6.4))
    T.put(np.hypot(X, Y + 0.7) < 0.77 * r, 'ny_white', 7.6)


def shadow(T, view, lift):
    """The slice's shade on the plate."""
    t, s = np.meshgrid(np.linspace(-0.05, 0.98, 300), np.linspace(-1, 1, 200), indexing='ij')
    X, Y, _ = shape(view, t, s * WIDE * (1 - np.clip(t, 0, 1)), lift)
    sx, sy = view.at(X + 1.5, Y - 1.5, 0 * X)
    on = np.zeros((N, N), bool)
    i, j = np.round(sx).astype(int), np.round(sy).astype(int)
    ok = (i >= 0) & (i < N) & (j >= 0) & (j < N)
    on[j[ok], i[ok]] = True
    for q in range(len(T.names)):
        if T.names[q] == 'ny_white':
            g = on & (T.name == q)
            T.step[g] = np.maximum(1.6, T.step[g] - 3.8)


# strands by hand: where they leave the near cut side (0 at the crust, 1 at the tip), where they reach the plate (column, row from its middle), how far they sag, how thick, and the pose at which one gives way
STRANDS = {True: [(0.20, -9.0, 6.0, 3.0, 1, None), (0.40, 0.5, 11.0, 4.0, 2, None), (0.66, 11.0, 7.0, 1.8, 1, 10)],
           False: [(0.20, -13.0, 4.5, 1.0, 1, None), (0.40, -2.0, 9.0, 2.0, 2, None), (0.63, 8.5, 8.5, 1.0, 1, 10)]}


def strands(T, P, view, lift, p, rows):
    """Molten cheese between the slice and the plate: thick at both ends, thin and sagging between. The one that gives way draws back to its two ends."""
    if lift < 0.05:
        return
    for t, dx, dy, sag, thick, snap in rows:
        a = view.at(*(float(q) for q in shape(view, np.array(t), np.array(-WIDE * (1 - t)), lift)))
        a = a[0], a[1] + 1
        b = math.floor(P['plate'][0] + dx + 0.5), math.floor(P['plate'][1] + dy + 0.5)
        gone = 0 if snap is None or p < snap or p > 23 else min(1.0, (p - snap + 1) / 4)
        for i in range(61):
            u = i / 60
            if gone and 0.45 * (1 - gone) < u < 1 - 0.2 * (1 - gone):
                continue
            x = a[0] + (b[0] - a[0]) * (u - 0.16 * math.sin(math.pi * u)) 
            y = min(b[1], a[1] + (b[1] - a[1]) * u + sag * math.sin(math.pi * u) * 0.6)
            T.dot(x, y, 'ny_pizza_cheese', 7.4 - 1.0 * u)
            if u < 0.14 or u > 0.9 or (thick > 1 and (u < 0.42 or u > 0.72)):
                T.dot(x + 1, y, 'ny_pizza_cheese', 5.0)
        for ex, ey, st in ((-1, 0, 6.0), (0, 0, 7.0), (1, 0, 6.0), (2, 0, 5.0), (0, 1, 4.6), (1, 1, 4.4)):
            T.dot(b[0] + ex, b[1] + ey, 'ny_pizza_cheese', st)


# the hand closed on the crust; letters j .. s: steps 0 .. 9 of the skin. BACK lies behind the crust, THUMB over it
BACK = ['....pqqqo.....',
        '..oqqrrqqpo...',
        '.oqrrrrqqqqpo.',
        'pqrrrqqqpqqqpp',
        'pqqqqqpppnqqpp',
        'pqqqqppponppon',
        'oppqpppnoppnoo',
        '.oppppponnoono',
        '..nooonnmmmmn.',
        '....mmmm......']
THUMB = ['......pqrrrrq..',
         '....pqrrrrrrrss',
         '..pqrrrrqqqpoo.',
         '.pqrrrqommml...',
         'pqrrrqnrrrrr...',
         'qqrrrrrrrrrrss.',
         'qqqqqnqqqqrrrsr',
         'pqqqoqqpnnoppo.',
         '.ppnppooo......',
         '..oooon........']


def arm(T, x, y, elbow):
    """The forearm in its plain teal sleeve from the panel's edge to the wrist at (x, y)."""
    ex, ey = elbow
    n = math.hypot(x - ex, y - ey)
    ux, uy = (x - ex) / n, (y - ey) / n
    along, off = (XX - ex) * ux + (YY - ey) * uy, -(XX - ex) * uy + (YY - ey) * ux
    r = 5.6 - 1.2 * along / n
    on = (np.abs(off) < r) & (along < n)
    T.put(on, 'ny_copper', whole(3.6 - 2.4 * off / r + 0.8 * (np.abs(along - off * 0.6 - n * 0.45) < 0.8)))
    cuff = on & (along > n - 2.4)
    T.put(cuff, 'ny_copper', whole(5.2 - 2.2 * off / r))


# ---- the window and the kitchen

PLAN = {
    True: dict(view=(33.5, 47.5, 52, 1.0, -32, 0.92, 0.80), plate=(33.5, 48.5, 18.0, 46), head=7, counter=39, oven=(34, 12, 58, 21), cook=(6, 34), hands=(18, 20), lamp=(47, 1), boxes=(50, 38, 3), shaker=(55, 50)),
    False: dict(view=(32.5, 54.2, 46, 0.86, -17, 0.48, 0.62), plate=(33.0, 53.0, 17.5, 37), head=26, counter=47, oven=(34, 31, 58, 37), cook=(5, 50), hands=(15, 37), lamp=(59, 9), boxes=(50, 46, 2), shaker=(55, 57)),
}


def wall(T, P, art):
    """The street wall at night: glazed blue-violet tiles, quiet behind the text, under one small lamp."""
    row = np.floor((YY + 1) / 4)
    col = np.floor((XX + 4 * (row % 2)) / 8)
    s = 2.0 + 1.5 * (_hash(col, row, 4) - 0.5)
    if not art:                                                # whole tiles near the text are all one tone
        left = col * 8 - 4 * (row % 2)
        s = np.where((left + 7 >= 14) & (left <= 49) & (YY < 24), 2.0, s)
    x, y = P['lamp']
    lit = 3.4 * np.exp(-((XX - x) / (8.0 if art else 5.0)) ** 2 - ((YY - y - 5) / 8.0) ** 2) * (YY > y + 1)
    if not art:
        lit = lit * np.clip((XX - 49) / 4, 0, 1)
    T.put(YY < N, 'ny_dusk', whole(s + lit, 2))
    for dx, dy in ((0, -2), (0, -3), (1, -4), (2, -4), (3, -3), (4, -3)):          # its bent arm
        T.dot(x + dx, y + dy, 'ny_copper', 2.6)
    for j, half in enumerate((0, 1, 2, 3)):
        for dx in range(-half, half + 1):
            T.dot(x + dx, y - 1 + j, 'ny_copper', (3.4 if dx < 0 else 2.0) - 0.4 * (j == 3))
    for dx in range(-2, 3):
        T.dot(x + dx, y + 3, 'ny_lamp', 9.0 if abs(dx) < 2 else 7.0)


def frame(T, P):
    """The window's plain dark green frame, its inner edge warm from the oven."""
    h, c = P['head'], P['counter']
    for q, step in ((0, 2.4), (1, 1.2)):
        T.put((YY == h + q) & (XX >= 2) & (XX <= 61), 'ny_copper', step)
        for x in (2 + q, 61 - q):
            T.put((XX == x) & (YY >= h + q) & (YY < c), 'ny_copper', step if x < 32 else 1.8 - q)


def kitchen(T, P, p):
    """Behind the window: a dim warm wall and the steel oven with its deep glowing mouth."""
    inside = (XX >= 4) & (XX <= 59) & (YY >= P['head'] + 2) & (YY < P['counter'])
    x0, y0, x1, y1 = P['oven']
    T.put(inside, 'ny_lamplit', whole(4.6 - 0.09 * np.abs(XX - 26)))
    body = inside & (XX >= x0 - 3)
    T.put(body, 'ny_iron', 3.6)
    T.put(body & (YY == y0 - 2), 'ny_iron', 5.6)
    T.put(body & (XX == x0 - 3), 'ny_iron', 5.0)
    T.put((XX >= x0 - 1) & (XX <= 59) & (YY >= y0 - 1) & (YY <= y1 + 1) & inside, 'ny_lamp', 1.6)
    breath = 0.9 * (0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS))
    mouth = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
    deep, tall = 4, y1 - y0 + 1
    top, low = round(0.25 * tall), round(0.34 * tall)
    T.put(mouth, 'ny_lamp', whole(4.6 + breath, 2))                         # the roof and the sides
    T.put(mouth & (YY > y1 - low), 'ny_lamp', whole(6.0 + 0.5 * (YY - y1 + low) + breath, 2))         # the stone floor
    back = mouth & (XX >= x0 + deep) & (XX <= x1 - deep) & (YY >= y0 + top) & (YY <= y1 - low)
    T.put(back, 'ny_lamp', whole(8.2 + breath - 1.6 * np.abs((XX - (x0 + x1) / 2) / (x1 - x0)) * 2, 2))
    T.put(inside & (XX >= x0 - 1) & (YY == y1 + 1), 'ny_lamp', 5.6)             # the open door below it
    T.put(inside & (XX >= x0 - 1) & (YY == y1 + 2), 'ny_lamp', 3.2)
    T.put(inside & (XX >= x0 + 1) & (XX <= x1 - 8) & (YY == y1 + 5), 'ny_iron', 6.6)       # its handle


# the pizza maker, side on: c cap, C its shade, h hair, f face, F its shade, w white jacket, W its shade, v the fold of the sleeve, s forearm, k dark trousers
COOK = ['..cccc.....',
        '.cccccc....',
        '.CCCCCC....',
        '.hhffff....',
        '.hhfefff...',
        '.hhFfff....',
        '..FFFf.....',
        '..wwww.....',
        '.Wwwwww....',
        'WWwwwwww...',
        'WWwwwwwww..',
        'WWwvwwwwwss',
        'WWwwvwwWsss',
        'WWwwwvWWW..',
        'WWwwwwwww..',
        'WWWvvvvvv..',
        'kkkkkkkkk..',
        'kkkkkkkkk..',
        'kkkkkkkkk..',
        'kkkkkkkkk..',
        'kkkkkkkkk..',
        'kkkkkkkkk..',
        'kkkkkkkkk..',
        'kkkkkkkkk..']
COOK_INK = {'k': ('ny_iron', 3.0), 'c': ('ny_white', 8.0), 'C': ('ny_white', 4.6), 'h': ('ny_wood', 1.6), 'f': ('ny_pizza_skin', 5.8), 'F': ('ny_pizza_skin', 4.0), 'e': ('ny_wood', 1.0), 'w': ('ny_white', 7.0), 'W': ('ny_white', 4.4),
            'v': ('ny_white', 5.4), 's': ('ny_pizza_skin', 5.0)}


def peel(T, P, out):
    """A long wooden peel with a pie on it, `out` pixels short of its place in the oven."""
    x, y = P['hands']
    tip = P['oven'][2] - 5 - out
    for q in range(x - 8, tip - 10):
        T.dot(q, y, 'ny_wood', 7.0)
    for q in range(tip - 13, tip + 1):
        T.dot(q, y, 'ny_wood', 8.4 if q < tip else 6.0)
    for j, row in enumerate(PIE):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(tip - 12 + i, y - 3 + j, *PIE_INK[ch])


PIE = ['...yryyry...', '.cyyryyyryc.', 'cccccccccccc']
PIE_INK = {'c': ('ny_crust', 2.8), 'y': ('ny_pizza_cheese', 4.0), 'r': ('ny_tomato', 2.6)}


def counter(T, P):
    c = P['counter']
    T.put(YY >= c, 'ny_wood', whole(2.6 - 0.02 * (YY - c)))
    T.put(YY == c, 'ny_wood', 6.0)
    T.put(YY == c + 1, 'ny_wood', 4.0)


def boxes(T, P):
    """Plain flat boxes in a stack, each a little out of line."""
    x, foot, many = P['boxes']
    for i, dx in enumerate((0, 1, 0)[:many]):
        y = foot - 4 * i
        on = (XX >= x + dx) & (XX <= 59)
        T.put(on & (YY == y), 'ny_white', 1.6)
        T.put(on & (YY < y) & (YY > y - 3), 'ny_white', 4.8)
        T.put(on & (YY == y - 3), 'ny_white', 6.6)


# two glass shakers with steel caps: r chilli flakes, y cheese
SHAKERS = ['.kk......', 'kKKk.....', 'kKKk..kk.', 'gaag.kKKk', 'grrg.kKKk', 'grRg.gaag', 'gRrg.gyyg', 'grrg.gyYg', '.gg..gyyg', '......gg.']
SHAKER_INK = {'k': ('ny_white', 3.0), 'K': ('ny_white', 5.4), 'g': ('ny_white', 4.0), 'a': ('ny_white', 1.4), 'r': ('ny_tomato', 4.4), 'R': ('ny_tomato', 2.6), 'y': ('ny_white', 8.4), 'Y': ('ny_white', 7.0)}


def steam(P, p, art):
    """Soft puffs off the hot slice, their thickness 0 .. 1 in tenths: eight unlike puffs a loop from each of two places rise, spread and thin."""
    amount = np.zeros((N, N))
    x, y = P['view'][:2]
    for v, (x0, y0, drift, climb, size) in enumerate(((x + 3, y - 12, 5, 24, 1.0), (x - 9, y - 18, -3, 20, 0.8))):
        for i in range(8):
            t = ((p - 4 * i - 2 * v) % BEATS) / 20
            if t >= 1:
                continue
            cx, cy = x0 + drift * t ** 1.4 + 1.2 * math.sin(5 * t + math.pi * (i % 4) / 2) * t, y0 - climb * t
            rad = size * (1.6 + (2.6 + 0.8 * (i % 2)) * t)
            wob = 1 + 0.9 * (vn(XX - cx + 30, YY - cy + 30, 2.6, 5 + i) - 0.5)
            far = np.hypot((XX - cx) / (1.05 * rad * wob), (YY - cy) / (1.2 * rad * wob))
            amount = np.maximum(amount, np.clip(2.2 * (1 - far), 0, 1) * min(1, 6 * t) * (1 - t) ** 0.6)
    amount = amount * (YY > P['head'] + 1) * (1 if art else np.clip((YY - 28) / 3, 0, 1))
    return whole(np.clip(0.5 * amount, 0, 0.4), 10)


# ---- the story: how high the slice is held at each pose
LIFT = [0.6, 0.6, 0.6, 0.62, 0.68, 0.76, 0.85, 0.93, 0.98, 1.0, 1.0, 1.0, 0.97, 0.9, 0.81, 0.71, 0.61, 0.51, 0.41, 0.31, 0.21, 0.12, 0.04, 0.0, 0.0, 0.0, 0.04, 0.14, 0.25, 0.36, 0.47, 0.56]


# how far the pie on the peel still has to go
OUT = [7, 7, 7, 7, 7, 6, 5, 4, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 7, 7, 7, 7]


_SOLID = {}


def slice_at(art, lift):
    if (art, lift) not in _SOLID:
        _SOLID[art, lift] = solid(View(*PLAN[art]['view']), lift)
    return _SOLID[art, lift]


SKIN = {c: ('ny_pizza_skin', i) for i, c in enumerate('jklmnopqrs')}


def frame_at(p, art):
    P = PLAN[art]
    view, lift = View(*P['view']), LIFT[p]
    T = Tones()
    wall(T, P, art)
    kitchen(T, P, p)
    boxes(T, P)
    peel(T, P, OUT[p])
    T.sprite(COOK, P['cook'][0], P['cook'][1], COOK_INK)
    frame(T, P)
    im = np.zeros((N, N, 3))
    T.lay(im)
    a = steam(P, p, art)[..., None]
    im = im * (1 - a) + np.array(rgb('#F2DCE0'), float) * a
    T = Tones()
    counter(T, P)
    plate(T, P)
    shadow(T, view, lift)
    x, foot = P['shaker']
    T.sprite(SHAKERS, x, foot, SHAKER_INK)
    X, Y, Z = (float(q) for q in shape(view, np.array(-0.06), np.array(0.0), lift))
    hx, hy = (int(round(q)) for q in view.at(X, Y, Z + 2))
    arm(T, hx - 9, hy + 1, (-6, hy + 4 + 6 * (1 - lift)))
    T.sprite(BACK, hx - 12, hy + 7, SKIN)
    over(T, slice_at(art, lift))
    strands(T, P, view, lift, p, STRANDS[art])
    T.sprite(THUMB, hx - 10, hy + 5, SKIN)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'slice')


if __name__ == '__main__':
    skies = {'tiles': [(y, hexc(film(False)[0][y, 30])) for y in range(0, 26)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
