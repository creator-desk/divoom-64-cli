"""moselle-loop: late on a clear winter afternoon the Moselle swings right round a hill of terraced vines at Bremm, and two growers high on the near slope prune and burn the cuttings; Germany, held for 2029, on a 64x64 LED panel.

The picture. We look down from a steep vineyard. The river comes out of the distance on the right with the low sun's gold in it, turns under us, blue now, and goes on out of sight at the left; the rest of the bend is behind the hill, where one patch of
it shows far off beyond the hill's low shoulder. The hill's flank toward the sun is straw and copper, with rows of bare vines between low walls; the side toward us is slate blue; a plum-brown wood lies on top. A few slate-roofed houses stand
along the bank at its foot. In front, on an upper ledge, somebody in a red jacket cuts canes at an old vine tied to a stake; below the dry wall an older grower in teal stands with an armful by a small fire in a ring of stones, and a
white dog with one brown ear sits by. Thin blue smoke leans out over the valley. Two more fires far off give a thread of smoke each. The sun is low on the right, outside the picture: right sides are lit and long blue shadows run to the left.

The story, once a loop (48 frames of 200 ms, on the shared three-frame beat). The secateurs close; the cane swings over the wall and drops beside the fire, and the dog looks up at it; the older grower stoops, picks it up and lays it on the
fire; the flames rise a little and a thicker breath of smoke travels up and away over the river, and thins. The cutter meanwhile draws the next cane over from those along the stake. River barges come round the bend with their wakes and are lost to sight close under the near slope.

How the loop closes. The cane is burnt and the smoke has thinned before the next cut. The next cane comes from those tied along the stake, which are drawn the same each time, so in truth the vine never gets barer. Two barges are on the
water, alike and one loop apart; each takes two loops to come round, so at the join each stands where the one before it stood. The water's streaks slide whole periods of their noise.

The face. Plain still sky behind the clock and the date, de_mosel_sky 1.2 to 4.2; the same landscape is squeezed below row 25, everything that moves beside the clock's columns stays at row 29 or lower, and the smoke levels out there.

The place, from written sources: the narrow ridge of the Petersberg by Neef, about 160 m over the water, inside the Moselle's tightest bend, seen from the Calmont above Bremm, up to 65 degrees steep and some 290 m over the river. The
upstream arm is on the right in this view, as here, and Neef lies at the hill's foot on that side. The ruined convent and every church are left out. The ledges, the wall and the people are invented.

Scale. The hill, about 160 m, is 26 rows in the art and some 14 on the face, a little steeper than true. The river, about 130 m wide, is 8 to 10 rows under us. A barge of the 85 m class is 10 columns there and 3 in the distance. The
houses are about three times true size, so that they read. The growers, 1.7 m, are 22 rows (13 px a metre); the stake, about 2 m, shows 20 rows; the dog, about 0.5 m sitting, is 9 rows.

From the series' opener (rhine_castle.py): the de_* ramps, the dark text pair, beat, vn, pvn, ease, whole, colours, Tones, poly, box, shifted, curve. Its own: `land` (a landscape by columns and rows that one mapping lays out for both
versions), `terraces`, `course` and `barges` (a boat drawn along a curve, smaller far away), `smoke` (a plume along a curve whose density travels), `stroke`, `vine`, the growers and their dog, and the ramps de_mosel_sky, _sun, _shade and _water.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'moselle-loop'
FRAMES, SPEED = 48, 200
META = {"title": "The Bend in the Moselle", "category": "nature",
        "description": "Late on a clear winter afternoon the Moselle swings right round a hill of terraced vines at Bremm. High on the steep rows two growers prune: a cane falls, it goes on the little fire, "
                       "and blue smoke drifts out over the valley. #moselle #vineyard #pixelart"}
# the series' dark text pair, for pale skies
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({                     # copied from rhine_castle.py, the series' opener
    'de_twig': pk.make_ramp(['#2A2440', '#4A3A54', '#6E5464', '#967470', '#C29E86', '#EACCAA']),
    'de_meadow': pk.make_ramp(['#1E2A34', '#3C4C48', '#66705A', '#94946C', '#C2B88A', '#EADEB8']),
    'de_bark': pk.make_ramp(['#1A1626', '#362E3A', '#5A4A48', '#84705C', '#B4997A', '#E8D2AC']),
    'de_slate': pk.make_ramp(['#141A2E', '#2A3248', '#485268', '#727E90', '#A6AEB2', '#DEDCCC']),
    'de_plaster': pk.make_ramp(['#42547E', '#7288B0', '#A2B4CE', '#D2D0CC', '#F6E3BC', '#FFF5DE']),
    'de_spruce': pk.make_ramp(['#0A1A2A', '#142E3E', '#24484C', '#426654', '#789068', '#C0C498']),
    'de_smoke': pk.make_ramp(['#3A4666', '#5E6E8C', '#8A98AC', '#B4BCC2', '#DAD8CC', '#F6EEDC']),
    'de_foam': pk.make_ramp(['#3C546A', '#6C8898', '#A0B6BA', '#CEDAD4', '#EEECDE', '#FFFAEC']),
    'de_hull': pk.make_ramp(['#0E1E30', '#17344A', '#265468', '#4A7E8A', '#8CB0B0', '#D8E4D4']),
    'de_steel': pk.make_ramp(['#182234', '#364458', '#5E6E80', '#8E9CA6', '#C0C6C4', '#F0ECDC']),
    'de_iron': pk.make_ramp(['#0C1020', '#1E2434', '#363E4E', '#5A626C', '#8E9090', '#D0C8B4']),
    'de_torch': pk.make_ramp(['#3A1626', '#86282A', '#D4502A', '#FA9234', '#FFCF62', '#FFF6C8']),
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'de_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'de_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'de_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    'de_cat': pk.make_ramp(['#1C1820', '#40363A', '#6C5A52', '#98826E', '#C6B094', '#F2E4CA']),
    # ---- this picture's own
    # the sky an hour before sunset: blue overhead (0-4), straw cream (6), honey and apricot over the hills (8-10)
    'de_mosel_sky': pk.make_ramp(['#4E7CAE', '#7BA6C6', '#A9C2C8', '#DCCFA8', '#F6D08A', '#FFDF9C']),
    # bare terraces in the last sun: plum (0-2), copper brown (4), straw gold (6-8)
    'de_mosel_sun': pk.make_ramp(['#38304E', '#6A4854', '#A06A4C', '#CE9850', '#EFC470', '#FFE8AC']),
    # the same slopes out of the sun: slate blue, never black
    'de_mosel_shade': pk.make_ramp(['#1C2546', '#33416A', '#4E6088', '#7282A2', '#A2A8B4', '#D8D0C4']),
    # the river: blue-green depth (0-2), slate blue (3-5), straw (7), the sun's gold in it (8-10)
    'de_mosel_water': pk.make_ramp(['#17304E', '#2C5474', '#4F7F9A', '#93A9A8', '#E4C084', '#FFE6A8']),
})
FINE = ('de_mosel_sky', 'de_mosel_water', 'de_smoke', 'de_foam')                 # quarter steps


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


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the plan of each version

# rows: rows of the art's landscape and where the face has them; near: how far the people and their terrace are moved down
PLAN = {
    True: dict(rows=([0, 64], [0, 64]), sky=[(0, 1.0), (5, 2.6), (9, 5.0), (13, 7.6)], cap=0),
    False: dict(rows=([0, 9, 14, 22, 30, 38, 48, 64], [0, 25.4, 28.4, 32.4, 37, 42, 49, 64]), sky=[(0, 1.2), (13, 1.4), (19, 2.2), (23, 4.2), (26, 7.2)], cap=29),
}


def down(art, y):
    """The row on the panel of a row of the landscape as it is laid out for the art version."""
    return np.interp(y, *PLAN[art]['rows'])


def land_line(art, pts, x=None):
    """A line of the landscape through (column, art row) points, as rows by column."""
    return down(art, curve(pts, XX if x is None else x))


# the hill's crest from left to right, its foot along the water on the near side, and the water's far side round the back
CREST = [(-2, 25.4), (4, 22.6), (8, 17.4), (12, 13), (17, 11), (23, 10.5), (28, 12), (34, 14.5), (40, 17), (46, 19), (51, 20.5), (54, 23)]
FOOT = [(-2, 33), (6, 35.5), (14, 37), (24, 37.6), (34, 37), (42, 34.6), (48, 31), (52, 27), (54, 23)]
RIDGE = [(10.5, 17), (11, 19), (12.5, 37), (21, 21)]
FAR = [(-2, 13.5), (6, 12.5), (14, 11.5), (24, 11), (34, 11.4), (44, 10.4), (52, 9.6), (60, 8), (66, 7)]
RIGHT = [(50, 17.5), (53, 14), (57, 11), (61, 8.5), (66, 5)]
# the outer bank, all round the bend: under the slope on the right, then under the near slope
BANK = [(49.5, 18.6), (54, 20), (57.5, 23), (59.5, 27), (60, 31), (58.5, 35.5), (54, 40.5), (46, 45), (36, 47.2), (28, 46.6), (22, 45), (16, 43.6), (8, 42.6), (-3, 41.6)]


def terraces(on, base, art, lean, seed, high=5.0, wide=4.0):
    """The marks of terraced vines over the mask `on`: (row of stakes, wall), both masks. base: the row of the hill's foot by column; the walls run along the slope at one height, the stakes climb it."""
    s = 1.0 if art else 0.8
    h = (base - YY) / (high * s) + 0.25 * np.sin(XX / 5.0 + seed)
    k, part = np.floor(h), h - np.floor(h)
    u = np.round(XX + lean * (base - YY) + 0.4 * k)
    stakes = on & (u % wide < 1) & (part > 0.22)
    wall = on & (part < 1.0 / (high * s)) & (vn(XX / 5.0, k, 1.0, seed) > 0.28)
    return stakes, wall, k


