"""ouachita-sunrise-drive: a small camper on the road along the crest of the Ouachitas at sunrise, above a sea of fog, on a 64x64 LED panel.

The picture. We look north-east along a long wooded ridge from above its southern side. The two-lane road keeps to the crest, wide near us and a thread far off, its sunny edge gold; each rise hides
the dip behind it, so it shows in four pieces. Fog fills the valleys on both sides in long level banks, peach toward the sun and violet in the hollows. Three more ridges stand out of it to the
north, russet with gold rims, paler with distance, and the top of a lower one to the south. In the art two people have stopped at a pull-out with a second camper, its roof up and a lamp on
inside, and drink something hot. The face leaves them out and has oaks in the near corner instead.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The camper drives toward us with its headlights on: a glint on the farthest rise, down each piece of road, out of sight
in each dip, up over the next rise roof first, and away behind the parked camper (on the face, behind the near oaks). The fog slides left in its banks, breathes up and down a row, and pours through
a low place in the third ridge. The light warms and eases back. Four birds cross. One of the two people drinks, then the other.

The loop closes without a jump: the camper is hidden behind what stands near us for one pose, and the next glint on the farthest rise takes its place, as another traveller's would. Every grain in
the fog repeats every 64 columns and moves just that far; the birds fly 96 columns and are off the panel when they start again; the light is one slow cosine.

The place. The scenic road along Rich Mountain and Winding Stair Mountain, west from Mena: about 54 miles, two lanes, on a crest often only one or two hundred yards wide, up to 2,681 feet, among
white oaks that wind and ice keep to about 2.5-5 m. That is why the trees here hardly overtop a camper. The ridges are invented ones of the right kind, not a survey, and stand closer
together and farther apart in height than they would from here.

Scale. Along the road from 0.3 to about 2.3 px a metre: the camper, 6 m long and 2.8 m high, is 2 px, 3 x 2, 6 x 4, 9 x 6 and 13 x 9 (drawn a little high, and 5.6 m long, as it is seen partly from the
front); the road, 7 m wide, is 3-4 rows deep near us, foreshortened to under half. At the pull-out the people are 15 rows for 1.7 m; the parked camper stands behind them at about 3.5 px a metre, 20 x 15 with its roof up.

Light. The November sun comes up in the east-south-east, low on the right. Shadows run left, so the camper's lies on the road ahead of it, with the headlights' pool past that.

Helpers for later designs: `fog_step` (level banks of fog seen from above, sliding and repeating exactly), `far_ridge` with its `spill`, `land` (one piece of a wooded crest with a road on it),
`crowns` (small oaks and pines), `VAN` at five sizes, `PARKED`, `ONE` and `TWO` (two standing people with cups)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ouachita-sunrise-drive'
FRAMES, SPEED = 48, 200
META = {"title": "Ridge Road", "category": "nature",
        "description": "Sunrise on the crest of the Ouachitas: a small camper follows the ridge road above a sea of fog, with russet ridges standing out of it like islands. "
                       "#arkansas #roadtrip #pixelart"}
# the series' dark text pair: the sky behind the clock is already pale
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({
    # ---- from the series' opener, hawksbill_crag.py
    'ar_dawn': pk.make_ramp(['#33456A', '#5C7296', '#8C9EB8', '#C2B8BA', '#F0CCAA', '#FFEBCB']),
    'ar_oak': pk.make_ramp(['#26203C', '#4E2E40', '#883F34', '#C0652F', '#EA9C48', '#FFDC92']),
    'ar_pine': pk.make_ramp(['#0E1C2A', '#183440', '#2A5048', '#4A6E4A', '#829258', '#C6C286']),
    'ar_bark': pk.make_ramp(['#191524', '#322A36', '#544642', '#7E6854', '#B0946E', '#E6CC9C']),
    'ar_slate': pk.make_ramp(['#121826', '#263044', '#424E62', '#687280', '#9CA09E', '#D8D0BC']),
    'ar_hay': pk.make_ramp(['#30304A', '#625650', '#987C50', '#C8A45C', '#E8CC86', '#FFF0C0']),
    'ar_gravel': pk.make_ramp(['#2A2E3E', '#50545E', '#7E7C7A', '#AEA490', '#D8C8A6', '#F8EACA']),
    'ar_steam': pk.make_ramp(['#3E4868', '#6A7694', '#9CA4B4', '#CEC8C2', '#F2DEBC', '#FFF6E2']),
    'ar_iron': pk.make_ramp(['#0C0E18', '#1E222E', '#363C46', '#585E64', '#8C8A82', '#CEC2A4']),
    'ar_white': pk.make_ramp(['#38425E', '#6A7896', '#9EA8BA', '#CED0CE', '#F0E8D6', '#FFFAEC']),
    'ar_lamp': pk.make_ramp(['#38202E', '#80442E', '#CC7C30', '#FAB648', '#FFDE8E', '#FFF8E0']),
    'ar_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'ar_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'ar_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'ar_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'ar_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'ar_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'ar_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'ar_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    'ar_wood': pk.make_ramp(['#1A1622', '#382C32', '#5E4A40', '#8C6E50', '#BE9C6E', '#ECD4A2']),
    # ---- this ridge's own
    # fog at sunrise: violet in its hollows (0-2), mauve rose (3-5), peach (6-8), cream where the sun lies on it (9-10)
    'ar_ouachita_fog': pk.make_ramp(['#54507E', '#84709E', '#B88CA8', '#E2AAA0', '#F8CC9E', '#FFECC6']),
    # the road: violet grey in shade, warm where the sun lies along it
    'ar_ouachita_road': pk.make_ramp(['#262640', '#443F56', '#6A5F6E', '#97837E', '#CDAA88', '#FBDCA6']),
})
FINE = ('ar_dawn', 'ar_ouachita_fog', 'ar_steam')         # quarter steps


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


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


# ---- the elk


# ---- the two views

# far: ridges beyond the road, far to near: crest (column, row), how rough, how much air is over it, the row its fog starts, the fog's colour there
# strips: the road in four pieces, far to near, each coming over a rise and running down toward us: (column, row, pixels a metre) along its middle
PLAN = {
    True: dict(
        horizon=15, still=0, dim=2.7, sun=(57.5, 14.5), sky=((0, 2.0), (5, 3.8), (10, 6.2), (15, 8.4)),
        far=[dict(crest=((-2, 16.6), (12, 15.6), (26, 16.4), (40, 15.8), (48, 15.6), (66, 15.6)), rough=0.4, air=0.60, fog=17.6, tone=7.6),
             dict(crest=((-2, 18.2), (10, 17.6), (22, 18.6), (31, 19.6), (40, 21.5), (66, 24)), rough=0.55, air=0.40, fog=20.4, tone=7.0),
             dict(crest=((-2, 21.4), (7, 20.8), (11, 21.4), (14, 23.6), (19, 24.0), (22, 22.4), (28, 21.4), (38, 22.6), (46, 26), (66, 32)), rough=1.2, air=0.16, fog=29.0, tone=6.0, spill=(16.5, 23.4))],
        strips=[((61, 19.0, .30), (54, 19.8, .4), (47, 22.4, .5)),
                ((52, 23.6, .7), (45, 24.4, .85), (37, 28.4, 1.0)),
                ((43, 27.6, 1.2), (36, 28.4, 1.5), (30, 30.2, 1.7), (19, 34.4, 1.9)),
                ((29, 38.0, 2.0), (22, 39.0, 2.2), (14, 41.4, 2.4), (5, 45.2, 2.6), (-8, 51, 3))],
        foot=((-2, 53), (14, 50), (22, 48.5), (27, 44), (32, 43), (37, 41.5), (41, 36), (47, 34.5), (52, 32.5), (56, 27.5), (62, 25.5), (66, 23)), isle=((42, 50), (46, 46.4), (52, 45.0), (59, 45.6), (66, 44.6)),
        near=((-2, 47), (12, 47.6), (30, 50), (44, 54), (54, 59), (60, 64)), people=True),
    False: dict(
        horizon=30, still=29, dim=2.9, sun=(57.5, 28.5), sky=((0, 3.4), (12, 3.7), (20, 4.4), (26, 5.8), (31, 8.4)),
        far=[dict(crest=((-2, 31.4), (12, 30.6), (26, 31.4), (40, 30.8), (48, 30.6), (66, 30.6)), rough=0.4, air=0.60, fog=32.4, tone=7.6),
             dict(crest=((-2, 33.2), (10, 32.6), (22, 33.4), (31, 34.4), (40, 36), (66, 38)), rough=0.55, air=0.40, fog=35.4, tone=7.0),
             dict(crest=((-2, 36.0), (5, 35.4), (9, 36.0), (12, 38.2), (17, 38.6), (20, 37.0), (26, 36.0), (32, 37.0), (40, 41), (66, 47)), rough=1.2, air=0.16, fog=43.0, tone=6.0, spill=(14.5, 38))],
        strips=[((62, 33.6, .30), (56, 34.4, .4), (49, 37.0, .5)),
                ((54, 38.0, .7), (47, 38.8, .85), (39, 43.0, 1.0)),
                ((45, 42.0, 1.2), (38, 42.8, 1.5), (32, 44.8, 1.7), (21, 49.2, 1.9)),
                ((32, 52.4, 2.0), (25, 53.4, 2.2), (16, 55.8, 2.4), (6, 59.4, 2.6), (-8, 65, 3))],
        foot=((-2, 76), (14, 70), (24, 67), (30, 61), (36, 58.5), (40, 56), (44, 51), (50, 49.5), (54, 47), (58, 42.5), (63, 40), (66, 38)), isle=((50, 60), (54, 57.4), (59, 56.4), (66, 56)),
        near=None, people=False),
}


def loop_noise(x, y, sx, sy, cells, seed):
    """Value noise that repeats every `cells` cells of width sx along x: the grain of the fog, which slides with it and comes round exactly."""
    fx, fy = x / sx, y / sy
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = ease(fx - x0), ease(fy - y0)
    v = lambda i, j: _hash(np.mod(i, cells), j, seed)
    return (v(x0, y0) * (1 - tx) + v(x0 + 1, y0) * tx) * (1 - ty) + (v(x0, y0 + 1) * (1 - tx) + v(x0 + 1, y0 + 1) * tx) * ty


def mixed(out, col, a, levels=12):
    a = np.round(np.clip(a, 0, 1) * levels)[..., None] / levels
    return out * (1 - a) + col * a


def light(p):
    """How far the light has warmed, 0..1: up slowly and back, once a loop."""
    return float(0.5 - 0.5 * np.cos(2 * np.pi * (p - 2) / BEATS))


BANKS = (0.0, 2.6, 5.6, 9.4, 14.0, 19.6, 26.0, 33.0, 41.0, 50.0)     # rows below the horizon at which one bank of fog ends against the next


def fog_step(P, p, tone, seed):
    """The fog's colour at each pixel. It lies in long level banks, closer together far off: each has a pale back that the sun lies along and sinks to rose and violet before the next one begins."""
    d = YY - P['horizon']
    x = XX + 64 * p / BEATS
    out = np.zeros((N, N))
    edges = [b + (0.16 * b ** 0.75 + 0.3) * 2.0 * (loop_noise(x + 23 * j, 0 * XX, 16, 1, 4, 201 + j) - 0.5) for j, b in enumerate(BANKS)]
    for j in range(len(BANKS) - 1):
        t = (d - edges[j]) / np.maximum(edges[j + 1] - edges[j], 1)
        body = 0.35 + 0.65 * loop_noise(x + 11 * j, 0 * XX, 16, 1, 4, 221 + j)       # a bank is stronger in places and melts away in others
        v = body * (1.25 - 2.5 * np.clip(t, 0, 1) ** 0.7)
        out = np.where(d >= edges[j], v, out)
    grain = loop_noise(x, d * 1.0, 8, 1.3, 8, seed) - 0.5
    sx, sy = P['sun']
    warm = np.exp(-(((XX - sx) / 24) ** 2 + ((YY - sy) / 17) ** 2))
    return tone - P['dim'] - 0.045 * d.clip(0) - 0.035 * (sx - XX).clip(0) + 1.7 * warm * (0.8 + 0.35 * light(p)) + 1.15 * out + 0.8 * grain + 0.4 * light(p)


