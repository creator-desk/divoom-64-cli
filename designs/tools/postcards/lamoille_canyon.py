"""Lamoille Canyon: noon in a glacier-carved valley of Nevada's Ruby Mountains, in fresh snow.

The left wall stands in blue shade, the right one in the sun, and a head wall closes the valley. A mountain goat watches from a near ledge.
A skier comes over a roll on the sunny side, links soft turns, stops in a puff of snow and looks up. The goat shakes the snow from its coat,
chews and takes a step. The skier glides behind the bare aspens, climbs back up along the pines and goes behind the top ones. Meanwhile the wind
fills the track and dusts the goat's back again, so the loop closes with nothing swapped: down over the roll once more.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lamoille-canyon'
FRAMES, SPEED = 48, 200
META = {"title": "Lamoille Canyon", "category": "nature",
        "description": "A mountain goat on its ledge watches a skier link turns down the far side of Lamoille Canyon in Nevada's Ruby Mountains. The skier climbs back up, and the wind fills the track with fresh snow. "
                       "#nevada #rubymountains #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFE09A')

# the ramps this picture uses
pk.register_ramps({
    'nv_noon': pk.make_ramp(['#0E2458', '#173C82', '#2256A4', '#3D7CC0', '#7DB0D6', '#CFE2E4']),
    'nv_snow': pk.make_ramp(['#3C5490', '#6484B8', '#94AED2', '#C2D0E0', '#EAE6E0', '#FFFAEC']),
    'nv_snowshade': pk.make_ramp(['#26336C', '#3C5292', '#5C78B2', '#869CCA', '#B2BEDA', '#DCDDE6']),
    'nv_bark': pk.make_ramp(['#1E182C', '#3C2C3A', '#64483E', '#92704E', '#C2A07A', '#EAD6B4']),
    'nv_aspen': pk.make_ramp(['#34385E', '#686C8C', '#A2A4AE', '#CECABE', '#EEE6D0', '#FFFAEA']),
    'nv_pine': pk.make_ramp(['#0C1E34', '#163644', '#28524C', '#4C7452', '#84A068', '#C8D09C']),
    'nv_goat': pk.make_ramp(['#48527E', '#808AA8', '#B4B8C2', '#DCD6CA', '#F6ECD6', '#FFFCF0']),
    'nv_raven': pk.make_ramp(['#0A0C22', '#161C3C', '#2A3660', '#4A5C8C', '#8494B4', '#CAD0D4']),
    'nv_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nv_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nv_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nv_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nv_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'nv_gneiss': pk.make_ramp(['#1C2450', '#343E74', '#5C6090', '#928CA0', '#C8BAB2', '#F2E6D0']),
    'nv_twig': pk.make_ramp(['#2A2448', '#463A5C', '#6A5870', '#94808A', '#C0ACA8', '#E8DACC']),
})
FINE = ('nv_noon', 'nv_snow', 'nv_snowshade')


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))


# ---- the plan of each version: outlines as (column, row) points

PLAN = {
    True: dict(sky=[(0, 1.2), (10, 2.4), (20, 4.4), (28, 6.6), (34, 8.0)],
               vp=(39, 40), ledges=[(24, 25, 34), (38, 24, 47), (18, 26, 22), (37, 31, 41)],
               head=[(14, 24), (19, 23), (22, 20), (23.4, 21.4), (26, 17), (27.4, 16), (29, 18.6), (31, 21.4), (33, 20), (34.6, 22.4), (37, 20), (39, 16.8), (40.6, 13.6), (42, 15), (44, 18.4), (46, 18), (48, 20.4), (56, 22)],
               headspurs=[[(22, 20), (20, 28), (20, 40)], [(27.2, 16), (28.6, 22), (26.6, 28), (29, 38)], [(33, 20), (33.6, 26), (32, 32), (32, 40)], [(40.6, 13.6), (39, 20), (40.6, 25), (37, 32), (37.6, 40)], [(42.6, 24), (45, 30), (45, 40)], [(51, 18), (49, 27), (50, 40)]],
               headfoot=[(20, 36), (30, 37.4), (36, 36.2), (42, 37.6), (50, 36)],
               left=[(-1, -7), (2, 0), (4, 2.4), (5.4, 7.4), (7.4, 9.6), (8.6, 15), (10.6, 18), (12, 22.4), (14.4, 25), (17, 28.4), (20.6, 31.4), (25, 34.4), (30, 37), (35, 39), (40, 40.2)],
               leftribs=[[(-3, 6), (0, 26), (10, 46)], [(4, 2), (6, 16), (12, 30), (23, 45)], [(9, 11), (13, 23), (19, 33), (29, 43)], [(17, 22), (21, 30), (28, 38), (33, 42)]],
               leftfoot=[(-1, 56), (10, 49), (20, 44), (30, 40.6), (40, 40)],
               right=[(38, 40.2), (43, 38), (46.6, 34), (49, 29), (51, 24), (52.6, 20.6), (54, 14.6), (56.4, 12), (57.6, 6), (59.6, 3.4), (60.6, -2), (66, -6)],
               rightribs=[[(50, 25), (48.6, 31), (43, 38)], [(54, 15), (53, 23), (47, 34)], [(59, 4), (58, 15), (52, 30)], [(66, -4), (64, 14), (60, 27)]],
               rightfoot=[(38, 40.6), (43, 37), (47, 32), (51, 27), (55, 24.4), (66, 23)],
               floor=[(20, 44), (30, 40.8), (38, 40), (44, 40.6), (64, 44)],
               slope=[(37, 45), (40, 41), (44, 36), (47, 31.6), (50, 28), (53, 25.8), (57, 25.2), (61, 25.6), (66, 24)],
               shadow=[(20, 44), (28, 41), (35, 40), (40, 40.4), (39, 42.4), (42, 44), (38, 46), (40, 48.4), (36, 50), (37, 53), (33, 55), (34, 59), (30, 61), (28, 66), (20, 66)],
               run=((57, 26), (40, 47)), out=[(45, 48.6), None, None, (57, 47)], up=[(57, 43.4), (56, 39.4), (55, 35.4), (55.4, 31.6), (57, 28.6)],
               pines=[(61.6, 31, 13), (59.4, 31, 7), (61, 42, 9), (62, 51, 11)],
               grove=(1, 0),
               ledge=[(-1, 57), (4, 56), (9, 56.6), (15, 56), (21, 57), (26, 56.6), (30, 58), (32, 59.6)],
               goat=(2, 57)),
    False: dict(sky=[(0, 2.3), (12, 3.4), (25, 4.4), (28, 5.4), (33, 7.4), (38, 8.6)],
                vp=(39, 46), ledges=[(24, 34, 33), (37, 34, 45)],
                head=[(12, 35), (18, 35), (21, 32), (23.4, 33), (26, 29.8), (27.4, 29), (29, 31), (31, 33), (33, 32), (34.6, 33.6), (37, 32), (39, 29), (40.6, 26.6), (42, 28), (44, 30.6), (46, 30.4), (48, 32), (56, 31)],
                headspurs=[[(21, 32), (19, 38), (20, 46)], [(27.2, 29), (28.4, 34), (26.6, 39), (29, 46)], [(33, 32), (33.6, 37), (32, 41), (32, 46)], [(40.6, 26.6), (39, 31), (40.6, 35), (37, 40), (37.6, 46)], [(42.6, 34), (45, 39), (45, 46)], [(50, 30), (48.4, 37), (49, 46)]],
                headfoot=[(18, 42), (30, 43.4), (36, 42.2), (42, 43.6), (50, 42)],
                left=[(-1, 1), (1, 6), (2.4, 11), (4.4, 13), (5.4, 18.4), (7.4, 21), (8.6, 25.6), (11, 28.4), (14, 32), (18, 35.4), (23, 39), (28, 42), (33, 44.6), (40, 46.2)],
                leftribs=[[(-3, 12), (0, 32), (10, 52)], [(4, 13), (6, 25), (12, 37), (23, 50)], [(9, 25), (13, 33), (20, 41), (30, 48)], [(19, 37), (23, 41), (30, 45), (34, 47)]],
                leftfoot=[(-1, 58), (10, 53), (20, 49), (30, 46.4), (40, 46)],
                right=[(38, 46.2), (42, 44.4), (45, 41), (47, 37), (49.4, 34), (51, 29.6), (53.6, 27), (55, 21), (57, 18.6), (58.4, 12), (60.4, 9.4), (62, 3), (66, -2)],
                rightribs=[[(49, 34), (47.6, 38), (43, 44)], [(54, 26), (53, 32), (47, 40)], [(58.6, 12), (58, 22), (52, 36)], [(66, 0), (64.6, 20), (60, 33)]],
                rightfoot=[(38, 46.6), (43, 43.4), (47, 39.6), (51, 36), (56, 34.4), (66, 33)],
                floor=[(18, 50), (30, 46.8), (38, 46), (44, 46.6), (64, 50)],
                slope=[(38, 49), (41, 45.6), (44, 42.4), (47, 39.4), (50, 37), (53, 35.6), (57, 35.2), (61, 35.6), (66, 34)],
                shadow=[(18, 50), (28, 47), (35, 46), (40, 46.4), (39, 48), (42, 49.4), (38, 51), (40, 53), (36, 54.4), (37, 57), (33, 59), (33, 62), (30, 66), (18, 66)],
                run=((57, 36), (40, 50.6)), out=[(45, 52), None, None, None], up=[(57, 48), (56, 45.6), (55, 43), (55, 40.6), (57, 38)],
                pines=[(61.6, 40, 12), (59.4, 40, 7), (61, 49, 8), (62, 56, 10)],
                grove=(1, 2),
                ledge=[(-1, 60), (4, 59), (9, 59.6), (15, 59), (21, 60), (26, 59.6), (30, 61), (32, 62.6)],
                goat=(2, 60)),
}


def ribbed(T, on, ribs, top, foot, vp, tones, seed, beds=(), sun=1, level=(), chute=1.5):
    """A canyon wall: a few broad rock ribs that run down from the skyline, each with a side towards the light and a side away from it (sun=1: the light side is the left one), snow in the
    gullies that widens downwards, and snow on beds that all run towards the vanishing point, so that the wall goes away from us.
    level: snowy beds of a wall that faces us (first column, its row, last column); each steps down as it goes and runs on across lit and shaded faces.
    beds: heights above the floor (as a slope seen from the vanishing point) with their thickness; tones: (rock lit, rock dark, snow ramp, snow lit, snow dark)."""
    y = YY + 0.5
    left, right = np.full((N, N), -99.0), np.full((N, N), 99.0)
    for k, q in enumerate(ribs):
        rows = [r for _, r in q]
        x = np.interp(y, rows, [c for c, _ in q]) + 0.9 * (_hash(np.floor(YY / 3.0), k + 0 * YY, seed) - 0.5)
        here = y >= rows[0] - 1.0
        d = XX + 0.5 - x
        left = np.where(here & (d >= 0), np.maximum(left, -d), left)
        right = np.where(here & (d < 0), np.minimum(right, -d), right)
    left = -left
    wide = np.minimum(left + right, 60)
    turn = 0.5 * wide
    lit = (left > turn) == (sun > 0)
    fall = np.clip((y - top) / np.maximum(foot - top, 1), 0, 1)
    wob = 1.6 * (vn(XX / 4.0, YY / 4.0, 1.0, seed + 3) - 0.5)
    out = np.abs(XX + 0.5 - vp[0]) + 3.0
    n = vn(XX / 2.6, YY / 2.6, 1.0, seed + 1) - 0.5
    tone = np.where(lit, tones[0], tones[1]) + 1.3 * n
    ledge = np.zeros((N, N), bool)
    for i, (h, thick) in enumerate(beds):
        d = y - (vp[1] - h * out) + wob
        ledge |= (d >= 0) & (d < thick) & (vn(XX / 4.0, YY / 4.0, 1.0, seed + 11 + i) > 0.28)
        tone = np.where(d > thick, tone + (0.5 if i % 2 else -0.5), tone)
    shelf = np.zeros((N, N), bool)
    for x0, row, x1 in level:
        shelf |= (XX >= x0) & (XX <= x1) & (YY == row + np.floor((XX - x0) / 2.7))
    T.put(on, 'nv_gneiss', whole(tone, 2))
    gully = np.abs(left - turn) < 0.1 * (chute > 1) + chute * fall ** 1.8 + 0.4 * n
    if level:                                                             # upright snow only at the foot, clear of the ledges, or the two cross
        gully &= fall > 0.8
    fan = y > foot - 0.16 * (foot - top) + 1.6 * n
    snow = on & (tidy(ledge) | shelf | gully | fan)
    T.put(snow, tones[2], whole(np.where(lit | fan, tones[3], tones[4]) + 0.5 * n, 4))
    cap = on & (y - top < 1.0) & (vn(XX / 2.4, 0 * XX, 1.0, seed + 6) > 0.36)
    T.put(cap, tones[2], tones[3] + 1.0)


def pine(T, x, foot, tall, seed):
    """A mountain pine: narrow, uneven boughs left and right by turns, snow lying on some of them."""
    for r in range(tall):
        y = foot - tall + 1 + r
        w = 0.4 + 0.30 * r * (0.75 + 0.5 * _hash(r // 2, seed, 1))
        a, b = w * (1.0 if r // 2 % 2 else 0.65), w * (0.6 if r // 2 % 2 else 1.0)
        for c in range(int(np.ceil(x - a)), int(np.floor(x + b)) + 1):
            T.dot(c, y, 'nv_pine', 3.0 if c < x else 1.6)
        if r % 2 and r > 1 and r < tall - 1:
            s = -1 if r // 2 % 2 else 1
            for c in range(1, int(w) + 1):
                if w >= 2 and s < 0:
                    T.dot(x + s * c, y, 'nv_snow', 6.0)


# the grove: (foot column, foot row, height, lean in columns, two columns wide), the thin far ones first
ASPENS = [(48, 58, 13, 1.4, 0), (55, 57, 13, 0.4, 0), (60, 58, 10, 0.6, 0), (45, 60, 13, -1.6, 0), (50, 61, 19, 1.6, 1), (53, 60, 16, 1.0, 0), (57, 61, 17, 1.4, 1)]
# its crown: ragged clumps of fine twigs (column, row, half width, half height)
CROWN = [(44.6, 50, 2.8, 4), (48.6, 49, 3.2, 5.4), (52.6, 47, 3.6, 6.4), (56.6, 48.6, 3.2, 6), (60, 51, 2.0, 3.6)]


def grove(T, art):
    """Bare aspens: a rose grey haze of twigs, and white trunks of unlike width and lean, some alone and some in pairs, with a few dark eyes."""
    dx, dy = PLAN[art]['grove']
    x, y = XX + 0.5 - dx, YY + 0.5 - dy
    for a, g, high, lean, wide in ASPENS:                                 # soft blue shade at each foot, running off to the right
        T.put(T.isa('nv_snow') & (x > a) & (x < a + 6 + 2 * wide) & (y > g - 0.2 + 0.2 * (x - a)) & (y < g + 1.0 + 0.2 * (x - a)), 'nv_snow', 4.0)
    n = 0.65 * _hash(XX, np.floor((YY + 2 * _hash(XX, 0 * XX, 4)) / 3.0), 21) + 0.35 * vn(XX / 2.0, YY / 2.0, 1.0, 22)
    d = np.min([np.hypot((x - a) / b, (y - c) / h) for a, c, b, h in CROWN], axis=0)
    T.put(d < 0.36 + 0.95 * n, 'nv_twig', whole(5.0 + 3.0 * (n - 0.5) - 1.0 * (y > 51), 2))
    for a, g, high, lean, wide in ASPENS:
        for i in range(high):
            c = int(round(a + dx + lean * (i / high) ** 1.3))
            T.dot(c, g + dy - i, 'nv_aspen', (8.4 if wide else 7.0 if g > 58 else 5.6) - (0.8 if i > high - 4 else 0))
            if wide and i < high * 0.7:
                T.dot(c + 1, g + dy - i, 'nv_aspen', 5.2)
    for a, r in ((51, 54), (57, 56), (54, 51)):
        T.dot(a + dx, r + dy, 'nv_bark', 2.4)


def track(art):
    """The skier's way down, as (x, row) at 200 steps: linked round turns that grow towards us."""
    (x0, y0), (x1, y1) = PLAN[art]['run']
    u = np.linspace(0, 1, 201)
    return np.stack([x0 + (x1 - x0) * u + (1.3 + 0.7 * u) * np.sin(2 * np.pi * 2.7 * u), y0 + (y1 - y0) * u ** 1.1], 1)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        x, y = XX + 0.5, YY + 0.5
        T.put(YY >= 0, 'nv_noon', whole(sky_steps(P['sky'], YY), 4))
        top, foot = curve(P['head'], x), curve(P['headfoot'], x)
        ribbed(T, (y >= top) & (x > P['head'][0][0]), P['headspurs'], top, foot, P['vp'], (6.4, 3.2, 'nv_snow', 6.4, 2.6), 5, level=P['ledges'], chute=0.7)
        top, foot = curve(P['right'], x), curve(P['rightfoot'], x)
        ribbed(T, (y >= top) & (x > P['right'][0][0]), P['rightribs'], top, foot, P['vp'], (6.2, 3.8, 'nv_snow', 6.6, 3.2), 15, [(0.5, 1.6), (0.95, 1.8), (1.35, 1.8), (1.85, 2.2)])
        top, foot = curve(P['left'], x), curve(P['leftfoot'], x)
        ribbed(T, (y >= top) & (x < P['left'][-1][0]), P['leftribs'], top, foot, P['vp'], (2.8, 1.5, 'nv_snowshade', 3.8, 3.0), 25, [(0.28, 1.4), (0.62, 1.8), (0.95, 1.8), (1.4, 2.2)], -1)
        near_ = np.hypot((x - P['goat'][0] - 20) / 12.0, (y - P['goat'][1] + 21) / 9.0)           # rock that takes light from the snow below, behind the dark horns
        T.put((near_ < 1.15 - 0.3 * vn(XX / 3.0, YY / 3.0, 1.0, 35)) & T.isa('nv_gneiss') & (x < P['left'][-3][0]) & (y >= top), 'nv_gneiss', whole(np.maximum(T.step, 3.5 + 1.0 * (vn(XX / 3.0, YY / 2.0, 1.0, 36) - 0.5)), 2))
        f = curve(P['floor'], x)
        swell_ = vn(XX / 11.0, YY / 4.0, 1.0, 33) - vn((XX - 2) / 11.0, (YY - 0.7) / 4.0, 1.0, 33)
        T.put((y >= f) & (x > 20), 'nv_snow', whole(5.4 + 4.0 * swell_, 4))
        s = curve(P['slope'], x)
        T.put((y >= s) & (x > P['slope'][0][0]), 'nv_snow', whole(5.8 + 3.0 * swell_, 4))
        T.put((y >= s) & (y < s + 1) & (x > 46), 'nv_snow', 7.6)
        T.put(poly(P['shadow']) & T.isa('nv_snow'), 'nv_snowshade', whole(np.clip(4.6 + (x - 24) / 9.0, 4.6, 6.2) + 6.0 * swell_, 4))
        for a, g, rows in ((34, 2, ['..g.', '.gg.', '.ggd', 'gggd']),):
            T.sprite(rows, a, P['vp'][1] + g, dict(g=('nv_pine', 2.4), d=('nv_pine', 1.2)))
        for a, g, rows in ((31, 9, ['.cc.', 'ccrd', 'crdd']),):                                    # a boulder under snow
            T.sprite(rows, a, P['vp'][1] + g, dict(c=('nv_snowshade', 8.6), r=('nv_gneiss', 3.4), d=('nv_gneiss', 1.8)))
        _STILL[art] = T
    return _STILL[art]