def land(art):
    """The still landscape: sky, the far plateau, the slopes across the river, the hill in its bend. Returns its Tones and the river's mask."""
    P = PLAN[art]
    T = Tones()
    T.put(YY < N, 'de_mosel_sky', whole(np.interp(YY, *zip(*P['sky'])) + (0.5 * ease((XX - 20) / 44) * ease((YY - down(art, 4)) / 6)), 4))
    n = lambda a, b, s: vn(XX / a, YY / b, 1.0, s) - 0.5
    # the plateau far off
    top = np.round(land_line(art, FAR) + 1.2 * (vn(XX, 0 * XX, 5.0, 3) - 0.5))
    T.put(YY >= top, 'de_mosel_shade', whole(6.6 + 1.0 * n(7, 2, 4) - 0.10 * (YY - top), 2))
    # the slope beyond the bend on the left, in the sun
    a = np.round(land_line(art, [(-2, 15), (5, 15.6), (12, 17), (20, 20)]))
    m = (YY >= a) & (XX < 20)
    T.put(m, 'de_mosel_sun', whole(6.4 + 1.6 * n(4, 1.6, 8), 2))
    river = YY >= down(art, 20)
    T.put(river, 'de_mosel_water', 6.0)
    # the slope across the river on the right, its back to the sun, dark woods on top
    crest = np.round(land_line(art, RIGHT) + 1.4 * (vn(XX, 0 * XX, 2.2, 9) - 0.5))
    m = poly([(x, down(art, y)) for x, y in BANK] + [(-3, 80), (80, 80), (80, 0), (49.5, 0)]) & (YY >= crest)
    beyond = m & (YY < down(art, 31) + 0.7 * (XX - 60))
    T.put(m, 'de_mosel_sun', whole(3.0 + 1.2 * n(6, 2.0, 12), 2))                       # the near slope far under us, down to the water
    h = (down(art, 66) - YY + 0.35 * XX) / 6.0 + 0.3 * np.sin(XX / 6.0)
    part = h - np.floor(h)
    u = np.round(XX + 0.5 * YY + 1.6 * np.floor(h))
    ours = m & ~beyond
    T.lift(ours & (u % 4 < 1) & (part > 0.35) & (part < 0.75), 1.1)                      # rows of vines catching the light, between low walls
    T.put(ours & (part < 1 / 6.0) & (vn(XX / 7.0, np.floor(h), 1.0, 8) > 0.2), 'de_mosel_sun', 2.0)
    T.put(beyond, 'de_mosel_shade', whole(3.2 + 1.6 * n(5, 2.4, 11), 2))
    foot = down(art, 31) * np.ones_like(XX)
    st, wl, _ = terraces(beyond & (YY > crest + 4), foot, art, -0.6, 5)
    T.lift(st, -0.7)
    T.lift(wl, 1.0)
    T.put(beyond & (YY < crest + 3 + 2 * n(3, 2, 6)), 'de_spruce', whole(2.6 + 2.0 * n(1.5, 1.2, 13), 2))
    T.put(beyond & (YY == crest) & (vn(XX, 0 * XX, 2.0, 15) > 0.4), 'de_mosel_sun', 4.6)
    edge = m & (shifted(~m, 0, 1) | shifted(~m, 1, 0)) & (YY > down(art, 19)) & (XX > 29)
    T.put(edge, 'de_mosel_sun', whole(np.interp(XX, [29, 44], [3.6, 5.6]) + 1.5 * n(3, 2, 14) - 1.6 * beyond, 2))
    river &= ~m
    # the hill
    crest = np.round(land_line(art, CREST) + 1.0 * (vn(XX, 0 * XX, 2.4, 21) - 0.5) * (XX < 36))
    foot = np.round(land_line(art, FOOT))
    hill = (YY >= crest) & (YY < foot) & (XX < 54)
    turn = curve([(down(art, 11), 15), (down(art, 17), 19), (down(art, 23), 21), (down(art, 29), 27), (down(art, 38), 33)], YY)      # where the hill turns from the shade to the sun, by row
    side = XX - turn + 3.0 * n(4, 3, 23)
    T.put(hill, 'de_mosel_shade', whole(3.6 + 1.2 * n(5, 3, 25) + 0.05 * side, 2))
    lit = hill & (side > 0)
    spur = np.sin((XX + 0.5 * (YY - down(art, 20))) / 3.4)
    T.put(lit, 'de_mosel_sun', whole(6.0 + 0.8 * spur + 0.8 * n(4, 3, 27), 2))
    st, wl, k = terraces(hill, foot, art, 0.5, 2)
    T.lift(st & lit, -1.2)
    T.lift(st & ~lit, -0.8)
    T.put(wl & lit, 'de_mosel_sun', 3.6)
    T.put(wl & ~lit, 'de_mosel_shade', 5.0)
    wood = hill & (YY < crest + (down(art, 14) - down(art, 9)) * np.interp(XX, [0, 8, 20, 28, 36], [0.5, 0.9, 0.9, 0.6, 0.0]) + 2.5 * n(3, 2, 31))
    T.put(wood, 'de_twig', whole(np.where(side > -2, 4.6, 2.4) + 2.2 * n(1.4, 1.2, 33), 2))
    T.put(hill & (YY == foot - 1), 'de_mosel_shade', whole(np.where(XX > 30, 4.6, 2.6), 2))
    river &= ~hill
    return T, river


