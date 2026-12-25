"""rocky-hollow: two hikers balance dry-shod up a narrow canyon while a small child in rubber boots splashes up the middle and is there first; one of the Indiana series, held for 17 May 2029, on a 64x64 LED panel.

The picture. We stand in a sandstone canyon at Turkey Run and look up it. Two dark wet walls, grey-brown with moss on the beds, lean the same way and leave a green slit, with a wedge of pale blue sky at its top, leaves hanging into it from the rims. Long fern fronds hang from the walls and let single drops fall. The stream comes round a bend at the back, passes a low bank of pebbles and spreads toward us, so shallow that its bed shows through. Three flat stones lead up its left side, a bed of the right wall stands out as a ledge, flat and light on top, wet and dark in front, with moss hanging over its edge.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A man with a brown beard and an ochre jacket stands on the first stone, arms out like a tightrope walker, and tries the way ahead with a toe. A woman with long black hair and a violet jacket edges along the ledge. Between them a small child with black curls, an orange raincoat and yellow rubber boots marches straight up the middle, a splash at every step, and is on the pebbles while they are still on their way. There the child turns round and waits, hands on hips, and looks from one to the other. They arrive, white shoes and all, perfectly dry, and throw up an arm. The child is so glad about it that it jumps, once, on the spot, at the water's edge. Two arcs of water go up on each side and come down on two pairs of white shoes, which turn dark and drip. Both look at their feet.

How the loop closes. Wet shoes need no stones: all three walk on over the pebbles and out of sight behind the left wall, round the bend. For two poses the canyon is empty. The next stretch looks the same as this one, and they come into it from below, where we stand: he on a stone, she on the ledge, both with their arms out again, the child in the water.

The face. The light text pair stands on the walls and the slit, which are held to the dark steps of their ramps down to row 24, without joints behind the digits; everything that moves is below row 28, the ferns hang at both edges. The art version has the same floor, with lit walls above it, the sky down to row 8 and two more ferns.

Facts, each from a page or a leaflet that was read. Indiana Department of Natural Resources, Rocky Hollow-Falls Canyon Nature Preserve: narrow canyons between high walls of Mansfield sandstone, to which ferns, hydrangeas and hemlocks cling, and which shade out all but the noonday sun. The state's trail map of the park: steep walls on both sides of the very rugged path through Rocky Hollow, ravine streambeds used as paths, and stepping stones in another canyon of the park, Turkey Run Hollow. Indiana Geological Survey, guide to the park: ridges that rise almost vertically for 50 feet or more, crossbeds in the rock, rust colour from iron. Proceedings of the Indiana Academy of Science, a list of the park's ferns made in 1927: canyons up to 65 feet deep with moist ledges and overhanging cliffs; the bulblet bladder fern in all of them and especially common in Rocky Hollow, the walking fern on the sandstone there. A newspaper's account of a walk in the park: a ledge and steps cut into the wall let hikers keep their feet dry, elsewhere there is no way up but through ankle-deep water. Minnesota Wildflowers: fronds of the bulblet fern are 4 to 24 inches long, narrow, widest at the base. No page gave the canyon's width or the depth of the water in May.

Sizes. 9.4 px to the metre. The adults are 16 rows high, 1.70 m; the child 11 rows with its boots, 1.17 m, which is a child of nearly six by the tables of the National Center for Health Statistics, and ten in the water, which covers the foot of the boots. The slit is 24 columns wide at the pebbles, 2.6 m. The walls show 5 m of their height in the picture and go on above it. The fronds are 15 to 23 px long, roughly three to four times the longest real ones, or nobody would see that they are ferns.

Where it departs from them. Stones and ledge are here in one stretch of one canyon, as in the plan for the series; the stones are borrowed from the neighbouring hollow. The rust red of the cliffs is left out for grey-brown and moss, so that the orange coat is the one warm spot.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rocky-hollow'
FRAMES, SPEED = 48, 200
META = {"title": "Dry Feet", "category": "nature",
        "description": "Turkey Run, Indiana. Between two dripping sandstone walls hung with ferns, two hikers balance with their arms out, one from stone to stone and one along a ledge, because nobody wants wet shoes. A small child in yellow boots splashes straight up the middle of the stream, gets there first and waits. At last they arrive, perfectly dry, and the child is so glad that it has to jump. "
                       "#indiana #canyon #hiking #ferns #pixelart"}
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'in_mossrock': pk.make_ramp(['#161E1A', '#38402A', '#646A3C', '#9C9260', '#CCC49A', '#F0F0DC']),
    'in_bridgeboards': pk.make_ramp(['#221E20', '#484040', '#746A60', '#A0968A', '#CCC4B4', '#F4F0E2']),
    # ---- carried over through Maryland's opener from earlier series, colours unchanged
    'in_stillbay': pk.make_ramp(['#1C3E50', '#3C6C7C', '#7AA6AE', '#B3CFCC', '#DCE8DA', '#FFF9E2']),
    'in_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'in_hollowshade': pk.make_ramp(['#08242C', '#123C40', '#2A5C50', '#5A8A60', '#A6BE78', '#F0F2B8']),
    'in_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'in_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'in_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'in_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'in_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'in_clearmorning': pk.make_ramp(['#2C5490', '#4F80BE', '#7CACDA', '#AFCFE4', '#DEE2D8', '#FBEED2']),
    'in_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'in_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'in_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'in_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
# drawn in quarter steps
FINE = ('in_stillbay', 'in_hollowshade', 'in_clearmorning',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the canyon. The edges of the near walls: (row, column) stops; they lean the same way and are not alike
LEFT = ((0, 33), (5, 31), (6, 28), (12, 26), (13, 29), (20, 26), (21, 22), (30, 19), (31, 21), (38, 19), (48, 19))
RIGHT = ((0, 43), (8, 45), (9, 42), (17, 39), (18, 42), (26, 40), (27, 45), (34, 42), (35, 44), (49, 43))
SKY = ((0, 34, 42), (2, 34, 42), (3, 35, 41), (5, 35, 41), (6, 35, 40), (7, 36, 40), (8, 37, 40))
LEAVES = ((32, 3, ('.ggg...', 'gGggg..', '.gGgGgg', '..gg.g.')), (37, 7, ('...ggg', '.gGggG', 'gggGg.', 'gGgg..', '.ggg..')))   # clumps that hang into the sky from the rims
WET = 49                                                                    # the first row of water in the middle


def edge(stops):
    return np.interp(YY, [r for r, _ in stops], [c for _, c in stops]).round()


LEDGE = ((42, 48), (45, 49), (47, 51), (51, 52), (54, 54), (58, 55), (60, 57), (63, 58))      # from this column on: the row of its top


def ledge_row(x):
    """The row on which feet stand on the ledge, at column x."""
    return np.array([y for _, y in LEDGE])[np.searchsorted([c for c, _ in LEDGE], x, side='right') - 1]


def bank(x):
    """The first row of water at column x: near us the stream is wider than at the back, and its edges are uneven."""
    return np.where(x < 20, 49 + (20 - x) * .8, np.where(x > 43, 51 + (x - 43) * .55, WET - (x > 37) + 0.0)) + np.round(1.6 * vn(x / 2.6, x * 0, 1.0, 8) - .8)


def canyon(T, p, art):
    lo, hi = edge(LEFT), edge(RIGHT)
    # what lies further up: green shade, lighter toward the floor, between two farther walls; the sky is a thin strip
    glow = np.interp(YY, (0, 5, 10, 26, 34, 45), (5.2, 4.6, 4.2, 5.1, 6.3, 7.2) if art else (1.6, 1.6, 1.7, 2.5, 5.8, 7.2))
    T.put(YY < 50, 'in_hollowshade', whole(glow, 2))
    far = np.interp(YY, (0, 10, 11, 24, 25, 36, 37, 47), (36, 33, 35, 29, 31, 25, 27, 25)).round()
    T.put((YY < 47) & (XX < far), 'in_hollowshade', whole(glow - (1.4 if art else np.where(YY < 27, .4, 1.4)) - .6 * ((YY - XX // 3) % 5 == 1) * (YY > 27), 2))
    far = np.interp(YY, (0, 14, 15, 29, 30, 47), (40, 37, 39, 34, 37, 38)).round()
    T.put((YY < 47) & (XX > far), 'in_hollowshade', whole(glow - (2.0 if art else np.where(YY < 27, .6, 2.0)) - .6 * ((YY + XX // 3) % 6 == 2) * (YY > 27), 2))
    for y, x0, x1 in ((41, 32, 34), (42, 32, 36), (43, 33, 40), (44, 35, 42), (45, 36, 43)):
        T.put((YY == y) & (XX >= x0) & (XX <= x1), 'in_stillbay', 3.4 + .5 * (y - 41))    # the stream comes round the bend
    a, b = (np.interp(YY, [r[0] for r in SKY], [r[k] for r in SKY]).round() for k in (1, 2))
    sky, soft = (YY < 9, YY < 11) if art else (YY < 3, YY < 4)
    a, b = (a, b) if art else (a + YY, b - YY)
    T.put(soft & (XX >= a - 1) & (XX <= b + 1), 'in_hollowshade', whole((6.4 if art else 5.0) - .1 * YY, 2))       # the soft edge: far leaves with light behind them
    T.put(sky & (XX >= a) & (XX <= b), 'in_clearmorning', whole(5.0 + YY * .16, 4))
    for x, y, rows in LEAVES[:2 if art else 0]:
        T.sprite(rows, x, y + len(rows) - 1, {'g': ('in_hollowshade', 4.6), 'G': ('in_youngleaf', 3.4)})
    # the two near walls: beds of sandstone, grey-brown and mossy in turn, each with a lit upper lip and a dark joint under it, wet at the gap
    for side, on in ((0, XX <= lo), (1, XX >= hi)):
        tilt = YY + (XX - 32) * (.10 if side else -.16) + 1.8 * vn(XX / 7.0, YY / 9.0, 1.0, 3 + side)
        bed = np.floor(tilt / (7.4 if side else 6.2))
        t = tilt - bed * (7.4 if side else 6.2)
        near = np.abs(XX - (hi if side else lo))
        moss = vn(XX / 5.0, YY / 2.2, 1.0, 20 + side) + .25 * (t < 2) - .1 * (near < 4)
        s = 2.7 + 1.2 * (_hash(bed, side, 9) - .5) + 1.5 * np.clip(1 - near / 6.0, 0, 1) + (.4 if side else 0)
        s = s + .9 * (t < 1.1) - 1.5 * (t > (6.6 if side else 5.4))
        calm = (YY < 26) & (XX > 8) & (XX < 55) & (not art)
        if not art:
            deep = np.interp(YY, (0, 23, 27, 34), (0, 0, .3, 1))
            s = s * deep + (1 - deep) * (np.interp(YY, (0, 25), (.9, 1.9)) + ((XX < 9) | (XX > 54)) * (.6 * (t < 1.1) - .7 * (t > 5.4)))
        T.put(on, 'in_bridgeboards', whole(s, 2))
        T.put(on & (moss > .62), 'in_mossrock', whole(s + np.where(calm, .1, .5), 2))


def stream(T, p, art):
    b = np.round(bank(XX))
    wet = YY >= b
    mid = 34 - (YY - WET) * .15 + 2.2 * np.sin(YY * .9)
    s = 4.0 + 1.9 * np.exp(-((XX - mid) / (5 + .5 * np.clip(YY - WET, 0, 14))) ** 2) + .8 * (vn(XX / 4.0, YY / 1.2, 1.0, 12) - .5)
    T.put(wet, 'in_stillbay', whole(s, 2))
    # the bed shows through: patches of gravel and flat stones under the water
    g = vn(XX / 3.4, YY / 1.7, 1.0, 31)
    T.put(wet & (g > .70), 'in_mossrock', 6.4)
    T.put(wet & (g < .17), 'in_mossrock', 5.6)
    T.put(wet & (YY - b < 1), 'in_stillbay', 2.6)
    # slow ripples, arcs of unlike length
    for i in range(8):
        y = 51 + (i * 5) % 13
        n = 3 + i * 3 % 4
        x = (i * 23 + 7 + (p // 4) * (1 if i % 2 else 2)) % 50 + 7
        for k in range(n):
            q = (int(y + (k == n - 1)), x + k)
            if q[0] < N and q[1] < N and wet[q]:
                T.dot(q[1], q[0], 'in_stillbay', 8.4)


STONES = ((12, 61, 5), (16, 56, 4), (19, 51, 3), (43, 47, 3))             # the last one is a slab at the end of the ledge


def stones(T):
    for x, y, r in STONES:
        for dy, w in ((0, r - 1), (1, r), (2, r - 1)):
            T.put((YY == y + dy) & (np.abs(XX - x) <= w), 'in_mossrock', (7.8, 6.4, 3.0)[dy])
        T.put((YY == y + 3) & (np.abs(XX - x) <= r), 'in_stillbay', 2.6)
        T.put((YY == y + 2) & (np.abs(XX - x) == r), 'in_stillbay', 7.6)


def shelf(T):
    """The ledge, a bed of the right wall that stands out: a flat light top two rows deep, under it the wet dark front with the wall's own beds in it, moss hanging over the edge."""
    x = np.clip(XX, 44, 63).astype(int)
    k = YY - ledge_row(x)
    on = (XX >= 44) & (k <= 5 + np.round(1.2 * vn(XX / 3.0, XX * 0, 1.0, 5) - .4))
    moss = vn(XX / 4.0, YY / 1.6, 1.0, 57)
    T.put(on & (k >= 0) & (k < 2), 'in_bridgeboards', whole(6.6 - 1.4 * (k == 1) + .8 * (vn(XX / 3.0, YY, 1.0, 58) - .5), 2))
    T.put(on & (k >= 0) & (k < 2) & (moss > .84), 'in_mossrock', whole(6.0 - .9 * (k == 1), 2))
    seam = np.floor(YY - .1 * XX + 1.6 * vn(XX / 6.0, YY * 0, 1.0, 6)) % 3 == 0
    T.put(on & (k >= 2), 'in_bridgeboards', whole(1.9 - 1.1 * seam, 2))
    T.put(on & (k >= 2) & (moss > .66), 'in_mossrock', whole(2.6 - 1.0 * seam, 2))
    for c, n in ((46, 2), (47, 4), (48, 3), (55, 3), (56, 2), (61, 4)):
        T.put((XX == c) & (k >= 1) & (k <= n), 'in_mossrock', whole(5.4 - .6 * k, 2))


