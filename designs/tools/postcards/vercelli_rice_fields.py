"""vercelli-rice-fields: a farmer and an egret want to pass on a bank too narrow for two, and keep stopping for each other; Italy, for 26 May 2029, on a 64x64 LED panel.

The picture. The rice fields near Vercelli stand under water at sunrise. Thin green banks part them into wide squares, staggered like the joints of a wall, and draw together toward the horizon, where poplars and foothills lie in blue haze under the long white wall of Monte Rosa, rose and cream in the first sun. Every field is a mirror: the mountain hangs upside down in the far ones, lilac sky and golden cloud lie in the near one. A farmer in a plum cap, a yellow jacket and green rubber boots walks a bank from the left; an egret stalks along it from the right. A second egret, smaller for being farther off, looks on from the wide field behind the farmer.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Both put one foot before the other with the same care, see each other and stop at the same moment, each with a foot in the air. The farmer wobbles, sets the foot down and holds out a hand: after you. The egret stretches, nods and steps politely off into the water. The farmer touches the cap and lifts a foot to walk on. But the egret has only seen its breakfast: it wades along, strikes, comes up with a small red crayfish and hops back onto the bank with it, right in the way. Again the farmer stands on one leg. All of it also happens upside down in the water.

How the loop closes. The farmer backs off three small steps to where the walk began, the egret stands where it stood, and both try again. Nobody leaves the picture; the crayfish is swallowed in view.

The face. The horizon lies on row 38 instead of 17 and the mountain, lower, wholly below row 28; clock and date have plain sky. Less of the near water shows, so the farmer is mirrored only to the knee.

Facts and sources. The flooded fields are called a chequered sea; the water association west of the Sesia floods them in spring, May among the months named (the national tourist board and the region's visitor pages). Monte Rosa frames the fields near Vercelli and is a broad group with 22 tops above 4,000 m (a landscape photography magazine; SummitPost). It lies to the north-west, so the early sun comes from the right. Herons and egrets live in the rice fields (BirdLife's page on the Vercelli rice fields). The little egret is 55 to 65 cm long, with a black bill, black legs and yellow feet (Wikipedia: Little egret).

Departures. Beside a farmer of 24 rows a little egret would be about 9 rows high; it is drawn nearly twice as large so that it can act, and so is the one behind. The banks are wider and the fields smaller than true ones, and the farmer's head is large. That egrets take crayfish in these fields, and the sizes of people, are from general knowledge. No bird waits for anybody's hand; that is the joke.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'vercelli-rice-fields'
FRAMES, SPEED = 48, 200
META = {"title": "The Chequered Sea", "category": "nature",
        "description": "Flooded rice fields near Vercelli lie like square mirrors at the foot of snowy Monte Rosa at sunrise. On a narrow bank a farmer and an egret keep stopping for each other. "
                       "#vercelli #egret #pixelart"}
# the series' text pair for pale skies and lit walls
TEXT = ('#0A1844', '#4A0C28')

# the ramps this picture uses: 0 shadow to 10 light
pk.register_ramps({
    # ---- new here
    'it_ricedawn': pk.make_ramp(['#44569A', '#7480BE', '#AC9FCC', '#DEAEBE', '#F8CAA8', '#FFECC4']),          # sunrise sky away from the sun: violet blue (0-2), lilac (4), old rose (6), apricot gold at the horizon (8-10)
    'it_farridge': pk.make_ramp(['#26365E', '#46588C', '#7078A6', '#9A94B8', '#C6AEBC', '#EACDBE']),          # foothills and poplars in morning haze: slate blue (0-2), hazy violet (4-6), rose mist (8-10)
    'it_dike': pk.make_ramp(['#0E2238', '#18403E', '#2A6044', '#5E8C48', '#ACB65E', '#F6DE98']),          # the low grassy banks between flooded fields: blue green shade (0-2), deep green (4), sun on the grass (6-8), glint (10)
    # ---- from Italy's opener (italy-a), unchanged
    'it_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'it_swan': pk.make_ramp(['#40507E', '#7C8CB4', '#B2BCD0', '#DEDEDE', '#F6F0E2', '#FFFDF4']),
    'it_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'it_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'it_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'it_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'it_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'it_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'it_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'it_sheep': pk.make_ramp(['#54466C', '#8C7C9C', '#C0B0BA', '#E4D4C4', '#F8ECD2', '#FFFAE8']),
    'it_rosesnow': pk.make_ramp(['#3E4A80', '#6872A8', '#A287B0', '#E09A9E', '#F8C0AC', '#FFE4CC']),
})
# drawn in quarter steps
FINE = ('it_ricedawn', 'it_farridge', 'it_dike')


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the plan of each version. far: the last row of land before the water; foot: the row the walkers' feet stand on, one row above the grass of the bank; eye: the column where the banks run together; darker: how many steps of its own ramp an image in the water is darker
PLAN = {
    True: dict(far=17, foot=39, eye=50, darker=1.4),
    False: dict(far=38, foot=53, eye=50, darker=1.9),
}
SKY = {True: [(-46, 2.6), (-24, 3.0), (-8, 3.3), (2, 3.6), (9, 4.8), (14, 6.6), (17, 7.8)], False: [(-46, 2.4), (0, 2.7), (12, 3.1), (23, 3.8), (30, 5.6), (38, 7.6)]}


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# thin level clouds of the art: row, first and last column, how much lighter
CLOUDS = [(3, 2, 9, 1.6), (4, 0, 13, 1.9), (1, 44, 57, 1.5), (2, 50, 63, 1.8), (-6, 42, 54, 2.6), (-7, 36, 60, 4.8), (-8, 30, 63, 5.6), (-9, 36, 58, 3.6), (-13, 6, 20, 2.6), (-14, 0, 30, 4.6), (-15, 0, 34, 5.6), (-16, 6, 26, 3.4),
          (-22, 42, 56, 2.6), (-23, 34, 63, 4.6), (-24, 38, 63, 5.6), (-25, 48, 63, 3.6), (-28, 0, 20, 3.6), (-29, 0, 26, 4.6)]


def sky(x, row, art):
    """The sky's step at columns and rows, rows above the panel among them, for the water shows those."""
    v = sky_steps(SKY[art], row) + 1.8 * np.exp(-((x - 68) / 24.0) ** 2) * np.clip((row - (6 if art else 27)) / 12.0, 0, 1)
    if art:
        for r, a, b, up in CLOUDS:
            v = v + up * ((row == r) & (x >= a) & (x <= b))
    return v


