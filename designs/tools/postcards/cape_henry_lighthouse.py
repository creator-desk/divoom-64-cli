"""cape-henry-lighthouse: Cape Henry, from the Virginia series.

The picture. A bright, clean morning at the mouth of the Chesapeake, seen from among the dunes. Two very different
lighthouses stand apart. On the left, nearer to us on its wooded dune, the old one: a broad tapering octagon of tawny
sandstone blocks with a small dark lantern under a copper cap. On the right, further off, lower down and taller, the
newer one: a slim octagon of iron plates, each face two long blocks, black and white by turns, with a black foot, a
gallery and a dark lantern. A band of live oak and pine runs between them, in front lie soft dunes of cream sand with
lilac shade, beach grass and sea oats, and two small hazy container ships stand on the horizon of a blue sea.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Gulls hang on the wind. A gust runs through the grass from left to
right (`gust`); the gulls rise on it, bank one after another and slide away to the right (`gull_at`). The newer light
glows softly once (`lamp`) and fades, and the gulls glide in again against the wind to where they hung. All the while
the ships move on by a pixel at a time: each reaches the other's place, changing its load out of sight (`ships`).
Frame 0: both towers, both ships and the gulls on the wind.

How it is drawn. Each tower is drawn row by row from its two outlines and three flat faces with hard edges, the joints a
row lower on the side faces, as seen from below; the sandstone has a tone to each block, with the courses out of step.
Fixed layers (Tones) hold the sky and sea, the towers, and the trees and dunes; the ships and gulls pass behind the
towers, and the grass is drawn last.

The face. The same scene, laid out again: the newer tower fills the right side column, the old one stands lower in the
left one, and a wooded dune rises below the date. Only the lamp, at x 55 and beyond, moves above row 28.

Ramps: the series' va_ ramps and this picture's own va_cape_ ones, listed below. The light is the series' SUN, low on
the right.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cape-henry-lighthouse'
FRAMES, SPEED = 48, 200
META = {"title": "Cape Henry", "category": "nature",
        "description": "The old stone lighthouse and the tall black and white one stand over the dunes at Cape Henry as "
                       "gulls hang on the wind and container ships cross the horizon. #virginia #lighthouse #pixelart"}
# the series' pair (virginia_bluebells.py): a deep leaf-green clock and a dark redbud date, dark on pale
TEXT = ('#083624', '#600840')
SKY_TEXT_MIN = 2.4                    # the lowest step of va_sky that keeps the text at 4.5:1

# The series' ramps used here, then this picture's own (va_cape_*): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sky: dusk blue (0-1), morning blue (2-4), lilac mist (5-6), rose (7), peach (8-10)
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    # water: deep channel (0-2), river blue (3-5), silver (6-8), foam (9-10)
    'va_mist': pk.make_ramp(['#1C3A66', '#386A98', '#6A9EC4', '#A2C8DE', '#D0E4EC', '#F8F7EE']),
    # white paint and feathers: blue-violet shade (0-3), pale lilac (4-6), cream sun (8-10)
    'va_white': pk.make_ramp(['#4C5284', '#7E88B8', '#B0BADC', '#DCE0EE', '#F8F0E6', '#FFFCF2']),
    # live oak and pine on the dunes: blue-green shade to a sunlit olive leaf
    'va_cape_oak': pk.make_ramp(['#10283E', '#17423F', '#2A6246', '#4E8646', '#8CAE50', '#D0D880']),
    # dune sand: lilac shade (0-3), rose (4-5), cream (6-8), sun (9-10)
    'va_cape_sand': pk.make_ramp(['#6E6AA4', '#938CC0', '#BCAED2', '#E2C6CC', '#F6DEBE', '#FFF1D4']),
    # the old tower's sandstone: plum shade, brown, tawny, honey
    'va_cape_stone': pk.make_ramp(['#40284C', '#6E4254', '#9A6254', '#C48A62', '#E6B47E', '#FFDCA6']),
    # the newer tower's black paint: violet-black to a warm lit edge
    'va_cape_black': pk.make_ramp(['#14122C', '#221E3E', '#342C50', '#50425F', '#8A6A70', '#D8A88C']),
    # the old lantern's copper: dark slate to sea green
    'va_cape_copper': pk.make_ramp(['#1C2C48', '#2C5060', '#4A8484', '#8CC0AC', '#D2ECCC']),
    # beach grass and sea oats: blue-green root, olive, straw, pale gold
    'va_cape_grass': pk.make_ramp(['#1E4448', '#356844', '#6C9040', '#AEB250', '#E4CC74', '#FFF0B4']),
    # the newer tower's lantern glass, from morning slate to lamplight
    'va_cape_glass': pk.make_ramp(['#3E4470', '#65527C', '#A86A6C', '#EC9E54', '#FFD276', '#FFF4CC']),
})


# ---- helpers the series shares (virginia_bluebells.py)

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
SUN = (0.80, -0.60)                   # toward the sun: low on the right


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


# ---- the layout of each version

# A tower: cx, its middle column; left and right, its half-widths by row; foot, its last row. new: the rows of its parts
# (dome, glass, gallery, the top block's end, the turn of the long blocks, the base). old: dome, glass, stone.
# ships: the columns of the two ships at frame 0 and the pixels they move in a loop; row, their waterline; they show
# between start and end, and at column swap something stands in front of them.
# oaks: (x, row, radius, brighter by), in front of the newer tower and in front of the old one. dunes, back to front:
# skyline (x, row), ridge (row, x): sunlit to the right of it, lilac to the left; tone, its light. grass: see grass().
# gulls: (column, row, the pose each leaves at, rows it sinks as it slides away).
PLAN = {
    True: dict(
        sky=[(0, 1.7), (10, 2.5), (20, 3.5), (29, 4.8), (37, 6.4)], horizon=38, shore=44,
        clouds=[(18, 12, 33, 4.6, 1), (11, 53, 72, 3.6, 4), (28, 50, 70, 2.2, 2)],
        new=dict(cx=46, ball=0, dome=1, glass=3, watch=6, gallery=8, black=10, first=13, turn=28, base=43, foot=50,
                 left=[(10, 3.2), (28, 4.0), (43, 4.9), (44, 5.6), (51, 6.2)],
                 right=[(10, 3.0), (28, 3.8), (43, 4.6), (44, 5.2), (51, 5.8)], deck=5.0, lamp=2.0),
        old=dict(cx=14, dome=8, glass=10, stone=13, foot=52, left=[(13, 4.3), (30, 5.6), (52, 7.6)],
                 right=[(13, 4.2), (30, 5.3), (52, 7.0)], lamp=2.0, windows=[(18, 14), (28, 13), (38, 14)]),
        ships=dict(x=(27, 52), step=25, swap=46, row=38, start=22, end=64),
        oaks=[[(27, 48, 3.4, 0), (32, 48.4, 3.0, .2), (37, 48.6, 3.2, 0), (42, 49.4, 3.2, .2), (52, 48.6, 3.6, 0),
               (57, 47.4, 3.8, .3), (63, 46.6, 4.4, 0), (47, 51, 3.4, 0)],
              [(0, 37, 3.4, -.5), (3.6, 39.6, 2.8, .2), (0, 41, 4.0, -.4), (1, 45, 5.2, 0), (21.6, 47, 4.4, .2), (8, 48.4, 4.6, .3), (14, 49.6, 4.4, .1), (3, 51, 4, 0), (19.4, 51, 3.8, .3), (25.4, 51, 3.6, 0)]],
        dunes=[dict(top=[(-1, 50.6), (9, 49.8), (20, 51.6), (32, 54.6), (42, 54.8), (53, 51.8), (64, 49.6)],
                    ridge=[(49, 9), (54, 16), (64, 12)], tone=7.6),
               dict(top=[(10, 66), (20, 61.6), (30, 57.8), (39, 56), (47, 56.4), (56, 58.8), (64, 60.4)],
                    ridge=[(55, 41), (59, 43), (64, 36)], tone=9.0)],
        grass=[(3, 64, 12, 8, 0), (13, 64, 7, 5, 0), (43, 58, 5, 4, 0), (59, 65, 13, 8, 2), (30, 65, 9, 6, 2)],
        gulls=[(24, 23, 13, 0), (26, 5, 11, 10), (52, 16, 9, 2)]),
    False: dict(
        sky=[(0, 2.5), (10, 3.1), (19, 4.0), (28, 5.0), (40, 6.6)], horizon=41, shore=46,
        clouds=[(6, -5, 12, 3.6, 3)],
        new=dict(cx=58, ball=1, dome=2, glass=4, watch=7, gallery=9, black=11, first=14, turn=29, base=44, foot=51,
                 left=[(11, 2.9), (29, 3.6), (44, 4.2), (45, 4.8), (51, 5.2)],
                 right=[(11, 2.8), (29, 3.4), (44, 4.0), (45, 4.6), (51, 5.0)], deck=4.4, lamp=2.0),
        old=dict(cx=8, dome=19, glass=21, stone=24, foot=53, left=[(24, 3.8), (36, 4.6), (53, 6.2)],
                 right=[(24, 3.6), (36, 4.3), (53, 5.8)], lamp=1.5, windows=[(28, 8), (37, 7), (45, 8)]),
        ships=dict(x=(17, 43), step=26, swap=35, row=41, start=13, end=58),
        oaks=[[(37.4, 38.6, 2.6, .2), (34.6, 40, 2.8, -.3), (31, 43.6, 4.0, .2), (36, 42.8, 4.4, 0), (40, 45, 3.6, .2), (26, 47.6, 3.2, 0), (46, 49, 3.2, .2), (51, 49, 3.4, 0),
               (56, 50.6, 3.4, .2), (62, 49.6, 4, 0), (34, 47.6, 4.6, 0), (41, 49, 4, .1), (29, 49.6, 3, .2)],
              [(0, 48, 4.0, 0), (14.6, 49, 3.8, .2), (5, 50.6, 3.8, .3), (10, 51.4, 3.8, 0), (19, 51.4, 3.2, .1), (1, 53, 3.4, 0)]],
        dunes=[dict(top=[(-1, 51.8), (9, 51), (20, 52.4), (31, 55), (42, 55.4), (53, 53), (64, 51)],
                    ridge=[(50, 9), (55, 16), (64, 11)], tone=7.4),
               dict(top=[(12, 66), (22, 62), (32, 58.4), (40, 57), (48, 57.4), (57, 59.6), (64, 61)],
                    ridge=[(56, 42), (60, 44), (64, 37)], tone=8.8)],
        grass=[(3, 64, 11, 8, 0), (13, 64, 6, 5, 0), (44, 57, 5, 4, 0), (60, 65, 10, 8, 0), (29, 65, 9, 6, 2)],
        gulls=[(19, 32, 12, -1), (40, 31, 10, 1)]),
}


# ---- the story's timing, in poses

BLOW = 9                              # the pose at which the gust reaches the left edge
GLOW = 22                             # the pose at which the lamp is brightest


def gust(x, p):
    """How hard the wind leans on column x at pose p, 0..1: one gust a loop, off the land from the left, quick to come and
    slow to go."""
    u = (p - BLOW - x / 13.0) / 12.0
    return float(ease(u / 0.35) * (1 - ease((u - 0.4) / 0.6))) if 0 < u < 1 else 0.0


def lamp(p):
    """The lamp's light at pose p, 0..1: one slow swell a loop."""
    d = abs((p - GLOW + BEATS / 2) % BEATS - BEATS / 2) / 7.5
    return float(0.5 + 0.5 * math.cos(math.pi * d)) if d < 1 else 0.0