def fog_colour(P, p, tone, seed):
    return colours('ar_ouachita_fog', whole(np.clip(fog_step(P, p, tone, seed), 0, 9.6), 2))


def sky(P, p):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    sx, sy = P['sun']
    d = np.hypot((XX - sx) * 0.7, (YY - sy) * 1.3)
    return s + 2.0 * np.clip(1 - d / 15, 0, 1) ** 1.3


def far_ridge(out, P, R, i, p):
    """A long wooded ridge and the fog lying against it."""
    crest = np.round(curve(R['crest'], XX) + R['rough'] * (vn(XX, 0 * XX, 2.3, 11 + i) - 0.5) + 0.7 * R['rough'] * (vn(XX, 0 * XX, 7.0, 15 + i) - 0.5))
    if i == 0:                                                  # the last ridge is a level line under the sun
        crest = np.maximum(crest, P['horizon'] + 1)
    on = YY >= crest
    T = Tones()
    T.put(on, 'ar_oak', 2.1 + 1.8 * (vn(XX, YY * 1.6, 2.0, 21 + i) - 0.5) + 0.02 * XX)
    rise = np.roll(crest, 1, axis=1) - crest                        # where the crest steps up toward the sun it catches more of it
    T.put(on & (YY < crest + 1), 'ar_oak', 6.3 + 0.03 * XX - 0.6 * rise + 0.5 * light(p) + 1.4 * (vn(XX, 0 * XX, 3.0, 25 + i) - 0.5))
    im = np.zeros((N, N, 3))
    T.lay(im)
    haze = fog_colour(P, 0, R['tone'], 5)
    im = im * (1 - R['air']) + haze * R['air']
    out = np.where(on[..., None], im, out)
    top = R['fog'] + 1.0 * (loop_noise(XX + 64 * p / BEATS, 0 * XX, 16, 1, 4, 31 + i) - 0.5) * 2 + 0.6 * np.sin(2 * np.pi * (p / BEATS + i / 3))
    if 'spill' in R:                                                # the fog behind stands higher and pours through the low place
        sx, sy = R['spill']
        x = (XX - sx - 0.5 * (YY - sy)) / (4.6 + 0.55 * (YY - sy).clip(0))
        run = vn(XX * 1.3, (YY - sy) * 0.55 - 5 * 0, 1.7, 41)
        flow = loop_noise((YY - sy) - 16 * p / BEATS, XX * 1.0, 4, 1.6, 4, 43)
        a = np.clip(1.35 - np.abs(x) - 0.25 * run, 0, 1) * np.clip((YY - sy + 2.5) / 1.5, 0, 1) * (0.62 + 0.38 * flow)
        out = mixed(out, colours('ar_ouachita_fog', whole(R['tone'] - 0.9 + 1.6 * flow, 2)), a)
    return mixed(out, fog_colour(P, p, R['tone'], 51 + i), (YY - top) / 2.4)


