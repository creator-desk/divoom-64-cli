"""la-geria-vines: a grower prunes a vine in a hollow of black ash, and a long-eared dog comes a hollow nearer each time that back is turned; Spain, for 16 February 2029, on a 64x64 LED panel.

The picture. A slope of black volcanic ash on Lanzarote, seen from slightly above, with rows of round hollows running up to rust-red cones. Each hollow has a low curved wall of stones that opens the same way, toward the lower left, and one low vine off the middle. In the nearest hollow a grower in a pale hat and a pistachio waistcoat kneels at an old vine with three buds just opening. Low afternoon sun comes from the left.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The dog looks over the rim of its hollow. The grower lays a cutting on the pile behind them and looks round: an empty hollow. Two ears rise one hollow nearer. Another cutting, another look, with a hand over the eyes: nothing. Then the pile of cuttings has ears. The grower turns, sees only twigs, and whistles far out over the slope; the dog comes up out of the pile right in front of them, its tail beating up the ash.

How the loop closes. The dog throws the two new cuttings about, so the pile is as low as it was at first. The grower laughs, scratches the dog's chin and points home; the dog runs back past the near hollow into its own, in view all the way, the grower turns to the vine again, and the ears come up over the rim: the first frame. The cuttings come from behind the vine, which itself does not change.

The wind. Thin wisps of ash run to the left along the rims, one round a loop.

The face. Clock and date stand on the plain sky, which never changes. The slope is seen flatter than in the art and the cones are lower. Nothing changes at x 10-54 above row 28.

Facts, from written sources (FAO, Agricultural Systems in Jable and Volcanic Sands in Lanzarote; Lanzarote and Chinijo Islands Geopark, La Geria; the Lanzarote wine council's brochure). Vines grow in pits dug through the volcanic lapilli of the eruptions of 1730 to 1736 down to the soil, each sheltered from the steady wind by a half-round dry stone wall about 0.6 to 0.7 m high.

Where it departs from them. Pits are given as about 3 m across and 1 to 2.5 m deep; the near one is drawn about 2 m across at the grower's scale and its wall about 0.3 m high, so that person, vine and wall fit. The walls are paler than the dark lava they are built of, for the sun on their upper edge. The dog is a podenco in kind, a rust and white hound with tall ears, and no portrait of the breed.

Sizes. The grower kneels 30 rows high, about 25 px to the metre, the head with its hat 12 rows; the dog sits 20 rows high beside them and shows 9 rows over the rim of its own hollow.

Set here: the ramps sp_tradesky, sp_podenco, sp_picon, sp_pistachio; `cones`, `ash`, `hollow` (one ring lifted row by row makes the wall), `small_vine`, `vine`, `pile`, `rises` (a head over a rim), `dog`, `dust`, `wind`, `head`, `limb`, `reach`, `grower`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'la-geria-vines'
FRAMES, SPEED = 48, 200
META = {"title": "Vines in Black Ash", "category": "nature",
        "description": "Round hollows in black volcanic ash on Lanzarote, each with a curved stone wall and one old vine coming into bud. A grower prunes, and a long-eared dog creeps nearer every time that back is turned. #lanzarote #vines #pixelart"}
# the series' dark text pair, for a light sky
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'sp_tradesky': pk.make_ramp(['#3C4E8E', '#6C80B8', '#98AAD2', '#C2CCDC', '#EAE0D0', '#FFEFCC']),      # sky in the trade wind, away from the sun: periwinkle (0-4), milky blue (5-6), pale straw haze at the horizon (8-10)
    'sp_podenco': pk.make_ramp(['#35142A', '#6E2E30', '#B8562E', '#E08848', '#F6BE84', '#FFE8C8']),      # a rust and white podenco, a long-eared island hound: wine shade (0-2), rust (4-5), sunlit (6-8)
    'sp_picon': pk.make_ramp(['#12101E', '#262434', '#423E4C', '#696470', '#9C949A', '#DACFC4']),      # black volcanic ash with a low sun on it: blue black (0-2), warm slate (4-5), silver sheen (7-8), pale dust (10)
    'sp_pistachio': pk.make_ramp(['#24402E', '#4A7440', '#82A850', '#B2D070', '#DCEEA0', '#F8FCD8']),      # a quilted pistachio waistcoat: green shade (0-2), pistachio (5-6), pale edge (8-10)
    # ---- the series' own, unchanged
    'sp_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'sp_redearth': pk.make_ramp(['#30204A', '#5C3254', '#944A42', '#C0704E', '#E0A276', '#F8D8AE']),
    'sp_newgrass': pk.make_ramp(['#2C2652', '#48486A', '#5A7854', '#92A652', '#D0CA78', '#F6EAB6']),
    'sp_drystone': pk.make_ramp(['#3A3454', '#645C7C', '#968C98', '#C2B4A8', '#E4D4B8', '#FCF2DA']),
    'sp_corkbark': pk.make_ramp(['#2A1626', '#562C2E', '#8A4A38', '#B87454', '#D8A684', '#F2DAC0']),
    'sp_sheep': pk.make_ramp(['#54466C', '#8C7C9C', '#C0B0BA', '#E4D4C4', '#F8ECD2', '#FFFAE8']),
    'sp_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
    'sp_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sp_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'sp_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'sp_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'sp_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'sp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sp_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
# drawn in quarter steps
FINE = ()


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


# ---- the plan of each version
# horizon: the row where the slope begins; flat: height of a hollow for its width; A, B: the two hollows on the left (middle column, middle row, half width); far: those that nobody uses
PLAN = {
    True: dict(horizon=16, flat=.5, A=(13, 36, 10.5), B=(5, 51, 14.5),
               far=[(58, 37, 9.5), (39, 28.6, 6.6), (60, 26.4, 5.6), (22, 26.6, 5.6), (3, 26.8, 5.8)],
               rows=[(21.6, 3.2, 12, 8), (19, 2.0, 9, 2), (17.4, 1.3, 7, 5)]),
    False: dict(horizon=32, flat=.42, A=(13, 44, 10.5), B=(5, 56, 14.5),
                far=[(59, 45, 9), (52, 38.6, 4.6), (27, 38.2, 4.4), (3, 38.4, 4.6), (63, 38.2, 4)],
                rows=[(35, 2.2, 10, 8), (33.4, 1.3, 7, 2)]),
}
NEAR = (46, 57, 23)
SKY = {True: [(0, 3.0), (6, 4.4), (12, 6.8), (17, 8.2)], False: [(0, 2.7), (12, 3.5), (24, 4.6), (28, 6.2), (33, 7.8)]}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def merge(T, S, on=None):
    """Lay one painting over another, inside a mask if one is given."""
    for i, name in enumerate(S.names):
        m = (S.step >= 0) & (S.name == i)
        if on is not None:
            m &= on
        if m.any():
            T.put(m, name, S.step)


# ---- rust cones behind: crest lines by hand, a lit left flank, a shaded right one, gullies that run down from the rim
CONES = [([(-6, 17), (0, 12), (5, 8), (8, 7), (12, 8), (15, 7), (20, 11), (28, 17)], 13, 4.6),
         ([(46, 17), (51, 12), (54, 8.6), (58, 8.6), (62, 8), (70, 14)], 60, 5.0),
         ([(16, 17), (24, 11), (30, 6), (34, 3.6), (37, 4.6), (40, 5), (43, 3.8), (47, 7), (54, 13), (60, 17)], 41, 5.6)]


def cones(T, art):
    dy, k = (PLAN[art]['horizon'] - 17, 1.0) if art else (33 - 17 * .62, .62)
    for i, (line, mid, v) in enumerate(CONES):
        top = np.round(curve(line, XX) * k + dy)
        on = (YY >= top) & (YY <= PLAN[art]['horizon'] + 1) & (XX >= line[0][0]) & (XX <= line[-1][0])
        d = YY - top
        edge = mid + (YY - top.min()) * .35 + 1.6 * (vn(YY, YY * 0, 2.0, 5 + i) - .5)
        lit = XX < edge
        fan = (XX - mid) / (np.maximum(d, 0) + 7.0) * 7.0                        # gullies spread toward the foot
        rib = vn(fan, YY / 9.0, 1.5, 60 + i) - .5
        T.put(on, 'sp_redearth', whole(np.where(lit, v + 1.2, v - 1.9) + 2.4 * rib - .05 * d, 1))
        T.put(on & (d < 1) & lit, 'sp_redearth', v + 2.6)
    # the broken mouth of the big one
    y = int(np.round(4.8 * k + dy))
    for x0, x1, r, v in ((36, 41, 0, 7.6), (37, 40, 1, 3.0), (38, 39, 2, 4.0)):
        T.put(box(x0, y + r, x1, y + r), 'sp_redearth', v)


# ---- the slope and its hollows
def ash(T, art):
    h = PLAN[art]['horizon']
    top = h + np.round(1.2 * np.sin(XX / 9.0 + 1.0) * .6)
    on = YY >= top
    d = np.clip((YY - h) / (63.0 - h), 0, 1)
    swell = vn(XX / 11.0, YY / (2.0 + 3.0 * d), 1.0, 71) - .5
    rake = vn(XX / 5.0 + YY * .3, YY / 1.1, 1.0, 72) - .5                      # fine combing by the wind
    T.put(on, 'sp_picon', whole(4.8 - .6 * d + 1.5 * swell + .9 * rake, 2))


def hollow(T, cx, cy, rx, flat, seed=0):
    """A round hollow scooped out of the ash: its left side in its own shade, its right side in the sun, a curved wall round the far right that opens to the lower left."""
    ry = rx * flat
    u, v = (XX - cx) / rx, (YY - cy) / ry
    r = np.hypot(u, v)
    if rx < 1.7:                                                              # the farthest: a dark dash with a pale stone at its upper right
        x, y = int(round(cx)), int(round(cy))
        T.dot(x, y, 'sp_picon', 1.8)
        T.dot(x + 1, y, 'sp_picon', 2.6)
        T.dot(x + 1, y - 1, 'sp_drystone', 6.0)
        T.dot(x + 2, y, 'sp_drystone', 5.0)
        return
    T.lift((r <= 1.0 + 1.5 / rx) & (r > 1.0) & (v > -.2), 1.0)
    on = r <= 1.0
    grain = vn(XX, YY, 1.7, 80 + seed) - .5
    T.put(on, 'sp_picon', whole(np.interp(u + .45 * v, [-1, -.45, -.1, .5, 1], [1.4, 1.3, 2.3, 4.2, 5.0]) + .8 * grain * (rx > 6), 2))
    tall = 1 if rx < 4 else 2 if rx < 9 else 3 if rx < 12 else 4 if rx < 18 else 6
    long = 1.6 if rx < 4 else 3.0 if rx < 9 else 3.4 if rx < 12 else 4.2 if rx < 18 else 5.6
    ang = np.arctan2(v, u)                                                    # -pi/2 is the far side, 0 the right
    wide = 1.1 if rx < 6 else 1.7 if rx < 12 else 2.2
    for j in range(tall + 1):
        ring = (r > 1.0) & (np.hypot((XX - cx) / (rx + wide), (YY - cy) / (ry + 1.02)) <= 1.0) & (ang > -1.98 + .07 * j) & (ang < .34 - .1 * j)
        if j == 0:
            T.lift(shifted(ring, 1, 1) & T.isa('sp_picon'), -1.6)             # its shade on the ash behind it
        c = ang * rx * .85 / long + .5 * (j // 2 % 2) + .3 * _hash(j // 2, seed, 90)
        stone = _hash(np.floor(c), j // 2, 91 + seed)
        joint = c - np.floor(c) < 1.0 / long
        if j < tall:
            val = np.where(joint & (tall > 2) & (j % 2 == 0), 3.8, 4.6 + 1.2 * stone + .7 * (ang < -.5)) - .5 * (j == 0)
            T.put(shifted(ring, 0, -j), 'sp_drystone', whole(val, 2))
        else:                                                                 # the upper side, in the sun; a stone is missing here and there
            keep = ring & ((stone > .16) | (tall < 3))
            T.put(shifted(keep, 0, -j), 'sp_drystone', whole(np.where(joint & (tall > 2), 6.0, (6.2 if rx < 4 else 7.0) + 1.4 * stone), 2))


def small_vine(T, x, foot, big, way=1):
    """A low bare vine: a crooked foot, two arms of unlike length, a pale bud or two."""
    if big < 4:
        return
    if big < 9:
        for dx, dy, v in ((0, 0, 3.0), (way, -1, 3.0), (-way, -1, 4.0)):
            T.dot(x + dx, foot + dy, 'sp_bark', v)
        T.dot(x + 2 * way, foot - 2, 'sp_newgrass', 6.0)
        return
    for dx, dy, v in ((0, 0, 2.4), (1, 0, 1.6), (0, -1, 4.4), (1, -1, 2.0), (2, -2, 2.4), (3, -2, 3.6), (4, -3, 3.0), (-1, -2, 4.4), (-2, -2, 4.0)):
        T.dot(x + way * dx, foot + dy, 'sp_bark', v)
    T.dot(x + way * 5, foot - 4, 'sp_newgrass', 6.6)


def vine(T):
    """The near vine: low, thick and crooked, dark against the lit wall, one long arm that runs out of the picture along the ground."""
    def arm_(pts, ra, rb, v):
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            n = len(pts) - 1
            on = thick(a, b, ra + (rb - ra) * i / n, ra + (rb - ra) * (i + 1) / n)
            T.put(on, 'sp_bark', v)
            T.lift(on & ~shifted(on, 1, 0) & ~shifted(on, 0, 1), 2.6)
    sun = (np.hypot((XX - 59) / 9.0, (YY - 57) / 7.0) < 1) & T.isa('sp_picon')
    T.lift(sun, 1.4)                                                          # the sun reaches the floor on this side
    T.put(thick((55, 60.4), (62, 60.4), .8, .6), 'sp_picon', 1.6)
    arm_([(57, 60), (56.4, 57.4), (58, 55), (57.4, 52)], 1.7, 1.2, 1.8)
    arm_([(58, 55), (61, 53.2), (63, 54), (66, 52.6)], 1.1, .8, 1.8)
    arm_([(57.4, 52.4), (54, 50.6), (52.6, 46.6)], .9, .5, 1.6)
    arm_([(57.6, 52.4), (59.4, 49.4), (61.4, 47.4)], .9, .5, 1.6)
    for x, y in ((52, 45), (62, 46), (62, 51)):                      # buds just open
        T.dot(x, y, 'sp_newgrass', 6.6)
        T.dot(x + 1, y, 'sp_newgrass', 4.0)
        T.dot(x, y - 1, 'sp_newgrass', 8.6)


# ---- the cuttings
CUTTINGS = {0: ['...........a...',
                '..a......ba....',
                'a..bb..bb..aaa.',
                '.bbccaacccbb...',
                'aaccbbccaaccbba'],
            1: ['....a..........',
                '.....bb....a...',
                '..a....bbba....',
                'a..bb..bb..aaa.',
                '.bbccaacccbb...',
                'aaccbbccaaccbba'],
            2: ['..........a....',
                '....a...bb.....',
                '.....bbb...a...',
                '.aa.bb.bbba....',
                'a..bb.cbb..aaa.',
                '.bbccaacccbb...',
                'aaccbbccaaccbba']}


def pile(T, count):
    T.put(thick((13, 62.4), (26, 62.4), .9, .7), 'sp_picon', 1.4)
    T.sprite(CUTTINGS[count], 12, 62, dict(a=('sp_corkbark', 7.6), b=('sp_corkbark', 5.6), c=('sp_corkbark', 2.6)))


FLYING = {21: [(9, 46, .5), (5, 53, 1.0)], 22: [(7, 51, -.5), (28, 55, .4)]}


def flying(T, p):
    for x, y, a in FLYING.get(p, ()):
        dx, dy = 2.4 * np.cos(a), 2.4 * np.sin(a)
        T.put(thick((x - dx, y - dy), (x + dx, y + dy), .5, .5), 'sp_corkbark', 5.6)


# ---- the dog, looking right
DINK = dict(r=('sp_podenco', 4.6), R=('sp_podenco', 6.4), d=('sp_podenco', 2.6), p=('sp_podenco', 2.4), w=('sp_sheep', 8.4), W=('sp_sheep', 5.0), e=('sp_hair', 0), n=('sp_hair', 0), c=('sp_paint_blue', 5.0), m=('sp_podenco', 1.8))
HEADS = {
    'A': ['.R..r....',
          '.Rr.rr...',
          '.Rp.rp...',
          '.RrrrrR..',
          '.Rrrerw..',
          '.RrrrwwWn',
          '..rrrwww.',
          '..ccc....',
          '..Rrww...',
          '.RRrrww..'],
    'B': ['.R...r.....',
          '.Rr..rr....',
          '.Rpr.rpr...',
          '.Rpr.rpr...',
          '..RrrrrR...',
          '..RrrrrwR..',
          '..RrrerwwW.',
          '..Rrrrwwwwn',
          '..drrrwwwW.',
          '...drrrW...',
          '...cccc....',
          '..RRrwww...',
          '..RRrwwww..'],
}
SIT = ['..R...r........',
       '..Rr..rr.......',
       '..Rpr.rpr......',
       '..Rpr.rpr......',
       '...RrrrrR......',
       '...RrrrrwR.....',
       '...RrrerwwW....',
       '...Rrrrwwwwwn..',
       '...drrrwwwwW...',
       '....drrrWm.....',
       '....cccc.......',
       '...RRrwww......',
       '..RRrrwwww.....',
       '..RRrrrwww.....',
       '.RRrrrrrww.....',
       '.RRrrrrrwW.....',
       '.RRrrrrrwd.....',
       'dRrrrrdrwd.....',
       'drrrrrdrw.d....',
       '.drrrd.ww.dd...']
JOY = [r for r in SIT]
JOY[6] = '...RrrmrwwW....'
JOY[9] = '....drrrWpp....'
RUN = {
    'big1': ['..r..R.........',
             '..rr.Rr........',
             '...rrRR........',
             '.wrerrrR.......',
             'nwwrrrrr.....rw',
             '.Wwwrccrrrrrrr.',
             '....wwRrrrrrr..',
             '....wwrrrrrrd..',
             '...ww.dddWrrr..',
             '..ww......dwrr.',
             '.ww.........dww'],
    'big2': ['..r..R.........',
             '..rr.Rr.......w',
             '...rrRR......r.',
             '.wrerrrR....rr.',
             'nwwrrrrr...rr..',
             '.Wwwrccrrrrrr..',
             '....wwRrrrrrr..',
             '.....wrrrrrrr..',
             '.....wwdddrrd..',
             '......wwdwwr...',
             '.......w.wd....'],
    'small': ['.r.R.......',
              '.rrRr.....w',
              'wrerr....r.',
              'nwwrccrrrr.',
              '..wwRrrrr..',
              '..w.dddrrd.',
              '.w......dw.'],
    'tiny': ['.r.R.....',
             '.rrR....w',
             'werrR..r.',
             'nwwcrrrr.',
             '..wrrrrd.',
             '.ww...dw.'],
}


def rises(T, kind, spot, x, up, flat):
    """The dog's head over the near rim of a hollow: `up` rows of it are seen, the rest is behind the rim."""
    cx, cy, rx = spot
    S = Tones()
    rows = HEADS[kind]
    rim = cy + rx * flat * np.sqrt(np.clip(1 - ((XX - cx) / rx) ** 2, 0, 1))
    foot = int(np.floor(cy + rx * flat * np.sqrt(max(0, 1 - ((x + 4 - cx) / rx) ** 2))))
    S.sprite(rows, x, foot + len(rows) - up, DINK)
    merge(T, S, YY <= rim)


