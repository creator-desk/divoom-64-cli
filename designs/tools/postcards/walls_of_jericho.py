"""walls-of-jericho: a hiker rests by a clear pool inside a bowl of mossy limestone walls, one boot off, while a cave salamander creeps over a wet stone; the Walls of Jericho, on the Alabama and Tennessee line, on a 64x64 LED panel.

The picture. We stand low inside the bowl, close to the water. Beds of grey-green limestone, each worn back under the one above, bend round us, wet and grown over with moss and ferns. The late November sun comes over the rim in
one slant and lights the upper left wall; a few beeches up there are gold and russet. A creek comes out of a low, lopsided hollow in the rock and drops in three unequal steps into a blue pool, whose right end lies behind a
boulder. On that boulder sits the hiker, a boot in both hands and a sock in the air, the pack beside them. On the stone at our feet is the salamander.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A leaf comes down past the wall and lands on the pool, two flat rings run out, and the leaf goes once round with the eddy and out between the two
stones in front of us. When it has landed the hiker leans back on one hand and looks up at the sun on the wall, then turns back to the boot. The salamander walks to the end of its stone, turns, goes back into its crack and
comes out again.

How the loop closes. The leaf that leaves at the bottom edge does not come back: the next one lets go from the rim, a different leaf of the same kind, and it is off the panel for the last three poses. The salamander walks one closed
round, always forward, part of it hidden in the crack (`WAY`). The falling water, the light on the pebbles, the mist and the three small leaves in the slack water run whole turns.

The face. The rim is raised so that the clock and date stand on one plain, shaded wall; the sun keeps to the upper left corner, the fall is six rows shorter, and nothing changes above row 28 between columns 10 and 54.

The place, from written sources. Turkey Creek has cut a large bowl into the limestone, with sheer walls of about 200 feet (61 m); beeches, maples, oaks and hickories grow round it; at the falls the water goes into a cave and
comes out of another one below. The name is only a name: there is nothing built here, and the rock is drawn in natural beds. This view, the hollow and the stones are invented.

Scale. The hiker is about 14 px a metre: 17 rows from hair to sole, sitting. The fall is about 2.6 px a metre, 21 rows = 8 m. The wall at that distance would be about 160 rows high: it is drawn about a fifth of that, so that the
rim and its sun can be seen. The salamander, 0.15 m long, is 17 px, and its stone about 0.25 m across: they lie less than a metre from us. A leaf is drawn two or three pixels wide, far over its size.

From the opener (eastern_shore_sunset.py): the al_* ramps, the light text pair, `Tones`, `poly` and the small helpers; the beeches are `crown` from little_river_canyon.py. New here: the ramps `al_limesun` (limestone in the sun),
`al_springfall`, `al_pebble`, `al_cloth_rose` and `al_leather`; `near` and `wall` (beds that bend round us), `fern`, `frond`, `hollow`, `FALL` and `fall`, `pool`, `mist`, `rings`, `boulder`, the hiker, `stone`, `way` and `salamander`
(a body that follows a path).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'walls-of-jericho'
FRAMES, SPEED = 48, 200
META = {"title": "Walls of Jericho", "category": "nature",
        "description": "Late November at the Walls of Jericho, Alabama: a creek steps out of a dark hollow into a clear pool under mossy limestone walls, a hiker rests on a boulder with one boot off, "
                       "a cave salamander creeps over a wet stone. #alabama #waterfall #pixelart"}
# the series' light text pair: here the clock stands on rock in shade
TEXT = ('#FFF6E8', '#FFD98C')

pk.register_ramps({
    'al_day': pk.make_ramp(['#3E6C9E', '#6C9CC4', '#98BED6', '#C2D6D8', '#EAE0C6', '#FFF2D6']),
    'al_pool': pk.make_ramp(['#0C2848', '#144C70', '#247C98', '#5CAEB4', '#A8D8CC', '#ECF8E6']),
    'al_limestone': pk.make_ramp(['#1E2E3A', '#3E5052', '#68786C', '#98A28A', '#C8C8A8', '#F0EACC']),
    'al_moss': pk.make_ramp(['#142C2C', '#285038', '#4C7A3A', '#86A448', '#C2CC70', '#F0F0B4']),
    'al_fern': pk.make_ramp(['#183038', '#2C5640', '#568442', '#94AC4C', '#D2D06C', '#FFF2AC']),
    'al_pine': pk.make_ramp(['#102632', '#1C4244', '#32664C', '#648C52', '#A8B46A', '#E8E0A4']),
    'al_copper': pk.make_ramp(['#321A32', '#642E34', '#A04C2C', '#CE7634', '#F0A85A', '#FFDCA0']),
    'al_gold': pk.make_ramp(['#46283A', '#865030', '#C48428', '#F0B438', '#FFD974', '#FFF4C2']),
    'al_bark': pk.make_ramp(['#1E1836', '#3A2A4A', '#64465A', '#986458', '#DC965C', '#FFD088']),
    'al_iron': pk.make_ramp(['#10122A', '#24263E', '#424458', '#6A6A74', '#A09A94', '#DACCB6']),
    'al_canvas': pk.make_ramp(['#4A4668', '#807A92', '#B8AAA8', '#E2D0B8', '#FAEBCE', '#FFFAE8']),
    'al_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'al_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'al_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    'al_hair': pk.make_ramp(['#140E1E', '#2E1E28', '#583828', '#8A5C3A', '#C2945E', '#EEDAB4']),
    'al_spark': pk.make_ramp(['#401832', '#90302E', '#DC5C2C', '#FF9C3C', '#FFD878', '#FFFADC']),
    'al_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    # the hiker's boots
    'al_leather': pk.make_ramp(['#2A1A24', '#54322C', '#8A5632', '#BA8048', '#E2B47C', '#F8E0B8']),
    'al_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    # the walls where the late sun reaches them: grey-green in the joints, honey and cream in the light
    'al_limesun': pk.make_ramp(['#2E4048', '#5E6656', '#9A8A5E', '#CFB67C', '#EFDDA8', '#FFF4D0']),
    # the creek as it falls in green shade
    'al_springfall': pk.make_ramp(['#1E4650', '#3F7278', '#6FA09E', '#A6CBBE', '#D6E9D8', '#F6FAEA']),
    # pebbles under clear water: slate, olive, buff
    'al_pebble': pk.make_ramp(['#173C50', '#2C5C62', '#567E70', '#8CA27E', '#C4C49A', '#EFE8C4']),
    # the hiker's jacket
    'al_cloth_rose': pk.make_ramp(['#3C1238', '#7E1F52', '#C23A6E', '#EC6C8E', '#FBA8B0', '#FFE0DC']),
})
FINE = ('al_pool', 'al_day', 'al_springfall', 'al_pebble', 'al_limestone')   # quarter steps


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


# ---- the plan of each version: rows and columns on the panel

# eye: the row of our eyes; far: the column where the bowl's wall is farthest; rim: how many rows the rim stands above our eyes there; fall: the first column of the fall and the row where the creek leaves the hollow;
# sun: the lower edge of the sunlight on the wall as (column, row) points; beds: the wall's beds from the top, each (its lower edge in rows above our eyes, how far it stands out, tone);
# drop: the falling leaf's way as (pose, column, row) points
PLAN = {
    True: dict(eye=41, far=25, rim=33, fall=(16, 25), sun=[(-1, 22), (8, 19.6), (14, 17.6), (20, 15.2), (27, 12.4), (33, 10.4), (40, 7.4), (46, 4), (52, 0), (64, -8)],
               beds=[(30.4, 0.9, 0.5), (28.8, 0.3, -0.6), (25.0, 1.3, 0.4), (23.6, 0.5, -0.5), (19.0, 1.5, 0.3), (17.4, 0.3, -0.6), (12.8, 1.3, 0.2), (9.2, 0.6, 0.5), (5.0, 1.2, -0.1), (2.2, 0.4, 0.3), (-9, 0, -0.5)],
               trees=[(9, 1.6, 3.0, 2.8, 'al_gold', 5.0), (14, 1.2, 2.8, 2.6, 'al_copper', 5.4), (19, 0.4, 2.0, 1.8, 'al_gold', 4.4), (31, 0.8, 2.6, 2.4, 'al_copper', 5.0), (35, 1.8, 3.0, 2.8, 'al_gold', 5.0), (40, 1.4, 2.6, 2.4, 'al_copper', 4.4), (24, 0.2, 1.4, 1.2, 'al_pine', 3.6)],
               drop=[(0, 41, 4), (2, 43, 9), (4, 38, 14), (6, 40, 20), (8, 34, 27), (10, 36, 34), (12, 31, 42), (13, 30, 49)]),
    False: dict(eye=45, far=25, rim=43.4, fall=(16, 32), sun=[(-1, 32), (6, 21), (12, 11), (18, 2), (22, -3), (64, -8)],
                beds=[(41, 0.4, 0.4), (37, 1.0, 0.3), (35, 0.3, -0.5), (30, 1.2, 0.3), (28, 0.4, -0.5), (23, 1.2, 0.2), (18.0, 0.9, 0.0), (15.8, 0.3, -0.6), (11.4, 1.2, 0.2), (8.4, 0.6, 0.5), (4.8, 1.2, -0.1), (2.0, 0.4, 0.3), (-9, 0, -0.5)],
                trees=[(13, 0.5, 2.8, 1.6, 'al_gold', 5.0), (18, 0.3, 2.6, 1.5, 'al_copper', 5.4), (24, 0.2, 2.2, 1.2, 'al_gold', 4.4), (31, 0.3, 2.8, 1.5, 'al_copper', 5.0), (36, 0.4, 2.6, 1.4, 'al_gold', 5.0)],
                drop=[(0, 6, -2), (2, 4, 7), (4, 7, 17), (6, 5, 24), (8, 9, 31), (10, 15, 38), (12, 26, 45), (13, 30, 51)]),
}
LAND, OUT = 13, 28                     # the poses at which the leaf touches the water and at which it goes out past us


def near(P):
    """How many times nearer than its farthest part the bowl's wall is, column by column: it comes round us on both sides."""
    d = XX - P['far']
    return 1 + np.where(d < 0, 0.5 * (np.abs(d) / 26.0) ** 1.7, 0.75 * (np.abs(d) / 38.0) ** 1.7)