# ---- Monte Rosa: one long white wall with many tops. The sun stands low at the right: what falls away to the left of a top or a rib is in shade
CREST = [(-2, 11), (2, 9), (5, 8), (8, 9), (11, 6), (14, 5), (17, 6), (20, 3), (23, 2), (25, 3), (27, 4), (30, 3), (33, 4), (36, 3), (39, 5), (43, 6), (46, 5), (50, 8), (54, 7), (58, 10), (62, 9), (66, 11)]
SHADE = [[(5, 7), (6, 11), (3, 17), (-3, 17), (0, 10)], [(14, 4), (15, 8), (13, 12), (10, 17), (7, 17), (9, 10), (11, 6)], [(23, 1), (24, 5), (22, 8), (22, 12), (17, 17), (15, 17), (19, 9), (19, 4)],
         [(30, 2), (31, 6), (29, 10), (27, 9), (28, 5)], [(36, 2), (38, 7), (35, 11), (34, 17), (29, 17), (33, 8), (34, 4)], [(46, 4), (47, 9), (44, 13), (40, 17), (39, 17), (42, 10), (44, 6)],
         [(54, 6), (55, 11), (53, 17), (49, 17), (52, 10)], [(62, 8), (63, 13), (61, 17), (58, 17), (60, 11)]]
ROCK = [[(18, 9), (20, 12)], [(25, 7), (26, 11)], [(39, 9), (41, 12)], [(49, 10), (50, 12)], [(8, 11), (9, 13)], [(57, 12), (58, 13)]]
HILLS = [(-1, 14), (6, 13), (12, 14), (18, 15), (25, 14), (32, 15), (40, 14), (47, 15), (55, 14), (64, 14)]
# poplars by clumps: first column, heights of the columns
POPLARS = [(0, (2, 3, 2, 3, 2, 1)), (8, (1, 1, 2, 1)), (14, (2, 3, 3, 2)), (29, (2, 3, 2, 3, 1)), (37, (1, 1, 2, 1)), (44, (1, 3, 2)), (50, (3, 4, 3, 2, 1)), (60, (1, 3, 2, 3))]


