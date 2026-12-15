"""virginia-bluebells: Bluebells by the River, the opener of the Virginia series.

The picture. An April morning on a river bank in Virginia. A carpet of Virginia bluebells runs under pale sycamores
down to the water: smooth drifts of sky blue and violet-blue far off, small clusters in the middle, and near us five whole plants
with broad leaves, a bent stem, pink buds and hanging bells that open to a pale lip. The sycamores lean over the river,
cream with grey-green patches, brown and flaking at the foot, with their first small leaves. Mist lifts off silver-blue
water in front of a pale far bank with a redbud or two, and the first sun comes from the right, over the river.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. An adult white-tailed doe stands among the flowers. She lowers her
head and nibbles, lifts it, looks back, turns and steps behind the big sycamore; then she steps out again to
where she began. Meanwhile the mist drifts one length and a slow breath of air crosses the flowers from the river, so
that each near cluster of bells swings one pixel and back. Frame 0: the doe in the flowers, head up.

The face. The same scene, lower and a little smaller, with a sycamore in each side column and open morning sky between
them; nothing at x 10-54 above row 28 moves. The art version comes closer, with a third tree and a leafy limb.

For the rest of the series.

Text: TEXT, a deep leaf-green clock and a dark redbud date, dark on pale: the series' two accents. Morning sky, mist,
far ridges, pale water and the peach of evening are all light enough for it. Keep every pixel behind the text at TEXT_MIN_LUMA or
lighter in relative luminance; SAFE gives the lowest step of each ramp that does (checked in __main__). The dark swamp
and the dusk streets need a patch of mist or afterglow there (va_sky 5-9, va_mist 6-10).

Ramps: listed with their uses and safe steps below, shadow (0) to full light (10). Light comes from low on the right (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay);
- sky (stops and a warm place), ridge (one blue ridge; call it once per layer, far to near), far_bank (hazy crowns with
  redbuds), river (level strokes with a warm gleam), mist (a drifting band), breath (one band of moving air);
- sycamore (a patchy trunk along a centre line), limb, young_leaves;
- leaf (one broad oval leaf), rimmed (a small sprite with a dark gap round it), plant (one whole bluebell), carpet (a
  flower carpet at three scales) and TUFTS;
- doe and POSES (a small deer in four flat tones), and curve, vn, ease, whole, colours, ramp, arr, beat.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'virginia-bluebells'
FRAMES, SPEED = 48, 200
META = {"title": "Bluebells by the River", "category": "nature",
        "description": "Virginia bluebells carpet the bank under pale sycamores as mist lifts off the river, and a "
                       "white-tailed doe steps out to nibble among the flowers. #virginia #bluebells #pixelart"}
# the series' pair: a deep leaf-green clock and a dark redbud date, for pale mist, morning blue and the peach of evening
TEXT = ('#083624', '#600840')
# the lowest relative luminance behind the text for 4.5:1 (the date is the lighter of the two), and the lowest step of
# each ramp that stays over it
TEXT_MIN_LUMA = 0.312
SAFE = {'va_sky': 2.4, 'va_mist': 4.0, 'va_ridge': 4.3, 'va_bluebell': 6.0, 'va_redbud': 5.6, 'va_green': 5.1,
        'va_wood': 8.4, 'va_bark': 5.1, 'va_brick': 6.9, 'va_marsh': 4.8, 'va_white': 2.6, 'va_lamp': 4.6}

# The series' ramps: shadow .. full light, 11 steps (0-10). "Safe": the lowest step allowed behind the text.
pk.register_ramps({
    # sky (safe from 2.4): dusk and dawn blue (0-1), morning blue (2-4), lilac mist (5-6), rose (7), peach evening (8-10)
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    # mist and water (safe from 4.0): deep channel (0-2), river blue (3-5), silver (6-8), mist and foam (9-10)
    'va_mist': pk.make_ramp(['#1C3A66', '#386A98', '#6A9EC4', '#A2C8DE', '#D0E4EC', '#F8F7EE']),
    # ridge haze (safe from 4.3): near ridge (0-2), middle ridges (3-5), far lilac ones (6-8), sunrise on haze (9-10)
    'va_ridge': pk.make_ramp(['#22306E', '#3C5298', '#6480BE', '#94ACDA', '#C2CCEA', '#EADCE8', '#FFE6D2']),
    # bluebells, wisteria, blue paint (safe from 6.0): violet shade (0-3), violet-blue (4-5), sky blue (6-8), lip (9-10)
    'va_bluebell': pk.make_ramp(['#262066', '#4540A8', '#5A68DC', '#6E96F2', '#98C0FC', '#D8EAFF']),
    # redbud, rhododendron buds, dawn on water (safe from 5.6): plum shade (0-2), magenta (3-5), clear pink (6-8)
    'va_redbud': pk.make_ramp(['#4E1650', '#8C2A78', '#C84A9C', '#EC7CB8', '#FAB2D2', '#FFE2EC']),
    # new green: grass, first leaves, vines in bud (safe from 5.1): blue-green shade (0-2), grass (3-5), sunlit leaf (6-8)
    'va_green': pk.make_ramp(['#0E3A3C', '#1E6044', '#46903F', '#86BE48', '#C0E066', '#F0F8B0']),
    # deep woodland: pines, cypress, swamp shade (safe from 8.4, so keep it off the text): blue-black to grey-green
    'va_wood': pk.make_ramp(['#0A1C30', '#12343E', '#1E4E4A', '#3A6E54', '#6E9866', '#B6C890']),
    # bark and stone (safe from 5.1): plum-black rock (0-1), brown bark (2-4), lichen grey-green (5-6), cream (8-10)
    'va_bark': pk.make_ramp(['#30243A', '#5E4848', '#8A7E5C', '#A9B08A', '#DCDABE', '#FCF7E4']),
    # brick, tin roofs, red hulls and coats (safe from 6.9): plum dusk (0-2), brick (3-5), lit brick (6-8), glow (9-10)
    'va_brick': pk.make_ramp(['#34163A', '#6A2840', '#A2443E', '#CE6A4A', '#EE9C6C', '#FFD4A4']),
    # marsh grass, sand, dunes, dry timber (safe from 4.8): mud (0-2), olive-gold grass (3-5), sand (6-8), sun (9-10)
    'va_marsh': pk.make_ramp(['#2E3450', '#5C5A4E', '#968650', '#CDB468', '#EED69C', '#FFF2D2']),
    # white paint and feathers (safe from 2.6): blue-violet shade (0-3), pale lilac (4-6), cream sun (8-10)
    'va_white': pk.make_ramp(['#4C5284', '#7E88B8', '#B0BADC', '#DCE0EE', '#F8F0E6', '#FFFCF2']),
    # lamplight, lit windows, embers (safe from 4.6): plum and rust (0-3), orange (4-5), amber (6-7), cream bulb (9-10)
    'va_lamp': pk.make_ramp(['#46204E', '#96384A', '#DE6C34', '#FCA63E', '#FFD67C', '#FFF6D4']),
    # this design's own: the far bank's new leaves, seen through mist
    'va_bluebells_far': pk.make_ramp(['#2E6470', '#4E8C84', '#82B29A', '#B6D4B8', '#E0EEDC']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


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
SUN = (0.80, -0.60)                   # toward the sun: low on the right, over the river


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a breath of air, a lamp, a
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


# ---- air and water

def sky(stops, warm):
    """The morning sky: stops of (row, step of va_sky); warm: (x, row, reach) of the first sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r = warm
    s = s + 2.2 * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.42 * r)) ** 2)
    return colours('va_sky', whole(s, 3))


