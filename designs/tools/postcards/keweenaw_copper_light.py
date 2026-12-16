"""keweenaw-copper-light: a forest road over a rocky ridge, an old copper mine's shaft house and Lake Superior in low light, for the Michigan series on a 64x64 LED panel.

The picture. Late in the day on a ridge like Brockway Mountain's, at the tip of the Keweenaw. A narrow two-lane road comes out from behind a spruce at the crest, runs along the bare red-brown rock, turns round one bend between spruce and
broadleaf trees and passes close by us. Over the forest stands an old copper mine's shaft house, after the rock-house of the Quincy Mine: one long sloping side that climbs to a narrow head under a slanted shed roof, a broader body under a skirt
of roof, a round ore bin and a raking prop, all in weathered sheet metal. Beyond lies Lake Superior, deep blue, with the low sun's broken copper path. Near us ripen thimbleberries, with broad soft five-pointed leaves and a white flower.

The gathering. The real shaft house stands above Hancock, some thirty miles down the peninsula from Brockway Mountain Drive; bringing the two into one view is the plan's, not a place to stand.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Two cyclists, half a ride apart, come over the crest, roll along the ridge, lean round the bend and pass away behind the near spruce, the first coming over the crest again
while the second is still on the near stretch; each is in the picture only once at any moment, and both are back in their places as the loop closes. The sun's path breathes slowly, a breeze goes once through the thimbleberry leaves, and in the art
version a raven soars across the open sky.

The face. The same land ten rows lower, the shaft house in the right column, plain sky behind the clock and no raven. Nothing at x 10-54 above row 28 changes.

Light: from the left, over the lake, as in the rest of the series; mean luma of frame 0 about 125 (art) and 135 (face).

Helpers to copy: shaft_house, superior (PATH), road and rider_at (a road by hand-laid column, row and width, and riders whose size and speed follow it), BIKES (cyclists of 4, 6, 8, 9 and 11 px), outcrops, berries (LEAF, BERRY, FLOWER), near_spruce, raven."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'keweenaw-copper-light'
FRAMES, SPEED = 48, 200
META = {"title": "Keweenaw", "category": "nature",
        "description": "Cyclists roll down a ridge road on Michigan's Keweenaw Peninsula below an old copper mine's shaft house, Lake Superior gleaming beyond and thimbleberries ripe beside the road. "
                       "#michigan #keweenaw #pixelart"}
# the series' dark pair, for pale skies
TEXT = ('#06304C', '#66062C')

# the series' ramps, from the opener
pk.register_ramps({
    # deep broadleaf forest: blue shade (0-1), forest green (2-4), leaf (5-7), sunlit (8-10)
    'mi_forest': pk.make_ramp(['#0A2A4A', '#0E5050', '#1E7C4C', '#52AA4C', '#A0D25C', '#EAF49C']),
    # spruce: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'mi_spruce': pk.make_ramp(['#081C3C', '#0C3A50', '#146058', '#34886A', '#7AB88C', '#CCE8BE']),
    # cherry leaf, lily pads and lawns: teal shade (0-1), green (2-4), fresh leaf (5-7), lime light (8-10)
    'mi_leaf': pk.make_ramp(['#0C4452', '#127452', '#30A44E', '#78CE54', '#C2EA72', '#F6FCBE']),
    # cherry red, geraniums and cloth: wine (0-1), dark cherry (2-3), cherry (4-5), bright red (6), rose (7-8), pale (9-10)
    'mi_cherry': pk.make_ramp(['#440634', '#860C40', '#C8143E', '#F43C4C', '#FF8C8E', '#FFDCD4']),
    # white paint, sails, foam and cranes' light: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'mi_white': pk.make_ramp(['#4474BE', '#78A2DC', '#B0CEEE', '#DCEAF6', '#FFF8E8', '#FFFFFA']),
    # its manganese streaks, roofs, glass, dark hair, crows and tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'mi_ink': pk.make_ramp(['#080A24', '#161A46', '#2C366E', '#566AA4', '#98A8D6', '#E2E8F6']),
    # car paint and cloth, butter: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mi_butter': pk.make_ramp(['#6A2A4C', '#BC6044', '#F29E3A', '#FFCC4C', '#FFE890', '#FFFBD8']),
    # car paint and cloth, aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mi_teal': pk.make_ramp(['#12305E', '#14688A', '#26A0AA', '#5ED0C6', '#AEEEDC', '#F2FEF2']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mi_skin': pk.make_ramp(['#36162E', '#6A3234', '#A45A3C', '#DA9062', '#FAC09A', '#FFE8D4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mi_denim': pk.make_ramp(['#121E58', '#224488', '#3A72BA', '#6CA4DE', '#AAD2F2', '#F0F8F6']),
    # brown fur, horses, moose, bark and hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mi_fur': pk.make_ramp(['#22102E', '#542430', '#8C4230', '#C26C3E', '#EEA870', '#FFE6C4']),
    # ---- this picture's own
    # late sky over the lake: soft blue (0-2), pearl lilac (3-4), rose peach (5-6), apricot (7-8), pale gold (9-10)
    'mi_keweenaw_sky': pk.make_ramp(['#5A90DC', '#8CB6E8', '#C2CCE8', '#F4D0C0', '#FFC488', '#FFE4A8']),
    # Lake Superior and the low sun on it: deep blue (0-3), blue violet (4-5), copper rose (6), copper (7-8), gold (9-10)
    'mi_keweenaw_lake': pk.make_ramp(['#08286C', '#104490', '#2A5CB0', '#9A5C92', '#F0904E', '#FFDC8E']),
    # weathered sheet metal: night violet (0-1), slate blue (2-4), silver lilac (5-6), warm silver (7-8), pale gold (9-10)
    'mi_keweenaw_metal': pk.make_ramp(['#1E1C50', '#3A427E', '#66709E', '#9CA2C0', '#DCC0B0', '#FFE0AC']),
    # red-brown ridge rock: ink violet (0-1), plum (2-3), russet (4-5), copper (6-7), honey (8-10)
    'mi_keweenaw_rock': pk.make_ramp(['#2A1C50', '#5A3868', '#965260', '#CC7850', '#F2A868', '#FFDCA4']),
    # the road: violet (0-3), slate lilac (4-5), warm grey (6-7), cream (8-10)
    'mi_keweenaw_road': pk.make_ramp(['#2C2A5E', '#4C4A80', '#7874A2', '#AAA0B8', '#DCC2BA', '#FAE4C8']),
})
FINE = ('mi_keweenaw_sky',)          # ramps laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


# ---- the lake and the light on it

def superior(T, P, p):
    """Lake Superior: wide and deep blue, darkest at the horizon's far end, with the low sun's broken path in hand-laid level pieces (column, length, step) for each row; the whole path breathes once a loop, slowly, along the lake's own ramp."""
    H, foot, cx = P['H'], P['H'] + P['deep'], P['path']
    q = (YY - H) / P['deep']
    s = np.interp(q, [0, 0.12, 0.5, 1.0], [2.6, 1.4, 1.9, 2.4])
    s = s + 0.5 * (vn(XX / 8.0, YY, 1.0, 5) > 0.70)
    T.put((YY >= H) & (YY <= foot + 6), 'mi_keweenaw_lake', whole(s, 2))
    for j, row in enumerate(PATH):
        y = H + j
        for at, long, step in row:
            up = 0.75 * math.sin(2 * math.pi * p / BEATS - 0.5 * j)
            for i in range(long):
                end = long > 2 and i in (0, long - 1)
                T.dot(cx + at + i, y, 'mi_keweenaw_lake', whole(min(10, step + up - (1.4 if end else 0)), 2))