HOUSES = [(33, 35.2, 4, 2), (37, 34.6, 3, 1), (41, 33.0, 4, 2), (45, 31, 3, 1), (47.5, 29, 3, 2)]     # column, row of the doorsteps, width, height to the eaves


def village(T, art):
    """A little village along the bank at the hill's foot: pale walls in the sun, slate roofs, smoke-grey trees between."""
    for x, y, w, h in sorted(HOUSES, key=lambda q: q[1]):
        x, y = int(x), int(round(float(down(art, y))))
        T.put(box(x, y - h + 1, x + w - 1, y), 'de_plaster', 7.6)
        T.put(box(x, y - h + 1, x, y), 'de_plaster', 3.8)
        T.put(box(x, y - h, x + w - 1, y - h), 'de_slate', 3.4)
        T.put(box(x + 1, y - h - 1, x + w - 1 - (w > 3), y - h - 1), 'de_slate', 4.6)


# ---- the river

def water(art, p, im, river):
    """The Moselle: the sky's gold far off and to the right, its blue toward us; the hill's double under it; long still dashes whose light comes and goes."""
    far, near = down(art, 20), down(art, 52)
    depth = np.clip((YY - far) / (near - far), 0, 1)
    gold = np.where(YY < down(art, 26), 8.3, 3.2 + 5.1 * ease((XX - 24) / 30)) - 1.0 * depth                # the sun's gold comes round the bend from the right and pales into blue
    slow = pvn((XX + 1.0 * p) / 8.0, YY * 0.8, 4, 41)
    warm = ease((gold - 4.5) / 3.0)
    glint = pvn((XX + 1.0 * p) / 4.0, YY * 1.0, 8, 47)
    s = gold + 1.6 * (slow - 0.5) + warm * (0.6 - 3.4 * ease((glint - 0.56) / 0.3) + 0.8 * (slow - 0.5))            # long ripples, blue-grey between the gold
    foot = np.round(land_line(art, FOOT))
    d = YY - foot
    double = (d >= 0) & (d < (7 if art else 5) + 5 * (vn(XX / 3.0, 0 * XX, 1.0, 43) - 0.5)) & (XX < 53)
    s = np.where(double, s + (np.minimum(s, 3.0 + 0.25 * d + 1.2 * (slow - 0.5)) - s) * ease((52 - XX) / 10), s)
    out = im.copy()
    out[river] = colours('de_mosel_water', whole(s, 4))[river]
    return out


