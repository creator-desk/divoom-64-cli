"""pictured-rocks-kayaks: kayaks pass under a tall sandstone wall painted by mineral water, for the Michigan series on a 64x64 LED panel.

The picture. A clear afternoon on Lake Superior, seen from the water. A pale sandstone wall runs from the left edge away to a point on the right, where a natural arch opens on the lake and the sky. Broadleaf trees and a few spruces
fringe its top. The clean cap rock is bare; from seep lines lower down run streaks of rust, orange, copper green and black, each a few threads of unlike length that jog at the ledges and fade into the stone. The waves have hollowed out its
foot. Three kayaks, yellow, orchid and red, head for the arch in single file over clear green shallows with pale slabs and boulders on the bottom; away from the wall the lake turns strong blue.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The nearest kayak glides forward eight columns with three strokes, near side and far side by turns; the second follows a little later and the third after that. Then the
paddles rest and the swell carries all three back to where they began. A thin spring falls from a ledge in the shaded hollow and rings the lake, and light thrown up from the water moves slowly under the overhang.

The face. The horizon lies seven rows lower; the wall climbs the left column beside the clock and runs on below the date. One set of hand-laid streaks serves both, placed by column and share of the wall's height. Nothing at x 10-54 above
row 28 changes.

The light comes from the right, behind us, not from the left as in the opener: the wall stands on the left and faces right. Colours: the series' ramps only. Pieces to copy: `wall` with `STREAKS`, `STAINS`, `LEDGES` and `CAVES`, `tip`
(the arch), `wood`, `water` with `SLABS`, `spring`, `nets`, `kayak` in three sizes with five paddle poses each."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pictured-rocks-kayaks'
FRAMES, SPEED = 48, 200
META = {"title": "Pictured Rocks", "category": "nature",
        "description": "Three kayaks glide over clear green shallows on Lake Superior, under a tall sandstone cliff streaked orange, green and black by mineral water, toward a natural arch. "
                       "#michigan #kayak #pixelart"}
TEXT = ('#06304C', '#66062C')         # the series' dark pair: a clock in deep lake blue and a date in dark cherry

# The series' ramps, as its opener sets them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear day sky, late afternoon: azure (0-2), soft azure (3-4), pale blue (5-6), pearl (7-8), honey cream (9-10)
    'mi_day': pk.make_ramp(['#3A94E2', '#64B2EE', '#94CEF4', '#C4E4F6', '#F2ECE2', '#FFF0C8']),
    # Great Lakes water by day: deep blue (0-2), strong blue (3), blue-green (4-5), turquoise (6-7), pale turquoise over sand (8), shine (9-10)
    'mi_lake': pk.make_ramp(['#0C3478', '#1558A6', '#1488BE', '#22B8C4', '#86E0D0', '#F6FCE8']),
    # pale sandstone cliff: violet (0-1), mauve (2-3), rose buff (4-5), buff (6-7), cream (8-10)
    'mi_cliff': pk.make_ramp(['#46346E', '#82588A', '#C88C78', '#F0BA88', '#FFDCAE', '#FFF4DA']),
    # its iron streaks, orange to rust; rusty feathers too: wine (0-1), rust (2-4), orange (5-7), apricot (8-10)
    'mi_rust': pk.make_ramp(['#461436', '#8A2A34', '#CC4C2A', '#F47E34', '#FFB26A', '#FFE2B4']),
    # its copper streaks: deep teal (0-2), copper green (3-5), pale green (6-8), mint (9-10)
    'mi_copper': pk.make_ramp(['#0C3A54', '#14666E', '#2A9C82', '#6CC89A', '#B2E6B8', '#ECFCDC']),
    # its manganese streaks, roofs, glass, dark hair, crows and tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'mi_ink': pk.make_ramp(['#080A24', '#161A46', '#2C366E', '#566AA4', '#98A8D6', '#E2E8F6']),
    # clear green shallows under the cliffs and over sandbars: blue-green (0-2), emerald (3-5), glass green (6-7), pale (8-10)
    'mi_shoal': pk.make_ramp(['#084C74', '#0C7C8C', '#1CAE96', '#62D6A6', '#B4F0C2', '#F4FEE2']),
    # deep broadleaf forest: blue shade (0-1), forest green (2-4), leaf (5-7), sunlit (8-10)
    'mi_forest': pk.make_ramp(['#0A2A4A', '#0E5050', '#1E7C4C', '#52AA4C', '#A0D25C', '#EAF49C']),
    # spruce: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'mi_spruce': pk.make_ramp(['#081C3C', '#0C3A50', '#146058', '#34886A', '#7AB88C', '#CCE8BE']),
    # cherry red, geraniums and cloth: wine (0-1), dark cherry (2-3), cherry (4-5), bright red (6), rose (7-8), pale (9-10)
    'mi_cherry': pk.make_ramp(['#440634', '#860C40', '#C8143E', '#F43C4C', '#FF8C8E', '#FFDCD4']),
    # white paint, sails, foam and cranes' light: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'mi_white': pk.make_ramp(['#4474BE', '#78A2DC', '#B0CEEE', '#DCEAF6', '#FFF8E8', '#FFFFFA']),
    # car paint and cloth, butter: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mi_butter': pk.make_ramp(['#6A2A4C', '#BC6044', '#F29E3A', '#FFCC4C', '#FFE890', '#FFFBD8']),
    # car paint and cloth, aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mi_teal': pk.make_ramp(['#12305E', '#14688A', '#26A0AA', '#5ED0C6', '#AEEEDC', '#F2FEF2']),
    # brown fur, horses, moose, bark and hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mi_fur': pk.make_ramp(['#22102E', '#542430', '#8C4230', '#C26C3E', '#EEA870', '#FFE6C4']),
    # flowers in lilac and pink, water lilies and cloth: violet (0-2), orchid (3-5), pink lilac (6-7), white (8-10)
    'mi_bloom': pk.make_ramp(['#4A2E88', '#8A4CB8', '#CC72CE', '#F2A4DC', '#FFD8EC', '#FFFCF8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mi_skin': pk.make_ramp(['#36162E', '#6A3234', '#A45A3C', '#DA9062', '#FAC09A', '#FFE8D4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mi_denim': pk.make_ramp(['#121E58', '#224488', '#3A72BA', '#6CA4DE', '#AAD2F2', '#F0F8F6']),
})
FINE = ('mi_day',)                    # the ramp laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='mi_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))

def curve(pts, x):
    """Straight pieces through (x, row) points."""
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the two layouts. top: the rock's upper edge; foot: the waterline; both as (column, row); the columns are the same in both, so one set of streaks serves face and art. lid: no leaf above this row under the date
PLAN = {
    True: dict(H=36, sky=[(0, 0.0), (10, 0.5), (20, 1.25), (28, 2.75), (33, 4.5), (35, 6.0)],
               top=[(-1, 8), (8, 9.5), (14, 12), (24, 14), (31, 17), (40, 18.5), (47, 21), (53, 22), (57, 24)],
               foot=[(-1, 49), (12, 46.5), (24, 44.5), (36, 42.5), (46, 41), (60, 40)],
               nose=[(48, 20.5), (57, 23.5), (60.5, 24.5), (61.5, 27), (60.5, 29), (61.6, 31), (60.4, 35), (61.4, 38), (61, 41), (50, 41)],
               arch=[(45.6, 41.6), (45.6, 35), (46.2, 30), (47.6, 27.6), (49.4, 28.6), (51.4, 31.4), (52.4, 34.6), (53.8, 37.4), (54.4, 41.6)],
               near=(14, 56), mid=(35, 50), far=(49, 44), leaf=1.0, lid=0, spruces=([(-1, 8), (19, 8), (36, 6)], [(8, 11), (28, 8), (44, 6)])),
    False: dict(H=43, sky=[(0, 0.8), (8, 1.0), (16, 1.5), (26, 2.5), (35, 4.0), (40, 5.5), (42, 6.5)],
                top=[(-1, 18), (6, 20.5), (11, 25), (18, 28), (30, 29.5), (40, 30.5), (47, 31.5), (53, 32.5), (57, 34)],
                foot=[(-1, 54.6), (12, 52.4), (24, 50.6), (36, 48.8), (46, 47.6), (60, 47)],
                nose=[(48, 30.5), (57, 33.5), (60.5, 34.5), (61.5, 36.5), (60.5, 38), (61.6, 40), (60.4, 43), (61.4, 45), (61, 48), (50, 48)],
                arch=[(45.6, 48.6), (45.6, 43), (46.2, 39), (47.6, 37), (49.4, 38), (51.4, 40.4), (52.4, 42.6), (53.8, 45), (54.4, 48.6)],
                near=(14, 61), mid=(35, 54), far=(50, 50), leaf=0.9, lid=25, spruces=([(2, 11), (10, 8)], [(6, 8), (47, 6)])),
}


# ---- the wall

# the buttresses, near to far: (column of the far edge at the top, at the foot, step of the bare rock)
FOLDS = [(7, 9, 6.6), (13, 17, 7.6), (21, 23, 6.0), (26, 29, 3.8), (35, 35, 7.4), (41, 40, 6.0), (64, 64, 5.0)]
# the ledges: (share of the height, first column, last column, drop in share over its length)
LEDGES = [(0.13, 0, 12, 0.02), (0.10, 15, 24, 0.0), (0.16, 29, 38, 0.0), (0.24, 4, 15, 0.0), (0.27, 22, 33, 0.02), (0.56, 0, 11, 0.0), (0.52, 13, 25, 0.02), (0.60, 30, 42, 0.0), (0.74, 8, 20, 0.0)]
# the mineral streaks, each a few threads side by side: (column at the head, share where it starts and where its longest thread ends, threads, columns it leans, ramp, step)
STREAKS = [
    (0, .30, .95, 4, 1, 'mi_rust', 3.6), (4, .36, .84, 2, 2, 'mi_rust', 6.0), (6, .25, .66, 2, 1, 'mi_ink', 1.0), (8, .33, .50, 1, 1, 'mi_rust', 2.0), (9, .44, .93, 2, 1, 'mi_rust', 5.4),
    (12, .50, .78, 1, 1, 'mi_copper', 4.6),
    (14, .23, .86, 3, 1, 'mi_copper', 3.4), (17, .29, .66, 2, 1, 'mi_ink', 1.4), (19, .27, .94, 3, 1, 'mi_rust', 3.8), (22, .40, .80, 2, 1, 'mi_rust', 6.2),
    (30, .22, .74, 2, 0, 'mi_ink', 1.0), (32, .31, .92, 3, 1, 'mi_rust', 5.4), (35, .38, .80, 1, 0, 'mi_copper', 5.0),
    (37, .26, .64, 1, 1, 'mi_rust', 2.4), (39, .30, .90, 2, 0, 'mi_copper', 3.4), (41, .34, .70, 1, 0, 'mi_ink', 1.8), (42, .28, .84, 2, 0, 'mi_rust', 4.6),
]
# where the stone between them is stained apricot: (first column, last, share where it starts and ends)
STAINS = [(0, 11, .36, .90), (17, 24, .38, .84), (31, 37, .40, .82)]
# the hollows the waves have cut at the foot: (column, half width, rows high)
CAVES = [(3, 4.5, 4.4), (12, 2.5, 1.6), (19, 5.0, 3.2), (27, 2.0, 2.0), (33, 4.0, 3.0), (41, 3.0, 2.4)]


def wall(T, P):
    a, z = curve(P['top'], XX), curve(P['foot'], XX)
    v = (YY - a) / (z - a)
    on = (YY >= np.floor(a + 0.5)) & (YY <= np.floor(z + 0.5)) & (XX <= 56)
    s, fold = np.full((N, N), 5.0), np.full((N, N), 9)
    for i, (x0, x1, step) in reversed(list(enumerate(FOLDS))):
        edge = x0 + (x1 - x0) * v + 1.2 * (vn(YY, 0 * YY + i, 5.0, 3) - 0.5)
        s, fold = np.where(XX < edge, step, s), np.where(XX < edge, i, fold)
    s = s + 0.8 * (v < 0.22)                                         # the clean cap rock, paler
    T.put(on, 'mi_cliff', whole(s, 2))
    for at, x0, x1, dip in LEDGES:
        for x in range(x0, x1 + 1):
            if float(vn(x, at * 40, 2.6, 8)) < 0.30:
                continue
            y = int(round(a[0, x] + (at + dip * (x - x0) / (x1 - x0)) * (z - a)[0, x]))
            T.dot(x, y, 'mi_cliff', T.step[y, x] - 1.8)
            T.dot(x, y - 1, 'mi_cliff', min(9.4, T.step[y - 1, x] + 0.8))
    grain = vn(XX / 1.3, v * 2.2, 1.0, 71)
    for x0, x1, v0, v1 in STAINS:
        T.put(on & (XX >= x0) & (XX <= x1) & (v > v0 + 0.16 * _hash(XX, 0 * XX, 72)) & (v < v1 - 0.2 * _hash(XX, 0 * XX, 73)) & (grain > 0.42), 'mi_rust', whole(8.2 - 0.8 * (fold % 2 == 0), 2))
    for i, (x, v0, v1, many, lean, ramp, step) in enumerate(STREAKS):
        longest = int(_hash(float(i), 1.0, 81) * many)
        for c in range(many):
            begin = v0 + (0.0 if c == longest else 0.05 + 0.12 * float(_hash(float(i), c + 2.0, 82)))
            end = v1 if c == longest else v0 + (v1 - v0) * (0.48 + 0.40 * float(_hash(float(i), c + 3.0, 83)))
            for y in range(N):
                at = min(N - 1, x + c)
                w = float(v[y, at])
                if not begin <= w <= end:
                    continue
                u = (w - v0) / (v1 - v0)
                jog = sum(w > q for q, x0, x1, _ in LEDGES if x0 <= x <= x1 and v0 + 0.06 < q < v1 - 0.06)
                at = x + c + int(lean * u + 0.5) + jog - (1 if jog > 1 else 0)
                if 0 <= at < N and on[y, at]:
                    left = (end - w) / max(0.01, end - begin)
                    fade = {'mi_rust': 2.6, 'mi_copper': 2.2, 'mi_ink': 2.0, 'mi_cliff': -1.2}[ramp]
                    T.dot(at, y, ramp, whole(step + (0.5 if c != longest else 0) - 0.8 * (w - begin < 0.07) + fade * max(0, 1 - left / 0.30) - 0.8 * (fold[y, at] == 3), 2))
    cut = np.floor(z + 0.5) - YY                                      # rows above the waterline
    hollow = np.zeros((N, N))
    for x, w, tall in CAVES:
        hollow = np.maximum(hollow, tall * np.sqrt(np.clip(1 - ((XX - x) / w) ** 2, 0, 1)) + 0.4 * (vn(XX, 0 * XX, 1.5, 31) - 0.5))
    T.put(on & (cut >= 1) & (cut <= np.maximum(hollow, 0) + 0.5) & (hollow > 0.8), 'mi_cliff', whole(1.6 - 0.9 * (cut >= hollow - 0.8), 2))
    T.put(on & (cut >= 1) & (cut < 2) & (hollow <= 0.8), 'mi_cliff', 3.6)
    shelf = vn(XX, 0 * XX, 3.2, 33)
    T.put(on & (cut < 1), 'mi_cliff', np.where(shelf > 0.45, 5.0, 2.2))
    return a, z


def tip(T, P):
    """The point with its arch: a blunt outer leg, a thick roof, the shaded inner wall, and the lake and sky through the opening."""
    top, foot = P['nose'][1][1], P['foot'][-1][1]
    n = poly(P['nose'], 0.9 * (vn(YY, 0 * YY, 2.2, 91) - 0.5))
    v = (YY - top) / (foot - top)
    s = np.where(XX > 57 + 1.5 * (vn(YY, 0 * YY, 3.0, 92) - 0.5), 4.6, 6.8) + 0.8 * (v < 0.18)
    T.put(n, 'mi_cliff', whole(s, 2))
    for at, x0, x1, deep in ((0.20, 50, 60, 1.6), (0.46, 51, 59, 1.6), (0.66, 54, 60, 1.4)):
        y = int(round(top + at * (foot - top)))
        for x in range(x0, x1 + 1):
            if n[y, x] and float(vn(x, at * 30, 2.2, 93)) > 0.3:
                T.dot(x, y, 'mi_cliff', T.step[y, x] - deep)
    T.put(n & (v > 0.84 - 0.10 * vn(XX, 0 * XX, 2.0, 94)), 'mi_cliff', np.where(XX > 57, 2.6, 3.4))
    T.put(n & (YY >= foot - 0.6), 'mi_cliff', 1.6)
    for x, v0, v1, ramp, step in ((52, .24, .50, 'mi_rust', 5.0), (55, .26, .78, 'mi_rust', 3.8), (56, .34, .62, 'mi_rust', 6.0), (54, .5, .7, 'mi_ink', 2.2)):
        T.put(n & (XX == x + (v > 0.46)) & (v >= v0) & (v <= v1), ramp, step)
    hole = poly(P['arch'])
    rim = poly([(q[0] - 2.4, q[1] - 1.6) for q in P['arch']])
    T.put(rim & ~hole & (T.step >= 0) & (YY <= foot + 1), 'mi_cliff', np.where(XX < 46, 2.4, 1.6))   # the roof's underside and the landward wall, turned from the sun
    return hole


# ---- the wood along the top

# spruces by hand, boughs hanging on alternate sides: a the shaded side, b the body, c the lit side, t the trunk
SPRUCE = {
    11: ['...b...', '...bc..', '..ab...', '..abcc.', '.aabb..', '..abbc.', '.aabbcc', 'aaabbc.', '.aabbbc', 'aabbbcc', '.aabbb.'],
    8: ['..b...', '..bc..', '.abb..', '.abbc.', 'aabbcc', '.abbc.', 'aabbcc', '.abbb.'],
    6: ['.b..', '.bc.', 'abb.', '.bbc', 'aabc', '.bb.'],
}


def wood(T, P):
    top = curve(P['top'], XX)
    for x, tall in P['spruces'][0]:                                  # the ones that stand behind the leaves
        T.sprite(SPRUCE[tall], x, int(round(float(curve(P['top'], x + 2)))) - 2, dict(a=('mi_spruce', 1.6), b=('mi_spruce', 2.6), c=('mi_spruce', 5.0)))
    for i, (x, r) in enumerate(CROWNS):
        r = r * P['leaf']
        y = float(curve(P['top'], x)) - r * 0.5
        u, w = (XX - x) / r, (YY - y) / (r * 0.9)
        d = np.hypot(u, w) + 0.40 * (vn(XX, YY, 1.5, 40 + i) - 0.5)
        own = 0.55 * u - 0.8 * w + 0.7 * (vn(XX, YY, 1.7, 60 + i) - 0.5)
        T.put((d < 1) & (YY <= top + 0.8) & ((YY >= P['lid']) | (np.abs(XX - 31) > 15)), 'mi_forest', whole(np.select([own > 0.62, own > 0.25, own > -0.25], [6.6, 5.0, 3.4], 1.8), 1))
    for x, tall in P['spruces'][1]:
        T.sprite(SPRUCE[tall], x, int(round(float(curve(P['top'], x + 2)))), dict(a=('mi_spruce', 1.6), b=('mi_spruce', 2.6), c=('mi_spruce', 5.4)))


CROWNS = [(0, 4.6), (7, 3.8), (12, 4.4), (17, 3.2), (21, 3.8), (26, 3.2), (30, 2.8), (34, 3.2), (38, 2.4), (42, 2.6), (46, 2.2), (50, 2.2), (54, 1.8), (57, 1.3), (3, 3.2), (15, 2.8), (24, 2.4), (32, 2.2), (40, 1.8)]


# ---- the lake

# pale slabs on the bottom, drawn as they lie seen from above the water: corners as (column, share of the way from the horizon to our feet), step of the sunlit top
SLABS = [([(-2, .56), (6, .55), (11, .60), (7, .66), (-2, .67)], 6.2), ([(-2, .80), (3, .76), (10, .79), (12, .86), (6, .91), (-2, .90)], 7.2),
         ([(14, .91), (20, .86), (30, .87), (35, .93), (29, .985), (17, .98)], 6.8), ([(27, .70), (37, .665), (42, .69), (40, .735), (29, .75)], 5.2)]
CRACKS = [((22, .86), (25, .98))]                                     # a joint across one of them
STONES = [(20.5, .82, 2.2), (40, .80, 2.0), (36.5, .865, 1.5), (16, .70, 1.6), (7, .985, 2.6)]


def water(T, P, p=0):
    """Strong blue far out, emerald toward the wall, and near us clear pale green over slabs and boulders."""
    H = P['H']
    z = curve(P['foot'], XX)
    deep = (64 - H) / 28.0
    d = (YY - z) / deep                                                # rows out from the wall
    off = XX * 0.66 + d * 0.66 + 9 * (vn(XX / 7, YY, 1.0, 51) - 0.5) + 4 * (vn(XX / 3, YY, 4.0, 56) - 0.5)       # how far out from the shallows
    T.put(YY >= H, 'mi_lake', whole(np.where(YY < H + 1, 3.4, np.interp(off, [38, 44, 52], [3.2, 2.2, 1.5]) + 0.6 * (vn(XX / 8, YY, 1.0, 50) > 0.70)), 2))
    s = np.interp(off, [0, 12, 24, 34, 41], [5.0, 4.4, 3.6, 2.6, 1.6]) + 0.6 * (vn(XX / 7, YY, 1.2, 52) - 0.5)
    on = (YY >= H) & (off < 41) & (YY >= z - 1)
    T.put(on, 'mi_shoal', whole(s, 2))
    row = lambda w: H + w * (64 - H)
    ripple = np.where(np.floor(YY) % 5 == 2, 1.0, 0.0)                     # the surface bends what lies under it
    for pts_, step in SLABS:
        pts = [(x, row(w)) for x, w in pts_]
        T.put(poly([(x + 1.2, y + 1.5 * deep) for x, y in pts], ripple) & on, 'mi_shoal', 1.8)
        T.put(poly(pts, ripple) & on, 'mi_shoal', whole(step + 0.8 * (YY < row(min(w for _, w in pts_)) + 1.6) - 0.5 * (vn(XX / 6.0, YY, 1.6, 54) > 0.7), 2))
    for (x0, w0), (x1, w1) in CRACKS:
        for c, r in pk.line(x0, row(w0), x1, row(w1)):
            if 0 <= c < N and r < N:
                T.dot(c, r, 'mi_shoal', 3.2)
    for x, w, r in STONES:
        y, b = row(w), r * 0.62 * deep
        T.put((np.hypot((XX - x - 0.6) / (r * 1.1), (YY - y - 0.9) / b) < 1) & on, 'mi_shoal', 1.6)
        T.put((np.hypot((XX - x) / r, (YY - y) / b) < 1) & on, 'mi_shoal', whole(3.2 + 1.8 * (YY < y), 1))
    for r, keep in ((1, 1.0), (2, 0.62), (3, 0.46), (4, 0.26)):     # the wall turned over in the water: level pieces, shaded rock first, then its warm streaks, breaking up toward us
        for x in range(0, 61):
            if 46 <= x <= 53:
                continue
            c = x // 4 * 4 + 2
            y = int(math.floor(z[0, min(60, c)] + 0.5)) + r
            if y < N and (r < 3 or x < 24) and float(vn(x / 5.0 + r * 3.7, r * 2.3, 1.0, 57)) < keep:
                warm = any(x0 <= x <= x1 for x0, x1, _, _ in STAINS)
                T.dot(x, y, *(('mi_shoal', 1.0) if r == 1 else ('mi_cliff', 4.6) if warm and r == 3 else ('mi_cliff', 1.4 + 0.4 * r)))


SPRING = (27, .34)                     # the spring's column and the share of the wall's height where it comes out


def spring(T, P, p):
    """A thin fall of spring water in the shaded hollow: one unbroken thread that a ledge throws a pixel sideways and splits, its light sliding 2 px a pose, and the ring it makes on the lake."""
    x, v = SPRING
    a, z = float(curve(P['top'], x)), float(curve(P['foot'], x))
    y0, y1 = int(round(a + v * (z - a))), int(math.floor(z + 0.5)) + 1
    ledge = y0 + int(0.42 * (y1 - y0))
    for y in range(y0 - 1, y1 - 1):                                    # the wet rock round it
        for q in (-1, 0, 1, 2):
            if q >= 0 or float(vn(y, q, 2.0, 61)) > 0.4:
                T.dot(x + q, y, 'mi_cliff', 2.2)
    for q in (-2, -1, 0):
        T.dot(x + q, y0 - 1, 'mi_cliff', 6.6)
        T.dot(x + q + 1, ledge, 'mi_cliff', 5.0)
    for y in range(y0, y1 + 1):
        run = ((y - 2 * p) % 16) / 16
        c = 0 if y <= ledge else 1
        T.dot(x + c, y, 'mi_white', whole(5.0 + 1.5 * (y - y0) / (y1 - y0) + (2.2 if run < 0.35 else -1.0 if run > 0.7 else 0.4), 2))
        if y > y1 - 4:
            T.dot(x + (y % 2) * 2, y, 'mi_white', 3.0)
    for at in (0, 8, 16, 24):                                            # a ring each eight poses, near and far arcs only
        age = (p - at) % BEATS
        if age < 8:
            w, h = 1.5 + age * 0.62, age * 0.30
            s = 7.8 - 0.55 * age
            for i in range(-int(w), int(w) + 1):
                if abs(i) < w * 0.75:
                    T.dot(x + 1 + i, y1 + 1 + round(h), 'mi_shoal', s)


def nets(T, P, p):
    """Light thrown up from the water: soft patches that move slowly under the overhang."""
    z = np.floor(curve(P['foot'], XX) + 0.5)
    cut = z - YY
    here = (T.name == T.index('mi_cliff')) & (cut >= 0) & (cut < 5) & (T.step < 3.0) & (YY < N)
    t = 2 * math.pi * p / BEATS
    g = np.sin(XX * 0.9 + YY * 1.3 + 1.6 * np.sin(t)) * np.sin(XX * 0.45 - YY * 1.1 + 1.6 * np.cos(t) + 1.0)
    T.step[here] = np.where(g > 0.42, T.step + 1.8, np.where(g > 0.15, T.step + 0.8, T.step))[here]


# ---- the kayaks, all bound for the arch. d deck, D its raised ends, o the side in shade, K the cockpit, k the dark water under it
KAYAK = {
    'near': (['D...............d', '.Dddddddkkkdddddd'.replace('kkk', 'KKK'), '..oooooooooooooo.', '....kkkkkkkkkk...'], 9),
    'mid': (['d..........d', '.dddddKKdddd', '..oooooooo..', '...kkkkkk...'], 6),
    'far': (['dddddddd', '.oooooo.', '..kkkk..'], 4),
}
# the people, seen from the side: c cap, s skin, h hair, v life jacket, V its shade, a sleeve; the last row sits in the cockpit
PADDLER = {
    'near': ['.hhh..', 'hhhh..', 'hhss..', '.hss..', '..s...', 'vwwv..', 'VvvvaS', 'Vvvaa.', '.VVV..'],
    'mid': ['.cc.', '.hs.', 'vvv.', 'Vvva', 'Vvv.'],
    'far': ['cs', 'vv', 'vv'],
}
LOOKS = {
    'near': dict(d=('mi_butter', 6.6), D=('mi_butter', 8.0), o=('mi_butter', 3.6), K=('mi_ink', 1.0), k=('mi_shoal', 0.6), w=('mi_cherry', 7.0), s=('mi_skin', 6.6), S=('mi_skin', 6.6), h=('mi_fur', 2.2), v=('mi_cherry', 5.6), V=('mi_cherry', 3.6), a=('mi_denim', 2.6)),
    'mid': dict(d=('mi_bloom', 4.6), D=('mi_bloom', 6.4), o=('mi_bloom', 2.4), K=('mi_ink', 1.0), k=('mi_shoal', 0.6), c=('mi_teal', 7.4), s=('mi_skin', 4.6), h=('mi_ink', 0.6), v=('mi_butter', 6.4), V=('mi_butter', 4.4), a=('mi_denim', 1.6)),
    'far': dict(d=('mi_cherry', 5.8), o=('mi_cherry', 3.4), k=('mi_shoal', 0.6), c=('mi_fur', 1.6), s=('mi_skin', 7.0), v=('mi_butter', 7.4)),
}
# the paddle from the cockpit: the far blade, the near blade, as (columns, rows up), and whether it passes in front of the body
PADDLE = {
    'near': {'catch': ((-6, 8), (10, 0), 0), 'pull': ((9, 8), (-4, 0), 1), 'far': ((10, 1), (-6, 6), 0), 'back': ((-4, 1), (9, 7), 0), 'rest': ((10, 4), (-5, 1), 1)},
    'mid': {'catch': ((-2, 5), (6, 0), 0), 'pull': ((6, 5), (-3, 0), 1), 'far': ((7, 1), (-2, 5), 0), 'back': ((-3, 1), (6, 5), 0), 'rest': ((6, 4), (-4, 2), 0)},
    'far': {'catch': ((-2, 3), (4, 0), 0), 'pull': ((3, 3), (-2, 0), 1), 'far': ((4, 1), (-2, 3), 0), 'back': ((-2, 1), (3, 3), 0), 'rest': ((4, 2), (-3, 1), 0)},
}


def kayak(T, x, y, size, pose):
    """A kayak with its cockpit at column x and its deck on row y."""
    rows, seat = KAYAK[size]
    ink, man = LOOKS[size], PADDLER[size]
    (ax, ay), (bx, by), front = PADDLE[size][pose]

    def paddle():
        pts = pk.line(x + ax, y - ay, x + bx, y - by)
        for c, r in pts:
            T.dot(c, r, 'mi_ink', 1.6 if size == 'near' else 3.0)
        for (c, r), up in (((x + ax, y - ay), ay), ((x + bx, y - by), by)):
            side = 1 if c > x else -1
            blade = {'near': ((0, 0), (side, 0), (0, -1), (side, -1), (side, 1)), 'mid': ((0, 0), (side, 0), (0, -1)), 'far': ((0, 0),)}[size]
            for i, j in blade:
                T.dot(c + i, r + j, 'mi_white', 9.2 if j < 1 else 6.6)
    if not front:
        paddle()
    T.sprite(rows, x - seat, y - (size != 'far') + len(rows) - 1, ink)
    T.sprite(man, x - (2 if size == 'near' else 1), y, ink)
    if front:
        paddle()


def steps(go, back):
    """Columns moved at each pose: out over the poses `go`, held, and home again over `back`."""
    return lambda p, far: int(round(far * (ease((p - go[0]) / (go[1] - go[0])) - ease((p - back[0]) / (back[1] - back[0])))))


STROKES = ['catch'] * 3 + ['pull'] * 3 + ['far'] * 3 + ['back'] * 3
FLEET = {                                                              # when each sets off, how many columns it goes, and its moves
    'far': (5, 3, steps((5, 17), (20, 31))), 'mid': (3, 5, steps((3, 17), (19, 31))), 'near': (1, 8, steps((1, 18), (20, 31))),
}


def fleet(T, P, p):
    for size in ('far', 'mid', 'near'):
        start, far, move = FLEET[size]
        x, y = P[size]
        if size == 'near' and P['H'] < 40:                              # its shadow on the bottom, a little behind and below
            for i in range(-9, 8):
                for j in range(5 + (abs(i) > 5), 7):
                    c = x + move(p, far) - 2 + i
                    if 0 <= c < N and T.names[T.name[min(N - 1, y + j), c]] == 'mi_shoal':
                        T.dot(c, y + j, 'mi_shoal', max(1.2, T.step[min(N - 1, y + j), c] - 2.4))
        i = p - start
        kayak(T, x + move(p, far), y, size, (STROKES * 2)[i] if 0 <= i < 18 else 'rest')


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    water(T, P, p)
    B = Tones(); over(B, T)
    wood(T, P)
    a, z = wall(T, P)
    hole = tip(T, P)
    T.put(hole & (YY < P['H']), 'mi_day', 5.0)
    over(T, B, hole & (YY >= P['H']))
    uncross(T)
    nets(T, P, p)
    spring(T, P, p)
    fleet(T, P, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'kayaks')


if __name__ == '__main__':
    skies = {'clear day': [(y, pk.shade('mi_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