def crown(T, cx, cy, rx, ry, ramp, base, seed):
    """One beech on the rim: two or three uneven billows, lit from the upper right, ragged at the edge."""
    e = np.full((N, N), -9.0)
    for dx, dy, k in ((0, 0, 0.78), (-0.5, 0.22, 0.55), (0.5, 0.28, 0.6), (0.15, -0.42, 0.5)):
        e = np.maximum(e, 1 - np.hypot((XX - cx - dx * rx) / (rx * k), (YY - cy - dy * ry) / (ry * k)))
    on = e + 0.55 * (_hash(XX, YY, seed) - 0.5) > 0.02
    ux, uy = (XX - cx) / rx, (YY - cy) / ry
    T.put(on, ramp, whole(np.clip(base + 1.2 * ux - 1.7 * uy + 2.0 * (vn(XX / 1.5, YY / 1.3, 1.0, seed + 1) - 0.5), 0.6, 9.4), 2))


def wall(T, P, art):
    """The bowl: level beds of limestone, each worn back under the one above, bending round us; honey where the sun still reaches, grey-green and wet below."""
    g = near(P)
    u = (P['eye'] - YY) / g                                             # rows above our eyes, as they would be at the far side
    A = np.cumsum(1.0 / g, axis=1)                                      # the way along the wall
    on = u <= P['rim'] + 0.8 * (vn(A, 0 * A, 3.0, 5) - 0.5)
    on &= u > -3.2
    lit = YY < curve(P['sun'], XX) + 1.6 * (vn(A, 0 * A, 3.4, 61) - 0.5) + 0.8 * (vn(A, 0 * A, 1.4, 62) - 0.5)
    tone, dark, top, moss = np.zeros((N, N)), np.zeros((N, N)), np.full((N, N), 99.0), np.zeros((N, N), bool)
    for i, (foot, out, tn) in enumerate(P['beds']):
        low = foot + 1.9 * (vn(A, 0 * A, 8.0, 11 + i) - 0.5) + 0.7 * (vn(A, 0 * A, 2.2, 21 + i) - 0.5)
        reach = out * np.clip(2.2 * vn(A, 0 * A, 6.0, 31 + i) - 0.35, 0, 1.6)      # where a bed has broken off, it throws no shade
        bed = (u <= top) & (u > low)
        w = 5.0 + 2.6 * (i % 3)
        block = np.floor((A + 0.4 * (u - low)) / w + 0.37 * i)
        tone = np.where(bed, tn + 1.1 * (_hash(block, 0 * block + i, 5) - 0.5) + 0.9 * (vn(A, u * 1.5, 3.0, 41 + i) - 0.5), tone)
        joint = ((A + 0.4 * (u - low)) / w + 0.37 * i) % 1.0 * w * g < 1.0
        tone = np.where(bed & joint & (_hash(block, 0 * block + i, 6) > 0.4), tone - 0.9, tone)          # an upright joint here and there
        tone = np.where(bed & ((u - low) * g < 1.0) & (reach > 0.45), tone + 1.0, tone)          # its lip
        under = (u <= low) & ((low - u) * g < 0.4 + 1.9 * reach) & (reach > 0.3)               # and the shade under it
        dark = np.where(bed, 0, dark)
        dark = np.where(under, 1.0, dark)
        moss |= bed & ((u - low) * g < 1.0 + 1.6 * vn(A, 0 * A, 1.3, 71 + i)) & (vn(A, 0 * A, 4.0, 81 + i) > 0.55) & (reach > 0.3)
        top = low
    cool = np.interp(u, [-3, 2, 9, 16, 30, 44], [3.3, 3.2, 2.7, 2.4, 2.4, 2.2]) + 0.85 * tone - 1.5 * dark
    if not art:                                                       # behind the clock the wall is one plain, shaded face
        q = np.clip(np.minimum(np.minimum(XX - 9, 55 - XX) / 3.0, (29 - YY) / 4.0), 0, 1)
        cool = cool * (1 - q) + np.clip(2.15 + 0.10 * (YY - 14) / 7 + 0.42 * tone - 0.55 * dark + 0.5 * (vn(A, u, 9.0, 91) - 0.5), 1.2, 2.85) * q
        moss &= q < 0.5
    T.put(on, 'al_limestone', whole(cool, 4))
    T.put(on & moss & ~lit, 'al_moss', whole(3.0 + 1.0 * tone + 1.2 * (vn(XX, YY, 1.4, 95) - 0.5), 2))
    T.put(on & lit, 'al_limesun', whole(4.3 + 1.9 * tone - 3.4 * dark, 2))
    T.put(on & lit & moss, 'al_moss', whole(5.4 + 1.0 * tone, 2))
    soft = on & ~lit & (vn(A, u * 1.7, 4.2, 97) > np.interp(u, [-3, 4, 14, 26], [0.50, 0.58, 0.68, 0.8]))
    if not art:
        soft &= vn(A, u, 2.0, 99) > 1.4 * q
    T.put(soft & (dark < 0.5), 'al_moss', whole(2.5 + 0.9 * tone + 1.0 * (vn(XX, YY, 1.6, 98) - 0.5), 2))
    # where water seeps: a few dark streaks of unlike length
    for x, n, k in ((6, 9, 0), (7, 5, 1), (38, 8, 0), (39, 5, 2), (55, 7, 3), (12, 4, 2)):
        y0 = P['eye'] - (13 if art else 12) + k
        for y in range(y0, y0 + n):
            if on[y, x]:
                T.step[y, x] = max(0.8, T.step[y, x] - 0.9)
    return on, lit


