"""jackson-camellias: camellias drop whole onto a wet brick garden path in Jackson, Mississippi, beside a gardener's wheelbarrow half full of flowers and petals, with a cardinal in the hedge; for 19 February 2029, on a 64x64 LED panel.

The picture. The rain has just moved off. A brown rose brick path comes round a bend between two unequal camellia hedges, a tall near one on the left and a lower one on the right, with round red and pink flowers in clusters and gaps. Pearl grey sky with a blush low down. In the near half stands a blue wheelbarrow seen from the side and a little from above, red and pink heaped in it. A shallow run of rainwater goes down the hollow of the path. In a dark hollow of the right hedge sits a cardinal, smaller than the barrow.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A raindrop runs over a leaf and hits a red flower, which nods, lets go, turns slowly in the air and lands on the brick; the cardinal looks up at it, then down. A pink one lands on the heap in the barrow, rolls across it and tips another out over the front edge. The cardinal hops to a wet twig, the twig dips and sheds drops, and a third flower comes down right in front of its bill. It hops back into the hedge with its crest up.

How the loop closes. Every flower that falls leaves in view: the run of rainwater takes the red one, the one tipped out of the barrow and the last one along, down the path and out at the front edge. The one that fell into the barrow comes to rest where the other had lain, so the heap is as it was. Where a flower let go a bud swells, opens in three steps and is a flower again when its turn comes. Two more flowers lie on the brick all the time, clear of the water.

The face. The same barrow, path and water; both hedges are lower and leave the sky free, clock and date stand on it with the dark text pair, and all three flowers hang below row 28.

Red on wet brick. Flowers lie whole and round with a yellow heart, pink ones among the red; the brick is browner than a red brick would be, loose petals are in the barrow only, and the water shows the sky and no red.

Facts, each from a page that was read. Clemson's Home and Garden Information Center: camellia flowers are 3 to 5 inches across, shrubs mostly 6 to 12 feet high, leaves dark green and leathery. North Carolina State's plant toolbox: glossy leaves, white, pink and red flowers, some with prominent yellow stamens, in bloom from late winter. The University of California's pest management programme: flowers often drop intact, and gardeners are told to collect the fallen ones, hence the barrow. The American Camellia Society lists a garden in Jackson on its trail; the one drawn here is no real garden. Animal Diversity Web: a male northern cardinal is 22.2 to 23.5 cm long with crest, black mask, thick orange-red bill and long tail, lives in hedgerows and does not migrate. Archtoolbox: a standard brick is 8 inches long.

Sizes. The barrow is 38 px long from handle to wheel; with 1.5 m taken for a barrow that is some 25 px to the metre (no page with a measured barrow could be opened). A brick is 7 px long at the front edge, about 1.4 times life size. A falling flower is 5 to 6 px across, about twice life size. The cardinal is 10 px by 9, about twice life size at the barrow's scale, and it sits farther off.

Where it departs from them. Flowers and bird are enlarged, or they would be dots. Buds take days to open, not seconds. A run of water as shallow as this would hardly carry a flower so quickly.

New here: the ramps ms_afterrain, ms_shallows, ms_rosebrick, ms_camleaf and ms_pinkcamellia; `path` with its courses of brick, `run` and `swim`, `leaves`, `flower` with BLOOM, TURN and `ink`, `barrow` with `heap`, and `bird` with five hand-drawn poses.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'jackson-camellias'
FRAMES, SPEED = 48, 200
META = {"title": "Camellia Path", "category": "nature",
        "description": "The rain has just moved off in a garden in Jackson, Mississippi. Camellias let go one by one and land whole on the wet brick path, one plumps into the wheelbarrow and tips another out, and a cardinal in the hedge finds out what happens to whoever sits under a full bush. "
                       "#camellias #mississippi #pixelart"}
# the series' dark text pair, for pale skies
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'ms_carngold': pk.make_ramp(['#3C1C30', '#80481E', '#C8861C', '#F2B830', '#FFE07C', '#FFF8D0']),
    'ms_rainlight': pk.make_ramp(['#263A40', '#48625F', '#7A928A', '#AABCAE', '#D4DECC', '#F6F8E8']),
    'ms_amberglass': pk.make_ramp(['#34140E', '#783012', '#C46414', '#F0A02E', '#FFD272', '#FFF6CC']),
    'ms_camellia': pk.make_ramp(['#3C0A2C', '#861438', '#CC2A48', '#EE6078', '#FAAAB2', '#FFE8E2']),
    'ms_afterrain': pk.make_ramp(['#3A4A66', '#66788E', '#9CAAB6', '#CCC8C8', '#EEDCD0', '#FFF6E8']),
    'ms_rosebrick': pk.make_ramp(['#221C34', '#463546', '#74544F', '#A17F72', '#CDB2A4', '#F2E6DC']),
    'ms_camleaf': pk.make_ramp(['#0A1C28', '#123234', '#225244', '#44785A', '#8CB094', '#E2ECDC']),
    'ms_pinkcamellia': pk.make_ramp(['#5A2048', '#A83C6C', '#E0709A', '#F6A2BC', '#FFCFD8', '#FFF2EC']),
    'ms_shallows': pk.make_ramp(['#221C34', '#41364A', '#64545A', '#8A7C80', '#B4ACAE', '#EEE4DE']),
    # ---- carried over through Mexico's opener from earlier series, colours unchanged
    'ms_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'ms_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'ms_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ms_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'ms_barncat': pk.make_ramp(['#0A0A16', '#1C1A2A', '#38324A', '#6A6072', '#AEA09A', '#F2E6D0']),
    'ms_cardinal': pk.make_ramp(['#2E0A1E', '#6C1222', '#B41E26', '#E23E2C', '#F88058', '#FFD0A8']),
})
# drawn in quarter steps
FINE = ('ms_rainlight', 'ms_afterrain',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# left, right: outlines of the two hedges; bough: the limb that reaches over the path; hollow: the calm dark place in the right hedge where the cardinal sits; seat, twig: its two perches (column and row of its foot);
# slots: where the three flowers hang that fall; drop: the way of the raindrop over the leaves to the first of them; blooms: (column, row, size, paint, half hidden) of the others; sky: (row, step) stops
PLAN = {
    True: dict(sky=[(0, 3.2), (10, 4.4), (18, 6.0), (27, 7.8), (40, 8.4)],
               left=[(-2, -2), (24, -2), (30, 3), (35, 8), (37, 14), (34, 20), (28, 21), (26, 25), (27, 32), (24, 39), (18, 45), (-2, 47)],
               right=[(66, 9), (60, 11), (55, 10), (49, 14), (44, 18), (43, 22), (48, 25), (51, 30), (50, 37), (47, 42), (50, 47), (66, 50)],
               hollow=(55, 30, 5.5, 6.5), seat=(56, 36), twig=(49, 35), slots=[(33, 18), (17, 27), (42, 22)], drop=[(36, 12), (35, 13), (34, 15)],
               blooms=[(5, 6, 'L', 'red', 0), (11, 10, 'M', 'red', 1), (25, 3, 'M', 'pink', 0), (28, 9, 'S', 'red', 0), (17, 17, 'L', 'pink', 0), (23, 21, 'M', 'red', 1), (2, 24, 'M', 'pink', 0), (7, 27, 'S', 'pink', 0), (9, 36, 'M', 'red', 1), (22, 36, 'S', 'pink', 0),
                       (58, 15, 'M', 'pink', 0), (50, 18, 'S', 'pink', 0), (62, 22, 'M', 'pink', 1), (61, 44, 'L', 'pink', 0), (54, 45, 'S', 'pink', 0)]),
    False: dict(sky=[(0, 4.0), (12, 4.6), (22, 6.0), (30, 7.8), (40, 8.4)],
                left=[(-2, -2), (9, -2), (13, 6), (12, 14), (13.5, 20), (17, 25), (23, 28), (31, 28.4), (35, 31), (32, 33), (27, 33), (25, 37), (23, 41), (18, 45), (-2, 47)],
                right=[(66, 17), (60, 19), (55, 24), (49, 28), (44, 29), (43, 32), (48, 34), (51, 37), (50, 42), (48, 45), (51, 48), (66, 51)],
                hollow=(55, 37, 5.0, 5.5), seat=(56, 42), twig=(49, 41), slots=[(33, 33), (17, 32), (43, 30)], drop=[(30, 28), (31, 29), (32, 30)],
                blooms=[(4, 6, 'L', 'red', 0), (10, 13, 'S', 'pink', 0), (3, 17, 'M', 'pink', 1), (9, 24, 'L', 'pink', 0), (2, 30, 'M', 'red', 1), (26, 35, 'S', 'pink', 0), (22, 30, 'S', 'red', 0), (9, 35, 'M', 'red', 1),
                        (60, 24, 'M', 'pink', 0), (54, 28, 'S', 'pink', 0), (62, 33, 'M', 'pink', 1), (61, 48, 'M', 'pink', 0)]),
}
FAR = 34                                                                      # row where the path comes round its bend


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def along(a, b, r, tip=None):
    """The pixels within r of the line from a to b; tip: the radius at b, when it tapers."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= (r if tip is None else r + (tip - r) * t)