# ---- sky and sea

def sky_stops(art):
    return [(y, ramp('va_sky', s)) for y, s in PLAN[art]['sky']]


def sky(T, art):
    P = PLAN[art]
    s = np.interp(YY, [a for a, _ in P['sky']], [b for _, b in P['sky']])
    T.put(YY >= 0, 'va_sky', whole(s, 3))
    for cy, x0, x1, thick, seed in P['clouds']:              # small fair-weather clouds, cream on the sun's side
        x = np.arange(N)
        env = np.sqrt(np.clip(1 - ((x - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2, 0, 1))
        up = np.round(thick * env * (0.35 + 1.1 * vn(x, 0 * x, 2.8, seed)))
        for i in x:
            if env[i] > 0.3:
                for y in range(int(cy - up[i]), cy + 1):
                    T.dot(i, y, 'va_white', 8.4 if y == cy - up[i] else 5.6 if y == cy else 7.0)


def sea(T, art):
    """The sea: deep blue on the horizon, paler toward the beach, with a few long strokes and one line of surf."""
    P = PLAN[art]
    h, b = P['horizon'], P['shore']
    on = (YY >= h) & (YY < b)
    s = 2.6 + 2.6 * (YY - h) / (b - h) + 1.6 * (vn(XX * 0.22 + 5 * _hash(0 * XX, YY, 3), YY, 1.0, 11) - 0.5)
    s = s + 0.9 * ease((XX - 30) / 40)
    T.put(on, 'va_mist', whole(np.where(YY == h, 2.4, s), 2))
    T.put((YY >= b) & (YY < b + 12), 'va_cape_sand', 7.4)
    T.put((YY == b) & (vn(XX, 0 * XX, 4, 8) > 0.3), 'va_mist', 9.4)


# ---- the towers

def faces(x, x0, x1, cuts):
    """Which of a tower's three faces column x is on: 0 left, 1 middle, 2 right. cuts: where they meet, as shares."""
    f = (x - x0 + 0.5) / (x1 - x0 + 1)
    return 0 if f < cuts[0] else 1 if f < cuts[1] else 2


def along(pts, y):
    return float(np.interp(y, [q[0] for q in pts], [q[1] for q in pts]))


def span(T, y):
    return int(round(T['cx'] - along(T['left'], y) + 0.01)), int(round(T['cx'] + along(T['right'], y) - 0.01))


def new_tower(F, art):
    """The newer lighthouse: a tall slim octagon of iron plates. Three faces show, the middle one widest; each carries two
    long blocks, black and white by turns, over a black base, under a black head with one gallery, a lantern and a cap.
    The sun is on the right: every tone goes from shade through half light to sun across the faces."""
    T = PLAN[art]['new']
    for y in range(T['black'], T['foot'] + 1):
        x0, x1 = span(T, y)
        for x in range(x0, x1 + 1):
            f = faces(x, x0, x1, (0.28, 0.70))
            b = y - (f != 1)                                  # seen from below, joints bend down on the side faces
            white = T['first'] <= b < T['base'] and (f == 1) == (b < T['turn'])
            if white:
                F.dot(x, y, 'va_white', (3.4, 6.2, 9.4)[f])
            else:
                F.dot(x, y, 'va_cape_black', (0.6, 2.2, 5.0)[f])

    def row(y, half, steps):
        x0, x1 = int(round(T['cx'] - half + 0.01)), int(round(T['cx'] + half - 0.01))
        for x in range(x0, x1 + 1):
            F.dot(x, y, 'va_cape_black', steps[faces(x, x0, x1, (0.3, 0.7))])
    w = along(T['left'], T['black'])
    row(T['gallery'], T['deck'], (2.0, 3.6, 7.4))
    row(T['gallery'] + 1, (T['deck'] + w) / 2, (0.2, 1.0, 3.0))
    for y in range(T['watch'], T['gallery']):
        row(y, T['lamp'] + 1, (0.6, 2.2, 5.4))
    for y in range(T['glass'], T['watch']):
        row(y, T['lamp'], (1.0, 2.4, 5.6))
    row(T['dome'] + 1, T['lamp'] + 1, (0.8, 2.6, 6.4))
    row(T['dome'], T['lamp'] - 0.6, (0.8, 2.6, 6.0))
    row(T['ball'], 0.4, (1.0, 1.0, 3.0))


def glass(art):
    """The panes of the newer lantern: (column, row, how near the lamp's heart)."""
    T = PLAN[art]['new']
    r = int(T['lamp']) - 1
    return [(T['cx'] + i, y, 1 - 0.25 * abs(i)) for y in range(T['glass'], T['watch']) for i in range(-r, r + 1)]


def old_tower(F, art):
    """The old lighthouse: a broad tapering octagon of tawny sandstone blocks, a tone to each block and the courses out of
    step, under a small dark lantern with a copper cap. Nothing sticks out from its sides."""
    T = PLAN[art]['old']
    for y in range(T['stone'], T['foot'] + 1):
        x0, x1 = span(T, y)
        for x in range(x0, x1 + 1):
            f = faces(x, x0, x1, (0.26, 0.68))
            c = (y - T['stone'] + (f != 1)) // 2
            b = math.floor((x - T['cx'] + 40 + (c % 2) * 1.7 + 0.9 * c) / 3.4)
            h = float(_hash(b, c, 5 + f))
            F.dot(x, y, 'va_cape_stone', whole((2.2, 4.9, 7.4)[f] + (2.2, 3.4, 2.8)[f] * (h - 0.5) + 0.7 * (x == x1), 2))
    for y, x in T['windows']:
        F.dot(x, y, 'va_cape_stone', 0.6)
        F.dot(x, y + 1, 'va_cape_stone', 1.2)
    x0, x1 = span(T, T['stone'])
    for x in range(x0, x1 + 1):                               # the worn stone lip
        F.dot(x, T['stone'], 'va_cape_stone', (3.4, 6.4, 9.0)[faces(x, x0, x1, (0.26, 0.68))])
    half = T['lamp']
    a, b = int(round(T['cx'] - half + 0.01)), int(round(T['cx'] + half - 0.01))
    for y in range(T['glass'], T['stone']):
        for x in range(a, b + 1):
            F.dot(x, y, 'va_cape_copper', (0.4, 1.4, 4.6)[faces(x, a, b, (0.3, 0.75))])
    for x in range(a, b + 1):
        F.dot(x, T['dome'] + 1, 'va_cape_copper', (3.0, 5.4, 8.2)[faces(x, a, b, (0.3, 0.75))])
    for x in range(a + 1, b):
        F.dot(x, T['dome'], 'va_cape_copper', 4.8 if x < b - 1 else 7.0)


# ---- the ground

def oaks(F, blobs, seed):
    """Live oaks and pines as one dark band of ragged overlapping crowns, each lit from the right."""
    for i, (cx, cy, r, more) in enumerate(blobs):
        ux, uy = XX - cx, YY - cy
        g = _hash(XX, YY, seed + 13.0 * (i % 7))
        on = np.hypot(ux, uy * 1.15) < r * (0.78 + 0.42 * g)
        s = 2.9 + more + 2.6 * (ux * SUN[0] + uy * SUN[1]) / r + 1.1 * (g - 0.5)
        F.put(on, 'va_cape_oak', whole(np.clip(s, 0.6, 7.0)))


def close_pinholes(F):
    """Fill a single gap in the leaves with the shade beside it."""
    for _ in range(2):
        on = np.pad(F.step >= 0, 1, mode='edge')
        for y, x in zip(*np.nonzero(F.step < 0)):
            if on[y, x + 1] * 1 + on[y + 2, x + 1] + on[y + 1, x] + on[y + 1, x + 2] >= 3:
                F.dot(x, y, 'va_cape_oak', 2.0)


def dune(F, D, seed):
    """One dune as a solid hill: a soft crest, cream to the right of its ridge line, lilac to the left, through rose."""
    top = curve(D['top'], XX[:1]) + 0.5 * (vn(XX[:1], 0, 6.0, 33 + seed) - 0.5)
    rx = np.interp(YY, [q[0] for q in D['ridge']], [q[1] for q in D['ridge']]) + 3.0 * (vn(0 * YY, YY, 5.0, 71 + seed) - 0.5)
    lit = ease((XX - rx) / 13.0 + 0.5)
    down = YY - top
    s = lit * (D['tone'] - 0.10 * down) + (1 - lit) * (2.6 + 0.08 * down)
    s = s + np.clip(1.6 - down, 0, 1) * (0.9 + 2.0 * (1 - lit))
    rip = np.sin(2 * math.pi * (YY - 0.2 * XX + 2.4 * vn(XX, YY, 12.0, 61 + seed)) / 4.6)
    s = s + 0.5 * rip * ease((down - 2) / 3) * ease((vn(XX, YY, 9.0, 66) - 0.35) / 0.3)
    F.put((YY >= np.round(top)) & (XX >= D['top'][0][0]), 'va_cape_sand', whole(np.clip(s, 1, 9.8), 2))


def grass(G, art, p):
    """Beach grass and sea oats in clumps: (root column, row, height, spread, oat heads). Blades fan out and lean with the
    wind; a gust lays them further over, the tips most."""
    for cx, cy, high, wide, heads in PLAN[art]['grass']:
        n = wide + 3
        for j in range(n):
            a = -1 + 2 * (j + 0.5) / n
            h = high * (0.62 + 0.38 * float(_hash(j, cx, 5))) * (1 - 0.30 * abs(a))
            lean = a * wide * 0.55 + 0.16 * h
            push = 0.50 * h * gust(cx, p)
            m = int(h * 3)
            for i in range(m + 1):
                t = i / m
                G.dot(cx + 0.35 * wide * a + lean * t ** 1.6 + push * t ** 1.8,
                      cy - h * t * (1 - 0.12 * t * gust(cx, p)), 'va_cape_grass', 1.4 + 4.6 * t + 1.6 * (j % 3 == 0))
        for j in range(heads):                                # sea oats: a tall stem, its top bowed by a full seed head
            h = high * (1.55 - 0.5 * j)
            lean, push = 3.0 + 2.2 * j, 0.36 * h * gust(cx, p)
            m = int(h * 3)
            x = y = 0.0
            for i in range(m + 1):
                t = i / m
                x, y = cx - 2 + 2.6 * j + lean * t ** 2.2 + push * t ** 2, cy - h * t + 0.22 * push * t * t
                G.dot(x, y, 'va_cape_grass', 2.4 + 4.0 * t)
            for i, wide in enumerate('abbccbba'):
                q = math.radians(48 - 13 * i - 12 * gust(cx, p))
                x, y = x + 0.75 * math.cos(q), y - 0.75 * math.sin(q)
                for k in range('abc'.index(wide) + 1):
                    G.dot(x, y + k, 'va_cape_grass', 9.2 - 1.5 * k - 0.8 * (i % 3 == 2))


# ---- what moves

# the ships, bow to the right: hull (h), boxes (a-d), bridge (w). Two unlike loads.
SHIP = [['.w.......', '.wabbcda.', '.wcaddbbc', 'hhhhhhhhh'],
        ['..w......', 'ddwcaab..', 'abwddbcc.', 'hhhhhhhhh']]
LOAD = {'h': '#42558E', 'w': '#EDEAF2', 'a': '#CC8C9C', 'b': '#7C9CC4', 'c': '#DCBC98', 'd': '#8C86BC'}


def ships(im, art, p):
    """Two ships on the horizon, moving a pixel at a time. In one loop each comes to the other's place: the first passes
    behind something tall (`swap`) and comes out as the second, which by then is out of sight."""
    S = PLAN[art]['ships']
    go = int(round(S['step'] * p / BEATS))
    for i, at in enumerate((S['x'][0] - S['step'], S['x'][0], S['x'][1])):
        x0 = at + go
        load = 0 if x0 + 4 < S['swap'] else 1
        for j, row in enumerate(SHIP[load]):
            for k, ch in enumerate(row):
                if ch != '.' and S['start'] <= x0 + k < min(N, S['end']):
                    y = S['row'] - len(SHIP[load]) + 1 + j
                    im[y, x0 + k] = 0.85 * arr(LOAD[ch]) + 0.15 * im[y - 1 if ch == 'h' else y, x0 + k]


# the gulls, bill to the left: hanging, lifted by the gust, banking
GULL = {'hang': ['..www.www..',
                 'gw...W...wg',
                 '...kWWs....'],
        'lift': ['g..........',
                 '.ww......wg',
                 '...ww..ww..',
                 '....WWW....',
                 '...kWWs....'],
        'bank': ['........wwg',
                 '.....www...',
                 '...kWWWs...',
                 '..wWs......',
                 'gww........']}
GULLS = {'w': '#FFFDF4', 'W': '#F4F2F6', 's': '#A8B0D4', 'g': '#55608C', 'k': '#E8B060'}
AWAY = (1, 3, 8, 13, 18, 23, 28, 33, 38, 43)   # columns a gull has slid downwind, pose by pose


def gull_at(i, g, p):
    """Gull i's pose at p: (sprite, bill to the right, columns and rows from its place), or None when it is gone. It hangs
    on the wind, rises with the gust, banks and slides away; toward the end it glides in again against the wind."""
    x, y, leave, fall = g
    back = BEATS - 3 + i - p                                  # poses until it hangs in its place again
    if p >= leave:
        if p - leave < len(AWAY):
            d = AWAY[p - leave]
            return ('bank' if d < 8 else 'lift' if d < 18 else 'hang'), d > 2, d, round((fall + 3) * min(1, d / 13) - 3)
        return ('hang' if back % 5 else 'lift', False, AWAY[back], round(fall * min(1, AWAY[back] / 13))) if 0 <= back < len(AWAY) else \
            ('hang', False, 0, 0) if back < 0 else None
    up = int(round(3 * gust(x - 14, p)))
    return 'lift' if up else 'hang', False, 0, -up


def gulls(im, art, p, tower):
    for i, g in enumerate(PLAN[art]['gulls']):
        at = gull_at(i, g, p)
        if at is None:
            continue
        rows, x, y = GULL[at[0]], g[0] + at[2], g[1] + at[3]
        seen = []
        for j, r in enumerate(rows):
            for k, ch in enumerate(r[::-1] if at[1] else r):
                if ch in GULLS and 0 <= x + k < (N if art else 58) and (art or y + j >= 28):
                    seen.append((x + k, y + j, GULLS[ch]))
        if sum(tower.step[b, a] < 0 for a, b, _ in seen) > 3:  # no lone wingtip beside a tower
            for a, b, c in seen:
                im[b, a] = arr(c)


def halo(im, art, light):
    """The lamp's soft light on the sky; on the face it stays inside the side column."""
    T = PLAN[art]['new']
    d = np.hypot(XX - T['cx'], YY - (T['glass'] + T['watch'] - 1) / 2) / (9.0 if art else 5.0)
    a = 0.62 * light * np.clip(1 - d, 0, 1) ** 1.5
    if not art:
        a = np.where(XX < 55, 0, a)
    a = (np.round(a * 12) / 12)[..., None]
    im += (arr('#FFE0BC') - im) * a


_STILL = {}


def still(art):
    """What never changes, in layers: the sky and the sea; the towers; the trees and the dunes."""
    if art not in _STILL:
        P = PLAN[art]
        back, towers, front = Tones(), Tones(), Tones()
        sky(back, art)
        sea(back, art)
        im = np.zeros((N, N, 3))
        back.lay(im)
        new_tower(towers, art)
        oaks(towers, P['oaks'][0], 3)
        old_tower(towers, art)
        oaks(front, P['oaks'][1], 5)
        close_pinholes(front)
        for i, D in enumerate(P['dunes']):
            dune(front, D, i)
        _STILL[art] = im, towers, front
    return _STILL[art]


def frame_at(p, art):
    back, towers, front = still(art)
    im = back.copy()
    light = lamp(p)
    halo(im, art, light)
    ships(im, art, p)
    gulls(im, art, p, towers)
    towers.lay(im)
    for x, y, near in glass(art):
        im[y, x] = arr(ramp('va_cape_glass', whole(2.0 + 7.4 * light * near, 2)))
    front.lay(im)
    G = Tones()
    grass(G, art, p)
    G.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'wind')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp('va_sky', SKY_TEXT_MIN + i / 10))) for t in TEXT for i in range(77)) >= 4.5
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'morning': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
