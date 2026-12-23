"""little-river-canyon: two hikers at an overlook on the rim of Little River Canyon watch a red-tailed hawk glide past below them, over a green river coming down wide sandstone ledges; Alabama, on a 64x64 LED panel.

The picture. We are high on the rim, mid-morning, looking along the canyon and down into it. The sun is low behind the left rim: the great wall on that side and the bottom of the gorge are in plum and blue-green shade, the
top of the far wall and the cliff under the overlook are buff and orange. Copper oaks and a few pines hold the rims. On the right, behind a low wall of field stones, stand two hikers with small packs. Below them the river
comes toward us round the bend, pool by pool, over ledges that lie askew, each broken somewhere else, with a sheet of white water at each break.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A hawk comes round the bend from behind the shaded spur, small, turns toward us and grows, sweeps across the open canyon below the overlook with
the sun on its back and its rufous tail spread, tilts away and goes out of sight behind the near buttress. Its shadow slides over the sunny cliff. One hiker points as soon as it shows and lowers the arm after it, the other
lifts binoculars. When it is gone both rest, and a few copper leaves come down past us.

How the loop closes. The hawk flies one whole circle a loop, always turning the same way (`flight`). Half of it lies behind the rock on the left: it goes in behind the buttress and comes out round the spur farther up, which is
where that circle leads. It is one bird, and it covers the hidden half a little faster than the half we see. The falling water and the light in the pools run whole waves, and each leaf is off the panel before it lets go again.

The face. The picture is laid out again for it with the horizon on row 29: the clock and date have plain sky, and nothing changes above row 28 between columns 10 and 54.

The place, from written sources. The National Park Service gives the canyon, cut into the flat top of Lookout Mountain, a depth of more than 600 feet (180 m) in places; its walls are sandstone of the Pottsville formation. This
overlook, its wall, the bend and the ledges are invented.

Scale. The hikers stand 1.7 m = 18 rows, the lower 5 or 6 hidden by the wall (10.5 px a metre). The hawk, 1.2 m across the wings, is drawn at 6 px a metre where it comes into view and 14.6 at its nearest, where it is closer to
us than the hikers are; its circle is drawn smaller than a real one. The river is about 30 px wide at our feet, about one a metre. Ledges there drop 0.5-2 m, which would be one or two rows: they are drawn 2-5 rows deep so that
the falls read.

From the opener (eastern_shore_sunset.py): the al_* ramps, the text pair, `Tones`, `tube` and the small helpers. New here: the ramps `al_jade` (this river in the sun) and `al_canyonshade` (sandstone out of the sun); `wall` (a
cliff in bays and broken beds between a rim and a foot line), `crown`, `pine`, `RIVER` and `river`, `lowwall`, the hikers, `HAWK`, `flight`, `hawk` and `cast` (its shadow), `leaves`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'little-river-canyon'
FRAMES, SPEED = 48, 200
META = {"title": "Little River Canyon", "category": "nature",
        "description": "Mid-morning above Little River Canyon, Alabama: two hikers at an overlook watch a red-tailed hawk glide below them, over a clear green river running down wide sandstone ledges, "
                       "the last copper leaves on the rims. #alabama #canyon #pixelart"}
# the series' dark text pair, for dawn, day and fog skies
TEXT = ('#0A1744', '#520E2C')

pk.register_ramps({
    'al_day': pk.make_ramp(['#3E6C9E', '#6C9CC4', '#98BED6', '#C2D6D8', '#EAE0C6', '#FFF2D6']),
    'al_fog': pk.make_ramp(['#4E5C78', '#7A88A0', '#AAAEB8', '#D2C6BC', '#F0D8B8', '#FFF2DA']),
    # this river in the sun: deep blue-green pools (0-3), jade (4-5), shallow over sandstone (6-7), broken water (8-10)
    'al_jade': pk.make_ramp(['#0E2E40', '#165058', '#2A7C72', '#5EAC90', '#AED6BA', '#F2F4DC']),
    'al_sandstone': pk.make_ramp(['#3A2A44', '#6E4E56', '#A87656', '#D49E66', '#F0C88C', '#FFEBC0']),
    'al_limestone': pk.make_ramp(['#1E2E3A', '#3E5052', '#68786C', '#98A28A', '#C8C8A8', '#F0EACC']),
    'al_pine': pk.make_ramp(['#102632', '#1C4244', '#32664C', '#648C52', '#A8B46A', '#E8E0A4']),
    # this canyon's walls out of the sun: blue-green plum (0-3), slate mauve (4-6), the warm edge (8-10)
    'al_canyonshade': pk.make_ramp(['#1C2240', '#2D3A54', '#524F69', '#82697A', '#B4907E', '#EAC296']),
    'al_copper': pk.make_ramp(['#321A32', '#642E34', '#A04C2C', '#CE7634', '#F0A85A', '#FFDCA0']),
    'al_bark': pk.make_ramp(['#1E1836', '#3A2A4A', '#64465A', '#986458', '#DC965C', '#FFD088']),
    'al_rust': pk.make_ramp(['#2A1632', '#582838', '#924030', '#C4643A', '#E89A62', '#FFD2A0']),
    'al_iron': pk.make_ramp(['#10122A', '#24263E', '#424458', '#6A6A74', '#A09A94', '#DACCB6']),
    'al_paint_blue': pk.make_ramp(['#161E4C', '#243E7C', '#3A68AC', '#6A98C8', '#A8C8DC', '#EAF0E8']),
    'al_hawk': pk.make_ramp(['#22182A', '#4C3234', '#825038', '#B87A4C', '#E4B47C', '#FEEBC8']),
    'al_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    'al_hair': pk.make_ramp(['#140E1E', '#2E1E28', '#583828', '#8A5C3A', '#C2945E', '#EEDAB4']),
    'al_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'al_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'al_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
FINE = ('al_jade', 'al_day', 'al_fog')   # quarter steps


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def tube(pts, r0, r1, per=6):
    """A thick line through (x, row) points, tapering from radius r0 to r1: for each pixel how far along it lies (0..1), how far off its middle (-1 upper or left edge, 1 lower or right edge) and whether it is inside."""
    pts = np.array(pts, float)
    t = np.linspace(0, len(pts) - 1, (len(pts) - 1) * per + 1)
    ext = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    i = np.minimum(t.astype(int), len(pts) - 2)
    f = (t - i)[:, None]
    a, b, c, d = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
    line = 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(line, axis=0).T))])
    best, along, off = np.full((N, N), 99.0), np.zeros((N, N)), np.zeros((N, N))
    for k in range(len(line) - 1):
        (x0, y0), (x1, y1) = line[k], line[k + 1]
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        ex, ey = XX - x0 - q * dx, YY - y0 - q * dy
        s = (run[k] + q * (run[k + 1] - run[k])) / run[-1]
        r = r1 + (r0 - r1) * (1 - s) ** 0.8
        d_ = np.hypot(ex, ey) / r
        new = d_ < best
        best, along = np.where(new, d_, best), np.where(new, s * run[-1], along)
        off = np.where(new, np.where(ey * -dx + ex * dy >= 0, 1, -1) * d_, off)
    return along, off, best


# ---- the plan of each version

# horizon: the far rim's row; rim, foot: the top and bottom edge of a wall as (column, row) points; bays: a wall's own faces as (first column, tone, lean), the lit ones high and the ones turned away low;
# river: its first column and which of its rows go on which row of the panel; dusky: the column where the shade on it ends
PLAN = {
    True: dict(
        sky=[(0, 1.4), (6, 2.6), (11, 4.6)], horizon=11,
        back=dict(rim=[(20, 14), (30, 14.4), (36, 13.6), (41, 12.4)], foot=[(20, 30), (30, 31), (41, 33)]),
        right=dict(rim=[(33, 15.4), (38, 14), (42, 12.6), (50, 10.4), (63, 7)], foot=[(33, 32), (39, 36), (45, 40), (52, 42), (63, 45)],
                   bays=[(33, 3.4, 0), (34.4, 5.8, 0.4), (39.4, 3.2, 0.5), (40.4, 6.2, 0.6), (50, 4.7, 0.5), (57.4, 5.9, 0.5)]),
        spur=dict(rim=[(8, 10), (14, 11), (20, 11.6), (25, 13), (28, 15.4)], foot=[(6, 60), (14, 56), (20, 51), (25, 46), (29, 42)],
                  bays=[(0, 2.7, 0), (14.6, 3.5, -0.6), (19.4, 2.5, 0.8), (25, 4.2, 0.8)], end=[(15, 27.0), (20, 28.0), (26, 27.2), (30, 28.0), (33, 27), (36, 23), (39, 20), (44, 15), (50, 12)]),
        near=dict(rim=[(0, 5), (6, 6.4), (10, 8), (12, 10)], foot=[(0, 66), (20, 66)],
                  bays=[(-1, 1.7, 0), (4.4, 2.6, 1.2), (9.4, 3.5, 0.8)], end=[(9, 11.4), (17, 10.8), (26, 12.4), (34, 11.2), (42, 12.4), (52, 11.6), (64, 13)]),
        river=(9, [(31 + j, j) for j in range(33)]), dusky=19,
        trees=[(33, 31.8, 2.0, 1.4, 'al_pine', 1.8), (37, 32.4, 2.2, 1.6, 'al_copper', 2.4), (41, 33.6, 2.6, 2.0, 'al_pine', 2.4)],
        line=[(26, 15), (32, 17), (38, 22), (42, 26), (46, 31), (50, 38)], circle=(12, 26, 18.8, 6.6), shadow=(27, 17), leaves=[(49, 3, -24, 2.2, 4, 27), (10, 8, -4, 1.8, 10, 26), (4, 6, 3, 1.6, 26, 26)],
        look=(43, 37), hikers=(42, 55, 36), limb=[(66, 13), (62, 7), (57, 3.4), (50, 1)], oak=[(60, 1.4, 4, 2.6), (64, 5, 3, 3), (54, 0.6, 3, 1.8), (58, 6, 2.4, 1.7), (50, 2.6, 2, 1.4)], rimtrees=[(37, 12.6, 1.8, 1.4, 'al_copper', 5.0), (41, 11.4, 2.2, 1.6, 'al_pine', 4.0), (45, 10.2, 2.2, 1.7, 'al_copper', 5.2)], rimpines=[(48, 11, 7, 3.4, 7, 1.7)],
        spurtrees=[(26, 12.8, 1.7, 1.4, 'al_copper', 4.6), (22, 10.8, 2.5, 1.9, 'al_pine', 3.2), (17.6, 10.2, 2.4, 1.9, 'al_copper', 4.4), (22.4, 36.4, 2.2, 1.6, 'al_pine', 2.2), (15.6, 41.4, 2.6, 2, 'al_pine', 2.6)],
        neartrees=[(10, 6.6, 2.8, 2.4, 'al_copper', 5.0), (5, 3.8, 3.8, 3.2, 'al_copper', 5.4), (0, 5, 3, 2.4, 'al_pine', 3.0)]),
    False: dict(
        sky=[(0, 2.0), (16, 2.35), (24, 2.7), (29, 4.4)], horizon=29,
        back=dict(rim=[(20, 31), (30, 31.4), (36, 31), (41, 30.2)], foot=[(20, 42), (30, 42), (41, 44)]),
        right=dict(rim=[(33, 32.0), (38, 31), (42, 30), (50, 28.8), (56, 27.6), (63, 25)], foot=[(33, 42), (39, 45), (45, 48), (52, 50), (63, 53)],
                   bays=[(33, 3.4, 0), (34.4, 5.8, 0.4), (39.4, 3.2, 0.5), (40.4, 6.2, 0.6), (50, 4.7, 0.5), (57.4, 5.9, 0.5)]),
        spur=dict(rim=[(8, 28), (14, 28.6), (20, 29.4), (25, 30.6), (28, 32)], foot=[(6, 66), (14, 62), (20, 57), (25, 53), (29, 50)],
                  bays=[(0, 2.7, 0), (14.6, 3.5, -0.6), (19.4, 2.5, 0.8), (25, 4.2, 0.8)], end=[(31, 27.0), (35, 28.0), (39, 27.2), (41, 28.0), (44, 25), (47, 21), (51, 16), (56, 12)]),
        near=dict(rim=[(0, 21), (5, 22), (8, 24), (10, 26)], foot=[(0, 70), (20, 70)],
                  bays=[(-1, 1.7, 0), (4.4, 2.6, 1.2), (9.4, 3.5, 0.8)], end=[(24, 9.4), (30, 10.6), (37, 12.2), (45, 11.0), (52, 12.2), (58, 11.4), (64, 13)]),
        river=(9, list(zip(range(42, 64), (1, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 20, 22, 23, 24, 25, 26, 28)))), dusky=19,
        trees=[(33, 41.6, 2.0, 1.2, 'al_pine', 1.8), (37, 41.8, 2.2, 1.3, 'al_copper', 2.4), (41, 42.6, 2.6, 1.6, 'al_pine', 2.4)],
        line=[(26, 32), (32, 33.4), (38, 36.4), (42, 39), (46, 43), (50, 48)], circle=(12, 39.6, 18.8, 5), shadow=(27, 13), leaves=[(6, 28, 26, 2.0, 6, 24), (4, 25, 3, 1.6, 26, 26)],
        look=(43, 47), hikers=(42, 55, 46), limb=[(66, 27), (63, 20), (61, 14), (57, 9)], oak=[(62, 9, 3, 2.6), (59, 7, 2.6, 2), (63, 15, 2.8, 2.4), (57.6, 11, 2, 1.5), (60, 18, 2.2, 1.6), (63, 3, 3, 2.4)],
        rimtrees=[(36, 30.4, 1.8, 1.3, 'al_copper', 5.0), (40, 29.6, 2.2, 1.4, 'al_pine', 4.0)], rimpines=[],
        spurtrees=[(26, 30.6, 1.7, 1.3, 'al_copper', 4.6), (22, 28.8, 2.4, 1.6, 'al_pine', 3.2), (17.6, 28.2, 2.4, 1.6, 'al_copper', 4.4), (22, 45.6, 2.2, 1.4, 'al_pine', 2.2), (15.6, 49.2, 2.6, 1.7, 'al_pine', 2.6)],
        neartrees=[(7.4, 22, 2.4, 2.4, 'al_copper', 5.0), (3.4, 18.6, 3.6, 3.2, 'al_copper', 5.4), (-0.6, 21, 3, 2.4, 'al_pine', 3.0)]),
}

_STILL, _OVER = {}, {}


def wall(T, on, rim, foot, bays, seed, lit='al_sandstone', dim='al_canyonshade', beds=(0.10, 0.20, 0.36, 0.45, 0.62, 0.74, 0.90), lost=0.4, grain=1.3, runs=1.1):
    """A cliff of thick sandstone beds between its rim and its foot. Its bays (first column, tone, lean) take the sun or turn away from it; every bay breaks its beds off at its own height, some beds stand out
    and shade the one under them, some are lost."""
    top, low = curve(rim, XX), curve(foot, XX)
    v = np.clip((YY - top) / np.maximum(low - top, 1), 0, 1)
    wob = 1.5 * (vn(YY / 4.0, 0 * XX, 1.0, seed) - 0.5) + 0.9 * (vn(YY / 1.5, XX / 7.0, 1.0, seed + 1) - 0.5)
    tone, bay = np.full((N, N), bays[0][1]), np.zeros((N, N))
    for i, (x0, t, lean) in enumerate(bays):
        m = XX + 0.5 >= x0 + lean * 3.0 * v + wob
        tone[m], bay[m] = t, i
    step = tone + grain * (vn(XX / 3.4, YY / 2.4, 1.0, seed + 2) - 0.5)
    for j, b in enumerate(beds):
        at = b + 0.055 * (_hash(bay, j, seed + 3) - 0.5) * 2 + 0.03 * (vn(XX / 3.0, 0 * YY + j, 1.0, seed + 4) - 0.5) * 2
        d = (v - at) * np.maximum(low - top, 1)
        there = vn(XX / 5.0 + 9 * j, bay * 3.0, 1.0, seed + 5) > lost
        jut = _hash(bay, j, seed + 6)
        step = step + np.where(there & (d >= 0) & (d < 1), -1.9 - 0.8 * jut, 0) + np.where(there & (d >= -1) & (d < 0), 0.9, 0)
        step = step + np.where((d >= 1) & (d < 1 + 2.4 * jut), -0.7, 0)
    # stains: a few runs of unlike length and width under the rim
    st = (vn(XX / 1.7, 0 * YY, 1.0, seed + 8) > 0.74) & (v < 0.25 + 0.6 * vn(XX / 2.0, 0 * YY, 1.0, seed + 9)) & (v > 0.05)
    step = step - runs * st
    T.put(on, lit if max(t for _, t, _ in bays) >= 5.2 else dim, whole(step, 2))


def crown(T, cx, cy, rx, ry, ramp, base, seed, keep=None):
    """One tree's crown from the side: two or three uneven billows, lit from the upper left, ragged at the edge."""
    e = np.full((N, N), -9.0)
    for i, (dx, dy, k) in enumerate(((0, 0, 0.78), (-0.5, 0.22, 0.55), (0.5, 0.28, 0.6), (0.15, -0.42, 0.5))):
        q = 1 - np.hypot((XX - cx - dx * rx) / (rx * k), (YY - cy - dy * ry) / (ry * k))
        e = np.maximum(e, q)
    on = e + 0.55 * (_hash(XX, YY, seed) - 0.5) > 0.02
    if keep is not None:
        on &= keep
    ux, uy = (XX - cx) / rx, (YY - cy) / ry
    T.put(on, ramp, whole(np.clip(base - 1.5 * ux - 1.7 * uy + 2.0 * (vn(XX / 1.5, YY / 1.3, 1.0, seed + 1) - 0.5), 0.6, 9.4), 2))
    return on