def disc(x, y, a, b):
    return ((XX + .5 - x) / a) ** 2 + ((YY + .5 - y) / b) ** 2 <= 1


def smooth(pts, n=6):
    """More points on a soft curve through the given ones."""
    P = [pts[0], *pts, pts[-1]]
    out = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for t in np.arange(n) / n:
            out.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t ** 2 + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return out + [pts[-1]]


# ---- the garden behind, the path and the run of rainwater
def garden(T, art):
    T.put(YY >= 0, 'ms_afterrain', sky_steps(PLAN[art]['sky'], YY))
    low = 0 if art else 3
    for x, y, w, h, tone in ((52, 31, 9, 8, 5.2), (41, 32, 7, 6, 5.0), (33, 32, 7, 8, 4.8), (47, 28, 5, 5, 5.0), (46, 36, 6, 6, 3.6), (37, 36, 6, 5, 3.4), (29, 36, 7, 6, 3.6), (56, 37, 6, 6, 3.4)):
        crown = disc(x, y + low, w, h) & (YY < 40)
        T.put(crown, 'ms_rainlight', whole(tone - .9 * vn(XX / 3 + YY / 5, YY / 2.2, 1.0, 3), 2))
        T.lift(crown & ~shifted(crown, 0, 1), .5)


# the courses of brick, their heights in rows from the front edge of the picture to the bend: number, last row and joint for every row
COURSE, FOOT, JOINT = np.zeros(N, int), np.zeros(N, int), np.zeros(N, bool)
_row = 63
for _i, _h in enumerate((3, 4, 4, 3, 3, 3, 2, 2, 2, 2) + (1,) * 40):
    if _row - _h < -1:
        break
    COURSE[_row - _h + 1:_row + 1], FOOT[_row - _h + 1:_row + 1] = _i, _row
    JOINT[_row] = _h > 1
    _row -= _h


