"""Campus Quad: red-brick halls with ivy around a college lawn, a clock tower, students throwing a flying disc, leaves just turning. Back to School, 2027-09-03, the last of the series.

The picture: a college lawn of our own late in a September afternoon. Across the back stand red-brick halls of our own design,
two storeys of white-framed windows in even rows, two plain symmetrical gables, ivy climbing the brick in soft patches with its
first crimson, and one square clock tower: a pale plain dial whose two hands stand still in a V, a white lantern stage and a low
verdigris pyramid with a gold ball on top. No real university's tower, gate or seal. On the left a big tree just turning, gold in
patches, its long blue-green shade lying across the lawn; under it a student reads with a bicycle leaning on the trunk. Low gold
sun from the left. In front two students throw a flying disc across the grass: a young woman in a coral top and jeans on the left,
a young man in a cobalt shirt and grey trousers on the right, farther back.

Scale, one camera at about 2.6 m above the lawn: the thrower stands 9.7 m away (10.3 px a metre): 1.75 m is 18 px, about six
heads of 3 rows; the catcher stands 10.9 m away (9.2 px a metre): 1.85 m is 17 px, so the nearer student is drawn about 6%
larger. The reader under the tree sits about 15 m away (6.5 px a metre). The halls stand about 45 m away (2 px a metre): the
eaves 7.5 m (15 rows), the gables about 12 m, the tower 19 m to its ball (38 rows in the art). On the face the halls stand lower
and smaller (about 1.3 px a metre), the tower is drawn about 1.6 times taller in its side column so that it stands beside the
digits, and the two students keep the same drawings.

The story, one a loop: frame 0 has the disc in the air and the catcher leaping for it with his arm high, the thrower just after her
throw. He catches it, lands, winds up across his body and throws it back; it glides, slows and floats a little at the end, and its
shadow runs along the grass below it. She reaches out, catches it, winds up and throws again, so the loop ends as it began. A leaf
comes out from behind the crown and drifts down behind the thrower. The students change pose on a shared beat of three frames, she on
its first frame and he on its second; the disc moves on every frame, a pixel at a time each way, with no outline.

The face: the same quad lower down, the clock and date on open warm sky between the tree on the left and the tower on the right;
nothing changes at x 10-54 above row 28 and the disc flies below row 28.

Helpers: Tones, colours, whole, vn (from school_bus.py); halls, tower, ivy, tree, lawn; Figure (a person from tapering rods in
hand-set poses, printed on a 6x grid, with a hand-drawn head), POSES, STUDENTS; flight (the disc's path and shadow).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'campus-quad'
FRAMES, SPEED = 48, 200
META = {"title": "Campus Quad", "category": "everyday",
        "description": "Late afternoon on a college lawn: two students throw a flying disc in front of red-brick halls with ivy and a clock tower, and the big tree's leaves are just turning. "
                       "#backtoschool #college #pixelart"}
# deep navy and plum on the warm pale sky
TEXT = ('#14184A', '#560C34')

pk.register_ramps({
    # a warm pale sky: lilac high up, peach, then gold near the roofs
    'bs_quad_sky': pk.make_ramp(['#8E8CC0', '#B4A6CA', '#DCB8C0', '#F4CCAE', '#FCDDA8', '#FFEEC8']),
    'bs_quad_brick': pk.make_ramp(['#2E1024', '#58182C', '#86242E', '#B03A34', '#D8644A', '#F49A6C']),
    'bs_quad_slate': pk.make_ramp(['#1C1A34', '#2E2C4C', '#48446A', '#6C6486', '#9A8EA2', '#D2C2BE']),
    'bs_quad_stone': pk.make_ramp(['#4A3E5E', '#7A6C88', '#AE9EA8', '#D8C8BE', '#F4E6CE', '#FFF8E6']),
    'bs_quad_glass': pk.make_ramp(['#10142C', '#1C2646', '#30425E', '#527078', '#8CA49C', '#E4E0BC']),
    'bs_quad_copper': pk.make_ramp(['#10302E', '#1A4C48', '#2E6E62', '#549880', '#8EC4A0', '#D4EAC4']),
    'bs_quad_ivy': pk.make_ramp(['#0C2420', '#163E2C', '#285C34', '#467C3A', '#7AA048', '#BCC872']),
    'bs_quad_crimson': pk.make_ramp(['#360A20', '#64122E', '#962036', '#C43A3E', '#E8705A', '#FFB08A']),
    'bs_quad_lawn': pk.make_ramp(['#0A2632', '#123E44', '#1E5A50', '#3C7A4C', '#76A044', '#C2C462']),
    'bs_quad_leaf': pk.make_ramp(['#12261E', '#1E3E26', '#345C2C', '#5A7C34', '#949C40', '#D2C266']),
    'bs_quad_gold': pk.make_ramp(['#4A1A16', '#843816', '#BA641A', '#E0962A', '#F6C252', '#FFE69A']),
    'bs_quad_bark': pk.make_ramp(['#1A1222', '#30202C', '#4C3434', '#70503E', '#9C7650', '#CCA678']),
    'bs_quad_path': pk.make_ramp(['#3E3656', '#685A76', '#9A8288', '#C6A68E', '#E8C89C', '#FFEAC4']),
    'bs_quad_disc': pk.make_ramp(['#2C3466', '#4A6CA2', '#6EAECC', '#A8E2E2', '#E4FCF4', '#FFFFFF']),
    # the students: skin, hair and clothes (the series' bs_kid_ ramps, with two of our own)
    'bs_kid_skin': pk.make_ramp(['#2A1020', '#5C2E2C', '#8E4E34', '#BC7846', '#E2A678', '#FFDABA']),
    'bs_kid_hair': pk.make_ramp(['#160E26', '#2E1A30', '#5C2E30', '#A2522E', '#DC9448', '#F8DC9C']),
    'bs_kid_blue': pk.make_ramp(['#141C58', '#1C3A96', '#2462CC', '#3E92EC', '#86C2FA', '#D4EEFF']),
    'bs_kid_cream': pk.make_ramp(['#4A4474', '#78709A', '#AEA4B4', '#DCD0C8', '#F8EEDC', '#FFFEF4']),
    'bs_kid_denim': pk.make_ramp(['#161A42', '#28346A', '#3E5490', '#5C7CB4', '#8CA8D0', '#C6D6EA']),
    'bs_quad_coral': pk.make_ramp(['#4A1030', '#8C2040', '#D23C4C', '#F86C5C', '#FFA28A', '#FFD6C4']),
    'bs_quad_grey': pk.make_ramp(['#1C1C2C', '#30303E', '#4A4856', '#6C6874', '#9894A0', '#CECAD0']),
})
SKY, BRICK, SLATE, STONE, GLASS, COPPER, IVY, CRIMSON, LAWN, LEAF, GOLD, BARK, PATH, DISC, CORAL, GREY = (
    'bs_quad_' + w for w in ('sky', 'brick', 'slate', 'stone', 'glass', 'copper', 'ivy', 'crimson', 'lawn', 'leaf', 'gold',
                             'bark', 'path', 'disc', 'coral', 'grey'))
SKIN, HAIR, BLUE, CREAM, DENIM = ('bs_kid_' + w for w in ('skin', 'hair', 'blue', 'cream', 'denim'))
FINE = (SKY, LAWN)                     # laid in quarter steps; the others in half steps
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.floor(np.asarray(step) * per + 0.5) / per


def vn(x, y, scale=4.0, seed=0):
    """Smooth noise in 0..1 over arrays of places."""
    x, y = np.broadcast_arrays(np.asarray(x, float) / scale, np.asarray(y, float) / scale)
    x0, y0 = np.floor(x), np.floor(y)

    def h(a, b):
        v = np.sin(a * 127.1 + b * 311.7 + seed * 74.7) * 43758.5453
        return v - np.floor(v)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    return (h(x0, y0) * (1 - tx) + h(x0 + 1, y0) * tx) * (1 - ty) + (h(x0, y0 + 1) * (1 - tx) + h(x0 + 1, y0 + 1) * tx) * ty


class Tones:
    """A painting kept as ramp and step for each pixel, so that light and shade are laid along each material's own ramp."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def box(self, x0, y0, x1, y1, name, step):
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def dot(self, x, y, name, step):
        x, y = int(x), int(y)
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lift(self, on, by):
        on = on & (self.step >= 0)
        self.step[on] = np.clip(self.step + by, 0, 10)[on]

    def sprite(self, rows, x0, top, legend):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, top + j, *legend[ch])

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = (self.name == i) & (self.step >= 0)
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the plan of each version