def pine(T, x, foot, h, base, seed, half=2.0, keep=None):
    """A pine: a thin trunk that shows, and flat uneven boughs."""
    for j in range(h):
        if keep is None or (0 <= foot - j < N and keep[int(foot - j), int(np.clip(x, 0, N - 1))]):
            T.dot(x, foot - j, 'al_bark', 2.6)
    for j in range(h - int(h * 0.28)):
        t = j / max(h * 0.72 - 1, 1)
        w = half * (0.25 + 0.9 * t) * (0.55 + 0.75 * float(_hash(j // 2, seed, 3)))
        off = (float(_hash(j // 2, seed, 5)) - 0.5) * 1.6 * t
        y = int(round(foot - h + 1 + j))
        for i in range(int(np.floor(x + off - w + 0.5)), int(np.floor(x + off + w + 0.5)) + 1):
            if 0 <= i < N and 0 <= y < N and (keep is None or keep[y, i]):
                T.dot(i, y, 'al_pine', base + 1.5 * (i < x) + 1.4 * (j % 2 == 0) - 1.0 * (i > x) + 0.8 * float(_hash(i, j, seed)))


# the river, hand drawn from the bend down to our feet, far rows first: pools (g deep, G, y shallow over sandstone), bare ledges (b lit edge, B top, c out of the sun), their broken fronts (d, D),
# and water going over them (W lip, w, v). It comes over each ledge somewhere else.
RIVER = [
    '...................gGGGG...........',
    '.................GGGGGGGGG.........',
    '.................GGGGGGGGGGGG......',
    '...............bBBGGGGGGGGGGGGGG...',
    '..............BBBBBBbGGGGGGGGGGGGG.',
    '..............dDDBBBBBBWWWWbbGGGGGG',
    '............GGGDDDDddBBwwwwBBBBbGGG',
    '............GGGGGGGDDDDwwwwddBBBBbb',
    '...........GGGGGGGGGGGfffffDDDDdBBB',
    '.........bBGGGGGGGGGGGGfffGGGDDDDDd',
    '........bBBBBGGGGGGGGGGGGGGGGGGGGGG',
    '.......BBBBBBBbGGGGGGGGGGGGGGGGGGGG',
    '.......dDDBBBBBBBbGGGGGGGGGGGGGGGbb',
    '......GGGDDDdBBBBBBWWWWWWbGGGGGbBBB',
    '......GGGGGDDDDdBBBwwwwwwBBbWWbBBBd',
    '......GGGGGGGGDDDDDwwwwwwdBBwwBBddD',
    '.....GGGGGGGGGGGDDfwwwwwwfDDwwDDDDD',
    '.....GGGGGGGGGGGGfffffffffGfwwfDGGG',
    '.....GGGGGGGGGGGGGGffffffGGffffGGGG',
    '.....GGGGGGGGGGGGGGGGGGGGGGGGGGGGGG',
    '....GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG',
    '....GGGGGGGGGGGGGGGGGGGGGGGGGGbbbGG',
    '....bbGGGGGGGGGGGGGGGGGGbbbBBBBBBBb',
    '....BBBbWWWWWGGGGGbbbBBBBBBBBBBddBB',
    '....dBBBwwwwwWWWbBBBBBBBBddddDDDDdd',
    '....DDdBwwwwwwwwBBBBddddDDDDDDDDDDD',
    '....DDDDwwwwwwwwdddDDDDDGGGGGGGGGGG',
    '....GDDfwwwwwwwwfDDGGGGGGGGGGGGGGGG',
    '....GGffffffffffffGGGGGGGGGGGGGGGGG',
    '....GGGGffffffGGGGGGGGGGGGGbbBGGGGG',
    '....GGGGGGGGGGGGGGGGGGGGGbBBBBBbGGG',
    '....GGGGGGGGGGGGGGGGGGGGGdDDDDDDGGG',
    '....GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG',
]
RINK = dict(b=('al_sandstone', 6.8), B=('al_sandstone', 5.4), c=('al_canyonshade', 5.0), d=('al_sandstone', 2.4), D=('al_canyonshade', 1.4))


def river(T, P, p=0):
    """The river, coming toward us over its ledges; its left side lies in the wall's shade."""
    x0, rows = P['river']
    on = np.zeros((N, N), bool)
    for y, j in rows:
        for i, ch in enumerate(RIVER[j]):
            x = x0 + i
            if ch == '.' or not 0 <= x < N:
                continue
            on[y, x] = True
            t = j / 32.0
            dusk = max(float(ease(np.array((P['dusky'] + 0.12 * (y - 40) - x) / 5.0))), 0.9 * float(ease(np.array((13.0 - j + 0.25 * (24 - x)) / 5.0))))          # and so does its far end
            n = lambda a, b, seed: float(vn(np.array(x / a), np.array(y / b), 1.0, seed)) - 0.5  # noqa: E731
            if ch == 'G' or ch == 'g':
                up = next((k for k in range(1, 9) if j - k < 0 or RIVER[j - k][i] not in 'Ggf'), 9)          # rows of open water above: a pool pales toward its lower lip
                st = 2.7 + 0.32 * min(up, 6) + 3.4 * n(3.0 + 5 * t, 0.8, 75) + (1.5 if n(4.5, 0.7, 77) > 0.24 else 0) - 1.3 * dusk
                T.dot(x, y, 'al_jade', st + 0.35 * np.sin(2 * np.pi * (p / BEATS + 2.0 * n(5.0, 0.9, 85))))
            elif ch == 'W':
                T.dot(x, y, 'al_jade', 9.8 - 0.9 * dusk)
            elif ch == 'w':
                T.dot(x, y, 'al_jade', 8.4 + 3.2 * n(1.1, 40.0, 79) + 0.55 * np.sin(2 * np.pi * (y / 4.0 - 4 * p / BEATS + 1.4 * n(1.1, 40.0, 87))) - 1.0 * dusk)          # what falls, falls: the waves run down
            elif ch == 'f':
                T.dot(x, y, 'al_jade', 7.4 + 2.4 * n(1.6, 0.8, 81) + 0.4 * np.sin(2 * np.pi * (2 * p / BEATS + 2.0 * n(2.0, 0.8, 89))) - 1.6 * dusk)
            else:
                name, st = RINK['c' if ch in 'bB' and j < 7 else ch]
                T.dot(x, y, name, st + 1.4 * n(2.4, 1.0, 83) - (0.6 if ch in 'dD' else 1.6) * dusk)
    return on


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    T.put(YY >= 0, 'al_day', whole(sky_steps(P['sky'], YY), 4))
    # the flat top of the mountain, wooded, going off into haze
    hz = P['horizon']
    far = YY >= hz - 0.8 * vn(XX / 5.0, 0 * YY, 1.0, 5)
    T.put(far, 'al_fog', whole(1.6 + 1.2 * (vn(XX / 3.0, YY / 1.0, 1.0, 7) - 0.4), 4))
    T.put(far & (YY > hz + 0.6) & (vn(XX / 2.2, YY / 1.0, 1.0, 9) > 0.45), 'al_copper', whole(4.4 + 1.6 * (vn(XX / 1.6, YY, 1.0, 11) - 0.5), 2))
    # round the bend: a wall in haze
    B = P['back']
    on = (YY >= curve(B['rim'], XX)) & (XX > 18) & (XX < 44)
    wall(T, on, B['rim'], B['foot'], [(0, 4.4, 0), (27, 5.4, 0.3), (31, 4.3, 0.3), (33, 5.6, 0.5)], 21, beds=(0.16, 0.4, 0.66))
    # the sunny wall on the right
    R = P['right']
    edge = XX >= 35 + 1.0 * (vn(YY / 2.0, 0 * XX, 1.0, 3) - 0.5)
    on = (YY >= curve(R['rim'], XX)) & edge
    wall(T, on, R['rim'], R['foot'], R['bays'], 31, lost=0.5, runs=0.7)
    # the left wall's shadow lies over the bottom of the gorge and up the far wall's foot
    low = (YY > np.interp(XX, *zip(*P['line'])) + 1.6 * (vn(XX / 2.6, 0 * YY, 1.0, 23) - 0.5)) & (YY > P['horizon'] + 2)
    dark = low & (T.name == T.index('al_sandstone'))
    T.put(dark, 'al_canyonshade', whole(3.1 + 0.42 * (T.step - 5.4), 2))
    # its foot: a slope of trees and fallen blocks down to the water
    walls = (YY > P['horizon']) & ((T.name == T.index('al_sandstone')) | dark)
    slope = (YY >= curve(R['foot'], XX) - 3.4 + 3.0 * (vn(XX / 2.6, 0 * YY, 1.0, 15) - 0.5)) & (XX > 32)
    T.put(slope, 'al_canyonshade', whole(2.0 + 1.4 * (vn(XX / 1.8, YY / 1.4, 1.0, 17) - 0.5), 2))
    T.put((YY >= 40 if art else YY >= 50) & (XX < 18), 'al_canyonshade', 1.6)
    wet = river(T, P)
    before = T.copy()
    for i, c in enumerate(P['trees']):
        crown(T, *c, 200 + i * 3)
    for i, c in enumerate(P['rimtrees']):
        crown(T, *c, 300 + i * 3)
    for c in P['rimpines']:
        pine(T, *c)
    # the shaded spur the canyon bends behind
    S = P['spur']
    spur = (YY >= curve(S['rim'], XX)) & (XX <= np.interp(YY, *zip(*S['end'])) + 1.0 * (vn(YY / 1.6, 0 * XX, 1.0, 13) - 0.5)) & (YY < S['end'][-1][0])
    wall(T, spur, S['rim'], S['foot'], S['bays'], 41, beds=(0.09, 0.27, 0.40, 0.66, 0.85), lost=0.36, grain=1.4, runs=0.4)
    for i, c in enumerate(P['spurtrees']):
        spur |= crown(T, *c, 400 + i * 3)
    # the near buttress on the left, in shade
    Q = P['near']
    near = (YY >= curve(Q['rim'], XX)) & (XX <= np.interp(YY, *zip(*Q['end'])) + 1.6 * (vn(YY / 2.2, 0 * XX, 1.0, 19) - 0.5))
    wall(T, near, Q['rim'], Q['foot'], Q['bays'], 51, beds=(0.07, 0.19, 0.36, 0.44, 0.63, 0.82), lost=0.36, grain=1.5, runs=0.4)
    for i, c in enumerate(P['neartrees']):
        near |= crown(T, *c, 500 + i * 3)
    _OVER[art] = spur | near | (T.step != before.step) | (T.name != before.name)
    _STILL[art] = (T, spur, near, walls & (T.isa('al_sandstone', 'al_canyonshade')) & ~slope & ~wet & ~spur & ~near)
    return _STILL[art]


def painted(art):
    """What stands in front of the river: trees on its banks, the spur, the buttress."""
    still(art)
    return _OVER[art]


def overlook(T, P):
    """The rim we look past: a paved corner behind a low stone wall, and the sunny cliff that drops from it."""
    x0, y0 = P['look']
    edge = x0 + np.interp(YY - y0, [0, 3, 6, 11, 18, 27], [0.6, 0, 1.6, 0.8, 2.0, -1.0]) + 1.4 * (vn(YY / 2.2, 0 * XX, 1.0, 61) - 0.5)
    on = (YY >= y0) & (XX >= edge)
    wall(T, on, [(x0, y0), (63, y0)], [(x0, y0 + 40), (63, y0 + 40)], [(0, 7.2, 0), (x0 + 4, 6.0, 1.0), (x0 + 14, 6.6, -1.4)], 73, beds=(0.07, 0.20, 0.27, 0.44, 0.58), lost=0.46, grain=0.7)
    T.put(on & (YY <= y0 + 0), 'al_sandstone', whole(8.0 + 1.0 * (vn(XX / 3.0, YY, 1.0, 65) - 0.5), 2))
    T.put(on & (YY == y0 + 1), 'al_sandstone', whole(6.6 + 1.0 * (vn(XX / 2.0, YY, 1.0, 66) - 0.5), 2))
    return on


def lowwall(T, P):
    """The low wall of field stones along the edge, about 0.6 m high: uneven flat stones on top in the light, two rough courses under them."""
    x0, y0 = P['look']
    top, x = [], x0
    while x < 64:                                                             # the top: slabs of unlike length, one here and there a little higher
        n = 3 + int(4 * float(_hash(x, 2, 67)))
        top += [(q, n, x) for q in range(x, x + n)]
        x += n
    for x, n, first in top:
        if x > 63:
            break
        h = 6 if float(_hash(first, 3, 67)) > 0.62 and first > x0 else 5
        for y in range(y0 - h, y0):
            j = y - (y0 - 5)
            if j <= 0:
                T.dot(x, y, 'al_limestone', 7.4 + 0.9 * float(_hash(first, 5, 68)) - 1.2 * (j == 0 and h == 6))
                continue
            course = (j - 1) // 2
            k = x + 2 * course + int(2 * float(_hash(course, 7, 67)))
            block = k // (4 + course)
            joint = k % (4 + course) == 0
            T.dot(x, y, 'al_limestone' if float(_hash(block, course, 70)) > 0.34 else 'al_sandstone', 4.8 + 1.4 * (float(_hash(block, course, 69)) - 0.5) - 1.3 * joint - 0.9 * ((j - 1) % 2))


# ---- the hikers, from the wall's top up: one points, the other has binoculars

A_HEAD = ['...hhhh..',
          '..hhhhhh.',
          '..ssshhhh',
          '..sesShhh',
          '..sssShh.',
          '...sSS...']
A_BODY = {'rest': ['.......bbBBoo.',
                   '......bbbBBooO',
                   '......babBBooO',
                   '......babBBooO',
                   '.....aabbBBooO',
                   '....faabbBBoO.',
                   '.......bbBB...'],
          'out': ['.......bbBBoo.',
                  '...aaabbbBBooO',
                  '.faaaabbbBBooO',
                  'ff.....bbBBooO',
                  '.......bbBBooO',
                  '.......bbBBoO.',
                  '.......bbBB...'],
          'down': ['.......bbBBoo.',
                   '.....abbbBBooO',
                   '...aaabbbBBooO',
                   '..aaa..bbBBooO',
                   'ffa....bbBBooO',
                   '.f.....bbBBoO.',
                   '.......bbBB...']}
B_HEAD = {'look': ['...cccc..',
                   '..Cccccc.',
                   '..ssshhh.',
                   'ggGsShh..',
                   'gGfsSh...',
                   '.rrsSS...'],
          'rest': ['...cccc..',
                   '..Cccccc.',
                   '..ssshhh.',
                   '..sesShh.',
                   '..sssSh..',
                   '...sSS...']}
B_BODY = {'look': ['.rrrrRpp.',
                   '..rrrRppP',
                   '...rrRppP',
                   '...rrRppP',
                   '...rrRpP.',
                   '...rrRR..'],
          'rest': ['...rrRpp.',
                   '..rrrRppP',
                   '.rrgGRppP',
                   '.rfgGRppP',
                   '..rrrRpP.',
                   '...rrRR..']}
INK_A = dict(h=('al_hair', 0.8), s=('al_skin', 3.6), S=('al_skin', 2.2), e=('al_hair', 0.0), f=('al_skin', 4.4), b=('al_paint_blue', 5.6), a=('al_paint_blue', 6.4), B=('al_paint_blue', 3.8), o=('al_cloth_yellow', 5.6), O=('al_cloth_yellow', 3.8))
INK_B = dict(c=('al_cloth_teal', 5.4), C=('al_cloth_teal', 7.0), h=('al_hair', 3.6), s=('al_skin', 7.2), S=('al_skin', 5.8), e=('al_hair', 0.4), f=('al_skin', 6.6), g=('al_iron', 1.2), G=('al_iron', 3.4), r=('al_cloth_red', 5.8), R=('al_cloth_red', 4.0),
             p=('al_pine', 4.0), P=('al_pine', 2.4))


def hikers(T, P, p):
    """What they do hangs on the bird: at rest while it is behind the rock, an arm out when it comes round the bend, lower as it passes underneath, the glasses up all the while."""
    a, b, foot = P['hikers']
    q = (p - FIRST) % BEATS                                                      # poses since it came into view
    arm = 'out' if 3 <= q < 9 else 'down' if 8 <= q < 19 else 'rest'
    eyes = 'look' if 4 <= q < 20 else 'rest'
    T.sprite(B_BODY[eyes], b, foot - 5, INK_B)
    T.sprite(B_HEAD[eyes], b, foot - 11, INK_B)
    T.sprite(A_BODY[arm], a - 4, foot - 5, INK_A)
    T.sprite(A_HEAD, a + 1, foot - 11, INK_A)


# ---- the hawk

# A red-tailed hawk seen from above and behind the light, eleven headings along its circle from first sight round the bend (small, coming out to the right) to the buttress (large, going away to the left):
# the lit front half of each bent wing (L), the dark flight feathers (d), its back (b), pale head (h), rufous tail (r) and its dark band (t). Drawn one by one from its true proportions, never turned by rule.
HAWK = [
    ['..dd', '..dL', 'rbL.', '.bh.', 'dL..', 'd...'],
    ['.....d', '...ddL', '.rbdL.', '..bLh.', '.dL...', 'dd....'],
    ['......dd', '...r.dL.', '...bbL..', '.ddLLh..', 'ddL.....'],
    ['.......dd', '...rrddL.', '..dbbLL..', 'ddLLLh...', '.L.......'],
    ['....rt....', '....rr.ddd', 'ddddbbddL.', '.LLLbbLL..', '.....h....'],
    ['.....rrt....', 'dddd..rr....', '.LLddbbddddd', '..LLLbbLLLL.', '.....hh.....'],
    ['dd...........', 'dddd...rrt...', '.LLddd.rr....', '..LLLdbbddd..', '.....LbbLdddd', '.....hh.LLLL.'],
    ['dd..........', 'dddd........', 'LLddd..rrt..', '.LLLddbrrr..', '...LLbbbd...', '....hbbLddd.', '....h..LLddd', '........LLd.'],
    ['dd.........', 'ddd........', 'LLdd.......', 'LLddd...rt.', '.LLLddbrrrt', '...Lbbbbrr.', '..hhbbbdd..', '..h..LLddd.', '......LLddd', '.......LLdd', '.........d.'],
    ['.dd......', '.ddd.....', '.Lddd....', '.LLddd...', '..LLdd...', '..LLddbrt', '.hbbbbrrt', 'hhbbbbrr.', '...LLdd..', '...LLddd.', '....LLddd', '.....LLdd', '.......d.'],
    ['.....dd..', '....ddd..', '...LLdd..', '..LLddd..', '..LLdd...', '.hhLLd...', '.hbbbb...', '..LbbbrrT', '.LLdd.rrt', 'LLddd..t.', '.Lddd....', '..dd.....'],
]
HINK = dict(L=('al_hawk', 8.4), d=('al_hawk', 3.8), b=('al_hawk', 5.6), h=('al_hawk', 9.6), r=('al_rust', 6.6), t=('al_hawk', 1.0), T=('al_hawk', 1.0))
FIRST, SEEN = 19, 21                              # the pose at which it comes into view, and how many poses it stays


def flight(p):
    """Its place on its circle at pose p, in degrees: 0 on the right, 90 where it is nearest to us. Out of sight it flies the rest of the same circle."""
    q = (p - FIRST) % BEATS
    return -56 + 172 * q / SEEN if q <= SEEN else 116 + 188 * (q - SEEN) / (BEATS - SEEN)


def hawk(P, p):
    """The hawk's own painting at pose p and where it is; None while it is on the hidden half of the circle."""
    a = flight(p)
    if a > 125:
        return None
    cx, cy, rx, ry = P['circle']
    x, y = cx + rx * np.cos(np.radians(a)), cy + ry * np.sin(np.radians(a))
    i = int(np.clip(round((a + 52) / 13.5), 0, 9)) if a < 97 else 10
    rows = HAWK[i]
    at = [(c, r) for r, q in enumerate(rows) for c, ch in enumerate(q) if ch == 'b']
    x0 = int(round(x - np.mean([c for c, _ in at])))
    foot = int(round(y - np.mean([r for _, r in at]))) + len(rows) - 1
    return rows, x0, foot, a


def cast(T, P, bird, on):
    """Its shadow, sliding over the sunny cliff under the overlook, up and right of it in the picture's depth: the same wings, a little flattened, the rock two steps down."""
    rows, x0, foot, a = bird
    m = np.zeros((N, N), bool)
    for r, q in enumerate(rows):
        for c, ch in enumerate(q):
            x, y = x0 + c + P['shadow'][0], foot - (len(rows) - 1 - r) + P['shadow'][1]
            if ch != '.' and 0 <= x < N and 0 <= y < N:
                m[y, x] = True
    T.step[m & on] = 3.7 + 0.12 * (T.step[m & on] - 6)


# ---- leaves

LEAF = [[(0, 0, 6.6), (1, 0, 5.0)], [(0, 0, 6.6), (0, 1, 4.6)], [(0, 0, 5.4), (1, 0, 6.8), (1, 1, 4.4)], [(0, 1, 6.8), (1, 0, 5.0)]]


def leaves(T, P, p):
    """A few copper leaves let go one after another and rock down past us; each is off the panel before it lets go again."""
    for i, (x, y, dx, rock, start, last) in enumerate(P['leaves']):
        q = (p - start) % BEATS
        if q >= last:
            continue
        t = q / last
        row = y + (66 - y) * (0.75 * t + 0.25 * t * t)
        col = x + dx * t + rock * np.sin(2 * np.pi * (2.2 * t + i * 0.3))
        for ex, ey, st in LEAF[(q // 2 + i) % 4]:
            T.dot(np.floor(col) + ex, np.floor(row) + ey, 'al_copper', st)


def scene(p, art):
    P = PLAN[art]
    back, spur, near, hazy = still(art)
    im = np.zeros((N, N, 3))
    back = back.copy()
    here = river(back, P, p) & ~painted(art)
    old = still(art)[0]
    back.step[~here], back.name[~here] = old.step[~here], old.name[~here]
    back.lay(im)
    thick = np.where(hazy, np.interp(XX, [28, 38, 50, 63], [0.34, 0.24, 0.16, 0.10]), 0)[..., None]          # the far walls stand in the morning's haze
    im = im * (1 - thick) + colours('al_fog', np.full((N, N), 5.4)) * thick
    T = Tones()
    bird = hawk(P, p)
    rock = overlook(T, P)
    if bird:
        cast(T, P, bird, rock)
        B = Tones()
        B.sprite(bird[0], bird[1], bird[2], HINK)
        B.step[near | (spur & (bird[3] < 20))] = -1                            # behind the spur while it comes round the bend, behind the buttress when it leaves
        B.name[B.step < 0] = -1
        B.lay(im)
    limb(T, P)
    hikers(T, P, p)
    lowwall(T, P)
    leaves(T, P, p)
    T.lay(im)
    return im


def limb(T, P):
    """A limb of the copper oak beside us, reaching in from the right."""
    along, off, best = tube(P['limb'], 1.5, 0.5)
    T.put(best <= 1, 'al_bark', whole(3.4 - 1.4 * off, 2))
    for i, c in enumerate(P['oak']):
        crown(T, *c, 'al_copper', 4.6 + 0.5 * (i % 3), 600 + 3 * i)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'morning')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('al_day', i / 10))) for t in TEXT for i in range(18, 101)) >= 4.55
    skies = {'day': [(y, pk.shade('al_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
