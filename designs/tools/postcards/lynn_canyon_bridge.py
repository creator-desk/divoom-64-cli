"""lynn-canyon-bridge: Canyon Footbridge, of the British Columbia series.

The picture. The bottom of a narrow canyon in North Vancouver on a soft, misty day in May. We stand beside a clear pool, pale
jade over the stones at its edge and deep emerald in the middle, and look up the creek. Dark wet walls with moss on every ledge
rise on both sides, big cedars lean in from the rims, and a small white cascade feeds the pool from the back. High above, against
pale mist, a slender footbridge hangs in one shallow curve from rim to rim.

Something alive. Someone in a red jacket crosses the bridge, which gives a little under every step. On a wet boulder near
us stands an American dipper: plump, slate grey, its short tail cocked.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the walker has set out from the left and
the dipper stands on its boulder. A slow wave of one row runs along the deck. The dipper bobs, and dives off the boulder as the
walker reaches the far cedars. Rings spread. It pops up beside the boulder, hops out and bobs again, and the next walker sets out.
All the while drops fall from the cedar boughs and ring the pool.

The face. The same view with the bridge lower, below row 28: the clock and the date sit on plain mist between the two walls,
and nothing at x 10-54 above row 28 changes.

The series' ramps, its text pair and the helper class Tones are the opener's (stanley_park_seawall.py).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lynn-canyon-bridge'
FRAMES, SPEED = 48, 200
META = {"title": "Canyon Footbridge", "category": "nature",
        "description": "A swaying footbridge crosses a green canyon pool in North Vancouver, with dripping cedars and a dipper "
                       "diving from a boulder below. #canyon #forest #pixelart"}
# the series' day pair, dark on pale: a deep spruce clock and an arbutus-red date
TEXT = ('#06332C', '#5E1020')

# Shadow .. full light, 11 steps (0-10). The first four are the series' own, from its opener.
pk.register_ramps({
    # evening and soft day sky: slate blue (0-1), periwinkle (2-3), lilac (4), pink (5-6), apricot (7-8), pale gold (9-10)
    'bc_sky': pk.make_ramp(['#5878B4', '#8EA4D2', '#C6B2DA', '#F2B6C6', '#FFC8A2', '#FFEABC']),
    # cedars and firs: blue shade (0-2), deep cedar green (3-5), lit needles (6-8), low sun on them (9-10)
    'bc_cedar': pk.make_ramp(['#0A1C36', '#0E3442', '#1A504A', '#387656', '#7CA462', '#E0D48C']),
    # meadow, sedge, fern and new leaf: blue-green shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'bc_leaf': pk.make_ramp(['#12363E', '#1C5E4A', '#428A42', '#88B640', '#C8DA5C', '#FAF2A6']),
    # mist, spray, foam, snow: blue shade (0-2), silver (3-6), rose-white (7-8), warm white (9-10)
    'bc_mist': pk.make_ramp(['#4A5E82', '#7C92B0', '#AEBECE', '#D4DADE', '#F2E4DE', '#FFF6E6']),
    # the canyon's misty sky: soft blue (0-3), silver green (4-6), cream where the light comes through (8-10)
    'bc_lynn_sky': pk.make_ramp(['#7FA6C4', '#A6C6D6', '#CBDFDC', '#E8EDDC', '#FDF4DC']),
    # forest and rock far up the canyon, in mist
    'bc_lynn_far': pk.make_ramp(['#2C5C62', '#4F827E', '#80AC9E', '#B0CFBC', '#DCE8D2']),
    # wet canyon rock: blue-black (0-2), slate (3-5), grey-green in the light (6-8), shine (9-10)
    'bc_lynn_rock': pk.make_ramp(['#10202E', '#1F3842', '#3A5658', '#647C72', '#9CAC92', '#DADFC0']),
    # the pool: deep (0-1), emerald (2-4), jade (5-7), pale jade over stones (8-9), shine (10)
    'bc_lynn_jade': pk.make_ramp(['#08343E', '#0B5450', '#10795F', '#2FA67C', '#7CCFA0', '#C2EBC0', '#F4FBE2']),
    # the cascade: blue-green shade (0-3), silver (4-7), white (8-10)
    'bc_lynn_foam': pk.make_ramp(['#2E7482', '#6FACB0', '#AED6D0', '#DDF0E6', '#FFFDF2']),
    # stones under the clear water and at its edge
    'bc_lynn_stone': pk.make_ramp(['#2A4A50', '#4E7468', '#7E9C80', '#B4BE98', '#E6E2C0']),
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
            im[on] = colours(name, whole(s, 4 if name in ('bc_sky', 'bc_dusk') else 2))[on]


# ---- the canyon

def inside(pts):
    """The pixels inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def crag(T, pts, seed, step, light, lean=0.25, size=(4.2, 7.5), moss=0.6, ramp='bc_lynn_rock', green='bc_leaf', mstep=3.6):
    """A wall of wet rock: long leaning blocks, one tone each, with a dark seam below and a lit edge toward the light; moss lies on
    the blocks' tops. light: -1 when the wall's bright side is its left one, 1 its right; moss: the share of blocks that carry it."""
    on = inside(pts)
    rnd = np.random.RandomState(seed)
    w, h = size
    cx, cy = [], []
    for r in range(-2, int(N / h) + 3):
        for c in range(-2, int(N / w) + 3):
            cx.append((c + 0.5 * (r % 2) + rnd.uniform(-0.34, 0.34)) * w)
            cy.append((r + rnd.uniform(-0.36, 0.36)) * h)
    cx, cy = np.array(cx), np.array(cy)
    tone, mossy = rnd.uniform(-1, 1, len(cx)), rnd.uniform(0, 1, len(cx)) < moss
    u = XX + lean * YY + 1.2 * (vn(XX, YY, 3, seed) - 0.5)
    d = np.hypot((u[..., None] - cx - lean * cy) / w, (YY[..., None] - cy) / h)
    cell = np.argmin(d, axis=2)
    up, side = np.roll(cell, 1, 0) != cell, np.roll(cell, -light, 1) != cell
    down = np.roll(cell, -1, 0) != cell
    s = step + 1.15 * tone[cell] + 1.2 * side - 1.1 * down
    T.put(on, ramp, whole(np.clip(s, 0.3, 9)))
    deep = (YY - cy[cell]) / h + 0.5                      # how far down its block a pixel lies
    lies = on & mossy[cell] & (deep < 0.30 + 0.45 * (vn(XX, YY, 1.6, seed + 4) - 0.3))
    T.put(lies, green, whole(np.clip(mstep + 1.3 * up + 0.9 * side + 0.8 * tone[cell] - 1.4 * (deep > 0.28), 0.6, 8)))
    return on