def edges(y):
    """Left and right edge of the path at a row: it comes round a bend from the left."""
    s = np.clip((y - FAR) / (63.0 - FAR), 0, 1.1)
    mid = np.interp(s, [0, .12, .3, .6, 1.1], [27, 34, 39.5, 38, 32])
    half = 3.4 + 12 * s + 22 * s ** 1.7
    return mid - half, mid + half * .86


def path(T, art):
    a, b = edges(YY + .5)
    on = (YY >= FAR) & (XX + .5 >= a) & (XX + .5 <= b)
    T.put((YY >= FAR + 1) & ~on, 'ms_camleaf', whole(2.6 + 1.2 * vn(XX / 2.2, YY / 1.2, 1.0, 9), 2))      # moss and low leaves beside it
    n, joint = COURSE[YY.astype(int)], JOINT[YY.astype(int)]
    wide = 2.6 + 4.6 * np.clip((YY - 38) / 25, 0, 1)                          # length of a brick, one for each course
    wide = np.where(YY > 0, wide[np.minimum(FOOT[YY.astype(int)], 63), 0], 1)
    m = (XX + .5 - (a + b) / 2) / wide + .5 * (n % 2) + 40
    tone = 3.9 + 1.4 * _hash(np.floor(m), n, 3) + 1.9 * np.clip((46 - YY) / 12, 0, 1) - .5 * np.clip((YY - 54) / 9, 0, 1)
    T.put(on, 'ms_rosebrick', tone)
    up = np.floor(m) != np.floor(m - 1 / wide)
    T.lift(on & joint, -1.1)
    T.lift(on & up & ~joint & (YY > 41), -1.5)
    # the wet light: single bricks and long level patches that mirror the pale sky
    wet = vn(XX / 7.5, YY / 1.9, 1.0, 21)
    T.lift(on & (wet > .60) & ~joint & (YY > 38), 1.2)
    T.lift(on & (wet > .78) & ~joint & (YY > 38), 1.0)
    for e in (a, b):
        T.put((YY >= FAR + 1) & (np.floor(e) == XX), 'ms_rosebrick', 2.6)