# pose: where the dog is, and how many rows of it show
DOG_AT = {0: ('A', 9), 3: ('A', 10), 5: ('A', 4), 6: None, 9: ('B', 4), 10: ('B', 11), 12: ('B', 12), 13: ('B', 4), 14: None, 17: ('P', 4), 18: ('P', 7), 19: ('P', 5),
          21: ('S', 'joy'), 22: ('S', 'sit'), 23: ('S', 'joy'), 24: ('S', 'sit'), 25: ('S', 'joy'), 26: ('big1', 2), 27: ('small', 7), 28: ('tiny', 9), 29: None, 30: ('A', 4), 31: ('A', 9)}


def dog(T, art, p):
    q = at_pose(DOG_AT, p)
    if q is None:
        return
    plan = PLAN[art]
    k, up = q
    if k in 'AB':
        rises(T, k, plan[k], {'A': 9, 'B': 3}[k], up, plan['flat'])
    elif k == 'P':                                                            # behind the cuttings
        S = Tones()
        S.sprite(SIT, 13, 57 + len(SIT) - up, DINK)
        merge(T, S, YY <= 60)
    elif k == 'S':
        T.sprite(JOY if up == 'joy' else SIT, 11, 60, DINK)
        tail = [(10.6, 58), (8, 56), (7, 53)] if up == 'joy' else [(10.6, 58.6), (7.4, 58.4), (5, 56.4)]
        T.put(thick(tail[0], tail[1], .8, .7) | thick(tail[1], tail[2], .7, .5), 'sp_podenco', 5.4)
        T.dot(tail[2][0], tail[2][1], 'sp_sheep', 8.4)
    else:
        f = {'big1': 58, 'small': plan['B'][1] - 4, 'tiny': plan['A'][1] + 1}[k]
        T.sprite(RUN[k], up, int(f), DINK)