def mountain(T, art):
    H = PLAN[art]['far']
    sink = (lambda q: q) if art else (lambda q: 28.0 + (q - 2) * 10.0 / 15.0)
    at = (lambda pts: [(x, sink(y)) for x, y in pts])
    crest = np.round(curve(at(CREST), XX))
    on = (YY >= crest) & (YY <= H)
    low = np.clip((YY - crest) / (H - crest + .1), 0, 1)
    shade = np.zeros((N, N), bool)
    for pts in SHADE:
        shade |= poly(at(pts))
    n = vn(XX / 2.4, YY / 1.3, 1.0, 9) - .5
    T.put(on, 'it_rosesnow', whole(9.0 - 1.4 * low + .8 * n, 2))
    T.put(on & shade, 'it_rosesnow', whole(4.6 + .4 * low + .8 * n, 2))
    for a, b in ROCK:
        for i in range(4):
            T.dot(a[0] + (b[0] - a[0]) * i / 3, sink(a[1] + (b[1] - a[1]) * i / 3), 'it_rosesnow', 5.0)
    hills = np.round(curve(at(HILLS), XX))
    T.put((YY >= hills) & (YY <= H), 'it_farridge', whole(5.0 + 2.4 * np.clip((YY - hills) / (H - hills - .5), 0, 1), 2))
    for x0, tall in POPLARS:
        for i, h in enumerate(tall):
            T.put(box(x0 + i, H - h, x0 + i, H), 'it_farridge', 3.0 + .8 * (i == len(tall) - 1))
    T.put(YY == H, 'it_farridge', 2.4)


# ---- the fields. The banks that lead away from us run toward one point on the horizon, at the egret's side of the picture. The first is the edge of the wide field behind the farmer; to the right of it level banks run to the frame, and the short ones between two of them are staggered like the joints of a wall, so that all meet in T joints and leave wide squares. No bank stands behind the farmer: a green line at a hand reads as a pole that is carried
EDGE = 33                                                                     # columns on the walkers' bank, of the first bank
LEVEL = {True: (21, 29), False: (41, 47)}                                     # rows of the level ones
SHORT = {True: ((60, 29, 40), (72, 21, 29)), False: ((60, 47, 54), (72, 41, 47))}      # short ones: column on the walkers' bank, from row, to row


def bank_column(art, at, row):
    P = PLAN[art]
    return P['eye'] + (at - P['eye']) * (row - P['far'] - .5) / (P['foot'] + 1 - P['far'] - .5)


def water(T, art, p):
    """Everything below the horizon: the sky and the mountain upside down about the far waterline, step for step, a step darker."""
    H = PLAN[art]['far']
    up = 2 * H + 1 - YY
    on = YY > H
    T.put(on, 'it_ricedawn', whole(sky(XX, up, art) - PLAN[art]['darker'], 4))
    src = up.astype(int)
    seen = on & (src >= 0)
    ys, xs = np.nonzero(seen)
    a = T.name[src[ys, xs], xs] != T.index('it_ricedawn')
    ys, xs = ys[a], xs[a]
    T.name[ys, xs], T.step[ys, xs] = T.name[src[ys, xs], xs], np.clip(T.step[src[ys, xs], xs] - PLAN[art]['darker'], 0, 10)


def breeze(T, art, p):
    """A few long level strokes on the water, half a step lighter or darker; they drift by one repeat a loop and stay below what the eye calls a flicker."""
    H = PLAN[art]['far']
    t = np.clip((YY - H) / (N - 1.0 - H), 0, 1)
    n = pvn((XX - p / 2.0) / 8.0, YY / 1.0, 2, 61)
    T.lift((YY > H) & (n > .74), .5 * np.ones((N, N)) * (.4 + t))
    T.lift((YY > H) & (n < .2), -.5 * np.ones((N, N)) * (.4 + t))