def along(strip, q):
    """The place at q (0 far .. 1 near) along a strip: column, row, pixels a metre."""
    t = np.linspace(0, 1, len(strip))
    return tuple(float(np.interp(q, t, [s[i] for s in strip])) for i in range(3))


def crowns(T, spots, seed, dark=0.0, calm=1.0):
    """Small wind-bent oaks as rounded billows, far to near, lit from the sun's side: (column, row, radius)."""
    for i, (x, y, r) in enumerate(sorted(spots, key=lambda q: q[1])):
        a, b, c = (float(_hash(i, k, seed)) for k in (1, 2, 3))
        u, v = (XX - x) / (r * (1.15 + 0.3 * a)), (YY - y) / (r * (0.85 + 0.2 * b))
        on = u * u + v * v < 0.8 + 0.5 * vn(XX, YY, 1.6, seed + i)
        edge = on & (~shifted(on, 0, 1) | ~shifted(on, -1, 0)) & (u - v > 0.4)
        if c < 0.12 * calm:
            T.put(on, 'ar_pine', 2.4 + 1.8 * (0.6 * u - 0.8 * v) - dark)
        else:
            T.put(on, 'ar_oak', 3.0 - 0.3 * calm + 1.0 * calm * (a - 0.5) + 1.5 * (0.65 * u - 0.75 * v) - dark + calm * (2.6 * b * (b > 0.35)) * edge)