# ---- ash that the tail and the wind lift
def dust(T, p):
    if 21 <= p <= 26:
        s = (p - 21) / 5.0
        n = vn(XX - 2 * p, YY * 2.2, 3.2, 33) + .5 * (vn(XX, YY, 1.4, 34 + p % 2) - .5)
        up = (61 - YY) / (9.0 - 4 * s)
        T.put((up >= 0) & (np.abs(XX - 8 + 2 * s) < 9 - 5 * up) & (n > .34 + .5 * up + .2 * s), 'sp_picon', whole(5.8 + 2.4 * (n - .5) + 1.0 * up, 2))


WISPS = [(0, 0, 9), (23, 1, 7), (44, 2, 8)]


def wind(T, art, p):
    """Thin wisps of ash along the rims, blown to the left by the trade wind; each goes round once a loop and stays low."""
    plan = PLAN[art]
    rows = [plan['far'][1][1] + 4, plan['A'][1] + 7.6, plan['B'][1] - 7.2]
    for x0, i, long in WISPS:
        head_ = (x0 - 2 * p * 1.25) % 80 - 10
        d = XX - head_
        y = np.round(rows[i] + 1.1 * np.sin(XX / 5.0 + i))
        on = (d >= 0) & (d < long) & (YY == y) & (_hash(np.floor(d / 2), i, 3) > .2) & T.isa('sp_picon')
        T.lift(on, 1.5)