def ridge(im, line, foot, top, low, seed=0):
    """One blue ridge: a smooth wooded skyline, hazier toward its foot (steps top to low of va_ridge)."""
    top_ = np.round(curve(line, XX) - 0.8 * vn(XX, 0 * XX, 2.4, seed))
    on = (YY >= top_) & (YY <= foot)
    d = np.clip((YY - top_) / np.maximum(1, foot - top_), 0, 1)
    im[on] = colours('va_ridge', whole(top + (low - top) * d + 0.8 * (vn(XX + 1.6 * YY, YY, 4, seed + 1) - 0.5), 2))[on]


def far_bank(im, line, foot, name, top, low, seed=0, size=5.0, pink=()):
    """The far bank's trees in mist: rounded crowns along `line`, paler toward their foot, with a few redbuds."""
    crown = curve(line, XX) - 2.6 * np.abs(np.sin(XX / size * math.pi + 2.2 * vn(XX, 0 * XX, 7, seed))) \
        + 1.6 * (vn(XX, 0 * XX, 2.2, seed + 1) - 0.5)
    top_ = np.round(crown)
    on = (YY >= top_) & (YY <= foot)
    d = np.clip((YY - top_) / np.maximum(1, foot - top_), 0, 1)
    s = top + (low - top) * d + 1.1 * (vn(XX - 0.6 * YY, YY, 3.0, seed + 2) - 0.5) + 0.7 * (YY <= top_ + 1)
    im[on] = colours(name, whole(s, 2))[on]
    for x, y, r in pink:
        g = _hash(XX, YY, seed + 9)
        ball = (np.hypot(XX - x, 1.3 * (YY - y)) < r * (0.75 + 0.45 * g)) & (YY <= foot)
        tone = 7.4 + 1.3 * ((XX - x) * SUN[0] + (YY - y) * SUN[1]) / r
        im[ball] = (0.72 * colours('va_redbud', whole(tone, 2)) + 0.28 * colours('va_mist', 8.5 + 0 * XX))[ball]