def near(T, art):
    """The ledge the goat stands on: a near plane of its own with a lit edge, and the drop behind it."""
    P = PLAN[art]
    x, y = XX + 0.5, YY + 0.5
    e = curve(P['ledge'], x) + 0.5 * (_hash(np.floor(XX / 3.0), 0 * XX, 51) - 0.5)
    on = (y >= e) & (x < 29 + 0.55 * (y - P['ledge'][1][1]) + 1.4 * (_hash(np.floor(YY / 2.0), 0 * YY, 52) - 0.5))
    n = vn(XX / 3.4, YY / 2.4, 1.0, 53) - 0.5
    crack = np.abs((x - 0.8 * (y - P['ledge'][1][1])) % 11.0 - 5.0) < 0.5
    T.put(on, 'nv_gneiss', whole(4.0 + 2.6 * n - 0.5 * (y - e) - 2.0 * crack, 2))
    T.put(on & (y < e + 1.0), 'nv_gneiss', whole(7.4 + 1.6 * n, 2))
    T.put(on & (y >= e + 1) & (y < e + 2.0), 'nv_gneiss', whole(5.6 + 2.0 * n, 2))


# ---- the mountain goat: about a metre at the shoulder, 25 px long; it faces right

# W lit wool, w wool, s wool in shade, d deep shade, h horn, k eye, n nose, m mouth, f hoof, e ear, b beard
BODY = ['...........WWWW........',
        '.........WWWWWWWw......',
        '.......WWWWWWWWWWw.....',
        '...WWWWWWWWWWWWWWWWWw..',
        '.WWWWWWWWWWWWWWWWWWWw..',
        '.WWWWWwWWWWWWWWwWWWWw..',
        'wwWWWWwWWWWwWWWwWWWww..',
        'w.wWWWWWwWWwWWWWwWWws..',
        '..wWWwWWwWWWWwWWwWWws..',
        '..wwWwWWWwWWWwWWWwWs...',
        '..swwWwWwwWwWWwWWwws...',
        '..swwwwswwswwwwwwwws...',
        '...swwws.sswsswwwws....']
