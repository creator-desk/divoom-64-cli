"""camas-meadow: Camas Meadow, for the British Columbia series.

The picture. A clear morning in early May on Vancouver Island, seen from low among the flowers. Blue camas floods a meadow
that runs down to the sea: near us tall spikes of loose six-petalled stars stand against the bright water, with buds still shut at their
tips; farther off they are small spikes, and then level drifts of blue over fresh green. A Garry oak, short, grey and
crooked, leans over the meadow from the right with moss on its elbows and its new leaves yellow-green. Mossy grey rock breaks
through the flowers, with a few buttercups. Behind lie a strip of sea and one low blue island.

Something alive. A rufous hummingbird, copper-orange with a red throat, hovers at a tall camas.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the bird feeds at the tall flower on the
left. It backs off, turns, darts across to a second flower, feeds there, and comes back the same way. Its wings are a pale fan of
blur that shifts slowly. While it is away a breeze crosses the meadow from left to right as one wave of light, and each tall
spike nods a pixel as it passes. The dapples under the oak brighten and dim once by a step or less.

The face. The same meadow lower on the panel, with the oak in the right side column: the clock and the date sit on plain sky,
and nothing at x 10-54 above row 28 changes.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'camas-meadow'
FRAMES, SPEED = 48, 200
META = {"title": "Camas Meadow", "category": "nature",
        "description": "Blue camas flowers fill a meadow under a twisted Garry oak on Vancouver Island, with the sea behind and a "
                       "rufous hummingbird hovering from flower to flower. #wildflowers #hummingbird #pixelart"}
TEXT = ('#06332C', '#5E1020')         # the series' day pair, dark on pale


# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # meadow, sedge, fern and new leaf: blue-green shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'bc_leaf': pk.make_ramp(['#12363E', '#1C5E4A', '#428A42', '#88B640', '#C8DA5C', '#FAF2A6']),
    # slate mountains: near blue (0-3), middle slate (4-5), far lilac (6-8), rose haze or alpenglow (9-10)
    'bc_mount': pk.make_ramp(['#20304E', '#3A5274', '#627E9E', '#96A6C2', '#CCBED0', '#F8D6CA']),
    # granite and basalt: violet-black (0-2), slate grey (3-4), warm grey (5-6), grey-gold (7-8), sunlit (9-10)
    'bc_rock': pk.make_ramp(['#1C1A36', '#403C5A', '#6E6678', '#A2938E', '#D6C09C', '#FCE8BC']),
    # sea and fjord water: deep (0-2), blue-green (3-4), silver blue (5-6), lilac-rose (7-8), apricot shine (9-10)
    'bc_sea': pk.make_ramp(['#0C2446', '#1A4A6E', '#3C7C98', '#86A8C2', '#DCBCCC', '#FFDEBA']),
    # this meadow's clear sky: periwinkle (0-2), pale blue (3-5), silver (6-8), cream at the horizon (9-10)
    'bc_camas_sky': pk.make_ramp(['#7C98D0', '#98B4E0', '#B8D0EC', '#DCE8EC', '#FFF2D6']),
    # camas: deep blue shade (0-2), blue-violet (3-5), clear lilac-blue in the sun (6-8), the edge of a lit petal (9-10)
    'bc_camas': pk.make_ramp(['#17194E', '#2A2F8C', '#4550CC', '#7480EE', '#ABB2FC', '#E9E8FF']),
    # buttercups and the anthers of the camas: olive gold (0-3), yellow (5-8), pale gold (9-10)
    'bc_camas_gold': pk.make_ramp(['#6A5A1C', '#B8901C', '#F4C41E', '#FFE04C', '#FFF4AC']),
    # oak bark: violet shade (0-2), grey (4-6), pale lichen grey in the sun (8-10)
    'bc_camas_bark': pk.make_ramp(['#29263E', '#524E64', '#85808A', '#B8B0A6', '#E8DFCA']),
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
            im[on] = colours(name, whole(s, 4 if name == 'bc_camas_sky' else 2))[on]



SUN = (0.62, -0.78)                   # toward the sun: high on the right


# ---- sky, sea and island

def sky(T, stops):
    """A plain clear sky: stops of (row, step of bc_camas_sky)."""
    T.put(YY < N, 'bc_camas_sky', whole(np.interp(YY, *zip(*stops)), 4))


def sea(T, hor, foot):
    """A strip of bright sea: a pale line at the horizon, then silver blue to blue-green, in long level bars."""
    d = (YY - hor) / (foot - hor)
    s = 6.2 - 2.4 * d + 1.5 * (vn(XX * 0.16, YY, 1.0, 5) - 0.5)
    T.put((YY >= hor) & (YY <= foot + 4), 'bc_sea', whole(np.clip(s, 3.2, 6.4), 2))


def island(T, line, foot):
    """One low wooded island in haze: its skyline by hand, darker at the crest, with a pale line of shore."""
    top = np.round(np.interp(XX, *zip(*line)))
    on = (YY >= top) & (YY <= foot) & (XX >= line[0][0]) & (XX <= line[-1][0])
    s = 3.4 + 0.9 * (YY - top) / 3 + 1.2 * (vn(XX, YY * 0.7, 2.6, 8) - 0.5)
    T.put(on, 'bc_mount', whole(np.clip(s, 2.6, 5), 2))


# ---- the meadow

def meadow(T, P):
    """Fresh grass, with the far camas lying over it as level drifts: each has a wavering edge, a lit upper lip and a deep
    foot, and they grow longer gaps toward us. drifts: (column, row, half length, half depth, step)."""
    top = np.round(curve(P['edge'], XX))
    near = np.clip((YY - P['edge'][0][1]) / (64 - P['edge'][0][1]), 0, 1)
    s = 6.6 - 5.0 * near ** 0.7 + 1.5 * (vn(XX * 0.35, YY, 1.3, 31) - 0.5)
    T.put(YY >= top, 'bc_leaf', whole(np.clip(s, 1.0, 7.6), 2))
    for i, (cx, cy, half, deep, step) in enumerate(P['drifts']):
        u = (XX - cx) / half
        lean = cy + 0.03 * (XX - cx)
        wob = 0.75 + 0.6 * vn(XX, 0 * XX, 3.2, 50 + i)
        up, down = lean - deep * wob * (1 - u ** 2), lean + deep * wob * (1 - u ** 2)
        on = (np.abs(u) < 1) & (YY >= np.round(up)) & (YY <= np.round(down)) & (YY >= top)
        t = (YY - up) / np.maximum(1, down - up)
        tone = step + 1.5 - 2.6 * t + 1.2 * (vn(XX * 0.4, YY, 1.4, 60 + i) - 0.5)
        T.put(on, 'bc_camas', whole(np.clip(tone, 1.0, 8)))
    gap = vn(XX * 0.22, YY, 1.25, 91) > 0.74              # level gaps of grass between them
    T.put(gap & (YY > top) & (YY < P['edge'][0][1] + 10), 'bc_leaf', whole(np.clip(s, 1.0, 6.4), 2))


# small camas of the middle distance, by hand: a few loose flowers up a spike. 1 deep .. 5 lit, g stem
SPIKES = [['..2..', '..3..', '.43..', '..245', '54.3.', '.2454', '43.2.', '..42.', '..g..', '..g..'],
          ['.2..', '.3..', '.34.', '42.4', '.345', '42..', '.g..', '.g..'],
          ['..2.', '..3.', '.43.', '4.25', '.53.', '5.24', '.43.', '..g.', '..g.'],
          ['.3.', '42.', '.35', '42.', '.g.'],
          ['.3.', '.24', '53.', '.24', '.g.']]
SPIKE_INK = {'1': ('bc_camas', 1.4), '2': ('bc_camas', 2.8), '3': ('bc_camas', 4.2), '4': ('bc_camas', 6.0), '5': ('bc_camas', 7.8),
             'g': ('bc_leaf', 4.0)}


# mossy grey outcrops, by hand: 3 .. 8 the step of bc_rock, M m n moss from light to dark
ROCKS = {'wide': ['....MMm67.....',
                  '..Mmm667765...',
                  '.mm56666776n..',
                  '.n5554566754M.',
                  'n454434456543m',
                  '.3443n3445433n'],
         'low': ['..Mm67..',
                 '.mm66765',
                 'n5566554',
                 '45443543']}
ROCK_INK = {**{c: ('bc_rock', int(c) - 0.4) for c in '345678'}, 'M': ('bc_leaf', 7.0), 'm': ('bc_leaf', 5.6), 'n': ('bc_leaf', 3.6)}


# ---- the oak

def stroke(T, pts, seed=0):
    """A limb through (x, row, width) points: grey bark, lit on the sun's side, moss along its upper side. It is painted from
    quarter-pixel steps so its elbows stay sharp."""
    xs, ys, ws = (np.array([p[i] for p in pts], float) for i in range(3))
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(xs), np.diff(ys)))])
    s = np.arange(0, at[-1], 0.25)
    px, py, pw = (np.interp(s, at, v) for v in (xs, ys, ws))
    dx, dy = np.gradient(px), np.gradient(py)
    far = np.hypot(XX[..., None] - px, YY[..., None] - py) - pw / 2
    i = far.argmin(2)
    on = np.take_along_axis(far, i[..., None], 2)[..., 0] <= 0.12
    w = np.maximum(pw[i], 1)
    ln = np.maximum(1e-6, np.hypot(dx, dy))
    nx, ny = (-dy / ln)[i], (dx / ln)[i]
    side = ((XX - px[i]) * nx + (YY - py[i]) * ny) / (w / 2)      # -1..1 across the limb
    lit = side * (nx * SUN[0] + ny * SUN[1])
    ridges = vn(s[i] * 0.45, side * 1.6 * w / 4, 1.0, seed) - 0.5
    tone = 4.6 + 2.8 * lit + 2.2 * ridges * (w > 2.4)
    T.put(on, 'bc_camas_bark', whole(np.clip(tone, 1.2, 7.4)))
    up = side * ny < -0.35                                   # the upper side of a level stretch
    moss = on & up & (np.abs(ny) > 0.45) & (vn(s[i], 0 * XX, 4.0, seed + 3) > 0.42) & (w > 1.5)
    T.put(moss, 'bc_leaf', whole(np.clip(5.2 + 2.0 * lit, 3, 7)))


def crown(T, clumps, seed, only=None):
    """New leaf in loose ragged clumps (column, row, half width, half height, brighter by), back to front: each is lit on the sun's side, thin at
    its edges, with a deep green foot."""
    for i, (cx, cy, rx, ry, more) in enumerate(clumps):
        ux, uy = (XX - cx) / rx, (YY - cy) / ry
        g = _hash(XX, YY, seed + 13.0 * i)
        rim = 0.78 + 0.5 * (vn(XX, YY, 1.7, seed + i) - 0.5) + 0.22 * g
        on = np.hypot(ux, uy) < rim
        if only is not None:
            on &= only
        s = 5.9 + more + 2.5 * (ux * SUN[0] + uy * SUN[1]) + 1.5 * (vn(XX, YY, 1.5, seed + 40 + i) - 0.5)
        T.put(on, 'bc_leaf', whole(np.clip(s, 2, 9.4)))


# ---- near camas, by hand

# one flower: six unlike petals, each in a tone of its own by the way it turns to the sun, never square to the panel, so it is a star and
# no cross. 1 .. 9 the step of bc_camas, y the pale gold heart
FLOWER = {
    'big': ['...7.....', '...7..99.', '...7799..', '666779...', '..66y888.', '...355888', '...355...', '.33..5...', '.....5...'],
    'front': ['..7....', '..7799.', '66779..', '667y888', '..35588', '.3355..', '....5..'],
    'open': ['..7...', '..77.9', '667999', '.66y7.', '333577', '3.55..', '...5..'],
    'side': ['...7..', '.7.7.9', '.77799', '.4y99.', '445566', '4.5..6', '..5...'],
    'slant': ['7....', '777..', '.777.', '44y88', '.555.', '..555', '....5'],
    'small': ['.7.99', '.779.', '66y88', '.355.', '33.5.'],
}
BUDS = ['..6.', '..5.', '.65.', '.4.6', '..45', '.53.', '..g.']


def lay_flower(S, kind, x, y, flip, light):
    """One flower with its middle at (x, y), on the plant's own painting; where it covers another flower a deep line sets them apart."""
    rows = FLOWER[kind]
    w, h = len(rows[0]), len(rows)
    px = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch != '.':
                px[int(x) - w // 2 + i, int(y) - h // 2 + j] = ch
    blue = S.name == S.index('bc_camas')
    for (a, b) in px:
        for q in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
            if q not in px and 0 <= q[0] < N and 0 <= q[1] < N and blue[q[1], q[0]]:
                S.dot(*q, 'bc_camas', 1.6)
    for (a, b), ch in px.items():
        if ch == 'y':
            S.dot(a, b, 'bc_camas_gold', 8.8)
        elif ch == 's':
            S.dot(a, b, 'bc_leaf', 4.6)
        else:
            S.dot(a, b, 'bc_camas', int(ch) + light)


def plant(q, nod=0):
    """One tall camas on a painting of its own: a stem, loose flowers up the spike and shut buds at its tip. q: the column and row of
    its foot, the row of its tip, its bend, its flowers as (kind, across, down, mirrored) and how bright it stands. nod: pixels
    its upper half leans over in the breeze."""
    S = Tones()
    S.index('bc_leaf'), S.index('bc_camas')
    x, foot, tip, light = q['x'], q['foot'], q['tip'], q.get('light', 0.0)
    half = tip + 13

    def stem(y):
        t = (foot - y) / (foot - tip)
        return int(round(x + q.get('bend', 0.0) * t * t)) + (nod if y < half else 0)

    for y in range(tip + 3, min(N, foot + 1)):
        S.dot(stem(y), y, 'bc_leaf', 5.6 if y < half + 4 else 4.2 if y < half + 9 else 3.4)
    for kind, dx, dy, flip in q['flowers']:
        lay_flower(S, kind, stem(tip + dy) + dx, tip + dy, flip, light)
    for j, row in enumerate(BUDS):
        for i, ch in enumerate(row):
            if ch == 'g':
                S.dot(stem(tip) - 2 + i, tip + j, 'bc_leaf', 5.6)
            elif ch != '.':
                S.dot(stem(tip) - 2 + i, tip + j, 'bc_camas', int(ch) + light)
    return S


def blades(T, rows):
    """Narrow leaves near us: (foot column, foot row, tip column, tip row, step), each one curved stroke, paler toward its tip."""
    for x0, y0, x1, y1, step in rows:
        n = int(abs(y1 - y0)) * 2
        for i in range(n + 1):
            t = i / n
            T.dot(x0 + (x1 - x0) * t ** 1.8, y0 + (y1 - y0) * t, 'bc_leaf', step + 1.8 * t)


# ---- the hummingbird, by hand, facing right: C copper, c its shade, O lit copper, r throat, w white breast, k eye and tail tip,
# b bill, t tail
BIRD = {'feed': ['.....CO....',
                 '....CkObbb.',
                 '....Crr....',
                 '..cCOww....',
                 '..cCCOw....',
                 '..cCO......',
                 '.tc........',
                 'tt.........'],
        'dart': ['......CO...',
                 '....CCkObbb',
                 '..ccCOrr...',
                 '.cCCOww....',
                 'ttcCO......',
                 't..........']}
BIRD_INK = dict(C='#D8642C', c='#8E3432', O='#FFA04A', r='#E8203C', w='#FFF0DC', k='#2A1430', b='#2A1430', t='#5C2434')
# the blur of its wings, three soft poses of one pale fan from the shoulder: {pose: rows over the bird's own grid}, 1 faint .. 3 full
WINGS = {'up': (-5, -5, ['.22...', '1233..', '.2333.', '..2333', '...333', '....33']),
         'mid': (-7, -2, ['.222....', '122333..', '.1233333', '...12333']),
         'down': (-6, 0, ['....2333', '..23333.', '1233332.', '.2221...'])}
WING = '#F4ECF6'
FAN = {'1': 0.36, '2': 0.6, '3': 0.84}


def bird(im, pose, wing, x, y, right):
    """The bird with the tip of its bill at (x, y)."""
    def at(i, j):
        return (x + (i - tip[0]) * (1 if right else -1), y + j - tip[1])
    rows = BIRD[pose]
    tip = (max(i for i, ch in enumerate(rows[1]) if ch == 'b'), 1)
    back = (3, 3) if pose == 'feed' else (4, 2)           # its shoulder
    ox, oy, fan = WINGS[wing]
    for j, row in enumerate(fan):
        for i, ch in enumerate(row):
            if ch in FAN:
                px, py = at(back[0] + ox + i, back[1] + oy + j)
                if 0 <= px < N and 0 <= py < N:
                    im[py, px] += (rgb(WING) - im[py, px]) * FAN[ch]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            px, py = at(i, j)
            if ch in BIRD_INK and 0 <= px < N and 0 <= py < N:
                im[py, px] = rgb(BIRD_INK[ch])


# ---- the plan, for the art version and the face

# the flowers of a tall camas, from the tip down: (kind, across, down, mirrored)
TALL = [('small', 2, 7, False), ('side', -3, 10, True), ('front', 3, 13, False), ('big', -3, 17, True), ('open', 4, 20, False)]
MIDDLE = [('small', -2, 6, True), ('open', 3, 9, False), ('front', -3, 12, True), ('side', 3, 16, False)]
SHORT = [('slant', 2, 7, False), ('front', -2, 10, False), ('small', 4, 13, False), ('open', -1, 16, True)]


PLAN = {
    True: dict(
        sky=[(0, 0.8), (10, 2.4), (20, 4.6), (27, 7.0), (31, 9.2)], hor=31, shore=41,
        island=[(14, 31), (16, 29.7), (19, 28.7), (22, 27.6), (27, 27.6), (29, 28.6), (34, 28.8), (38, 29.8), (42, 31)],
        edge=[(0, 41), (16, 41.4), (32, 41), (48, 40), (63, 39)],
        drifts=[(8, 42.4, 17, 1.0, 6.6), (36, 42.4, 18, 1.0, 6.4), (20, 45.2, 26, 1.4, 5.8), (58, 42.6, 12, 1.2, 4.6), (58, 46.4, 16, 1.4, 4.2), (4, 48.4, 18, 1.8, 5.2),
                (38, 49, 22, 1.8, 4.8), (14, 53, 22, 1.6, 4.2), (54, 53, 18, 1.8, 3.8), (34, 57, 20, 1.2, 3.2)],
        rocks=[('wide', 17, 50), ('low', 56, 47)],
        limbs=[[(54, 50, 7.4), (51, 45.6, 5.6), (48, 41, 5.0), (49.4, 36.4, 4.8), (54, 32, 4.6), (55, 27.6, 4.0)],
               [(54.6, 30, 3.8), (50, 26.4, 3.4), (45, 26.6, 3.0), (41, 23.4, 2.6), (40.4, 19, 2.2), (35, 16.4, 1.9), (29, 17, 1.5), (25, 14, 1.2)],
               [(55, 28.6, 3.6), (57.6, 23, 3.0), (54.6, 17.6, 2.6), (57, 12, 2.0), (54, 6, 1.6)],
               [(56.4, 25.6, 2.8), (61, 23.6, 2.4), (66, 19, 2.0)],
               [(41, 22, 1.8), (44.6, 16, 1.5), (43, 10, 1.2)]],
        crown=[(62, 3, 10, 6, -0.6), (46, 2, 11, 5.4, -0.6), (30, 4, 9, 4.6, -0.4), (57, 10, 9, 4.6, 0), (41, 8.6, 9, 4.4, 0), (25, 11, 8, 4, 0.3), (62, 18, 6, 4, -0.2),
               (51, 15.4, 6, 3.2, 0.2), (33, 14.4, 6, 2.8, 0.4), (19, 16, 5, 2.8, 0.5), (48, 23.4, 3.6, 1.9, 0)],
        shade=(52, 46, 17, 8),
        smalls=[(8, 59), (36, 47), (47, 51), (62, 50), (24, 59), (51, 56), (17, 61)],
        golds=[(15, 50), (30, 48), (36, 52), (22, 54), (47, 53), (38, 60), (13, 57), (49, 61)],
        blades=[(3, 64, 0, 54, 3), (15, 64, 18, 52, 3.4), (17, 64, 25, 56, 2.8), (33, 64, 30, 53, 3), (35, 64, 36, 55, 2.6), (46, 64, 49, 55, 3), (58, 64, 55, 57, 2.8), (61, 64, 64, 54, 3)],
        plants=[dict(x=30, foot=66, tip=50, bend=1, flowers=SHORT, light=-0.3), dict(x=59, foot=66, tip=48, bend=-1, flowers=MIDDLE, light=-0.3),
                dict(x=12, foot=64, tip=25, bend=-3, flowers=TALL, light=0.0), dict(x=43, foot=64, tip=31, bend=-2, flowers=MIDDLE, light=0.0),
                dict(x=3, foot=66, tip=51, bend=0, flowers=SHORT, light=-0.3)],
        bird=((15, 36), (37, 37))),
    False: dict(
        sky=[(0, 0.8), (10, 2.0), (20, 3.6), (30, 5.6), (36, 7.4), (40, 9.0)], hor=40, shore=47,
        island=[(14, 40), (16, 38.7), (19, 37.7), (22, 36.6), (27, 36.6), (29, 37.6), (34, 37.8), (38, 38.8), (42, 40)],
        edge=[(0, 47), (16, 47.4), (32, 47), (48, 46), (63, 45)],
        drifts=[(8, 48.2, 17, 0.9, 6.6), (36, 48.2, 18, 0.9, 6.4), (20, 50.6, 26, 1.2, 5.8), (58, 48.4, 12, 1.1, 4.6), (58, 51.6, 16, 1.3, 4.2), (4, 53.4, 18, 1.6, 5.2),
                (38, 53.8, 22, 1.6, 4.8), (14, 57, 22, 1.4, 4.2), (54, 57, 18, 1.5, 3.8), (34, 60, 20, 1.0, 3.2)],
        rocks=[('wide', 17, 59), ('low', 58, 54)],
        limbs=[[(56, 56, 6.6), (53.4, 51.4, 5.2), (51, 47, 4.6), (52.6, 42.4, 4.4), (57, 38, 4.2), (58, 33, 3.8)],
               [(57.4, 36.4, 3.4), (53, 33.4, 2.8), (48.6, 34, 2.4), (45, 31.6, 1.9), (40, 32.4, 1.3)],
               [(57.6, 34, 3.4), (60, 28.6, 2.8), (57.2, 22, 2.3), (60, 15, 1.9), (58, 8, 1.4)]],
        crown=[(62.4, 1.6, 8.6, 5, -0.6), (64, 8.6, 9.4, 5.4, -0.2), (62.6, 16, 8, 4.4, 0.1), (64, 23, 5.4, 3.2, 0.1), (57, 30.6, 5, 2.6, -0.4), (51, 31.2, 4.6, 2.4, 0), (45.4, 29.9, 3.8, 2.0, 0.4), (40, 32, 4.6, 2.5, 0.2), (35.6, 33.6, 2.8, 1.5, 0.5)],
        shade=(54, 52, 15, 7),
        smalls=[(8, 63), (36, 52), (48, 56), (62, 55), (24, 64), (51, 61), (17, 66)],
        golds=[(15, 54), (30, 52), (36, 56), (34, 63), (47, 57), (38, 64), (13, 61), (49, 65)],
        blades=[(3, 66, 0, 57, 3), (15, 66, 18, 55, 3.4), (17, 66, 25, 59, 2.8), (33, 66, 30, 57, 3), (35, 66, 36, 59, 2.6), (46, 66, 49, 59, 3), (58, 66, 55, 60, 2.8), (61, 66, 64, 58, 3)],
        plants=[dict(x=30, foot=68, tip=54, bend=1, flowers=SHORT, light=-0.3), dict(x=61, foot=68, tip=52, bend=-1, flowers=MIDDLE, light=-0.3),
                dict(x=12, foot=66, tip=33, bend=-3, flowers=TALL, light=0.0), dict(x=43, foot=66, tip=38, bend=-2, flowers=MIDDLE, light=0.0)],
        bird=((15, 44), (37, 44))),
}


def over(T, S):
    """Lay one painting over another."""
    for i, name in enumerate(S.names):
        T.put(S.name == i, name, S.step)


def spikes(T, P):
    """The small camas of the middle distance and the buttercups, each at a place of its own."""
    lo, hi = P['edge'][0][1] + 3, 62
    for i, (x, y) in enumerate(P['smalls']):
        t = (y - lo) / (hi - lo)
        kind = (3, 4)[i % 2] if t < 0.25 else (1, 2)[i % 2] if t < 0.65 else (0, 2)[i % 2]
        T.sprite(SPIKES[kind], x - 1, y, SPIKE_INK, flip=i % 3 == 1, light=-0.9 * t)
    for i, (x, y) in enumerate(P['golds']):
        T.dot(x, y + 1, 'bc_leaf', 4)
        for dx, dy, step in ((0, 0, 7.0), (1, 0, 4.8), (1 if i % 2 else 0, -1, 8.4)):
            T.dot(x + dx, y + dy, 'bc_camas_gold', step)


_STILL = {}


def still(art):
    """What never changes its shape: (the ground, the oak, its meadow mask, every near camas upright and nodding)."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        island(T, P['island'], P['hor'] - 1)
        sea(T, P['hor'], P['shore'])
        meadow(T, P)
        for kind, x, foot in P['rocks']:
            T.sprite(ROCKS[kind], x, foot, ROCK_INK)
        tree = Tones()
        for j, pts in enumerate(P['limbs']):
            stroke(tree, pts, 7 * j)
        crown(tree, P['crown'], 90, None if art else (XX >= 55) | (YY >= 28))
        over(T, tree)
        spikes(T, P)
        blades(T, P['blades'])
        grown = YY >= np.round(curve(P['edge'], XX))
        bole = (tree.name >= 0) & (YY < P['edge'][0][1] + 4)
        _STILL[art] = T, grown & ~bole, [(plant(q), plant(q, 1)) for q in P['plants']]
    return _STILL[art]


# ---- what moves

GUST_AT, GUST_PACE, GUST_LAP = 11 - 15 * 3.4, 3.4, 108.8      # the breeze: its column at pose 0, columns a pose, its lap


def gust(p, x):
    """How strong the breeze is at column x at pose p, 0..1: one long soft hump that crosses the meadow once a loop."""
    d = (x - (GUST_AT + GUST_PACE * p) + GUST_LAP / 2) % GUST_LAP - GUST_LAP / 2
    return np.where(np.abs(d) < 22, 0.5 + 0.5 * np.cos(math.pi * d / 22), 0.0)


def dapple(P, p):
    """Shade under the oak with flecks of sun in it, as steps to add; the flecks brighten and dim once a loop, by half a step."""
    x, y, rx, ry = P['shade']
    under = np.clip(1.5 * (1 - np.hypot((XX - x) / rx, (YY - y) / ry)), 0, 1)
    fleck = ease((vn(XX * 0.5, YY, 1.6, 12) - 0.5) / 0.14)
    turn = 0.5 * np.sin(2 * math.pi * (p / BEATS + vn(XX * 0.5, YY, 3.0, 13)))
    return under * (-1.3 + fleck * (2.3 + turn))


# the bird's story: (from this pose on, its pose, at which flower, pixels back from it, rows up)
VISIT = [(0, 'feed', 0, 0, 0), (9, 'feed', 0, 2, 0), (10, 'feed', 0, 5, 1), (11, 'dart', 1, 5, 2), (12, 'feed', 1, 2, 0), (13, 'feed', 1, 0, 0),
         (20, 'feed', 1, 2, 0), (21, 'feed', 1, 5, 1), (22, 'dart', 0, 5, 2), (23, 'feed', 0, 2, 0), (24, 'feed', 0, 0, 0)]
FANNING = ('up', 'mid', 'down', 'mid')                # a slow turn of the blur, two poses each


def frame_at(p, art):
    P = PLAN[art]
    ground, grown, plants = still(art)
    T = Tones()
    T.names, T.name, T.step = list(ground.names), ground.name.copy(), ground.step.copy()
    blue = T.index('bc_camas')
    for q, (up, nods) in zip(P['plants'], plants):
        S = nods if gust(p, q['x']) > 0.62 else up
        mine = S.name >= 0
        bloom = S.name == S.index('bc_camas')
        rim = sum(np.roll(bloom, d, a).astype(int) for d, a in ((1, 0), (-1, 0), (1, 1), (-1, 1))) > 0
        dark = rim & ~mine & (T.name == blue) & (YY > 1)
        T.put(dark, 'bc_camas', np.minimum(T.step, 2.8))
        over(T, S)
    im = np.zeros((N, N, 3))
    lift = whole((dapple(P, p) + 1.2 * gust(p, XX + 0.5 * (YY - 50))) * grown, 2)
    T.lay(im, lift, only=('bc_camas', 'bc_leaf'))
    _, pose, at, back, rise = [v for v in VISIT if v[0] <= p][-1]
    x, y = P['bird'][at]
    bird(im, pose, FANNING[p // 2 % 4], x + (back if at == 0 else -back), y - rise, at == 1)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'meadow')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('bc_camas_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies,
                                 keep=set(BIRD_INK.values()))
    pk.finish(problems, code)