def fern(T, x, y, long, lean, base=2.4):
    """A fern that hangs from a ledge: fronds of unlike length side by side from one root line, all falling the same way, dark where they start and pale at the tip."""
    for i, n in enumerate(long):
        for j in range(n):
            t = j / max(n - 1, 1)
            T.dot(x + i + lean * (j / 4.0) ** 1.5, y + j, 'al_fern', base + (2.4 if n > 3 else 1.6) * t + 0.8 * (i % 2))


# the first column and row, how long each frond is, and which way they fall
FERNS = {True: [(34, 21, (2, 4, 6, 3, 5, 2), 1.0), (41, 27, (3, 5, 2, 4), 0.6), (6, 27, (2, 5, 3, 6, 4, 2), -0.6), (56, 22, (2, 4, 3, 7, 5, 6, 3, 4), -0.8), (0, 35, (5, 3, 4, 2), 0.6)],
         False: [(34, 29, (2, 3, 5, 3, 4, 2), 1.0), (42, 33, (3, 5, 2, 4), 0.6), (6, 34, (2, 5, 3, 5, 4, 2), -0.6), (57, 28, (3, 5, 4, 6, 3, 5, 4), -0.8), (0, 40, (5, 3, 4, 2), 0.6)]}


def frond(T, pts, base):
    """One near frond: an arching stem with short leaflets under it, wide in the middle and narrow at the tip."""
    (x0, y0), (x1, y1), (x2, y2) = pts
    n = int(np.hypot(x2 - x0, y2 - y0) * 1.6)
    for i in range(n + 1):
        t = i / n
        x, y = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * x1 + t * t * x2, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * y1 + t * t * y2
        for j in range(int(round(0.4 + 2.6 * np.sin(np.pi * min(1, 0.15 + 0.85 * t)))), 0, -1):
            T.dot(x - 0.3 * j, y + j, 'al_fern', base - 0.9 * j + 1.0 * (i % 3 == 0))
        T.dot(x, y, 'al_fern', base + 1.8)