LEGS = {'stand': ['...swWws...s.swWwsds...',
                  '...swwsdd.....swWsdd...',
                  '...sww.dd.....sWw.dd...',
                  '....ww..d.....sWw..d...',
                  '....sw..dd....swW..d...',
                  '....ff..ff.....ff..ff..'],
        'lift': ['...swWws...s.swWwwws...',
                 '...swwsdd.....sdswWWs..',
                 '...sww.dd......dd.sWw..',
                 '....ww..d.......d.sw...',
                 '....sw..dd......d.ff...',
                 '....ff..ff......ff.....'],
        'wide': ['...swWws...s.swWwwds...',
                 '..swwssdd.....sdswWs...',
                 '..sww..dd.....sd.sWw...',
                 '..sww...dd....d...sWw..',
                 '..sw.....d....d...swW..',
                 '..ff.....ff...ff...ff..']}
HEAD = {'watch': ['.h.h........',
                  '.hh.h.......',
                  '..h.hh......',
                  '..hh.h......',
                  'aeehWhW.....',
                  '.aaeWWWW....',
                  'WWwWWkWWW...',
                  'WWswWWWWWW..',
                  'WWwswWWWWWW.',
                  'WWWsswwWWWnn',
                  'WWWssbwwWWmn',
                  'WWWw..bWws..',
                  'WWW...bbb...',
                  '......bbb...',
                  '.......bb...',
                  '.......b....'],
        'chew': ['.h.h........',
                 '.hh.h.......',
                 '..h.hh......',
                 '..hh.h......',
                 'aeehWhW.....',
                 '.aaeWWWW....',
                 'WWwWWkWWW...',
                 'WWswWWWWWW..',
                 'WWwswWWWWWW.',
                 'WWWsswwWWWnn',
                 'WWWssbwwWmmn',
                 'WWWw..bWWws.',
                 'WWW...bbw...',
                 '.....bbb....',
                 '.....bb.....',
                 '......b.....'],
        'high': ['h..h........',
                 'hh..h.......',
                 '.hh.hh......',
                 '..hh.hWW....',
                 'ee.hWWWWWW..',
                 '.eeWWkWWWWnn',
                 'WWwWWWWWWWmn',
                 'WWswWWwWWs..',
                 'WWwsswbWw...',
                 'WWWssbbbb...',
                 'WWWs..bbb...',
                 'WWWw..bb....',
                 'WWW....b....',
                 '............',
                 '............',
                 '............'],
        'shake': ['............',
                  '............',
                  '.h..........',
                  '.hh.h.......',
                  '..h.hh......',
                  'e.hh.h......',
                  'aeehWhW.....',
                  'WaaeWWWW....',
                  'WWwWWdWWW...',
                  'WWswWWWWWW..',
                  'WWwswWWWWWW.',
                  'WWWsswwWWWnn',
                  'WWWsbwwwWWmn',
                  'WWWbbWwws...',
                  'WWbbb.......',
                  '..b.........'],
        'shook': ['............',
                  '............',
                  '..h.h.......',
                  '..hh.h......',
                  '...h.hh.....',
                  '...hh.h.....',
                  'WeeeWhWW....',
                  'WaaWWWWWW...',
                  'WWwWWdWWW...',
                  'WWswWWWWWW..',
                  'WWwswWWWWWW.',
                  'WWWsswwWWWnn',
                  'WWWsswwwWWmn',
                  'WWWw..wbbs..',
                  'WWW....bbb..',
                  '.........bb.']}