def river(im, P):
    """Calm silver-blue water between the far bank's foot and our bank, in long level strokes."""
    top, bank = P['shore'], curve(P['bank'], XX)
    on = (YY >= top) & (YY < np.round(bank))
    deep = (YY - top) / 20.0
    s = 7.2 - 3.4 * ease(deep * 1.25)
    streak = vn(XX * 0.22 + 3 * _hash(0 * XX, YY, 3), YY * 1.0, 1.0, 14) - 0.5
    s = s + 2.0 * streak
    s = s + 1.5 * np.exp(-((XX - P['warm'][0]) / 9) ** 2)
    glow = 0.5 * np.exp(-((XX - P['warm'][0] - 1.5 * streak) / 7) ** 2) * ease(1.2 - deep * 1.4)
    glow = (np.round(glow * 8) / 8)[..., None]
    im[on] = (colours('va_mist', whole(s, 2)) * (1 - glow) + colours('va_sky', 7.6 + 0 * XX) * glow)[on]
    return on


def mist(p, row, deep, seed=0, way=1):
    """How thick the mist is at pose p, 0..1 per pixel: a band about `row` whose swells drift one length a loop."""
    u = 2 * math.pi * (XX / 64.0 - way * p / BEATS)
    r = row + 1.5 * np.sin(u + seed) + 0.7 * np.sin(2 * u + 1.7 * seed)
    d = deep * (1 + 0.30 * np.sin(u + 1.9 + seed))
    return ease(1 - np.abs(YY - r) / d)


# ---- the sycamores

def sycamore(T, pts, seed=0, base=None):
    """A sycamore's trunk or limb: pts (x, row, width), foot last. Pale cream bark in grey-green patches, lit from the
    sun's side; below row `base` it turns brown and flakes in small upright scales."""
    ys = [q[1] for q in pts]
    cx, w = np.interp(YY, ys, [q[0] for q in pts]), np.interp(YY, ys, [q[2] for q in pts])
    u = (XX - cx) / (w / 2)
    on = (np.abs(XX - cx) <= w / 2) & (YY >= ys[0]) & (YY <= ys[-1])
    s = 7.6 + 1.9 * u - 1.5 * ease((-u - 0.35) / 0.5)
    v1 = vn((XX - cx) * 1.0 + 40, YY * 0.55, 2.6, seed)
    v2 = vn((XX - cx) * 1.1 + 9, YY * 0.5, 2.2, seed + 7)
    s = np.where(v1 > 0.57, np.minimum(s - 1.8, 6.4), s)
    s = np.where((v2 > 0.68) & (v1 <= 0.57), s - 1.0, s)
    if base is not None:
        low = ease((YY - base + 3 * (vn(XX, YY, 3, seed + 3) - 0.5)) / 9)
        flake = _hash(np.round(XX), np.floor((YY + 2 * _hash(XX, 0 * XX, seed)) / 3), seed + 5)
        s = s * (1 - low) + (2.6 + 1.5 * u + 2.2 * (flake - 0.4)) * low
    T.put(on, 'va_bark', whole(np.clip(s, 0.4, 9.8)))
    rim = on & (np.roll(on, -1, 1) == False) & (XX < N - 1) & (v1 <= 0.57)  # noqa: E712
    T.put(rim & (s > 5) & (YY < (base or 99) - 1), 'va_sky', 9.0)