def gravel(T):
    """A low bank of pebbles inside the bend, dry, with one thin run of water through it."""
    T.put((YY >= 47) & (YY < 52) & (T.name == T.index('in_hollowshade')), 'in_stillbay', 3.6)
    top = 44.6 + 1.3 * ((XX - 29) / 11.0) ** 2
    end = 48.4 + .9 * np.sin(XX * .7) - 1.2 * (XX > 39)
    on = (YY >= top) & (YY <= end) & (XX >= 18) & (XX <= 46)
    n = _hash(XX // 2, YY, 44)
    T.put(on, 'in_bridgeboards', whole(6.6 + 1.0 * (n > .7) - 1.6 * (n < .2) - 1.4 * (YY > end - 1), 2))
    T.put((YY >= 45) & (YY <= 49) & (np.abs(XX - 38) <= 1 - (YY == 45)), 'in_stillbay', whole(5.6 + (YY == 47), 2))


# ---- ferns: an arched stem, and leaflets like the teeth of a comb on both sides of it, shorter toward the tip
FERNS = {True: (((14, 18), (24, 8), (30, 30), 6), ((57, 7), (47, 6), (45, 21), 5), ((63, 29), (58, 20), (53, 33), 4), ((0, 36), (5, 27), (9, 40), 4)),
         False: (((0, 31), (6, 23), (10, 38), 5), ((63, 29), (57, 20), (52, 33), 5))}


def fern(T, a, c, b, size):
    seen = []
    for t in np.linspace(0, 1, 60):
        q = tuple(int(round((1 - t) ** 2 * u + 2 * t * (1 - t) * v + t * t * w)) for u, v, w in zip(a, c, b))
        if q not in seen:
            seen.append(q)
    for i, (x, y) in enumerate(seen[:-1]):
        n = int(round(size * np.interp(i / len(seen), (0, .25, 1), (.5, 1, .3))))
        u, v = np.subtract(seen[min(i + 3, len(seen) - 1)], seen[max(i - 3, 0)])
        # the leaflets stand by turns, never two at one place of the stem (that would be a row of crosses)
        level = abs(u) > abs(v)
        side = -1 if (x if level else y) % 2 else 1
        for r in range(1, (min(n, 2) if level and side < 0 else n + 1)):
            T.dot(*((x, y + side * r) if level else (x - side * r, y + (r > 2))), 'in_youngleaf', (4.0 if side > 0 else 3.0) - (r == n))
    for x, y in seen:
        T.dot(x, y, 'in_youngleaf', 6.2)


def drops(T, p, art):
    """Single slow drops from the tips of the fronds, two rows a pose."""
    for i, (_, _, (x, y), _) in enumerate(FERNS[art]):
        k = (p + i * 9) % 16
        if k < 11 and y + 1 + 2 * k < 45:
            T.dot(x, y + 1 + 2 * k, 'in_stillbay', 8.0)


# ---- people. Grids face right; column 0 is the middle of the body, row 0 the row of the shoes
def limb(T, s, e, h, x, y, sleeve, skin, bones):
    """One arm: sleeve to the wrist, elbow, a hand two pixels wide. The build stops when a bone changes its length."""
    for a, b, n in ((s, e, bones[0]), (e, h, bones[1])):
        if abs(np.hypot(a[0] - b[0], a[1] - b[1]) - n) > .3:
            raise ValueError(f'arm bone {a} {b} is {np.hypot(a[0] - b[0], a[1] - b[1]):.2f} long, not {n}')
    for a, b in ((s, e), (e, h)):
        was = None
        for t in np.linspace(0, 1, 8):
            q = np.floor(x + a[0] + (b[0] - a[0]) * t + .5), np.floor(y + a[1] + (b[1] - a[1]) * t + .5)
            if was and q[0] != was[0] and q[1] != was[1]:                     # no two pixels that touch at a corner only
                T.dot(was[0], q[1], *sleeve)
            T.dot(*q, *sleeve)
            was = q
    hx, hy = np.floor(x + h[0] + .5), np.floor(y + h[1] + .5)
    T.dot(hx, hy, *skin)
    T.dot(hx + (1 if h[0] > e[0] else -1), hy, *skin)


MAN = dict(face=1, legend={'h': ('in_hair', 3.4), 'b': ('in_hair', 4.2), 's': ('in_skinlight', 5.4), 'n': ('in_skinlight', 6.0), 'e': ('in_hair', 0.0), 'm': ('in_skinlight', 4.9), 'k': ('in_skinlight', 4.0),
                           'j': ('in_mustard', 5.0), 'J': ('in_mustard', 3.8), 'i': ('in_mustard', 6.4), 'l': ('in_denim', 4.6), 'L': ('in_denim', 3.6), 'f': ('in_cloth_white', 7.4), 'F': ('in_cloth_white', 6.0)},
           head=['.hhhh.', 'hhhss.', 'hhsesn', '.bsms.', '..bbb.', '..kk..'], skin='s', sleeve=('j', 'J'))
WOMAN = dict(face=-1, legend={'h': ('in_hair', .8), 'H': ('in_hair', 1.6), 's': ('in_skinolive', 5.0), 'n': ('in_skinolive', 5.5), 'e': ('in_hair', 0.0), 'm': ('in_skinolive', 4.4), 'k': ('in_skinolive', 3.4),
                              'j': ('in_violetshade', 6.0), 'J': ('in_violetshade', 4.6), 'i': ('in_violetshade', 7.4), 'l': ('in_greystone', 4.4), 'L': ('in_greystone', 3.2), 'f': ('in_cloth_white', 7.4), 'F': ('in_cloth_white', 6.0)},
             head=['.hhhh.', 'hhhss.', 'hhsesn', 'hhsms.', 'hhhss.', 'hhHkk.'], skin='s', sleeve=('j', 'J'))
TORSO = ['.jjji', 'Jjjji', 'Jjjj.', 'Jjjj.', 'JJjj.']
LEGS = {'stand': ['.Lll.', '.Lll.', '.L.l.', '.L.l.', '.F.ff'], 'stride': ['.Lll.', '.L.ll', 'L...l', 'L...l', 'FF..ff'], 'toe': ['.Llll', '.LL.ll', '.L...l', '.L...ff', '.FF....'],
        'cross': ['.Lll.', '.lll.', '..lL.', '..lL.', '..ffF']}
BONES = (2.8, 2.7)
#        front arm, back arm: shoulder, elbow, hand, columns ahead of the middle and rows over the shoes
ARMS = {'up': (((1, -8), (3.7, -8.6), (5.4, -10.7)), ((-1.6, -8), (-4.2, -6.9), (-6.8, -6.3))),
        'down': (((1, -8), (3.6, -6.9), (6.2, -6.3)), ((-1.6, -8), (-4.3, -8.6), (-6.0, -10.7))),
        'walk': (((1, -8), (1.4, -5.2), (3.6, -6.7)), ((-1.6, -8), (-3.7, -6.1), (-4.3, -3.6))),
        'drip': (((1, -8), (3.2, -6.3), (3.4, -3.6)), ((-1.6, -8), (-4.0, -6.4), (-4.2, -3.7))),
        'glad': (((1, -8), (3.2, -6.3), (3.4, -3.6)), ((-1.6, -8), (-4.3, -8.6), (-6.0, -10.7))),
        'oh': (((1, -8), (2.8, -5.9), (5.4, -5.2)), ((-1.6, -8), (-3.6, -6.0), (-6.2, -5.4)))}


def adult(T, who, x, foot, legs, arms, look=0, lean=0, wet=False, face=0):
    d = face or who['face']
    L = dict(who['legend'])
    if wet:                                                                  # shoes, and the cuffs above them
        L['w'] = (L['l'][0], 1.0)
        L['f'], L['F'] = ('in_bridgeboards', 1.0), ('in_bridgeboards', .4)
    front, back = ARMS[arms]
    turn = lambda q: (d * (q[0] + lean * (q[1] < -6)), q[1])
    limb(T, *map(turn, back), x, foot, L[who['sleeve'][1]], L['k'], BONES)
    put = lambda rows, x0, y0: T.sprite(rows, x + x0 if d > 0 else x - x0 - len(rows[0]) + 1, y0, L, flip=d < 0)
    pad = lambda rows: [r.ljust(max(map(len, rows)), '.') for r in rows]
    rows = pad(LEGS[legs])
    if wet:
        rows = rows[:2] + [''.join('w' if c in 'lL' else c for c in q) for q in rows[2:4]] + rows[4:]
    put(rows, -2, foot)
    put(TORSO, -2 + lean, foot - 5)
    put(who['head'], -2 + lean + look, foot - 10 + look)
    limb(T, *map(turn, front), x, foot, L[who['sleeve'][0]], L['s'], BONES)


# ---- the child, ten rows, its lowest one under water in the stream
KID = {'h': ('in_hair', .6), 'c': ('in_hair', 1.6), 's': ('in_skinchestnut', 5.4), 'n': ('in_skinchestnut', 5.4), 'e': ('in_hair', 0.0), 'm': ('in_skinchestnut', 4.9),
       'o': ('in_tangerine', 5.6), 'O': ('in_tangerine', 4.2), 'w': ('in_tangerine', 7.6), 'b': ('in_tangerine', 3.0), 'l': ('in_denim', 2.6), 'L': ('in_denim', 2.0), 'y': ('in_cloth_yellow', 6.4), 'Y': ('in_cloth_yellow', 5.0)}
BACK = ['.chch.', 'hhchhc', 'chhhch', 'hhchhh', '.hhhh.']
SIDE = ['.chch.', 'hcsss.', 'chsesn', 'hhsms.', '.hsss.']
COAT = {'back': ['.wwww.', '.owwo.', '.oooo.', 'oooooo'], 'east': ['wwooo.', '.oobo.', '.oobo.', 'ooobOO']}
STEP = {'left': ['.l..L.', '.y..L.', '....Y.'], 'right': ['.L..l.', '.L..y.', '.Y....'], 'both': ['.l..L.', '.yy.YY']}
#         sleeve from the shoulder on, and the hand last: columns out from the coat, rows under the hood
REACH = {'swing': ((0, 1), (1, 1), (1, 0)), 'down': ((0, 1), (0, 2), (0, 3)), 'hips': ((0, 1), (1, 1), (1, 2), (0, 3)), 'high': ((0, 1), (1, 1), (1, 0), (1, -1))}


def child(T, x, foot, head, step, arms, up=0):
    """x: the column left of the middle. A coat from the neck to the knees, narrow at the shoulders, its hood lying behind the neck."""
    foot -= up
    turned = lambda rows: [q[::-1] for q in rows] if head == 'west' else rows
    legs = STEP[step]
    T.sprite(legs, x - 2, foot, KID)
    T.sprite(turned(COAT['back' if head == 'back' else 'east']), x - 2, foot - 2, KID)
    T.sprite(turned(BACK if head == 'back' else SIDE), x - 2, foot - 6, KID)
    for side in (-1, 1):
        a = REACH['down' if arms == 'swing' and (step == 'left') == (side < 0) else arms]
        for k, (dx, dy) in enumerate(a):
            T.dot((x - 2 if side < 0 else x + 3) + side * dx, foot - 5 + dy, *(KID['s'] if k == len(a) - 1 else KID['O']))


SPLASH = {'left': ((-2, 0), (-3, -1), (-4, -2), (-4, -3), (1, 0), (1, -1)), 'right': ((4, 0), (5, -1), (6, -2), (6, -3), (1, 0), (1, -1)),
          # both feet at once: two arcs of water on each side, as high as the adults' shins; then what is left of them comes down
          'burst': tuple((m * u + (m > 0), v) for m in (-1, 1) for u, v in ((3, 0), (4, -1), (4, -2), (5, -2), (5, -3), (6, -4), (7, -5), (8, -5), (9, -4), (9, -3), (3, -3), (4, -4), (4, -5), (5, -6), (6, -7))),
          'land': ((-9, -3), (-10, -5), (-7, -2), (-6, -4), (-5, 0), (-4, 1), (10, -3), (11, -5), (8, -2), (7, -4), (4, 1), (5, 0))}


def splash(T, x, y, kind):
    for i, (dx, dy) in enumerate(SPLASH[kind]):
        T.dot(x + dx, y + dy, 'in_stillbay', 9.4 if i % 5 else 8.0)


def rings(T, x, y, n):
    """What a foot leaves in the water: a dark hollow with a light rim, which widens and goes."""
    for dx in range(-n, n + 1):
        T.dot(x + dx, y + 1, 'in_stillbay', 3.0 if abs(dx) < n else 8.0)


# ---- what happens, pose by pose (32 poses)
#        man: column, row of the shoes, legs, arms, lean
HIM = {0: (12, 61, 'stand', 'up', 0), 2: (12, 61, 'toe', 'up', 0), 4: (16, 56, 'stand', 'down', 0), 6: (16, 56, 'cross', 'up', 1), 8: (16, 56, 'toe', 'down', 0), 10: (19, 51, 'stand', 'up', 0),
       12: (19, 51, 'cross', 'down', 0), 14: (22, 47, 'stride', 'glad', 0), 16: (22, 47, 'stand', 'glad', 0), 21: (22, 47, 'stand', 'drip', 0), 23: (22, 47, 'stride', 'walk', 0), 24: None, 30: (12, 66, 'stand', 'oh', 0), 31: (12, 61, 'stand', 'down', 0)}
HER = {0: (55, 'stand', 'down', 0), 1: (54, 'cross', 'up', 0), 3: (52, 'stride', 'down', 0), 5: (51, 'cross', 'up', 0), 7: (49, 'stride', 'down', 0), 9: (48, 'stand', 'up', 1), 11: (46, 'stride', 'down', 0),
       13: (45, 'cross', 'up', 0), 15: (43, 'stand', 'glad', 0), 22: (43, 'stand', 'drip', 0), 25: (37, 'stride', 'walk', 0), 26: (31, 'cross', 'walk', 0), 27: (26, 'stride', 'walk', 0), 28: None,
       30: (62, 'stride', 'up', 0), 31: (58, 'cross', 'down', 0)}
#        child: column, row of the boots, head, step, arms, rows off the ground, splash
IT = {0: (32, 62, 'back', 'left', 'swing', 0, 'left'), 1: (32, 60, 'back', 'right', 'swing', 0, 'right'), 2: (31, 58, 'back', 'left', 'swing', 0, 'left'), 3: (32, 56, 'back', 'right', 'swing', 0, 'right'),
      4: (32, 54, 'back', 'left', 'swing', 0, 'left'), 5: (32, 52, 'back', 'right', 'swing', 0, 'right'), 6: (31, 50, 'back', 'left', 'swing', 0, 'left'), 7: (32, 48, 'back', 'both', 'swing', 0, None),
      8: (32, 48, 'west', 'both', 'hips', 0, None), 11: (32, 48, 'east', 'both', 'hips', 0, None), 14: (32, 48, 'west', 'both', 'hips', 0, None), 16: (32, 48, 'east', 'both', 'high', 0, None),
      18: (32, 49, 'east', 'both', 'high', 3, None), 19: (32, 50, 'west', 'both', 'high', 0, 'burst'), 20: (32, 50, 'west', 'both', 'high', 0, 'land'), 21: (32, 50, 'west', 'both', 'down', 0, None), 22: (32, 50, 'east', 'both', 'down', 0, None),
      24: (27, 47, 'west', 'left', 'swing', 0, None), 25: (22, 46, 'west', 'right', 'swing', 0, None), 26: None, 31: (32, 65, 'back', 'right', 'swing', 0, None)}


DRIP = {21: ((21, 49), (25, 48), (41, 49), (44, 48)), 22: ((21, 51), (24, 50), (42, 48), (44, 50))}


def people(T, p, art, behind):
    him, her, it = at_pose(HIM, p), at_pose(HER, p), at_pose(IT, p)
    keep = T.step.copy(), T.name.copy()
    if her:
        x, legs, arms, lean = her
        adult(T, WOMAN, x, 47 if x < 44 and 15 <= p < 30 else int(np.round(ledge_row(x))), legs, arms, 1 if 20 <= p < 24 else 0, lean, 20 <= p < 30)
    if him:
        x, foot, legs, arms, lean = him
        adult(T, MAN, x, foot, legs, arms, 1 if 20 <= p < 23 else 0, lean, 20 <= p < 30, -1 if 23 <= p < 30 else 1)
    if it:
        x, foot, head, step, arms, up, spl = it
        if 1 <= p < 8:                                                       # what the last step threw up has fallen back
            rings(T, x + (2 if p % 2 else -1) + p % 2, foot + 1 + (p < 7), 2)
        if p < 7:
            rings(T, x + (3 if p % 2 else -1), foot, 1)
        child(T, x, foot, head, step, arms, up)
        if spl:
            splash(T, x, foot, spl)
        if p in DRIP:                                                        # the shoes run
            for q in DRIP[p]:
                T.dot(*q, 'in_stillbay', 8.4)
    if 24 <= p < 30:                                                         # round the bend, behind the left wall
        T.step[behind], T.name[behind] = keep[0][behind], keep[1][behind]


def scene(p, art):
    p = p % BEATS
    T = Tones()
    canyon(T, p, art)
    stream(T, p, art)
    gravel(T)
    lo = edge(LEFT)
    shelf(T)
    stones(T)
    drops(T, p, art)
    for f in FERNS[art]:
        fern(T, *f)
    people(T, p, art, (XX <= lo) & (YY < 50))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dry feet')


if __name__ == '__main__':
    skies = {'the wet wall': [(y, pk.shade('in_bridgeboards', s)) for y, s in ((0, .9), (24, 1.9))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