def banks(T, art):
    P = PLAN[art]
    H, F = P['far'], P['foot']
    for r in LEVEL[art]:
        on = XX >= np.round(bank_column(art, EDGE, r))
        near = r - H > 7
        T.put((YY == r) & on, 'it_dike', whole(5.4 + 1.2 * (vn(XX / 3.0, YY, 1.0, 31) - .5), 2) if near else 4.0)
        if near:
            T.put((YY == r + 1) & on, 'it_dike', 2.4)
    for at, a, b in ((EDGE, H + 1, F + 1),) + SHORT[art]:
        x = np.round(bank_column(art, at, YY))
        on = (YY > a) & (YY <= b)
        near = np.round(bank_column(art, at, YY - 1))                          # a flat one steps more than a column a row: no gaps
        T.put(on & (XX >= np.minimum(x, near + 1)) & (XX <= np.maximum(x, near - 1)), 'it_dike', 3.0)
        T.put(on & (YY > H + 7) & (XX == x + 1), 'it_dike', 5.4)


def walkway(L, art):
    """The bank the two meet on: sunlit grass over a dark side."""
    F = PLAN[art]['foot']
    L.put(YY == F + 1, 'it_dike', whole(6.0 + 1.6 * (vn(XX / 2.6, YY, 1.0, 41) - .5), 2))
    L.put(YY == F + 2, 'it_dike', whole(3.0 + .8 * (vn(XX / 2.0, YY, 1.0, 42) - .5), 2))


def ring(T, x, y, r):
    """A ripple round something in the water: the near and the far arc, open at both ends."""
    for i in range(-r, r + 1):
        if abs(i) > r - 1 or r < 3 and abs(i) == r:
            continue
        for s in (-1, 1):
            j = s * max(1, int(round(r * .34 * np.sqrt(max(0, 1 - (i / r) ** 2)))))
            if 0 <= x + i < N and 0 <= y + j < N and T.isa('it_ricedawn', 'it_swan')[y + j, x + i]:
                T.dot(x + i, y + j, 'it_ricedawn', 6.0 if s > 0 else 5.0)


def mirrored(T, L, axis, seed, torn=1, end=N - 1):
    """The things on L upside down in the water below the row `axis`, a step darker, some of their rows pushed aside by one column."""
    got = L.step >= 0
    ys, xs = np.nonzero(got & (YY <= axis))
    for y, x in zip(ys, xs):
        r = 2 * axis + 1 - y
        if r > end:
            continue
        d = r - axis
        c = x + (0 if not torn or d < 8 or _hash(r, 3, seed) < .72 else 1 if _hash(r, 5, seed) < .5 else -1)
        if 0 <= c < N:
            name = L.names[L.name[y, x]]
            T.dot(c, r, name, L.step[y, x] - 1.4 - 1.3 * (name == 'it_swan'))


def over(T, L):
    ys, xs = np.nonzero(L.step >= 0)
    for y, x in zip(ys, xs):
        T.dot(x, y, L.names[L.name[y, x]], L.step[y, x])
# ---- the egrets, drawn looking left. W white in the sun, w its shade, b bill, e eye, k leg, y foot, o the bare skin before the eye
WHITE = dict(W=('it_swan', 8.0), w=('it_swan', 4.8), b=('it_hair', .4), e=('it_hair', 0), k=('it_hair', .8), y=('it_paint_yellow', 5.6), o=('it_paint_yellow', 5.0), f=('it_swan', 6.4))
BODY = ['....WWWW.....',
        '...WWWWWWW...',
        '...WWWWWWWWW.',
        '....WWWWWWfww',
        '.....fwwww...']
NECK = {                                                                      # each ends on the body's first row
    'ess': ['...WWW.......', 'bbboeWW......', '....WWW......', '.....WW......', '....WW.......', '...WW........', '...WWW.......'],
    'tall': ['...WWW.......', 'bbboeWW......', '....WWW......', '.....WW......', '.....WW......', '....WW.......', '....WW.......', '...WWW.......', '...WWW.......'],
    'coil': ['..WWW........', 'bboeWW.......', '...WWWW......', '...WWWW......'],
    'down': ['.............'],
    'nod': ['.............', '...WWW.......', '..WWWWW......', '..eWWWWW.....', 'bboWwWWW.....', '...WWWW......'],
    'fish': ['...WWW.......', 'bbboeWW......', 'gg..WWW......', '.g...WW......', '....WW.......', '...WW........', '...WWW.......'],
}
LEGS = {
    'stand': ['.....k..k....', '.....k..k....', '.....k..k....', '....yy.yy....'],
    'step': ['.....k..k....', '....k...k....', '...k.....k...', '..yy....yy...'],
    'up': ['.....k..k....', '...kk...k....', '...y....k....', '.......yy....'],
    'deep': ['.....k..k....', '.....k..k....'],
    'wade': ['....k...k....', '...k....k....'],
}
STRIKE = ['...........WWWW...',
          '.........WWWWWWW..',
          '......WWWWWWWWWWW.',
          '....WWWWWWWWWWfwww',
          '...WWW.WWfwww.....',
          'beWW......k..k....',
          'b.........k..k....']


