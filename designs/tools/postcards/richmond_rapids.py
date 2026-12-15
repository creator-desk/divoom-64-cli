"""richmond-rapids: Richmond on the James, in the Virginia series.

The picture. Dusk over the James River at Richmond. The river is wide and shallow here: it comes toward us in flat, low
steps between smooth pale boulders and carries the evening sky between them, gold far off and violet near us. A long
plain footbridge on slim piers crosses it in front of a wooded island, two people walking on it, and behind the trees
stand a few hazy towers with the first lit windows. At the right a bare dead tree grows out of the near rocks and holds
a wide nest of sticks with a pair of ospreys.

The story, once a loop (48 frames at 200 ms), on the series' three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: both ospreys at the nest. One opens its wings, drops away
over the river and out on the left; while it is gone more windows come on in the towers and the near water brightens and
settles; the bird comes back over the stones, lands beside its mate and turns round, and the late windows dim.

How it is drawn. The towers are our own plain blocks, none a real building. `pools` colours the river: every flat reach
is dark below the step above it and bright at its own lip. `ledge` spills over a ragged lip placed by hand; `boulder` is
a rounded, flat-topped stone lit from the left, where the sun went down. The birds are drawn by hand (`BIRDS`).

The face. The same river lower down: the rows are drawn together (`row`), the towers stay under the date or in the left
column, and nothing at x 10-54 above row 28 changes.

The va_* ramps, the text pair and the small helpers are the series' own, from Bluebells by the River; the evening sky
(`va_tangier_sky`) is from Tangier Island.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'richmond-rapids'
FRAMES, SPEED = 48, 200
META = {"title": "Richmond on the James", "category": "nature",
        "description": "The James River runs over its rocks through Richmond at dusk, a footbridge across it and the city's "
                       "windows lit behind, while an osprey flies home to its nest. #virginia #richmond #pixelart"}
# the series' pair: a deep leaf-green clock and a dark redbud date, dark on the pale evening sky
TEXT = ('#083624', '#600840')

# The series' ramps: shadow .. full light, 11 steps (0-10). "Safe": the lowest step allowed behind the text.
pk.register_ramps({
    # sky (safe from 2.4): dusk and dawn blue (0-1), morning blue (2-4), lilac mist (5-6), rose (7), peach evening (8-10)
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    # mist and water (safe from 4.0): deep channel (0-2), river blue (3-5), silver (6-8), mist and foam (9-10)
    'va_mist': pk.make_ramp(['#1C3A66', '#386A98', '#6A9EC4', '#A2C8DE', '#D0E4EC', '#F8F7EE']),
    # ridge haze (safe from 4.3): near ridge (0-2), middle ridges (3-5), far lilac ones (6-8), sunrise on haze (9-10)
    'va_ridge': pk.make_ramp(['#22306E', '#3C5298', '#6480BE', '#94ACDA', '#C2CCEA', '#EADCE8', '#FFE6D2']),
    # bluebells, wisteria, blue paint (safe from 6.0): violet shade (0-3), violet-blue (4-5), sky blue (6-8), lip (9-10)
    'va_bluebell': pk.make_ramp(['#262066', '#4540A8', '#5A68DC', '#6E96F2', '#98C0FC', '#D8EAFF']),
    # redbud, rhododendron buds, dawn on water (safe from 5.6): plum shade (0-2), magenta (3-5), clear pink (6-8)
    'va_redbud': pk.make_ramp(['#4E1650', '#8C2A78', '#C84A9C', '#EC7CB8', '#FAB2D2', '#FFE2EC']),
    # new green: grass, first leaves, vines in bud (safe from 5.1): blue-green shade (0-2), grass (3-5), sunlit leaf (6-8)
    'va_green': pk.make_ramp(['#0E3A3C', '#1E6044', '#46903F', '#86BE48', '#C0E066', '#F0F8B0']),
    # deep woodland: pines, cypress, swamp shade (safe from 8.4, so keep it off the text): blue-black to grey-green
    'va_wood': pk.make_ramp(['#0A1C30', '#12343E', '#1E4E4A', '#3A6E54', '#6E9866', '#B6C890']),
    # bark and stone (safe from 5.1): plum-black rock (0-1), brown bark (2-4), lichen grey-green (5-6), cream (8-10)
    'va_bark': pk.make_ramp(['#30243A', '#5E4848', '#8A7E5C', '#A9B08A', '#DCDABE', '#FCF7E4']),
    # brick, tin roofs, red hulls and coats (safe from 6.9): plum dusk (0-2), brick (3-5), lit brick (6-8), glow (9-10)
    'va_brick': pk.make_ramp(['#34163A', '#6A2840', '#A2443E', '#CE6A4A', '#EE9C6C', '#FFD4A4']),
    # marsh grass, sand, dunes, dry timber (safe from 4.8): mud (0-2), olive-gold grass (3-5), sand (6-8), sun (9-10)
    'va_marsh': pk.make_ramp(['#2E3450', '#5C5A4E', '#968650', '#CDB468', '#EED69C', '#FFF2D2']),
    # white paint and feathers (safe from 2.6): blue-violet shade (0-3), pale lilac (4-6), cream sun (8-10)
    'va_white': pk.make_ramp(['#4C5284', '#7E88B8', '#B0BADC', '#DCE0EE', '#F8F0E6', '#FFFCF2']),
    # lamplight, lit windows, embers (safe from 4.6): plum and rust (0-3), orange (4-5), amber (6-7), cream bulb (9-10)
    'va_lamp': pk.make_ramp(['#46204E', '#96384A', '#DE6C34', '#FCA63E', '#FFD67C', '#FFF6D4']),
    # The evening sky, from Tangier Island (safe behind the text from 2.0): violet-blue (0-2), lilac (3-5), rose (6-7),
    # peach to pale gold (8-10)
    'va_tangier_sky': pk.make_ramp(['#6C7CC4', '#8C98D4', '#A8A8DC', '#C4B0DC', '#E0B4CC', '#F6BCB4', '#FFCC9C', '#FFE4AC']),
    # this design's own. The river at dusk: deep blue (0-1), violet (2-4), rose (5-6), peach to pale gold (7-10)
    'va_richmond_water': pk.make_ramp(['#2B3A80', '#4A5AAA', '#7A78C2', '#B489C4', '#EC9FB0', '#FFC49C', '#FFEABC']),
    # white water at dusk: blue-violet shade (0-3), lilac (4-6), cream (8-10)
    'va_richmond_foam': pk.make_ramp(['#4456A2', '#7484C8', '#A8AEE0', '#D8CCE8', '#F8E4E4', '#FFF6E6']),
    # smooth granite: plum shade (0-3), brown-mauve (4-5), tan (6-7), peach to cream on top (8-10)
    'va_richmond_rock': pk.make_ramp(['#2E2550', '#554468', '#8A7078', '#BC9E8E', '#E6CAA8', '#FFF0D2']),
    # towers in the haze: violet-blue shade (0-3), lilac (4-6), the afterglow on a wall (8-10)
    'va_richmond_tower': pk.make_ramp(['#3C4490', '#5A5EA8', '#7C78BA', '#A890C4', '#DCA8BC', '#FFCBB0']),
    # brick towers: plum, then rose where the afterglow lies
    'va_richmond_brick': pk.make_ramp(['#4A3A78', '#6E4C84', '#9A6288', '#C88490', '#F0B09C', '#FFD2B4']),
    # a window: the wall's violet, dusky rose, amber, pale gold
    'va_richmond_window': pk.make_ramp(['#6A68B0', '#9C6A9C', '#DC7C74', '#FFB04C', '#FFD66E', '#FFF0B0']),
    # trees at dusk: blue-green shade, then spring leaf with a little evening light on it
    'va_richmond_tree': pk.make_ramp(['#173052', '#20485A', '#33685C', '#5C8A60', '#A0AC6C', '#E6CC90']),
    # the dead tree, the nest and the birds' backs: plum-brown to bleached wood
    'va_richmond_stick': pk.make_ramp(['#24183A', '#432C48', '#6C4A56', '#9C7468', '#CFA888', '#FBDDB4']),
})


def ramp(name, step):
    return pk.shade(name, step)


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a breath of air, a lamp, a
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

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 2))[on]


# ---- the layout: rows are the art version's; the face draws the same river lower and flatter

PLAN = {
    True: dict(
        sky=[(0, 0.4), (8, 1.4), (16, 3.2), (23, 5.8), (29, 8.2)], sun=(4, 27, 26), river=29, k=1.0, size=1.0,
        clouds=[[(44, 7, 15, 2.6), (54, 10, 11, 1.8)], [(1, 4, 9, 1.0)]],
        # towers, far to near: left, right, top row, tone, roof box (left, right, rows) or None
        towers=[(8, 13, 15, 5.2, None, 0), (19, 24, 16, 5.4, None, 0), (36, 41, 15, 5.2, None, 1),
                (-1, 4, 11, 4.4, (0, 2, 1), 1), (11, 18, 7, 3.0, (13, 16, 2), 0), (25, 29, 10, 4.0, None, 0),
                (31, 36, 13, 4.2, (32, 34, 1), 1), (4, 10, 18, 2.6, None, 0), (21, 27, 19, 2.6, None, 0), (39, 45, 20, 3.0, None, 0)],
        windows=[(1, 14, 0, 1), (3, 16, 0, 1), (1, 20, 4, 1), (13, 10, 0, 1), (15, 13, 0, 2), (13, 16, 1, 1), (16, 18, 3, 1),
                 (13, 20, 0, 2), (17, 22, 5, 1), (27, 13, 0, 1), (28, 16, 2, 1), (33, 16, 0, 2), (34, 19, 3, 1), (32, 22, 0, 1),
                 (6, 21, 0, 2), (8, 23, 6, 1), (23, 21, 7, 2), (25, 24, 0, 1), (41, 22, 0, 2), (43, 24, 2, 1), (12, 24, 0, 1), (37, 20, 0, 1), (28, 20, 0, 1),
                 (0, 24, 0, 1)],
        trees=24, bridge=(31, 27), nest=(45, 27), foot=59),
    False: dict(
        sky=[(0, 2.0), (9, 2.2), (18, 2.9), (26, 4.4), (33, 6.6), (39, 8.4)], sun=(3, 37, 26), river=39, k=24 / 34, size=0.86,
        clouds=[],
        towers=[(9, 13, 29, 5.2, None, 0), (20, 24, 30, 5.4, None, 0), (37, 41, 29, 5.2, None, 1),
                (-1, 2, 21, 4.6, None, 1), (2, 7, 13, 3.0, (3, 5, 2), 0), (14, 19, 27, 3.2, None, 0), (26, 30, 28, 4.6, None, 1),
                (33, 37, 31, 3.0, None, 0), (8, 13, 33, 2.6, None, 1), (22, 27, 33, 2.6, None, 0), (40, 45, 33, 3.0, None, 0)],
        windows=[(4, 16, 0, 1), (6, 19, 1, 1), (4, 22, 0, 2), (6, 26, 0, 1), (4, 30, 5, 1), (0, 24, 0, 1), (1, 29, 3, 1),
                 (16, 30, 0, 1), (17, 33, 4, 1), (28, 31, 2, 1), (35, 33, 0, 1), (28, 34, 0, 1), (24, 35, 0, 2), (42, 35, 0, 2),
                 (10, 35, 6, 2), (4, 34, 0, 2), (22, 31, 0, 1), (39, 32, 0, 1)],
        trees=35, bridge=(41, 38), nest=(45, 39), foot=61),
}

# The low steps, far to near: corners (x, row) along each lip, and its drop in rows
LEDGES = [([(-1, 37), (13, 37), (14, 36), (30, 36), (31, 37), (64, 37)], 1.0),
          ([(-1, 43), (7, 43), (8, 44), (22, 44), (23, 43), (36, 43), (37, 44), (64, 44)], 2.0),
          ([(-1, 53), (12, 53), (13, 52), (26, 52), (27, 53), (64, 53)], 3.6)]

# Boulders, far to near: middle, the row of their waterline, half width, height, seed
BOULDERS = [(9, 34, 2.4, 1.4, 1), (34, 34, 3.0, 1.6, 4),
            (4, 38, 4.0, 2.6, 5), (21, 38, 3.2, 2.0, 6), (38, 39, 4.6, 3.2, 7),
            (-1, 46, 4.6, 4.0, 11), (14, 47, 5.2, 4.2, 10), (31, 46, 3.6, 3.0, 12), (46, 47, 4.6, 4.2, 13),
            (6, 57, 8.0, 6.2, 14), (33, 57, 6.0, 4.8, 16), (20, 60, 3.6, 2.2, 17)]


def row(P, y):
    """A row of the art version's river in this version."""
    return P['river'] + (np.asarray(y, float) - 29) * P['k']