GOAT_INK = dict(W=('nv_goat', 8.4), w=('nv_goat', 6.6), s=('nv_goat', 4.8), d=('nv_goat', 3.0), h=('nv_raven', 0.3), k=('nv_raven', 0.2), n=('nv_raven', 1.6), m=('nv_goat', 3.4), f=('nv_raven', 1.4), e=('nv_goat', 7.8), a=('nv_goat', 3.6), b=('nv_goat', 7.4))
# pose by pose: head, legs, steps to the right
GOAT = {p: ('watch', 'stand', 0) for p in range(BEATS)}
GOAT.update({8: ('chew', 'stand', 0), 10: ('chew', 'stand', 0), 13: ('shake', 'stand', 0), 14: ('shook', 'stand', 0), 15: ('shake', 'stand', 0), 16: ('shook', 'stand', 0),
             18: ('chew', 'stand', 0), 20: ('chew', 'stand', 0), 21: ('watch', 'lift', 0), 22: ('watch', 'wide', 1), 23: ('high', 'stand', 2), 24: ('high', 'stand', 2), 25: ('high', 'stand', 2),
             26: ('high', 'stand', 2), 27: ('high', 'stand', 2), 28: ('high', 'stand', 2), 29: ('watch', 'wide', 1), 30: ('watch', 'stand', 0)})