def cedar(T, boughs, side, tone):
    """A near red cedar at the panel's edge, as long boughs by hand, upper ones first: (column and row where it leaves the stem,
    reach, how far its tip droops, seed). Each falls in an easy curve with a ragged fringe of hanging sprays, pale on top and dark
    beneath. side: 1 when the boughs reach right."""
    for x0, y0, reach, droop, seed in boughs:
        for i in range(reach + 1):
            u = i / reach
            y = y0 + droop * u ** 1.5
            spray = float(_hash(i // 2, seed, 3))
            long = (5.6 * (1 - u) ** 0.55 + 1.6) * (0.55 + 0.75 * spray)
            for j in range(int(round(long)) + 1):
                s = tone + (2.6 if j == 0 else 1.1 if j == 1 else -0.35 * j) + 1.5 * (spray - 0.5) + 1.2 * u
                T.dot(x0 + side * i, y + j, 'bc_cedar', max(0.6, round(s)))


def far_wood(T, trees, step, seed):
    """Far cedars in the canyon's mist, as soft overlapping cones: (stem, row of the tip, spread a row)."""
    for n, (x, top, wide) in enumerate(trees):
        d = YY - top
        half = 0.3 + wide * d + 0.7 * (_hash(YY // 2, XX > x, seed + n) - 0.5) * (d > 1)
        on = (d >= 0) & (np.abs(XX - x) <= np.where(d < 1, 0.4, half)) & (d < 16)
        T.put(on, 'bc_lynn_far', whole(step + 0.7 * (XX > x) - 0.6 * (XX < x) + 0.10 * d, 2))


def pool(T, P):
    """The pool: deep emerald in the middle, jade toward its edges, pale and clear over the stones near us; the sky's light lies
    down its middle in level broken bars, and the walls darken its sides."""
    on = inside(P['pool'])
    hor = P['shore']
    d = (YY - hor) / (63 - hor)
    sx, sy = P['shallow']
    shoal = np.hypot((XX - sx) / P['reach'][0], (YY - sy) / P['reach'][1]) + 0.16 * (vn(XX, YY * 1.6, 5, 61) - 0.5)
    bx, by = P['shoal']
    shoal = np.minimum(shoal, np.hypot((XX - bx) / 17, (YY - by) / 10.5) + 0.22 * (vn(XX, YY * 1.6, 4, 64) - 0.5) + 0.12)
    s = 3.0 + 0.8 * d + 5.0 * ease(1.2 - shoal)
    gap = P['gleam'] + 1.5 * (vn(0 * XX, YY, 2.0, 62) - 0.5)
    sheen = np.exp(-((XX - gap) / (4.5 + 6 * d)) ** 2) * np.clip(1.1 - 1.5 * d, 0, 1)
    bar = vn(XX * 0.22, YY, 1.1, 63)
    s = s + 3.4 * sheen * (0.35 + bar) + 1.0 * (bar - 0.5)
    left, right = P['banks']
    edge = np.minimum(XX - curve([(r, x) for x, r in left], YY), curve([(r, x) for x, r in right], YY) - XX)
    s = s - 1.7 * np.clip(1 - edge / 7, 0, 1) * (1 - ease(1.5 - shoal))
    T.put(on, 'bc_lynn_jade', whole(np.clip(s, 0.6, 9)))
    for x, y, rx, ry, tone in P['stones']:                # stones on the bed, tinted by the water over them
        q = ((XX - x) / rx) ** 2 + ((YY - y) / ry) ** 2
        T.put(on & (q <= 1.0), 'bc_lynn_stone', tone)
        T.put(on & (q <= 1.0) & (YY - y < -0.35 * ry) & (XX > x - 0.5 * rx), 'bc_lynn_stone', tone + 1.6)
        T.put(on & (q <= 1.0) & (YY - y > 0.4 * ry), 'bc_lynn_stone', tone - 1.6)
    return on


def boulder(T, faces):
    for pts, name, step in faces:
        T.put(inside(pts), name, step)


# ---- the bridge

def level(rows, least=6):
    """A sagging line without a kink at its lowest point: a last step shorter than `least` pixels joins the row above it."""
    low = rows == rows.max()
    return np.where(low & (low.sum() < least), rows - 1, rows)


def bridge(P, p):
    """The bridge at pose p: its rows for every column. A slow wave of one row runs along it once a loop."""
    x = np.arange(N, dtype=float)
    wave = 0.75 * np.sin(2 * math.pi * p / BEATS - x * 0.085 + 0.9) * P['span'](x)
    deck = level(np.round(curve(P['deck'], x) + wave).astype(int))
    rail = deck - 3
    main = level(np.round(curve(P['cable'], x) + wave).astype(int))
    return deck, rail, np.minimum(main, rail - 2)


def lay_bridge(im, P, p, walker=None):
    deck, rail, main = bridge(P, p)
    x0, x1 = P['ends']
    ink = {n: np.array(rgb(c), float) for n, c in BRIDGE.items()}
    for x in range(x0, x1 + 1):
        near = walker is not None and walker[0] - 1 <= x <= walker[0] + 2
        dark = im[max(0, rail[x]), x] @ [0.299, 0.587, 0.114] < 120
        if not near and not dark:                          # the lines end where they reach the dark trees and rock
            im[rail[x], x] = ink['rail']
        if 0 <= main[x]:
            dark = im[main[x], x] @ [0.299, 0.587, 0.114] < 120
            if not dark:
                im[main[x], x] = ink['cable']
        im[deck[x], x] = ink['plank']
        im[deck[x] + 1, x] = ink['beam']
    for x, part in P['hangers']:                          # each meets a line only at its ends, and none stands above another
        if walker is not None and walker[0] - 1 <= x <= walker[0] + 2:
            continue
        a, b = (rail[x], deck[x]) if part == 'low' else (main[x], rail[x])
        for y in range(max(0, a + 1), b):
            im[y, x] = 0.42 * im[y, x] + 0.58 * ink['rail']
    return deck


BRIDGE = dict(plank='#B4683C', beam='#3C2430', cable='#33424E', rail='#566870')
WALKER = [['hs', 'jj', 'jj', 'tt'], ['hs', 'jj', 'jj', 't.'], ['hs', 'jj', 'jj', 'tt'], ['hs', 'jj', 'jj', '.t']]
WALKER_INK = dict(h='#4A2430', s='#F2B690', j='#E83A34', t='#2A2A50')

# ---- the dipper, drawn by hand, facing the pool. h brown-grey head, e its eye, y bill, b slate body, w lit wing, u underside,
# t tail, l leg
DIPPER = {
    'stand': ['..hhh....',
              'yhehhh..t',
              '..hhhbbtt',
              '..hbbwwb.',
              '..ubbbwb.',
              '...uubb..',
              '....l.l..'],
    'bob': ['..hhh...t',
            'yhehhh.tt',
            '..hhbwwb.',
            '..ubbbwb.',
            '...uubb..',
            '....lll..'],
    'lean': ['.....bbtt',
             '..hhbwwb.',
             '.hehbbwb.',
             'y.hhuub..',
             '....l.l..'],
    'dive': ['......tt.',
             '....bbt..',
             '..hbwb...',
             '.hhbb....',
             '.heh.....',
             'y........'],
    'float': ['..hhh....',
              'yhehhh..t',
              '..hhbbbtt',
              '...bwwb..'],
    'hop': ['..hh.ww..',
            'yhehww..t',
            '..hhbwbtt',
            '..hbbbwb.',
            '...uubb..'],
}
DIPPER_INK = dict(h='#565060', e='#F2E8DC', y='#1C1E2C', b='#3E4A62', w='#6E82A0', u='#2C3450', t='#2C3450', l='#E0A890')
# (from this pose on, its pose, where it is: on its boulder, leaning out, in the air, in the water, hopping out)
DIPS = [(0, 'stand', 'top'), (3, 'bob', 'top'), (4, 'stand', 'top'), (7, 'bob', 'top'), (8, 'stand', 'top'), (12, 'lean', 'edge'), (13, 'dive', 'air'),
        (14, None, 'top'), (20, 'float', 'pool'), (23, 'hop', 'out'), (24, 'stand', 'top'), (27, 'bob', 'top'), (28, 'stand', 'top')]


def figure(im, rows, x, foot, ink):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 3.4), (10, 5.0), (20, 7.6), (28, 9.4), (40, 9.0)],
        woods=[([(27, 28, 0.5), (37, 25, 0.42), (44, 25, 0.46)], 8.0, 21), ([(21, 28, 0.6), (31, 29, 0.62), (41, 28, 0.56)], 6.6, 24)],
        back=[(18, 46), (18, 35), (23, 33.4), (29, 34), (31, 32.6), (38, 33), (42, 31.4), (50, 31), (50, 46)],
        mids=[[(8, 48), (8, 24), (14, 23), (18, 25.6), (20, 30), (23, 33), (23.6, 38), (26, 41), (27, 46)],
              [(39, 46), (40.6, 40), (40, 35), (43, 31), (44, 27), (49, 24.4), (60, 24), (60, 48)]],
        nears=[[(-1, 60), (-1, 12), (6, 11.4), (10, 13), (11.6, 19), (10.6, 24), (14.6, 29), (14, 35), (18, 41), (19.4, 45), (14, 49.6), (7, 53), (3, 57)],
               [(44.6, 45.4), (48, 41), (48.4, 35), (52, 30), (51, 24), (54, 18), (54, 15.6), (65, 15), (65, 55), (58, 51), (51, 48)]],
        cedars=[([(54, 7, 5, 4, 41), (55, 1, 8, 5, 42), (65, -5, 14, 6, 43), (65, 1, 11, 6, 44), (66, 6, 15, 5, 45), (66, 12, 10, 5, 46), (65, 16, 8, 4, 47)], -1, 2.4),
                ([(-1, -8, 18, 6, 51), (-1, -2, 13, 6, 52), (-2, 3, 19, 7, 53), (-1, 8, 11, 5, 54), (-2, 12, 13, 5, 55)], 1, 2.8)],
        stems=[(-1, 2, 14, 0), (-1, 10, 18, 9), (62, 65, 20, 0), (55, 65, 20, 11)],
        fall=dict(steps=[(33, 38, 35.5, 34.6, 1.0, 1.6), (39, 45, 32.6, 31, 2.1, 3.1)],
                  foam=[(27, 46, 9, 9), (25, 47, 4, 8), (31, 47, 6, 8), (28, 49, 4, 7), (36, 48, 3, 7), (22, 50, 3, 6)]),
        shore=45, pool=[(16, 45), (46, 45), (51, 48), (58, 51), (65, 55), (65, 65), (-1, 65), (-1, 59), (3, 57), (7, 53), (14, 49)],
        banks=([(17, 45), (14, 49), (7, 53), (3, 57), (-8, 64)], [(46, 45), (51, 48), (58, 51), (65, 55), (74, 64)]), gleam=33,
        shallow=(8, 68), shoal=(46, 58), reach=(24, 13),
        stones=[(5, 61.5, 3.4, 1.7, 5), (12.5, 60.4, 2.6, 1.2, 6), (19, 62.4, 3.2, 1.5, 4.6), (10.6, 64, 3.2, 1.6, 7), (27, 63.2, 2.4, 1.0, 5), (1, 64, 3, 1.8, 6.4),
                (36, 58.6, 2.4, 0.9, 6), (34.6, 62, 2.6, 1.2, 5.4), (41, 55.4, 2.0, 0.6, 6.4)],
        rock=[([(37, 65), (39, 60.6), (43, 57.2), (48, 55.6), (56, 55.4), (62, 57), (66, 60), (66, 65)], 'bc_lynn_rock', 2),
              ([(42, 58.2), (46, 55.5), (56, 55.4), (60.6, 56.4), (57, 58.8), (48, 59.6)], 'bc_lynn_rock', 6),
              ([(57, 58.8), (60.6, 56.4), (66, 60), (66, 65), (59, 65)], 'bc_lynn_rock', 4),
              ([(55, 55.4), (61, 56.4), (64, 58.6), (59.6, 59.4), (57.4, 57.2)], 'bc_leaf', 5),
              ([(41, 63), (45, 60.4), (50, 61), (47, 65), (41, 65)], 'bc_lynn_rock', 3)],
        bird=dict(top=(45, 56), edge=(43, 56), air=(34, 58), pool=(29, 59), out=(38, 57)),
        deck=[(0, 8), (12, 14.4), (24, 18.8), (35, 20.6), (46, 19.6), (63, 14)], cable=[(0, -8), (12, 3.2), (24, 11), (35, 14.4), (46, 12.6), (63, 2)],
        span=lambda x: np.clip(np.minimum(x - 8, 58 - x) / 12, 0, 1), ends=(8, 57),
        hangers=[(14, 'low'), (19, 'high'), (24, 'low'), (30, 'low'), (35, 'high'), (40, 'low'), (45, 'high'), (49, 'low')],
        walk=(6, 56), drips=[(13, 18, 52, 4, 1), (17, 20, 50, 21, 1), (51, 23, 46, 15, 0), (9, 18, 55, 28, 1), (54, 21, 48, 30, 0)]),
    False: dict(
        sky=[(0, 3.2), (10, 4.6), (20, 6.2), (30, 8.2), (40, 9.4), (46, 9.0)],
        woods=[([(25, 42, 0.9), (41, 41, 0.8)], 8.0, 21), ([(21, 42, 0.8), (30, 43, 1.0), (44, 41, 0.8)], 6.6, 24)],
        back=[(18, 53), (18, 45), (23, 44), (29, 44.6), (31, 43.6), (38, 44), (42, 42.4), (50, 42), (50, 53)],
        mids=[[(6, 55), (6, 35), (12, 35.4), (16, 38), (18.6, 42), (22, 44), (22.6, 47), (25, 49), (26, 53)],
              [(40, 53), (41.6, 48), (41, 45.6), (44, 42), (45, 39), (49, 36.6), (60, 36), (60, 55)]],
        nears=[[(-1, 64), (-1, 22), (5, 21.4), (8, 24), (9.4, 30), (8.6, 35), (12.6, 39), (12, 44), (16, 48.6), (17.4, 51.6), (12, 55), (5, 58), (2, 61)],
               [(46, 51.6), (49.4, 48), (49.8, 44), (53.4, 40), (52.6, 34), (55.4, 29), (55.4, 26), (65, 25), (65, 59), (58, 55.6), (51, 53.4)]],
        cedars=[([(65, 3, 6, 7, 43), (65, 9, 8, 6, 44), (66, 15, 9, 6, 45), (66, 21, 8, 5, 46), (65, 26, 8, 4, 47)], -1, 2.4),
                ([(-1, 1, 10, 7, 51), (-1, 7, 9, 6, 52), (-2, 13, 12, 6, 53), (-1, 19, 9, 5, 54), (-2, 23, 11, 5, 55)], 1, 2.8)],
        stems=[(-1, 2, 24, 0), (-1, 8, 30, 22), (62, 65, 30, 2), (57, 65, 32, 24)],
        fall=dict(steps=[(43, 46, 35.5, 34.6, 1.0, 1.5), (47, 51, 32.6, 31.2, 2.0, 2.8)],
                  foam=[(27, 52, 9, 9), (25, 53, 4, 8), (32, 53, 5, 8), (28, 55, 4, 7), (22, 56, 3, 6)]),
        shore=52, pool=[(14, 52), (48, 52), (51, 53.4), (58, 55.6), (65, 59), (65, 65), (-1, 65), (-1, 62), (2, 61), (5, 58), (12, 55)],
        banks=([(16, 52), (12, 55), (5, 58), (2, 61), (-6, 64)], [(47, 52), (51, 53.4), (58, 55.6), (65, 59), (74, 64)]), gleam=33,
        shallow=(8, 68), shoal=(45, 59), reach=(24, 9),
        stones=[(5, 62.6, 3.0, 1.2, 5), (12.5, 61.8, 2.6, 1.0, 6), (19, 63.2, 3.2, 1.1, 4.6), (31.6, 62, 2.2, 0.9, 5.6), (27, 63.6, 2.4, 0.9, 5)],
        rock=[([(36, 65), (38, 62), (42, 59.8), (47, 59), (58, 58.8), (63, 60), (66, 62), (66, 65)], 'bc_lynn_rock', 2),
              ([(41, 60.6), (45, 58.9), (58, 58.8), (62, 59.6), (58, 61.4), (46, 61.8)], 'bc_lynn_rock', 6),
              ([(58, 61.4), (62, 59.6), (66, 62), (66, 65), (60, 65)], 'bc_lynn_rock', 4),
              ([(57, 58.8), (62, 59.4), (65, 61), (61, 61.8), (59, 60.4)], 'bc_leaf', 5)],
        bird=dict(top=(44, 59), edge=(42, 59), air=(33, 60), pool=(27, 61), out=(37, 60)),
        deck=[(0, 28.4), (9, 32.4), (22, 37), (35, 38.8), (47, 37.4), (64, 31.4)], cable=[(0, 22), (9, 27.6), (22, 32.2), (35, 33.9), (47, 32.4), (64, 25)],
        span=lambda x: np.clip(np.minimum(x - 10, 54 - x) / 12, 0, 1), ends=(6, 59),
        hangers=[(13, 'low'), (18, 'high'), (23, 'low'), (29, 'low'), (34, 'high'), (39, 'low'), (44, 'high'), (49, 'low')],
        walk=(6, 56), drips=[(11, 36, 57, 4, 1), (15, 40, 56, 21, 1), (51, 40, 51, 15, 0), (8, 36, 59, 28, 1)]),
}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        A = Tones()
        s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
        A.put(YY < N, 'bc_lynn_sky', whole(s, 4))
        for trees, step, seed in P['woods']:
            far_wood(A, trees, step, seed)
        crag(A, P['back'], 5, 4.2, 1, moss=0.8, size=(5, 4), green='bc_leaf', mstep=4.2)
        crag(A, P['mids'][0], 8, 4.0, 1, lean=-0.2, moss=0.7, mstep=4.0)
        crag(A, P['mids'][1], 9, 3.4, -1, lean=0.2, moss=0.7, mstep=3.6)
        pool(A, P)
        crag(A, P['nears'][0], 13, 2.6, 1, lean=-0.25, moss=0.62)
        crag(A, P['nears'][1], 14, 2.0, -1, lean=0.25, moss=0.62, mstep=3.0)
        B = Tones()
        for a, b, foot, top in P['stems']:
            B.put((XX >= a) & (XX <= b) & (YY <= foot) & (YY >= top), 'bc_cedar', whole(1.2 + 1.6 * vn(XX, YY * 1.6, 1.8, 9)))
        for boughs, side, tone in P['cedars']:
            cedar(B, boughs, side, tone)
        for _ in range(2):                                 # no lone specks of sky between the boughs
            tree = B.name >= 0
            beside = sum(np.roll(tree, q, a).astype(int) for q, a in ((1, 0), (-1, 0), (1, 1), (-1, 1)))
            B.put(~tree & (beside + (XX < 1) + (XX > 62) + (YY < 1) >= 3), 'bc_cedar', 2)
        C = Tones()
        boulder(C, P['rock'])
        _STILL[art] = A, B, C
    return _STILL[art]