def near_fern(T):
    """A fern at our right hand, in front of the boulder's foot."""
    for pts, base in ((((62, 66), (60, 57), (66, 54)), 2.6), (((61, 66), (55, 55), (47, 60)), 3.0), (((62, 67), (59, 54), (53, 56)), 3.8), (((60, 68), (55, 61), (49, 66)), 4.2), (((63, 68), (62, 59), (58, 60)), 4.6)):
        frond(T, pts, base)


def hollow(T, P):
    """The hollow the creek comes out of: low, wide and lopsided, under a broken roof of rock, its floor climbing to the left."""
    x, y = P['fall']
    m = poly([(x - 4, y + 1.4), (x - 3.4, y - 0.6), (x - 0.6, y - 2.2), (x + 2.6, y - 4.6), (x + 8, y - 5.6), (x + 14, y - 5.2), (x + 15.4, y - 2.6), (x + 13, y - 0.6), (x + 12, y + 1.6), (x, y + 1.8)])
    T.put(m, 'al_limestone', whole(0.4 + 1.2 * vn(XX, YY, 2.6, 201) + 0.10 * (YY - y + 4), 4))
    # the thick bed that roofs it, broken off in two places
    for a, b, n, st in ((-2, -3, 4, 3.6), (1, -5, 3, 4.6), (4, -6, 6, 4.0), (9, -7, 4, 5.0), (13, -6, 4, 3.8)):
        for q in range(n):
            T.dot(x + a + q, y + b, 'al_limestone', st + 0.8 * float(_hash(q, a, 9)))
            T.dot(x + a + q, y + b + 1, 'al_limestone', st - 1.8)
    # a fallen slab in it, and the wet floor
    for i, (a, b, n, st) in enumerate(((9, 0, 5, 2.8), (9, 1, 5, 1.8), (10, -1, 3, 3.6), (-5, 1, 4, 2.6))):
        for q in range(n):
            T.dot(x + a + q, y + b, 'al_limestone', st + 0.5 * float(_hash(q, i, 7)))


# the creek from the hollow's lip to the pool, drawn by hand: W a bright lip, w falling water, v the same in shade, f foam, r wet rock between, b its lit edge
FALL = {
    True: ['......uuuuuuuu........',
           '...uuuuuuuuuu.........',
           '..WWWWWWWrr...........',
           '.WwwwwwwwWr...........',
           '.vwwwwwwwwr...........',
           '.vwwwwwwwvr...........',
           '..vwwwwwwvr...........',
           '..vwwwwwwvr...........',
           '..rwwwwwwwr...........',
           '..rwwwwwwwrr..........',
           '..rvwwwwwvrbbb........',
           '.bbfwffwfffffbbbb.....',
           '.BBbbrrWWWWWWWWrr.....',
           '.BBBBBrrvwwwwwwwr.....',
           '..BbbBrrvwwwwwwvr.....',
           '..bBBBBrrwwwwwwvrbb...',
           '.bBBBbbbbffwffffffbbb.',
           'bBBBBBBBBBrrWWWWWWWWr.',
           'BBBBBBBbbBBrrwwwwwwwwr',
           '.BBBBBBBBBrrrvwwwwwwwr',
           '..BBBBBrBBBrrvwwwwwwwr',
           '.bbBBrBBBBrrrvwwwwwwvr',
           '.BBBrBBBrrrrrffwwffwff',
           '..........fffffffffff.'],
    False: ['......uuuuuuuu........',
            '...uuuuuuuuuu.........',
            '..WWWWWWWrr...........',
            '.WwwwwwwwWr...........',
            '.vwwwwwwwwr...........',
            '..vwwwwwwvrr..........',
            '..rvwwwwwvrbbb........',
            '.bbfwffwfffffbbbb.....',
            '.BBbbrrWWWWWWWWrr.....',
            '.BBBBBrrvwwwwwwwr.....',
            '..bbBBrrvwwwwwwvrbb...',
            '.bBBBbbbbffwffffffbbb.',
            'bBBBBBBBBBrrWWWWWWWWr.',
            'BBBBBBBbbBBrrwwwwwwwwr',
            '.BBBBBBBBBrrrvwwwwwwwr',
            '.bbBBrBBBBrrrvwwwwwwvr',
            '.BBBrBBBrrrrrffwwffwff',
            '..........fffffffffff.'],
}