# ---- the grower
S0 = 4.6
INK = dict(h=('sp_cloth_white', 7.6), H=('sp_cloth_white', 6.0), b=('sp_paint_red', 5.0), w=('sp_cloth_white', 8.4), k=('sp_hair', 1.0), K=('sp_hair', 2.4),
           s=('sp_skin', S0), l=('sp_skin', S0 + .8), S=('sp_skin', S0 - .9), n=('sp_skin', S0 + 1.2), m=('sp_skin', S0 - 2.4), e=('sp_hair', 0), c=('sp_skin', S0 - 1.0), o=('sp_flesh', 1.4))
HEAD = ['...hhhhhh...',
        '..hhhhhhhH..',
        '..hhhhhhhH..',
        '..bbbbbbbb..',
        '.wwwwwwwwww.',
        '..kkssssll..',
        '..kKSssesl..',
        '..kkSssssln.',
        '...ksssssl..',
        '....ssssm...',
        '....SSsss...',
        '....SSs.....']


def head(F, x, y, kind, flip):
    """The head, its hat's crown on row y. Kinds: calm, low (looks down), smile, whistle, laugh."""
    r = [list(q) for q in HEAD]
    if kind == 'low':
        r[6][7], r[7][7] = 's', 'e'
    if kind in ('smile', 'laugh'):
        r[9][7] = 'm'
        r[8][8] = 'c'
    if kind == 'laugh':
        r[6][7] = 'm'
        r[9][7] = 'o'
    if kind == 'whistle':
        r[9][8] = 'o'
        r[9][9] = 's'
    F.sprite([''.join(q) for q in r], x, y + len(r) - 1, INK, flip)