SWIM = 1.5                                                                    # rows the water goes down in a pose


def run_mid(y):
    """The middle of the shallow run of rainwater down the hollow of the path."""
    return np.interp(y, [36, 42, 48, 54, 60, 66], [38, 44.5, 48, 50, 53, 57]) + .5 * np.sin(y * .9)


# bricks that stand out of the run: left column, first row, last column, last row
ISLES = ((47, 48, 48, 49), (50, 52, 52, 53), (54, 57, 56, 58))


def run(T, p):
    """The run: sky only in its middle, brick showing through where it is shallow, fingers of it along the joints, a broken bright edge."""
    y = YY.astype(int)
    half = np.interp(YY, [36, 44, 54, 63], [1.0, 2.0, 3.1, 4.0]) + 1.5 * (_hash(COURSE[y], 1, 31) - .5)
    x = XX + .5 - run_mid(YY + .5)
    side = np.where(x < 0, 2, 3)
    reach = half + np.where(JOINT[y] & (YY > 41), .8 + 2.4 * _hash(COURSE[y], side, 33), 0)
    fork = box(49, 51, 53, 51) | box(53, 52, 54, 53) | box(52, 54, 53, 54)     # it parts round a brick, shallow on the far side
    on = ((np.abs(x) <= reach) & (YY >= 37) | fork) & T.isa('ms_rosebrick')
    deep = on & ~box(52, 50, 54, 53) & (np.abs(x + .7 * (_hash(COURSE[y], 4, 35) - .5)) <= half * (.42 + .4 * _hash(COURSE[y], 6, 41)))
    T.put(on, 'ms_shallows', whole(3.0 + 1.0 * _hash(np.floor(XX / 3), COURSE[y], 37) + 1.2 * np.clip((48 - YY) / 10, 0, 1), 2))
    T.put(deep, 'ms_afterrain', whole(3.0 + 1.8 * np.clip((52 - YY) / 14, 0, 1), 2))
    rim = on & ~(shifted(on, 1, 0) & shifted(on, -1, 0))
    T.put(rim & (_hash(XX, YY, 39) > .72), 'ms_shallows', 7.6)
    for a, b, c, d in ISLES:
        T.put(box(a, b, c, d), 'ms_rosebrick', 4.6)
        T.put(box(a, d, c, d), 'ms_rosebrick', 2.6)
    q = np.floor((YY - SWIM * p) / 4)                                         # ripples: short level dashes that go down with the water
    dash = deep & ~T.isa('ms_rosebrick') & (np.floor(YY - SWIM * p) % 4 == np.floor(3 * _hash(q % 12, 3, 5))) & (np.abs(x - 1.2 * (_hash(q % 12, 1, 5) - .5) * half) < half * (.35 + .2 * _hash(q % 12, 2, 5)))
    T.lift(dash, 2.0)