def steps(name, s):
    return colours(name, np.zeros((N, N)) + s)


def box(x, y, w, h):
    return (XX >= x) & (XX < x + w) & (YY >= y) & (YY < y + h)


# ---- sky, towers, trees

def sky(P):
    """The evening sky: violet-blue, lilac, rose, then peach where the sun has gone down behind the city."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, r = P['sun']
    s = s + 1.4 * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.34 * r)) ** 2)
    im = colours('va_tangier_sky', whole(s, 3))
    for pts in P['clouds']:
        for x, y, half, deep in pts:
            u = (XX - x) / half
            top = np.round(y - deep * np.clip(1 - u * u, 0, 1) * (0.6 + 0.7 * vn(XX, 0 * XX, 6.0, int(y))))
            on = (np.abs(u) < 1) & (YY >= top) & (YY <= y)
            im[on] = steps('va_tangier_sky', 4.8)[on]
            low = on & (YY >= y) & (np.abs(u) < 0.84)
            im[low] = steps('va_tangier_sky', 7.4)[low]
    return im


def towers(im, P):
    """Plain flat-roofed blocks of unlike height and width, paler the farther, their left edge in the afterglow, all
    melting into haze toward the trees."""
    base = P['trees'] + 4
    for x0, x1, top, tone, hat, brick in P['towers']:
        name = 'va_richmond_brick' if brick else 'va_richmond_tower'
        haze = np.clip((YY - (base - 9)) / 9.0, 0, 1) * 1.6
        if hat:
            on = (XX >= hat[0]) & (XX <= hat[1]) & (YY >= top - hat[2]) & (YY < top)
            im[on] = steps(name, tone + 0.6)[on]
        on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY < base)
        s = tone + haze + np.where(XX == x0, 2.6, 0) - np.where(XX >= x1 - (x1 - x0) // 4, 0.7, 0)
        im[on] = colours(name, whole(s, 2))[on]


def glow(rank, p):
    """How bright a window is at pose p, 0..1. Rank 0 is always lit; the others come on one after another."""
    if not rank:
        return 1.0
    return float(np.interp(p, [8 + 1.2 * rank, 11 + 1.2 * rank, 22 + rank, 25 + rank], [0, 1, 1, 0]))


def windows(im, P, p):
    for i, (x, y, rank, wide) in enumerate(P['windows']):
        g = glow(rank, p)
        if g > 0.05:
            im[y, x:x + wide] = colours('va_richmond_window', np.round(2 * (0.5 + (7.4 if i % 3 else 6.2) * g)) / 2)


def trees(im, P):
    """The wooded island in front of the towers: low round crowns of unlike size."""
    t = P['trees']
    floor = (YY >= t + 2) & (YY < P['river'])
    im[floor] = steps('va_richmond_tree', 1.4)[floor]
    for i, (x, y, r) in enumerate([(-1, 3, 3.6), (5, 2.4, 2.8), (10, 3.2, 2.6), (15, 2.0, 3.2), (21, 3.2, 2.6), (26, 2.6, 2.6),
                                   (31, 3.4, 2.4), (36, 2.0, 3.4), (42, 3.0, 3.0), (48, 1.2, 3.8), (54, 2.0, 3.4), (60, 0.4, 4.4)]):
        d = np.hypot(XX - x, 1.2 * (YY - t - y)) + 0.7 * (_hash(XX, YY, i) - 0.5)
        on = (d < r) & (YY < P['river'])
        form = (-0.6 * (XX - x) - 1.1 * (YY - t - y)) / r
        im[on] = colours('va_richmond_tree', whole(2.9 + 1.6 * form))[on]


def deck_row(P, x):
    """The footbridge's deck, nearer and lower at the left, in even steps of one row."""
    a, b = P['bridge']
    return int(round(a + (b - a) * (x - 0.5) / 47.0))