def egret(T, x, foot, neck, legs, flip=False, up=0):
    """An egret whose body begins at column x and whose feet stand on row `foot`."""
    low = LEGS[legs]
    top = foot - len(low) - up
    ink = dict(WHITE, g=('it_barnred', 5.0))
    if neck == 'strike':
        T.sprite(STRIKE, x - 5, foot, ink, flip)
        return
    T.sprite(low, x, foot - up, ink, flip)
    T.sprite(BODY, x, top, ink, flip)
    T.sprite(NECK[neck], x, top - len(BODY), ink, flip)


# the one in the field behind, about half as large
SMALL = {'ess': ['..WW....', 'bbeW....', '...WW...', '..WW....', '..WWWW..', '..WWWWWw', '...WWw..', '...k.k..', '...k.k..'],
         'tall': ['..WW....', 'bbeW....', '...WW...', '...WW...', '..WW....', '..WWWW..', '..WWWWWw', '...WWw..', '...k.k..', '...k.k..']}


def onlooker(T, x, foot, neck):
    T.sprite(SMALL[neck], x, foot, WHITE, True)


# ---- the farmer, looking right
def skin(v):
    return dict(s=('it_skin', v), l=('it_skin', v + .6), S=('it_skin', v - .8), n=('it_skin', v + .9), m=('it_skin', v - 2.0), c=('it_skin', v - .8), d=('it_skin', v - 1.8), w=('it_skin', v + 2.4), e=('it_hair', 0))


TONE = 5.6
CAP, COAT, COLLAR, TROUSERS, BOOT = 'it_cloth_plum', 'it_cloth_yellow', 'it_sheep', 'it_denim', 'it_paint_green'
INK = dict(skin(TONE), h=('it_hair', 8.6), H=('it_hair', 9.6), k=(CAP, 3.0), K=(CAP, 4.6), j=(CAP, 1.8))
FACE = ['..kkkkk...',
        '.kKKKkkk..',
        '.kkkkkkkjj',
        '.hhhssss..',
        '.hHhSssel.',
        '.hhsSssssn',
        '..hSsssss.',
        '...sssssm.',
        '...Sssss..',
        '....SSs...']


def head(T, x, y, eye='on', mood='flat', cap=0):
    """A head whose neck ends at (x, y). cap: rows the cap is lifted."""
    r = [list(q) for q in FACE]
    if eye == 'down':
        r[4][7], r[5][7] = 'c', 'e'
    elif eye == 'shut':
        r[4][7] = 'd'
    elif eye == 'wide':
        r[4][6] = 'w'
    if mood == 'glad':
        r[7][7], r[6][6] = 'm', 'c'
    elif mood == 'open':
        r[7][7], r[8][7] = 'm', 'm'
    T.sprite([''.join(q) for q in r], int(round(x)) - 5, int(round(y)), INK)


def edge(T, on, up, down):
    """Light along the upper edge of a limb and shade along its lower one, in runs, never a lone dot."""
    a, b = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(a & (shifted(a, 1, 0) | shifted(a, -1, 0)), up)
    T.lift(b & (shifted(b, 1, 0) | shifted(b, -1, 0)), down)


def arm(T, a, e, b, dim=0.0):
    """A sleeve from the shoulder a over the elbow e to the wrist b, a cuff and a hand."""
    on = thick(a, e, 1.5, 1.3) | thick(e, b, 1.3, 1.1)
    T.put(on, COAT, 5.4 - dim)
    edge(T, on, .8, -1.4)
    d = (np.array(b) - e) / max(1e-6, np.hypot(*(np.array(b) - e)))
    T.put(thick(b, b, 1.1, 1.1), COLLAR, 5.6 - dim)
    x, y = (int(round(v)) for v in np.array(b) + d * 1.6 - .5)
    T.put(box(x, y, x + 1, y + 1), 'it_skin', TONE - .4 * dim)