# ---- leaves and flowers
def leaves(T, on, seed, lit, calm=None):
    """Glossy leaves over a mask: each a slant oval, dark below, some with the wet sky on the side that faces the gap. lit: -1 light from the left, 1 from the right."""
    T.put(on, 'ms_camleaf', 1.0)
    for j in range(-1, 24):
        for i in range(-1, 17):
            x = i * 4.2 + (2.1 if j % 2 else 0) + 2.0 * (_hash(i, j, seed) - .5)
            y = j * 2.8 + 1.6 * (_hash(i, j, seed + 1) - .5)
            c, r = int(np.clip(round(x), 0, 63)), int(np.clip(round(y), 0, 63))
            if not on[r, c] or (calm is not None and calm[r, c]):
                continue
            q = _hash(i, j, seed + 2)
            side = 1 if q > .45 else -1
            back = shifted(on, -5 * lit, 4)[r, c]                             # deep inside the bush it is darker than at its lit edge
            s = 2.3 + 1.6 * _hash(i, j, seed + 3) + (0 if back else 1.5)
            a, b = (x - 2.1, y - 1.1 * side), (x + 2.1, y + 1.1 * side)
            leaf = along(a, b, 1.35)
            T.put(leaf, 'ms_camleaf', s - .9)
            T.put(leaf & shifted(leaf, 0, 1), 'ms_camleaf', s - .9)
            T.put(leaf & ~shifted(leaf, 0, 1), 'ms_camleaf', s + .5)
            if _hash(i, j, seed + 4) > (.8 if back else .55):
                e = b if lit > 0 else a
                T.dot(e[0] - .8 * lit, e[1] - .9, 'ms_camleaf', 8.0)


PAINT = {'red': 'ms_camellia', 'pink': 'ms_pinkcamellia'}
TONE = {'red': 4.4, 'pink': 5.2}
BLOOM = {
    'L': ['..LLR..',
          '.LRRrR.',
          'LRryYRr',
          'LRRYyrR',
          'RrRRRRr',
          '.RRrRd.',
          '..rdd..'],
    'M': ['.LLR.',
          'LRyRr',
          'RyYrR',
          'RrRRd',
          '.rdd.'],
    'S': ['LR.',
          'RyR',
          '.Rd'],
}
# a flower on its way: how it turns as it falls, and how it lies on the brick
TURN = {
    'face': BLOOM['M'],
    'tilt': ['.LLRR.',
             'LRyYRr',
             'RrRRRd',
             '..rd..'],
    'side': ['.LRLR.',
             'LRRRRr',
             '.RrRd.',
             '..gg..'],
    'lies': ['.LLRR.',
             'LRyYRr',
             '.rRRd.'],
    # a bud, by stages
    'bud1': ['gG',
             'gg'],
    'bud2': ['.R.',
             'LRG',
             '.gg'],
    'bud3': ['.LR.',
             'LRrR',
             '.RrG'],
}


def ink(paint, dim=0.0):
    n, s = PAINT[paint], TONE[paint] - dim
    return dict(L=(n, s + 2.0), R=(n, s + .4), r=(n, s - .9), d=(n, s - 1.9), y=('ms_carngold', 5.2), Y=('ms_carngold', 7.4), g=('ms_camleaf', 3.4), G=('ms_camleaf', 5.6))