COAT, SLEEVE, CUFF, HAND, LEG, BOOT = ('sp_pistachio', 5.4), ('sp_cloth_white', 7.0), ('sp_cloth_white', 9.0), ('sp_skin', S0 + .2), ('sp_drystone', 5.4), ('sp_darkwood', 3.0)


def limb(F, pts, wide, ink, dim=0.0):
    on = np.zeros((N, N), bool)
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        on |= thick(a, b, wide[i], wide[i + 1])
    F.put(on, ink[0], ink[1] - dim)
    F.lift(on & ~shifted(on, 0, -1), -1.2)
    F.lift(on & ~shifted(on, 0, 1), .8)
    return on


def reach(F, a, e, h, dim=0.0, hand=True):
    """An arm: shoulder, elbow, hand, with a cuff before the hand."""
    e, h = np.array(e, float), np.array(h, float)
    f = (h - e) / max(.1, np.hypot(*(h - e)))
    limb(F, [a, tuple(e), tuple(h - 2.2 * f)], [1.9, 1.7, 1.4], SLEEVE, dim)
    F.put(thick(tuple(h - 2.4 * f), tuple(h - 1.8 * f), 1.4, 1.4), CUFF[0], CUFF[1] - dim)
    if hand:
        on = thick(tuple(h - .3 * f), tuple(h + .3 * f), 1.2, 1.2)
        F.put(on, *HAND)
        F.lift(on & ~shifted(on, 0, -1), -1.0)