# the snow on its back: how much lies there, and what flies off (column, row from the goat's corner)
DUST = {13: 0.6, 14: 0.3, 15: 0.1, 16: 0, 17: 0, 18: 0, 19: 0, 20: 0, 21: 0.15, 22: 0.3, 23: 0.45, 24: 0.6, 25: 0.7, 26: 0.8, 27: 0.9}
FLY = {13: [(4, -20), (9, -21), (13, -23), (19, -24)], 14: [(1, -20), (6, -22), (10, -24), (12, -22), (17, -25), (3, -17)], 15: [(-1, -18), (4, -23), (8, -25), (13, -25), (0, -14)], 16: [(2, -22), (6, -24), (-1, -15), (11, -24)], 17: [(3, -19), (-1, -12)]}


def goat(T, art, p):
    x, foot = PLAN[art]['goat']
    head, legs, dx = GOAT[p]
    T.sprite(LEGS[legs], x + (1 if legs == 'wide' else dx), foot, GOAT_INK)
    x += dx
    body = T.sprite(BODY, x, foot - 6, GOAT_INK)
    lies = shifted(body, 0, -1) & ~body & (XX > x + 2) & (XX < x + 17) & (_hash(XX - x, 0 * XX, 61) < DUST.get(p, 1.0))
    T.put(lies, 'nv_snow', 6.0)
    T.put(shifted(lies, 0, 1) & (_hash(XX - x, 0 * XX, 62) < 0.6), 'nv_snow', 4.6)
    T.sprite(HEAD[head], x + 15, foot - 8, GOAT_INK)
    for a, b in FLY.get(p, []):
        T.dot(x + a, foot + b, 'nv_snow', 5.6)
        if (a + b) % 2:
            T.dot(x + a + 1, foot + b, 'nv_snow', 4.0)