_STILL = {}


def cascade(im, P, p):
    """The small white fall at the back: two unlike steps, the lower one thrown to the side by a ledge, in soft threads that slide
    down two rows a pose, with foam at its foot and a few flecks drifting off."""
    F = P['fall']
    for top, foot, x0, x1, half0, half1 in F['steps']:
        for y in range(top, foot + 1):
            t = (y - top) / max(1, foot - top)
            c, half = x0 + (x1 - x0) * t, half0 + (half1 - half0) * t
            a, b = int(round(c - half)), int(round(c + half))
            for x in range(a, b + 1):
                tone = (7.2, 9.0, 6.0, 8.2, 5.2, 8.8, 6.8)[(x + top) % 7]
                q = (y - 2 * p + 6 * ((x * 5) % 7)) % 16
                tone -= 1.5 * (0.5 + 0.5 * math.cos(2 * math.pi * q / 16)) + 1.6 * (x == a) - 1.6 * (y == top)
                im[y, x] = colours('bc_lynn_foam', np.array(round(2 * min(10, max(2, tone))) / 2))
    for x, y, w, tone in F['foam']:
        slip = round(math.sin(2 * math.pi * (p / BEATS + 0.21 * y))) if tone < 8 else 0
        for i in range(x + slip, x + slip + w):
            im[y, i] = colours('bc_lynn_jade', np.array(float(tone)))