def shears(F, x, y, open_=True):
    """Pruning shears, their blades always toward the vine and down."""
    F.dot(x + 2, y, 'sp_paint_red', 5.0)
    F.dot(x + 3, y + 1, 'sp_steel', 8.6)
    F.dot(x + 4, y + 1 + (0 if open_ else 1), 'sp_steel', 8.6)
    if open_:
        F.dot(x + 3, y + 2, 'sp_steel', 7.0)


# what the grower does, drawn looking right; near: elbow and hand of the near arm, far: the same of the far arm; look: the head's way (1 right, -1 left)
DO = {
    'work': dict(near=((41, 51), (48, 53)), far=((45, 50), (50, 51)), face='low', cut=True),
    'snip': dict(near=((41, 51), (48, 54)), far=((45, 50), (50, 51)), face='low', cut=False),
    'draw': dict(near=((40, 51), (46, 53)), far=((44, 50), (48, 49)), face='low', cut=False, twig=((46, 50.4), (53, 46.6))),
    'back': dict(near=((31, 49), (26, 52.4)), far=((44, 51), (48, 53)), face='calm', farcut=True, twig=((22, 53.4), (28.4, 51.4))),
    'look': dict(near=((41, 51), (47, 53)), far=((45, 50), (49, 52)), face='calm', look=-1, cut=False),
    'scan': dict(near=((27, 46), (26.4, 39.4)), shade=True, far=((44, 51), (48, 53)), face='calm', look=-1, farcut=True),
    'turn': dict(near=((38, 51), (40, 54)), far=((43, 50), (43, 53)), face='calm', look=-1),
}
GROW_AT = {0: 'work', 2: 'snip', 3: 'draw', 4: 'back', 5: 'work', 6: 'look', 8: 'work', 10: 'snip', 11: 'draw', 12: 'back', 13: 'work', 14: 'scan', 16: 'work', 17: 'turn',
           18: 'rest', 19: 'call', 20: 'whistle', 22: 'start', 23: 'laugh', 24: 'pat', 26: 'home', 27: 'rest', 29: 'turn', 30: 'work'}