PLAN = {
    True: dict(sky=[(0, 2.2), (10, 4.6), (22, 7.0), (36, 8.6)], base=38, eaves=23, storeys=((25, 28), (31, 34)), gables=((26, 7, 13), (57, 6, 15)),
               tower=(39, 46, 12), ground=38, tree=dict(trunk=((11, 48), (11, 38), (12, 26)), crown=[(-2, 6, 9), (10, -2, 9), (20, 6, 7.5), (3, 18, 9), (14, 16, 8), (22, 18, 5.5), (-4, 28, 7), (8, 27, 7), (17, 27, 5)],
               turned={1: 0.7, 2: 0.9, 4: 0.5, 5: 0.8, 7: 0.4, 8: 0.6}, gaps=((6, 11), (15, 21))),
               shade=dict(x0=2, y0=44, x1=63, y1=51), a=(19, 61), b=(47, 57), reader=(3, 47), bike=None, path=((26, 38), (28, 48), (34, 63)),
               door=(26, 33, 38), ivy=((14, 38, 10), (33, 38, 7), (49, 38, 9), (63, 38, 6)), leaf=(18, 31, 49)),
    False: dict(sky=[(0, 1.4), (14, 2.8), (26, 4.4), (40, 7.4)], base=46, eaves=36, storeys=((38, 40), (42, 44)), gables=((24, 6, 31), (40, 5, 32)),
                tower=(49, 55, 14), ground=46, tree=dict(trunk=((4, 52), (5, 40), (6, 30)), crown=[(0, 10, 6.5), (7, 13, 5.5), (-2, 22, 7), (8, 24, 6), (2, 32, 6), (11, 33, 4.5), (15, 38, 3.5)],
                turned={0: 0.6, 1: 0.9, 3: 0.7, 4: 0.5, 5: 0.5}, gaps=((4, 19),)),
                shade=dict(x0=0, y0=52, x1=63, y1=57), a=(16, 61), b=(44, 58), reader=None, bike=None, path=((24, 46), (26, 54), (31, 63)),
                door=(24, 42, 46), ivy=((17, 46, 6), (31, 46, 5), (47, 46, 7), (63, 46, 5)), leaf=(14, 36, 50)),
}