def strip_mask(strip, wide, off=0.0):
    pts = np.array([along(strip, q) for q in np.linspace(0, 1, 60)])
    pts = pts[np.argsort(pts[:, 0])]
    mid = np.interp(XX, pts[:, 0], pts[:, 1], left=np.nan, right=np.nan)
    sc = np.interp(XX, pts[:, 0], pts[:, 2])
    return mid, sc


SEEDS = (83, 90, 97, 152)
_LAND = {}


def land(art, i):
    """One piece of the long ridge: (behind the road, the road, in front of it), each as colours and a mask, and how much fog lies on it at its foot."""
    if (art, i) in _LAND:
        return _LAND[art, i]
    P = PLAN[art]
    strip = P['strips'][i]
    mid, sc = strip_mask(strip, 1)
    half = np.maximum(0.55, 0.62 * sc)                              # half the road's depth in rows
    A, B, C = Tones(), Tones(), Tones()
    x0, x1 = min(s[0] for s in strip), max(s[0] for s in strip)
    step = lambda x: float(np.interp(x, [s[0] for s in strip][::-1], [s[2] for s in strip][::-1]))
    row = lambda x: float(np.interp(x, [s[0] for s in strip][::-1], [s[1] for s in strip][::-1]))
    # the woods on the far side of the road
    sp, x, k = [], x1 + 1, 0
    while x > x0 - 1:
        s = step(x)
        h = s * (1.0 + 1.5 * float(_hash(k, i, 61)) ** 1.5)
        sp.append((x, row(x) - 0.62 * s - 0.35 * h, max(0.7, 0.55 * h)))
        x -= max(1.0, 1.7 * s * (0.7 + 0.7 * float(_hash(k, i, 62))))
        k += 1
    crowns(A, sp, 63 + 7 * i, 0.5, (0.3, 0.55, 0.85, 1.0)[i])
    ok = ~np.isnan(mid)
    m = np.where(ok, mid, 99)
    A.put(ok & (YY >= np.round(m - half - 1)) & (YY <= m), 'ar_oak', 3.0)
    road = ok & (YY >= np.round(m - half)) & (YY <= np.round(m + half - 0.5))
    B.put(road, 'ar_ouachita_road', 4.4 + 0.025 * XX + 0.6 * (vn(XX, YY * 2, 3.0, 71) - 0.5))
    B.put(road & (YY == np.round(m + half - 0.5)), 'ar_hay', 7.4)
    if i == 3:
        B.put(road & (YY == np.round(m - 0.3)), 'ar_ouachita_road', 6.0 + 0.02 * XX)
    # the slope on our side, woods all the way down
    sp, k, y = [], 0, 0.0
    while y < 30:
        x = x1 + 1 + 0.9 * y
        while x > x0 - 3:
            s = max(0.6, step(x) * (1 + y * 0.02))
            a, b = float(_hash(k, i, 81)), float(_hash(k, i, 82))
            r = max(0.8, 0.95 * s * (0.75 + 0.5 * a))
            yy = row(x) + 1.05 * max(0, x - x1) + 0.62 * s + 1.1 * r + y + 1.2 * (b - 0.5) * s
            if yy < float(curve(P['foot'], x)) + 5:
                sp.append((x, yy - (1.0 * s if a > 0.82 and y == 0 else 0), r))
            x -= r * 1.55
            k += 1
        y += max(1.0, 1.1 * step((x0 + x1) / 2))
    under = ok & (YY > np.round(m + half - 0.5)) & (YY < curve(P['foot'], XX) + 5)
    C.put(under, 'ar_oak', 2.0 + 1.4 * (vn(XX, YY, 2.0, 85) - 0.5))
    if i < 2:                                                  # far off the woods are soft drifts, no single crowns
        sp = [q for q in sp if q[1] < row(q[0]) + 1.6]
        C.put(under | (C.step < -1), 'ar_oak', 3.5 + 0.2 * i + 4.4 * (vn(XX + 0.5 * YY, YY * 0.9, 2.3, 87 + i) - 0.5) - 0.05 * (YY - m))
        far = (XX > x1) & (YY > row(x1) + 1.05 * (XX - x1) + 1) & (YY < curve(P['foot'], XX) + 5) & (XX < x1 + 16)
        C.put(far, 'ar_oak', 3.5 + 0.2 * i + 4.4 * (vn(XX + 0.5 * YY, YY * 0.9, 2.3, 87 + i) - 0.5))
    crowns(C, sp, SEEDS[i], 0.0, (0.3, 0.55, 0.85, 1.0)[i])
    out = []
    for T in (A, B, C):
        im = np.zeros((N, N, 3))
        T.lay(im)
        out.append((im, T.step >= 0))
    _LAND[art, i] = out + [np.where(ok, mid, np.where(XX > x1, row(x1) + (XX - x1) * 0.9, row(x0)))]
    return _LAND[art, i]