def fall(T, P, p, art):
    x0, y0 = P['fall']
    down = np.zeros(24)                                                # rows since the last lip: each sheet pales from its lip and dims as it falls
    for j, row in enumerate(FALL[art]):
        for i, ch in enumerate(row):
            down[i] = 0 if ch == 'W' else down[i] + 1
            if ch == '.':
                continue
            x, y = x0 + i, y0 + j - 2
            streak = float(_hash(i, 3, 211)) - 0.5
            if ch in 'wv':
                run = 0.6 * np.sin(2 * np.pi * (y / 5.0 - 3 * p / BEATS + float(_hash(i, 5, 212))))          # what falls, falls: the waves run down
                T.dot(x, y, 'al_springfall', (8.0 if ch == 'w' else 5.4) - 0.45 * min(down[i], 6) + 3.2 * streak + run)
            elif ch == 'u':
                T.dot(x, y, 'al_springfall', 2.6 + 0.35 * (x0 + 9 - x) * (j == 1) + 1.0 * streak)          # the creek still inside the hollow
            elif ch == 'W':
                T.dot(x, y, 'al_springfall', 9.4 + 0.8 * streak)
            elif ch == 'f':
                T.dot(x, y, 'al_springfall', 7.6 + 2.0 * streak + 0.5 * np.sin(2 * np.pi * (2 * p / BEATS + float(_hash(i, j, 213)))))
            else:
                T.dot(x, y, 'al_limestone', {'r': 1.4, 'b': 4.6, 'B': 3.2}[ch] + 1.6 * (float(vn(np.array(x), np.array(y), 2.6, 214)) - 0.5))
                if ch == 'B' and float(vn(np.array(x), np.array(y), 3.0, 215)) > 0.6:
                    T.dot(x, y, 'al_moss', 2.8 + 1.6 * float(vn(np.array(x), np.array(y), 1.6, 216)))


def pool(im, P, p, still):
    """Clear water over pebbles: far off it gives back the wall's green shade, in the middle it is blue, at our feet we look down through it."""
    h = P['eye']
    foot = h + 3.2 * near(P) - 0.6 + 0.8 * (vn(XX, 0 * XX, 3.0, 221) - 0.5)
    on = YY >= np.round(foot)
    t = np.clip((YY - h - 3) / 16.0, 0, 1)                                 # 0 at the wall, 1 at our feet
    side = np.clip(np.abs(XX - 26) / 34.0, 0, 1)
    long = vn(XX / 7.0, YY / 1.0, 1.0, 222) - 0.5
    blue = np.interp(t, [0, 0.15, 0.4, 0.75, 1], [2.6, 3.6, 4.7, 4.9, 4.6]) - 1.0 * side + 1.3 * long
    # pebbles: the nearest of scattered centres, each its own tone
    best, tone = np.full((N, N), 9.0), np.zeros((N, N))
    for a in range(-1, 2):
        for b in range(-1, 2):
            cx, cy = np.floor(XX / 4.0 + 0 * YY) + a, np.floor(YY / 2.6) + b
            px, py = (cx + 0.15 + 0.7 * _hash(cx, cy, 223)) * 4.0, (cy + 0.15 + 0.7 * _hash(cx, cy, 224)) * 2.6
            q = np.hypot((XX - px) / 2.1, (YY - py) / 1.25) * (0.8 + 0.5 * _hash(cx, cy, 225))
            new = q < best
            best, tone = np.where(new, q, best), np.where(new, _hash(cx, cy, 226), tone)
    peb = 2.6 + 3.6 * tone - 1.6 * (best > 0.8)
    clear = ease((t - 0.42) / 0.5)
    # light on the bottom: a slow net that shifts and comes back
    net = np.sin(XX / 2.3 + 1.3 * np.sin(YY / 1.7 + 2 * np.pi * p / BEATS) + 5 * vn(XX, YY, 5.0, 227)) * np.sin(YY / 1.3 - XX / 5.0 + 1.1 * np.sin(XX / 3.1 - 2 * np.pi * p / BEATS))
    glow = np.clip(net - 0.35, 0, 1) * 1.6
    c = colours('al_pool', whole(np.clip(blue + 0.8 * glow * t, 0, 10), 4)) * (1 - 0.62 * clear[..., None]) + colours('al_pebble', whole(np.clip(peb + glow, 0, 10), 4)) * 0.62 * clear[..., None]
    # the foam that spreads from the fall's foot
    x0, y0 = P['fall'][0] + 15, P['fall'][1] + len(FALL[still]) - 3
    f = 1 - np.hypot((XX - x0 - 1) / 10.0, (YY - y0 - 0.5) / 3.2)
    f = np.clip(f + 0.5 * (vn(XX, YY * 2.2, 2.6, 228) - 0.5) + 0.06 * np.sin(2 * np.pi * (p / BEATS + vn(XX, YY, 4.0, 229))), 0, 1)
    k = whole(np.clip(1.5 * f, 0, 0.85), 8)[..., None]
    c = c * (1 - k) + colours('al_springfall', np.full((N, N), 8.0)) * k
    im[on] = c[on]
    return on