# the sun's path, row by row from the horizon: pieces as (column from the middle, length, step); some rows nearly empty, none under its twin
PATH = [[(-4, 8, 8.6), (6, 3, 6.4)], [(-8, 3, 6.6), (-3, 5, 9.4)], [(-5, 7, 9.0), (4, 2, 6.4)], [(-2, 6, 9.4)], [(-1, 5, 8.6), (6, 4, 6.4)], [(-6, 8, 9.2)], [(-9, 3, 6.2), (-3, 7, 8.6)], [(0, 7, 9.0)],
        [(-6, 5, 8.2), (3, 3, 6.6)], [(-3, 9, 9.0)], [(-8, 4, 6.2), (0, 4, 8.2)], [(-5, 7, 8.6), (5, 4, 6.2)], [(-1, 8, 8.8)], [(-7, 5, 7.2), (2, 4, 8.0)], [(-4, 8, 8.4)]]


# ---- the shaft house

def shaft_house(T, x0, top):
    """The old mine's shaft house, 28 x 29 px, the foot of its long sloping side at column x0. That side climbs from the ground in one bent line to a narrow tall head with a slanted shed roof; a broader body under a skirt of roof hangs on it, over a
    round ore bin, with one raking prop. Silver sheet metal in late light from the left: the walls toward us mid grey, the right-hand ones violet, every roof copper. Small square openings, without bars."""
    m, c = 'mi_keweenaw_metal', 'mi_keweenaw_rock'
    at = lambda pts: poly([(x0 + a, top + b) for a, b in pts])
    seam = 0.5 * ((XX - x0) % 3 == 1)                                        # upright seams of the sheets
    line(T, x0 + 25, top + 20, x0 + 28, top + 31, m, 1.4)
    for i, s in enumerate((4.6, 5.8, 6.6, 6.2, 5.2, 4.2, 3.4, 2.8, 2.2, 1.8, 1.4)):
        for j in range(20, 32):
            T.dot(x0 + 14 + i, top + j, m, s - (2.0 if j == 20 else 1.0 if j == 25 else 0))
    side = at([(-1.5, 32.5), (4.5, 25.5), (9.5, 18.5), (13, 11.5), (15.4, 4.5), (17, 4.5), (17, 32.5)])
    T.put(side, m, whole(4.0 - seam, 2))
    edge = side & ~np.roll(side, 1, 1)
    T.put(edge | (side & ~np.roll(side, 1, 0)), c, 8.4)
    T.put(np.roll(edge, 1, 1) & side, c, 6.2)
    T.put(at([(12.5, 13.5), (21.5, 13.5), (21.5, 20.5), (12.5, 20.5)]), m, whole(5.6 - seam, 2))
    T.put(at([(21.5, 13.5), (25.5, 14.5), (25.5, 19.5), (21.5, 20.5)]), m, 2.0)
    T.put(at([(14.5, 10.5), (21.5, 10.5), (21.5, 13.5), (11.5, 13.5)]), c, 7.4)
    T.put(at([(21.5, 10.5), (23.5, 10.5), (26.5, 14.5), (21.5, 13.5)]), c, 3.4)
    T.put(at([(12.5, 13.5), (21.5, 13.5), (21.5, 14.5), (12.5, 14.5)]), m, 3.0)
    T.put(at([(15.5, 1.5), (21.5, 2.5), (21.5, 10.5), (15.5, 10.5)]), m, whole(5.6 - seam, 2))
    T.put(at([(21.5, 2.5), (23.5, 3.5), (23.5, 10.5), (21.5, 10.5)]), m, 2.0)
    T.put(at([(14.5, -0.5), (16.5, -0.5), (24.5, 2.5), (24.5, 3.5), (21.5, 3.5), (14.5, 1.2)]), c, 8.0)
    for x, y in ((18, 6), (18, 9), (14, 17), (16, 17), (19, 17)):
        T.dot(x0 + x, top + y, m, 0.6)
    for x, y in ((16, 4), (15, 20), (15, 21), (21, 15), (10, 23), (10, 24)):           # rust
        T.dot(x0 + x, top + y, c, 4.8)