def island(out, P, p):
    """The top of a lower ridge on our side, standing out of the fog: long, level, wooded."""
    pts, sp = P['isle'], []
    x, k = pts[-1][0], 0
    for lift in (0.0, 1.6, 3.0):
        x = pts[-1][0]
        while x > pts[0][0]:
            a = float(_hash(k, 7, 301))
            r = 1.1 + 0.8 * a
            sp.append((x, float(curve(pts, x)) + 0.5 * r + lift, r))
            x -= 1.5 * r
            k += 1
    T = Tones()
    crowns(T, sp, 311, 0.3)
    im = np.zeros((N, N, 3))
    T.lay(im)
    on = T.step >= 0
    out = np.where(on[..., None], im * 0.88 + fog_colour(P, 0, 6, 5) * 0.12, out)
    top = curve([(x, y + 3.4) for x, y in pts], XX) + 1.6 * (loop_noise(XX + 64 * p / BEATS, 0 * XX, 16, 1, 4, 97) - 0.5) - 0.8 * np.sin(2 * np.pi * p / BEATS)
    return mixed(out, fog_colour(P, p, 6.0, 95), np.where(XX > pts[0][0] - 1, (YY - top) / 2.4, 0))


# ---- the camper: cream, a teal stripe, headlights on; it comes toward us and to the left
VAN = {
    'big': ['....wwwwwwww.',
            '..CwwwwwwwwwC',
            '.cgGcggGcccgw',
            '.gGgcgGgcccgw',
            'cccwwwwwwwwwW',
            'LLttTTTTTTTTt',
            'LLcccccccccCw',
            '.kkcccccckkc.',
            '.kk......kk..'],
    'mid': ['..wwwwwwC',
            '.cgcggcgw',
            'cccwwwwwW',
            'LttTTTTTt',
            '.kcccccck',
            '.k.....k.'],
    'small': ['.wwwwC',
              'cgcggW',
              'lttTTt',
              '.kccck'],
    'far': ['.wC', 'ltT'],
    'dot': ['lw'],
}
VAN_BASE = VAN_INK = dict(w=('ar_white', 8.2), C=('ar_white', 9.4), W=('ar_white', 9.6), c=('ar_white', 6.4), g=('ar_slate', 2.6), G=('ar_slate', 6.0), t=('ar_cloth_teal', 3.6), T=('ar_cloth_teal', 5.0),
               l=('ar_lamp', 8.4), L=('ar_lamp', 7.0), k=('ar_slate', 0.8))