def mist(im, P, p, art):
    """Mist round the fall's foot: it thickens and thins in place, slowly."""
    x0, y0 = P['fall'][0] + 15, P['fall'][1] + len(FALL[art]) - 5
    r = np.hypot((XX - x0) / 17.0, (YY - y0) / (7.0 if art else 6.0))
    a = np.clip(1 - r, 0, 1) ** 1.2 * (0.42 + 0.35 * (vn(XX, YY * 1.4, 5.0, 231) - 0.5) + 0.07 * np.sin(2 * np.pi * (p / BEATS + 1.5 * vn(XX, YY, 7.0, 232))))
    a *= (YY >= 29) | art | (XX < 9)
    a = whole(np.clip(a, 0, 0.6), 24)[..., None]
    im[:] = im * (1 - a) + colours('al_springfall', np.full((N, N), 6.4)) * a


# ---- the leaves on the water

LEAF = [[(0, 0, 6.8), (1, 0, 5.0)], [(0, 0, 6.8), (0, 1, 4.6), (1, 0, 5.6)], [(0, 0, 5.4), (1, 0, 6.8), (1, 1, 4.4)], [(0, 1, 6.8), (1, 0, 5.0)]]
SMALL = [(12, 6.4, 3.0, 0.8, 0.0, 'al_gold'), (33, 14.4, 2.2, 1.0, 0.45, 'al_gold'), (6, 5.4, 2.4, 0.5, 0.7, 'al_copper')]


def drift(P, p):
    """The leaf on the water after it lands: once round with the eddy, then out between the two stones in front of us."""
    base = P['drop'][-1]
    pts = [(LAND, base[1], base[2]), (16, 25, 52), (19, 22, 50), (22, 27, 48.5), (24, 33, 50.5), (26, 36, 55), (OUT, 36, 60), (OUT + 1, 35.5, 64)]
    return np.interp(p, [a for a, _, _ in pts], [b for _, b, _ in pts]), np.interp(p, [a for a, _, _ in pts], [c for _, _, c in pts])


def rings(im, P, p, wet):
    """Two flat rings run out from where the leaf touched."""
    _, cx, cy = P['drop'][-1]
    for lag, most in ((0, 0.75), (5, 0.5)):
        age = p - LAND - lag
        if not 0 <= age < 11:
            continue
        r = 1.8 + 1.25 * age
        fade = most * float(np.clip((11 - age) / 7.0, 0, 1)) * float(np.clip((r - (1.2 if lag == 0 else 3)) / 3.5, 0, 1))          # faint until it is open: a leaf inside a small bright ring is an eye
        e = np.hypot(XX - cx, (YY - cy) * 2.6) - r
        for on, st, k in ((np.abs(e) < 1.0, 7.4, 1.0), ((e <= -1.0) & (e > -2.4) & (r > 4), 2.6, 0.45)):
            on = on & wet
            im[on] = im[on] * (1 - fade * k) + colours('al_pool', np.full((N, N), st))[on] * fade * k