# ---- a raven

# a small raven soaring, seen a little from below: one long far wing, a shorter near one, the tail to one side
RAVEN = [['k........', '.kk....kk', '...kkkk..', '...kk....'],
         ['.........', 'kkk...kkk', '...kkk...', '...kk....'],
         ['.......k.', 'kk....kk.', '..kkkk...', '...kk....']]


def raven(T, P, p):
    """One raven crosses the clear sky on a slow arc and leaves at the top while nothing else in the sky moves."""
    at = P.get('raven')
    if not at:
        return
    q = (p + at['lead']) % BEATS
    x = math.floor(np.interp(q, at['pose'], at['x']) + 0.5)
    y = math.floor(np.interp(q, at['pose'], at['y']) + 0.5)
    if -5 <= x <= N - 5 and y >= 2:
        T.sprite(RAVEN[(q // 4) % 3], x, y, dict(k=('mi_ink', 2.6)))


# ---- the woods

# spruces by hand, boughs drooping on alternate sides: L lit needles, g needles, d needles in shade, t trunk
SPRUCE = {
    7: ['..L..', '..g..', '.Lgd.', '..gd.', 'Lggdd', '.Lgd.', 'Lggdd'],
    11: ['...L...', '...g...', '..Lg...', '..Lgd..', '...gdd.', '.Lggd..', 'L.Lgdd.', '..Lggdd', '.Lggdd.', 'LLggddd', '...t...'],
}


# the near spruce: how far its boughs reach to the left and the right of the stem in each row from the tip down; each bough droops over three or four rows and the two sides are out of step
NEAR_SPRUCE = [(0, 0), (0, 0), (1, 0), (1, 1), (0, 2), (2, 0), (3, 1), (1, 2), (1, 3), (3, 1), (4, 2), (1, 3), (2, 4), (4, 1), (5, 2), (2, 4), (2, 5), (5, 2), (6, 3), (2, 5), (3, 6), (6, 2), (7, 4), (3, 6), (4, 7), (7, 3), (2, 4)]


def near_spruce(T, x, foot, rows=27):
    """A tall spruce in front of the road: lit tips on the left, blue shade on the right."""
    for j in range(rows + 3):
        y = foot - rows - 2 + j
        if j >= rows:
            T.dot(x, y, 'mi_fur', 3.4)
            T.dot(x + 1, y, 'mi_fur', 1.2)
            continue
        a, c = NEAR_SPRUCE[j + 27 - rows] if rows < 27 else NEAR_SPRUCE[j]
        for i in range(-a, c + 1):
            T.dot(x + i, y, 'mi_spruce', 6.2 if i <= -a + 1 and a > 1 else 4.0 if i < 0 else 2.6 if i < c - 1 else 1.2)


def spruce(T, x, foot, size, light=0.0):
    T.sprite(SPRUCE[size], x, foot, dict(L=('mi_spruce', 6.0), g=('mi_spruce', 3.2), d=('mi_spruce', 1.4), t=('mi_fur', 1.2), T=('mi_fur', 3.4)), light=light)


def crowns(T, places, light=0.0, seed=2):
    """Broadleaf crowns, hand-placed (column, row of the middle, radius), far ones first: a dark foot, a leafy body and a ragged crown caught by the low light on its left."""
    for k, (x, y, r) in enumerate(places):
        u, v = (XX - x) / r, (YY - y) / (0.85 * r)
        d = np.hypot(u, v) + 0.36 * (vn(XX, YY, 1.6, seed + k) - 0.5)
        own = -0.75 * u - 0.75 * v + 0.6 * (vn(XX, YY, 1.9, seed + 30 + k) - 0.5)
        T.put(d < 1, 'mi_forest', whole(light + np.select([own > 0.62, own > 0.12, own > -0.4], [6.6, 4.6, 3.0], 1.8), 1))


# ---- the ridge and its road

def outline(pts):
    return np.interp(XX, [q[0] for q in pts], [q[1] for q in pts])


def outcrops(T, rocks):
    """Bare rock breaking through the heath. Each: crest and foot as (column, row) points, and hand-laid joints (column at the crest, column at the foot, step of the face to its right) that lean unlike ways. The crest carries a broken bright top,
    two rows deep where the rock lies flat toward the sun; the last row is dark."""
    for crest, foot, joints in rocks:
        a, z = np.floor(outline(crest) + 0.5), np.floor(outline(foot) + 0.5)
        on = (XX >= crest[0][0]) & (XX <= crest[-1][0]) & (YY >= a) & (YY <= z)
        v = (YY - a) / np.maximum(1, z - a)
        s = np.full((N, N), joints[0][2], float)
        for at, to, step in joints:
            edge = np.floor(at + (to - at) * v + 0.5)
            s = np.where(XX >= edge, step, s)
            s = np.where((XX == edge) & (v > 0.15) & (at > crest[0][0]), 1.6, s)
        s = np.where(YY == z, np.minimum(s, 2.0), s)
        s = np.where((YY == a) | ((YY == a + 1) & (vn(XX, 0 * XX, 3.2, int(crest[0][0])) > 0.6)), np.where(s < 3, 5.4, 7.2), s)
        T.put(on, 'mi_keweenaw_rock', whole(s, 2))


def road_at(P):
    """The road's middle line: columns, rows, widths and the run along it, in half widths, so that a bend far off is as long as one near us."""
    Q = along(P['road'], 60)
    run = np.concatenate([[0], np.cumsum(np.hypot(np.diff(Q[:, 0]), 1.6 * np.diff(Q[:, 1])) / Q[1:, 2] ** 0.75)])
    return Q, run


def road(T, P):
    """Two lanes of old asphalt, its width shrinking steadily with distance: a brush flattened to 0.5, a dark near edge, a pale far one and a broken line down the middle while it is wide enough to hold one."""
    Q, run = road_at(P)
    d, at = np.full((N, N), 99.0), np.zeros((N, N), int)
    for i in range(0, len(Q), 2):
        x, y, w = Q[i]
        e = np.hypot((XX - x) * 0.5, YY - y) / (w / 2)
        near = e < d
        d, at = np.where(near, e, d), np.where(near, i, at)
    on, wide = d < 1, Q[at, 2]
    T.put(np.roll(on, 1, 0) & ~on & (YY > 0), 'mi_keweenaw_rock', 1.2)
    T.put(on, 'mi_keweenaw_road', whole(5.6 + 0.5 * (vn(XX / 6.0, YY, 1.0, 9) > 0.6) + 0.5 * (wide < 4), 2))
    T.put(on & ~np.roll(on, 1, 0), 'mi_keweenaw_road', 7.6)
    last = -9
    for i in range(len(Q)):
        x, y, w = Q[i]
        if w > 6.3 and x < 53 and run[i] % 1.5 < 0.75:
            T.dot(math.floor(x + 0.5), math.floor(y + 0.5), 'mi_butter', 6.6)
    return on


# cyclists by hand, riding to the right, the wheels' last row last. m helmet, M its lit side, h hair, s skin, c jersey, d its shade, t shorts, k shoe, b frame, w tyre; LEG: the pedalling leg, two poses
BIKES = {
    4: [['.mm.', '.cs.', 'ccc.', 'wtw.'], ['.mm.', '.cs.', 'ccc.', 'wtw.']],
    6: [['..mM.', '..hs.', '.ccc.', '.cc.s', 'wtt.w', 'w.k.w'], ['..mM.', '..hs.', '.ccc.', '.cc.s', 'w.ttw', 'w..kw']],
    8: [['...mmM..', '...hss..', '..ccc...', '.dcccs..', '.dct..s.', '.wbtbbw.', 'w.wsbw.w', '.w.k..w.'], ['...mmM..', '...hss..', '..ccc...', '.dcccs..', '.dcttts.', '.wbbtbw.', 'w.wkbw.w', '.w....w.']],
    'turn': [['..mmM..', '..hss..', '.cccs..', 'dcccs..', 'dctt.s.', '.wtbwww', 'w.sbw.w', 'w.kww.w', '.ww..w.'], ['..mmM..', '..hss..', '.cccs..', 'dcccs..', 'dcttts.', '.wbtwww', 'w.bsw.w', 'w.wkw.w', '.ww..w.']],
    11: [['.....mmM...', '....mmmmM..', '....hsss...', '...cccs....', '..dccccs...', '..dcc..ss..', '..kttb..k..', '.wwbttbwww.', 'w..wsbw...w', 'w..wskw...w', '.ww.kk.www.'],
         ['.....mmM...', '....mmmmM..', '....hsss...', '...cccs....', '..dccccs...', '..dccttss..', '..kttttsk..', '.wwbbsbwww.', 'w..wkkw...w', 'w..w.bw...w', '.ww....www.']],
}
LOOKS = [dict(m=('mi_white', 8.0), M=('mi_white', 9.6), h=('mi_fur', 1.0), s=('mi_skin', 7.2), c=('mi_cherry', 5.6), d=('mi_cherry', 3.2), t=('mi_ink', 1.6), b=('mi_teal', 6.4)),
         dict(m=('mi_teal', 4.6), M=('mi_teal', 7.0), h=('mi_fur', 0.6), s=('mi_skin', 5.0), c=('mi_butter', 6.4), d=('mi_butter', 3.6), t=('mi_denim', 1.4), b=('mi_cherry', 5.0))]
AHEAD, TRAVEL = 16, 29                  # the second rider follows this many poses behind, half a loop, so that they pass where the two stretches of road lie well apart; poses from the crest to the trees


def rider_at(P, age):
    """Where a rider is `age` poses after the crest: (column of the middle, wheels' row, size, turned to the left)."""
    Q, run = road_at(P)
    lo, hi = np.interp(P['ends'][0], -Q[:60 * P['bend'], 0], run[:60 * P['bend']]), None
    far = np.interp(P['ends'][1], Q[60 * P['bend']:, 0], run[60 * P['bend']:])
    at = lo + (far - lo) * age / (TRAVEL - 1)
    i = int(np.searchsorted(run, at))
    i = min(i, len(Q) - 1)
    x, y, w = Q[i]
    dx = Q[min(i + 5, len(Q) - 1), 0] - Q[max(i - 5, 0), 0]
    left = i < 60 * P['bend']
    size = 4 if w < 2.5 else 6 if w < 3.6 else 8 if w < 5 and left else 'turn' if w < 6.3 else 11
    return x, y + (-0.1 if left else 0.22) * w, size, left


def riders(T, P, p, near, far):
    """Two cyclists on one road: over the crest, down round the bend and away behind the near spruce. Each is in the picture once; `near`, `far`: what stands in front of the near and the far stretch of road."""
    A = Tones()
    for k in (1, 0):
        age = (p + P['lead'] - AHEAD * k) % BEATS
        if age >= TRAVEL:
            continue
        x, y, size, left = rider_at(P, age)
        rows = BIKES[size][age % 2]
        x0, foot = math.floor(x - len(rows[0]) / 2 + 0.5), math.floor(y + 0.5)
        B = Tones()
        for i in range(1, len(rows[0]) - 1):                               # the shadow on the road, away from the sun
            B.dot(x0 + i + 1, foot + 1, 'mi_keweenaw_road', 2.6)
        B.sprite(rows, x0, foot, dict(LOOKS[k], k=('mi_ink', 0.8), w=('mi_ink', 1.4)), flip=left)
        seen = (B.step >= 0) & ~(far if left else near)
        if seen.sum() < 0.5 * sum(ch != '.' for r in rows for ch in r):
            continue
        hub = (T.name == T.index('mi_butter')) & (XX >= x0) & (XX < x0 + len(rows[0])) & (YY >= foot - 4) & (YY <= foot)
        T.put(hub, 'mi_keweenaw_road', 5.5)                                  # no yellow line inside the wheels
        over(A, B, seen)
    over(T, A)


# ---- thimbleberries

# a thimbleberry leaf, broad and five-pointed like a maple's, soft-toothed: a lit, b plain, c shaded, v pale rib, e dark edge
LEAF = ['......a......',
        '.....aab.....',
        '.a..aaabb..b.',
        '.avaaavbbbvb.',
        '..avaavbbvb..',
        'aaavaavbvbbbc',
        'aaaavavvbbbvc',
        '.vvaavvbbvvc.',
        '..aavvbvvbc..',
        '.abbavvbcccc.',
        '......e......']
SMALL_LEAF = ['....a....', '.a.aab.b.', '.avavbvb.', '..avvbb..', 'aaaavbbbc', '.avavvcc.', '..abvbc..', '.bb.v.cc.']
# a berry, a wide shallow cup of small beads under its green star: r red, R lit bead, p pale bead, D dark bead, g its sepals, G their lit middle; the beads run in slanting pairs, since a checker is a field of small plus shapes
BERRY = ['..gGg..', '.gRRrg.', 'pRrRRrD', 'RrRRrRD', '.RRrRD.']
BERRY2 = ['.gGg..', 'pRrRRD', 'RrRRrD', '.RRrD.']
# a white flower of five rounded unlike petals round a yellow heart
FLOWER = ['..WW....', '.WWWwWW.', '.wWWWWWW', 'WWWyYWWw', 'WWWYywW.', 'wWw.WWW.', '....wWw.']


def berries(T, P, p):
    """The thimbleberries near us: dark ground first, then leaves, berries and flower, each hand-placed. A breeze goes through once: every leaf lifts a row and grows a step paler as it passes."""
    for (cx, cy, rx, ry) in P['bush']:
        T.put(np.hypot((XX - cx) / rx, (YY - cy) / ry) + 0.2 * (vn(XX, YY, 2.6, 4) - 0.5) < 1, 'mi_leaf', whole(0.4 + 0.9 * (vn(XX, YY, 2.0, 8) > 0.62), 2))
    for kind, x, foot, flip, light in P['plants']:
        lay = Tones()
        u = (p - 8 - (x + 4) / 5.0) / 5.0
        up = max(0.0, 1 - u * u) if abs(u) < 1 else 0.0
        if kind in ('leaf', 'small'):
            lay.sprite(LEAF if kind == 'leaf' else SMALL_LEAF, x, foot - (up > 0.55), dict(a=('mi_leaf', 5.2), b=('mi_leaf', 4.0), c=('mi_leaf', 2.8), v=('mi_leaf', 6.2), e=('mi_leaf', 1.0)), flip=flip, light=light + whole(1.0 * up, 2))
        elif kind == 'flower':
            lay.sprite(FLOWER, x, foot - (up > 0.55), dict(W=('mi_white', 8.8), w=('mi_white', 5.6), y=('mi_butter', 5.4), Y=('mi_butter', 7.0)), flip=flip)
        else:
            lay.sprite(BERRY if kind == 'berry' else BERRY2, x, foot - (up > 0.55), dict(r=('mi_cherry', 4.4), R=('mi_cherry', 6.0), p=('mi_cherry', 8.0), D=('mi_cherry', 2.4), g=('mi_leaf', 4.4), G=('mi_leaf', 6.4)), flip=flip)
        on = lay.step >= 0                                                  # a dark gap round each, so that no two run together
        rim = np.zeros((N, N), bool)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            rim |= np.roll(np.roll(on, dx, 1), dy, 0) & (np.abs(XX - np.clip(XX, x - 2, x + 16)) < 1) & (np.abs(YY - np.clip(YY, foot - 14, foot + 1)) < 1)
        T.put(rim & ~on, 'mi_leaf', 0.6)
        over(T, lay)


# ---- the picture

PLAN = {
    True: dict(H=18, deep=14, path=13, sky=[(0, 1.0), (6, 2.0), (11, 4.0), (14, 6.0), (17, 8.5)], house=(32, 3),
               far=[(0, 31), (12, 32), (24, 31), (34, 28), (64, 27)],
               back=[(63, 29, 4.6), (58, 33, 4.2), (40, 34.5, 3.4), (47, 34, 4.2), (53, 35, 3.6), (33, 36, 3)], backs=[(58, 34, 11), (27, 37, 11), (22, 37, 7)],
               raven=dict(lead=12, pose=[0, 8, 20, 28, 31], x=[-8, 3, 15, 24, 27], y=[13, 11, 8, 1, -6]),
               low=[(3, 34, 3.6), (14, 34, 3.2), (20, 35, 3.4), (9, 35.5, 3.6)], lows=[(0, 35, 7), (6, 35, 7), (16, 36, 7)],
               ridge=[(0, 41), (8, 38), (20, 36.5), (34, 35), (48, 34), (64, 33)],
               road=[(58, 34.6, 1.5), (46, 36, 2.0), (34, 37.2, 2.6), (22, 39, 3.4), (13, 41.2, 4.4), (10.5, 44, 5.6), (17, 47, 6.8), (30, 49.4, 8.0), (46, 51.4, 9.2), (74, 54, 10.6)], bend=5, ends=(-55, 60), lead=22,
               rocks=(([(20, 43), (23, 42), (24, 40.6), (28, 40), (31, 40.6), (32, 41.8), (36, 43)], [(20, 44), (28, 45), (36, 46)], ((20, 20, 3.8), (27, 24, 2.6), (32, 29, 4.0))),
                      ([(38, 41.6), (39, 39.6), (45, 39), (46, 40.4), (51, 41), (52, 42.4), (55, 43)], [(38, 46), (55, 48)], ((38, 38, 4.0), (43, 41, 3.4), (48, 45, 2.4))),
                      ([(28, 60.6), (29, 59.4), (35, 59), (37, 60), (43, 60.2), (44, 58.8), (50, 59.4), (51, 61), (55, 62)], [(28, 64), (55, 64)], ((28, 28, 3.8), (36, 34, 2.6), (44, 41, 4.0), (51, 48, 2.8)))),
               mids=((20, 45, 7), (51, 44, 7)), near=(58, 63), edge=[(65, 44, 4), (62, 48, 4), (64, 53, 5), (65, 60, 6)],
               bush=((9, 59, 18, 8), (1, 54, 8, 9)),
               plants=(('small', -5, 53, False, -0.6), ('leaf', 13, 61, True, -0.3), ('leaf', -1, 63, False, 0.0), ('small', 20, 66, False, -0.5), ('flower', 1, 51, False, 0), ('berry', 10, 55, False, 0), ('berry2', 12, 63, True, 0), ('berry2', 24, 58, False, 0))),
}
PLAN[False] = dict(
    PLAN[True], H=28, deep=11, path=12, sky=[(0, 1.75), (8, 2.25), (15, 3.25), (21, 4.75), (24, 6.5), (26, 8.5)], house=(34, 13),
    far=[(0, 38), (12, 39), (24, 38), (36, 37), (64, 37)],
    back=[(63, 38, 4), (42, 43, 3.2), (49, 42.5, 3.8), (55, 43.5, 3.4), (35, 44, 3)], backs=[(61, 43, 11), (29, 45, 11), (24, 45, 7)],
    low=[(3, 41, 3.4), (14, 41, 3.0), (20, 42, 3.2), (9, 42.5, 3.4)], lows=[(0, 43, 7), (6, 43, 7), (17, 44, 7)], raven=None,
    ridge=[(0, 48), (8, 45.5), (20, 44), (34, 43), (48, 42), (64, 41)],
    road=[(60, 43.2, 1.5), (46, 44.4, 1.9), (34, 45.4, 2.4), (22, 46.8, 3.1), (13, 48.6, 4.0), (10.5, 50.8, 5.0), (17, 53.2, 6.2), (30, 55.2, 7.2), (46, 56.8, 8.2), (74, 59, 9.4)],
    ends=(-58, 61),
    rocks=(([(21, 49), (22, 48), (28, 47.4), (30, 49), (34, 49.6)], [(21, 50), (34, 51.4)], ((21, 21, 3.8), (28, 26, 2.6))),
           ([(38, 48.4), (39, 47), (45, 46.4), (46, 48), (52, 48.6), (53, 50)], [(38, 51.4), (53, 52.6)], ((38, 38, 4.0), (43, 41, 3.4), (48, 46, 2.4))),
           ([(26, 62.4), (27, 61.4), (34, 61), (35, 62.4), (52, 63)], [(26, 64), (52, 64)], ((26, 26, 3.8), (35, 34, 2.8)))),
    mids=((20, 52, 7), (55, 52, 7)), near=(60, 63), tall=19, edge=[(65, 56, 4), (65, 62, 5)], bush=((8, 62, 15, 6), (0, 58, 7, 7)),
    plants=(('small', -5, 60, False, -0.6), ('leaf', 7, 66, True, 0.0), ('flower', 0, 59, False, 0), ('berry', 8, 60, False, 0), ('berry2', 1, 63, False, 0), ('berry2', 19, 63, True, 0)))


def scene(art, p=0, only=None):
    P = PLAN[art]
    T = Tones()
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    s = s + 0.8 * np.exp(-((XX - P['path']) / 16.0) ** 2 - ((YY - P['H']) / 7.0) ** 2)
    T.put(YY < N, 'mi_keweenaw_sky', whole(np.clip(s, 0, 10), 4))
    superior(T, P, p)
    raven(T, P, p)
    ground = YY >= np.floor(outline(P['ridge']) + 0.5)
    T.put(YY >= np.floor(outline(P['far']) + 0.5), 'mi_forest', whole(1.4 + 1.2 * vn(XX, YY, 2.4, 3), 1))
    shaft_house(T, *P['house'])
    crowns(T, P['back'])
    for x, foot, size in P['backs']:
        spruce(T, x, foot, size)
    crowns(T, P['low'], light=-0.6, seed=12)
    for x, foot, size in P['lows']:
        spruce(T, x, foot, size, light=-0.4)
    heath = 3.4 + 2.2 * (vn(XX / 2.2, YY, 2.6, 6) - 0.5) + 0.9 * (vn(XX / 1.5, YY, 1.4, 7) > 0.68)
    T.put(ground, 'mi_forest', whole(heath, 1))
    T.put(ground & (vn(XX / 2.4, YY, 2.4, 17) > 0.60), 'mi_keweenaw_rock', whole(3.0 + 1.5 * (vn(XX / 2.0, YY, 1.5, 18) > 0.6), 1))
    outcrops(T, P['rocks'])
    road(T, P)
    F, M = Tones(), Tones()
    for x, foot, size in P['mids']:
        spruce(M, x, foot, size)
    over(T, M)
    crowns(F, P['edge'], light=-1.6, seed=40)
    near_spruce(F, *P['near'], rows=P.get('tall', 27))
    berries(F, P, p)
    uncross(T)
    over(T, F)
    riders(T, P, p, F.step >= 0, (F.step >= 0) | (M.step >= 0))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ridge')


if __name__ == '__main__':
    skies = {'late sky': [(y, pk.shade('mi_keweenaw_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