def bridge(im, P):
    """The footbridge: a thin pale deck climbing away from us, dark below, on slim piers at unlike gaps."""
    for x, n, wide in ((4, 5, 2), (17, 4, 2), (28, 4, 1), (37, 3, 1), (44, 3, 1)):
        y = deck_row(P, x)
        im[y + 1:y + 1 + n, x] = colours('va_richmond_rock', 1.4)
        if wide > 1:
            im[y + 1:y + 1 + n, x + 1] = colours('va_richmond_rock', 3.2)
    for x in range(N):
        y = deck_row(P, x)
        im[y, x] = colours('va_richmond_rock', 9.2)
        im[y + 1, x] = colours('va_richmond_rock', 1.4)


def walkers(im, P):
    """Two people on the bridge, small and plain."""
    for x, coat in ((20, ('va_brick', 7.0)), (23, ('va_bluebell', 7.4))):
        deck = deck_row(P, x)
        im[deck - 4, x] = colours('va_bark', 3.4 if x == 20 else 1.2)
        im[deck - 3, x] = colours(*coat)
        im[deck - 2, x] = colours(*coat)
        im[deck - 1, x] = colours('va_richmond_tower', 2.4)


# ---- the river

def lips(P):
    """Each step's lip as a row for every column, ragged by at most a row."""
    out = []
    for pts, drop in LEDGES:
        y = np.interp(np.arange(N), [q[0] for q in pts], [float(row(P, q[1])) for q in pts])
        out.append((np.round(y), max(1.0, drop * (0.6 + 0.4 * P['k']))))
    return out