MIRROR = 72                                                                   # a figure turned to the left: column x becomes MIRROR - x
LEFT = {
    'call': dict(near=((42, 50), (45, 44)), far=((45, 52), (47, 55)), face='calm'),
    'whistle': dict(near=((44, 50), (42.6, 42.4)), far=((45, 52), (47, 55)), face='whistle'),
    'start': dict(near=((40, 51), (46, 50)), far=((46, 46), (47, 40)), face='laugh', back=1),
    'laugh': dict(near=((40, 52), (45, 54)), far=((45, 50), (49, 51)), face='laugh'),
    'pat': dict(near=((40, 52), (45, 54)), far=((45, 48), (50, 47)), face='smile'),
    'rest': dict(near=((38, 51), (40, 54)), far=((43, 50), (43, 53)), face='smile'),
    'home': dict(near=((40, 52), (45, 54)), far=((45, 45), (51, 42)), face='smile', point=True),
}


def grower(T, p):
    kind = at_pose(GROW_AT, p)
    left = kind in LEFT
    q = LEFT[kind] if left else DO[kind]
    F = Tones()
    b = q.get('back', 0)
    # far leg folded under, the knee on the ground
    limb(F, [(34 - b, 54), (37, 60.4)], [2.6, 1.8], LEG, 1.6)
    limb(F, [(37, 60.6), (30, 61)], [1.5, 1.2], LEG, 1.6)
    F.put(box(27, 60, 30, 61), *BOOT)
    reach(F, (40 - b, 45), q['far'][0], q['far'][1], .9)
    if q.get('point'):
        F.dot(q['far'][1][0] + 2, q['far'][1][1] - 1, *HAND)
    if q.get('farcut'):
        shears(F, *q['far'][1])
    if 'twig' in q and kind == 'draw':
        F.put(thick(*q['twig'], .6, .5), 'sp_corkbark', 5.6)
    # near leg, foot flat
    torso = poly([(31 - b, 56), (30.4 - b, 49), (31.6 - b, 44.4), (34.4 - b, 42.8), (39.6 - b, 42.8), (42 - b, 45), (42 - b, 50), (40.6, 56)])
    F.put(torso, *COAT)
    F.lift(torso & ~shifted(torso, 1, 0), 1.6 if not left else -1.2)
    F.lift(torso & ~shifted(torso, -1, 0), -1.4 if not left else 1.6)
    for y in (47, 50, 53):                                                    # the quilting
        F.lift(torso & (YY == y) & (XX > 32 - b) & (XX < 41 - b), -1.0)
    limb(F, [(35, 55.4), (44, 54.6)], [2.6, 2.1], LEG)
    limb(F, [(44, 54.8), (43.6, 60)], [2.0, 1.5], LEG, .4)
    F.put(box(42, 60, 47, 61), *BOOT)
    F.put(box(42, 61, 47, 61), BOOT[0], 1.6)
    way = -1 if q.get('look', 1) < 0 else 1
    head(F, (32 if way > 0 else 30) - b, 32, q['face'], way < 0)
    reach(F, (35.6 - b, 46), q['near'][0], q['near'][1])
    if q.get('shade'):                                                        # a flat hand over the eyes
        F.put(box(26, 37, 30, 37), *HAND)
        F.put(box(26, 38, 27, 38), HAND[0], HAND[1] - 1.0)
    if q.get('cut') is not None:
        shears(F, *q['near'][1], q['cut'])
    if 'twig' in q and kind == 'back':
        F.put(thick(*q['twig'], .6, .5), 'sp_corkbark', 5.6)
        F.put(thick(q['near'][1], q['near'][1], 1.0, 1.0), *HAND)
    if left:
        m = np.arange(N)
        src = MIRROR - m
        ok = (src >= 0) & (src < N)
        st, nm = np.full((N, N), -1.0), np.full((N, N), -1)
        st[:, ok], nm[:, ok] = F.step[:, src[ok]], F.name[:, src[ok]]
        F.step, F.name = st, nm
    foot = box(30, 62, 56, 62) | box(46, 61, 52, 61)
    T.lift(foot & T.isa('sp_picon'), -1.6)
    merge(T, F)