# ---- the pull-out near us: a second camper with its roof up, two people with cups

PARKED = ['..rrrrrrrrrrrrrrrrr.',
          '...ddDDDDdDDDDdDDDD.',
          '....dDmmmDDmmmDDDDd.',
          '....ddDDDdDDDDdDDDD.',
          '...wwwwwwwwwwwwwwwwC',
          '..cGgccgggGcoOOoccwC',
          '.cGggccggGgcOOOoccwC',
          '.cgggccgGggcoOOoccwC',
          'ccccccwwwwwwwwwwwwwW',
          'yyyyyYYYYYYYYYYYYYYY',
          'uuccccccccccccccccwW',
          'ucckkkcccccccckkkccc',
          '.ckkhkkcccccckkhkkc.',
          '..kkkkk......kkkkk..',
          '...kkk........kkk...']
PARKED_INK = dict(VAN_BASE, r=('ar_white', 7.0), D=('ar_cloth_yellow', 4.0), d=('ar_cloth_yellow', 2.8), m=('ar_slate', 3.0), o=('ar_lamp', 6.0), O=('ar_lamp', 7.4), y=('ar_cloth_yellow', 3.4), Y=('ar_cloth_yellow', 5.0),
                  h=('ar_slate', 6.0), u=('ar_slate', 6.4))
# two people looking at the sunrise, their faces lit by it: the near one lifts the cup to drink
ONE = {'hold': ['.hhhh..',
                'hhhhhh.',
                'hhsSSS.',
                'hhsSeS.',
                '.ssSSn.',
                '..sSS..',
                '.jjccJ.',
                'jjjjjJJ',
                'jjJjjSwW',
                'jjjJJSwW',
                '.jjjjJ.',
                '.pppPP.',
                '.pp.PP.',
                '.pp.PP.',
                '.bbb.BB']}
ONE['drink'] = ONE['hold'][:4] + ['.ssSSwW', '..sSSwW', '.jjccSJ', 'jjjjJJJ', 'jjJjJJ.', 'jjjjjJ.'] + ONE['hold'][10:]
TWO = {'hold': ['..kkkk.',
                '.kKkKKk',
                '.wwwwWW',
                '.hhsSS.',
                '.hsSeS.',
                '..sSSSn',
                '...sSS.',
                '.jjccJ.',
                'jjjjjJJ',
                'jjJjjSwW',
                'jjjJJSwW',
                '.jjjjJ.',
                '.pppPP.',
                '.pp.PP.',
                '.bbb.BB']}


# where the camper is at each pose of its drive: strip, place along it, rows it is still below the rise, its look; nothing while it is out of sight
def _drive():
    out = [None]
    out += [(0, q, 0, 'dot') for q in (0.1, 0.4, 0.7, 0.95)]
    out += [(1, 0.05, 1, 'far')] + [(1, q, 0, 'far') for q in (0.1, 0.28, 0.46, 0.64, 0.82, 1.0)]
    out += [(2, 0.06, 2, 'small')] + [(2, q, 0, 'small') for q in (0.12, 0.26, 0.4)] + [(2, q, 0, 'mid') for q in (0.55, 0.7, 0.85, 1.0)] + [(2, 1.0, 4, 'mid')]
    out += [None, (3, 0.17, 6, 'big'), (3, 0.19, 3, 'big')] + [(3, 0.23 + 0.11 * q, 0, 'big') for q in range(8)]
    return out