def pools(P, p):
    """The flat reaches as steps of the water's ramp: each dark under the step above it, bright at its own lip, all darker
    toward us, with long level streaks that swell and fade once a loop."""
    h = P['river']
    d = (YY - h) / (63.0 - h)
    s = np.interp(d, [0, 0.16, 0.45, 1.0], [8.6, 6.4, 3.9, 2.2])
    edges = [np.full(N, h - 5.0)] + [y for y, _ in lips(P)] + [np.full(N, 70.0)]
    for a, b in zip(edges, edges[1:]):
        in_ = (YY > a[None, :]) & (YY <= b[None, :])
        u = np.clip((YY - a[None, :]) / (b - a)[None, :], 0, 1)
        s = np.where(in_, s - 1.5 + 2.6 * u, s)
    streak = vn(XX * 0.11 + 2 * _hash(0 * XX, YY, 3), YY * 0.7, 1.0, 14)
    ph = _hash(np.floor(XX / 9 + 3 * _hash(0 * XX, YY, 5)), YY, 2)
    swell = 0.5 + 0.5 * np.cos(2 * np.pi * (p / BEATS + ph))
    s = s + 2.6 * (streak - 0.5) + 1.3 * swell * (streak > 0.56)
    wash = float(np.interp(p, [10, 16, 18, 26], [0, 1, 1, 0]))         # the near wash brightens and settles
    return s + 1.2 * wash * np.clip((d - 0.45) * 3, 0, 1) * (streak > 0.4)