def ring(im, water, x, y, age, strength=1.0):
    """A ring spreading on the pool, as two unlike open arcs, `age` poses old; it begins as a dash."""
    if not 0 <= age < 5:
        return
    rx, ry = 1.0 + 1.25 * age, 0.5 * age
    for side, a, b in ((-1, -0.75, 0.55), (1, -0.5, 0.8)) if age else ((1, -1, 1),):
        for t in np.linspace(a, b, 24):
            i, j = int(round(x + rx * t)), int(round(y + side * ry * math.sqrt(max(0, 1 - t * t))))
            if 0 <= i < N and 0 <= j < N and water[j, i]:
                im[j, i] = colours('bc_lynn_jade', np.array(min(9.2, 6.6 + strength * (2.2 - 0.4 * age))))


def frame_at(p, art):
    P = PLAN[art]
    A, B, C = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    water = (A.name == A.index('bc_lynn_jade')) | (A.name == A.index('bc_lynn_stone'))
    cascade(im, P, p)
    w = (p + 7) % BEATS                                   # the walker: on the bridge for 24 poses, gone for 8
    who = None
    if w < 24:
        x = P['walk'][0] + 2 * w
        who = (x, WALKER[w % 4])
    deck = lay_bridge(im, P, p, who)
    if who:
        figure(im, who[1], who[0], deck[who[0]] - 1, WALKER_INK)
    B.lay(im)
    for x, top, foot, start, rings in P['drips']:                # drops from the boughs, each a short streak, and their rings
        t = (p - start) % BEATS
        fall = top + (1.2 * t + 0.42 * t * t)
        if fall < foot:
            for j in range(3):
                y = int(fall) - j
                if top < y < foot:
                    im[y, x] = im[y, x] + (colours('bc_lynn_foam', np.array(8.0)) - im[y, x]) * (0.95 - 0.3 * j)
        elif rings:                                       # the others end on the rock at the water's edge
            t0 = min(i for i in range(BEATS) if top + 1.2 * i + 0.42 * i * i >= foot)
            ring(im, water, x, foot, t - t0)
    bx, by = P['bird']['pool']
    ring(im, water, bx + 2, by - 1, p - 14, 1.3)
    ring(im, water, bx + 4, by, p - 19, 1.2)
    C.lay(im)
    _, pose, place = [q for q in DIPS if q[0] <= p][-1]
    if pose:
        figure(im, DIPPER[pose], *P['bird'][place], DIPPER_INK)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'canyon')


if __name__ == '__main__':
    skies = {'mist': [(y, pk.shade('bc_lynn_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {c for ink in (BRIDGE, WALKER_INK, DIPPER_INK) for c in ink.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