def limb(T, pts, step=7.0):
    """A pale limb or twig: pts (x, row, width), shaded underneath."""
    for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
        n = int(3 * max(abs(x1 - x0), abs(y1 - y0), 1))
        steep = abs(y1 - y0) > abs(x1 - x0)
        for i in range(n + 1):
            f = i / n
            x, y, k = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, max(1, int(round(w0 + (w1 - w0) * f)))
            for j in range(k):
                d = j - (k - 1) // 2
                T.dot(x + d * steep, y + d * (not steep), 'va_bark',
                      step + (1.6 * d if steep else -2.4 * d))


def young_leaves(T, spots, seed=0, base=7.0):
    """First small leaves: loose 2-3 px tufts, light on the sun's side."""
    for i, (x, y) in enumerate(spots):
        h = [float(_hash(x, y, seed + j)) for j in range(5)]
        T.dot(x, y, 'va_green', base)
        T.dot(x + 1, y, 'va_green', base + 1.2)
        T.dot(x + (h[0] > 0.5), y + 1, 'va_green', base - 2.0)
        if h[1] > 0.45:
            T.dot(x + 1, y - 1, 'va_green', base + 1.8)
        if h[2] > 0.6:
            T.dot(x - 1, y + 1, 'va_green', base - 1.2)


# ---- the bluebells

def leaf(T, x0, y0, x1, y1, wide, step=5.6):
    """One broad oval leaf from its stalk (x0, y0) to its tip: the sun's half light, the other dark, a soft midrib."""
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy)
    a = ((XX - x0) * dx + (YY - y0) * dy) / ln ** 2
    b = ((XX - x0) * dy - (YY - y0) * dx) / ln
    on = (a >= -0.02) & (a <= 1.02) & (np.abs(b) <= wide / 2 * np.sin(np.clip(a, 0, 1) ** 0.8 * math.pi) ** 0.7 + 0.1)
    side = np.sign((dy * SUN[0] - dx * SUN[1]) or 1)
    up = b * side
    T.put(on, 'va_green', whole(step + np.where(up > 0.45, 1.6, np.where(up < -0.45, -1.8, 0)) - 0.8 * (1 - a)))


# one hanging bell, seen tilted left (L), straight (C) or right (R): a violet tube that opens to a scalloped pale lip
BELL = {'L': ['...2.', '..34.', '.344.', '3455.', '5566.', '6.5..'],
        'C': ['..2..', '.234.', '.345.', '24456', '35566', '5.6.6'],
        'R': ['.2...', '.23..', '.344.', '.3455', '.4566', '..5.6'],
        'l': ['..2.', '.34.', '345.', '566.', '6.5.'],
        'c': ['.2..', '.34.', '2455', '3566', '5.6.'],
        'r': ['.2..', '.34.', '.345', '.466', '.5.6']}
BUD = ['p', 'q', 'r']


def legend(light=0.0):
    out = {str(k): ('va_bluebell', v + light) for k, v in
           {1: 1.2, 2: 2.6, 3: 4.2, 4: 6.0, 5: 7.6, 6: 9.4}.items()}
    out.update(p=('va_redbud', 3.4), q=('va_redbud', 5.6), r=('va_redbud', 7.6))
    return out