def ledge(im, P, p):
    """White water over each low step: a cream lip, short threads falling into blue shade, broken foam at the foot."""
    for i, (y0, drop) in enumerate(lips(P)):
        for x in range(N):
            t = _hash(np.floor((x + 3 * i) / 2.0), 0.0, 20 + i)
            gap = vn(x * 1.0, 0.0, 4.6, 30 + i)
            if gap < (0.26, 0.0, 0.0)[i]:                                              # smooth water slides over here
                continue
            y = int(y0[x])
            n = int(round(drop + (0.9 * t - 0.3 if drop > 1.5 else 0)))
            wave = np.cos(2 * np.pi * (p / 16.0 + t + x / 23.0))
            for j in range(n + 1):
                yy = y + j
                if yy < N:
                    v = 9.4 if j == 0 else 7.4 - 3.2 * j / max(1, n) + 2.0 * (t - 0.5)
                    im[yy, x] = colours('va_richmond_foam', whole(np.clip(v + (0.8 * wave if j else 0.3 * wave), 1, 10), 2))
            if i and _hash(np.floor(x / 3.0), 1.0, 40 + i) > 0.5 and y + n + 2 < N:
                im[y + n + 1, x] = colours('va_richmond_foam', whole(5.6 + 0.8 * wave, 2))