# ---- the barges

COURSE = [(52.8, 18.6), (54, 21.5), (55.2, 25.5), (55.8, 29.5), (54.4, 33), (50.5, 36.2), (44, 38.8), (36, 41), (28, 43.4), (21, 46.2), (14, 49), (4, 52)]


LOWER = [(54.4, 30), (51, 32.4), (46, 34), (40, 36.4), (33, 40.2), (27, 43.4), (21, 46.2), (14, 49), (4, 52)]            # the face's: over the older grower's head, never at eye height


def course(art):
    """The barges' way round the bend, a point for every tenth of a pixel, with how large a boat is there (1 nearest to us)."""
    pts = np.array(COURSE if art else COURSE[:4] + LOWER, float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    t = np.arange(0, d[-1], 0.1)
    x, y = np.interp(t, d, pts[:, 0]), np.interp(t, d, pts[:, 1])
    w = np.ones(31) / 31
    x, y = np.convolve(np.pad(x, 15, 'edge'), w, 'valid'), np.convolve(np.pad(y, 15, 'edge'), w, 'valid')
    return x, down(art, y), np.interp(y, [19, 24, 32, 41], [0.25, 0.4, 0.75, 1.0])


def barges(T, out, art, p, river):
    """Two river barges a loop apart on the same course, each two loops on its way round: a long low hull, hatch covers, a small white wheelhouse at the stern, a wake. Drawn along the course, so that they turn with the bend."""
    x, y, size = course(art)
    pace = np.cumsum(1 / np.maximum(size, 0.3))                      # equal steps on the water are shorter far away
    for lap in (0, 1):
        at = ((p + (3 if art else 10)) % BEATS + BEATS * lap) / (2.0 * BEATS) * pace[-1]
        i = int(np.searchsorted(pace, at))
        long = 10.0 * size[min(i, len(size) - 1)]
        for u in np.arange(-3.4 * long, 0, 0.5)[::-1]:               # from the bow back to the end of the wake
            j = int(round(i + 10 * (u + long)))
            if not 0 <= j < len(x):
                continue
            q, r = int(round(x[j])), int(round(y[j]))
            if not (0 <= q < N and 0 <= r < N):
                continue
            if u >= -long:
                stern = u < -0.7 * long
                if long < 6.5:                                       # far off: one thin line with a pale stern
                    T.dot(q, r, *(('de_plaster', 8.4) if stern else ('de_mosel_water', float(np.interp(long, [3, 6.5], [6.2, 2.4])))))
                    continue
                T.dot(q, r, 'de_hull', 2.0)
                T.dot(q, r - 1, *(('de_plaster', 8.6) if stern else ('de_steel', 7.0) if u < -0.14 * long else ('de_hull', 5.0)))
                if u < -0.8 * long:
                    T.dot(q, r - 2, 'de_plaster', 7.4)
            else:
                v = -u / long - 1
                for side in (-1, 1):
                    rr = int(round(y[j] + side * 0.8 * v * size[j]))
                    if 0 <= rr < N and river[rr, q] and vn(np.array(j / 10.0), np.array(side * 3.0), 1.4, 61) > 0.25 + 0.2 * v:
                        w = 0.55 * (1 - v / 2.5) * size[j]
                        out[rr, q] = out[rr, q] * (1 - w) + colours('de_foam', np.array(8.0)) * w


# ---- the near terraces

UPPER = [(-2, 48), (8, 48.6), (16, 49.4), (22, 50)]


def terrace(T):
    """Where the growers stand: an upper ledge on the left, the dry wall of slate that holds it, and the ledge below with the fire; straw grass and chips of slate."""
    n = lambda a, b, s: vn(XX / a, YY / b, 1.0, s) - 0.5
    low = YY >= np.round(curve([(20, 56), (30, 55.4), (44, 55), (56, 54.4), (66, 53)], XX) + 1.2 * (vn(XX, 0 * XX, 1.6, 51) - 0.5))
    ground = lambda on, st: (T.put(on, 'de_mosel_sun', whole(st + 1.2 * n(7, 1.8, 53) + 0.6 * n(1.6, 1, 55), 2)), T.put(on & (n(9, 2.0, 58) > 0.17), 'de_meadow', whole(3.9 + 1.2 * n(2, 1, 60), 2)),
                             T.put(on & (n(2.6, 1.0, 57) > 0.33), 'de_slate', 4.0))
    ground(low & (XX > 20), 3.2)
    edge = low & shifted(~low, 0, 1)
    T.put(edge & (XX > 20) & ((XX < 35) | (XX > 50)), 'de_mosel_sun', whole(5.6 + 2.4 * n(2, 1, 54), 2))      # no sunlit line between the fire and the helper: at the hip it is a stream
    face = poly([(21, 50), (25, 51), (33, 64), (-2, 64), (-2, 50)])
    course_ = np.floor((YY - 0.6 * XX) / 2.0)
    T.put(face, 'de_slate', whole(5.4 + 2.2 * (_hash(np.floor((XX + 2 * course_) / 3.0), course_, 5) - 0.5) - 1.4 * ((YY - 0.6 * XX) % 2.0 < 0.7), 2))
    up = poly([(-2, 48), (8, 48.6), (16, 49.4), (22, 50), (26, 64), (-2, 64)])
    ground(up, 3.6)
    T.put(up & shifted(~up, 0, 1), 'de_mosel_sun', whole(5.6 + 2.4 * n(2, 1, 56), 2))
    T.put(up & shifted(~up, -1, 0), 'de_mosel_sun', 7.4)


def stroke(T, pts, name, step, thick=1):
    """A line through (column, row) points, `thick` pixels wide."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        k = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for i in range(k + 1):
            x, y = x0 + (x1 - x0) * i / k, y0 + (y1 - y0) * i / k
            for a in range(thick):
                for b in range(thick):
                    T.dot(np.floor(x + 0.5) + a, np.floor(y + 0.5) + b, name, step)


# ---- the vine by the cutter

ROOT = (19, 50)
CANE = [(18, 49), (16, 47.5), (15, 45), (15.4, 41), (17, 37)]


def vine(T, bend):
    """An old vine at its stake: a gnarled trunk, last year's canes. bend: how far the next cane has been drawn over for the cut, 0..1, or None when it lies with the others along the stake."""
    stroke(T, [(22, 58), (19.4, 39)], 'de_bark', 7.6)
    stroke(T, [(20, 50), (21.6, 45), (23, 41), (25, 38.6), (27, 38.6), (28.4, 40.6)], 'de_mosel_sun', 5.2)      # one that will stay, its tip hanging over
    stroke(T, [(19.4, 48), (19, 43), (18.4, 40), (18.6, 36.6)], 'de_mosel_sun', 4.0)                          # those tied along the stake
    stroke(T, [(20, 57), (18, 54), (18.4, 51)], 'de_bark', 3.0, 2)
    if bend is not None:
        a = np.array([(19, 49), (18.4, 47), (18, 44), (17.8, 41), (18, 38)], float)
        q = a + (np.array(CANE) - a) * bend
        stroke(T, [tuple(v) for v in q], 'de_mosel_sun', 6.6)


# ---- the growers

CUTTER = ['....HHHH.....',
          '...HHHHHH....',
          '..HHHHHsS....',
          '.HHHHHseS....',
          'HHHHHsssS....',
          'HHH..ssmS....',
          '.H...sss.....',
          '...RRRRR.....',
          '..RRRRRRR....',
          '..RRRRRRRR...',
          '..RRRRRRRR...',
          '..rRRRRRR....',
          '..rRRRRRR....',
          '..rrRRRRR....',
          '...rRRRRR....',
          '...JJJJJ.....',
          '...JJJJJJ....',
          '...JJjJJJ....',
          '...JJjJJ.....',
          '...JJjJJ.....',
          '...JJjJJ.....',
          '...BBBBBB....']
CINK = dict(H=('de_hair', 1.0), h=('de_hair', 2.6), s=('de_skin', 2.8), S=('de_skin', 3.8), e=('de_hair', 0.0), m=('de_skin', 1.6), R=('de_cloth_red', 6.0), r=('de_cloth_red', 3.6),
            J=('de_denim', 4.0), j=('de_denim', 2.4), B=('de_bark', 2.0))
STAND = ['....GGGG...',
         '...GGGGGG..',
         '...FfgGGG..',
         '...FefGgG..',
         '...Ffffg...',
         '...FmffG...',
         '....fff....',
         '...TTTTT...',
         '..TTTTTTT..',
         '.TTTTTTTT..',
         '.TTTTTTTTt.',
         '..TTTTTTTt.',
         '...TTTTTTt.',
         '...TTTTTt..',
         '...TTTTTt..',
         '....PPPPP..',
         '....PPPPP..',
         '....PPpPP..',
         '....PPpPP..',
         '....PPpPP..',
         '....PPpPP..',
         '...BBBBBB..']
STOOP = ['..........TTTT...',
         '.....GGGTTTTTTT..',
         '....GGGGGTTTTTTT.',
         '...GGGgGgTTTTTTt.',
         '...FffgfTTTTTTtt.',
         '...FefffTTTTPPPP.',
         '...Fffm..TT.PPPP.',
         '....ff...TT.PPPP.',
         '.........TT.PPpPP',
         '........TTt.PPpPP',
         '........TT..PPpPP',
         '.......yy...PPpPP',
         '.......yy...PPpPP',
         '...........BBBBBB']
HINK = dict(G=('de_smoke', 7.4), g=('de_smoke', 5.4), f=('de_skin', 6.8), F=('de_skin', 8.0), e=('de_hair', 0.0), m=('de_skin', 5.2), T=('de_cloth_teal', 5.4), t=('de_cloth_teal', 3.4),
            y=('de_cloth_yellow', 6.0), P=('de_cloth_navy', 3.8), p=('de_cloth_navy', 2.2), B=('de_bark', 2.4))


def arm(T, a, b, c, name, step, glove=6.2):
    """A sleeve from the shoulder a by the elbow b to the hand c, two pixels wide, with a work glove."""
    stroke(T, [a, b, c], name, step, 2)
    stroke(T, [c, c], 'de_cloth_yellow', glove, 2)


# ---- the story, by pose

def cutter(T, q):
    """The grower on the upper ledge, at pose q of the story."""
    x, foot = 3, 58
    T.sprite(CUTTER, x, foot, CINK)
    y = foot - 21
    if q < 4 or q >= 18:
        hand = (x + 9, y + 9)
    elif q < 9:
        hand = (x + 9, y + 10)
    elif q < 12:
        hand = (x + 9, y + 11)
    elif q < 15:
        hand = (x + 13, y + 6)
    else:
        hand = (x + 11, y + 7)
    arm(T, (x + 4, y + 9), (x + 6, y + 11), hand, 'de_cloth_red', 4.6)
    hx, hy = hand
    if q < 12 or q >= 18:                       # the secateurs: two short blades, apart or shut
        if q in (3, 4, 5):
            T.dot(hx + 2, hy, 'de_steel', 8.4)
        else:
            T.dot(hx + 2, hy - 1, 'de_steel', 8.4)
            T.dot(hx + 2, hy + 1, 'de_steel', 7.0)
    return hand


FALL = [(16.5, 41, 84), (19, 41, 60), (24, 43, 30), (30, 47, 8), (36, 54, -20), (40, 60, -8), (40, 60, 4)]


def twig(T, x, y, angle, long=9.0, step=7.4):
    """A cut cane, slightly bowed, its middle at (x, y)."""
    a = np.radians(angle)
    c, s = np.cos(a), -np.sin(a)
    stroke(T, [(x - c * long / 2, y - s * long / 2), (x + 0.8 * s, y - 0.8 * c), (x + c * long / 2, y + s * long / 2)], 'de_mosel_sun', step)


def helper(T, q, foot):
    """The grower by the fire: stands with an armful, stoops for the new cane, lays it on the fire."""
    x = 43
    y = foot - 21
    if 11 <= q <= 13:
        T.sprite(STOOP, x - 6, foot, HINK)
        return
    for k, (a, b) in enumerate((((x - 2, y + 9), (x + 11, y + 13)), ((x - 1, y + 5), (x + 11, y + 12)), ((x - 3, y + 7), (x + 12, y + 11)))):      # the armful, high against the chest: a cane running down from the waist to the fire is a stream
        stroke(T, [a, b], 'de_mosel_sun', (3.0, 5.4, 7.0)[k])
    T.sprite(STAND, x, foot, HINK)
    if 16 <= q <= 18:
        arm(T, (x + 5, y + 9), (x + 1, y + 11), (x - 4, y + 11), 'de_cloth_teal', 4.4)
        twig(T, x - 6, y + 13, -20)
    elif q in (14, 15):
        arm(T, (x + 5, y + 9), (x + 1, y + 11), (x - 3, y + 11), 'de_cloth_teal', 4.4)
        twig(T, x - 5, y + 11, 8)
    else:
        arm(T, (x + 7, y + 9), (x + 7, y + 12), (x + 2, y + 10), 'de_cloth_teal', 3.8)


DOG = (['..www.....',
        '.wwwkk....',
        'nwewkk....',
        '.wwwkk....',
        '...wwW....',
        '..wwwWW...',
        '..wwwWWW..',
        '..wwwWWW.w',
        '..w.wWWWW.'],
       ['nwww......',
        '.wewkk....',
        '.wwwkk....',
        '..wwkk....',
        '...wwW....',
        '..wwwWW...',
        '..wwwWWW.w',
        '..wwwWWW.w',
        '..w.wWWWW.'])
DINK = dict(k=('de_cat', 2.4), w=('de_plaster', 8.0), W=('de_plaster', 6.0), n=('de_cat', 0.6), e=('de_cat', 0.2))
FIRE = (36, 57)


def blaze(q):
    """How high the fire burns at pose q, 0..1: low, up when the cane goes on, low again."""
    q = q % BEATS
    return float(ease((q - 17) / 4.0) * (1 - ease((q - 23) / 7.0)))


def fire(T, q):
    """A small fire of cuttings in a ring of stones."""
    x, y = FIRE
    b = blaze(q)
    for dx, dy, st in ((-3, 0, 5.4), (3, 0, 6.4), (-2, 1, 5.8), (0, 2, 6.6), (2, 1, 6.6), (-1, 2, 5.0), (1, 2, 5.6)):
        T.dot(x + dx, y + dy, 'de_slate', st)
    T.put(box(x - 2, y, x + 2, y), 'de_torch', 3.0)
    T.put(box(x - 1, y + 1, x + 1, y + 1), 'de_torch', 4.4)
    stroke(T, [(x - 3, y), (x + 2, y - 1)], 'de_bark', 2.4)
    for dx, h in ((-1, 1.6 + 1.6 * b), (0, 2.4 + 1.8 * b), (1, 1.2 + 0.8 * b), (2, 0.2 + 1.9 * b)):
        for j in range(int(round(h))):
            T.dot(x + dx, y - j, 'de_torch', 7.8 - 1.5 * j)


SMOKE = [(36, 54), (35, 49), (32.6, 44), (29, 39), (23.6, 34.6), (16, 31), (6, 28), (-6, 26)]


def smoke(out, art, p, q):
    """Thin blue smoke: up from the fire, leaning with the air, out over the valley. A thicker breath leaves when the cane goes on and travels all the way."""
    pts = np.array([(x, y if y >= 48 else 48 + (down(art, y) - down(art, 48))) for x, y in SMOKE], float)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    t = np.arange(0, d[-1], 0.5)
    px, py = np.interp(t, d, pts[:, 0]), np.interp(t, d, pts[:, 1])
    dist = np.hypot(XX[..., None] - px, (YY[..., None] - py))
    i = dist.argmin(-1)
    near, along = dist.min(-1), t[i]
    side = (XX - px[i]) * np.gradient(py)[i] - (YY - py[i]) * np.gradient(px)[i]
    wide = 0.8 + 0.075 * along
    since = q - along / 3.4
    much = 0.34 + 0.42 * np.vectorize(blaze)(np.round(since))
    curl = pvn((along - 2 * p) / 8.0, side / (1.4 + 0.05 * along), 8, 71)
    a = much * np.clip(1.25 - near / wide, 0, 1) ** 0.7 * (0.45 + 0.9 * curl) * np.clip((d[-1] - along) / 26.0, 0, 1)
    a[YY > FIRE[1] - 3] = 0
    if not art:
        a[YY < 29] = 0
    a = np.round(np.clip(a, 0, 0.8) * 12)[..., None] / 12
    return out * (1 - a) + colours('de_smoke', whole(6.2 - 1.2 * np.sign(side) * (near > 0.4 * wide), 2)) * a


FAR_SMOKE = [(61.5, 21, 9), (8, 28, 8)]


def far_smoke(out, art, p):
    """The smoke of two more fires far off, thin and slow, one on the slope beyond the bend and one on the hill's shaded side."""
    for k, (x, y, tall) in enumerate(FAR_SMOKE):
        y0 = int(round(float(down(art, y))))
        tall = tall if art else tall - 2
        for j in range(tall):
            r = y0 - j
            c = x - 0.045 * j * j - 0.25 * j + 0.5 * np.sin(2 * np.pi * (p / BEATS - j / 9.0 + 0.3 * k)) * j / tall
            for i in range(int(c) - 2, int(c) + 4):
                a = np.clip(0.75 + 0.09 * j - abs(i - c), 0, 1) * 0.62 * (1 - j / (tall + 1.0))
                if 0 <= i < N and a > 0.05 and (art or r >= 29 or i > 55):
                    out[r, i] = out[r, i] * (1 - a) + colours('de_smoke', np.array(7.0)) * a


def shadows(T, q):
    """Long blue shadows to the left, the sun being low on the right."""
    ground = T.step >= 0
    for x, y, long in ((9, 59, 14), (20, 57, 12), (50, 61, 17), (61, 62, 8)):
        for u in range(long):
            for d in range(2 if u < 0.7 * long else 1):
                k = int(round(x - u)), int(round(y + 0.12 * u)) + d
                if 0 <= k[0] < N and 0 <= k[1] < N and ground[k[1], k[0]] and not (22 < k[0] < 33 and x == 50 and u > 16):
                    T.dot(*k, 'de_mosel_shade', 3.0)


def scene(art, p):
    q = (p + START) % BEATS
    if art not in LAND:
        T, river = land(art)
        village(T, art)
        im = np.zeros((N, N, 3))
        T.lay(im)
        near = Tones()
        terrace(near)
        LAND[art] = im, river, near
    im, river, near = LAND[art]
    out = water(art, p, im, river)
    T = Tones()
    barges(T, out, art, p, river)
    T.step[~river] = -1                          # the near slope hides them once they are close under it
    T.name[~river] = -1
    T.lay(out)
    far_smoke(out, art, p)
    out = smoke(out, art, p, q)
    T = near.copy()
    shadows(T, q)
    fire(T, q)
    vine(T, 1.0 if q < 4 or q >= 18 else ease((q - 13) / 5.0) if q > 13 else None)
    if 4 <= q < 14:
        twig(T, *FALL[min(q - 4, 6)])
    cutter(T, q)
    helper(T, q, 61 if art else 62)
    T.sprite(DOG[1 if 4 <= q <= 9 else 0], 54, 61, DINK)
    T.lay(out)
    return out


START = 26


LAND = {}
_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'valley')


if __name__ == '__main__':
    skies = {'late sun': [(y, pk.shade('de_mosel_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