# ---- the skier, seen across the valley

SKI = {'left': ['.yy..', '.ck..', 'rrrr.', '.rr..', '..dd.', 'iiiii'],
       'right': ['..yy.', '..kc.', '.rrrr', '..rr.', '.dd..', 'iiiii'],
       'down': ['.yy..', '.ck..', 'rrrr.', '.rr..', '.dd..', '.iii.'],
       'stop': ['..yy.', '..ck.', '.rrrr', '..rr.', '..dd.', '.iiii'],
       'look': ['..yy.', '.ccy.', '.rrrr', '..rr.', '..dd.', '.iiii'],
       'climb': ['..yy.', '..kc.', '.rrrr', '..rrp', '.dd.p', 'iiii.'],
       'step': ['..yy.', '..kc.', '.rrr.', '..rrr', '..ddp', '.iiii']}
SKI_INK = dict(y=('nv_cloth_yellow', 6), c=('nv_skin', 6), k=('nv_hair', 1.6), r=('nv_cloth_red', 5.2), d=('nv_denim', 1.4), i=('nv_raven', 1.6), p=('nv_raven', 3.0))
AT = {27: 0.0, 28: 0.08, 29: 0.19, 30: 0.30, 31: 0.42, 0: 0.54, 1: 0.67, 2: 0.79, 3: 0.90, 4: 1.0}          # how far down the run, pose by pose