def boulder(im, P, q):
    """A smooth, flat-topped stone in the water: peach on top and left, plum at the right and foot, its image below."""
    cx, base, rx, high, seed = q
    b = int(np.round(row(P, base)))
    rx, high = rx * (0.5 + 0.5 * P['size']), high * P['size']
    u = (XX - cx) / rx
    lean = 0.10 * (_hash(seed, 0.0, 3) - 0.5) * 2
    prof = np.clip(1 - np.abs(u) ** 3.0, 0, 1) ** 0.52 * (1 + lean * u * 2 + 0.2 * (vn(XX, 0 * XX, 6.0, seed) - 0.5))
    top = np.round(b - high * prof)
    on = (np.abs(u) < 1) & (YY > top) & (YY <= b)
    v = (b - YY + 0.5) / high
    s = 2.4 + 5.4 * np.clip(v, 0, 1) - 1.5 * u - 1.8 * np.clip(u - 0.35, 0, 1) + 1.4 * (vn(XX, YY * 1.4, 3.4, seed + 5) - 0.5)
    first = on & (YY == top + 1)
    s = np.where(first, np.maximum(s, 7.4 - 2.2 * np.clip(u, 0, 1)), s)
    if high > 3.4:                                                      # one slanting crack across a large stone
        s = np.where(np.abs(XX - (cx + 0.28 * rx + 0.8 * (YY - b + high / 2))) < 0.5, s - 2.0, s)
    im[on] = colours('va_richmond_rock', whole(np.clip(s, 1, 10)))[on]
    for j in range(1, 2 + int(high * 0.4)):                             # its broken image in the water, drawn in toward the middle
        m = (YY == b + j) & (np.abs(u + 0.12) < 0.86 - 0.2 * j) & (vn(XX * 0.5, YY, 1.0, seed + 9) > 0.2 * j)
        im[m] = steps('va_richmond_water', 1.6 + 0.4 * j + 2.6 * (b < row(P, 40)))[m]


# ---- the dead tree, the nest and the ospreys

def stroke(im, pts, w0, w1, tone):
    """A limb along hand-placed points, lit on its left side."""
    n = 60
    ts = np.linspace(0, len(pts) - 1, n)
    xs = np.interp(ts, range(len(pts)), [q[0] for q in pts])
    ys = np.interp(ts, range(len(pts)), [q[1] for q in pts])
    best = np.full((N, N), 99.0)
    side, wide = np.zeros((N, N)), np.zeros((N, N))
    for i in range(n):
        d = np.hypot(XX - xs[i], YY - ys[i])
        near = d < best
        best = np.where(near, d, best)
        side = np.where(near, XX - xs[i], side)
        wide = np.where(near, w0 + (w1 - w0) * i / (n - 1), wide)
    on = best <= wide / 2
    s = tone - 2.6 * side / np.maximum(0.5, wide / 2)
    im[on] = colours('va_richmond_stick', whole(np.clip(s, 1, 8.5)))[on]


def snag(im, P):
    """The bare tree on its rock, and the wide ragged nest of sticks in its fork."""
    x, y = P['nest']
    f = P['foot']
    stroke(im, [(x + 13, f + 6), (x + 11.6, f - 8), (x + 10.5, y + 12), (x + 9.5, y + 4)], 4.4, 2.6, 4.6)
    stroke(im, [(x + 11, y + 13), (x + 14, y + 8), (x + 15, y + 4)], 2.0, 1.4, 3.6)
    stroke(im, [(x + 10.4, y + 10), (x + 6, y + 7), (x + 4.6, y + 4)], 1.8, 1.2, 4.6)
    stroke(im, [(x + 11, y + 19), (x + 7, y + 16), (x + 5.4, y + 13)], 1.6, 1.0, 5.0)
    for j, (a, b) in enumerate([(0, 18), (1, 18), (2, 17), (3, 16), (5, 14)]):
        for i in range(a, b + 1):
            if x + i < N:
                t = _hash(np.floor((i + 2 * j) / 3.0), float(j), 7)
                im[y + j, x + i] = colours('va_richmond_stick', np.round(4.6 - 0.7 * j + 3.0 * (t - 0.5)))
    for i, j, v in ((-1, 1, 4), (-2, 1, 5), (17, 3, 3)):
        if x + i < N:
            im[y + j, x + i] = colours('va_richmond_stick', v)


