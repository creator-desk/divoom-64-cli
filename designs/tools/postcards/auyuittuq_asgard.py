"""auyuittuq-asgard: the twin flat-topped granite towers of Mount Asgard over a braided glacial river in Auyuittuq, on a 64x64 LED panel; one of the Nunavut series.

The picture. Two huge towers of granite stand close together, the left one taller and narrower, the right one lower and broader, sheer and nearly flat on top with a thin cap of snow, buff where they face the low sun on the left and violet blue
away from it. A low saddle of rock joins them, and a small glacier comes down from it to the valley. The floor is flat grey gravel, and a milky blue-green river parts and joins across it in four threads, wider toward us. At the right a short
waterfall drops off a side cliff into drifting spray, and a small pale rainbow stands in the spray, opposite the sun, red outside and violet inside. In front, on a bank of moss with a little gold, stands one orange tent, 11 px long, and a hiker
9 px tall: about 5.3 px to a metre, so 1.7 m beside 2.1 m. The towers' shapes follow the real mountain; the valley, the fall and the view are put together.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The rainbow is clear; the spray thins and the rainbow fades with it, while the edge of a cloud's shade climbs the towers and goes back. The hiker turns from the tent,
looks up the valley, lifts a mug as the rainbow grows clear again, and turns back. Light slips down the river all the while.

The face. The same land, smaller and lower, under the date; the clock has plain sky. Nothing at x 10-54 above row 28 changes.

The ramps and the painting helpers come from the series' opener, narwhal_sound.py."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'auyuittuq-asgard'
FRAMES, SPEED = 48, 200
META = {"title": "Auyuittuq", "category": "nature",
        "description": "Two giant flat-topped granite towers stand over a braided glacial river in Auyuittuq, Nunavut, as a hiker by a small tent lifts a mug to a rainbow in the spray. #nunavut #mountains #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sound blue and a date in tundra wine
TEXT = ('#0A2856', '#5E1A20')

# The series' ramps, as the opener set them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # low-sun day: clear cool blue (0-2), pale blue (3-4), pearl (5-6), apricot cream (7-8), pale gold over the horizon (9-10)
    'nu_day': pk.make_ramp(['#4E8CD2', '#7EB2E6', '#B4D6F0', '#EBE6E4', '#FFE0B4', '#FFF0C6']),
    # a whale's breath, spray, waterfall mist: blue (0-2), silver blue (3-5), pearl (6-7), warm white (8-10)
    'nu_mist': pk.make_ramp(['#3E6AA8', '#6E98C8', '#A4C2E0', '#D4DCE8', '#FBEBD2', '#FFFCF0']),
    # ice in low sun: glacier blue (0-1), clear blue (2-3), pale blue (4-5), lilac rose (6), amber cream (7-8), warm white (9-10)
    'nu_ice': pk.make_ramp(['#1C5AA0', '#4894D0', '#94C6E8', '#D6D0E0', '#FFDAB2', '#FFF8E4']),
    # ice cap and old snow: blue shade (0-2), pale blue (3-5), lilac pearl (6), cream (7-8), white (9-10)
    'nu_cap': pk.make_ramp(['#4C7CC4', '#80ACE0', '#B4D0F0', '#E2DFEA', '#FFEFD8', '#FFFFF6']),
    # gravel beach and pitch: violet grey (0-2), mauve (3-4), stone (5-6), sand (7-8), cream (9-10)
    'nu_gravel': pk.make_ramp(['#33365F', '#5E5A7E', '#8E8292', '#BCA69C', '#E6CDA8', '#FFF0CE']),
    # green tundra, moss, sedge: blue teal (0-1), moss (2-4), sage green (5-6), gold green (7-8), pale (9-10)
    'nu_tundra': pk.make_ramp(['#123E56', '#2A6450', '#5A8C48', '#9AB250', '#DCD27A', '#FFF4BE']),
    # tundra in gold, dwarf willow in autumn: umber violet (0-1), copper (2-3), gold (4-6), yellow (7-8), pale (9-10)
    'nu_gold': pk.make_ramp(['#4C2A50', '#96583E', '#D8963A', '#F8C44C', '#FFE48A', '#FFF8D0']),
    # yellow house paint: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nu_house_yellow': pk.make_ramp(['#54304E', '#A0623E', '#DC9C34', '#FBCB48', '#FFE78C', '#FFFAD8']),
    # white trim, doors, hulls: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nu_white': pk.make_ramp(['#4E6CB0', '#8CA2D4', '#C6CEE6', '#F2E6DC', '#FFF4DA', '#FFFFF8']),
    # roofs, steel, legs, tyres: ink (0-2), blue slate (3-4), slate (5-6), sheen (7-8), pale (9-10)
    'nu_steel': pk.make_ramp(['#0A1030', '#1E2A54', '#3E4E7C', '#7486AC', '#B4C0D4', '#F4ECDC']),
    # lit windows, lamps, and what stands in their light: night violet (0-1), plum (2-3), brick (4), orange (5-6), honey (7-8), cream (9-10)
    'nu_window': pk.make_ramp(['#1A2260', '#5A2E68', '#B8544E', '#FF9C42', '#FFD674', '#FFF8DA']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nu_skin': pk.make_ramp(['#3A1A32', '#703C38', '#A86A46', '#D89A68', '#F6C69A', '#FFEAD4']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), grey silver (7-10)
    'nu_hair': pk.make_ramp(['#0C0A22', '#241A34', '#4A3040', '#76584E', '#AEA2A4', '#E8E2DE']),
    # jackets, life jackets, forklifts in orange: wine (0-1), red orange (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'nu_orange': pk.make_ramp(['#4A1840', '#A4343A', '#EE622E', '#FF9844', '#FFC888', '#FFF0D6']),
    # jackets in teal: navy (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'nu_teal': pk.make_ramp(['#10305C', '#146E84', '#28A2A0', '#66D0C0', '#B6EEDA', '#F6FEEE']),
    # jeans, blue cloth: navy (0-1), denim (2-3), blue (4-5), light denim (6-7), pale (8-10)
    'nu_denim': pk.make_ramp(['#111E54', '#244684', '#4272B2', '#7AA4D6', '#B8D4EE', '#F6F6F0']),
})
pk.register_ramps({
    # sheer granite in low sun: indigo (0-1), violet blue (2-3), mauve (4-5), warm buff (6-7), peach (8), pale gold (9-10)
    'nu_asgard_rock': pk.make_ramp(['#232A62', '#48508E', '#86789E', '#C89C8A', '#F0C8A0', '#FFEAC8']),
    # the same rock far off, in haze: blue (0-2), lilac (3-5), rose buff (6-8), cream (9-10)
    'nu_asgard_far': pk.make_ramp(['#5C7CBC', '#8097CC', '#A9B0D6', '#D3C2CE', '#F3D8C2', '#FFF0D8']),
    # milky glacier river: deep teal blue (0-1), blue green (2-4), milky turquoise (5-6), pale (7-8), gold shine (9-10)
    'nu_asgard_milk': pk.make_ramp(['#1F5A80', '#3A8AA2', '#66B6BE', '#9CD6D2', '#D4EEDF', '#FFF6DC']),
})
# the rainbow, red outside to violet inside: pale enough to be light
BOW = ('#FFA49C', '#FFDC9C', '#B4ECC0', '#A4B0F4')


FINE = ('nu_day', 'nu_evening', 'nu_dusk', 'nu_night', 'nu_aurora')          # ramps laid in quarter steps; the others in half steps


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
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def sky(T, stops, glow=None, ramp='nu_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- the picture

# Laid once, for the art; the face takes the same land through `at`, smaller and lower.
TOWERS = (
    # the taller and narrower one. rim: its nearly flat top; left, right: its sides as (row, column); slabs: (share of the width at the top, at the foot, step) from left to right; cracks: (points as (share, row), step)
    dict(rim=((9, 6.6), (11, 5.4), (16, 5), (20, 4.4), (24, 5), (25, 6)), left=((4, 9), (9, 9.4), (15, 8.6), (20, 7.4), (26, 4.6), (31, 0)), right=((4, 25.4), (9, 25), (14, 26), (19, 26.4), (24, 28), (31, 31)),
         slabs=((0, 0, 6.6), (0.12, 0.08, 7.8), (0.30, 0.34, 6.4), (0.42, 0.40, 7.4), (0.55, 0.60, 5.0), (0.66, 0.66, 2.8), (0.84, 0.80, 1.8), (0.94, 0.93, 3.0)),
         cracks=((((0.30, 7), (0.27, 13), (0.33, 19), (0.30, 24)), 4.6), (((0.68, 5), (0.72, 12), (0.69, 17)), 0.8), (((0.48, 14), (0.51, 20), (0.49, 27)), 4.0)), seed=3),
    # the lower and broader one
    dict(rim=((31.6, 12.6), (33, 11.6), (38, 11.4), (42, 10.6), (47, 11), (48.4, 12.4)), left=((10, 31.8), (15, 32.2), (19, 31), (24, 28.6), (31, 25)), right=((10, 48.2), (16, 48), (21, 49), (26, 51), (31, 55)),
         slabs=((0, 0, 7.6), (0.14, 0.16, 6.4), (0.24, 0.22, 7.6), (0.46, 0.50, 6.0), (0.56, 0.58, 4.2), (0.66, 0.70, 2.4), (0.80, 0.84, 1.6), (0.92, 0.93, 2.8)),
         cracks=((((0.42, 12), (0.40, 17), (0.45, 23)), 4.4), (((0.76, 12), (0.74, 19), (0.78, 26)), 0.6)), seed=8),
)
# the broad foot both stand on: its crest, and faces of rock, ice and scree: (polygon, ramp, step)
FOOT = ((-4, 27), (0, 27), (5, 24), (12, 25), (20, 24), (26, 19), (27.6, 22), (29.4, 23.4), (30.6, 22), (32, 18), (34, 23), (42, 24), (49, 22.4), (53, 26), (58, 31), (64, 34), (68, 36))
SKIRT = (
    (((-4, 26), (4, 24), (9, 23), (8, 29), (4, 36), (-4, 36)), 'nu_asgard_rock', 5.4),
    (((9, 23), (15, 23), (17, 28), (15, 36), (4, 36), (8, 29)), 'nu_asgard_rock', 3.8),
    (((15, 23), (20, 22), (23, 28), (25, 36), (14, 36), (17, 28)), 'nu_asgard_rock', 5.2),
    (((20, 22), (26, 18), (28.6, 22), (28.6, 27), (27, 36), (24, 36), (22.6, 28)), 'nu_asgard_rock', 1.8),
    (((28.6, 22), (31, 18), (36, 22), (37, 28), (34, 36), (26, 36), (28.6, 28)), 'nu_asgard_rock', 5.6),
    (((36, 22), (42, 22), (44, 28), (46, 36), (34, 36), (37, 28)), 'nu_asgard_rock', 3.6),
    (((42, 22), (50, 21), (56, 29), (68, 36), (45, 36), (43.6, 28)), 'nu_asgard_rock', 1.8),
    # scree cones
    (((-2, 28), (3, 30), (8, 33), (12, 37), (-6, 37)), 'nu_gravel', 4.6),
    (((40, 30), (43, 32), (48, 37), (32, 37), (37, 33)), 'nu_gravel', 3.6),
)
# the small glacier that comes down from the saddle: its left and right edges as (row, column), and the rows its crevasses start on
ICE = (((23, 28.6), (25, 28.2), (27, 27), (30, 23.4), (32.6, 18.6), (34.4, 15.6), (35.6, 15.4)), ((23, 30), (25, 30.2), (27, 30.8), (30, 31.6), (32.6, 32), (34.4, 31), (35.6, 28.6)))
# the side cliff on the right, with a notch at its edge where the water comes over
CLIFF = ((43, 36), (45, 31), (46, 26), (48, 22.4), (51, 20.6), (53, 18.6), (55, 18), (56.4, 18.4), (57, 19), (59.6, 19), (60, 16.4), (62, 14), (64, 13), (68, 12))
CLIFF_FACES = ((((48, 21), (53, 17), (54.4, 23), (52, 28), (51, 36), (46, 36), (48.4, 30), (49, 25)), 4.6), (((60, 16), (60, 8), (62, 2), (62.4, 22), (60.8, 29), (60, 22)), 4.6), (((63.4, -3), (68, -3), (68, 36), (61, 36), (62.6, 26)), 1.2))

# scraps of snow on slanting ledges of the towers: (column, row, how many columns)
LEDGES = ((12, 12, 2), (17, 18, 2), (35, 16, 2), (41, 20, 2))

PLAN = {
    True: dict(at=(1.0, 0.0, 1.0, 0.0), sky=[(0, 0.0), (8, 0.75), (16, 1.75), (24, 2.5), (32, 4.0)], glow=(-6, 25, 18, 2.4, 0.8), floor=36,
               fall=(57, 19, 35), bow=(54, 37.5, 9.5), wide=1.0, dim=0.0, tent=(4, 55), hiker=(19, 56), shade=(34, 9), cliff=CLIFF),
    False: dict(at=(0.86, 1.6, 0.74, 21.4), sky=[(0, 0.5), (5, 1.0), (26, 1.0), (33, 2.0), (46, 4.5)], glow=(-6, 38, 16, 2.0, 0.7), floor=48,
                fall=(57, 36, 47), bow=(53.5, 49.5, 9.5), wide=0.80, dim=-0.9, tent=(3, 59), hiker=(17, 60), shade=(46, 32),
                cliff=CLIFF[:10] + ((60, 12), (61, 6), (62.4, 4), (64, 0), (68, -3))),
}


def tower(T, d, at, foot):
    """One granite tower: nearly flat on top, sheer, buff toward the sun and violet away from it, in upright slabs that break on slanting joints."""
    ax, bx, ay, by = at
    X, Y = (XX - bx) / ax, (YY - by) / ay                                  # each pixel's place on the laid plan
    rim = np.interp(X, *zip(*d['rim']))
    jog = 0.8 * (vn(XX * 0, YY, 2.0, d['seed']) - 0.5)
    a, b = np.interp(Y, *zip(*d['left'])) + jog, np.interp(Y, *zip(*d['right'])) + jog
    on = (X >= a) & (X <= b) & (Y >= rim) & (Y <= foot)
    u, v = (X - a) / (b - a), np.clip((Y - 5) / 26, 0, 1)
    s = np.zeros((N, N))
    for c, e, step in d['slabs']:
        s = np.where(u >= c + (e - c) * v, step, s)
    piece = np.floor((Y + 0.5 * X + 5 * _hash(np.floor(u * 6), 0 * u, d['seed'])) / 5.5)        # slabs, broken on a slant
    s = s + 1.1 * (_hash(np.floor(u * 6), piece, d['seed'] + 2) - 0.5) - 0.5 * v
    T.put(on, 'nu_asgard_rock', whole(s, 2))
    for pts, step in d['cracks']:
        for c, y in along(pts, 16):
            x, y = np.interp(y, *zip(*d['left'])) * (1 - c) + np.interp(y, *zip(*d['right'])) * c, y
            px, py = math.floor(ax * x + bx + 0.5), math.floor(ay * y + by + 0.5)
            if 0 <= px < N and 0 <= py < N and on[py, px]:
                T.dot(px, py, 'nu_asgard_rock', step)
    first = np.argmax(on, 0)
    deep = 1 + (vn(XX, 0 * YY, 2.6, d['seed'] + 4) > 0.55)
    snow = on & (YY < first + deep) & (Y < rim + 3)
    T.put(snow, 'nu_cap', np.where(u < 0.6, 8.8, 5.0) - 1.4 * (YY > first))
    return on


def land(T, P):
    ax, bx, ay, by = P['at']
    lay = lambda pts: [(ax * x + bx, ay * y + by) for x, y in pts]
    w = P['floor']
    # the far side of the valley in haze
    far = [(-4, 30), (6, 29), (14, 31), (40, 30), (50, 27), (54, 24.6), (57, 23), (60, 24), (68, 22)]
    T.put(poly(lay(far) + [(70, w), (-6, w)]), 'nu_asgard_far', whole(3.0 + 2.4 * (vn(XX - 0.6 * YY, YY * 0.5, 4.0, 2) > 0.62), 1))
    towers = np.zeros((N, N), bool)
    for d in TOWERS:
        towers |= tower(T, d, P['at'], 31)
    jog = np.round(1.4 * (vn(XX * 0, YY, 1.6, 5) - 0.5))
    foot = poly(lay(FOOT) + [(70, w), (-6, w)], jog) & (YY < w)
    T.put(foot & ~towers, 'nu_asgard_rock', 3.4)
    for pts, ramp, step in SKIRT:
        on = poly(lay(pts), jog) & foot
        T.put(on, ramp, whole(step - 0.9 * (vn(XX + 0.7 * YY, YY, 2.2, 9) > 0.66) + 0.7 * (vn(XX + 0.7 * YY, YY, 2.2, 10) > 0.72), 1))
    Y = (YY - by) / ay
    a, b = (np.interp(Y, *zip(*side)) * ax + bx for side in ICE)
    ice = (XX >= np.floor(a + 0.5)) & (XX <= np.floor(b + 0.5)) & (Y >= 24.6) & (YY < w)
    u = (XX - a) / np.maximum(b - a, 1)
    bend = np.mod(Y + 5.0 * (u - 0.5) ** 2 + 0.8 * (vn(XX, 0 * YY, 2.0, 7) - 0.5), 3.4)
    T.put(ice, 'nu_ice', whole(np.where(u < 0.42, 7.2, np.where(u < 0.7, 5.6, 4.4)) - 1.8 * ((bend < 1) & (Y > 27) & (vn(XX, YY, 2.0, 8) > 0.3)) - 1.4 * (Y > 34.4), 1))
    for x, y, long in LEDGES:
        for i in range(long):
            px, py = math.floor(ax * x + bx + 0.5) + i, math.floor(ay * y + by + 0.5) + i
            if towers[py, px]:
                T.dot(px, py, 'nu_cap', 6.6)
    return towers | foot


def cliff(T, P, rock):
    _, _, ay, by = P['at']
    lay = lambda pts: [(x, ay * y + by) for x, y in pts]
    w = P['floor']
    jog = np.round(1.2 * (vn(XX * 0, YY, 1.5, 4) - 0.5))
    on = poly(lay(P['cliff']) + [(70, w)], jog) & (YY < w)
    T.put(on, 'nu_asgard_rock', 2.4)
    for pts, step in CLIFF_FACES:
        T.put(on & poly(lay(pts), jog), 'nu_asgard_rock', step)
    s = T.step - 0.9 * (on & (vn(XX * 1.6, YY * 0.7 + 0.5 * XX, 2.4, 6) > 0.62))
    T.step = np.where(on, s, T.step)
    top = on & ~np.roll(on | rock, 1, 0)
    T.put(top, 'nu_asgard_rock', 7.0)
    return on

# the river's threads, from the far shore to our feet: each (share of the way down, column of its middle, half width in columns); where two meet they join, and what is left between them is a gravel bar
THREADS = (
    ((0, 20, 5), (0.06, 24, 5), (0.15, 36, 3.2), (0.27, 46, 3.0), (0.40, 38, 3.2), (0.55, 40, 3.4), (0.75, 54, 4.6), (1, 58, 6)),
    ((0, 34, 6), (0.07, 30, 4), (0.17, 20, 2.6), (0.28, 16, 2.6), (0.42, 30, 3.0), (0.58, 34, 3.0), (0.78, 36, 4.0), (1, 34, 5.4)),
    ((0, 46, 6), (0.08, 50, 3), (0.18, 57, 2.4), (0.30, 54, 2.8), (0.44, 58, 2.6), (0.60, 60, 3.0), (0.80, 50, 3.4), (1, 42, 4.6)),
    ((0.10, 30, 2), (0.20, 6, 2.0), (0.32, 3, 2.2), (0.46, 10, 2.4), (0.58, 24, 2.6), (0.70, 38, 2.6), (0.86, 46, 3), (1, 48, 4)),
)


def valley(T, P, p):
    """The flat floor: grey gravel, the milky river in threads that part and join, light slipping down them toward us, and a bank of moss in front."""
    w = P['floor']
    q = np.clip((YY - w) / (N - 1 - w), 0, 1)
    floor = YY >= w
    n = vn(XX / 3.0, YY * 1.1, 1.0, 12)
    T.put(floor, 'nu_gravel', whole(4.2 + P['dim'] - 1.3 * q + (0.9 * (n > 0.68) - 0.9 * (n < 0.26)) * (P['wide'] == 1), 1))
    wet = np.zeros((N, N), bool)
    for t in THREADS:
        y, c, h = zip(*t)
        mid = curve(list(zip(y, c)), q) + 1.2 * P['wide'] ** 4 * (vn(0 * XX, YY, 2.0, int(c[0])) - 0.5)
        wet |= floor & (q >= y[0]) & (np.abs(XX - mid) <= P['wide'] * np.interp(q, y, h))
    wet |= floor & (YY < w + 1) & (XX > 6)
    bank = wet & ~np.roll(wet, 1, 0) & (YY > w)
    run = vn(XX / 3.4, YY * 1.3, 1.0, 21)
    s = 4.7 + 0.5 * (P['wide'] < 1) - 1.7 * q + 0.8 * (run > 0.66) - 0.8 * (run < 0.28)
    light = np.cos(2 * math.pi * (2.0 * np.sqrt(q) + 0.10 * np.sin(XX / 5.0) - p / BEATS))
    s = s + 1.5 * np.clip((light - 0.3) / 0.7, 0, 1) * (run > 0.4)
    T.put(wet, 'nu_asgard_milk', whole(s, 2))
    T.put(bank & (run > 0.34), 'nu_asgard_milk', 3.2)
    return wet


def moss(T, P):
    x, y = P['tent']
    crest = ((-4, y - 6), (6, y - 6.5), (16, y - 4.5), (24, y - 3), (29, y + 1), (31, 66))
    on = poly(list(crest) + [(-4, 66)], np.round(1.4 * (vn(XX * 0, YY, 1.4, 3) - 0.5)))
    n = vn(XX / 2.6, YY, 1.5, 31)
    T.put(on, 'nu_tundra', whole(4.8 + P['dim'] - 0.18 * (YY - y + 6) + 1.0 * (n > 0.66) - 1.0 * (n < 0.3), 1))
    T.put(on & (_hash(np.floor((XX + 2 * np.mod(YY, 2)) / 3), YY, 41) > 0.90), 'nu_gold', whole(4.4 - 0.06 * (YY - y), 1))
    T.put(on & ~np.roll(on, 1, 0), 'nu_tundra', 7.0)
    T.put(~on & np.roll(on, 1, 1) & (YY > y - 2), 'nu_gravel', 1.8)

# the tent, 11 px long: o lit end with its c open door, f roof in the sun, g side away from it, r seam, d the shade along the ground
TENT = ['...rff.....', '..orffff...', '..oorffgg..', '.ocorfffgg.', '.occorffggg', 'occcorffggg', 'ddddddddddd']
TENT_INK = dict(o=('nu_house_yellow', 7.4), c=('nu_window', 3.0), f=('nu_orange', 6.0), g=('nu_orange', 3.4), r=('nu_house_yellow', 8.8), d=('nu_tundra', 1.0))
# the hiker, 9 px tall: turned to the tent; half round; looking up the valley, mug held low; mug raised
HIKER = {
    'tent': ['.hhh.', 'sshh.', 'ssh..', '.cccd', '.cccd', 'scccd', '.ttq.', '.t.q.', 'uu.uu'],
    'half': ['.hhh.', '.ssh.', '.ssh.', '.cccd', 'ccccd', 's.ccd', '.ttq.', '.t.q.', '.uuu.'],
    'look': ['.hhh..', '.hhss.', '..hss.', '.cccd.', '.ccccm', '.cccs.', '.ttq..', '.t.q..', '.uuuu.'],
    'sip': ['.hhh..', '.hhssm', '..hsss', '.ccccc', '.cccd.', '.cccd.', '.ttq..', '.t.q..', '.uuuu.'],
}
HIKER_INK = dict(h=('nu_hair', 0.8), s=('nu_skin', 6.2), c=('nu_teal', 4.6), d=('nu_teal', 2.4), t=('nu_denim', 2.6), q=('nu_denim', 1.6), u=('nu_steel', 1.0), m=('nu_white', 8.6))
STORY = ((0, 'tent'), (13, 'half'), (14, 'look'), (19, 'sip'), (23, 'look'), (28, 'half'), (29, 'tent'))


def flow(p, rise, fall):
    """1, sinking to 0 over the poses `fall` and coming back over `rise`."""
    return 1 - float(ease((p - fall[0]) / (fall[1] - fall[0]))) + float(ease((p - rise[0]) / (rise[1] - rise[0])))


def spray(im, P, p):
    """The fall, the spray that drifts from its foot, and the rainbow standing in it."""
    x, top, foot = P['fall']
    much = flow(p, (17, 29), (3, 14))
    # falling threads, 1 px each, sliding 2 px a pose on a run of 16
    for c, (first, last, step) in enumerate(((0, 1.0, 5.6), (0, 1.0, 8.6), (2, 1.0, 7.0), (5, 0.8, 4.6))):
        for y in range(top + first, top + int((foot - top) * last)):
            at = (y - 2 * p + 5 * c + 64) % 16
            im[y, x + c - 1 + (y > (top + foot) / 2)] = colours('nu_mist', np.array(step - 2.0 * (at < 5) - 1.0 * (5 <= at < 8)))
    # spray: overlapping puffs low over the floor, carried to the left
    thick = np.zeros((N, N))
    for i in range(6):
        age = (i / 6 + p / BEATS) % 1.0
        cx, cy, r = x + 1 - 14 * age, foot - 1.0 - 2.6 * age ** 0.8, 2.4 + 3.4 * age
        own = math.sin(math.pi * min(1, age * 1.06 + 0.04)) ** 0.7 * (0.35 + 0.65 * much)
        thick = np.maximum(thick, 0.62 * own * np.clip(1.25 - np.hypot((XX - cx) / r, (YY - cy) / (0.72 * r)), 0, 1))
    low = np.exp(-((XX - x - 1.5) / 5.5) ** 2 - ((YY - foot + 0.5) / 2.2) ** 2)
    thick = np.maximum(thick, low * 0.95)
    thick = np.where(YY <= foot + 1, thick, thick * 0.4) * (0.75 + 0.5 * (vn(XX, YY, 3.0, 17) - 0.2))
    a = whole(np.clip(thick, 0, 0.85), 8)[..., None]
    im[:] = im * (1 - a) + colours('nu_mist', 4.6 + 4.0 * thick) * a
    # the bow: a true arc about the point opposite the sun, red outside, fading toward its feet
    bx, by, r = P['bow']
    d = np.hypot(XX - bx, YY - by)
    turn = np.degrees(np.arctan2(by - YY, XX - bx))
    ends = np.clip((turn - 4) / 26, 0, 1) * np.clip((150 - turn) / 50, 0, 1)
    for i, c in enumerate(BOW):
        on = (np.floor(r - d + 0.5) == i) & (YY < foot + 1)
        k = (whole(0.80 * much * ends, 14) * on)[..., None]
        im[:] = im * (1 - k) + np.array(rgb(c), float) * k


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], P['glow'])
    rock = land(T, P)
    cliff(T, P, rock)
    valley(T, P, p)
    moss(T, P)
    uncross(T)
    # a cloud's shade: its edge climbs the rock and goes back
    e0, e1 = P['shade']
    up = math.sin(math.pi * np.clip((p - 4) / 25, 0, 1)) ** 2
    edge = e0 + 5 + (e1 - e0 - 5) * up + 0.22 * (XX - 16) + 1.5 * (vn(XX, 0 * YY, 5.0, 3) - 0.5)
    lift = -2.0 * np.clip((YY - edge) / 5.0, 0, 1) * rock * (XX < 48)
    T.sprite(TENT, P['tent'][0], P['tent'][1], TENT_INK)
    pose = [n for at, n in STORY if p >= at][-1]
    hx, hy = P['hiker']
    for i in range(6):
        T.dot(hx + 2 + i, hy + 1, 'nu_tundra', 1.2 + 0.3 * i)
    T.sprite(HIKER[pose], hx, hy, HIKER_INK)
    return T, whole(lift, 4)


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T, lift = scene(art, p)
    T.lay(im, lift, only=('nu_asgard_rock', 'nu_cap', 'nu_gravel', 'nu_ice'))
    spray(im, PLAN[art], p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'asgard valley')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('nu_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