def boot(T, x, y, tip=0, dim=0.0):
    """A rubber boot, its sole on row y, its heel at column x; tip: rows the toe is lifted."""
    T.put(box(x, y - 3, x + 2, y - 1), BOOT, 3.8 - dim)
    T.put(box(x + 2, y - 3, x + 2, y - 2), BOOT, 5.4 - dim)
    T.put(box(x, y - 3, x + 2, y - 3), BOOT, 6.6 - dim)
    T.put(box(x, y, x + 2, y) | box(x + 2, y - tip, x + 4, y - tip) | box(x + 2, y - 1 - tip, x + 3, y - 1), BOOT, 3.2 - dim)
    T.put(box(x + 3, y - 1 - tip, x + 3, y - 1 - tip), BOOT, 5.2 - dim)


# legs: (heel column, rows above the bank) of the far and the near boot, from the hip's column
STANCE = {
    'stand': ((1, 0), (-2, 0)),
    'far': ((4, 0), (-5, 0)),
    'near': ((-5, 0), (3, 0)),
    'lift': ((-2, 0), (3, 4)),
    'lift2': ((-2, 0), (4, 3)),
    'back': ((1, 0), (-5, 1)),
}
# arms: elbow and wrist of the far and the near arm, from the shoulder
ARMS = {
    'swing': (((2, 4), (5, 6)), ((-2.4, 4), (-3, 8))),
    'swing2': (((-2, 4), (-2, 8)), ((2, 4), (5, 7))),
    'stride': (((2.6, 3), (6.0, 1.8)), ((-2.4, 4), (-3, 8))),
    'rest': (((1, 4), (2, 7)), ((-1.8, 3.6), (-2.2, 6.6))),
    'poise': (((3.6, 2.6), (7.4, 1.2)), ((-3.6, 2.8), (-6.4, 6))),
    'poise2': (((3.6, 3.4), (7.0, 4)), ((-3.6, 2.0), (-7.0, 3.6))),
    'offer': (((1, 4), (1, 7)), ((2.6, 3.8), (6.6, 5.4))),
    'cap': (((1, 4), (1, 7)), ((5.0, 1.8), (7.0, -3.4))),
}


def farmer(T, x, foot, stance, arms, eye, mood, lean=0.0, sink=0):
    """The farmer with the hip at column x. sink: rows the whole figure stands lower."""
    hip, sh = np.array((x, foot - 9.0 + sink)), np.array((x + lean, foot - 14.6 + sink))
    fa, na = ARMS[arms]
    far, near = STANCE[stance]
    arm(T, sh + (1, 1), sh + fa[0], sh + fa[1], 1.8)
    for (dx, up), dim, off in ((far, 1.0, .6), (near, 0.0, -.6)):
        b = (x + dx + 1, foot - 3.0 - up)
        knee = (b[0] + .8, hip[1] + .6) if up > 1 else ((hip[0] + b[0]) / 2 + .5, (hip[1] + b[1]) / 2)
        on = thick(hip + (off, 0), knee, 1.9, 1.6) | thick(knee, b, 1.6, 1.3)
        T.put(on, TROUSERS, 3.6 - dim)
        T.lift(on & ~shifted(on, -1, 0), .9)
        boot(T, int(round(x + dx)), foot - up, 1 if up > 1 else 0, dim)
    trunk = thick(sh + (0, 1.6), hip, 2.9, 2.6) & (YY >= sh[1] - .4)
    T.put(trunk, COAT, 5.0)
    T.lift(trunk & ~shifted(trunk, 1, 0), -1.6)
    T.lift(trunk & ~shifted(trunk, -1, 0), 1.0)
    T.lift(trunk & ~shifted(trunk, 0, -1), -1.4)
    head(T, sh[0] + .8 + lean * .2, sh[1], eye, mood)
    T.put(box(int(round(sh[0])) - 2, int(round(sh[1])), int(round(sh[0])) + 2, int(round(sh[1]))), COLLAR, 5.0)
    near = thick(sh + (-.6, 1.4), sh + na[0], 2.4, 2.2) | thick(sh + na[0], sh + na[1], 2.2, 2.0)
    T.lift(near & trunk, -1.2)
    arm(T, sh + (-.6, 1.4), sh + na[0], sh + na[1], 0.0)
