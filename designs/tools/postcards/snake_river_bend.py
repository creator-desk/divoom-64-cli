"""snake-river-bend: the Snake River bends silver below the Tetons at dusk, the second design of the Wyoming series on a 64x64 LED panel.

The picture, from a high bank after sunset. The river is the bold shape and the brightest thing: one silver S that comes in from the far left, turns at a wood on the right, swings back to the left and widens
toward us at the lower right. Dark pines, dusky sagebrush flats and two gravel bars lie inside its bends. The Tetons behind it are a jagged blue violet silhouette with faint snow, a thin rose band behind them.
Level shreds of mauve mist lie at the bends, always duller than the water. A bald eagle sits on a bare snag at the right, its white head against the pines and its brown body against the river.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A blue raft with two people drifts away from us, round the bend and behind the near pines. The eagle half opens a wing and folds it,
looks away, looks down as the raft comes in again over the panel's lower edge, and follows it with its head. The mist slides and thins, and a few glints run down the river.

The face. The highest peak stands in the left side column and the others lie below the date, under plain dusk sky with the series' light text pair; the river keeps the whole lower half.

Parts worth copying: course (a river from one hand-laid line, with each pixel's place along and across it), mist, fir, mountain, near_pines, EAGLE and SNAG, RAFT."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'snake-river-bend'
FRAMES, SPEED = 48, 200
META = {"title": "Snake River Bend", "category": "nature",
        "description": "The Snake River winds silver below the Tetons in Wyoming at dusk: mist lies over the bends, a raft drifts by and a bald eagle on a snag watches it go. "
                       "#wyoming #river #pixelart"}
# the series' dusk and night pair, light on dark: a clock in canvas cream and a date in campfire amber
TEXT_DARK = ('#FFF6E0', '#FFC68C')
SKY_MAX = 5.3                         # the highest step of wy_night that is safe behind it

# The series' ramps this picture uses, then its own four: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # dusk and night sky: ink blue (0-2), night blue (3-4), blue (5-6), violet (7-8), ember rose (9-10)
    'wy_night': pk.make_ramp(['#08123A', '#12245E', '#244086', '#4C5CAC', '#9478BC', '#F29C94']),
    # snow: blue shade (0-2), pale blue (3-4), lilac (5-6), pink (7-8), cream white (9-10)
    'wy_snow': pk.make_ramp(['#4A6CB8', '#7C9EDC', '#B0C6F2', '#E8C6E4', '#FFD6D2', '#FFFAF0']),
    # pine and spruce: ink blue (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'wy_pine': pk.make_ramp(['#0E1C46', '#123C5A', '#1C6258', '#408C56', '#90BC60', '#F0E694']),
    # river and lake in low sun: deep blue (0-1), blue (2-3), periwinkle (4-5), lilac rose (6-7), peach (8), gold shine (9-10)
    'wy_water_evening': pk.make_ramp(['#203C88', '#3E62B8', '#7886D6', '#C498D2', '#FFB2AA', '#FFE6AC']),
    # sagebrush and silver leaves: blue shade (0-2), blue green (3-4), silver green (5-7), pale silver (8), sunlit (9-10)
    'wy_sage': pk.make_ramp(['#24406E', '#3E6A88', '#6494A0', '#96BEB4', '#CADECA', '#FFF6DC']),
    # weathered logs, bark, boards, reins: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'wy_log': pk.make_ramp(['#2A1C4A', '#58345A', '#8E5850', '#C48A60', '#EEC088', '#FFECC4']),
    # canvas and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), canvas cream (7-8), white (9-10)
    'wy_white': pk.make_ramp(['#4C66B0', '#8098D2', '#B6C4EA', '#E6DEEE', '#FFEEDA', '#FFFEF4']),
    # animal coats and hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8), cream (9-10)
    'wy_coat': pk.make_ramp(['#1E143A', '#4C2844', '#8A4840', '#C27C4A', '#EAB47C', '#FFECCC']),
    # flames, coals, lamps, lit panes: plum (0-1), red (2-3), orange (4-5), amber (6-7), yellow (8), cream (9-10)
    'wy_fire': pk.make_ramp(['#4A1650', '#A02A50', '#EC5A30', '#FF9E30', '#FFD468', '#FFF8D2']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'wy_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'wy_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # balsamroot yellow: rust heart (0-1), orange (2-3), gold (4-5), yellow (6-7), pale (8-10)
    'wy_balsam': pk.make_ramp(['#8A3A3C', '#D06E24', '#F6A41C', '#FFCC30', '#FFE76C', '#FFFAC8']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'wy_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # steel, iron pots, tools, tyres: ink (0-2), slate blue (3-4), steel blue (5-6), pale steel (7-8), glint (9-10)
    'wy_steel': pk.make_ramp(['#0E183E', '#243A6C', '#466298', '#7896C2', '#B6CCE2', '#FFF0DA']),
    # the Tetons after sunset: ink blue (0-1), blue violet (2-4), violet haze (5-7), rose lilac (8-10)
    'wy_snake_peaks': pk.make_ramp(['#1A2458', '#2E3A7C', '#4A5098', '#6E6CB0', '#9C8CC6', '#D4AED0']),
    # the river at dusk: deep blue (0-1), blue (2-3), periwinkle (4-5), silver lilac (6-7), silver (8), rose white (9-10)
    'wy_snake_silver': pk.make_ramp(['#22356F', '#45609F', '#7C90C8', '#B2BEE2', '#DCE2F2', '#FFF3EA']),
    # thin mist at dusk: blue violet (0-3), mauve (4-6), rose lilac (7-10), never as pale as the river
    'wy_snake_mist': pk.make_ramp(['#2E3C78', '#50559A', '#7C76B4', '#A894C6', '#CDB2D4', '#E8CEDC']),
    # gravel and cut banks at dusk: navy (0-1), slate violet (2-4), grey lilac (5-7), pale (8-10)
    'wy_snake_gravel': pk.make_ramp(['#1C2650', '#39406F', '#5E608C', '#8886A8', '#B4AEC6', '#E2D8E0']),
})
FINE = ('wy_night',)                  # ramps laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


# ---- the plan, by hand: the river's middle line as (column, row, half depth in rows), far to near

PLAN = {
    True: dict(
        sky=[(0, 2.5), (9, 4.25), (14, 5.75), (18, 8), (22, 10)], foot=28, low=0.84, dim=0.0,
        river=[(-8, 31.0, 0.7), (8, 31.2, 0.9), (26, 31.8, 1.1), (42, 33.2, 1.4), (49, 35.2, 1.6), (42, 37.6, 1.8), (27, 39.8, 2.2), (15, 42.6, 2.9), (12, 46.6, 3.5), (20, 50.4, 4.4), (36, 54.0, 5.8), (54, 57.4, 8.4), (74, 61, 11.0)],
        peaks=[
            # the far wall that joins them all
            dict(outline=[(-2, 30), (-2, 21), (1, 20), (3, 21), (6, 18.4), (8, 19), (12, 17), (16, 18), (20, 16), (36, 16), (39, 18), (42, 17), (45, 20), (48, 19), (52, 21), (56, 19), (60, 20), (63, 18), (66, 20), (66, 30)], step=3.6, faces=[], snow=[]),
            # the blunt one far to the right
            dict(outline=[(42, 30), (47, 24), (49, 22), (51, 18.6), (53, 17), (54, 15), (56, 14.4), (59, 14.6), (60, 16.4), (62, 18), (64, 22), (67, 26), (67, 30)], step=2.6,
                 faces=[([(57, 13), (70, 13), (70, 30), (60, 30), (59, 24), (56, 19)], 1.6), ([(51, 18), (54, 24), (51, 30), (44, 30), (49, 23)], 2.0)],
                 snow=[([(55, 16), (53, 20), (50, 24)], (18,)), ([(59, 17), (61, 22)], ())]),
            # the southern ones on the left
            dict(outline=[(-3, 30), (0, 25), (3, 22), (5, 21), (7, 17.4), (8, 17), (9, 14.4), (10, 11.6), (10.8, 13), (12, 15.6), (14, 17), (16, 20), (20, 24), (24, 30)], step=2.8,
                 faces=[([(10.6, 12), (30, 12), (30, 30), (13, 30), (14, 25), (11, 19)], 1.7), ([(5, 21), (8, 25), (6, 30), (-3, 30), (3, 24)], 2.1)],
                 snow=[([(9, 16), (8, 20), (5, 24)], (19,)), ([(12, 18), (14, 22)], ())]),
            # the saw-edged one right of the highest
            dict(outline=[(30, 30), (33, 18), (34, 14), (35.4, 12), (36.4, 13.4), (37.6, 10.6), (39, 10.4), (40, 13), (41.4, 13.6), (42.4, 17), (45, 19), (47, 23), (51, 26), (54, 30)], step=2.7,
                 faces=[([(38.8, 9), (60, 9), (60, 30), (42, 30), (43, 25), (39.6, 19), (40, 14)], 1.6)],
                 snow=[([(38, 13), (36.6, 17), (36, 21)], (16,)), ([(41, 16), (43, 20)], ())]),
            # the highest, a leaning horn
            dict(outline=[(14, 30), (17, 23), (19, 20), (20, 16.6), (22, 15), (23, 12), (24.4, 11), (25, 7.6), (26.4, 6), (27.2, 4), (28, 2.2), (28.8, 4), (29.4, 5), (30, 8), (32, 10), (32.6, 13), (35, 16), (36, 20), (39, 24), (42, 30)], step=3.0,
                 faces=[([(28.4, 2), (50, 2), (50, 30), (31, 30), (32, 24), (29, 18), (30, 12)], 1.7), ([(24, 11), (26, 16), (23, 22), (25, 30), (12, 30), (19, 20)], 2.3), ([(31, 21), (35, 26), (36, 30), (31, 30)], 2.6)],
                 snow=[([(27, 8), (26, 12), (23, 18), (21, 22)], (11, 16)), ([(29, 15), (28, 20), (26, 25)], (18,)), ([(32, 14), (34, 19)], ())]),
        ],
        pines=[(1, 34, 3), (4, 35, 5), (8, 34, 3), (11, 35, 4), (20, 36, 4), (23, 35, 3), (32, 36, 3), (0, 39, 5), (5, 39, 6), (10, 38, 4), (15, 38, 5), (55, 33, 4), (59, 32, 3), (62, 34, 5), (53, 39, 5), (57, 38, 7), (61, 39, 6), (64, 42, 7), (55, 43, 6),
               (46, 43, 5), (41, 45, 6), (49, 45, 7), (36, 46, 5), (59, 46, 8), (62, 47, 6), (45, 47, 6)],
        near=[(-2, 64, 22), (1, 65, 19), (4, 66, 25), (9, 68, 23), (14, 70, 20)],
        gleam=[(4, 31, 9, 7.4), (30, 32, 8, 7.8), (41, 34, 6, 7.2), (30, 39, 9, 7.6), (19, 41, 7, 7.0)], trees=44, mark=[(52, 59, 5), (49, 61, 6), (53, 63, 4)],
        gravel=[(22, 46, 9, 2.2), (44, 35.5, 6, 1.2), (30, 49, 7, 1.4)],
        mist=[(8, 50, 30, 0.85, 3), (44, 74, 36, 1.0, -2), (-14, 24, 41, 1.0, 2), (22, 47, 45, 0.9, -2)],
        sage=[(20, 60, -0.8), (27, 63, 0.0), (18, 64, 0.0), (34, 65, 0.4)],
        eagle=(50, 53), raft=[(0, 44, 70), (15, 29, 58), (21, 17, 54.5), (25, 4, 54)]),
}
PLAN[False] = dict(
    PLAN[True], sky=[(0, 3.5), (12, 4.25), (22, 5.0), (24, 5.25), (26, 7.25), (28, 9), (30, 10)], foot=35, dim=0.9,
    river=[(-8, 37.6, 0.7), (8, 37.8, 0.9), (26, 38.4, 1.1), (42, 39.6, 1.3), (49, 41.2, 1.5), (42, 43.2, 1.7), (27, 45.0, 2.0), (15, 47.4, 2.6), (12, 50.6, 3.1), (20, 53.8, 3.9), (36, 56.6, 5.2), (54, 59.4, 7.6), (74, 62.6, 10.0)],
    peaks=[
        dict(outline=[(-2, 30), (-2, 18), (14, 18), (17, 20), (20, 18), (22, 17), (24, 16.6), (25.6, 14.6), (27, 14.6), (29, 17), (31, 18), (33, 16.4), (34.6, 15), (36, 15.6), (38, 18.4), (41, 19.6), (44, 18), (47, 20), (52, 20), (62, 18), (66, 20), (66, 30)], step=3.3,
             faces=[([(26.6, 13), (34, 24), (33, 30), (25, 30), (26, 20)], 2.4), ([(35, 14), (44, 25), (42, 30), (34, 30), (35, 22)], 2.4)], snow=[([(25, 17), (23, 22)], ()), ([(34, 17), (32, 21)], ())]),
        PLAN[True]['peaks'][1], dict(PLAN[True]['peaks'][4], dx=-20)],
    pines=[(q, round(38 + (y - 31) * 0.8), max(3, round(t * 0.9))) for q, y, t in PLAN[True]['pines']],
    near=[(-2, 66, 20), (1, 67, 17), (4, 68, 23), (9, 69, 21), (14, 71, 18)],
    gleam=[(4, 38, 9, 7.4), (30, 38, 8, 7.8), (41, 40, 6, 7.2), (30, 44, 9, 7.6), (19, 46, 7, 7.0)], trees=48, mark=[(52, 60, 5), (49, 62, 6)],
    gravel=[(22, 50, 9, 1.8), (44, 41.5, 6, 1.1), (30, 52.4, 7, 1.2)],
    mist=[(8, 50, 37, 0.85, 3), (44, 74, 42, 1.0, -2), (-14, 24, 46, 1.0, 2), (22, 47, 49, 0.9, -2)],
    sage=[(20, 62, -0.8), (27, 65, 0.2), (18, 66, 0.0)],
    eagle=(50, 55), raft=[(0, 44, 70), (15, 29, 60), (21, 17, 57), (25, 4, 56)])


def spline(points, per=24):
    """A smooth line through hand-laid points of any length, `per` places to a span (Catmull-Rom)."""
    q = np.array(points, float)
    q = np.vstack([2 * q[0] - q[1], q, 2 * q[-1] - q[-2]])
    t = np.arange(per)[:, None] / per
    out = [0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(q, q[1:], q[2:], q[3:])]
    return np.vstack(out)


WIDE = 2.1                            # how much wider than deep the river's brush is: it lies flat, seen from a high bank


def course(art):
    """The river: which pixels are water, how far along it each one lies (0 far, 1 near) and how far across (-1 far bank, 1 near bank)."""
    mid = spline(PLAN[art]['river'])
    d = np.sqrt(((XX[..., None] - mid[:, 0]) / (WIDE * mid[:, 2])) ** 2 + ((YY[..., None] - mid[:, 1]) / mid[:, 2]) ** 2)
    near = d.argmin(-1)
    return d.min(-1) < 1, near / len(mid), (YY - mid[near, 1]) / mid[near, 2]


def mountain(T, outline, step, faces, snow, foot, seed, low, dx=0):
    """One sharp mountain after sunset: its corners (column, row) by hand, faces (corners, step) that start at a point on a ridge and widen downward, snow as thin leaning streaks (line, rows left bare); it pales into the haze at its foot."""
    def at(pts):
        return [(x + dx, foot + 2 - low * (30 - y)) for x, y in pts]
    outline, faces = at(outline), [(at(pts), t) for pts, t in faces]
    snow = [(at(line), [round(foot + 2 - low * (30 - y)) for y in bare]) for line, bare in snow]
    on = poly(outline)
    tone = np.full((N, N), float(step))
    jog = np.round(1.5 * (_hash(np.floor((YY + seed) / 3), 0 * YY, seed) - 0.5))
    for i, (pts, s) in enumerate(faces):
        tone[poly(pts, jog)] = s
    haze = 2.0 * ease((YY - foot + 10) / 10)
    T.put(on, 'wy_snake_peaks', whole(tone + haze * (1 - tone / 9), 2))
    for line, bare in snow:
        mid = np.round(np.interp(YY, [q[1] for q in line], [q[0] for q in line]))
        patch = on & (YY >= line[0][1]) & (YY <= line[-1][1]) & (XX >= mid) & (XX < mid + 1 + (YY > line[0][1] + 5)) & ~np.isin(YY, bare)
        T.put(patch, 'wy_snake_peaks', whole(tone + 3.2, 2))


def fir(T, x, foot, tall, light=0.0, seed=0):
    """One dark pine, its lowest row on row foot: a 1 px tip over drooping tiers that widen downward, its two sides out of step, a paler edge toward the afterglow on the left."""
    for j in range(tall):
        u = (j + 0.5) / tall
        for side in (-1, 1):
            part = (j + (1 if side > 0 else 0) + seed) % 3
            half = (0.40 if tall < 9 else 0.25) * tall * u ** 0.8 * (0.62 + 0.19 * part) + (0.3 if j else 0)
            for q in range(0, int(round(half)) + 1):
                T.dot(x + side * q, foot - tall + 1 + j, 'wy_pine', whole(1.2 + light + (0.9 if side < 0 and q >= half - 0.8 else 0) - (0.7 if side > 0 and q else 0) + 0.4 * (part == 0), 2))


def mist(T, shred, p=0, i=0):
    """One level shred of thin mist: (first column, last column, row, strength, columns it slides). A row of lilac blue with ragged thinning ends and a few lumps above it, duller than the river, so that it is no second one; it slides a little and thins once a loop."""
    a, b, y, k, go = shred
    turn = 2 * math.pi * p / BEATS + 1.3 * i
    shift = round(go * math.sin(turn))
    u = (XX - a - shift) / (b - a)
    body = np.sin(np.pi * np.clip(u, 0, 1)) ** 0.7 * (0.6 + 0.8 * vn(XX - shift + 9 * i, YY, 4.0, i + 3)) * (0.92 + 0.16 * math.cos(turn))
    water = T.name == T.index('wy_snake_silver')
    for row, full in ((-2, 0.5), (-1, 0.8), (0, 1.0)):
        t = body * full * k * (YY == y + row) * np.where(water, 0.62, 1.0)
        for least, step in ((0.36, 3.5), (0.54, 5.0), (0.74, 6.5)):
            T.put(t > least, 'wy_snake_mist', np.where(water, 6.5, step))


# the bald eagle, facing left: W white, w its shade, e eye, y bill and feet, B brown, L its paler edge, D dark, K wing tip
# (and a, b lighter wing feathers); its feet are on the limb, its tail hangs behind it
EAGLE = {'left': ['..WWW...', 'yyeWWw..', 'y.WWWw..', '..WWwB..', '.LBBBBD.', '.LBBDBDD', '.LBBDBDD', '..BBBDDK', '..BBBDDK', '...Bo.Ww', '...oo.Ww'],
         'down': ['...WW...', '..WWWw..', '..eWWw..', '..yyWB..', '.LyBBBD.', '.LBBDBDD', '.LBBDBDD', '..BBBDDK', '..BBBDDK', '...Bo.Ww', '...oo.Ww'],
         'away': ['...WWW..', '..WWWeyy', '..wWWW.y', '..BwWW..', '.LBBBBD.', '.LBBDBDD', '.LBBDBDD', '..BBBDDK', '..BBBDDK', '...Bo.Ww', '...oo.Ww'],
         'ruffle': ['..WWW......', 'yyeWWw..L..', 'y.WWWw.LBD.', '..WWwBLBDBK', '.LBBBBBBDDK', '.LBBDBDBDK.', '.LBBBDBDK..', '..BBBDDK...', '..BBBDD....', '...Bo.Ww...', '...oo.Ww...'],
         'open': ['..WWW......LL.', 'yyeWWw...LLBDD', 'y.WWWw.LLBBDK.', '..WWwBLBBDBBDK', '.LBBBBBBDBDDK.', '.LBBDBDBDDK...', '.LBBBDBDDK....', '..BBBDDK......', '..BBBDD.......', '...Bo.Ww......', '...oo.Ww......']}
EAGLE_INKS = dict(W=('wy_white', 8.6), w=('wy_white', 5.0), e=('wy_coat', 0.4), y=('wy_fire', 7.4), o=('wy_fire', 6.4), B=('wy_coat', 2.0), L=('wy_coat', 4.0), D=('wy_coat', 1.0), K=('wy_coat', 0.0))

# the snag: (line, width in columns), thick to thin
SNAG = [([(10, 17), (10.4, 7), (9.6, 0), (10.6, -5)], 2), ([(10, 5.4), (7, 3.4), (4, 1.6), (-1, 1)], 1), ([(11, 3), (12.6, 0.4), (13, -2)], 1)]

# the raft from above and behind, drifting away to the left, near and farther off: h hair, s skin, v V two life vests, o oars, t T its tube, r its floor
RAFT = {'near': ['......hh....', '.hh...hs..oo', '.sh..vvvoo..', '.VV..vvv....', 'tVVttvvtttt.', 'TrrrrrrrrrTt', '.TTTTTTTooT.', '.........oo.', '...........o'],
        'far': ['....hh...', '.hh.sh..o', '.VV.vvoo.', 'tVVtvvtt.', 'TrrrrrrrT', '.TTTTToT.', '.......oo']}
RAFT_INKS = dict(h=('wy_coat', 1.0), s=('wy_skin', 6.6), v=('wy_warm', 4.6), V=('wy_balsam', 4.4), o=('wy_log', 3.0), t=('wy_cool', 4.6), T=('wy_cool', 3.0), r=('wy_cool', 1.0))


_NEAR = {}


def near_pines(art):
    """The closed stand of pines on the near bank, with the water between their tips lying in its shade: bright gaps there are icicles, and a raft behind them comes apart."""
    if art not in _NEAR:
        T = Tones()
        for x, y, tall in PLAN[art]['near']:
            fir(T, x, y, tall, seed=x + 5)
        on = T.step >= 0
        left = np.any([np.roll(on, d, 1) & (XX >= d) for d in range(1, 5)], axis=0) | (XX < 2)
        right = np.any([np.roll(on, -d, 1) & (XX < N - d) for d in range(1, 5)], axis=0)
        T.put(~on & left & right & course(art)[0], 'wy_snake_silver', 2.4)
        uncross(T, 6)
        _NEAR[art] = T
    return _NEAR[art]


_STILL = {}


def still(art):
    """What never moves behind the mist: sky, mountains, benches and the river."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='wy_night')
    f = P['foot']
    for i, q in enumerate(P['peaks']):
        mountain(T, q['outline'], q['step'] - P['dim'], [(a, b - 0.6 * P['dim']) for a, b in q['faces']], q['snow'], f, 3 * i + 2, P['low'], q.get('dx', 0))
    # the benches: dusky sagebrush flats, bluer toward us, with a closed belt of far pines at the mountains' foot
    T.put(YY >= f, 'wy_sage', whole(1.5 - 0.9 * np.clip((YY - f) / 24, 0, 1) + 0.9 * (vn(XX * 0.4, YY * 1.4, 3.0, 8) > 0.6), 2))
    top = f - 1 - np.round(2.4 * ease(1.5 * vn(XX, 0 * XX, 7.0, 12) - 0.25) - 0.4)
    T.put((YY >= top) & (YY <= f + 1), 'wy_pine', whole(2.8 - 0.9 * (YY - top), 2))
    w, s, v = course(art)
    n = vn((XX + 1.5 * YY) * 0.17, YY * 0.85, 1.0, 4)
    T.put(w, 'wy_snake_silver', whole(7.3 - 1.7 * s - 1.3 * ease((YY - 54) / 10) + (0.9 + 0.5 * s) * (n > 0.68) - 1.1 * (n < 0.36) * (s > 0.3), 2))
    # each far bank darkens the water under it, in level pieces that thin toward us
    land = ~w
    for d, step in ((3, 4.6), (2, 3.8), (1, 3.0)):
        T.put(w & np.roll(land, d, 0) & (d <= 1 + (YY - f - 6) / 9) & (vn(XX / 3.0, YY * 1.7, 1.6, 6) > 0.2 * d - 0.1) & (YY > f + 5), 'wy_snake_silver', step)
    # the afterglow on the two far bends: a few thin level gleams
    for x, y, long, step in P['gleam']:
        T.put(w & (YY == y) & (XX >= x) & (XX < x + long), 'wy_water_evening', step)
    # the near bank's pines in the water: a broken blue-green band along the left bank
    trees = near_pines(art).step >= 0
    for y in range(N):
        bank = [x for x in range(40) if trees[y, x] or y > 50 and not w[y, x]]
        if bank and w[y, bank[-1] + 1:].any() and y > P['trees']:
            long = 2 + round(2.4 * float(_hash(float(y), 5.0, 3)))
            for x in range(bank[-1] + 1, bank[-1] + 1 + long):
                if w[y, x] and (x == bank[-1] + 1 or _hash(float(y // 2), 9.0, 8) > 0.3):
                    T.dot(x, y, 'wy_sage', 2.2 if x < bank[-1] + long else 3.2)
    # the snag's faint mark: short level pieces beside its foot
    for x, y, long in P['mark']:
        T.put(w & (YY == y) & (XX >= x) & (XX < x + long), 'wy_snake_silver', 3.4)
    # gravel inside the bends
    for x, y, a, b in P['gravel']:
        bar = land & (((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 < 1 + 0.5 * (vn(XX, YY, 2.0, 5) - 0.5))
        T.put(bar, 'wy_snake_gravel', whole(5.2 + 1.6 * (vn(XX * 0.6, YY * 1.5, 1.8, 9) - 0.5) - 1.6 * np.roll(w, -1, 0), 1))
    _STILL[art] = T, w, s, v
    return _STILL[art]


def tuft(T, x, foot, light=0.0):
    """A small sagebrush on the near bank: overlapping tufts, silver at the upper left, a dark ragged foot."""
    T.sprite(['..LL...', '.LlLll.', 'LllldLd', '.dldd.d'], x - 3, foot, dict(L=('wy_sage', 4.4), l=('wy_sage', 3.0), d=('wy_sage', 1.2)), light=light)


# what the eagle does: the pose from which each drawing holds
LOOKS = [(0, 'left'), (14, 'ruffle'), (15, 'open'), (17, 'ruffle'), (18, 'away'), (21, 'down'), (26, 'left')]
ENTER = 17                            # the pose in which the raft comes into the picture
GLINTS = 6


def glints(T, art, p, w, s, v):
    """A few glints that run down the river: level dashes, each moving to the next one's place in a loop."""
    for g in range(GLINTS):
        at = 0.04 + 0.80 * (g + p / BEATS) / GLINTS
        row = (0.34, -0.2, 0.1)[g % 3]
        on = w & (np.abs(s - at) < 0.02) & (np.abs(v - row) < 0.75)
        if on.any():
            y = np.argmax(on.sum(1))
            x = int(round(XX[y][on[y]].mean()))
            long = 2 + round(3 * at)
            T.put((YY == y) & (np.abs(XX - x) <= long / 2) & w & (T.name != T.index('wy_sage')), 'wy_snake_silver', 9)


def raft(T, art, p):
    """The raft with its two people at pose p: it comes in over the panel's lower edge, drifts round the bend and goes behind the pines."""
    t = (p - ENTER) % BEATS
    path = PLAN[art]['raft']
    if t >= path[-1][0] - 1:             # no oar alone beside the pines
        return
    x, foot = (int(round(float(np.interp(t, [q[0] for q in path], [q[k] for q in path])))) for k in (1, 2))
    rows = RAFT['near' if t < 17 else 'far']
    if foot - len(rows) + 1 > N - 4:
        return                        # two heads alone at the panel's edge are specks
    x -= len(rows[0]) // 2
    L = Tones()
    hull = len(rows[0]) - (2 if t < 17 else 1)
    for q in range(1, hull):
        if _hash(float(q // 2), 3.0, 4) > 0.25:
            L.dot(x + q, foot - 1, 'wy_snake_silver', 2.4)
        if 2 < q < hull - 2 and _hash(float(q // 2), 7.0, 4) > 0.4:
            L.dot(x + q, foot, 'wy_snake_silver', 3.2)
    L.sprite(rows, x, foot, RAFT_INKS)
    # behind the near pines: nothing shows left of the last tree in its row, and a last scrap is left out
    trees = near_pines(art).step >= 0
    clear = ~(np.cumsum(trees[:, ::-1], axis=1)[:, ::-1] > 0)
    if ((L.name == L.index('wy_balsam')) & clear).sum() < 3 and t > 17:
        clear &= XX >= x + 4              # the one in the bow is behind the trees
    if ((L.step >= 0) & clear).sum() >= 14 or x > 20:
        over(T, L, clear)


def scene(art, p=0):
    P = PLAN[art]
    base, w, s, v = still(art)
    T = Tones()
    over(T, base)
    glints(T, art, p, w, s, v)
    things = [(y, 1, i) for i, (_, _, y, _, _) in enumerate(P['mist'])] + [(y, 0, i) for i, (_, y, _) in enumerate(P['pines'])]
    for y, kind, i in sorted(things):
        if kind:
            mist(T, P['mist'][i], p, i)
        else:
            q, r, tall = P['pines'][i]
            fir(T, q, r, tall, light=1.0 - 1.0 * (r - P['foot']) / 20, seed=q)
    raft(T, art, p)
    for x, y, k in P['sage']:
        tuft(T, x, y, k)
    over(T, near_pines(art))
    ex, ey = P['eagle']
    for line, wide in SNAG:
        for x, y in spline(line, 12):
            for q in range(wide + (wide > 1 and y > 6)):
                T.dot(ex + x + q, ey + y, 'wy_log', (3.6 if q == 0 else 1.6) if wide > 1 else 2.4)
    T.sprite(EAGLE[[look for q, look in LOOKS if p >= q][-1]], ex, ey, EAGLE_INKS)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sunrise')


if __name__ == '__main__':
    assert max(s for r, s in PLAN[False]['sky'] if r <= 24) <= SKY_MAX
    skies = {'dusk': [(y, pk.shade('wy_night', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)