def rimmed(T, rows, x, y, rim):
    """A small sprite with its top left pixel at (x, y), and a dark gap left, right and below it, so that it stands
    clear of whatever it overlaps. rim: (ramp, step)."""
    on = [(x + i, y + j, ch) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch != '.']
    mine = {q[:2] for q in on}
    for a, b, _ in on:
        for q in ((a - 1, b), (a + 1, b), (a, b + 1)):
            if q not in mine:
                T.dot(*q, *rim)
    L = legend()
    for a, b, ch in on:
        T.dot(a, b, *L[ch])


# the nodding clusters, hung from the bent tip of the stem: bells (column, row, shape) back to front, pink buds (column, row)
CLUSTER = {
    'big': ([(-6, 0, 'L'), (2, 0, 'R'), (-2, 2, 'C')], [(7, 0), (-7, 2)]),
    'mid': ([(-5, 0, 'L'), (0, 1, 'C')], [(5, 0), (-6, 3)]),
    'small': ([(-4, 0, 'l'), (1, 1, 'c')], [(5, 0)]),
}
FLIP = {'L': 'R', 'R': 'L', 'C': 'C', 'l': 'r', 'r': 'l', 'c': 'c'}


def plant(T, x, foot, high, size='big', way=1, sway=0, leaves=()):
    """One whole Virginia bluebell: broad oval leaves, a stem that bends over at its top, and a nodding cluster of bells
    and pink buds. way -1 mirrors it; sway moves the hanging bells sideways by whole pixels. leaves: (height on the
    stem, columns and rows to the tip, width)."""
    top = foot - high
    for h, dx, dy, w in leaves:
        leaf(T, x, foot - h, x + way * dx, foot - h + dy, w)
    for y in range(top + 1, foot + 1):
        T.dot(x, y, 'va_green', 6.2)
    cx, cy = x + 3 * way, top + 1
    bells, buds = CLUSTER[size]
    for dx, dy, shape in bells:
        w = len(BELL[shape][0])
        rimmed(T, BELL[shape if way > 0 else FLIP[shape]], cx + (dx if way > 0 else 1 - dx - w) + sway, cy + dy,
               ('va_green', 1.0))
    for dx, dy in buds:
        rimmed(T, BUD, cx + (dx if way > 0 else -dx) + sway, cy + dy, ('va_green', 1.0))
    for i in range(-5, 6):
        T.dot(cx + way * i + (sway if abs(i) > 3 else 0), top - 1 + (abs(i) > 1) + (abs(i) > 4), 'va_green',
              7.4 if abs(i) < 2 else 5.4 if abs(i) < 4 else 3.8)


# small plants in the middle distance: a leaf above, bells below
TUFTS = {1: ['5'], 2: ['45', '32'], 3: ['.g.', '354', '4.3'],
         4: ['..h..', '.354.', '35454', '4g3g2'], 5: ['..hh..', '.354g.', '354543', '4.3.42', 'p.gg.2']}