BIRDS = {
    # on the rim, looking left over the river
    'stand': ['..www...',
              '.wkkkb..',
              '.kwwbbb.',
              '..wwbbb.',
              '..wwwbbb',
              '..wwwbbB',
              '...wwbbB',
              '....wbBB',
              '....l..B'],
    # its mate, sitting in the nest
    'sit': ['..www....',
            '.wkkkb...',
            '.kwwbbb..',
            '..wwbbbbB',
            '...wbbbBB'],
    'up': ['............cB..',
           '..........ccbB..',
           '.....B...ccbbB..',
           '.....bb.ccbbB...',
           '......bbcbbb....',
           '..ww...bcbb.....',
           '.wkkbbbbbbb.....',
           '.kwwwwwwwbbbcBcB',
           '....wwwwww..BcB.'],
    'down': ['...........bB...',
             '.........bbB....',
             '..ww....bbB.....',
             '.wkkbbbbbb......',
             '.kwwwwbbbbbcBcB.',
             '....wwccbbb.BcB.',
             '......cccb......',
             '.......ccbb.....',
             '........ccbB....',
             '..........bB....',
             '...........B....'],
}
BIRD_TONES = {'w': ('va_white', 9.0), 'k': ('va_richmond_stick', 0.4), 'b': ('va_richmond_stick', 2.4), 'c': ('va_richmond_stick', 4.8),
              'B': ('va_richmond_stick', 0.8), 'l': ('va_lamp', 6.0)}

# the flier's way: pose: drawing, left column and top row measured from the nest's left end and rim, facing (-1 left)
WAY = {7: ('up', -5, -9, -1), 8: ('down', -15, 4, -1), 9: ('up', -25, 7, -1), 10: ('down', -35, 9, -1), 11: ('up', -45, 10, -1),
       12: ('down', -55, 11, -1),
       20: ('down', -54, 12, 1), 21: ('up', -45, 10, 1), 22: ('down', -36, 9, 1), 23: ('up', -27, 7, 1), 24: ('down', -18, 4, 1),
       25: ('up', -9, -8, 1)}


def bird(im, kind, x, y, way=-1):
    for j, line in enumerate(BIRDS[kind]):
        line = line if way < 0 else line[::-1]
        for i, ch in enumerate(line):
            if ch in BIRD_TONES and 0 <= x + i < N and 0 <= y + j < N:
                im[y + j, x + i] = colours(*BIRD_TONES[ch])


def ospreys(im, P, p):
    x, y = P['nest']
    bird(im, 'sit', x + 9, y - 5)
    if p in WAY:
        kind, dx, dy, way = WAY[p]
        bird(im, kind, x + dx, y + dy, way)
    elif p < 7 or p > 25:
        bird(im, 'stand', x, y - 9, 1 if 26 <= p <= 28 else -1)


# ---- the whole picture

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        back = sky(P)
        towers(back, P)
        _STILL[art] = back
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    im = still(art).copy()
    windows(im, P, p)
    trees(im, P)
    wet = YY >= P['river']
    im[wet] = colours('va_richmond_water', whole(np.clip(pools(P, p), 0, 10), 2))[wet]
    bridge(im, P)
    walkers(im, P)
    ledge(im, P, p)
    for q in BOULDERS:
        boulder(im, P, q)
    boulder(im, P, (57, 66 if art else 67, 13.0, 12.0, 21))
    snag(im, P)
    ospreys(im, P, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'river')


if __name__ == '__main__':
    skies = {'evening': [(y, ramp('va_tangier_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in sky(PLAN[False])[0:26, 32]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