DRIVE = _drive()
FIRST = 26                                                          # the pose of the drive that frame 0 shows


def camper(p, art):
    """The strip it is on, its column, row, how far it is still below the rise, and its look, or nothing while it is out of sight."""
    at = DRIVE[(p + FIRST) % BEATS]
    if at is None:
        return None
    x, y, _ = along(PLAN[art]['strips'][at[0]], at[1])
    return at[0], x, y, at[2], at[3]


TWO['drink'] = TWO['hold'][:5] + ['..sSSwW', '...SSwW', '.jjccSJ', 'jjjjJJJ', 'jjJjJJ.', 'jjjjjJ.'] + TWO['hold'][11:]
INK_ONE = dict(h=('ar_hair', 1.2), s=('ar_skin', 2.6), S=('ar_skin', 4.0), n=('ar_skin', 4.6), e=('ar_hair', 0.0), c=('ar_white', 7.0), j=('ar_cloth_red', 3.0), J=('ar_cloth_red', 5.0), w=('ar_white', 8.0), W=('ar_white', 9.6),
               p=('ar_denim', 2.4), P=('ar_denim', 4.4), b=('ar_bark', 1.6), B=('ar_bark', 3.4))
INK_TWO = dict(h=('ar_hair', 6.4), k=('ar_cloth_teal', 3.4), K=('ar_cloth_teal', 5.4), s=('ar_skin', 6.6), S=('ar_skin', 8.2), n=('ar_skin', 8.8), e=('ar_hair', 0.4), c=('ar_cloth_teal', 5.0), j=('ar_cloth_navy', 3.0), J=('ar_cloth_navy', 5.0),
               w=('ar_white', 8.0), W=('ar_white', 9.6), p=('ar_wood', 3.0), P=('ar_wood', 5.0), b=('ar_bark', 1.6), B=('ar_bark', 3.4))


FLOCK = [(0, 0, 0), (-7, 2, 1), (-15, 0, 2), (-22, 1, 0)]
BIRD = [['k..k', '.kk.'], ['kk..', '..kk'], ['.kk.', 'k..k']]
SIPS = {'ONE': range(8, 13), 'TWO': range(19, 24)}


def steam(out, x, y, p):
    """A thin column that leans a little and thins away as it climbs; its grain rises by its own length in half a loop."""
    h = y - YY
    lean = x + 0.12 * h + 0.8 * np.sin(h * 0.75 - 4 * np.pi * p / BEATS) * np.clip(h / 4, 0, 1)
    a = np.clip(1.1 - np.abs(XX - lean) / (0.7 + 0.10 * h.clip(0)), 0, 1) * (h >= 0) * np.clip(1 - h / 8, 0, 1) * 0.8
    return mixed(out, colours('ar_steam', np.full((N, N), 8.6)), a, 10)