# ---- the tale by pose
# the farmer: column of the hip, legs, arms, eye, mouth, lean
F_AT = {0: (16, 'far', 'swing', 'on', 'flat', .5), 1: (17, 'stand', 'rest', 'on', 'flat', .3), 2: (18, 'near', 'swing2', 'on', 'flat', .5), 3: (20, 'stand', 'rest', 'on', 'flat', .3),
        4: (21, 'lift', 'poise', 'wide', 'flat', 0), 8: (21, 'lift2', 'poise2', 'on', 'open', -.6), 9: (21, 'lift', 'poise', 'on', 'flat', .4), 10: (21, 'stand', 'rest', 'on', 'flat', 0),
        11: (21, 'stand', 'offer', 'on', 'glad', .4), 16: (21, 'stand', 'cap', 'on', 'glad', .4), 18: (21, 'stand', 'rest', 'on', 'glad', 0), 19: (21, 'lift', 'stride', 'on', 'glad', .5),
        24: (21, 'lift', 'poise', 'wide', 'open', 0), 25: (21, 'lift2', 'poise2', 'wide', 'open', -.6), 26: (21, 'stand', 'rest', 'on', 'flat', 0), 27: (20, 'back', 'rest', 'on', 'flat', 0), 28: (18, 'stand', 'rest', 'on', 'flat', 0),
        30: (16, 'back', 'rest', 'on', 'flat', 0), 31: (15, 'stand', 'rest', 'on', 'flat', 0)}
# the egret: column of the body, neck, legs, where: on the bank or rows in front of it
E_AT = {0: (50, 'ess', 'step', 0), 1: (49, 'ess', 'stand', 0), 2: (48, 'ess', 'step', 0), 3: (47, 'ess', 'up', 0), 9: (47, 'tall', 'up', 0), 10: (47, 'tall', 'stand', 0), 13: (47, 'nod', 'stand', 0),
        14: (47, 'tall', 'stand', 0), 15: (47, 'ess', 'deep', 5), 17: (49, 'coil', 'wade', 5), 19: (51, 'coil', 'deep', 5), 20: (51, 'strike', 'deep', 5), 21: (50, 'fish', 'deep', 5), 22: (50, 'fish', 'deep', 2), 23: (50, 'tall', 'stand', 0),
        28: (50, 'ess', 'stand', 0)}

# ripples: column from the egret's body, half width
RINGS = {15: ((7, 4),), 16: ((7, 6),), 17: ((7, 8),), 18: ((7, 9),), 20: ((-5, 3),), 21: ((-5, 5),), 22: ((-5, 7),)}
# the one that looks on from the field behind the farmer: its neck, and where it stands
G_AT = {0: 'ess', 14: 'tall', 29: 'ess'}
G_ON = {True: (-1, 29), False: (-1, 48)}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    F = P['foot']
    im = np.zeros((N, N, 3))
    T = Tones()
    T.put(YY >= 0, 'it_ricedawn', whole(sky(XX, YY, art), 4))
    mountain(T, art)
    water(T, art, p)
    breeze(T, art, p)
    banks(T, art)
    L = Tones()
    onlooker(L, *G_ON[art], at_pose(G_AT, p))
    mirrored(T, L, G_ON[art][1], 9, 0, F)
    over(T, L)
    L = Tones()
    x, stance, arms, eye, mood, lean = at_pose(F_AT, p)
    farmer(L, x, F, stance, arms, eye, mood, lean)
    ex, neck, legs, down = at_pose(E_AT, p)
    if not down:
        egret(L, ex, F, neck, legs)
    walkway(L, art)
    mirrored(T, L, F + 2, 7)
    over(T, L)
    if down:
        L = Tones()
        egret(L, ex, F + down, neck, legs)
        mirrored(T, L, F + down, 8)
        for q, r in RINGS.get(p, ()):
            ring(T, ex + q, F + down, r)
        over(T, L)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the walkers and the water')


if __name__ == '__main__':
    skies = {'sunrise': [(y, pk.shade('it_ricedawn', s)) for y, s in SKY[False] if 0 <= y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