def carpet(P, seed=4):
    """The flowers between the water and us: smooth drifts far off, then small clusters in loose ranks."""
    T, front = Tones(), Tones()
    bank, h0 = curve(P['bank'], XX), P['level']
    on = YY >= np.round(bank)
    near = np.clip((YY - h0) / (63.0 - h0), 0, 1)
    away = 1 / (near + 0.14)
    gx, gz = (XX - 30) * away * 0.30, away * 7
    drift = vn(gx + 0.5 * gz, gz, 6.0, seed)
    s = 3.6 + 3.8 * ease((drift - 0.2) / 0.6)
    T.put(on, 'va_bluebell', whole(s - 1.6 * ease((near - 0.2) / 0.3)))
    bare = np.zeros((N, N))
    for x, y, rx, ry in P['gaps']:
        d = np.hypot((XX - x) / rx, (YY - y) / ry)
        bare = np.maximum(bare, ease((1.25 - d - 0.5 * vn(XX, 1.6 * YY, 3, seed + 2)) / 0.35))
    edge = on & (YY < np.round(bank) + 1 + (vn(XX, 0 * XX, 2.6, seed + 5) > 0.45))
    T.put(edge, 'va_green', whole(3.2 + 2.0 * vn(XX, YY, 2.5, seed + 4)))
    leafy = on & (near > 0.2) & (vn(XX, YY, 2.4, seed + 3) > 0.74 - 0.55 * ease((near - 0.22) / 0.4) - ease((near - 0.72) / 0.1))
    T.put(leafy, 'va_green', whole(1.6 + 2.2 * vn(XX, YY, 2.6, seed + 8)))
    T.put(on & (bare > 0.5), 'va_green', whole(5.6 - 1.2 * near + 1.8 * (vn(XX, 2 * YY, 3, seed + 6) - 0.5)))
    rnd = np.random.RandomState(seed)
    y, row = h0 + 4.0, 0
    L = {**legend(), 'g': ('va_green', 3.2), 'h': ('va_green', 6.0)}
    while y < P['ranks']:
        f = (y - h0) / (63.0 - h0)
        step = 1.8 + 6.2 * f
        x = -2.0 + (row % 2) * step / 2
        while x < N + 2:
            px, py = x + 1.0 * (rnd.rand() - 0.5), y + (0.6 + 1.6 * f) * (rnd.rand() - 0.5)
            thin = rnd.rand()
            ix, iy = int(min(63, max(0, px))), int(min(63, max(0, py)))
            size = 1 if f < 0.16 else 2 if f < 0.27 else 3 if f < 0.42 else 4 if f < 0.62 else 5
            if py >= bank[iy, ix] + len(TUFTS[size]) and not (bare[iy, ix] > 0.4 and thin < 0.9):
                light = float(whole(4.2 * (drift[iy, ix] - 0.46) + 0.5 * (thin - 0.5), 2))
                for t in (T, front) if int(round(py)) == P['doe'][1] + 2 else (T,):
                    t.sprite(TUFTS[size], ix - size // 2, int(round(py)), L, flip=thin > 0.5, light=light)
            x += step
        y += 1.0 + 4.0 * f
        row += 1
    return T, front


# ---- the doe

DOE = {'c': '#9A6A4A', 'd': '#4C3038', 'l': '#DDB488', 'w': '#FFF6E8'}
UP = ['........cd..d.',
      '.........cdcd.',
      '..........ccc.',
      '..........cdcc',
      '..........ccld',
      '.........ccl..']
BODY = ['..lllccccl....',
        '.cccccccccl...',
        'wccccccccc....',
        'wccccccccc....',
        '.ccclllccc....']
LEGS = {'stand': ['.cc.....cd....', '.cd.....cd....', '.c.d....c.d...', '.c.d....c.d...'],
        'a': ['.cc.....cd....', '.c.d....cd....', '.c..d...cd....', '.c..d...cd....'],
        'b': ['.cc.....cd....', '.cd.....c.d...', '.cd.....c..d..', '.cd.....c..d..']}
HALF = ['..............',
        '..............',
        '..............',
        '..........d.d.',
        '.........cdcc.',
        '..........cdcc']
HALF_BODY = ['..lllccccccccd', '.cccccccccc...'] + BODY[2:]
POSES = {'stand': UP + BODY + LEGS['stand'], 'a': UP + BODY + LEGS['a'], 'b': UP + BODY + LEGS['b'],
         'half': HALF + HALF_BODY + LEGS['stand'],
         'graze': ['..lllll........',
                   '.ccccccccl.....',
                   'wcccccccccl....',
                   'wccccccccccl...',
                   '.ccclllcccccd.d',
                   '.cc.....cdcccd.',
                   '.cd.....cd.cdcc',
                   '.c.d....c.d.ccl',
                   '.c.d....c.d..ld'],
         'back': ['...d..dc......',
                  '...dcdc.......',
                  '...ccc........',
                  '..ccdc........',
                  '..dlcc........',
                  '....lcc.......',
                  '..lllcccccc...',
                  '.cccccccccc...'] + BODY[2:] + LEGS['stand'],
         'turn': ['..d..dc...',
                  '..dcdc....',
                  '..ccc.....',
                  '.ccdc.....',
                  '.dlcc.....',
                  '...lccl...',
                  '..lcccccc.',
                  '..cccccccw',
                  '..cccccccw',
                  '..lcccccww',
                  '...cd..cc.',
                  '...cd..cd.',
                  '...c.d.c.d',
                  '...c.d.c.d']}


def doe_at(p):
    """The doe's pose at p: (pose, columns from her spot, facing right)."""
    if p <= 2 or p == 31:
        return 'stand', 0, True
    if p in (3, 12):
        return 'half', 0, True
    if p < 12:
        return 'graze', 0, True
    if p <= 14:
        return 'stand', 0, True
    if p == 15:
        return 'back', 0, True
    if p == 16:
        return 'turn', 2, True
    if p <= 24:
        return 'ab'[p % 2], (-1, -4, -8, -12, -15, -18, -20, -20)[p - 17], False
    return 'ab'[p % 2], (-17, -14, -11, -8, -5, -2)[p - 25], True


def doe(im, P, p):
    """Lay the doe at pose p. Left of the middle of P['cover'], the trunk she steps behind, she is out of sight."""
    pose, dx, right = doe_at(p)
    cover = P['trunks'][P['cover']][0]
    rows, (x, foot) = POSES[pose], P['doe']
    for j, row in enumerate(rows):
        for i, ch in enumerate(row if right else row[::-1]):
            px, py = x + dx + i, foot - len(rows) + 1 + j
            if ch in DOE and py < N and np.interp(py, [q[1] for q in cover], [q[0] for q in cover]) < px < N:
                im[py, px] = arr(DOE[ch])


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 1.9), (9, 3.0), (19, 4.8), (30, 6.4)], warm=(50, 19, 22), shore=27, level=27,
        ridge=[(0, 14), (20, 11.5), (40, 14), (64, 10)], trees=[(0, 18), (18, 20), (34, 21.4), (48, 20), (64, 16)],
        pink=[(32, 22.4, 2.6), (36, 23.4, 2.0), (54, 21, 2.6)],
        bank=[(0, 31), (14, 32), (28, 33.6), (40, 37), (50, 42), (58, 47), (64, 51)],
        gaps=[(24, 37.4, 11, 2.8), (46, 49, 6, 2)], ranks=55, doe=(17, 40), cover=1,
        trunks=[([(46, -2, 2.6), (43.4, 14, 3), (39.6, 30, 3.6), (38.6, 37, 5)], 23, 27),
                ([(16, -2, 9), (11.4, 16, 10), (6, 36, 11.5), (4, 47, 13), (3, 53, 17)], 3, 31),
                ([(62, -2, 6), (57, 14, 6.6), (51, 33, 7.4), (48.6, 45, 8.6), (48, 49, 11)], 11, 33)],
        limbs=[[(17, 13, 3), (22, 8, 2), (29, 6, 1.6), (35, 2, 1)], [(27, 7, 1), (31, 8, 1), (34, 11, 1)],
               [(43.4, 13, 1.4), (48, 6, 1), (51, 0, 1)], [(8, 17, 2.4), (3, 9, 2), (-2, 5, 1.4)],
               [(59, 15, 2), (63, 9, 1.4), (66, 7, 1)]],
        tufts=[(20, 3), (23, 5), (25, 2), (27, 9), (30, 3), (33, 5), (34, 12), (36, 1), (31, 11), (38, 4), (22, 11), (41, 0),
               (29, 0), (50, 4), (52, 2), (48, 9), (49, 1), (54, 0), (2, 4), (5, 7), (0, 10), (4, 1), (8, 3), (61, 6),
               (62, 12), (62, 2)],
        near=[(18, 65, 14, 'mid', 1), (44, 66, 14, 'mid', -1), (3, 65, 18, 'mid', 1), (31, 66, 20, 'big', 1),
              (58, 66, 18, 'big', -1)]),
    False: dict(
        sky=[(0, 2.1), (4, 2.5), (14, 3.4), (24, 4.9), (34, 6.6)], warm=(44, 30, 20), shore=36, level=36,
        ridge=[(0, 26), (20, 27.5), (40, 28), (64, 24)], trees=[(0, 28), (18, 31), (34, 32), (48, 30.6), (64, 27)],
        pink=[(36, 32.4, 2.2), (40, 33.2, 1.8)],
        bank=[(0, 39), (14, 40), (28, 41.4), (40, 44), (50, 48), (58, 52), (64, 55)],
        gaps=[(23, 43.8, 9, 3.2)], ranks=58, doe=(17, 47), cover=0,
        trunks=[([(10, -2, 7), (8, 14, 8), (5.4, 36, 9.6), (4, 50, 11.6), (3, 55, 15)], 3, 37),
                ([(60.6, -2, 5), (58, 16, 5.6), (54, 38, 6.4), (52.4, 48, 7.6), (52, 51, 10)], 11, 38)],
        limbs=[[(5, 18, 2), (1, 11, 1.4), (-2, 8, 1)], [(60, 17, 1.6), (63, 11, 1)]],
        tufts=[(14, 1), (1, 7), (3, 10), (0, 14), (3, 3), (62, 8), (61, 13), (54, 1), (0, 1), (17, 0), (51, 0)],
        near=[(17, 66, 12, 'small', 1), (46, 66, 12, 'small', -1), (3, 66, 15, 'mid', 1), (32, 67, 17, 'big', 1),
              (60, 66, 15, 'mid', -1)]),
}
LEAVES = [(1, -8, -4, 5.0), (0, 8, -4, 5.2), (6, -6, -5, 4.4), (7, 6, -3, 4.2)]
_STILL = {}