def flower(T, x, y, look, paint, dim=0.0, flip=False):
    """A flower with its middle at (x, y)."""
    rows = BLOOM.get(look) or TURN[look]
    return T.sprite(rows, round(x) - len(rows[0]) // 2, round(y) + len(rows) // 2, ink(paint, dim), flip)


def leaf_over(T, x, y, side):
    """One leaf laid over the edge of a flower that is half hidden."""
    a, b = (x - 1.6 * side, y + 1.4), (x + 2.2 * side, y - .6)
    leaf = along(a, b, 1.1)
    T.put(leaf, 'ms_camleaf', 3.2)
    T.put(leaf & ~shifted(leaf, 0, 1), 'ms_camleaf', 4.8)


def hedges(T, art):
    P = PLAN[art]
    for side, seed, lit in (('right', 40, -1), ('left', 11, 1)):
        on = poly(smooth(P[side]))
        x, y, a, b = P['hollow']
        calm = disc(x, y, a, b)
        leaves(T, on, seed, lit, calm if side == 'right' else None)
        if side == 'right':
            for dx, dy in ((1, 0), (0, 1)):
                T.put(~on & shifted(on, dx, dy) & shifted(on, -dx, -dy), 'ms_camleaf', 1.6)
            T.put(on & calm, 'ms_camleaf', whole(1.0 + .8 * vn(XX / 3, YY / 1.6, 1.0, 8), 2))
    for x, y, size, paint, hid in P['blooms']:
        flower(T, x, y, size, paint)
        if hid:
            leaf_over(T, x + (1 if x < 32 else -1), y + 2, 1 if x < 32 else -1)


# ---- the barrow
STEEL = 'ms_paint_blue'
WHEEL = (34.5, 56)
# the heap: loose petals of both colours and whole flowers lying in it; REST is where the pink one lies that is tipped out, and where the next one comes to rest
HEAP = [(15, 44, 'M', 'pink'), (24, 45, 'S', 'pink'), (21, 42, 'M', 'red')]
REST = (29, 42)


def heap(T):
    mound = poly([(9.6, 47), (12, 43.4), (16, 41.6), (22, 41), (28, 41.4), (33, 43.4), (34, 47)])
    q = _hash(np.floor(XX / 2 + (YY % 2) * .5), YY, 61)
    T.put(mound, PAINT['red'], whole(3.4 + 1.6 * _hash(XX, YY, 62), 2))
    T.put(mound & (q > .42), PAINT['pink'], whole(4.6 + 2.2 * _hash(XX, YY, 63), 2))
    for x, y, size, paint in HEAP:
        flower(T, x, y, size, paint)


def barrow(T, on_heap):
    """The gardener's wheelbarrow from the side, turned a little: far handle and leg first, the tray with its heap, then the wheel, near leg and near handle. on_heap: flowers lying in it or on their way over its edge."""
    wood = 'ms_haywood'
    T.put(disc(24.5, 61.4, 14, 1.4), 'ms_rosebrick', 2.2)                       # its shade on the brick
    T.put(along((WHEEL[0], WHEEL[1] - 1), (4, 42.8), .75), wood, 5.4)
    T.put(along((19.6, 52), (18.6, 59), .6), 'ms_steel', 3.0)
    T.put(box(17, 59, 20, 59), 'ms_steel', 3.0)
    T.put(poly([(8, 46), (12.4, 39), (37, 38.6), (33.8, 45.2)]), STEEL, 1.8)  # the inside, seen from a little above
    T.put(along((12.6, 38.6), (36.6, 38.6), .55), STEEL, 5.8)
    heap(T)
    for x, y, look, flip, paint in on_heap:
        flower(T, x, y, look, paint, 0, flip)
    T.put(poly([(8, 45.4), (34, 44.8), (28.4, 53.4), (13, 53.4)]), STEEL, 4.2)
    T.put(poly([(34, 44.8), (37, 38.8), (32, 51), (28.4, 53.4)]), STEEL, 3.0)
    T.put(along((8.4, 45.6), (34, 45), .55), STEEL, 7.4)
    T.put(along((34, 45), (36.8, 39), .5), STEEL, 6.6)
    T.put(disc(*WHEEL, 5.2, 5.4), 'ms_steel', .8)
    T.put(disc(*WHEEL, 3.4, 3.6), 'ms_steel', 4.4)
    T.put(disc(WHEEL[0] + .4, WHEEL[1] + .4, 2.2, 2.4), 'ms_steel', 2.6)
    T.put(disc(*WHEEL, 1.1, 1.1), 'ms_steel', 7.4)
    T.put(box(13, 53, 14, 60), 'ms_steel', 4.8)
    T.put(box(11, 61, 15, 61), 'ms_steel', 4.8)
    T.put(along(WHEEL, (2.6, 48.8), .95), wood, 7.2)


# ---- the cardinal, drawn by hand, looking to the left; the last row is where its feet are
COCK = dict(l=('ms_cardinal', 7.4), R=('ms_cardinal', 6.0), r=('ms_cardinal', 4.8), d=('ms_cardinal', 3.4), D=('ms_cardinal', 2.6), k=('ms_barncat', .4), O=('ms_amberglass', 6.6), o=('ms_amberglass', 4.8))
BIRD = {
    'sit': ['...R......',
            '..RR......',
            '.lRRr.....',
            '.kkRr.....',
            'OOkRRr....',
            '.klRRrd...',
            '..RRRrdd..',
            '...Rr.ddD.',
            '........DD'],
    'up': ['....RR....',
           '..RRRr....',
           'OOkRRr....',
           '.OkkRr....',
           '..kRRr....',
           '..lRRrd...',
           '..RRRrdd..',
           '...Rr.ddD.',
           '........DD'],
    'down': ['...R......',
             '..RR......',
             '.lRRr.....',
             '.kkRrr....',
             '.OkRRrd...',
             'OOkRRrdd..',
             '...Rr.ddD.',
             '........DD'],
    'air': ['......RRr.',
            '.....RRrd.',
            '..R.RRrd..',
            '..RRRRr...',
            '.kkRRRr...',
            'OOkRRRrddD',
            '..lRRr..dD',
            '..........'],
    'crest': ['....R.....',
              '...RR.....',
              '...RR.....',
              '..lRR.....',
              '..kkRr....',
              '.OOkRRr...',
              '..klRRrd..',
              '...RRrrdd.',
              '...Rr..ddD',
              '.........D'],
}


def bird(T, x, y, look):
    T.sprite(BIRD[look], x - 4, y + 1, COCK)                                  # its long tail hangs a row below its feet


# ---- the tale, by pose
# by falling flower: colour, first pose in the air, poses in the air, where it lands, pose at which the run takes it along
FALLS = (('red', 4, 8, (42, 50), 15), ('pink', 21, 7, (43, 46), 33))
SPIN = (('face', False), ('tilt', False), ('side', False), ('tilt', True), ('face', True), ('tilt', False), ('side', True), ('tilt', False))
# the one that lands in the barrow: a pose in the air is a step from its twig to HEAP_TOP; then it rolls to REST, and the pink one that lay there goes over the edge
SECOND, HEAP_TOP = 10, (17, 39)
ROLL = {15: (17, 39, 'M', False), 16: (19, 38, 'tilt', False), 17: (23, 38, 'side', False), 18: (27, 40, 'tilt', True), 19: (*REST, 'M', False)}
OUT = {0: (*REST, 'M', False), 16: (30, 40, 'tilt', False), 17: (34, 38, 'side', False), 18: (38, 41, 'tilt', True), 19: (40, 47, 'face', False), 20: (42, 53, 'side', False), 21: (42, 58, 'lies', False)}
OUT_SWIMS = 25
# new buds open where a flower let go: poses after the fall
BUD = {0: 'bud1', 9: 'bud2', 17: 'bud3', 24: 'M'}
# the cardinal: perch, pose; between the perches it is in the air
COCK_IS = {0: ('seat', 'sit'), 5: ('seat', 'up'), 9: ('seat', 'sit'), 11: ('seat', 'down'), 15: ('seat', 'sit'), 18: ('hop', 'air'), 19: ('twig', 'down'), 20: ('twig', 'sit'), 22: ('twig', 'up'), 24: ('twig', 'crest'), 25: ('hop', 'air'), 26: ('seat', 'crest'), 31: ('seat', 'sit')}
DIP = {0: 0, 19: 2, 20: 1, 21: 2, 22: 1, 25: -1, 26: 0}


def swim(x, y, k):
    """Where the run has carried a flower k poses after taking it: it slides in from the brick, then goes down with the water and out at the front edge."""
    y = y + SWIM * k
    return x + (float(run_mid(y)) - x) * min(1, k / 3), y


def afloat(T, x, y, paint, k):
    flower(T, x, y, 'lies', paint, 0, k // 4 % 2 == 1)


LYING = ((60, 59, 'pink'), (6, 60, 'red'))                                    # these two lie there all the time, clear of the water


def shade(T, x, y, near):
    T.lift(disc(x + .5, y + 1.5, 1.2 + 1.8 * near, .9) & T.isa('ms_rosebrick'), -1.2)


def fallers(T, art, p):
    for i, (paint, start, air, (lx, ly), taken) in enumerate(FALLS):
        sx, sy = PLAN[art]['slots'][0 if i == 0 else 2]
        k = (p - start) % BEATS
        if k < air:
            t = (k + 1) / (air + 1)
            x, y = sx + (lx - sx) * t + .9 * np.sin(k * 1.6), sy + (ly - sy) * t ** 1.25
            if t > .6:
                shade(T, lx, ly, (t - .6) / .4)
            look, flip = SPIN[k]
            flower(T, x, y, look, paint, 0, flip)
        elif k < taken - start:
            shade(T, lx, ly, 1)
            flower(T, lx, ly - (k == air + 1), 'lies', paint)
        else:
            x, y = swim(lx, ly, k - (taken - start) + 1)
            if y < 68:
                afloat(T, x, y, paint, k)


def buds(T, art, p):
    """The three places from which flowers fall: open flower, bare twig with a bud, the bud opening."""
    for (x, y), paint, start in zip(PLAN[art]['slots'], ('red', 'pink', 'pink'), (FALLS[0][1], SECOND, FALLS[1][1])):
        look = at_pose(BUD, (p - start) % BEATS)
        nod = paint == 'red' and p == start - 1                               # the drop has hit it
        flower(T, x, y + nod, look, paint)


def in_barrow(p):
    """The two pink flowers that change places in the heap, and what lies on the brick of the one tipped out."""
    out = []
    if p < 21:
        out.append((*at_pose(OUT, p), 'pink'))
    if p >= 15:
        out.append((*at_pose(ROLL, p), 'pink'))
    return out


def drops(T, art, p):
    """One drop runs down a leaf and hits the red flower; a few more fly off the twig when the cardinal lands on it."""
    if p < 3:
        T.dot(*PLAN[art]['drop'][p], 'ms_afterrain', 9.6)
    tx, ty = PLAN[art]['twig']
    for i, (dx, start) in enumerate(((-3, 20), (1, 20), (-1, 21))):
        k = p - start
        if 0 <= k < 3:
            T.put(box(tx + dx, ty + 3 + 3 * k, tx + dx, ty + 3 + 3 * k + (k > 0)), 'ms_afterrain', 9.0)


def still(art):
    if art not in _STILL:
        T = Tones()
        garden(T, art)
        path(T, art)
        for x, y, paint in LYING:
            shade(T, x, y, 1)
            flower(T, x, y, 'lies', paint)
        hedges(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = still(art)
    run(T, p)
    x, y = P['twig']
    by = at_pose(DIP, p)
    T.put(along((x + 10, y + 3), (x - 4, y + 1.2 + by), .65, .45), 'ms_bark', 5.0)
    T.put(along((x - 5.5, y + 2.6 + by), (x - 2.6, y + 1.4 + by), .8), 'ms_camleaf', 5.0)
    buds(T, art, p)
    perch, look = at_pose(COCK_IS, p)
    if perch == 'hop':
        (ax, ay), (bx, by_) = P['seat'], P['twig']
        bird(T, (ax + bx) // 2, min(ay, by_) - 1, look)
    else:
        x, y = P[perch]
        bird(T, x, y + (by if perch == 'twig' else 0), look)
    drops(T, art, p)
    barrow(T, [f for f in in_barrow(p) if f[0] < 33])
    for f in in_barrow(p):
        if f[0] >= 33:
            flower(T, f[0], f[1], f[2], f[4], 0, f[3])
    if 21 <= p:
        x, y = OUT[21][:2]
        if p < OUT_SWIMS:
            shade(T, x, y, 1)
        else:
            x, y = swim(x, y, p - OUT_SWIMS + 1)
        afloat(T, x, y, 'pink', 0)
    if SECOND <= p < 15:
        k = p - SECOND
        (ax, ay), (bx, by_) = P['slots'][1], HEAP_TOP
        flower(T, ax + (bx - ax) * (k + 1) / 6, ay + (by_ - ay) * ((k + 1) / 6) ** 1.2, SPIN[k][0], 'pink', 0, SPIN[k][1])
    fallers(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'camellia path')


if __name__ == '__main__':
    skies = {'sky after rain': [(r, pk.shade('ms_afterrain', s)) for r, s in PLAN[False]['sky'] if r <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