def leaves(T, P, p):
    for i, (x, y, rx, ry, ph, name) in enumerate(SMALL):               # three that go round and round in the slack water, once a loop
        a = 2 * np.pi * (p / BEATS + ph)
        for ex, ey, st in LEAF[(p // 8 + i) % 4][:2]:
            T.dot(np.floor(x + rx * np.cos(a)) + ex, np.floor(P['eye'] + y - (P['eye'] > 41) * (0.8 if y < 10 else 3.6) + ry * np.sin(a)) + ey, name, st)
    if p < LAND:
        t, xs, ys = zip(*P['drop'])
        x, y = np.interp(p, t, xs), np.interp(p, t, ys)
    elif p <= OUT:
        x, y = drift(P, p)
    else:
        return
    for ex, ey, st in LEAF[(p // 2) % 4]:
        T.dot(np.floor(x) + ex, np.floor(y) + ey, 'al_copper', st + 0.8)


# ---- the boulder, the hiker and the pack

def boulder(T, P):
    """The boulder that hides the pool's right end: a mossy top that slopes a little, a wet face toward the water, a corner broken off."""
    m = poly([(43.4, 50.4), (46, 48), (52, 47), (58, 45.6), (64, 45), (65, 66), (41, 66), (39.6, 61), (41, 55)])
    x = XX + 1.2 * (vn(YY, 0 * YY, 2.2, 241) - 0.5)
    face = 3.2 + 1.4 * (vn(XX, YY, 3.0, 242) - 0.5) - 0.07 * (YY - 50)
    face = np.where(x < 46 - 0.1 * (YY - 50), face + 1.0, face)                   # the flank that looks to the open sky over the pool
    face = np.where(np.abs(x + 0.55 * (YY - 50) - 59) < 0.7, face - 1.3, face)               # one joint
    face = np.where((YY > 57.4 + 0.12 * (XX - 50)) & (YY < 58.8 + 0.12 * (XX - 50)) & (XX > 44), face - 1.0, face)
    T.put(m, 'al_limestone', whole(face, 2))
    top = m & (YY < curve([(43, 51), (47, 49.4), (52, 48.8), (58, 47.4), (64, 46.8)], XX) + 0.6 * (vn(XX, 0 * XX, 2.0, 243) - 0.5))
    T.put(top, 'al_limestone', whole(5.0 + 1.0 * (vn(XX, YY, 2.0, 244) - 0.5), 2))
    T.put(m & (vn(XX, YY, 3.2, 245) > 0.60) & (YY < 56), 'al_moss', whole(4.2 + 1.6 * (vn(XX, YY, 1.4, 246) - 0.5) - 0.10 * (YY - 48), 2))
    return m


HEAD = {'pool': ['....hhh',
                 '..hhhhh',
                 '.sshhh.',
                 '.sesSh.',
                 '.smsSh.',
                 '..sSS..'],
        'sun': ['.......',
                '....hhh.',
                '.sesshh.',
                '.sssShhh',
                '.smsSS.h',
                '..sSS...']}
BODY = {'hold': ['.....rrRR..',
                 '....rrrrRR.',
                 '..ccrrrrRR.',
                 '..kKfrrrRR.',
                 'kkkKfrrrRR.',
                 'aaaa.......'],
        'lean': ['.....rrRR..',
                 '....rrrrRR.',
                 '..ccrrrrRrr',
                 '..kKrrrRR.r',
                 'kkkKrrrRR.f',
                 'aaaa.......']}
LEGS = [['.tttttTTT.',
         'tttttTTTT.',
         'tt.TT.....',
         'tt.TT.....',
         'ww.kk.....',
         'www.aa....'],
        ['.tttttTTT.',
         'tttttTTTT.',
         'tt.TT.....',
         'ttwTT.....',
         'wwwkk.....',
         'w..kaa....']]
INK = dict(h=('al_hair', 1.0), s=('al_skin', 3.6), S=('al_skin', 2.4), e=('al_hair', 0.0), f=('al_skin', 4.2), r=('al_cloth_rose', 5.6), R=('al_cloth_rose', 3.8), t=('al_denim', 5.0), T=('al_denim', 3.0), w=('al_canvas', 7.0),
           m=('al_skin', 2.4), k=('al_leather', 4.2), c=('al_canvas', 6.4), K=('al_leather', 2.4), a=('al_leather', 8.0))
PACK = ['..kk...',
        'yyyyyY.',
        'yyyyyYY',
        'ggyyygG',
        'wwwwwWW',
        'wwwwwWW',
        'wzzzzWW',
        'wzzzzWW',
        'wwwwwW.']
PINK = dict(k=('al_iron', 3.0), y=('al_cloth_yellow', 5.8), Y=('al_cloth_yellow', 4.2), g=('al_iron', 4.0), G=('al_iron', 2.8), w=('al_cloth_teal', 4.2), W=('al_cloth_teal', 2.6), z=('al_cloth_teal', 5.2))


def hiker(T, P, p):
    """Sits on the boulder's edge with one boot in both hands and a sock in the air; when the leaf has gone round, looks up at the sun on the far rim."""
    up = 16 <= p < 27
    T.sprite(PACK, 56, 47, PINK)
    x, seat = 43, 48
    T.sprite(LEGS[1 if (p // 2) % 4 == 1 and p < 14 else 0], x, seat + 4, INK)
    T.sprite(BODY['lean' if up else 'hold'], x - 1, seat - 1, INK)
    T.sprite(HEAD['sun' if up else 'pool'], x + 3, seat - 7, INK)


# ---- the salamander

STONE = [(-1, 53), (3, 51.4), (10, 50.8), (18, 51.6), (24, 53.4), (28, 56.4), (28.6, 60), (26, 64.5), (-1, 65)]


def stone(T):
    """The wet stone at our feet, seen from above: a smooth pale top with a sheen, a dark side toward the water."""
    m = poly(STONE)
    s = 4.0 + 1.3 * (vn(XX, YY * 1.6, 5.0, 251) - 0.5) - 0.05 * (XX - 10)
    edge = m & ~shifted(m, -2, -1)
    s = np.where(edge, 2.2, s)
    s = s + 1.1 * ((vn(XX / 3.2, YY, 1.0, 254) > 0.72) & (YY > 53)) - 0.9 * (vn(XX, YY * 1.4, 1.6, 255) > 0.8)          # wet: level gleams, and small pits
    s = np.where(m & ~shifted(m, 0, 1), 5.6, s)
    T.put(m, 'al_limestone', whole(s, 2))
    T.put(m & (vn(XX, YY, 3.0, 252) > 0.5) & ((YY > 61.5) | (XX + 0.8 * YY > 73)), 'al_moss', whole(3.6 + 1.4 * (vn(XX, YY, 1.3, 253) - 0.5), 2))
    T.put(poly([(-1, 55), (2, 55.4), (3.4, 58), (2.6, 61), (-1, 62)]), 'al_limestone', 0.8)            # the crack it lives in
    return m


WAY = np.array([(-14, 58), (-8, 58), (-2, 57.4), (3, 56), (8, 55), (13, 55.2), (18, 56), (22, 56.6), (24.6, 58.4), (23, 60.6), (18, 61), (13, 60.4), (8, 60.4), (3, 60), (-2, 58.6), (-8, 58)], float)
_walk = None


def way(s):
    """The point s pixels along the salamander's round."""
    global _walk
    if _walk is None:
        q = np.vstack([WAY, WAY[:1]])
        fine = []
        for i in range(len(WAY)):
            a, b, c, d = q[i - 1] if i else WAY[-1], q[i], q[i + 1], q[(i + 2) % len(WAY)]
            for t in np.linspace(0, 1, 9)[:-1]:
                fine.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
        fine = np.array(fine + [fine[0]])
        _walk = fine, np.concatenate([[0], np.cumsum(np.hypot(*np.diff(fine, axis=0).T))])
    fine, run = _walk
    s = np.mod(s, run[-1])
    return np.stack([np.interp(s, run, fine[:, 0]), np.interp(s, run, fine[:, 1])], -1)


def salamander(T, p, on):
    """A cave salamander, orange with dark spots: out of its crack, along the stone, a stop with its head up, round and home again. It goes the whole way round once a loop and never steps back."""
    way(0.0)
    total = _walk[1][-1]
    # poses and how far its nose has come: it waits, walks, waits
    s = np.interp(p, [0, 5, 14, 17, 32], [0.0, 0.0, 17, 17, total]) + 37.0
    L = 17.0
    q = np.arange(0, L, 0.25)
    pts = way(s - q)
    r = np.interp(q, [0, 1.2, 2.6, 3.6, 5.5, 9.0, 11, L], [0.9, 1.5, 1.35, 0.95, 1.35, 1.25, 0.85, 0.45])
    best = np.full((N, N), 9.0)
    at = np.zeros((N, N))
    for (x, y), k, d in zip(pts, r, q):
        e = np.hypot(XX - x, (YY - y) * 1.1) / k
        new = e < best
        best, at = np.where(new, e, best), np.where(new, d, at)
    m = (best <= 1.0) & on
    for d, sd in ((4.2, 1), (4.2, -1), (9.2, 1), (9.2, -1)):                     # four short legs, those on a diagonal together
        a, b = way(s - d), way(s - d - 0.5)
        f = (a - b) / max(np.hypot(*(a - b)), 1e-6)
        swing = 0.9 * sd * (1 if d < 5 else -1) * (1 if int(s / 2.0) % 2 else -1)
        c = way(s - d + 4) - a, a - way(s - d - 4)
        if (c[1][0] * c[0][1] - c[1][1] * c[0][0]) * sd > 6 and a[0] > 4:          # in a tight turn the legs inside the bend are under it
            continue
        for k in (1.6, 2.5) if a[0] > 4 else ():
            T.dot(a[0] - f[1] * sd * k + f[0] * swing * (k - 1), a[1] + f[0] * sd * k * 0.8 + f[1] * swing * (k - 1), 'al_spark', 3.0)
    T.put(m, 'al_spark', whole(4.9 - 0.8 * (YY > np.interp(at, q, pts[:, 1]) + 0.6), 2))
    for d in (5.0, 7.4, 9.8, 12.4, 14.6):                                        # its spots
        x, y = way(s - d)
        if on[int(np.clip(round(y), 0, 63)), int(np.clip(round(x), 0, 63))]:
            T.dot(x, y, 'al_spark', 0.8)
    a, b = way(s - 1.4), way(s - 2.0)
    f = (a - b) / max(np.hypot(*(a - b)), 1e-6)
    x, y = a[0] + abs(f[1]) * 0.8, a[1] - abs(f[0]) * 0.7
    if on[int(np.clip(round(y), 0, 63)), int(np.clip(round(x), 0, 63))]:
        T.dot(x, y, 'al_hair', 0.0)


def shifted(mask, dx, dy):
    """The mask moved by whole pixels."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    out[max(0, dy):min(h, h + dy), max(0, dx):min(w, w + dx)] = mask[max(0, -dy):min(h, h - dy), max(0, -dx):min(w, w - dx)]
    return out


_STILL = {}


def still(art):
    """What never moves: sky, beeches, walls, the hollow and the ferns."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        T.put(YY >= 0, 'al_day', whole(2.3 + 0.17 * YY, 4))
        T.put(YY > P['eye'], 'al_limestone', 1.5)
        for i, c in enumerate(P['trees']):
            x, up = c[0], c[1]
            crown(T, x, P['eye'] - P['rim'] * float(near(P)[0, int(x)]) - up, *c[2:], 100 + 3 * i)
        wall(T, P, art)
        hollow(T, P)
        for f in FERNS[art]:
            fern(T, *f)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T = still(art).copy()
    T.lay(im)
    wet = pool(im, P, p, art)
    rings(im, P, p, wet)
    T = Tones()
    fall(T, P, p, art)
    T.lay(im)
    mist(im, P, p, art)
    T = Tones()
    rock = stone(T)
    crack = T.step == 0.8
    salamander(T, p, rock & ~(crack & (XX < 2)))
    boulder(T, P)
    hiker(T, P, p)
    near_fern(T)
    leaves(T, P, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'creek')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('al_limestone', i / 10))) for t in TEXT for i in range(0, 31)) >= 4.5
    skies = {'rock': [(0, pk.shade('al_limestone', 2.6)), (63, pk.shade('al_limestone', 2.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