def flock(out, P, p):
    """Four birds cross once a loop, 96 columns: each is off the panel when it starts again. On the face they sink behind the ridge."""
    T = Tones()
    for i, (dx, dy, ph) in enumerate(FLOCK):
        x = (dx + 3 * p + 20) % 96 - 8
        T.sprite(BIRD[(p // 2 + ph) % 3], x, (9 - 0.05 * x if P['people'] else 29 + 0.55 * max(0, x - 38)) + (dy if P['people'] else dy // 2), dict(k=('ar_slate', 2.4)))
    T.step[YY < P['still'] - 1] = -1
    T.name[YY < P['still'] - 1] = -1
    T.lay(out)
    return out


def pull_out(out, P, p):
    T = Tones()
    edge = np.round(curve(P['near'], XX) + 1.4 * (vn(XX, 0 * XX, 3.0, 401) - 0.5))
    on = YY >= edge
    T.put(on, 'ar_gravel', 3.7 + 0.03 * XX + 1.1 * (vn(XX, YY * 2.0, 3.0, 403) - 0.5))
    T.put(on & (YY < edge + 1), 'ar_hay', 6.4 + 1.6 * (vn(XX, 0 * XX, 2.0, 405) - 0.5))
    # the sun is low on the right: long shadows lie to the left
    for x0, x1, y0, slope in ((8, 24, 61.5, .10), (18, 34, 62.5, .08), (-6, 15, 58.5, 0)):
        y = y0 - slope * (x1 - XX)
        T.lift(on & (XX >= x0) & (XX <= x1) & (np.abs(YY - y) <= 0.9 + 0.02 * (x1 - XX)), -1.7)
    T.sprite(PARKED, -5, 58, PARKED_INK)
    a, b = ('drink' if p in SIPS['ONE'] else 'hold'), ('drink' if p in SIPS['TWO'] else 'hold')
    T.sprite(ONE[a], 21, 61, INK_ONE)
    T.sprite(TWO[b], 31, 62, INK_TWO)
    T.lay(out)
    if a == 'hold':
        out = steam(out, 27.6, 54, p)
    if b == 'hold':
        out = steam(out, 37.6, 55, p)
    return out


def scene(art, p=0):
    P = PLAN[art]
    sx, sy = P['sun']
    out = colours('ar_dawn', whole(np.clip(sky(P, p), 0, 10), 4))
    d = np.hypot(XX - sx, YY - sy)
    out[d < 4.2] = colours('ar_lamp', np.full((N, N), 8.0))[d < 4.2] * 0.5 + out[d < 4.2] * 0.5
    out[d < 2.95] = colours('ar_lamp', np.full((N, N), 9.8))[d < 2.95]
    for i, R in enumerate(P['far']):
        out = far_ridge(out, P, R, i, p)
    out = flock(out, P, p)
    at = camper(p, art)
    for i in range(4):
        (a, am), (b, bm), (c, cm), mid = land(art, i)
        out[am] = a[am]
        out[bm] = b[bm]
        if at and at[0] == i:
            T = Tones()
            rows = VAN[at[4]]
            if i == 3 and not at[3]:                           # its shadow runs ahead of it on the road, and past that the headlights warm the ground
                lo = round(at[1]) - len(rows[0]) // 2
                S = Tones()
                road = bm
                S.put(road & (XX >= lo - 3) & (XX < lo + 12), 'ar_ouachita_road', 1.8)
                S.put(road & (XX >= lo - 7) & (XX < lo - 3), 'ar_ouachita_road', 7.4 - 0.4 * (lo - 3 - XX))
                S.lay(out)
            T.sprite(rows, round(at[1]) - len(rows[0]) // 2, round(at[2]) + at[3], VAN_INK)
            if at[3] and at[4] != 'mid':                       # coming up over the rise: the road hides its lower part
                T.name[(XX >= P['strips'][i][0][0] - 0.5) | (YY >= round(at[2]))] = -1
                T.step[T.name < 0] = -1
            T.lay(out)
            if i and not at[3]:                                # the headlights, still on
                r = (0, 1.2, 1.8, 3.4)[i]
                gx, gy = round(at[1]) - len(rows[0]) // 2 - 0.4, round(at[2]) - (0, 0, 1, 2.5)[i]
                g = np.clip(1.15 - np.hypot(XX - gx, (YY - gy) * 1.2) / r, 0, 1) * (0.8 * (XX < gx) + 0.0)
                out = mixed(out, colours('ar_lamp', np.full((N, N), 8.0)), g)
        out[cm] = c[cm]
        if at and at[0] == i and i in (1, 2):                  # small as it is there, no treetop may cut a wheel off it
            T.lay(out)
        # air over the farther pieces, and the fog that the slope stands in
        air = (0.34, 0.2, 0.08, 0.0)[i]
        if air:
            on = (am | bm | cm)
            keep = np.zeros((N, N), bool)
            if at and at[0] == i:
                keep = T.step >= 0
            out = np.where((on & ~keep)[..., None], out * (1 - air) + fog_colour(P, 0, 7, 5) * air, out)
    foot = curve(P['foot'], XX) + 2.2 * (loop_noise(XX + 64 * p / BEATS, 0 * XX, 16, 1, 4, 91) - 0.5) + 1.2 * (vn(XX, 0 * XX, 4.0, 92) - 0.5) + 0.7 * np.sin(2 * np.pi * p / BEATS)
    out = mixed(out, fog_colour(P, p, 6.0, 95), (YY - foot) / 3.0)
    out = island(out, P, p)
    if P['people']:
        out = pull_out(out, P, p)
    else:
        near = Tones()                                          # near oaks in the corner, which the road runs behind
        crowns(near, [(-1, 52.5, 3.4), (3.5, 54.5, 3.0), (0, 56.5, 3.6), (7.5, 55.5, 3.2), (3, 60, 3.6), (10, 59.5, 2.6), (10.5, 62, 3.0), (6, 63.5, 3.4), (0, 63.5, 3.6)], 523, 0.5, 0.45)
        near.lift((near.step >= 0) & (YY >= 0), 2.4 * (vn(XX, YY * 1.2, 2.4, 521) - 0.5))
        near.lay(out)
    return out


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'crest')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ar_dawn', i / 10))) for t in TEXT for i in range(33, 101)) >= 4.55
    skies = {'ouachita dawn': [(y, pk.shade('ar_dawn', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