def skier(T, art, p):
    P = PLAN[art]
    if p in AT:
        q = track(art)
        i = int(200 * AT[p])
        way = q[min(200, i + 6)][0] - q[max(0, i - 6)][0]                 # across the slope, or round the bend of a turn
        kind, (x, y) = 'stop' if p == 4 else 'left' if way < -0.9 else 'down', q[i]
    elif p <= 15:
        kind, (x, y) = 'look' if 6 <= p <= 14 else 'stop', P['run'][1]
    elif p <= 19:
        if P['out'][p - 16] is None:                                      # behind the grove
            return
        kind, (x, y) = 'right', P['out'][p - 16]
    elif p <= 24:
        kind, (x, y) = ('climb', 'step')[p % 2], P['up'][p - 20]
    else:
        return
    T.sprite(SKI[kind], round(x) - 2, round(y), SKI_INK)


PUFF = {4: [(-3, 0, 1.2), (-4.4, -1.4, 1.0)], 5: [(-3, -1, 1.8), (-5, -2.4, 1.5), (-1, 0.4, 1.0)], 6: [(-4, -1.4, 1.7), (-6, -2.6, 1.2)], 7: [(-5, -1, 1.2)]}


def puff(T, art, p):
    x, y = PLAN[art]['run'][1]
    for dx, dy, r in PUFF.get(p, []):
        d = np.hypot((XX + 0.5 - x - dx) / 1.3, YY + 0.5 - y - dy) / r
        T.put(d < 1, 'nv_snow', whole(np.where(YY + 0.5 > y + dy + 0.3, 6.4, 8.4), 4))