_STILL = {}


def still(art):
    """All that never moves."""
    if art not in _STILL:
        T = Tones()
        plan = PLAN[art]
        T.put(YY >= 0, 'sp_tradesky', whole(np.interp(YY, *zip(*SKY[art])), 4))
        cones(T, art)
        ash(T, art)
        for j, (y, rx, gap, off) in enumerate(reversed(plan['rows'])):
            for i in range(-1, int(66 / gap) + 2):
                hollow(T, i * gap + off + 1.6 * (_hash(i, j, 7) - .5), y + .8 * (_hash(i, j, 8) - .5), rx * (.85 + .3 * _hash(i, j, 9)), .4, i)
        for i, spot in sorted(enumerate(plan['far']), key=lambda e: e[1][1]):
            hollow(T, *spot, plan['flat'], 20 + i)
            small_vine(T, int(spot[0] + (.25 if i % 2 else -.2) * spot[2]), int(spot[1] + 1 + spot[2] * .08), spot[2], 1 if i % 2 else -1)
        for i, k in enumerate('AB'):
            hollow(T, *plan[k], plan['flat'], 30 + i)
        small_vine(T, plan['A'][0] + 7, int(plan['A'][1] + 1), 10, 1)
        small_vine(T, plan['B'][0] + 11, int(plan['B'][1] + 1), 10, -1)
        hollow(T, *NEAR, .36, 40)
        vine(T)
        _STILL[art] = T
    return _STILL[art]


PILE_AT = {0: 0, 5: 1, 13: 2, 21: 0}


def scene(p, art):
    p %= BEATS
    T = still(art).copy()
    wind(T, art, p)
    dog(T, art, p)
    dust(T, p)
    pile(T, at_pose(PILE_AT, p))
    flying(T, p)
    grower(T, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the vines')


if __name__ == '__main__':
    skies = {'afternoon sky': [(y, pk.shade('sp_tradesky', float(np.interp(y, *zip(*SKY[False]))))) for y in (4, 24)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