def breath(p):
    """One slow breath of air at pose p, 0..1 per pixel: a soft band that crosses the flowers from the river, once a loop."""
    d = (XX - 0.3 * (YY - 50) - (92 - 6.0 * (p - 1))) / 24.0
    return np.where(np.abs(d) < 1, 0.5 + 0.5 * np.cos(np.pi * d), 0.0)




def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = sky(P['sky'], P['warm'])
        ridge(im, P['ridge'], P['shore'], 4.8, 7.6, 2)
        far_bank(im, P['trees'], P['shore'], 'va_mist', 4.4, 5.6, 5, 6, P['pink'])
        near = [(x, y + 3.4) for x, y in P['trees']]
        far_bank(im, near, P['shore'], 'va_bluebells_far', 3.4, 5.4, 8, 5)
        river(im, P)
        C, front = carpet(P)
        F = Tones()
        for pts in P['limbs']:
            limb(F, pts)
        for pts, seed, base in P['trunks']:
            sycamore(F, pts, seed, base)
        young_leaves(F, P['tufts'], 4)
        _STILL[art] = im, C, front, F
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    back, C, front, F = still(art)
    im = back.copy()
    for row, deep, a, way in ((P['shore'] - 0.5, 4.2, 0.85, 1), (P['shore'] + 5, 1.8, 0.45, -1)):
        m = whole(a * mist(p, row, deep, row % 3, way), 8)[..., None]
        im = im * (1 - m) + colours('va_mist', 8.8 + 0 * XX) * m
    air = breath(p)
    C.lay(im, air, ('va_bluebell', 'va_green'))
    doe(im, P, p)
    front.lay(im, air, ('va_bluebell', 'va_green'))
    F.lay(im)
    G = Tones()
    for i, (x, foot, high, size, way) in enumerate(P['near']):
        sway = -1 if air[min(63, foot - high + 4), min(63, x)] > 0.5 else 0
        plant(G, x, foot, high, size, way, sway, LEAVES)
    G.lay(im, 0.7 * air, ('va_bluebell',))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'flowers')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp(name, i / 10))) for t in TEXT
               for name, low in SAFE.items() for i in range(round(low * 10), 101)) >= 4.5
    skies = {'mist': [(y, ramp('va_sky', s)) for y, s in PLAN[False]['sky'][1:4]]}
    keep = {hexc(c) for c in sky(PLAN[False]['sky'], PLAN[False]['warm'])[0:26, 32]} | set(DOE.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