def trail(T, art, p):
    """The fresh track, as far as the skier has come; from pose 17 the wind fills it, patch by patch."""
    q = track(art)
    q = q[:int(200 * AT[p]) + 1] if p in AT else q
    gone = np.clip((p - 17) / 9.0, 0, 1) if 17 <= p <= 26 else 0.0
    x, y = XX + 0.5, YY + 0.5
    d = np.min(np.hypot(x[..., None] - q[:, 0], y[..., None] - q[:, 1]), axis=2)
    deep = np.clip(1.25 - d, 0, 1) * (vn(XX, YY, 2.5, 71) * 0.7 + 0.15 > gone) * (y > PLAN[art]['slope'][6][1])
    T.lift(T.isa('nv_snow', 'nv_snowshade'), -whole(np.minimum(3.2, 4.0 * deep), 4) * (deep > 0.2))


def drift(T, art, p):
    """Wind over the sunny slope: long faint streaks of snow running with it, poses 16 to 27."""
    k = swell(p, 15, 18, 25, 28.5)
    if k > 0:
        n = vn((XX - 2.0 * p + 0.6 * YY) / 6.0, YY / 1.3, 1.0, 81)
        on = T.isa('nv_snow') & (XX > 38) & (YY > PLAN[art]['slope'][5][1]) & (YY < PLAN[art]['run'][1][1] + 3)
        T.lift(on & (n > 0.62), whole(1.4 * k, 4))


def scene(p, art):
    T = still(art).copy()
    trail(T, art, p)
    drift(T, art, p)
    skier(T, art, p)
    puff(T, art, p)
    for k, (x, f, t) in enumerate(PLAN[art]['pines']):
        pine(T, x, f, t, k)
    grove(T, art)
    near(T, art)
    goat(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'morning')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nv_noon', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'noon': [(y, pk.shade('nv_noon', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