# ---- sky, halls, tower

def sky(T, P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    T.put(YY < N, SKY, whole(s, 4))


def wall(T, P, x0, x1, top):
    """A brick wall from x0 to x1, its top on row `top`, down to the base: warm in the low sun, a tone per brick in soft patches."""
    on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY < P['base'])
    tone = 5.0 + 1.0 * (vn(XX * 0.5 + (YY // 2) * 0.5, YY, 1.0, 7) - 0.5) - 0.6 * ((YY % 3) == 0)
    T.put(on, BRICK, whole(tone - 0.04 * (XX - x0) * 0, 2))


def window(T, x, y, h):
    """A white-framed sash window: the frame lit on its left and top, plain dark glass with one warm gleam, a pale sill; no bars."""
    T.box(x, y, x + 2, y + h, STONE, 8.0)
    T.box(x + 1, y + 1, x + 2, y + h - 1, GLASS, 2.6)
    T.dot(x + 1, y + 1, GLASS, 6.4)
    T.box(x + 2, y + 1, x + 2, y + h - 1, STONE, 5.6)
    T.box(x, y + h, x + 2, y + h, STONE, 9.0)


def halls(T, P, art):
    eaves = P['eaves']
    # the long roof behind, in slate, then the walls
    T.box(0, eaves - 4, 63, eaves - 1, SLATE, 3.4)
    T.box(0, eaves - 4, 63, eaves - 4, SLATE, 5.4)
    wall(T, P, 0, 63, eaves)
    T.box(0, eaves, 63, eaves, STONE, 6.6)                              # a pale cornice under the eaves
    for cx, half, peak in P['gables']:
        for y in range(peak, eaves + 1):
            w = half * (y - peak) / (eaves - peak)
            a, b = int(math.floor(cx - w + 0.5)), int(math.floor(cx + w + 0.5))
            T.box(a, y, b, y, BRICK, 5.0 - 0.6 * (y % 3 == 0))
            T.dot(a - 1, y, STONE, 8.4)                                  # white bargeboards, lit on the left
            T.dot(b + 1, y, STONE, 6.2)
        T.box(int(cx) - 1, peak - 1, int(cx) + 1, peak - 1, STONE, 7.6)
        w0 = peak + (eaves - peak) // 2
        window(T, int(cx) - 1, w0, max(2, eaves - w0 - 1))            # one window in each gable
    # windows in even rows, each storey the same columns
    tx0, tx1 = P['tower'][0], P['tower'][1]
    door = P['door']
    for (y0, y1) in P['storeys']:
        for x in range(2, 62, 5):
            if tx0 - 3 <= x <= tx1 + 1 or abs(x + 1 - door[0]) <= 3 and y0 > P['storeys'][0][0]:
                continue
            window(T, x, y0, y1 - y0)
    # a plain doorway with steps under it
    dx, dt, db = door
    T.box(dx - 2, dt - 1, dx + 2, db - 1, STONE, 8.4)
    T.box(dx - 1, dt, dx + 1, db - 1, BARK, 2.0)
    T.box(dx - 1, dt, dx - 1, db - 1, BARK, 3.0)
    T.box(dx - 3, db - 1, dx + 3, db - 1, STONE, 7.0)


def tower(T, P, art):
    """The clock tower: a square brick shaft, a stone band, a plain pale dial with two still hands in a V, a white open lantern with
    one wide dark opening, a low verdigris pyramid and a gold ball on a short stalk. Nothing on it makes a cross."""
    x0, x1, top = P['tower']
    w = x1 - x0
    on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY < P['eaves'] + 1)
    T.put(on, BRICK, whole(5.4 - 0.6 * ((YY % 3) == 0) - 1.6 * (XX >= x1 - 1), 2))
    T.put(on & (XX == x0), BRICK, 6.6)
    T.box(x0, top, x1, top, STONE, 8.4)
    T.box(x0 + 1, top + 1, x1, top + 1, STONE, 5.0)
    cx, cy = x0 + w / 2 + 0.5, top + (6 if art else 5)
    r = 2.6 if art else 2.2
    d = np.hypot(XX + 0.5 - cx, YY + 0.5 - cy)
    T.put(d <= r + 0.7, STONE, 4.4)
    T.put(d <= r, STONE, 9.0)
    ix, iy = int(cx - 0.5), int(cy - 0.5)
    T.dot(ix, iy, SLATE, 0.6)                                          # the hands, still: the long one to twelve, the short one to four
    T.dot(ix, iy - 1, SLATE, 0.6)
    if art:
        T.dot(ix, iy - 2, SLATE, 1.4)
    T.dot(ix + 1, iy + 1, SLATE, 1.6)
    # the lantern: white posts at the corners round one dark opening, on the stone band
    lt = top - 4
    T.box(x0 + 1, lt, x1 - 1, top - 1, STONE, 8.6)
    T.box(x1 - 1, lt, x1 - 1, top - 1, STONE, 6.0)
    T.box(x0 + 2, lt + 1, x1 - 2, top - 1, SLATE, 1.0)
    T.box(x0, lt - 1, x1, lt - 1, STONE, 7.8)
    # a low pyramid in verdigris, lit on the left
    pt = lt - 1 - (4 if art else 3)
    for y in range(pt, lt - 1):
        half = (y - pt + 1) * (w + 2) / 2 / (lt - 1 - pt)
        mid = x0 + w / 2
        for x in range(int(math.floor(mid - half + 0.5)), int(math.floor(mid + half + 0.5)) + 1):
            T.dot(x, y, COPPER, 6.4 if x <= mid else 3.6)
    T.dot(int(x0 + w / 2), pt - 1, GOLD, 4.0)
    T.dot(int(x0 + w / 2) + 1, pt - 1, GOLD, 4.0) if w % 2 else None
    T.box(int(x0 + w / 2), pt - 3, int(x0 + w / 2) + (w % 2), pt - 2, GOLD, 7.4)


def ivy(T, P):
    """Ivy in soft patches climbing the brick from the ground, its first leaves crimson."""
    U = (T.name == T.index(BRICK)) & (T.step >= 0)
    for i, (x, foot, h) in enumerate(P['ivy']):
        d = np.hypot((XX - x) / (0.55 * h + 1.5), (YY - foot) / h)
        edge = 1.0 + 0.45 * (vn(XX, YY, 1.6, 30 + i) - 0.5)
        on = U & (d <= edge) & (YY < P['base'])
        tone = 5.0 + 2.4 * (vn(XX, YY, 1.3, 50 + i) - 0.5) - 0.06 * (XX - x)
        T.put(on, IVY, whole(tone, 2))
        red = on & (vn(XX, YY, 2.4, 70 + i) > 0.62) & (d > 0.35)
        T.put(red, CRIMSON, whole(tone + 0.6, 2))


# ---- the lawn, the path, the tree

def lawn(T, P, art):
    g = P['ground']
    near = (YY - g) / (N - g)
    tone = (6.0 if art else 4.9) + 0.6 * near + 0.5 * (np.floor((XX + 0.6 * YY) / 9) % 2)       # mown bands, slanting
    T.put(YY >= g, LAWN, whole(tone, 4))
    T.box(0, g, 63, g, LAWN, 4.2)                                          # the hall's foot in its own shade
    # the tree's long shade across the lawn, blue-green, its edge soft and ragged
    S = P['shade']
    edge = S['y0'] + 1.6 * (vn(XX, 0, 3.0, 9) - 0.5) + (XX - S['x0']) * 0.04
    foot = S['y1'] + 2.0 * (vn(XX, 1, 4.0, 11) - 0.5) - (XX - S['x0']) * 0.06
    sh = (YY >= edge) & (YY <= foot) & (XX >= S['x0']) & (XX <= S['x1'] - 8 * vn(YY, 0, 3, 4))
    T.put(sh, LAWN, whole(2.6 + 0.4 * near, 4))


def path(T, P):
    """A gravel path from the door down to the near edge, widening toward us."""
    pts = P['path']
    ys = np.arange(pts[0][1], N)
    cx = np.interp(ys, [p[1] for p in pts], [p[0] for p in pts])
    for y, c in zip(ys, cx):
        half = 1.0 + 3.2 * (y - pts[0][1]) / (N - pts[0][1])
        for x in range(int(round(c - half)), int(round(c + half)) + 1):
            lit = T.step[y, x] >= 0 and T.names[T.name[y, x]] == LAWN and T.step[y, x] < 4
            T.dot(x, y, PATH, (4.4 if lit else 7.0) + (0.8 if x == int(round(c - half)) else 0))


def crown(T, blobs, seed, turned):
    """The tree's crown: overlapping clumps shaded as balls lit from the left, ragged at the edge, some going gold in patches."""
    for i, (cx, cy, r) in enumerate(blobs):
        dx, dy = XX - cx, YY - cy
        ang = np.arctan2(dy, dx)
        edge = r * (0.86 + 0.3 * vn(ang * 3.2 + 9, r, 1.0, seed + i)) + 1.8 * (vn(XX, YY, 1.7, seed + 40 + i) - 0.5)
        d = np.hypot(dx, dy * 1.1)
        on = d <= edge
        ball = 4.8 - 2.2 * dx / r - 1.6 * dy / r + 2.4 * (vn(XX, YY, 2.2, seed + 80) - 0.5)
        T.put(on, LEAF, whole(np.clip(ball, 1.0, 8.0)))
        a = turned.get(i, 0.0)
        if a:
            out = 0.5 * d / edge - 0.2 * (0.5 * dx + dy) / r + 0.95 * vn(XX, YY, 3.0, seed + 120)
            T.put(on & (out > 1.42 - 0.7 * a), GOLD, whole(np.clip(ball, 3.4, 7.6)))


def trunk(T, pts, w0, w1):
    """A trunk through hand-set points, lit on the left."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2 + 1)
        for j in range(n + 1):
            t = j / n
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            w = w0 + (w1 - w0) * (y - pts[0][1]) / (pts[-1][1] - pts[0][1] + 1e-6)
            for i in range(int(round(w))):
                T.dot(round(x - w / 2 + i), round(y), BARK, 6.0 if i == 0 else 3.4 if i < w - 1 else 2.0)


GAP = ['.gG.', 'gGGg', '.Gg.'], ['gG.', '.Gg']                            # low sun through the leaves


def tree(T, P):
    Q = P['tree']
    trunk(T, Q['trunk'], 4, 3)
    crown(T, Q['crown'], 211, Q['turned'])
    for i, (x, y) in enumerate(Q['gaps']):
        T.sprite(GAP[i % 2], x, y, dict(g=(LEAF, 6.6), G=(GOLD, 7.4)))


READER = ['..hhh...', '..hSs...', '.KkSs...', 'KkkcCww.', '.cCCcww.', 'jjjjjjo.', 'jj...oo.']
BIKE = ['.....kk..', '..kbbbbk.', '.bb...bb.', 'b.k.k.b.b', 'b..bk..b.', '.bb...bb.']


def reader(T, P):
    if not P['reader']:
        return
    x, y = P['reader']
    T.sprite([r[::-1] for r in READER], x, y - len(READER) + 1, dict(h=(HAIR, 3.2), S=(SKIN, 6.0), s=(SKIN, 4.8), K=(CREAM, 6.0), k=(CREAM, 4.4),
                                                  c=(BLUE, 2.4), C=(BLUE, 4.2), w=(CREAM, 9.0), j=(DENIM, 2.4), o=(GREY, 1.4)))
    if not P['bike']:
        return
    bx, by = P['bike']
    T.sprite(BIKE, bx, by - len(BIKE) + 1, dict(b=(GREY, 1.6), k=(CORAL, 3.4)))


# ---- people. A pose is joints in pixels for a person 18 px tall facing right, the sole at y 0, y upward.
# Each limb is a tapering rod; the near arm and leg go in front of the body, the far ones behind.

POSES = {
    'a': dict(hip=(0, 8.4), sh=(0.2, 13.0), nk=((0.5, 4.4), (0.7, 0.5)), fk=((-0.4, 4.4), (-0.7, 0.5)),
              ne=((0.7, 13.0), (1.1, 9.9), (1.3, 6.9)), fe=((-0.3, 13.0), (-0.9, 9.9), (-0.9, 6.9))),
    'b': dict(hip=(-0.3, 7.9), sh=(-0.5, 12.6), nk=((1.4, 4.2), (2.4, 0.5)), fk=((-1.3, 4.0), (-2.0, 0.5)),       # wind-up across the body
              ne=((0.1, 12.6), (-1.6, 10.6), (-4.4, 10.2)), fe=((-1.0, 12.6), (1.0, 11.8), (3.4, 12.2))),
    'c': dict(hip=(0.4, 8.0), sh=(0.9, 12.8), nk=((1.8, 4.2), (2.9, 0.5)), fk=((-0.8, 4.2), (-2.0, 0.5)),         # the throw
              ne=((1.3, 12.8), (3.6, 12.6), (6.4, 12.8)), fe=((0.2, 12.8), (-1.8, 11.2), (-4.0, 10.4))),
    'd': dict(hip=(0.8, 8.1), sh=(1.4, 12.8), nk=((1.9, 4.4), (2.4, 0.5)), fk=((-0.1, 3.8), (-1.6, 1.1)),         # following through
              ne=((1.8, 12.8), (3.6, 14.6), (5.0, 17.0)), fe=((0.6, 12.8), (-1.0, 10.2), (-2.6, 8.4))),
    'e': dict(hip=(0.2, 8.2), sh=(0.5, 12.9), nk=((1.1, 4.3), (1.7, 0.5)), fk=((-0.6, 4.3), (-1.3, 0.5)),         # reaching to catch
              ne=((0.9, 12.9), (2.8, 14.2), (4.6, 15.8)), fe=((-0.1, 12.9), (1.6, 12.0), (3.8, 12.6))),
    'f': dict(hip=(0, 8.3), sh=(0.3, 12.9), nk=((0.8, 4.4), (1.2, 0.5)), fk=((-0.5, 4.4), (-0.9, 0.5)),           # caught, at the chest
              ne=((0.7, 12.9), (1.7, 10.2), (3.4, 11.0)), fe=((-0.2, 12.9), (0.9, 10.0), (2.8, 10.4))),
    'g': dict(hip=(0.1, 11.2), sh=(0.5, 15.8), nk=((1.8, 8.4), (1.0, 4.8)), fk=((-0.6, 7.0), (-1.4, 3.0)),        # leaping, arm high
              ne=((0.9, 15.8), (3.4, 17.4), (4.8, 20.8)), fe=((-0.1, 15.8), (-2.2, 14.8), (-4.0, 16.0))),
}
HEADS = {                              # 4 x 3 facing right, then a neck pixel; t: a ponytail behind
    'woman': ['.hhH.', 'thSeS', '..SSs'],
    'man': ['.hhh.', '.hSeS', '..SSs'],
}
STUDENTS = {
    'a': dict(h=18, head='woman', face=1, skin=(SKIN, 2.8, 4.2), hair=(HAIR, 0.6, 3.0), shirt=(CORAL, 4.6, 6.4), legs=(DENIM, 2.6, 4.0), shoe=(CREAM, 7.6), cuff=0.75),
    'b': dict(h=17, head='man', face=-1, skin=(SKIN, 7.0, 8.4), hair=(HAIR, 1.2, 3.2), shirt=(BLUE, 3.6, 5.4), legs=(GREY, 2.6, 3.8), shoe=(GREY, 1.0)),
}


def seg(px, py, a, b, r0, r1):
    """Distance test for a tapering rod from a to b: True where (px, py) lies inside."""
    ax, ay = a
    bx, by = b
    vx, vy = bx - ax, by - ay
    t = np.clip(((px - ax) * vx + (py - ay) * vy) / (vx * vx + vy * vy + 1e-9), 0, 1)
    d = np.hypot(px - ax - t * vx, py - ay - t * vy)
    return d <= r0 + (r1 - r0) * t


def figure(T, who, pose, x0, foot, lift=0):
    """Print a student in a pose with the sole on row `foot`, the body's middle on column x0. Returns the near hand's pixel."""
    S = STUDENTS[who]
    p = POSES[pose]
    k = S['h'] / 18.0
    f = S['face']

    def P(q):
        return (f * q[0] * k, q[1] * k + lift)
    hip, sh = P(p['hip']), P(p['sh'])
    parts = []                                                             # (name, test) back to front
    fe = [P(q) for q in p['fe']]
    cuff = S.get('cuff', 0.0)

    def arm(e, sl, sk):
        c = (e[1][0] + (e[2][0] - e[1][0]) * cuff, e[1][1] + (e[2][1] - e[1][1]) * cuff)
        return [(sl, (e[0], e[1], 0.68, 0.62)), (sl, (e[1], c, 0.62, 0.6)), (sk, (c, e[2], 0.58, 0.55))]
    parts += arm(fe, 'fsleeve', 'farm')
    fk = [P(q) for q in p['fk']]
    parts += [('fleg', (hip, fk[0], 0.75, 0.62)), ('fleg', (fk[0], fk[1], 0.62, 0.55)), ('fshoe', (fk[1], (fk[1][0] + f * 1.3, fk[1][1] - 0.1), 0.5, 0.5))]
    parts += [('torso', ((hip[0], hip[1] + 1.2), sh, 1.45, 1.55)), ('pelvis', (hip, (hip[0], hip[1] + 1.0), 1.3, 1.3))]
    nk = [P(q) for q in p['nk']]
    parts += [('leg', (hip, nk[0], 0.75, 0.62)), ('leg', (nk[0], nk[1], 0.62, 0.55)), ('shoe', (nk[1], (nk[1][0] + f * 1.4, nk[1][1] - 0.1), 0.5, 0.5))]
    ne = [P(q) for q in p['ne']]
    parts += arm(ne, 'sleeve', 'arm')
    # sample each pixel on a 6x6 grid; each takes the front part covering most of it
    sub = (np.arange(6) + 0.5) / 6
    ys0, ys1 = int(foot - 25 * k - lift) - 1, int(foot) + 1
    xs0, xs1 = int(x0 - 7), int(x0 + 8)
    grid = {}
    for y in range(max(0, ys0), min(N, ys1 + 1)):
        for x in range(max(0, xs0), min(N, xs1 + 1)):
            gx = (x + sub[None, :] - x0 - 0.5) + 0 * sub[:, None]
            gy = (foot + 1 - (y + sub[:, None])) + 0 * sub[None, :]
            top = np.full((6, 6), -1)
            for i, (name, (a, b, r0, r1)) in enumerate(parts):
                top[seg(gx, gy, a, b, r0, r1)] = i
            cov = top >= 0
            if cov.mean() < 0.42:
                continue
            vals, cnt = np.unique(top[cov], return_counts=True)
            grid[(x, y)] = parts[vals[np.argmax(cnt)]][0]
    ink = dict(torso=S['shirt'], sleeve=S['shirt'], fsleeve=S['shirt'], pelvis=S['legs'], leg=S['legs'], fleg=S['legs'],
               arm=S['skin'], farm=S['skin'])
    for (x, y), name in grid.items():
        if name in ('shoe', 'fshoe'):
            T.dot(x, y, S['shoe'][0], S['shoe'][1] - (1.2 if name == 'fshoe' else 0))
            continue
        ramp, dark, lit = ink[name]
        left = grid.get((x - 1, y))
        edge = left is None or (left != name and not (name in ('torso', 'sleeve') and left in ('torso', 'sleeve')))
        step = lit if edge else dark
        if name in ('fsleeve', 'farm', 'fleg'):
            step = dark - 0.8
        elif name == 'sleeve' and not edge:
            step = dark - 0.6
        T.dot(x, y, ramp, step)
    # the head, by hand, over the neck
    rows = HEADS[S['head']] if f > 0 else [r[::-1] for r in HEADS[S['head']]]
    hx = int(math.floor(x0 + sh[0] + 0.5)) - (2 if f > 0 else 2)
    hy = int(round(foot - sh[1])) - 4
    legend = dict(h=(S['hair'][0], S['hair'][1]), H=(S['hair'][0], S['hair'][2]), t=(S['hair'][0], S['hair'][1]),
                  S=(S['skin'][0], S['skin'][2]), s=(S['skin'][0], S['skin'][1]), e=(HAIR, 0.0))
    if f < 0:                                                              # facing the light: the face is the lit side
        legend['s'] = (S['skin'][0], S['skin'][1] + 0.4)
    T.sprite(rows, hx, hy, legend)
    nxp = int(math.floor(x0 + sh[0] + 0.5))
    T.dot(nxp if f > 0 else nxp - 1, hy + 3, S['skin'][0], S['skin'][1] - 0.6)
    T.dot(nxp - 1 if f > 0 else nxp, hy + 3, S['skin'][0], S['skin'][1] - 0.6)
    return (x0 + ne[2][0] + 0.5, foot + 1 - ne[2][1])


def shadow(T, P, who, pose, x0, foot, lift=0):
    """A student's long shadow on the grass, away from the low sun to the right."""
    S = STUDENTS[who]
    h = S['h'] * 0.95
    for j in range(int(2 * h)):
        x = x0 + 0.5 + j * 0.7 + (0.9 if pose in 'bcd' and j < 16 else 0)
        y = foot - j * 0.06
        w = 2 if j < 2 * h - 8 else 1
        for i in range(w):
            q = (int(x) + i, int(math.floor(y + 0.5)))
            if 0 <= q[0] < N and q[1] < N and T.names[T.name[q[1], q[0]]] in (LAWN, PATH):
                T.dot(q[0], q[1], T.names[T.name[q[1], q[0]]], T.step[q[1], q[0]] - 1.6)


# ---- the story: one letter a beat of three frames, sixteen beats a loop

CAST = dict(a='daaaaaaaaeffbbcd', b='gffbbcdaaaaaaaeg')
LATE = dict(a=0, b=1)


def beat(k, late=0):
    return ((k - late) % FRAMES) // 3


def pose_at(who, k):
    return CAST[who][beat(k, LATE[who])]


# the disc's flights: (first frame in the air, frames in the air, from whom, to whom, arc height)
FLIGHTS = ((42, 10, 'a', 'b', 5.0), (16, 14, 'b', 'a', 4.0))


def hand(P, who, pose):
    """Where a student's near hand is in a pose, measured on a scratch canvas."""
    x, foot = P[who]
    return figure(Tones(), who, pose, x, foot, lift=0)


def flight(P, k):
    """The disc at frame k: ('air', x, y, shadow x, shadow y) or ('held', who) ."""
    for start, n, src, dst, arc in FLIGHTS:
        i = (k - start) % FRAMES
        if i < n:
            t = i / n
            s = 1 - (1 - t) ** 1.3                                       # quick off the hand, slowing as it floats in
            ax, ay = hand(P, src, 'c')
            bx, by = hand(P, dst, 'g' if dst == 'b' else 'e')
            x = ax + (bx - ax) * s
            y = ay + (by - ay) * s - arc * math.sin(math.pi * s) - 1.2 * math.sin(math.pi * min(1.0, max(0.0, (s - 0.55) / 0.45)))
            ga, gb = P[src][1], P[dst][1]
            g = ga + (gb - ga) * s + 1
            return ('air', x, y, x + 0.45 * (g - y), g)
    return None


def disc(T, x, y):
    """The flying disc: a thin bright ellipse, its lit top over a teal underside, no outline."""
    x, y = int(math.floor(x - 1.5)), int(math.floor(y))
    for i in range(4):
        T.dot(x + i, y, DISC, 9.4 if 0 < i < 3 else 8.0)
    T.dot(x + 1, y + 1, DISC, 5.6)
    T.dot(x + 2, y + 1, DISC, 5.0)


def disc_shadow(T, x, y):
    x, y = int(math.floor(x - 1)), int(round(y))
    for i in range(3):
        q = (x + i, y)
        if 0 <= q[0] < N and 0 <= q[1] < N and T.names[T.name[q[1], q[0]]] in (LAWN, PATH):
            T.lift((XX == q[0]) & (YY == q[1]), -2.0)


LEAF_ROWS = ['GG.', '.Gg'], ['.G', 'Gg'], ['.gG', 'GG.'], ['G.', 'gG']


def falling(T, P, k):
    """One leaf: out from behind the crown, down through the air, and out of sight behind the thrower; a row a beat on the beat's
    third frame."""
    x0, y0, y1 = P['leaf']
    b = ((k - 2) % FRAMES) // 3
    if 1 <= b <= 8:
        y = y0 + (y1 - y0) * (b - 1) / 7
        sway = (0, 0, 1, 2, 2, 1, 0, 0, 1)[b]
        T.sprite(LEAF_ROWS[b % 4], x0 + sway, int(round(y)), dict(G=(GOLD, 5.6), g=(GOLD, 3.6)))


def picture(art, k=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P)
    halls(T, P, art)
    tower(T, P, art)
    ivy(T, P)
    lawn(T, P, art)
    path(T, P)
    falling(T, P, k)
    tree(T, P)
    reader(T, P)
    fl = flight(P, k)
    pa, pb = pose_at('a', k), pose_at('b', k)
    shadow(T, P, 'a', pa, *P['a'])
    shadow(T, P, 'b', pb, *P['b'])
    if fl:
        disc_shadow(T, fl[3], fl[4])
    lift_b = 3 if pb == 'g' else 0
    hb = figure(T, 'b', pb, P['b'][0], P['b'][1], lift_b)
    ha = figure(T, 'a', pa, *P['a'])
    if fl:
        disc(T, fl[1], fl[2])
    elif pb in 'fb':
        disc(T, *hb)
    else:
        disc(T, *ha)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def paint_version(v):
    frames = []
    for k in range(FRAMES):
        im = picture(v.art, k)
        frames.append({(x, y): hexc(tuple(int(c + 0.5) for c in im[y, x])) for y in range(N) for x in range(N)})
    pk.press(v, frames, 'quad')


def ground():
    """The face's sky as stops of (row, colour), for the check of the text."""
    im = picture(False)
    return [(y, hexc(tuple(int(c + 0.5) for c in im[y, 31]))) for y in range(26)]


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, FRAMES, SPEED, text=TEXT, skies={'afternoon': ground()})
    pk.finish(problems, code)
